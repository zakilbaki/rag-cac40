"""Propositions 1 et 2 de l'analyse causale (results/analyse_causale_oracle.md), mesurees sans LLM.

Rejeu du 1er passage de src.search.retrieve (celui de v4 et du 1er passage de v5) sur les questions avec reponse
du jeu de developpement, avec des variantes de selection des extraits transmis au generateur :
- P1a : les candidats de cac40_tables (Table Retriever) sont garantis dans les 10 extraits transmis ;
- P1c : 2 places reservees aux chunks avec tableau les mieux classes par le reranker ;
- P1b : 12 ou 15 extraits transmis au lieu de 10 ;
- P2  : 30 ou 40 candidats RRF reclasses au lieu de 20 ;
- combinaisons.
Le code de production (src/search.py) n'est pas modifie : les variantes sont simulees a partir des memes listes
BM25, kNN et RRF et des memes scores du reranker (un seul calcul par candidat, mis en cache).

Mesures par fait requis : page de preuve couverte (definition de rag_eval), passage verifie transmis (chunk de la
page de preuve qui contient la valeur, comme l'Oracle ; pour un fait textuel, un chunk de sa page de preuve) ;
cout : extraits et caracteres transmis, paires reclassees.

    PYTHONPATH=. python -m eval.retrieval_proposals            # ~20 min sur MPS au premier lancement, cache ensuite
"""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path

import numpy as np

from eval.check_rag_annotations import load as load_annotations
from eval.oracle_causes import evidence_chunks, fact_units, paired_gain, unit_chunks
from eval.rag_eval import ROOT, question_level

OUT = ROOT / "results/retrieval_proposals"
DEPTH_MAX = 40
VARIANTS = {  # nom -> (candidats reclasses, extraits transmis, places reservees)
    "base": (20, 10, None),
    "P1a tableaux garantis": (20, 10, "table_candidates"),
    "P1c 2 places tableaux": (20, 10, "table_chunks"),
    "P1b K = 12": (20, 12, None),
    "P1b K = 15": (20, 15, None),
    "P2 profondeur 30": (30, 10, None),
    "P2 profondeur 40": (40, 10, None),
    "P1a + P2 (40)": (40, 10, "table_candidates"),
    "P1c + P2 (40)": (40, 10, "table_chunks"),
    "P1b (15) + P2 (40)": (40, 15, None),
}
RESERVED = 2
log = logging.getLogger("retrieval_proposals")


# ---------- candidats et scores ----------

def candidate_lists(query: str, es) -> list[tuple[list[dict], list[dict]]]:
    """Par societe detectee (ou sans filtre) : listes RRF de cac40_bgem3 et de cac40_tables, comme retrieve."""
    from src.companies import detect_companies
    from src.config import RETRIEVAL_CANDIDATES as N, RRF_K
    from src.embed import encode_query_bgem3
    from src.search import bm25, fuse, knn

    vec = encode_query_bgem3(query)
    out = []
    for c in detect_companies(query) or [None]:
        gen = fuse([bm25(query, "bgem3", N, c, es), knn(vec, "bgem3", N, c, es)], RRF_K)
        tab = fuse([bm25(query, "tables", N, c, es), knn(vec, "tables", N, c, es)], RRF_K)
        out.append(([{**h, "src": "g"} for h in gen], [{**h, "src": "t"} for h in tab]))
    return out


def key(h: dict) -> str:
    return f"{h['id']}|{h['src']}"


def pool(gen: list[dict], tab: list[dict], depth: int) -> tuple[list[dict], list[str]]:
    """Candidats lus par le reranker (with_tables de src.search) et ids des candidats venus de cac40_tables."""
    from src.config import TABLE_QUOTA
    from src.search import with_tables

    p = with_tables(gen[:depth], tab, depth, TABLE_QUOTA)
    return p, [h["id"] for h in p if h["src"] == "t"]


def score_all(query: str, groups: list, cache: dict, scorer=None) -> float:
    """Scores du reranker de tous les candidats lus a une profondeur <= DEPTH_MAX (texte lu : table_text, comme
    retrieve). Renvoie le temps de calcul (ms) des scores manquants."""
    from src.search import rerank_scores, table_text

    scorer = scorer or rerank_scores
    need = {}
    for gen, tab in groups:
        for depth in sorted({v[0] for v in VARIANTS.values()}):
            for h in pool(gen, tab, depth)[0]:
                if key(h) not in cache:
                    need[key(h)] = h
    if not need:
        return 0.0
    t0 = time.perf_counter()
    cache.update(zip(need, scorer(query, [table_text(h) for h in need.values()])))
    return (time.perf_counter() - t0) * 1000


def measure_latency(anns: list[dict], es, depths=(20, 40), n: int = 20) -> dict:
    """Temps du reranker (sans cache) pour chaque profondeur, sur n questions tirees (graine 0), apres une chauffe."""
    import random

    from src.search import rerank_scores, table_text

    sample = random.Random(0).sample(anns, min(n, len(anns)))
    out = {d: [] for d in depths}
    for i, ann in enumerate(sample):
        groups = candidate_lists(ann["question"], es)
        for d in depths:
            texts = [table_text(h) for gen, tab in groups for h in pool(gen, tab, d)[0]]
            t0 = time.perf_counter()
            rerank_scores(ann["question"], texts)
            if i:  # 1re question : chauffe (MPS compile chaque forme)
                out[d].append((time.perf_counter() - t0) * 1000)
    return {"questions": len(sample) - 1, **{str(d): {"p50": float(np.percentile(v, 50)), "p95": float(np.percentile(v, 95))}
                                             for d, v in out.items()}}


# ---------- selection des extraits (simulation de retrieve + variantes) ----------

def select(groups: list, scores: dict, depth: int, k: int, reserve: str | None) -> list[dict]:
    """Extraits transmis. reserve=None : meme resultat que src.search.retrieve(size=k, depth=depth)."""
    from src.search import interleave

    lists, table_ids = [], []
    for gen, tab in groups:
        p, t = pool(gen, tab, depth)
        lists.append(sorted(p, key=lambda h: scores[key(h)], reverse=True) + gen[depth:k])  # tri stable, comme rerank
        table_ids += t
    order = lists[0] if len(lists) == 1 else interleave(lists, sum(map(len, lists)))
    hits = order[:k]
    if reserve == "table_candidates":
        got = {h["id"] for h in hits}
        missing = [h for h in order if h["id"] in table_ids and h["id"] not in got][:RESERVED]
        hits = hits[:k - len(missing)] + missing
    elif reserve == "table_chunks":
        head = order[:k - RESERVED]
        tables = [h for h in order[k - RESERVED:] if h.get("has_table")][:RESERVED]
        rest = [h for h in order[k - RESERVED:] if h["id"] not in {x["id"] for x in tables}]
        hits = head + tables + rest[:RESERVED - len(tables)]
    return hits


# ---------- mesures ----------

def fact_coverage(ann: dict, hits: list[dict], chunks: dict[str, dict]) -> list[dict]:
    """Par fait requis : page de preuve couverte (societe, page) ; passage verifie transmis (toutes ses valeurs)."""
    got_pages = {(h["company"], p) for h in hits for p in (h.get("pages") or [h["page"]])}
    ids = {h["id"] for h in hits}
    out = []
    for f in ann["key_facts"]:
        if f["required"]:
            page = any((ann["company"], p) in got_pages for p in f["evidence_pages"])
            passage = all(set(unit_chunks(v, pages, chunks)) & ids for v, pages in fact_units(f))
            out.append({"fact": f["id"], "type": f["type"], "page": page, "passage": passage})
    return out


def summarize(rows: list[dict], base: list[dict]) -> dict:
    """Taux par fait (somme sur les questions) et ecart apparie a la base (bootstrap, graine 0)."""
    res = {}
    for m in ("page", "passage"):
        num = lambda r, m=m: sum(f[m] for f in r["facts"])
        den = lambda r: len(r["facts"])
        res[m] = {"value": sum(map(num, rows)) / sum(map(den, rows)), "gain": paired_gain(base, rows, num, den)}
    res["questions_complete"] = sum(all(f["passage"] for f in r["facts"]) for r in rows)
    res["extraits"] = float(np.mean([r["n"] for r in rows]))
    res["caracteres"] = float(np.mean([r["chars"] for r in rows]))
    return res


def main() -> None:
    from src.search import _client

    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    anns = [a for a in load_annotations() if a["expected"] == "answer" and any(f["required"] for f in a["key_facts"])]
    OUT.mkdir(parents=True, exist_ok=True)
    cache_path = OUT / "rerank_scores.json"
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
    es, rows = _client(), {name: [] for name in VARIANTS}
    for n, ann in enumerate(anns, 1):
        groups = candidate_lists(ann["question"], es)
        scores = cache.setdefault(ann["id"], {})
        if score_all(ann["question"], groups, scores):
            cache_path.write_text(json.dumps(cache), encoding="utf-8")
        chunks = evidence_chunks(ann, es)
        for name, (depth, k, reserve) in VARIANTS.items():
            hits = select(groups, scores, depth, k, reserve)
            rows[name].append({"id": ann["id"], "level": question_level(ann), "n": len(hits), "ids": [h["id"] for h in hits],
                               "chars": sum(len(h.get("chunk") or h["text"]) for h in hits),
                               "facts": fact_coverage(ann, hits, chunks)})
        if n % 20 == 0:
            log.info("%d / %d questions", n, len(anns))
    res = {name: summarize(r, rows["base"]) for name, r in rows.items()}
    levels = sorted({r["level"] for r in rows["base"]})
    res_level = {lvl: {name: summarize([x for x in r if x["level"] == lvl], [x for x in rows["base"] if x["level"] == lvl])
                       for name, r in rows.items()} for lvl in levels}
    lost = lost_facts()
    recovered = {name: {f: any(x["fact"] == f and x["passage"] for q in r for x in q["facts"]) for f in lost}
                 for name, r in rows.items()}
    out = {"n_questions": len(anns), "n_facts": sum(len(r["facts"]) for r in rows["base"]), "variants": VARIANTS,
           "results": res, "by_level": res_level, "lost_facts": lost, "recovered": recovered,
           "rerank_latency_ms": latency(anns, es)}
    (OUT / "metrics.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    with (OUT / "selections.jsonl").open("w", encoding="utf-8") as fh:
        for name, r in rows.items():
            for q in r:
                fh.write(json.dumps({"variant": name, **q}, ensure_ascii=False) + "\n")
    (OUT / "report.md").write_text(report(out), encoding="utf-8")
    print(f"-> {(OUT / 'report.md').relative_to(ROOT)}")


def latency(anns: list[dict], es) -> dict:
    """Mesure de latence mise en cache (results/retrieval_proposals/latency.json) : elle prend quelques minutes."""
    path = OUT / "latency.json"
    if not path.exists():
        path.write_text(json.dumps(measure_latency(anns, es), indent=1), encoding="utf-8")
    return json.loads(path.read_text(encoding="utf-8"))


def lost_facts() -> dict[str, str]:
    """Faits perdus par retrieval ou reranking dans l'analyse causale (results/oracle_causes/summary.json)."""
    path = ROOT / "results/oracle_causes/summary.json"
    if not path.exists():
        return {}
    facts = json.loads(path.read_text(encoding="utf-8"))["facts"]
    return {f["fact"]: f["cause"] for f in facts if f["cause"] in ("retrieval", "reranking")}


# ---------- rapport ----------

def pts(g: dict) -> str:
    if g["value"] is None:
        return "—"
    return f"{g['value'] * 100:+.1f} pts [{g['ci95'][0] * 100:+.1f} ; {g['ci95'][1] * 100:+.1f}]"


def report(out: dict) -> str:
    base = out["results"]["base"]
    L = ["# Propositions 1 et 2 : rejeu du retrieval sans LLM (jeu de développement)", "",
         "Généré par `eval/retrieval_proposals.py`. Lecture : `results/analyse_causale_oracle.md`, section 8.", "",
         f"{out['n_questions']} questions avec réponse, {out['n_facts']} faits requis. 1er passage de `src.search.retrieve` "
         "(v4, et 1er passage de v5). Écarts appariés à la base, bootstrap 10 000 tirages, graine 0. Passage vérifié : chunk "
         "de la page de preuve qui contient la valeur (fait chiffré) ; pour un fait textuel, un chunk de sa page de preuve.", "",
         "| Variante | Reclassés | Transmis | Passage vérifié transmis | Écart | Page de preuve couverte | Écart | "
         "Questions avec tous les passages | Caractères transmis |", "|---|---|---|---|---|---|---|---|---|"]
    for name, (depth, k, reserve) in out["variants"].items():
        r = out["results"][name]
        L.append(f"| {name} | {depth} | {k}{' (2 réservés)' if reserve else ''} | "
                 f"{r['passage']['value']:.1%} | {pts(r['passage']['gain'])} | {r['page']['value']:.1%} | {pts(r['page']['gain'])} | "
                 f"{r['questions_complete']} | {r['caracteres']:,.0f} ({r['caracteres'] / base['caracteres'] - 1:+.0%}) |".replace(",", " "))
    L += ["", "## Par niveau de question (passage vérifié transmis)", "",
          "| Niveau | " + " | ".join(out["variants"]) + " |", "|---|" + "---|" * len(out["variants"])]
    for lvl, d in out["by_level"].items():
        L.append(f"| {lvl} | " + " | ".join(f"{d[n]['passage']['value']:.0%}" for n in out["variants"]) + " |")
    lost = out["lost_facts"]
    if lost:
        L += ["", f"## Les {len(lost)} faits perdus par retrieval ou reranking dans l'analyse causale", "",
              "Passage vérifié transmis au 1er passage (v5 peut aussi le trouver au 2e passage).", "",
              "| Variante | Retrieval | Reranking | Total |", "|---|---|---|---|"]
        for name in out["variants"]:
            rec = out["recovered"][name]
            by = {c: sum(rec[f] for f in lost if lost[f] == c) for c in ("retrieval", "reranking")}
            n = {c: sum(1 for f in lost if lost[f] == c) for c in by}
            L.append(f"| {name} | {by['retrieval']} / {n['retrieval']} | {by['reranking']} / {n['reranking']} | "
                     f"{sum(by.values())} / {len(lost)} |")
    t = out["rerank_latency_ms"]
    L += ["", f"Latence du reranker (MPS, {t['questions']} questions tirées, graine 0, après chauffe) : "
          f"profondeur 20 : médiane {t['20']['p50'] / 1000:.1f} s, P95 {t['20']['p95'] / 1000:.1f} s ; "
          f"profondeur 40 : médiane {t['40']['p50'] / 1000:.1f} s, P95 {t['40']['p95'] / 1000:.1f} s."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
