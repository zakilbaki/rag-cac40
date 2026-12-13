"""Controle de la representation C (src/table_repr.py) sur les 178 questions avec reponse, retrieval seul.

Meme protocole que eval/table_rerank.py : memes 20 candidats que BASE, meme reranker, top 10 ; seuls les chunks
avec tableau changent de texte ; cache de C partage avec cet essai (.cache/qt/rerank_v2m3_tabC_<version>.jsonl).
Configs : A (BASE), RRF (sans reranker), C. Aucun appel API, aucune reindexation.

    python -m eval.table_rerank_all
"""

from __future__ import annotations

import json
import logging

from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from eval import rag_eval as ev
from eval import table_rerank as trr
from src import table_repr as tr

CONFIGS = ["A", "RRF", "C"]
PAIRS = [("C", "A"), ("RRF", "A"), ("C", "RRF")]


def runs(anns: dict, base: dict, hits: dict, reps: dict, rerankers: dict) -> dict:
    out = {c: {} for c in CONFIGS}
    for i, a in anns.items():
        groups = tg.by_company([hits[h["id"]] for h in base[i]["top"]], base[i]["companies"])
        for c in CONFIGS:
            g = groups if c == "RRF" else [
                trr.ranked(a["question"], grp, rerankers["A"], rerankers.get(c), lambda h, c=c: trr.text_of(c, h, reps, {}))
                for grp in groups]
            out[c][i] = {"final": tg.final_of(g), "top": base[i]["top"], "pool": base[i]["pool"], "groups": g}
    return out


def table(scores: dict, ids: list[str]) -> list[str]:
    L = ["| Config | " + " | ".join(trr.MAIN) + " |", "|---|" + "---|" * len(trr.MAIN)]
    L += [f"| {c} | " + " | ".join(trr.value([scores[c][i] for i in ids], m) for m in trr.MAIN) + " |" for c in CONFIGS]
    return L + [""] + trr.diff_table(scores, PAIRS, ids)


def moved(scores: dict, anns: dict) -> list[str]:
    ids = list(anns)
    L = []
    for name, key in (("contexte complet", "complete"), ("Page Recall", "page_recall"), ("valeurs trouvées", "value_found")):
        up = [i for i in ids if scores["C"][i][key] > scores["A"][i][key]]
        down = [i for i in ids if scores["C"][i][key] < scores["A"][i][key]]
        L.append(f"- C contre A, {name} : en hausse {len(up)} ({', '.join(up) or '—'}) ; "
                 f"en baisse {len(down)} ({', '.join(down) or '—'}).")
    return L


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer"}
    levels = list(dict.fromkeys(ev.question_level(a) for a in anns.values()))
    rerankers = {"A": qt.Reranker(), "C": qt.Reranker(path=qt.CACHE / f"rerank_v2m3_tabC_{tr.VERSION}.jsonl", seed=False)}
    base = qt.run_config("BASE", list(anns.values()), rerankers["A"])
    ids = list(dict.fromkeys(h["id"] for i in anns for h in base[i]["top"]))
    hits, chunks, tables = tg.fetch_hits(ids), trr.load_chunks(), trr.load_tables()
    assert all(hits[i]["text"] == chunks[i]["text"] for i in ids), "index et data/chunks.jsonl divergent"
    reps, _ = trr.representations(chunks, tables, ids)
    r = runs(anns, base, hits, reps, rerankers)
    cons = sum([h["id"] for h in r["A"][i]["final"]] == [h["id"] for h in base[i]["final"]] for i in anns)
    scores = {c: {i: qt.question_scores(anns[i], r[c][i]) for i in anns} for c in CONFIGS}
    same = sum([h["id"] for h in r["C"][i]["final"]] == [h["id"] for h in r["A"][i]["final"]] for i in anns)
    sc = [x["status"]["C"] for x in reps.values()]
    L = [f"# Représentation C sur les {len(anns)} questions avec réponse", "",
         f"Même protocole que `report.md` (40 questions) : {qt.DEPTH} candidats de BASE, même reranker, top {qt.SIZE}. "
         f"Seuls les chunks avec tableau changent de texte (C, version `{tr.VERSION}`). Écarts appariés en points, "
         f"IC 95 % par bootstrap ({ev.N_BOOT} tirages). Les 40 questions tableau et multi-hop sont incluses "
         "(déjà vues pendant la mise au point) ; la ligne « hors 40 » les exclut.", "",
         f"- Contrôle : A recalculée = BASE pour {cons} / {len(anns)} questions.",
         f"- Chunks avec tableau parmi les candidats : {len(reps)} ; C transformé {sc.count('transformé')}, "
         f"partiel {sc.count('partiel')}, repli {sc.count('repli')}, sans tableau reconnu {sc.count('sans tableau reconnu')}.",
         f"- Top 10 identique à A (même ordre) avec C : {same} / {len(anns)} questions.", "",
         f"## Global ({len(anns)} questions)", ""] + table(scores, list(anns))
    rest = [i for i in anns if ev.question_level(anns[i]) not in tg.LEVELS]
    L += ["", f"## Hors 40 (questions non utilisées pour la mise au point, {len(rest)})", ""] + table(scores, rest)
    for lev in levels:
        sub = [i for i in anns if ev.question_level(anns[i]) == lev]
        L += ["", f"## {lev} ({len(sub)} questions)", ""] + table(scores, sub)
    L += ["", "## Questions qui bougent", ""] + moved(scores, anns)
    trr.OUT.mkdir(parents=True, exist_ok=True)
    (trr.OUT / "all178.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (trr.OUT / "scores_178.json").write_text(json.dumps({"consistency": cons, "scores": scores}, ensure_ascii=False, indent=1),
                                             encoding="utf-8")
    print(f"-> results/table_repr/all178.md ; paires calculées C : {rerankers['C'].computed}")


if __name__ == "__main__":
    main()
