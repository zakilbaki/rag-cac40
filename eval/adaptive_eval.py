"""Evaluation du RAG adaptatif (src/graph.py) sur les questions de developpement, en reprenant le cache v4.

Le 1er passage du graphe reprend la generation v4 (`q2_v2`) quand le retrieval en direct donne les memes 10 extraits
(sauf clarification : affirmations non conservees, question regeneree). Un jugement v4 est repris quand la reponse
finale est identique sur tout ce que lit le juge (statut, motif, texte, affirmations, extraits transmis).
Ensuite : juge et metriques par eval.rag_eval.

    RAG_ADAPTIVE=true python -m eval.adaptive_eval --run adaptive_v1
    RAG_ADAPTIVE=true python -m eval.rag_eval --run adaptive_v1 --all --phases judge metrics
"""

from __future__ import annotations

import argparse
import logging

from eval import rag_eval as ev
from src import graph
from src.config import RAG_ADAPTIVE

JUDGED = ("status", "reason", "answer", "claims", "retrieved")  # champs lus par le juge


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", default="adaptive_v2")
    ap.add_argument("--base", default="q2_v2")
    args = ap.parse_args()
    if not RAG_ADAPTIVE:
        raise SystemExit("lancer avec RAG_ADAPTIVE=true (cle de cache distincte)")
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    anns = ev.load_annotations()
    base = {r["id"]: r for r in ev.read_jsonl(ev.OUT / args.base / "generations.jsonl").values()}
    base_j = {r["id"]: r for r in ev.read_jsonl(ev.OUT / args.base / "judgments.jsonl").values()}
    seed = {r["question"]: r for r in base.values()}
    run = ev.OUT / args.run
    gens = ev.generate(anns, run, answer_fn=lambda q, llm=None, retrieve_fn=None: graph.answer(
        q, llm=llm, deps=graph.Deps(seed=seed)))
    have = {r["id"] for r in ev.read_jsonl(run / "judgments.jsonl").values()}
    reused = 0
    for a in anns:
        i, g, b = a["id"], gens[a["id"]], base.get(a["id"])
        j = base_j.get(i)
        if i in have or not b or not j or any(g.get(k) != b.get(k) for k in JUDGED):
            continue
        answered = g["status"] in ("answer", "partial")
        need_facts = a["expected"] == "answer" or answered
        key = ev.digest([i, ev.JUDGE_VERSION, ev.JUDGE_MODEL, g["key"], a["key_facts"], need_facts, answered])
        ev.append_jsonl(run / "judgments.jsonl", {**j, "key": key, "reused_from": args.base})
        reused += 1
    first = [t for g in gens.values() for t in g.get("trace", []) if t["noeud"] == "generer" and t["passage"] == 1]
    print(f"generations {len(gens)} ; 1er passage repris du cache {sum(t['cache'] for t in first)} ; "
          f"jugements repris {reused}")


if __name__ == "__main__":
    main()
