"""Quota du Table Retriever parmi les 20 candidats du reranker, 178 questions, retrieval seul.

Reference T0 : BASE + representation C (le reranker lit C pour un chunk avec tableau, eval/table_rerank.py).
Pour chaque question et chaque societe citee (comme src.search.retrieve) :
    - retriever general : RRF de BM25 et kNN BGE-M3 sur cac40_bgem3 (= BASE) ;
    - Table Retriever : RRF de BM25 et kNN BGE-M3 sur cac40_tables (texte de recherche C, ou B en repli) ;
    - nouveaux candidats : resultats du Table Retriever absents des 20 premiers du retriever general ;
    - quota Q : les 20 − Q premiers du retriever general + les Q premiers nouveaux candidats (20 au total) ;
    - reranker (C pour un chunk avec tableau, chunk original sinon), top 10.
Combinaison (Q, w) : score = 1 / (60 + rang reranker) + w / (60 + rang dans le retriever d'origine)
(rang general pour un candidat general, rang dans le Table Retriever pour un nouveau candidat).
Metriques sur le chunk original. Les quotas et poids sont choisis sur ces 178 questions (optimiste) ;
le jeu de test independant n'est pas touche. Aucun appel API, aucune reindexation, pipeline inchangee.

    python -m eval.table_quota
"""

from __future__ import annotations

import json
import logging

import numpy as np

from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from eval import rag_eval as ev
from eval import table_rerank as trr
from eval.context_ab import paired_boot
from eval.table_index_eval import lists_for, query_vectors, wfuse
from src import table_repr as tr
from src.config import RRF_K

QUOTAS = [0, 2, 3, 5, 7]
MIX = [0.5, 1.0]
OUT = trr.OUT


def candidates(gen: list[dict], tab: list[dict], q: int, depth: int = qt.DEPTH) -> list[tuple[str, str, int]]:
    """(id, source, rang dans la source) : 20 − q generaux puis q nouveaux du Table Retriever."""
    top = [h["id"] for h in gen[:depth]]
    new = [(i, r) for r, i in enumerate((h["id"] for h in tab), 1) if i not in top][:q]
    return [(i, "général", r) for r, i in enumerate(top[:depth - len(new)], 1)] + [(i, "tableaux", r) for i, r in new]


def mix_order(cands: list[tuple[str, str, int]], scores: dict[str, float], w: float, k: int = RRF_K) -> list[str]:
    """Combinaison du rang reranker et du rang d'origine ; w = 0 : ordre du reranker seul."""
    rr = {i: r for r, i in enumerate(sorted((c[0] for c in cands), key=lambda i: -scores[i]), 1)}
    s = {i: 1 / (k + rr[i]) + w / (k + r) for i, _, r in cands}
    return sorted(s, key=lambda i: (-s[i], rr[i]))


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer"}
    rA = qt.Reranker()
    rC = qt.Reranker(path=qt.CACHE / f"rerank_v2m3_tabC_{tr.VERSION}.jsonl", seed=False)
    base = qt.run_config("BASE", list(anns.values()), rA)
    chunks, tables = trr.load_chunks(), trr.load_tables()
    vecs = query_vectors([a["question"] for a in anns.values()])
    lists = {i: lists_for(a["question"], vecs[a["question"]], base[i]["companies"])[0] for i, a in anns.items()}
    ids = {h["id"] for L in lists.values() for g in L for x in g["gen"] + g["tab"] for h in x[:qt.DEPTH]}
    reps, _ = trr.representations(chunks, tables, sorted(ids))
    meta = lambda i: {"id": i, "company": chunks[i]["company"], "pages": chunks[i]["pages"], "text": chunks[i]["text"]}

    def scores(question: str, cand_ids: list[str]) -> dict[str, float]:
        hits = [meta(i) for i in cand_ids]
        changed = [h for h in hits if trr.text_of("C", h, reps, {}) != h["text"]]
        same = [h for h in hits if h not in changed]
        s = dict(zip([h["id"] for h in same], rA.scores(question, same)))
        s |= dict(zip([h["id"] for h in changed], rC.scores(question, [{**h, "text": trr.text_of("C", h, reps, {})} for h in changed])))
        return s

    names = [f"Q{q}" for q in QUOTAS] + [f"Q{q} mix {w:g}" for q in QUOTAS for w in MIX]
    runs = {n: {} for n in names}
    same_t0, added = 0, {q: [] for q in QUOTAS}
    for i, a in anns.items():
        per = {n: [] for n in names}
        tops, pools = {q: [] for q in QUOTAS}, []
        for g in lists[i]:
            gen = wfuse([(1.0, g["gen"][0]), (1.0, g["gen"][1])])
            tab = wfuse([(1.0, g["tab"][0]), (1.0, g["tab"][1])])
            pools.append([meta(h["id"]) for h in gen])
            for q in QUOTAS:
                cands = candidates(gen, tab, q)
                added[q].append(sum(c[1] == "tableaux" for c in cands))
                tops[q] += [meta(c[0]) for c in cands]
                sc = scores(a["question"], [c[0] for c in cands])
                per[f"Q{q}"].append([meta(x) for x in mix_order(cands, sc, 0.0)])
                for w in MIX:
                    per[f"Q{q} mix {w:g}"].append([meta(x) for x in mix_order(cands, sc, w)])
        if [h["id"] for h in tops[0]] == [h["id"] for h in base[i]["top"]]:
            same_t0 += 1
        pool = [h for p in pools for h in p]
        for n in names:
            q = int(n.split()[0][1:])
            runs[n][i] = {"final": tg.final_of(per[n]), "top": tops[q], "pool": pool}
    runs["A (BASE)"] = {i: base[i] for i in anns}
    sc = {n: {i: qt.question_scores(anns[i], r[i]) for i in anns} for n, r in runs.items()}
    order = ["A (BASE)"] + names
    metrics = trr.MAIN + ["Pool Recall@20"]

    def table(ids: list[str], pairs: list[tuple[str, str]]) -> list[str]:
        L = ["| Config | " + " | ".join(metrics) + " |", "|---|" + "---|" * len(metrics)]
        L += [f"| {n} | " + " | ".join(trr.value([sc[n][i] for i in ids], m) for m in metrics) + " |" for n in order]
        L += ["", "| Écart (pts) [IC 95 %] | " + " | ".join(trr.MAIN) + " |", "|---|" + "---|" * len(trr.MAIN)]
        for x, y in pairs:
            L.append(f"| {x} − {y} | " + " | ".join(
                trr.pts(paired_boot([sc[y][i] for i in ids], [sc[x][i] for i in ids], *trr.METRIC[m][1:])) for m in trr.MAIN) + " |")
        return L

    pairs = [(n, "Q0") for n in names if n != "Q0"] + [("Q0", "A (BASE)")]
    short = [(f"Q{q}", "Q0") for q in QUOTAS[1:]] + [(f"Q{q} mix {w:g}", "Q0") for q in QUOTAS for w in MIX]
    L = ["# Quota du Table Retriever parmi les 20 candidats du reranker (178 questions)", "",
         "Référence **Q0 = T0** : BASE + représentation C pour le reranker. QN : les 20 − N premiers du retriever "
         "général + les N premiers nouveaux candidats du Table Retriever (`cac40_tables`, absents des 20 premiers "
         "du retriever général). « mix w » : score = 1/(60 + rang reranker) + w/(60 + rang dans le retriever "
         "d'origine). Reranker : C pour un chunk avec tableau, chunk original sinon ; top 10 ; métriques sur le "
         f"chunk original. Écarts appariés, IC 95 % par bootstrap ({ev.N_BOOT} tirages). Quotas et poids choisis "
         "sur ces 178 questions : le meilleur réglage est optimiste. Jeu de test indépendant non touché.", "",
         f"- Contrôle : candidats de Q0 = candidats de BASE pour {same_t0} / {len(anns)} questions.",
         "- Nouveaux candidats réellement ajoutés (par recherche de société, moyenne) : "
         + " ; ".join(f"Q{q} {np.mean(added[q]):.2f}" for q in QUOTAS[1:]) + ".",
         f"- Paires reclassées nouvelles : A {rA.computed}, C {rC.computed}.", "",
         f"## Global ({len(anns)} questions)", ""] + table(list(anns), pairs)
    rest = [i for i in anns if ev.question_level(anns[i]) not in tg.LEVELS]
    L += ["", f"## Hors 40 ({len(rest)} questions)", ""] + table(rest, short)
    for lev in dict.fromkeys(ev.question_level(a) for a in anns.values()):
        sub = [i for i in anns if ev.question_level(anns[i]) == lev]
        L += ["", f"## {lev} ({len(sub)} questions)", ""] + table(sub, short)
    L += ["", "## Questions qui bougent (contexte complet, contre Q0)", ""]
    for n in names[1:]:
        up = [i for i in anns if sc[n][i]["complete"] and not sc["Q0"][i]["complete"]]
        down = [i for i in anns if sc["Q0"][i]["complete"] and not sc[n][i]["complete"]]
        L.append(f"- {n} : gagné {len(up)} ({', '.join(up) or '—'}) ; perdu {len(down)} ({', '.join(down) or '—'}).")
    (OUT / "quota.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (OUT / "scores_quota.json").write_text(json.dumps({"quotas": QUOTAS, "mix": MIX, "scores": sc}, ensure_ascii=False), encoding="utf-8")
    print(f"-> results/table_repr/quota.md ; paires calculées A {rA.computed}, C {rC.computed}")


if __name__ == "__main__":
    main()
