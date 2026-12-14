"""Tableau comparatif des metriques de deux runs d'evaluation RAG (aucun appel API).

    python -m eval.compare_runs full full_v3     # ecrit results/rag_eval/full_v3/comparison_full_full_v3.md
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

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


def by_level(run: str, annotations=ev.ANNOTATIONS) -> dict:
    """Metriques par categorie recalculees depuis le cache d'un run (runs anterieurs a cette section)."""
    d = ev.OUT / run
    anns = {a["id"]: a for a in ev.load_annotations(Path(annotations))}
    gens = {r["id"]: r for r in ev.read_jsonl(d / "generations.jsonl").values()}
    juds = {r["id"]: r for r in ev.read_jsonl(d / "judgments.jsonl").values()}
    return {lvl: ev.compute_metrics({i: a for i, a in anns.items() if ev.question_level(a) == lvl}, gens, juds,
                                    legacy=ev.legacy_pages())["metrics"] for lvl in ev.LEVELS}


def verdict(s: dict) -> str:
    """Verdict d'une question pour la liste des changements (le decoupage en enonces peut changer : on compte les non prouves)."""
    if not s["answered"]:
        return f"non répondue ({s['status']})"
    return (f"{'correcte' if s['question_correct'] else 'non correcte'}, {s['req_correct']}/{s['n_required']} requis, "
            f"{s['incorrect']} faux, {s['statements'] - s['supported']} énoncé(s) non prouvé(s)")


def changes(ra: dict, rb: dict) -> list[str]:
    """Questions dont le verdict change entre les deux runs (comparaison appariee, question par question)."""
    a = {s["id"]: s for s in ra["scores"]}
    L = []
    for s in rb["scores"]:
        x = a.get(s["id"])
        if x and verdict(x) != verdict(s):
            tag = ("mieux" if (s["question_correct"], s["req_correct"]) > (x["question_correct"], x["req_correct"])
                   else "moins bien" if (s["question_correct"], s["req_correct"]) < (x["question_correct"], x["req_correct"])
                   else "autre")
            L.append(f"| {s['id']} | {tag} | {verdict(x)} | {verdict(s)} |")
    return L


def agreement(ra_name: str, rb_name: str) -> list[str]:
    """Accord inter-LLM (Gemini vs seconde evaluation de Claude) des deux runs, s'il a ete calcule."""
    paths = [ev.OUT / r / "inter_llm_review" / "agreement.json" for r in (ra_name, rb_name)]
    if not all(p.exists() for p in paths):
        return []
    a, b = (json.loads(p.read_text(encoding="utf-8")) for p in paths)
    L = ["", "## Accord inter-LLM (échantillon de 30 questions, Gemini vs Claude)", "",
         "Mesure d'accord entre deux LLM, pas une validation humaine. Les règles v3 viennent de ce même échantillon : "
         "l'accord v3 y est optimiste.", "",
         f"| Métrique | {ra_name} | {rb_name} |", "|---|---|---|"]
    for m in a["by_metric"]:
        x, y = a["by_metric"][m], b["by_metric"][m]
        L.append(f"| {m} | {ev.fmt(x['rate'])} ({x['agree']} / {x['agree'] + x['disagree']}) | "
                 f"{ev.fmt(y['rate'])} ({y['agree']} / {y['agree'] + y['disagree']}) |")
    x, y = a["correctness_answered_only"], b["correctness_answered_only"]
    L.append(f"| Correctness, questions répondues | {ev.fmt(x['rate'])} | {ev.fmt(y['rate'])} |")
    return L


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_a")
    ap.add_argument("run_b")
    ap.add_argument("--note", default="Mêmes générations et mêmes contextes (cache) ; seuls le prompt du juge et "
                    "l'annotation u-sch-19 changent.", help="ce qui differe entre les deux runs")
    ap.add_argument("--annotations", default=str(ev.ANNOTATIONS), help="jeu de test : question/test_annotations.jsonl")
    args = ap.parse_args()
    ra = json.loads((ev.OUT / args.run_a / "metrics.json").read_text(encoding="utf-8"))
    rb = json.loads((ev.OUT / args.run_b / "metrics.json").read_text(encoding="utf-8"))
    for r, name in ((ra, args.run_a), (rb, args.run_b)):
        if "by_level" not in r:
            r["by_level"] = by_level(name, args.annotations)
    L = [f"# Comparaison `{args.run_a}` / `{args.run_b}`", "",
         f"{args.note} Métriques indicatives : pas de validation humaine.", "", "## Global", ""]
    L += table(ra["metrics"], rb["metrics"], args.run_a, args.run_b)
    for s in ev.SETS:
        if s in ra.get("by_set", {}) and s in rb.get("by_set", {}):
            L += ["", f"## {ev.SETS[s].capitalize()}", ""] + table(ra["by_set"][s], rb["by_set"][s], args.run_a, args.run_b)
    for lvl in ev.LEVELS:
        if lvl in ra.get("by_level", {}) and lvl in rb.get("by_level", {}):
            L += ["", f"## Catégorie : {lvl}", ""] + table(ra["by_level"][lvl], rb["by_level"][lvl], args.run_a, args.run_b)
    ch = changes(ra, rb)
    L += ["", f"## Questions dont le verdict change ({len(ch)})", "",
          "« mieux » / « moins bien » : selon le juge, sur la même réponse ; ce n'est pas une amélioration du RAG.", "",
          f"| id | sens | {args.run_a} | {args.run_b} |", "|---|---|---|---|"] + ch
    L += agreement(args.run_a, args.run_b)
    fa, fb = failures(ra), failures(rb)
    L += ["", "## Catégories d'échec", "", f"| Catégorie | {args.run_a} | {args.run_b} |", "|---|---|---|"]
    L += [f"| {c} | {fa.get(c, 0)} | {fb.get(c, 0)} |" for c in sorted(set(fa) | set(fb))]
    out = ev.OUT / args.run_b / f"comparison_{args.run_a}_{args.run_b}.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
