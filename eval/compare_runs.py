"""Tableau comparatif des metriques de deux runs d'evaluation RAG (aucun appel API).

    python -m eval.compare_runs full full_v3     # ecrit results/rag_eval/full_v3/comparison_full_full_v3.md
"""

from __future__ import annotations

import argparse
import json

from eval import rag_eval as ev

ROWS = [
    ("Correctness (faits)", lambda m: m["correctness_facts"]),
    ("Correctness (questions)", lambda m: m["correctness_questions"]),
    ("Completeness (A, abstention = 0)", lambda m: m["completeness"]),
    ("Completeness (répondues)", lambda m: m["completeness_answered"]),
    ("Faithfulness", lambda m: m["faithfulness"]),
    ("Answer Relevancy", lambda m: m["relevancy"]),
    ("Citation Recall", lambda m: m["citation_recall"]),
    ("Citation Precision", lambda m: m["citation_precision"]),
    ("Abstention Recall (U)", lambda m: m["abstention"]["recall"]),
    ("Abstention Precision", lambda m: m["abstention"]["precision"]),
]
COUNTS = [
    ("Affirmations supplémentaires fausses / non vérifiables",
     lambda m: f"{m['extra_claims']['wrong']} / {m['extra_claims']['unverifiable']}"),
    ("Faits requis dans le contexte (juge)", lambda m: ev.fmt(m["retrieval"]["required_facts_in_context_judge"])),
    ("Verdicts oubliés par le juge", lambda m: str(m["judge_missing_verdicts"])),
    ("Valeur présente mais fait non correct (diagnostic)",
     lambda m: f"{m['presence_vs_judge']['present_but_not_correct']} sur {m['presence_vs_judge']['value_present']}"),
    ("Tokens juge (entrée / sortie)", lambda m: f"{ev.fmt(m['tokens']['judge']['input']['total'], False)} / "
                                                f"{ev.fmt(m['tokens']['judge']['output']['total'], False)}"),
]


def table(a: dict, b: dict, name_a: str, name_b: str) -> list[str]:
    L = [f"| Métrique | {name_a} | {name_b} | écart |", "|---|---|---|---|"]
    for label, get in ROWS:
        x, y = get(a), get(b)
        diff = f"{(y['value'] - x['value']) * 100:+.0f} pts" if x["value"] is not None and y["value"] is not None else "—"
        L.append(f"| {label} | {ev.fmt_boot(x)} | {ev.fmt_boot(y)} | {diff} |")
    L += [f"| {label} | {get(a)} | {get(b)} | |" for label, get in COUNTS]
    return L


def failures(res: dict) -> dict:
    out = {}
    for cat in res["metrics"].get("failure_categories", {}).values():
        out[cat] = out.get(cat, 0) + 1
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_a")
    ap.add_argument("run_b")
    args = ap.parse_args()
    ra = json.loads((ev.OUT / args.run_a / "metrics.json").read_text(encoding="utf-8"))
    rb = json.loads((ev.OUT / args.run_b / "metrics.json").read_text(encoding="utf-8"))
    L = [f"# Comparaison `{args.run_a}` / `{args.run_b}`", "",
         "Mêmes générations et mêmes contextes (cache) ; seuls le prompt du juge et l'annotation u-sch-19 changent. "
         "Métriques indicatives : pas de validation humaine.", "", "## Global", ""]
    L += table(ra["metrics"], rb["metrics"], args.run_a, args.run_b)
    for s in ev.SETS:
        if s in ra.get("by_set", {}) and s in rb.get("by_set", {}):
            L += ["", f"## {ev.SETS[s].capitalize()}", ""] + table(ra["by_set"][s], rb["by_set"][s], args.run_a, args.run_b)
    fa, fb = failures(ra), failures(rb)
    L += ["", "## Catégories d'échec", "", f"| Catégorie | {args.run_a} | {args.run_b} |", "|---|---|---|"]
    L += [f"| {c} | {fa.get(c, 0)} | {fb.get(c, 0)} |" for c in sorted(set(fa) | set(fb))]
    out = ev.OUT / args.run_b / f"comparison_{args.run_a}_{args.run_b}.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
