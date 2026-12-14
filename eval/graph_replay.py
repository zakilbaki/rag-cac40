"""Ce que les sorties v4 en cache permettent de rejouer dans le graphe adaptatif (aucun appel API).

Pour chaque generation d'un run (par defaut q2_v2, baseline v4) : decision du noeud evaluer au premier passage,
et informations disponibles pour la suite. Les affirmations retirees lors d'une clarification ne sont pas
conservees dans le cache : elles ne sont pas reconstruites, la question doit etre regeneree.
Mesure aussi les indices de societe (src/cues.py) sur les questions sans societe citee.

    python -m eval.graph_replay --run q2_v2   # ecrit results/rag_eval/q2_v2/graph_replay.md
"""

from __future__ import annotations

import argparse
from collections import Counter

from eval import rag_eval as ev
from src import graph
from src.cues import question_cues

NEEDED = ["question", "companies", "retrieved", "status", "model_status", "claims", "rejected_claims", "reason"]


def first_decision(g: dict) -> str:
    if g["status"] == "clarify":
        return "clarifier"
    if g["status"] == "answer" and not g["rejected_claims"]:
        return "fin"
    return "rechercher"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", default="q2_v2")
    args = ap.parse_args()
    gens = {r["id"]: r for r in ev.read_jsonl(ev.OUT / args.run / "generations.jsonl").values()}
    anns = {a["id"]: a for a in ev.load_annotations()}
    missing = Counter(k for g in gens.values() for k in NEEDED if k not in g)
    dec = Counter(first_decision(g) for g in gens.values())
    by_exp = Counter((anns[i]["expected"], first_decision(g)) for i, g in gens.items())
    clar = [g for g in gens.values() if g["status"] == "clarify"]
    code_rule = sum(g["model_status"] in ("answer", "partial") for g in clar)
    L = [f"# Rejeu du graphe adaptatif depuis `{args.run}` (sans appel API)", "",
         f"- Générations : {len(gens)} ; champs nécessaires absents : {dict(missing) or 'aucun'}.",
         "- Le premier passage du graphe appelle `src.rag.generate` sur le même contexte que v4 (même retrieval, même "
         "prompt, même contrôle) : la sortie v4 en cache est son premier passage, sauf `verified_claims`.", "",
         "| Décision d'`evaluer` au premier passage | questions | attendu answer | attendu abstain | rejouable depuis le cache |",
         "|---|---|---|---|---|"]
    note = {"fin": "oui : réponse finale = sortie v4",
            "rechercher": "oui pour le 1er passage (contexte : ids et pages ; textes relus dans l'index ; affirmations "
                          "vérifiées gardées) ; la suite demande 1 reformulation et 1 génération",
            "clarifier": "non : affirmations vérifiées retirées du cache (et motif du modèle remplacé si la règle du "
                         "code a décidé) ; question à régénérer"}
    for d in ("fin", "rechercher", "clarifier"):
        L.append(f"| {d} | {dec[d]} | {by_exp[('answer', d)]} | {by_exp[('abstain', d)]} | {note[d]} |")
    L += ["", f"Clarifications : {len(clar)}, dont {code_rule} décidées par la règle du code (le modèle avait répondu) "
          f"et {len(clar) - code_rule} demandées par le modèle. Aucune n'a conservé d'affirmation.",
          "", f"Appels LLM maximum pour une évaluation complète du graphe : {dec['rechercher']} × 2 (reformulation, "
          f"génération) + {dec['clarifier']} régénérations, plus le juge ; le reste vient du cache.", ""]
    # indices de societe
    no_comp = [a for a in anns.values() if not gens.get(a["id"], {}).get("companies") and a["id"] in gens]
    c = Counter()
    for a in no_comp:
        cues = question_cues(a["question"])
        one = next(iter(cues)) if len(cues) == 1 else None
        if a["accept_clarify"]:
            c["ambiguë, un seul indice (désambiguïsée à tort si seul)"] += one is not None
            c["ambiguë, pas d'indice unique"] += one is None
        else:
            c["non ambiguë, bon indice"] += one == a["company"]
            c["non ambiguë, mauvais indice"] += one is not None and one != a["company"]
            c["non ambiguë, pas d'indice"] += one is None
    L += [f"## Indices de société dans la question ({len(no_comp)} questions sans société citée, seuil {graph.question_cues.__defaults__[1]})", "",
          "| Cas | questions |", "|---|---|"] + [f"| {k} | {v} |" for k, v in c.items()]
    L += ["", "Mesure sur les questions de développement : le seuil n'est pas validé sur des questions indépendantes. "
          "Le graphe ne cadre la réponse que si l'indice et les affirmations vérifiées désignent la même société."]
    out = ev.OUT / args.run / "graph_replay.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
