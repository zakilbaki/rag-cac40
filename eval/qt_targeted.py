"""Essai cible sur les 40 questions tableau et multi-hop (docs/protocole_query_transformations.md).

1. Reranking, memes candidats que BASE (les 20 premiers de la RRF), top 10 :
   - BASE : reranker sur le chunk original ;
   - RRF : pas de reranker (ordre de la fusion) ;
   - CTX : reranker sur contexte enrichi + chunk (meme format que l'index ctx : contexte, ligne vide, chunk).
   Troncature des paires (question, texte) mesuree avec le tokenizer du reranker ; latence du reranker en direct.
2. Decomposition (src/query_transform.py, un appel au generateur par question, en cache) :
   - DEC-global : listes BM25 et kNN de la question et des sous-questions, RRF, 20 reclasses avec la question ;
   - DEC-quota : pour chaque sous-question, ses ceil(20 / n) premiers candidats reclasses avec la sous-question,
     puis entrelacement jusqu'a 10.
   Moins de 2 sous-questions valides, ou echec de l'appel : repli sur BASE.

    python -m eval.qt_targeted                 # tout (appels LLM seulement pour les decompositions absentes du cache)
    python -m eval.qt_targeted --no-api        # rapport depuis le cache, sans appel
"""

from __future__ import annotations

import argparse
import json
import logging
import math
import time

import numpy as np

from eval import qt_retrieval as qt
from eval import rag_eval as ev
from eval.context_ab import paired_boot
from src.config import GEMINI_MODEL, RERANK_MAX_LEN, RERANK_MODEL, RERANK_REVISION
from src.query_transform import DEC_VERSION

LEVELS = ("tableau", "multi-hop")
CONFIGS = ["BASE", "RRF", "CTX", "DEC-global", "DEC-quota"]
TRANSFORMS = qt.CACHE / "transforms.jsonl"
OUT = qt.OUT
MAIN = ["Page Recall@10", "Fact Page Recall@10", "Value Recall@10", "Contexte complet@10"]
METRIC = {m[0]: m for m in qt.METRICS}

log = logging.getLogger("qt_targeted")


# ---------- candidats et reranking ----------

def fetch_hits(ids: list[str]) -> dict[str, dict]:
    """Chunks de l'index bgem3 (dans cet index, text = chunk original)."""
    from src.search import _client, index_name

    es, out = _client(), {}
    for k in range(0, len(ids), 200):
        for d in es.mget(index=index_name("bgem3"), ids=ids[k:k + 200], source=["company", "page", "pages", "text"])["docs"]:
            s = d["_source"]
            out[d["_id"]] = {"id": d["_id"], "company": s["company"], "pages": s.get("pages") or [s["page"]], "text": s["text"]}
    return out


def ctx_text(context: str, chunk: str) -> str:
    """Format de l'index ctx (src/index.py)."""
    return f"{context}\n\n{chunk}".strip() if context else chunk


def by_company(top: list[dict], companies: list[str]) -> list[list[dict]]:
    """Les candidats de BASE, separes par societe citee (une recherche par societe, comme src.search.retrieve)."""
    return [top] if len(companies) <= 1 else [[h for h in top if h["company"] == c] for c in companies]


def final_of(groups: list[list[dict]]) -> list[dict]:
    from src.search import interleave

    return groups[0][:qt.SIZE] if len(groups) == 1 else interleave(groups, qt.SIZE)


def reranked(question: str, groups: list[list[dict]], reranker: qt.Reranker, text_of) -> list[list[dict]]:
    out = []
    for g in groups:
        sc = reranker.scores(question, [{**h, "text": text_of(h)} for h in g])
        out.append([h for _, h in sorted(zip(sc, g), key=lambda x: -x[0])])
    return out


def rerank_runs(anns: dict, base: dict, hits: dict, contexts: dict, reranker, ctx_reranker) -> dict[str, dict]:
    runs = {"BASE*": {}, "RRF": {}, "CTX": {}}
    for i, a in anns.items():
        groups = by_company([hits[h["id"]] for h in base[i]["top"]], base[i]["companies"])
        variants = {"BASE*": reranked(a["question"], groups, reranker, lambda h: h["text"]),
                    "RRF": groups,
                    "CTX": reranked(a["question"], groups, ctx_reranker, lambda h: ctx_text(contexts[h["id"]], h["text"]))}
        for name, g in variants.items():
            runs[name][i] = {"final": final_of(g), "top": base[i]["top"], "pool": base[i]["pool"]}
    return runs


def truncation(anns: dict, base: dict, hits: dict, contexts: dict, tok=None) -> dict:
    """Longueur des paires (question, texte) telles que le reranker les lit ; au-dela de 512 tokens, la fin du texte
    le plus long (le chunk, ou contexte + chunk) est coupee."""
    if tok is None:
        from transformers import AutoTokenizer

        tok = AutoTokenizer.from_pretrained(RERANK_MODEL, revision=RERANK_REVISION)
    out = {"original": [], "contexte": []}
    for i, a in anns.items():
        req = {p for f in a["key_facts"] if f["required"] for p in f["evidence_pages"]}
        for h in (hits[x["id"]] for x in base[i]["top"]):
            proof = qt.on_pages(h, a["company"], req)
            for name, text in (("original", h["text"]), ("contexte", ctx_text(contexts[h["id"]], h["text"]))):
                out[name].append({"n": len(tok(a["question"], text)["input_ids"]), "proof": proof})
    return out


def live_latency(anns: dict, base: dict, hits: dict, contexts: dict) -> dict:
    """Reranker seul, en direct (sans cache), apres chauffe : 20 paires originales puis 20 paires avec contexte."""
    from src.search import rerank_scores

    ms = {"original": [], "contexte": []}
    for k, (i, a) in enumerate(anns.items()):
        top = [hits[h["id"]] for h in base[i]["top"]]
        texts = {"original": [h["text"] for h in top], "contexte": [ctx_text(contexts[h["id"]], h["text"]) for h in top]}
        if k == 0:
            rerank_scores(a["question"], texts["contexte"])  # chauffe
        for name, t in texts.items():
            t0 = time.perf_counter()
            rerank_scores(a["question"], t)
            ms[name].append(round((time.perf_counter() - t0) * 1000))
    return ms


# ---------- decomposition ----------

def transforms(anns: dict, call: bool, technique: str = "DEC") -> dict:
    """Une transformation par question (DEC, QR ou MQ), en cache (cle : technique, version du prompt, modele, question)."""
    from src.query_transform import TECHNIQUES

    version, fn = TECHNIQUES[technique]
    cache, out, llm = ev.read_jsonl(TRANSFORMS), {}, None
    for i, a in anns.items():
        key = ev.digest([technique, version, GEMINI_MODEL, a["question"]])
        if key in cache:
            out[i] = cache[key]
            continue
        if not call:
            continue
        from src.llm import QuotaExceeded, get_llm

        llm = llm or get_llm()
        try:
            r = fn(a["question"], llm)
        except QuotaExceeded:
            raise
        except (ValueError, RuntimeError) as e:  # non mis en cache : un nouveau lancement reessaie
            log.warning("%s %s : transformation en echec (%s), repli", technique, i, e)
            out[i] = {"id": i, "error": str(e), "raw": [], "kept": [], "rejected": []}
            continue
        row = {"key": key, "id": i, "question": a["question"], "technique": technique, "version": version, **r}
        ev.append_jsonl(TRANSFORMS, row)
        out[i] = row
        log.info("%s %s : %d requete(s) gardee(s)", technique, i, len(r["kept"]))
    return out


def search_quota(subs: list[str], companies: list[str], vectors: list, reranker: qt.Reranker | None,
                 bm25=None, knn=None, depth: int = qt.DEPTH) -> dict:
    """DEC-quota : chaque sous-question a ses ceil(depth / n) candidats, reclasses avec la sous-question elle-meme,
    puis entrelacement (A1, B1, A2, B2...) sans doublon jusqu'a 10. Plusieurs societes citees : listes fusionnees
    par sous-question (aucune des 40 questions n'en cite plus d'une)."""
    from src.search import bm25 as _bm25, fuse, interleave, knn as _knn

    bm25, knn = bm25 or _bm25, knn or _knn
    quota, ranked, tops, pools = math.ceil(depth / len(subs)), [], [], []
    for s, v in zip(subs, vectors):
        lists = []
        for c in companies or [None]:
            lists += [bm25(s, "bgem3", qt.CANDIDATES, c), knn(v, "bgem3", qt.CANDIDATES, c)]
        pool = fuse(lists, qt.RRF_K)
        top = pool[:quota]
        if reranker is None:  # sans reranker : ordre de la RRF de la sous-question
            ranked.append(top)
        else:
            sc = reranker.scores(s, top)
            ranked.append([h for _, h in sorted(zip(sc, top), key=lambda x: -x[0])])
        tops += top
        pools += pool
    return {"final": [qt.compact(h, True) for h in interleave(ranked, qt.SIZE)],
            "top": [qt.compact(h) for h in tops], "pool": [qt.compact(h) for h in pools], "quota": quota}


def dec_runs(anns: dict, base: dict, tr: dict, reranker: qt.Reranker, encode=None) -> dict[str, dict]:
    from src.companies import detect_companies

    runs = {}
    for config in ("DEC-global", "DEC-quota"):
        path = qt.CACHE / "runs" / f"{config}.jsonl"
        cache, runs[config] = ev.read_jsonl(path), {}
        for i, a in anns.items():
            subs = tr.get(i, {}).get("kept", [])
            if len(subs) < 2:
                runs[config][i] = {**base[i], "fallback": True}
                continue
            key = ev.digest([i, config, DEC_VERSION, subs, qt.CANDIDATES, qt.DEPTH, qt.SIZE, qt.RRF_K])
            if key in cache:
                runs[config][i] = cache[key]
                continue
            if encode is None:
                from src.embed import encode_query_bgem3 as encode
            companies = detect_companies(a["question"])
            if config == "DEC-global":
                qs = [a["question"]] + subs
                r = qt.search(a["question"], companies, qs, [encode(q) for q in qs], reranker)
            else:
                r = search_quota(subs, companies, [encode(s) for s in subs], reranker)
            row = {"key": key, "id": i, "config": config, "subs": subs, "companies": companies, "fallback": False, **r}
            ev.append_jsonl(path, row)
            runs[config][i] = row
            log.info("%s %s", config, i)
    return runs


# ---------- rapport ----------

def pts(d: dict) -> str:
    return f"{d['diff'] * 100:+.0f} pts [{d['ci95'][0] * 100:+.0f} ; {d['ci95'][1] * 100:+.0f}]"


def value(rows: list[dict], label: str) -> str:
    return ev.fmt(qt.boot_metric(rows, *METRIC[label][1:])["value"])


def compare(scores: dict, cats: dict, configs: list[str], extra: list[str] = ()) -> list[str]:
    ids = list(scores["BASE"])
    L = ["| Métrique | " + " | ".join(configs) + " |", "|---|" + "---|" * len(configs)]
    for lab in MAIN + ["Page Hit@10", "MRR@10", "Densité de preuve@10", *extra]:
        L.append(f"| {lab} | " + " | ".join(value([scores[c][i] for i in ids], lab) for c in configs) + " |")
    others = [c for c in configs if c != "BASE"]
    L += ["", "Écart apparié avec BASE [IC 95 %] :", "",
          "| Métrique | " + " | ".join(f"{c} − BASE : {n}" for c in others for n in ["global"] + list(cats)) + " |",
          "|---|" + "---|" * (len(others) * (len(cats) + 1))]
    for lab in MAIN:
        cells = []
        for c in others:
            for s in [set(ids)] + list(cats.values()):
                b, x = [scores["BASE"][i] for i in ids if i in s], [scores[c][i] for i in ids if i in s]
                cells.append(pts(paired_boot(b, x, *METRIC[lab][1:])))
        L.append(f"| {lab} | " + " | ".join(cells) + " |")
    L += ["", "Par catégorie (Page Recall@10 / Fact Page Recall@10 / Value Recall@10 / Contexte complet@10) :", "",
          "| Catégorie | " + " | ".join(configs) + " |", "|---|" + "---|" * len(configs)]
    for name, s in cats.items():
        L.append(f"| {name} ({len(s)}) | " + " | ".join(
            " / ".join(value([scores[c][i] for i in ids if i in s], lab) for lab in MAIN) for c in configs) + " |")
    L += ["", "Questions qui changent (Contexte complet@10 ; Page Recall@10) :", ""]
    for c in others:
        won = [i for i in ids if scores[c][i]["complete"] and not scores["BASE"][i]["complete"]]
        lost = [i for i in ids if scores["BASE"][i]["complete"] and not scores[c][i]["complete"]]
        up = sum(scores[c][i]["page_recall"] > scores["BASE"][i]["page_recall"] for i in ids)
        down = sum(scores[c][i]["page_recall"] < scores["BASE"][i]["page_recall"] for i in ids)
        L.append(f"- {c} : contexte complet gagné {len(won)} ({', '.join(won) or '—'}), perdu {len(lost)} "
                 f"({', '.join(lost) or '—'}) ; Page Recall en hausse {up}, en baisse {down}.")
    return L


def trunc_table(tr: dict) -> list[str]:
    L = [f"| Texte reclassé | paires | > {RERANK_MAX_LEN} tokens | tokens coupés (médiane / max) | paires de preuve tronquées | "
         "tokens par paire (médiane) |", "|---|---|---|---|---|---|"]
    for name, rows in tr.items():
        cut = [r["n"] - RERANK_MAX_LEN for r in rows if r["n"] > RERANK_MAX_LEN]
        proof = [r for r in rows if r["proof"]]
        L.append(f"| {name} | {len(rows)} | {len(cut)} ({ev.fmt(len(cut) / len(rows))}) | "
                 f"{int(np.median(cut)) if cut else 0} / {max(cut, default=0)} | "
                 f"{sum(r['n'] > RERANK_MAX_LEN for r in proof)} / {len(proof)} | {int(np.median([r['n'] for r in rows]))} |")
    return L


LECTURE = [
    "- Troncature : aucune paire (question, chunk original) ne dépasse 512 tokens ; avec le contexte, 5 % des paires "
    "perdent quelques tokens en fin de chunk. La troncature n'explique pas le mauvais classement des tableaux.",
    "- Sans reranker, l'ordre de la RRF fait au moins aussi bien que BASE sur ces 40 questions : Page Recall +5 pts, "
    "MRR 40 → 50 %, et Value Recall en tableau +17 pts, seul écart dont l'IC exclut 0. Sur ces deux catégories, le "
    "reranker n'aide pas et semble nuire aux tableaux. Ce n'est pas un constat général : l'étude de reranking "
    "(`results/rerank_rrf.md`) montrait un gain de classement sur l'ensemble des questions.",
    "- Le contexte enrichi aide un peu le reranker sur les valeurs (Value Recall +6 pts, tableau +10) mais pas sur "
    "les pages de référence (Page Recall −2 pts, Contexte complet −3 pts), pour +0,4 s de reranking. Non concluant.",
    "- Décomposition : sous-questions fidèles (aucune écartée par les contrôles), 8 questions sur 40 restent simples "
    "(repli sur BASE). DEC-global fait comme BASE (un seul contexte complet gagné, un perdu). DEC-quota remonte plus "
    "tôt la première preuve (MRR +12 pts) mais perd des faits en multi-hop (Contexte complet −10 pts, IC large). "
    "Aucune ne passe la règle du protocole (+8 pts de Page Recall@10 en multi-hop ou en tableau).",
    "- Query Rewriting et Multi-Query restent à tester : ils agissent sur l'ordre de la RRF, dont l'essai sans "
    "reranker montre l'intérêt sur ces catégories. À juger sur le Pool Recall@20 et sur l'ordre de la fusion, pas "
    "seulement sur le top 10 reclassé.",
]


def report(anns, scores, cats, cons, tr, lat, trans, dec) -> str:
    n_sub = [len(t.get("kept", [])) for t in trans.values()]
    raw = [len(t.get("raw", [])) for t in trans.values()]
    rejected = [r for t in trans.values() for r in t.get("rejected", [])]
    calls = [t for t in trans.values() if "latency_ms" in t]
    fallback = sum(dec["DEC-global"][i].get("fallback", False) for i in anns)
    L = ["# Essai ciblé : reranking et décomposition sur 40 questions (tableau, multi-hop)", "",
         f"{len(anns)} questions avec réponse : 20 « tableau » et 20 « multi-hop » (questions utilisateur). Index "
         f"`cac40_bgem3`, BM25 et kNN BGE-M3 top {qt.CANDIDATES}, RRF (k = {qt.RRF_K}), {qt.DEPTH} candidats reclassés, "
         f"top {qt.SIZE}. Métriques et IC 95 % comme `phase0.md` (bootstrap apparié, {ev.N_BOOT} tirages). "
         "Avec 20 questions par catégorie, seuls des écarts d'environ 10 points sont lisibles.", "",
         "## 1. Reranking sur les mêmes candidats", "",
         "Mêmes 20 candidats que BASE (premiers de la RRF), même top 10. RRF : ordre de la fusion, sans reranker. "
         "CTX : le reranker lit « contexte enrichi, ligne vide, chunk » (format de l'index ctx) ; les métriques "
         "(dont Value Recall) portent toujours sur le chunk original.", "",
         f"Contrôle : BASE recalculée depuis les candidats = BASE en cache pour {cons} / {len(anns)} questions.", ""]
    L += compare(scores, cats, ["BASE", "RRF", "CTX"])
    L += ["", f"### Troncature des paires (tokenizer de bge-reranker-v2-m3, {RERANK_MAX_LEN} tokens)", ""] + trunc_table(tr)
    q = {k: np.percentile(v, [50, 95]) for k, v in lat.items()}
    L += ["", "### Latence du reranker (en direct, 20 paires, Mac MPS, fp16, après chauffe)", "",
          "| Texte reclassé | P50 | P95 |", "|---|---|---|", "| aucun (RRF) | 0 s | 0 s |"]
    L += [f"| {k} | {v[0] / 1000:.1f} s | {v[1] / 1000:.1f} s |" for k, v in q.items()]
    L += ["", "## 2. Décomposition (DEC-global, DEC-quota)", "",
          f"Prompt `{DEC_VERSION}` (`src/query_transform.py`), modèle `{GEMINI_MODEL}`, température 0, sortie JSON. "
          "Une sous-question qui ajoute un nombre ou une société absents de la question est écartée ; moins de 2 "
          "sous-questions gardées, ou échec de l'appel : repli sur BASE. DEC-global : reranker avec la question "
          "d'origine. DEC-quota : reranker avec chaque sous-question, ceil(20 / n) candidats chacune, puis "
          "entrelacement. Détail des sous-questions : `dec_transforms.jsonl`.", "",
          f"- Appels : {len(calls)} ; échecs : {sum('error' in t for t in trans.values())} ; repli sur BASE : {fallback} / {len(anns)}.",
          f"- Sous-questions proposées : {dict(sorted((k, raw.count(k)) for k in set(raw)))} ; gardées : "
          f"{dict(sorted((k, n_sub.count(k)) for k in set(n_sub)))} (nombre de sous-questions : nombre de questions).",
          f"- Sous-questions écartées : {len(rejected)} (nombre ajouté : {sum(bool(r['numbers']) for r in rejected)} ; "
          f"société ajoutée : {sum(bool(r['companies']) for r in rejected)})."]
    if calls:
        lat_llm = [t["latency_ms"] for t in calls]
        L += [f"- Coût par appel : {np.mean([t['input_tokens'] for t in calls]):.0f} tokens d'entrée, "
              f"{np.mean([t['output_tokens'] for t in calls]):.0f} tokens de sortie en moyenne ; latence LLM médiane "
              f"{np.percentile(lat_llm, 50) / 1000:.1f} s (avant la recherche) ; {sum(x > 10000 for x in lat_llm)} appels "
              "au-delà de 10 s : la mesure inclut l'attente du limiteur de débit local (15 requêtes par minute, 40 appels "
              f"en rafale) ; {sum(t.get('attempts', 1) > 1 for t in calls)} appel(s) réussi(s) au second essai après une "
              "erreur serveur.",
              "- Coût local hors repli : DEC-global ajoute n encodages BGE-M3 et 2n recherches ES, toujours 20 paires "
              "reclassées ; DEC-quota fait n encodages et 2n recherches, environ 20 paires reclassées (ceil(20 / n) × n). "
              "Ordres de grandeur : encodage 30 à 50 ms, ES environ 22 ms (`results/pipeline_step3.md`) ; reranker : "
              "section 1."]
    L += ["", "Pool Recall des candidats reclassés : " + " ; ".join(
        f"{c} {value(list(scores[c].values()), 'Pool Recall@20')}" for c in ("BASE", "DEC-global", "DEC-quota")) + ".", ""]
    L += compare(scores, cats, ["BASE", "DEC-global", "DEC-quota"])
    L += ["", "## 3. Lecture", ""] + LECTURE + ["", "## 4. Limites", "",
          "- 40 questions, 20 par catégorie : écarts de quelques points non significatifs.",
          "- Une seule génération des décompositions : le bruit du LLM (sorties différentes à température 0) n'est pas mesuré.",
          "- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).",
          "- Retrieval seul : l'effet sur les réponses n'est pas mesuré (générateur inchangé, aucun appel au juge)."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-api", action="store_true", help="decompositions depuis le cache seulement")
    ap.add_argument("--no-latency", action="store_true", help="reprendre la latence mesuree au lancement precedent")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers", "google_genai"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    from transformers.utils import logging as hf_logging

    hf_logging.set_verbosity_error()  # avertissement de longueur du tokenizer : la troncature est mesuree ici
    from src.rag import load_contexts

    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer" and ev.question_level(a) in LEVELS}
    cats = {lev: {i for i, a in anns.items() if ev.question_level(a) == lev} for lev in LEVELS}
    reranker = qt.Reranker()
    base = qt.run_config("BASE", list(anns.values()), reranker)
    ids = list(dict.fromkeys(h["id"] for i in anns for h in base[i]["top"]))
    hits, contexts = fetch_hits(ids), load_contexts(set(ids))
    runs = rerank_runs(anns, base, hits, contexts, reranker, qt.Reranker(path=qt.CACHE / "rerank_v2m3_ctx.jsonl", seed=False))
    cons = sum([h["id"] for h in runs["BASE*"][i]["final"]] == [h["id"] for h in base[i]["final"]] for i in anns)
    tr = truncation(anns, base, hits, contexts)
    lat_path = OUT / "targeted40_latency.json"
    if args.no_latency and lat_path.exists():
        lat = json.loads(lat_path.read_text(encoding="utf-8"))
    else:
        lat = live_latency(anns, base, hits, contexts)
        OUT.mkdir(parents=True, exist_ok=True)
        lat_path.write_text(json.dumps(lat), encoding="utf-8")
    trans = transforms(anns, call=not args.no_api)
    dec = dec_runs(anns, base, trans, reranker)
    all_runs = {"BASE": base, "RRF": runs["RRF"], "CTX": runs["CTX"], **dec}
    scores = {c: {i: qt.question_scores(anns[i], all_runs[c][i]) for i in anns} for c in CONFIGS}
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "dec_transforms.jsonl").open("w", encoding="utf-8") as fh:
        for i in anns:
            t = trans.get(i, {})
            fh.write(json.dumps({"id": i, "question": anns[i]["question"], "raw": t.get("raw", []), "kept": t.get("kept", []),
                                 "rejected": t.get("rejected", []), "error": t.get("error")}, ensure_ascii=False) + "\n")
    (OUT / "targeted40.json").write_text(json.dumps({"consistency": cons, "scores": scores}, ensure_ascii=False, indent=1),
                                         encoding="utf-8")
    (OUT / "targeted40.md").write_text(report(anns, scores, cats, cons, tr, lat, trans, dec), encoding="utf-8")
    print(f"-> {(OUT / 'targeted40.md').relative_to(ev.ROOT)} ; paires reclassées calculées : {reranker.computed}")


if __name__ == "__main__":
    main()
