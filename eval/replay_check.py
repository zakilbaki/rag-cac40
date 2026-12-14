"""Rejoue le controle du code (src/rag.check) sur les sorties du modele deja generees, sans appel API.

La sortie du modele est reconstruite a partir d'une generation en cache : statut et reponse du modele,
affirmations retenues et rejetees (texte, type, calcul, etiquettes des sources), chunks transmis relus dans
l'index. Les clarifications ne gardent pas leurs affirmations : elles ne sont pas rejouees. Controle v1 (reference) puis v2 (src/numeric.py) ; la v1 doit redonner le statut enregistre.

    python -m eval.replay_check --run full_v3
"""

from __future__ import annotations

import argparse
import json

from eval import rag_eval as ev
from src import rag


def model_output(gen: dict) -> rag.RAGOutput:
    claims = [rag.Claim(statement=c["statement"], sources=[s["label"] for s in c["sources"]], kind=c["kind"],
                        calculation=c["calculation"]) for c in gen["claims"] + gen.get("rejected_claims", [])]
    return rag.RAGOutput(status=gen.get("model_status") or gen["status"], answer=gen.get("model_answer") or gen["answer"],
                         claims=claims, reason=gen.get("reason") or "")


def hits_of(gen: dict, texts: dict) -> list[dict]:
    return [{"id": r["chunk_id"], "company": r["company"], "pages": r["pages"], "page": r["pages"][0],
             "score": r["score"], "chunk": texts[r["chunk_id"]]["chunk"]} for r in gen["retrieved"]]


def replay(gens: dict, fetch=ev.fetch_chunks) -> list[dict]:
    texts = fetch(sorted({r["chunk_id"] for g in gens.values() for r in g["retrieved"]}))
    rows = []
    for i, g in sorted(gens.items()):
        if not g["retrieved"] or g.get("model_status") is None or g["status"] == "clarify":
            continue  # clarification : affirmations non conservees, sortie du modele non reconstructible
        o, h = model_output(g), hits_of(g, texts)
        v1 = rag.check(o, h, g["companies"], g["question"], version="v1")
        v2 = rag.check(o, h, g["companies"], g["question"], version="v2")
        rows.append({"id": i, "stored": g["status"], "v1": v1["status"], "v2": v2["status"],
                     "rejected_v1": [c["rejected_because"] for c in v1["rejected_claims"]],
                     "rejected_v2": [c["rejected_because"] for c in v2["rejected_claims"]],
                     "recovered": [c["statement"] for c in v2["claims"]
                                   if c["statement"] not in {x["statement"] for x in v1["claims"]}]})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", default="full_v3")
    args = ap.parse_args()
    run = ev.OUT / args.run
    gens = {r["id"]: r for r in ev.read_jsonl(run / "generations.jsonl").values()}
    rows = replay(gens)
    scores = {s["id"]: s for s in json.loads((run / "metrics.json").read_text(encoding="utf-8"))["scores"]}
    fails = json.loads((run / "metrics.json").read_text(encoding="utf-8"))["metrics"]["failure_categories"]
    same = sum(r["v1"] == r["stored"] for r in rows)
    changed = [r for r in rows if r["v1"] != r["v2"] or r["rejected_v1"] != r["rejected_v2"]]
    L = [f"# Contrôle numérique v1 contre v2, rejoué sur `{args.run}` (sans appel API)", "",
         f"- Générations rejouées : {len(rows)} (clarifications exclues : affirmations non conservées) ; v1 rejouée = statut enregistré : {same} / {len(rows)}.",
         f"- Affirmations rejetées : v1 {sum(len(r['rejected_v1']) for r in rows)}, v2 {sum(len(r['rejected_v2']) for r in rows)}.",
         f"- Réponses dont le contrôle change : **{len(changed)}**.", "",
         "| Question | statut v1 → v2 | catégorie d'échec (baseline) | affirmations récupérées | rejets restants (v2) |",
         "|---|---|---|---|---|"]
    for r in changed:
        L.append(f"| {r['id']} | {r['v1']} → {r['v2']} | {fails.get(r['id'], 'réussite' if not ev.is_failure(scores[r['id']]) else '—')} | "
                 + "<br>".join(x[:110] for x in r["recovered"]) + " | " + ("<br>".join(r["rejected_v2"]) or "—") + " |")
    L += ["", "Le statut v2 est celui que le code aurait donné ; la qualité de ces réponses (faits corrects, "
          "complétude) n'est pas rejugée ici."]
    out = ev.OUT / args.run / "replay_check.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:6]))
    print(f"-> {out.relative_to(ev.ROOT)}")


if __name__ == "__main__":
    main()
