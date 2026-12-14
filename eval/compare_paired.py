"""Comparaison appariee de deux runs rag_eval complets (aucun appel API) : ecarts avec IC 95 % par bootstrap
apparie, questions sans reponse, clarifications, changements de statut et de verdict, latence et tokens.

    python -m eval.compare_paired full_v3 q2_v2   # ecrit results/rag_eval/q2_v2/paired_full_v3_q2_v2.md

--complete : refuse la comparaison si une question annotee manque dans un run (generation, ou jugement requis),
au lieu de comparer l'intersection. Obligatoire pour l'evaluation finale.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from collections import Counter

from eval import context_ab as ab
from eval import rag_eval as ev


def load(run: str) -> tuple[dict, dict]:
    g = {r["id"]: r for r in ev.read_jsonl(ev.OUT / run / "generations.jsonl").values()}
    j = {r["id"]: r for r in ev.read_jsonl(ev.OUT / run / "judgments.jsonl").values()}
    return g, j


def incomplete(anns: dict, run: str, g: dict, j: dict) -> list[str]:
    """Questions annotees sans generation, ou sans jugement alors qu'il en faut un (reponse attendue ou donnee)."""
    out = [f"{run} : {i} sans generation" for i in anns if i not in g]
    out += [f"{run} : {i} sans jugement" for i, a in anns.items()
            if i in g and i not in j and (a["expected"] == "answer" or g[i]["status"] in ("answer", "partial"))]
    return out


def verdict(s: dict) -> str:
    if s["expected"] == "abstain":
        return s["status"]
    ok = "correcte" if s["question_correct"] else "non correcte"
    return f"{s['status']}, {ok}, {s['req_correct']}/{s['n_required']} requis"


def report(a: str, b: str, annotations=ev.ANNOTATIONS, complete: bool = False) -> str:
    anns = {x["id"]: x for x in ev.load_annotations(Path(annotations))}
    (ga, ja), (gb, jb) = load(a), load(b)
    if complete and (missing := incomplete(anns, a, ga, ja) + incomplete(anns, b, gb, jb)):
        raise SystemExit("comparaison refusee, runs incomplets :\n" + "\n".join(missing))
    ids = [i for i in anns if i in ga and i in gb]
    sa = [ev.question_scores(anns[i], ga[i], ja.get(i)) for i in ids]
    sb = [ev.question_scores(anns[i], gb[i], jb.get(i)) for i in ids]
    reused = sum(bool(gb[i].get("reused_from")) for i in ids)
    L = [f"# Comparaison appariée `{a}` / `{b}` ({len(ids)} questions)", "",
         f"Écart {b} − {a} et IC 95 % par bootstrap apparié sur les questions (10 000 tirages). Juge v3 dans les deux runs ; "
         "métriques indicatives, pas de validation humaine. Oracle non relancé.",
         f"Générations de `{b}` reprises d'un run à contexte et configuration identiques : {reused}.", ""]
    groups = [("Toutes les questions", ids)] + \
             [(f"Jeu : {ev.SETS[s]}", [i for i in ids if ev.question_set(i) == s]) for s in ev.SETS] + \
             [(f"Catégorie : {lvl}", [i for i in ids if ev.question_level(anns[i]) == lvl]) for lvl in ev.LEVELS]
    for name, sub in groups:
        if not sub:
            continue
        ra = [s for s in sa if s["id"] in sub]
        rb = [s for s in sb if s["id"] in sub]
        L += [f"## {name} ({len(sub)})", "", f"| Métrique | {a} | {b} | écart [IC 95 %] |", "|---|---|---|---|"]
        for lab, k, n, d in ab.METRICS:
            r = ab.paired_boot(ra, rb, k, n, d)
            L.append(f"| {lab} | {ev.fmt(r['a'])} (n = {r['n_a']}) | {ev.fmt(r['b'])} (n = {r['n_b']}) | {ab.fmt_diff(r)} |")
        L.append("")
    # statuts, questions sans reponse, clarifications
    L += ["## Statuts", "", f"| | {a} | {b} |", "|---|---|---|"]
    for exp in ("answer", "abstain"):
        ca = Counter(s["status"] for s in sa if s["expected"] == exp)
        cb = Counter(s["status"] for s in sb if s["expected"] == exp)
        for st in sorted(set(ca) | set(cb)):
            L.append(f"| attendu {exp}, statut {st} | {ca.get(st, 0)} | {cb.get(st, 0)} |")
    for lab, f in (("clarifications justifiées", lambda s: s["justified_clarify"]),
                   ("clarifications injustifiées", lambda s: s["status"] == "clarify" and not s["justified_clarify"])):
        L.append(f"| {lab} | {sum(map(f, sa))} | {sum(map(f, sb))} |")
    L += ["", "### Questions sans réponse (U) auxquelles un run répond", ""]
    L += [f"- {x['id']} : {a} {x['status']} → {b} {y['status']} ; réponse : « {gb[x['id']]['answer'][:200]} »"
          for x, y in zip(sa, sb) if x["expected"] == "abstain" and (x["answered"] or y["answered"])] or ["- aucune"]
    L += ["", "### Clarifications qui changent", ""]
    L += [f"- {x['id']} : {x['status']} → {y['status']} (clarification {'justifiée' if anns[x['id']]["accept_clarify"] else 'non attendue'})"
          for x, y in zip(sa, sb) if (x["status"] == "clarify") != (y["status"] == "clarify")] or ["- aucune"]
    # verdicts
    better, worse = [], []
    for x, y in zip(sa, sb):
        if x["expected"] != "answer" or x["justified_clarify"] and y["justified_clarify"]:
            continue
        kx, ky = (x["question_correct"] and x["answered"], x["req_correct"]), (y["question_correct"] and y["answered"], y["req_correct"])
        if ky != kx:
            (better if (ky[1] > kx[1] or ky[1] == kx[1] and ky[0]) else worse).append(
                f"- {x['id']} ({ev.question_level(anns[x['id']])}) : {verdict(x)} → {verdict(y)}")
    L += ["", f"## Questions qui progressent ({len(better)})", ""] + better
    L += ["", f"## Questions qui reculent ({len(worse)})", ""] + worse
    # couts
    L += ["", "## Latence et tokens (génération)", "",
          f"| Mesure | {a} moyenne (médiane) | {b} moyenne (médiane) | écart moyen [IC 95 %] |", "|---|---|---|---|"]
    def cost(g):
        t, tm = g.get("tokens") or {}, g.get("timings_ms") or {}
        return {"in": t.get("input", 0), "out": t.get("output", 0), "llm": tm.get("llm", 0),
                "ret": tm.get("retrieval", 0), "tot": tm.get("llm", 0) + tm.get("retrieval", 0)}

    ca, cb = [cost(ga[i]) for i in ids], [cost(gb[i]) for i in ids]
    for lab, k in (("Tokens d'entrée", "in"), ("Tokens de sortie", "out"), ("Latence LLM (ms)", "llm"),
                   ("Latence retrieval (ms)", "ret"), ("Latence retrieval + LLM (ms)", "tot")):
        r = ab.paired_mean(ca, cb, lambda c, k=k: c[k])
        L.append(f"| {lab} | {r['a']:.0f} ({r['a_p50']:.0f}) | {r['b']:.0f} ({r['b_p50']:.0f}) | {ab.fmt_diff(r, pts=False)} |")
    L += ["", "Latences mesurées à des moments différents ; la latence LLM inclut les nouveaux essais après une "
          "erreur 429 ou 503 : préférer la médiane."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_a")
    ap.add_argument("run_b")
    ap.add_argument("--annotations", default=str(ev.ANNOTATIONS), help="jeu de test : question/test_annotations.jsonl")
    ap.add_argument("--complete", action="store_true", help="toutes les questions annotees dans les deux runs")
    args = ap.parse_args()
    out = ev.OUT / args.run_b / f"paired_{args.run_a}_{args.run_b}.md"
    out.write_text(report(args.run_a, args.run_b, args.annotations, args.complete), encoding="utf-8")
    print(f"-> {out.relative_to(ev.ROOT)}")


if __name__ == "__main__":
    main()
