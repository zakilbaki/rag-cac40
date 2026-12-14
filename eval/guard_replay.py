"""Rejoue sans appel API les gardes v2 du graphe (src/graph.py) sur un run adaptatif v1 deja juge.

Seules deux decisions changent entre v1 et v2, et toutes deux se recalculent avec le code du graphe :
- `weak_first_pass` : une abstention v4 sur un premier contexte faible n'est plus relancee ; la sortie est alors
  la generation v4 (`q2_v2`, 1er passage repris du cache en v1) et son jugement v4 ;
- `select_best` : quand v1 a retenu la nouvelle reponse, on refait le choix entre le 1er passage v4 et cette
  reponse ; le statut ne monte plus sans extrait nouveau. Le juge ne voit pas le statut d'une reponse
  (answer et partial affichent les memes affirmations) : le jugement v1 est repris.
Les autres questions sont recopiees de v1. Cles de cache v2 : la commande d'evaluation reprend ces lignes.

    RAG_ADAPTIVE=true python -m eval.guard_replay
    RAG_ADAPTIVE=true python -m eval.rag_eval --run adaptive_v2 --all --phases metrics
"""

from __future__ import annotations

import argparse
from collections import Counter

from eval import rag_eval as ev
from src import graph


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", default="adaptive_v1")
    ap.add_argument("--base", default="q2_v2")
    ap.add_argument("--run", default="adaptive_v2")
    args = ap.parse_args()
    cfg = ev.gen_config()
    if cfg.get("adaptive") != "v2":
        raise SystemExit("lancer avec RAG_ADAPTIVE=true")
    load = lambda run, name: {r["id"]: r for r in ev.read_jsonl(ev.OUT / run / f"{name}.jsonl").values()}
    gens, juds = load(args.source, "generations"), load(args.source, "judgments")
    base, base_j = load(args.base, "generations"), load(args.base, "judgments")
    anns = {a["id"]: a for a in ev.load_annotations()}
    out = ev.OUT / args.run
    if (out / "generations.jsonl").exists():
        raise SystemExit(f"{out} existe deja")
    stats, changed = Counter(), []
    for i, g in sorted(gens.items()):
        first = next(t for t in g["trace"] if t["noeud"] == "generer")
        relaunched = any(t["noeud"] == "reformuler" for t in g["trace"])
        row, j = g, juds.get(i)  # pas de jugement : abstention sur question sans reponse
        if relaunched and first["cache"]:
            b = base[i]
            hits = [{"score": r["score"], "rrf_score": 0.0} for r in b["retrieved"]]  # scores reranker du 1er passage
            top = graph.weak_first_pass(b, hits)
            choice = [t for t in g["trace"] if t["noeud"] == "generer"][-1]
            if top is not None:
                trace = g["trace"][:4] + [{**g["trace"][3], "decision": "fin",
                                           "motif": f"abstention, contexte faible (score {top:.2f}) : pas de relance"}]
                row = {**b, "adaptive": {**g["adaptive"], "passages": 1, "budget": {"llm": 1, "searches": 1,
                                                                                   "reranks": 1}, "requetes": []},
                       "trace": trace[:3] + trace[4:] + [g["trace"][-1]]}
                j = base_j.get(i)
                stats["sans relance (contexte faible)"] += 1
                changed.append(f"{i} : relance supprimée (score {top:.2f}), statut {b['status']}")
            elif choice.get("choix") == "nouvelle":
                prev = {**b, "claims": b["claims"]}
                best, info = graph.select_best(prev, g, {r["chunk_id"] for r in b["retrieved"]})
                if best["status"] != g["status"]:
                    # meme regle que le noeud evaluer : passage 2, statut non « answer » -> fin, budget atteint
                    last = {**g["trace"][-2], "decision": "fin", "motif": "budget atteint"}
                    row = {**g, "status": best["status"], "reason": best["reason"], "trace": [
                        {**t, **info, "statut_retenu": best["status"]} if t is choice else t
                        for t in g["trace"][:-2]] + [last, g["trace"][-1]]}
                    stats["statut garde"] += 1
                    changed.append(f"{i} : {g['status']} -> {best['status']} (aucun extrait nouveau cité)")
        if row is g:
            stats["recopiées de v1"] += 1
        key = ev.digest([i, anns[i]["question"], cfg, None])
        row = {**row, "key": key, "config": cfg, "reused_from": args.source}
        ev.append_jsonl(out / "generations.jsonl", row)
        answered = row["status"] in ("answer", "partial")
        need_facts = anns[i]["expected"] == "answer" or answered
        jkey = ev.digest([i, ev.JUDGE_VERSION, ev.JUDGE_MODEL, key, anns[i]["key_facts"], need_facts, answered])
        if j:
            ev.append_jsonl(out / "judgments.jsonl", {**j, "key": jkey, "reused_from": args.source})
    print(dict(stats))
    print("\n".join(changed))


if __name__ == "__main__":
    main()
