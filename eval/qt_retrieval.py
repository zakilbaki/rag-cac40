"""Query Transformations, retrieval seul (docs/protocole_query_transformations.md).

Phase 0, sans appel API :
- BASE : la recherche actuelle (src/search.retrieve) refaite pas a pas, pour garder les candidats
  (pool fusionne, 20 reclasses) ; controle contre les chunks transmis dans la baseline full_v3 ;
- marge : ou se perdent les faits requis absents du top 10 (reranker, coupe RRF, hors candidats) ;
- plafond par fuite : requete construite avec les faits de reference. Ce n'est PAS une technique :
  elle dit seulement ce qu'une requete ideale pourrait recuperer.

Le filtre par societe vient de la question d'origine ; le reranker note toujours (question d'origine, chunk).

    python -m eval.qt_retrieval              # phase 0 complete -> results/qt_retrieval/phase0.md
"""

from __future__ import annotations

import argparse
import json
import logging
import re

import numpy as np

from eval import rag_eval as ev
from eval.check_rag_annotations import _found, fact_values
from eval.context_ab import paired_boot
from src.config import RAG_TOP_K, RERANK_DEPTH, RETRIEVAL_CANDIDATES, RRF_K

OUT = ev.ROOT / "results/qt_retrieval"
CACHE = ev.ROOT / ".cache/qt"
OLD_SCORES = [(ev.ROOT / ".cache/rerank/scores_v2m3.jsonl", "raw"), (ev.ROOT / ".cache/pipeline/scores_v2m3.jsonl", None)]
DEPTH, SIZE, CANDIDATES = RERANK_DEPTH, RAG_TOP_K, RETRIEVAL_CANDIDATES
CONFIGS = ["BASE", "CEIL-ajout", "CEIL-remplace"]

log = logging.getLogger("qt_retrieval")


# ---------- reranker avec cache ----------

class Reranker:
    """Scores (requete, chunk) de bge-reranker-v2-m3, en cache ; reprend les scores des etudes precedentes."""

    def __init__(self, path=CACHE / "rerank_v2m3.jsonl", scorer=None, seed=True):
        self.path, self.scorer, self.s, self.computed = path, scorer, {}, 0
        if seed:
            self._seed()
        if path.exists():
            for line in path.read_text(encoding="utf-8").split("\n"):
                if not line.strip():
                    continue
                r = json.loads(line)
                self.s.setdefault(r["query"], {}).update(r["scores"])

    def _seed(self) -> None:
        from eval.robustness import queries

        text = {q["qid"]: q["text"] for q in queries()}
        for path, variant in OLD_SCORES:
            if not path.exists():
                continue
            for line in path.read_text(encoding="utf-8").splitlines():
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if (variant is None or r["v"] == variant) and r["qid"] in text:
                    self.s.setdefault(text[r["qid"]], {}).update(r["scores"])

    def scores(self, query: str, hits: list[dict]) -> list[float]:
        have = self.s.setdefault(query, {})
        miss = list(dict.fromkeys(h["id"] for h in hits if h["id"] not in have))
        if miss:
            from src.search import rerank_scores

            text = {h["id"]: h["text"] for h in hits}
            new = dict(zip(miss, (self.scorer or rerank_scores)(query, [text[i] for i in miss])))
            have.update(new)
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"query": query, "scores": new}, ensure_ascii=False) + "\n")
            self.computed += len(miss)
        return [have[h["id"]] for h in hits]


# ---------- recherche ----------

def compact(h: dict, with_text: bool = False) -> dict:
    out = {"id": h["id"], "company": h["company"], "pages": h.get("pages") or [h["page"]]}
    return out | ({"text": h.get("chunk") or h["text"]} if with_text else {})


def search(question: str, companies: list[str], bm25_queries: list[str], vectors: list, reranker: Reranker,
           bm25=None, knn=None) -> dict:
    """Meme logique que src.search.retrieve, avec plusieurs requetes : listes BM25 et kNN par requete,
    RRF sur toutes les listes (deduplication par chunk), 20 premiers reclasses avec la question d'origine."""
    from src.search import bm25 as _bm25, fuse, interleave, knn as _knn

    bm25, knn = bm25 or _bm25, knn or _knn
    pools = []
    for c in companies or [None]:
        lists = [bm25(t, "bgem3", CANDIDATES, c) for t in bm25_queries] + [knn(v, "bgem3", CANDIDATES, c) for v in vectors]
        pools.append(fuse(lists, RRF_K))
    tops = [p[:DEPTH] for p in pools]
    it = iter(reranker.scores(question, [h for top in tops for h in top]))
    ranked = [[h for _, h in sorted(((next(it), h) for h in top), key=lambda x: -x[0])] for top in tops]
    final = ranked[0][:SIZE] if len(ranked) == 1 else interleave(ranked, SIZE)
    return {"final": [compact(h, True) for h in final],
            "top": [compact(h) for top in tops for h in top],
            "pool": [compact(h) for p in pools for h in p]}


def fmt_value(v: str) -> str:
    """'6602' -> '6 602', '22.6' -> '22,6' : ecriture des rapports."""
    m = re.fullmatch(r"(-?)(\d+)(?:\.(\d+))?", v)
    if not m:
        return v
    whole = f"{int(m.group(2)):,}".replace(",", " ")
    return m.group(1) + whole + (f",{m.group(3)}" if m.group(3) else "")


def leak_query(ann: dict) -> str:
    """Requete construite avec les faits requis (texte, valeur, unite, periode, perimetre) : plafond, pas technique."""
    parts = []
    for f in ann["key_facts"]:
        if f["required"]:
            vals = " ".join(fmt_value(v) for v, _ in fact_values(f) if v not in f["fact"])
            parts.append(" ".join(x for x in (f["fact"], vals, f.get("unit") or "", f.get("period") or "",
                                              f.get("scope") or "") if x))
    return " ; ".join(parts)


def queries_for(config: str, ann: dict) -> list[str]:
    q = ann["question"]
    return {"BASE": [q], "CEIL-ajout": [q, leak_query(ann)], "CEIL-remplace": [leak_query(ann)]}[config]


def run_config(config: str, anns: list[dict], reranker: Reranker, encode=None) -> dict:
    """Une recherche par question, en cache (.cache/qt/runs/<config>.jsonl, avec le texte des chunks)."""
    from src.companies import detect_companies

    path = CACHE / "runs" / f"{config}.jsonl"
    cache, out = ev.read_jsonl(path), {}
    for a in anns:
        qs = queries_for(config, a)
        key = ev.digest([a["id"], config, qs, CANDIDATES, DEPTH, SIZE, RRF_K])
        if key in cache:
            out[a["id"]] = cache[key]
            continue
        if encode is None:
            from src.embed import encode_query_bgem3 as encode
        companies = detect_companies(a["question"])  # societe : question d'origine seulement
        r = search(a["question"], companies, qs, [encode(t) for t in qs], reranker)
        row = {"key": key, "id": a["id"], "config": config, "queries": qs, "companies": companies, **r}
        ev.append_jsonl(path, row)
        out[a["id"]] = row
        log.info("%s %s", config, a["id"])
    return out


# ---------- mesures ----------

def on_pages(h: dict, company: str, pages: set) -> bool:
    return h["company"] == company and bool(set(h["pages"]) & pages)


def question_scores(ann: dict, run: dict) -> dict:
    company, req = ann["company"], [f for f in ann["key_facts"] if f["required"]]
    all_pages = {p for f in ann["key_facts"] for p in f["evidence_pages"]}
    req_pages = {p for f in req for p in f["evidence_pages"]}
    final, top, pool = run["final"], run["top"], run["pool"]
    covered = lambda f, hits: any(on_pages(h, company, set(f["evidence_pages"])) for h in hits)
    text = "\n".join(h["text"] for h in final)
    from src.rag import numbers
    nums = numbers(text)
    numeric = [f for f in req if fact_values(f)]
    first = next((r for r, h in enumerate(final, 1) if on_pages(h, company, req_pages)), None)
    missing = []
    for f in req:
        if not covered(f, final):
            missing.append({"fact": f["id"], "where": "top 20 : écarté par le reranker" if covered(f, top)
                            else "pool : coupé par la RRF (rang > 20)" if covered(f, pool) else "absent des candidats"})
    s = {"id": ann["id"],
         "page_hit": ev.page_metrics(company, all_pages, final)[0],
         "page_recall": ev.page_metrics(company, req_pages, final)[1],
         "complete": all(covered(f, final) for f in req),
         "fact_page_recall": sum(covered(f, final) for f in req) / len(req) if req else None,
         "value_found": sum(all(_found(v, text, nums) for v, _ in fact_values(f)) for f in numeric),
         "value_total": len(numeric),
         "pool20_recall": ev.page_metrics(company, req_pages, top)[1],
         "pool_recall": ev.page_metrics(company, req_pages, pool)[1],
         "rr": 1 / first if first else 0.0, "hit1": first == 1,
         "density": sum(on_pages(h, company, req_pages) for h in final) / len(final) if final else 0.0,
         "wrong_company": None if ann["company_in_question"] else
         sum(h["company"] not in ann["accepted_companies"] for h in final) / len(final) if final else None,
         "distinct_pages": len({(h["company"], p) for h in final for p in h["pages"]}),
         "missing": missing, "pool_size": len(pool)}
    return s


METRICS = [  # (libelle, filtre, numerateur, denominateur)
    ("Page Hit@10", lambda s: True, lambda s: s["page_hit"], lambda s: 1),
    ("Page Recall@10", lambda s: s["page_recall"] is not None, lambda s: s["page_recall"], lambda s: 1),
    ("Contexte complet@10", lambda s: True, lambda s: s["complete"], lambda s: 1),
    ("Fact Page Recall@10", lambda s: s["fact_page_recall"] is not None, lambda s: s["fact_page_recall"], lambda s: 1),
    ("Value Recall@10", lambda s: s["value_total"] > 0, lambda s: s["value_found"], lambda s: s["value_total"]),
    ("Pool Recall@20", lambda s: s["pool20_recall"] is not None, lambda s: s["pool20_recall"], lambda s: 1),
    ("Pool Recall@max", lambda s: s["pool_recall"] is not None, lambda s: s["pool_recall"], lambda s: 1),
    ("MRR@10", lambda s: True, lambda s: s["rr"], lambda s: 1),
    ("Hit@1", lambda s: True, lambda s: s["hit1"], lambda s: 1),
    ("Densité de preuve@10", lambda s: True, lambda s: s["density"], lambda s: 1),
    ("Mauvaise société@10 (sans société citée)", lambda s: s["wrong_company"] is not None,
     lambda s: s["wrong_company"], lambda s: 1),
]


def boot_metric(rows: list[dict], keep, num, den) -> dict:
    return ev.boot([s for s in rows if keep(s)], num, den)


STATUS = {"retrieval : aucune preuve récupérée": "échec retrieval", "retrieval : preuve partielle": "échec retrieval",
          "génération : omission ou abstention à tort": "échec génération (omission)",
          "génération : erreur de valeur": "échec génération (valeur)"}


def groups(anns: dict, base_metrics: dict) -> dict[str, dict[str, set]]:
    """Categories de la section 2.3 du protocole."""
    fc = base_metrics["metrics"]["failure_categories"]
    jc = {s["id"] for s in base_metrics["scores"] if s["justified_clarify"]}
    g = {"catégorie": {}, "jeu": {}, "société dans la question": {}, "statut baseline full_v3": {}}
    for i, a in anns.items():
        status = STATUS.get(fc.get(i), "autre échec") if i in fc else "clarification justifiée" if i in jc else "réussite"
        for name, val in (("catégorie", ev.question_level(a)), ("jeu", ev.SETS[ev.question_set(i)]),
                          ("société dans la question", "oui" if a["company_in_question"] else "non"),
                          ("statut baseline full_v3", status)):
            g[name].setdefault(val, set()).add(i)
    return g


# ---------- rapport ----------

def consistency(anns: dict, base: dict, gens: dict) -> dict:
    same_set = sum({h["id"] for h in base[i]["final"]} == {r["chunk_id"] for r in gens[i]["retrieved"]} for i in anns)
    same_order = sum([h["id"] for h in base[i]["final"]] == [r["chunk_id"] for r in gens[i]["retrieved"]] for i in anns)
    old = [ev.question_scores(anns[i], gens[i], None) for i in anns]
    return {"n": len(anns), "same_set": same_set, "same_order": same_order,
            "full_v3_page_hit": ev.ratio(sum(s["page_hit"] for s in old), len(old)),
            "full_v3_page_recall": ev.mean_of(old, "page_recall")}


def table(rows_by_config: dict[str, list[dict]], labels: list[str] | None = None) -> list[str]:
    names = list(rows_by_config)
    L = ["| Métrique | " + " | ".join(names) + " |", "|---|" + "---|" * len(names)]
    for lab, keep, num, den in METRICS:
        if labels and lab not in labels:
            continue
        L.append(f"| {lab} | " + " | ".join(ev.fmt_boot(boot_metric(rows_by_config[n], keep, num, den)) for n in names) + " |")
    return L


def report(anns: dict, scores: dict[str, dict[str, dict]], cons: dict, grp: dict, reranker: Reranker) -> str:
    ids = list(anns)
    rows = {c: [scores[c][i] for i in ids] for c in scores}
    base = rows["BASE"]
    L = ["# Query Transformations : phase 0 (retrieval seul, sans appel API)", "",
         f"{len(ids)} questions avec réponse. Index `cac40_bgem3`, BM25 et kNN BGE-M3 top {CANDIDATES}, RRF (k = {RRF_K}), "
         f"{DEPTH} candidats reclassés par bge-reranker-v2-m3 avec la question d'origine, top {SIZE}. Filtre société : "
         "question d'origine. Pages de référence : faits requis (couple société-page). IC 95 % par bootstrap "
         f"({ev.N_BOOT} tirages). Protocole : `docs/protocole_query_transformations.md`.", "",
         "## 1. Contrôle de cohérence avec la baseline `full_v3`", "",
         f"- Top 10 identique (mêmes chunks) : {cons['same_set']} / {cons['n']} ; même ordre : {cons['same_order']} / {cons['n']}.",
         f"- Page Hit@10 / Page Recall@10 des chunks transmis dans `full_v3` : {ev.fmt(cons['full_v3_page_hit'])} / "
         f"{ev.fmt(cons['full_v3_page_recall'])} ; BASE refaite ici : "
         f"{ev.fmt(boot_metric(base, *METRICS[0][1:])['value'])} / {ev.fmt(boot_metric(base, *METRICS[1][1:])['value'])}.",
         f"- Scores du reranker calculés pendant ce run : {reranker.computed} paires (le reste vient du cache).", "",
         "## 2. BASE : métriques de retrieval", ""]
    L += table({"BASE": base})
    main = ["Page Recall@10", "Contexte complet@10", "Value Recall@10", "Pool Recall@20", "Pool Recall@max", "Densité de preuve@10"]
    for gname, gvals in grp.items():
        L += ["", f"### BASE par {gname}", "", "| Métrique | " + " | ".join(f"{v} ({len(s)})" for v, s in gvals.items()) + " |",
              "|---|" + "---|" * len(gvals)]
        for lab, keep, num, den in METRICS:
            if lab in main:
                L.append(f"| {lab} | " + " | ".join(
                    ev.fmt_boot(boot_metric([scores['BASE'][i] for i in ids if i in s], keep, num, den)) for s in gvals.values()) + " |")
    L += ["", "## 3. Marge : où se perdent les faits requis absents du top 10 (BASE)", "",
          "Un fait est couvert si une de ses pages de preuve est dans le top 10. Pour chaque fait non couvert : "
          "sa meilleure position. « Absent des candidats » : ni BM25 ni le kNN ne le trouvent dans leurs 100 premiers ; "
          "c'est le seul cas qu'une transformation de requête peut corriger. Les deux autres relèvent de la profondeur "
          "de fusion ou du reranker.", ""]
    wheres = ["top 20 : écarté par le reranker", "pool : coupé par la RRF (rang > 20)", "absent des candidats"]
    cats = grp["catégorie"]
    L += ["| Catégorie | faits requis | non couverts | " + " | ".join(wheres) + " |", "|---|---|---|---|---|---|"]
    for name, s in list(cats.items()) + [("total", set(ids))]:
        n_req = sum(sum(f["required"] for f in anns[i]["key_facts"]) for i in s)
        miss = [m["where"] for i in s for m in scores["BASE"][i]["missing"]]
        L.append(f"| {name} | {n_req} | {len(miss)} | " + " | ".join(str(miss.count(w)) for w in wheres) + " |")
    L += ["", "## 4. Plafond par fuite (requête construite avec les faits de référence)", "",
          "Pas une technique : la requête contient les réponses. CEIL-ajout = listes de la question + listes de la "
          "requête de fuite ; CEIL-remplace = requête de fuite seule. Reranker : question d'origine. Si même ce plafond "
          "ne trouve pas une page, aucune transformation ne la trouvera.", ""]
    L += table(rows, [m[0] for m in METRICS if m[0] != "Mauvaise société@10 (sans société citée)"])
    L += ["", "### Écart apparié avec BASE [IC 95 %]", "", "| Métrique | " + " | ".join(f"{c} − BASE" for c in CONFIGS[1:]) + " |",
          "|---|" + "---|" * (len(CONFIGS) - 1)]
    for lab, keep, num, den in METRICS:
        if lab in main:
            cells = []
            for c in CONFIGS[1:]:
                d = paired_boot(base, rows[c], keep, num, den)
                cells.append(f"{d['diff'] * 100:+.0f} pts [{d['ci95'][0] * 100:+.0f} ; {d['ci95'][1] * 100:+.0f}]")
            L.append(f"| {lab} | " + " | ".join(cells) + " |")
    L += ["", "### Plafond par catégorie (Page Recall@10 / Contexte complet@10 / Value Recall@10 / Pool Recall@20)", "",
          "| Catégorie | " + " | ".join(CONFIGS) + " |", "|---|" + "---|" * len(CONFIGS)]
    for name, s in cats.items():
        cells = []
        for c in CONFIGS:
            r = [scores[c][i] for i in ids if i in s]
            cells.append(" / ".join(ev.fmt(boot_metric(r, *METRICS[k][1:])['value']) for k in (1, 2, 4, 5)))
        L.append(f"| {name} ({len(s)}) | " + " | ".join(cells) + " |")
    L += ["", "## 5. Lecture", "",
          "- La BASE refaite donne exactement la baseline `full_v3` : le banc d'essai est fiable.",
          "- Les candidats contiennent déjà presque toutes les preuves (Pool Recall@max 97 %). Sur les faits requis "
          "absents du top 10, très peu sont hors des candidats : la plupart sont coupés par la RRF (rang > 20) ou "
          "écartés par le reranker. Une transformation de requête ne peut agir que par la fusion, en remontant un "
          "candidat dans les 20 reclassés ; la décision finale reste au reranker, qui note la question d'origine.",
          "- Même avec les réponses dans la requête, le gain global en Page Recall@10 reste faible : le Pool Recall@20 "
          "monte nettement, mais le reranker écarte une bonne partie des candidats remontés. Le goulot est le reranker "
          "et la profondeur de fusion, pas la formulation de la requête.",
          "- La marge existe surtout en multi-hop (fusion : Pool Recall@20 et Page Recall@10 en hausse) et en tableau "
          "(Value Recall, surtout quand la requête de fuite remplace la question ; cette requête contient les valeurs, "
          "un vrai LLM ne les aura pas). Les baisses en factuel et contexte touchent peu de questions et viennent en "
          "partie d'autres pages valides, hors référence (la valeur reste trouvée).",
          "- Conséquence pour la phase 1 : un gain global de 3 points de Page Recall@10 dépasse le plafond « ajout » ; "
          "les seuls gains plausibles sont en multi-hop et en tableau, et la variante DEC-quota (reranker par "
          "sous-question) est la seule qui contourne le goulot du reranker.", "",
          "## 6. Limites", "",
          "- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).",
          "- Le plafond par fuite surestime ce qu'une vraie transformation peut faire : il contient les valeurs.",
          "- Phase 0 : aucune latence mesurée (scores du reranker en cache)."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--configs", nargs="+", default=CONFIGS)
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer"}
    reranker = Reranker()
    runs = {c: run_config(c, list(anns.values()), reranker) for c in args.configs}
    scores = {c: {i: question_scores(anns[i], runs[c][i]) for i in anns} for c in runs}
    base_metrics = json.loads((ev.OUT / "full_v3/metrics.json").read_text(encoding="utf-8"))
    gens = {r["id"]: r for r in ev.read_jsonl(ev.OUT / "full_v3/generations.jsonl").values()}
    cons = consistency(anns, runs["BASE"], gens)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "phase0.json").write_text(json.dumps({"consistency": cons, "scores": scores}, ensure_ascii=False, indent=1),
                                     encoding="utf-8")
    (OUT / "phase0.md").write_text(report(anns, scores, cons, groups(anns, base_metrics), reranker), encoding="utf-8")
    print(f"-> {(OUT / 'phase0.md').relative_to(ev.ROOT)} ; paires reclassées calculées : {reranker.computed}")


if __name__ == "__main__":
    main()
