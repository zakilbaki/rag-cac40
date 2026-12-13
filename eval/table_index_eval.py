"""Phase 3, essai : index general cac40_bgem3 + index specialise cac40_tables, RRF ponderee, retrieval seul.

Pour chaque question (et chaque societe citee, comme src.search.retrieve) :
    BM25 et kNN BGE-M3 sur cac40_bgem3, BM25 et kNN sur cac40_tables (texte de recherche = C ou B),
    top 100 chacun ; RRF ponderee : score = somme de w_liste / (60 + rang), w = 1 pour l'index general,
    w = W pour l'index tableaux ; deduplication par chunk (meme identifiant dans les deux index) ;
    20 premiers reclasses par le reranker, qui lit C pour un chunk avec tableau (meme cache que
    eval/table_rerank.py) et le chunk original sinon ; top 10.
Metriques sur le chunk original. W = 0 redonne la config C de la phase 2 (controle).
Les poids sont choisis sur ces 178 questions : le jeu de test independant n'est pas touche.
Pipeline principale inchangee, aucun appel API.

    python -m eval.table_index_eval
"""

from __future__ import annotations

import hashlib
import json
import logging
import time

import numpy as np

from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from eval import rag_eval as ev
from eval import table_rerank as trr
from src import table_repr as tr
from src.config import RRF_K
from src.table_index import CACHE, ES_INDEX_TABLES

WEIGHTS = [0.0, 0.25, 0.5, 1.0, 2.0]
OUT = trr.OUT


def wfuse(rankings: list[tuple[float, list[dict]]], k: int = RRF_K) -> list[dict]:
    """RRF ponderee : score = somme de w / (k + rang) ; une liste de poids 0 ne compte pas."""
    scores, first = {}, {}
    for w, ranking in rankings:
        if w <= 0:
            continue
        for r, h in enumerate(ranking, 1):
            scores[h["id"]] = scores.get(h["id"], 0.0) + w / (k + r)
            first.setdefault(h["id"], len(first))
    return [{"id": i, "score": scores[i]} for i in sorted(scores, key=lambda i: (-scores[i], first[i]))]


def query_vectors(questions: list[str]) -> dict[str, np.ndarray]:
    key = hashlib.sha256("\x00".join(questions).encode()).hexdigest()[:16]
    path = CACHE / f"q_bge-m3_{key}.npy"
    if not path.exists():
        from src.embed import encode_query_bgem3

        CACHE.mkdir(parents=True, exist_ok=True)
        np.save(path, np.stack([encode_query_bgem3(q) for q in questions]))
    return dict(zip(questions, np.load(path)))


def lists_for(question: str, vec, companies: list[str]) -> tuple[list[dict], float]:
    """Les quatre listes par societe ; temps ES total (ms)."""
    from src.search import bm25, knn

    out, t0 = [], time.perf_counter()
    for c in companies or [None]:
        out.append({"gen": [bm25(question, "bgem3", qt.CANDIDATES, c), knn(vec, "bgem3", qt.CANDIDATES, c)],
                    "tab": [bm25(question, ES_INDEX_TABLES, qt.CANDIDATES, c), knn(vec, ES_INDEX_TABLES, qt.CANDIDATES, c)]})
    return out, (time.perf_counter() - t0) * 1000


def run_weight(a: dict, lists: list[dict], w: float, chunks: dict, reps: dict, rerankers: dict, rerank: bool = True) -> dict:
    meta = lambda i: {"id": i, "company": chunks[i]["company"], "pages": chunks[i]["pages"], "text": chunks[i]["text"]}
    pools = [[meta(h["id"]) for h in wfuse([(1.0, g["gen"][0]), (1.0, g["gen"][1]), (w, g["tab"][0]), (w, g["tab"][1])])]
             for g in lists]
    tops = [p[:qt.DEPTH] for p in pools]
    text = lambda h: trr.text_of("C", h, reps, {})
    groups = [trr.ranked(a["question"], t, rerankers["A"], rerankers["C"], text) for t in tops] if rerank else tops
    return {"final": tg.final_of(groups), "top": [h for t in tops for h in t], "pool": [h for p in pools for h in p]}


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer"}
    rerankers = {"A": qt.Reranker(), "C": qt.Reranker(path=qt.CACHE / f"rerank_v2m3_tabC_{tr.VERSION}.jsonl", seed=False)}
    base = qt.run_config("BASE", list(anns.values()), rerankers["A"])
    chunks, tables = trr.load_chunks(), trr.load_tables()
    vecs = query_vectors([a["question"] for a in anns.values()])
    lists, es_ms = {}, {}
    for i, a in anns.items():
        lists[i], es_ms[i] = lists_for(a["question"], vecs[a["question"]], base[i]["companies"])
    ids = {h["id"] for L in lists.values() for g in L for x in g["gen"] + g["tab"] for h in x}
    reps, _ = trr.representations(chunks, tables, sorted(ids))

    configs = {"A": {i: base[i] for i in anns}}
    configs |= {f"T{w:g}": {i: run_weight(a, lists[i], w, chunks, reps, rerankers) for i, a in anns.items()} for w in WEIGHTS}
    best_rrf = {i: run_weight(a, lists[i], 0.5, chunks, reps, rerankers, rerank=False) for i, a in anns.items()}
    configs["RRF T0.5 (sans reranker)"] = best_rrf
    same_top = sum([h["id"] for h in configs["T0"][i]["top"]] == [h["id"] for h in base[i]["top"]] for i in anns)
    scores = {c: {i: qt.question_scores(anns[i], r[i]) for i in anns} for c, r in configs.items()}
    names = list(configs)
    metrics = trr.MAIN + ["Pool Recall@20"]
    trr.METRIC.setdefault("Pool Recall@20", next(m for m in qt.METRICS if m[0] == "Pool Recall@20"))

    def table(ids: list[str], pairs: list[tuple[str, str]]) -> list[str]:
        L = ["| Config | " + " | ".join(metrics) + " |", "|---|" + "---|" * len(metrics)]
        L += [f"| {c} | " + " | ".join(trr.value([scores[c][i] for i in ids], m) for m in metrics) + " |" for c in names]
        return L + [""] + trr.diff_table(scores, pairs, ids)

    pairs = [(f"T{w:g}", "A") for w in WEIGHTS[1:]] + [(f"T{w:g}", "T0") for w in WEIGHTS[1:]]
    levels = list(dict.fromkeys(ev.question_level(a) for a in anns.values()))
    n_tab = sum(1 for L in lists.values() for g in L for x in g["tab"] for _ in x)
    L = [f"# Phase 3 (essai) : index `{ES_INDEX_TABLES}` + RRF pondérée, {len(anns)} questions avec réponse", "",
         f"Listes BM25 et kNN BGE-M3 (top {qt.CANDIDATES}) sur `cac40_bgem3` (poids 1) et sur `{ES_INDEX_TABLES}` "
         f"(poids W, texte de recherche = C, ou B en repli), RRF pondérée k = {RRF_K}, dédoublonnage par chunk, "
         f"{qt.DEPTH} premiers reclassés (le reranker lit C pour un chunk avec tableau, comme la config C de la "
         f"phase 2), top {qt.SIZE}. Métriques sur le chunk original. A = BASE. TW = poids W de l'index tableaux ; "
         "T0 = config C de la phase 2. Écarts appariés en points, IC 95 % par bootstrap "
         f"({ev.N_BOOT} tirages). Les poids sont choisis sur ces 178 questions : un gain du meilleur W est "
         "optimiste ; le jeu de test indépendant n'est pas touché.", "",
         f"- Contrôle : candidats de T0 = candidats de BASE pour {same_top} / {len(anns)} questions.",
         f"- Résultats de l'index tableaux lus : {n_tab} ; chunks avec tableau distincts parmi tous les résultats : {len(reps)}.",
         f"- Temps Elasticsearch des quatre listes par question : médiane {np.median(list(es_ms.values())):.0f} ms "
         f"(les deux listes de `cac40_bgem3` seules en font environ la moitié).",
         f"- Paires reclassées nouvelles : A {rerankers['A'].computed}, C {rerankers['C'].computed}.", "",
         f"## Global ({len(anns)} questions)", ""] + table(list(anns), pairs)
    rest = [i for i in anns if ev.question_level(anns[i]) not in tg.LEVELS]
    L += ["", f"## Hors 40 ({len(rest)} questions)", ""] + table(rest, pairs[:len(WEIGHTS) - 1])
    for lev in levels:
        sub = [i for i in anns if ev.question_level(anns[i]) == lev]
        L += ["", f"## {lev} ({len(sub)} questions)", ""] + table(sub, pairs[:len(WEIGHTS) - 1])
    L += ["", "## Questions qui bougent (contexte complet)", ""]
    for w in WEIGHTS[1:]:
        c = f"T{w:g}"
        up = [i for i in anns if scores[c][i]["complete"] and not scores["A"][i]["complete"]]
        down = [i for i in anns if scores["A"][i]["complete"] and not scores[c][i]["complete"]]
        L.append(f"- {c} contre A : gagné {len(up)} ({', '.join(up) or '—'}) ; perdu {len(down)} ({', '.join(down) or '—'}).")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "phase3.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (OUT / "scores_phase3.json").write_text(json.dumps({"weights": WEIGHTS, "scores": scores}, ensure_ascii=False),
                                            encoding="utf-8")
    print(f"-> results/table_repr/phase3.md ; paires calculées A {rerankers['A'].computed}, C {rerankers['C'].computed}")


if __name__ == "__main__":
    main()
