"""Reprend dans un run rag_eval des generations deja faites ailleurs, si tout est strictement identique.

Conditions, par question : meme prompt systeme, meme modele, meme controle numerique, et le retrieval en direct
(options de l'environnement, ex. TABLE_RETRIEVER=true) renvoie les memes 10 chunks dans le meme ordre et les memes
societes. La generation est alors recopiee avec la cle du run cible ; son jugement (meme juge, meme version)
aussi. Le temps de retrieval est celui mesure ici, en direct (la source avait un retrieval impose).
Les questions deja presentes dans le run cible ne sont pas touchees.

    TABLE_RETRIEVER=true NUMERIC_CHECK=v2 RAG_PROMPT=v2 python -m eval.reuse_gens gen_tables/Q2_v2 q2_v2
"""

from __future__ import annotations

import argparse
import time

from eval import rag_eval as ev


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("target")
    args = ap.parse_args()
    from src import search

    src, dst = ev.OUT / args.source, ev.OUT / args.target
    cfg = ev.gen_config()
    anns = {a["id"]: a for a in ev.load_annotations()}
    gens = {r["id"]: r for r in ev.read_jsonl(src / "generations.jsonl").values()}
    juds = {r["id"]: r for r in ev.read_jsonl(src / "judgments.jsonl").values()}
    done = {r["id"] for r in ev.read_jsonl(dst / "generations.jsonl").values()}
    same_cfg = lambda c: {k: v for k, v in c.items() if k != "tables"} == {k: v for k, v in cfg.items() if k != "tables"}
    stats = {"reprises": 0, "deja_la": 0, "contexte_different": 0, "config_differente": 0}
    for i, g in sorted(gens.items()):
        if i in done:
            stats["deja_la"] += 1
            continue
        if not same_cfg(g["config"]):
            stats["config_differente"] += 1
            continue
        t0 = time.perf_counter()
        r = search.retrieve(g["question"], size=len(g["retrieved"]))
        t_ret = (time.perf_counter() - t0) * 1000
        if [h["id"] for h in r["hits"]] != [x["chunk_id"] for x in g["retrieved"]] or r["companies"] != g["companies"]:
            stats["contexte_different"] += 1
            continue
        key = ev.digest([i, anns[i]["question"], cfg, None])
        row = {**g, "key": key, "config": cfg, "reused_from": args.source,
               "timings_ms": {**g["timings_ms"], "retrieval": t_ret, **r.get("timings_ms", {})}}
        ev.append_jsonl(dst / "generations.jsonl", row)
        j = juds.get(i)
        if j and (j.get("judge_model"), j.get("judge_version")) == (ev.JUDGE_MODEL, ev.JUDGE_VERSION):
            ann = anns[i]
            answered = row["status"] in ("answer", "partial")
            need_facts = ann["expected"] == "answer" or answered
            jkey = ev.digest([i, ev.JUDGE_VERSION, ev.JUDGE_MODEL, key, ann["key_facts"], need_facts, answered])
            ev.append_jsonl(dst / "judgments.jsonl", {**j, "key": jkey, "reused_from": args.source})
        stats["reprises"] += 1
    print(stats)


if __name__ == "__main__":
    main()
