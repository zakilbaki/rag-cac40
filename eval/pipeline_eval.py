"""Evaluation de la recherche finale (src/search.retrieve) : filtre par societe et reranking.

Configurations (index cac40_bgem3, BM25 + BGE-M3 -> RRF) :
    rrf               sans filtre, sans reranking
    rrf+filtre        societes detectees dans la question (src/companies.py)
    rrf+rerank        sans filtre, top 20 reclasse par bge-reranker-v2-m3
    rrf+filtre+rerank
Le filtre n'utilise QUE les societes detectees dans le texte de la requete ; les
annotations ne servent qu'a mesurer (societe et pages de reference).

Requetes : 178 originales + 534 reformulations (jeu de developpement).
Economies : vecteurs de requete BGE-M3 deja calcules (verifies identiques a
l'encodage de la pipeline) ; scores du reranker repris de .cache/rerank/ et
completes seulement pour les paires nouvelles (.cache/pipeline/).

    python -m eval.pipeline_eval run       # metriques, IC, tableaux -> results/pipeline_step3/
    python -m eval.pipeline_eval latency   # latence de bout en bout, 40 questions, en direct
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

from eval.metrics import boot_ci, per_question
from eval.rerank import sample_oids
from eval.robustness import per_orig, queries
from src.companies import detect_companies
from src.index import read_chunks
from src.search import _client, rerank_scores, retrieve

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/pipeline_step3"
CACHE = ROOT / ".cache/pipeline"
OLD_SCORES = ROOT / ".cache/rerank/scores_v2m3.jsonl"
QVEC, QMETA = ROOT / ".cache/robustness/q_bge-m3.npy", ROOT / ".cache/robustness/q_bge-m3.json"
OLD_SUMMARY = ROOT / "results/rerank_rrf/summary.json"  # etude de reranking (Python, cosinus exact)
CONFIGS = {"rrf": (False, False), "rrf+filtre": (True, False), "rrf+rerank": (False, True), "rrf+filtre+rerank": (True, True)}
MAIN = ("hit@1", "hit@10", "recall@10", "mrr@20", "ndcg@10")
TOP, DEPTH, SEED, N_BOOT = 20, 20, 0, 10_000


def load_docs() -> tuple[dict[str, dict], dict[str, list[str]]]:
    """Societe et pages par chunk, et ids par texte (le reranker ne voit que le texte)."""
    docs, by_text = {}, {}
    for r in read_chunks(ROOT / "data/chunks.jsonl"):  # pas splitlines() : les textes contiennent des separateurs Unicode
        docs[r["id"]] = {"company": r["company"], "pages": r["pages"]}
        by_text.setdefault(r["text"], []).append(r["id"])
    return docs, by_text


class ScoreCache:
    """Scores (requete, chunk) du reranker : reprend l'etude de reranking, calcule le reste."""

    def __init__(self):
        self.s: dict[str, dict[str, float]] = {}
        self.new = CACHE / "scores_v2m3.jsonl"
        for path, variant in ((OLD_SCORES, "raw"), (self.new, None)):
            if path.exists():
                for line in path.read_text(encoding="utf-8").splitlines():
                    try:
                        r = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if variant is None or r["v"] == variant:
                        self.s.setdefault(r["qid"], {}).update(r["scores"])
        self.computed = 0

    def scorer(self, qid: str, by_text: dict[str, list[str]]):
        """Fonction (query, texts) -> scores pour retrieve(). Le score ne depend que du texte :
        un texte deja score sous un de ses ids n'est pas recalcule."""
        def known(have, t):
            return next((have[i] for i in by_text[t] if i in have), None)

        def score(query: str, texts: list[str]) -> list[float]:
            have = self.s.setdefault(qid, {})
            miss = [t for t in dict.fromkeys(texts) if known(have, t) is None]
            if miss:
                new = {by_text[t][0]: v for t, v in zip(miss, rerank_scores(query, miss))}
                have.update(new)
                CACHE.mkdir(parents=True, exist_ok=True)
                with self.new.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps({"qid": qid, "v": "raw", "scores": new}) + "\n")
                self.computed += len(miss)
            return [known(have, t) for t in texts]
        return score


def run() -> None:
    qs = queries()
    meta, qv = json.loads(QMETA.read_text()), np.load(QVEC)
    assert meta["qids"] == [q["qid"] for q in qs], "vecteurs de requete perimes"
    (docs, by_text), es, cache = load_docs(), _client(), ScoreCache()
    runs = {c: {} for c in CONFIGS}
    det = {}
    t0 = time.perf_counter()
    for n, (q, vec) in enumerate(zip(qs, qv), 1):
        det[q["qid"]] = detect_companies(q["text"])
        for c, (filt, rr) in CONFIGS.items():
            r = retrieve(q["text"], size=TOP, use_rerank=rr, depth=DEPTH, use_filter=filt, query_vector=vec,
                         scorer=cache.scorer(q["qid"], by_text), es=es)
            runs[c][q["qid"]] = [h["id"] for h in r["hits"]]
        if n % 100 == 0:
            print(f"{n}/{len(qs)} requetes, {cache.computed} paires calculees, {time.perf_counter() - t0:.0f} s", flush=True)

    res = {c: {q["qid"]: per_question(runs[c][q["qid"]], q["orig"], docs) for q in qs} for c in CONFIGS}
    oids = [q["orig"]["id"] for q in qs if q["type"] == "orig"]
    S = summarize(qs, oids, res, det)
    S["pairs_computed"] = cache.computed
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "runs").mkdir(exist_ok=True)
    for c in CONFIGS:
        (OUT / "runs" / f"{c}.jsonl").write_text("".join(json.dumps({"qid": k, "top": v}) + "\n" for k, v in runs[c].items()))
    (OUT / "detected.json").write_text(json.dumps(det, ensure_ascii=False))
    (OUT / "summary.json").write_text(json.dumps(S, indent=1, ensure_ascii=False))
    (OUT / "tables.md").write_text(tables(S), encoding="utf-8")
    print(f"{cache.computed} paires calculees -> {OUT / 'tables.md'}")


def summarize(qs, oids, res, det) -> dict:
    types = ["orig", "syn", "syntax", "concept"]
    groups = {"orig": ["orig"], "para": ["syn", "syntax", "concept"]}
    rng = np.random.default_rng(SEED)
    lv = {c: {g: {m: float(per_orig(res[c], oids, ts, m).mean()) for m in MAIN} for g, ts in groups.items()}
          | {t: {m: float(per_orig(res[c], oids, [t], m).mean()) for m in MAIN} for t in types} for c in res}
    ci = lambda a, b: {g: {m: boot_ci(per_orig(res[a], oids, ts, m), per_orig(res[b], oids, ts, m), rng, N_BOOT)  # noqa: E731
                           for m in MAIN} for g, ts in groups.items()}
    comps = {"filtre (sans rerank)": ("rrf+filtre", "rrf"), "filtre (avec rerank)": ("rrf+filtre+rerank", "rrf+rerank"),
             "rerank (sans filtre)": ("rrf+rerank", "rrf"), "rerank (avec filtre)": ("rrf+filtre+rerank", "rrf+filtre")}
    # detection : comparee aux annotations seulement pour la mesurer
    dstat = {}
    for t in types:
        sub = [q for q in qs if q["type"] == t]
        d = [det[q["qid"]] for q in sub]
        dstat[t] = {"n": len(sub), "none": sum(not x for x in d), "exact": sum(x == [q["orig"]["company"]] for x, q in zip(d, sub)),
                    "wrong": sum(bool(x) and q["orig"]["company"] not in x for x, q in zip(d, sub)),
                    "multi_with_right": sum(len(x) > 1 and q["orig"]["company"] in x for x, q in zip(d, sub))}
    split = {}
    for name, cond in (("societe detectee", lambda q: bool(det[q["qid"]])), ("aucune societe", lambda q: not det[q["qid"]])):
        sub = [q["qid"] for q in qs if cond(q)]
        split[name] = {"n": len(sub), **{c: {m: float(np.mean([res[c][k][m] for k in sub])) for m in ("hit@10", "mrr@20")}
                                           for c in res}}
    old = json.loads(OLD_SUMMARY.read_text())["configs"] if OLD_SUMMARY.exists() else {}
    regression = {"rrf": {"avant (Python, cosinus exact)": old.get("rrf_raw", {}).get("levels"), "ES": lv["rrf"]},
                  "rrf+rerank": {"avant (Python, cosinus exact)": old.get("rrf_raw+v2m3@20", {}).get("levels"), "ES": lv["rrf+rerank"]}}
    wrong = {c: {g: float(np.mean([res[c][f"{o}#{t}"]["wrong@10"] for o in oids for t in ts])) for g, ts in groups.items()} for c in res}
    return {"n_questions": len(oids), "levels": lv, "comparisons": {k: ci(a, b) for k, (a, b) in comps.items()},
            "detection": dstat, "by_detection": split, "wrong_company@10": wrong, "regression": regression,
            "seed": SEED, "n_boot": N_BOOT}


def latency() -> None:
    """Bout en bout, en direct (encodage + ES + reranking), une requete a la fois, apres un passage de chauffe."""
    oids = set(sample_oids())
    qs = [q for q in queries() if q["type"] == "orig" and q["orig"]["id"] in oids]
    es = _client()
    out = {}
    for timed in (False, True):
        for c, (filt, rr) in CONFIGS.items():
            tot, parts = [], []
            for q in qs:
                t0 = time.perf_counter()
                r = retrieve(q["text"], size=10, use_rerank=rr, depth=DEPTH, use_filter=filt, es=es)
                tot.append((time.perf_counter() - t0) * 1000)
                parts.append(r["timings_ms"])
            if timed:
                out[c] = {"p50": float(np.percentile(tot, 50)), "p95": float(np.percentile(tot, 95)), "n": len(tot),
                          **{f"{k}_p50": float(np.percentile([p[k] for p in parts], 50)) for k in parts[0]}}
                print(f"{c:20s} P50 {out[c]['p50']:6.0f} ms  P95 {out[c]['p95']:6.0f} ms  "
                      + "  ".join(f"{k} {out[c][f'{k}_p50']:.0f}" for k in parts[0]), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "latency.json").write_text(json.dumps(out, indent=1))


def tables(S: dict) -> str:
    f3 = lambda x: f"{x:.3f}"  # noqa: E731
    cis = lambda t: f"{t[0]:+.3f} [{t[1]:+.3f}, {t[2]:+.3f}]"  # noqa: E731
    L = [f"# Étape 3 : recherche finale ({S['n_questions']} questions originales + reformulations)", "",
         "Index `cac40_bgem3` : BM25 + BGE-M3 (top 100 chacun) → RRF (k 60) → bge-reranker-v2-m3 sur le top 20. "
         "Filtre : sociétés détectées dans le texte de la requête (jamais les annotations). Métriques page, top 20 final.", "",
         "## Niveaux (originale / moyenne des reformulations)", "",
         "| Config | Hit@1 | Hit@10 | Recall@10 | MRR@20 | nDCG@10 | Mauvaise société@10 |", "|---|---|---|---|---|---|---|"]
    for c, d in S["levels"].items():
        w = S["wrong_company@10"][c]
        L.append(f"| {c} | " + " | ".join(f"{f3(d['orig'][m])} / {f3(d['para'][m])}" for m in MAIN) + f" | {f3(w['orig'])} / {f3(w['para'])} |")
    L += ["", "## Hit@10 par formulation", "", "| Config | orig | syn | syntax | concept |", "|---|---|---|---|---|"]
    for c, d in S["levels"].items():
        L.append(f"| {c} | " + " | ".join(f3(d[t]["hit@10"]) for t in ("orig", "syn", "syntax", "concept")) + " |")
    for k, d in S["comparisons"].items():
        L += ["", f"## Écart {k}, IC 95 % (bootstrap groupé par question)", "", "| Requêtes | " + " | ".join(f"Δ{m}" for m in MAIN) + " |",
              "|---" * (len(MAIN) + 1) + "|"]
        for g in ("orig", "para"):
            L.append(f"| {'originales' if g == 'orig' else 'reformulations'} | " + " | ".join(cis(d[g][m]) for m in MAIN) + " |")
    L += ["", "## Détection des sociétés (mesurée avec les annotations, jamais utilisées pour filtrer)", "",
          "| Requêtes | n | aucune société | exacte | mauvaise | plusieurs dont la bonne |", "|---|---|---|---|---|---|"]
    for t, d in S["detection"].items():
        L.append(f"| {t} | {d['n']} | {d['none']} | {d['exact']} | {d['wrong']} | {d['multi_with_right']} |")
    L += ["", "## Hit@10 / MRR@20 selon la détection (toutes requêtes)", "", "| Groupe | n | " + " | ".join(S["levels"]) + " |",
          "|---" * (len(S["levels"]) + 2) + "|"]
    for g, d in S["by_detection"].items():
        L.append(f"| {g} | {d['n']} | " + " | ".join(f"{f3(d[c]['hit@10'])} / {f3(d[c]['mrr@20'])}" for c in S["levels"]) + " |")
    L += ["", "## Non-régression : Elasticsearch vs étude de reranking (Python, cosinus exact), originales / reform.", "",
          "| Config | Source | Hit@1 | Hit@10 | Recall@10 | MRR@20 |", "|---|---|---|---|---|---|"]
    for c, d in S["regression"].items():
        for src, lv in d.items():
            if lv:
                L.append(f"| {c} | {src} | " + " | ".join(f"{f3(lv['orig'][m])} / {f3(lv['para'][m])}" for m in ("hit@1", "hit@10", "recall@10", "mrr@20")) + " |")
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["run", "latency"])
    args = ap.parse_args()
    run() if args.cmd == "run" else latency()


if __name__ == "__main__":
    main()
