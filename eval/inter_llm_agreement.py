"""Accord inter-LLM sur les 30 jugements de la fiche de relecture (aucun appel API).

Compare les verdicts du juge Gemini (results/rag_eval/<run>/judgments.jsonl) a une seconde
evaluation independante (inter_llm_review/claude_verdicts.jsonl), etablie a l'aveugle :
question, reponse, chunks transmis, faits et preuves de reference, sans les verdicts de Gemini.
Ce n'est PAS une validation humaine : c'est une mesure d'accord entre deux LLM.

Unites comparees, une par verdict :
- Correctness  : chaque fait de reference (correct / incorrect / absent), verdict effectif
                 (sans reponse : absent ; fait oublie par le juge : absent, comme dans les metriques) ;
- Faithfulness : chaque enonce du decoupage du juge (prouve ou non par les chunks transmis) ;
- Citation Recall    : chaque affirmation (entierement prouvee par ses citations ou non) ;
- Citation Precision : chaque citation (utile ou non).
Les verdicts "uncertain" de la seconde evaluation sont exclus du taux et comptes a part.

    python -m eval.inter_llm_agreement --run full
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from eval import rag_eval as ev

METRICS = ("Correctness", "Faithfulness", "Citation Recall", "Citation Precision")


def gemini_units(ann: dict, gen: dict, jud: dict | None) -> dict:
    """Verdicts du juge Gemini par unite, tels que les metriques les utilisent."""
    jud = jud or {}
    answered = gen["status"] in ("answer", "partial")
    raw = {v["id"]: v for v in ((jud.get("facts") or {}).get("facts") or [])}
    units = {"Correctness": {}, "Faithfulness": {}, "Citation Recall": {}, "Citation Precision": {}}
    for f in ann["key_facts"]:
        v = raw.get(f["id"])
        verdict = v["answer_verdict"] if (v and answered) else "absent"
        units["Correctness"][f["id"]] = (verdict, v["justification"] if v else "non jugé : compté absent")
    faith = jud.get("faith") or {}
    for n, st in enumerate(faith.get("statements") or [], 1):
        units["Faithfulness"][str(n)] = (st["supported"], st["statement"])
    for c in faith.get("claims") or []:
        units["Citation Recall"][str(c["claim"])] = (c["supported_by_citations"], "")
        for x in c["citations"]:
            units["Citation Precision"][f"{c['claim']}:{x['label']}"] = (x["useful"], "")
    return units


def mine_units(row: dict) -> dict:
    units = {"Correctness": dict(row["facts"]), "Faithfulness": dict(row["statements"]),
             "Citation Recall": {}, "Citation Precision": {}}
    for n, c in row["claims"].items():
        units["Citation Recall"][n] = c["supported"]
        for label, useful in c["citations"].items():
            units["Citation Precision"][f"{n}:{label}"] = useful
    return units


def compare(anns: dict, gens: dict, juds: dict, mine: dict[str, dict]) -> dict:
    """Taux d'accord par metrique, matrice de confusion de la Correctness, liste des desaccords."""
    out = {m: {"agree": 0, "disagree": 0, "uncertain": 0, "missing": 0} for m in METRICS}
    confusion, disagreements, judged_by_gemini = Counter(), [], Counter()
    for qid, row in mine.items():
        g, c = gemini_units(anns[qid], gens[qid], juds.get(qid)), mine_units(row)
        called = gens[qid]["status"] in ("answer", "partial")
        for m in METRICS:
            for unit in sorted(set(g[m]) | set(c[m])):
                if unit not in g[m] or unit not in c[m]:
                    out[m]["missing"] += 1
                    continue
                gv, gtext = g[m][unit]
                cv = c[m][unit]
                if cv == "uncertain":
                    out[m]["uncertain"] += 1
                    disagreements.append({"id": qid, "metric": m, "unit": unit, "gemini": gv, "claude": cv,
                                          "gemini_text": gtext, "note": row["notes"]})
                    continue
                if m == "Correctness":
                    confusion[(gv, cv)] += 1
                    judged_by_gemini["judge" if called else "auto"] += 1
                ok = gv == cv
                out[m]["agree" if ok else "disagree"] += 1
                if not ok:
                    disagreements.append({"id": qid, "metric": m, "unit": unit, "gemini": gv, "claude": cv,
                                          "gemini_text": gtext, "note": row["notes"]})
    for v in out.values():
        done = v["agree"] + v["disagree"]
        v["rate"] = v["agree"] / done if done else None
    # Correctness restreinte aux questions repondues (verdicts reellement poses par le juge)
    sub = {"agree": 0, "disagree": 0}
    for qid, row in mine.items():
        if gens[qid]["status"] not in ("answer", "partial"):
            continue
        g = gemini_units(anns[qid], gens[qid], juds.get(qid))["Correctness"]
        for unit, cv in row["facts"].items():
            if cv != "uncertain" and unit in g:
                sub["agree" if g[unit][0] == cv else "disagree"] += 1
    sub["rate"] = sub["agree"] / (sub["agree"] + sub["disagree"]) if sub["agree"] + sub["disagree"] else None
    return {"by_metric": out, "correctness_answered_only": sub,
            "confusion_gemini_vs_claude": {f"{a} -> {b}": n for (a, b), n in sorted(confusion.items())},
            "extra_wrong_claims": extra_claims(gens, juds, mine), "disagreements": disagreements}


def extra_claims(gens: dict, juds: dict, mine: dict) -> list[dict]:
    """Affirmations supplementaires fausses : liste par question des deux cotes (textes non alignables)."""
    rows = []
    for qid, row in mine.items():
        if gens[qid]["status"] not in ("answer", "partial"):
            continue
        g = [e for e in (((juds.get(qid) or {}).get("facts") or {}).get("extra_claims") or []) if e["verdict"] != "correct"]
        c = [e for e in row["extra"] if e["verdict"] != "correct"]
        if g or c:
            rows.append({"id": qid, "gemini": g, "claude": c})
    return rows


def sample_metrics(anns: dict, gens: dict, juds: dict, mine: dict) -> dict:
    """Correctness (faits) et Faithfulness sur l'echantillon, verdicts Gemini contre seconde evaluation."""
    def facts(get):
        c = i = 0
        for qid in mine:
            if gens[qid]["status"] in ("answer", "partial") and anns[qid]["expected"] == "answer":
                vs = get(qid)
                c += sum(v == "correct" for v in vs)
                i += sum(v == "incorrect" for v in vs)
        return c / (c + i) if c + i else None

    g_facts = facts(lambda q: [v for v, _ in gemini_units(anns[q], gens[q], juds.get(q))["Correctness"].values()])
    c_facts = facts(lambda q: list(mine[q]["facts"].values()))
    g_faith = [v for q in mine for v, _ in gemini_units(anns[q], gens[q], juds.get(q))["Faithfulness"].values()]
    c_faith = [v for q in mine for v in mine[q]["statements"].values() if v != "uncertain"]
    return {"correctness_facts_gemini": g_facts, "correctness_facts_claude": c_facts,
            "faithfulness_gemini": sum(g_faith) / len(g_faith) if g_faith else None,
            "faithfulness_claude": sum(c_faith) / len(c_faith) if c_faith else None}


def disagreements_md(res: dict, anns: dict) -> str:
    show = lambda v: {True: "oui", False: "non"}.get(v, v) if isinstance(v, bool) else v
    L = ["# Désaccords et cas incertains : juge Gemini contre seconde évaluation (Claude)", "",
         "Mesure d'accord **inter-LLM**, pas une validation humaine. Seconde évaluation faite à l'aveugle "
         "(sans les verdicts de Gemini), puis comparée. Unités : faits (Correctness), énoncés (Faithfulness), "
         "affirmations (Citation Recall), citations (Citation Precision).", ""]
    for d in res["disagreements"]:
        unit = d["unit"] if d["metric"] != "Citation Precision" else "affirmation {} / citation [{}]".format(*d["unit"].split(":"))
        L += [f"## {d['id']} — {d['metric']} — {unit}", "",
              f"- Question : {anns[d['id']]['question']}",
              f"- Gemini : **{show(d['gemini'])}**" + (f" — {d['gemini_text']}" if d["gemini_text"] else ""),
              f"- Claude : **{show(d['claude'])}**",
              f"- Preuve et justification : {d['note']}", ""]
    L += ["## Affirmations supplémentaires jugées fausses ou douteuses", ""]
    for r in res["extra_wrong_claims"]:
        g = "; ".join(f"« {e['statement']} » ({e['verdict']})" for e in r["gemini"]) or "aucune"
        c = "; ".join(f"« {e['statement']} » ({e['verdict']})" for e in r["claude"]) or "aucune"
        L += [f"- **{r['id']}** — Gemini : {g} — Claude : {c}"]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", default="full", help="run dont on compare les jugements")
    ap.add_argument("--verdicts", default="full", help="run qui contient inter_llm_review/claude_verdicts.jsonl")
    args = ap.parse_args()
    run = ev.OUT / args.run
    out = run / "inter_llm_review"
    out.mkdir(exist_ok=True)
    anns = {a["id"]: a for a in ev.load_annotations()}
    gens = {r["id"]: r for r in ev.read_jsonl(run / "generations.jsonl").values()}
    juds = {r["id"]: r for r in ev.read_jsonl(run / "judgments.jsonl").values()}
    src = ev.OUT / args.verdicts / "inter_llm_review" / "claude_verdicts.jsonl"
    mine = {r["id"]: r for r in map(json.loads, src.read_text(encoding="utf-8").splitlines())}
    res = compare(anns, gens, juds, mine)
    res["sample_metrics"] = sample_metrics(anns, gens, juds, mine)
    (out / "agreement.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "disagreements.md").write_text(disagreements_md(res, anns), encoding="utf-8")
    for m, v in res["by_metric"].items():
        print(f"{m:18} accord {ev.fmt(v['rate'])} ({v['agree']} / {v['agree'] + v['disagree']}, "
              f"{v['uncertain']} incertains, {v['missing']} non alignés)")
    print("Correctness, questions répondues seulement :", ev.fmt(res["correctness_answered_only"]["rate"]),
          res["correctness_answered_only"])
    print(json.dumps(res["confusion_gemini_vs_claude"], ensure_ascii=False))
    print(json.dumps(res["sample_metrics"]))


if __name__ == "__main__":
    main()
