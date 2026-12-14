"""Evaluation hors ligne du contexte conversationnel (niveau 1 de docs/context_engineering.md), sans appel LLM.

Chaque conversation de eval/conversations_dev.jsonl est rejouee : resolve -> sortie du RAG simulee (statut
annote du tour) -> record. Aucune recherche, aucun generateur : on mesure la question autonome produite.

- route : autonome, regles, llm, repli, clarification ; sans client secondaire, les tours qui iraient au LLM
  passent par le repli (part f des tours de suite qui demanderaient un appel) ;
- exactitude par tour de suite : statut attendu (question ou demande de precision), societes (ensemble exact),
  periodes (ensemble exact, si annotees), termes attendus dans la question ;
- fuites : societe ou periode presentes dans la question mais absentes de l'annotation ;
- omissions : societe ou periode annotees mais absentes.

Partage : --split construction pour regler les regles ; --split controle une seule fois, a la fin.

    python -m eval.conversation_eval --split construction
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from src import conversation as cv
from src.companies import detect_companies, normalize

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "eval" / "conversations_dev.jsonl"
SHA = ROOT / "eval" / "conversations_dev.sha256"
OUT = ROOT / "results" / "conversation_dev"


def check_frozen() -> str:
    digest = hashlib.sha256(DATA.read_bytes()).hexdigest()
    expected = SHA.read_text().split()[0]
    if digest != expected:
        raise SystemExit(f"{DATA.name} modifie depuis son gel ({digest[:12]} != {expected[:12]})")
    return digest


def load(split: str) -> list[dict]:
    rows = [json.loads(x) for x in DATA.read_text(encoding="utf-8").splitlines()]
    return [r for r in rows if split == "tout" or r["split"] == split]


def simulated_rag(turn: dict) -> dict:
    """Sortie du RAG simulee : statut annote, metadonnees des sources ; aucun fait."""
    st = turn["rag_status"]
    comps = turn["gold"]["companies"]
    return {"status": st, "answer": "Réponse simulée." if st in ("answer", "partial") else "",
            "reason": "Précisez l'entreprise." if st == "clarify" else "",
            "retrieved": [{"company": c, "pages": [1]} for c in comps]}


def score(turn: dict, res: dict) -> dict:
    g = turn["gold"]
    got = "clarify" if res["route"] == "clarification" else "question"
    r = {"expect_ok": got == g["expect"], "got": got}
    if got == "question" and g["expect"] == "question":
        q = res["question"]
        comps, periods, n = set(detect_companies(q)), set(cv.years(q)), normalize(q)
        gc = set(g["companies"])
        r |= {"companies_ok": comps == gc, "leak_companies": sorted(comps - gc), "miss_companies": sorted(gc - comps),
              "contains_ok": all(normalize(x) in n for x in g["contains"])}
        if g["periods"] is not None:
            gp = set(g["periods"])
            r |= {"periods_ok": periods == gp, "leak_periods": sorted(periods - gp), "miss_periods": sorted(gp - periods)}
    r["ok"] = r["expect_ok"] and r.get("companies_ok", True) and r.get("periods_ok", True) and r.get("contains_ok", True)
    return r


def run(split: str, cues=None) -> dict:
    rows = []
    for conv_row in load(split):
        conv = cv.new_conversation()
        for i, turn in enumerate(conv_row["turns"]):
            res = cv.resolve(conv, turn["message"], llm=None, cues=cues)
            out = cv.clarify_output(res) if res["route"] == "clarification" else simulated_rag(turn)
            cv.record(conv, turn["message"], res, out)
            s = score(turn, res)
            needs_llm = res["llm"]["rewrite"]["fallback"] == "client absent"
            rows.append({"conv": conv_row["conv"], "turn": i + 1, "category": turn["category"], "message": turn["message"],
                         "question": res["question"], "route": res["route"], "needs_llm": needs_llm,
                         "changes": res["changes"]} | s)
    follow = [r for r in rows if r["category"] != "initial"]
    by_cat: dict[str, Counter] = defaultdict(Counter)
    for r in follow:
        by_cat[r["category"]]["n"] += 1
        by_cat[r["category"]]["ok"] += r["ok"]
    rules = [r for r in follow if r["route"] in ("regles", "autonome") and not r["needs_llm"]]
    neg = [r for r in follow if r["category"] in ("controle_negatif", "d1_sans_societe")]
    ambig = [r for r in follow if r["category"] == "ambigu"]
    summary = {
        "split": split, "conversations": len({r["conv"] for r in rows}), "turns": len(rows), "follow_up": len(follow),
        "routes": dict(Counter(r["route"] for r in follow)),
        "f_needs_llm": round(sum(r["needs_llm"] for r in follow) / max(1, len(follow)), 3),
        "ok_all": round(sum(r["ok"] for r in follow) / max(1, len(follow)), 3),
        "ok_without_llm_turns": round(sum(r["ok"] for r in follow if not r["needs_llm"]) /
                                      max(1, sum(not r["needs_llm"] for r in follow)), 3),
        "rules_turns": len(rules), "rules_ok": round(sum(r["ok"] for r in rules) / max(1, len(rules)), 3),
        "company_ok_rules": round(sum(r.get("companies_ok", True) for r in rules) / max(1, len(rules)), 3),
        "period_ok_rules": round(sum(r.get("periods_ok", True) for r in rules) / max(1, len(rules)), 3),
        "leaks_negative_controls": sum(bool(r.get("leak_companies") or r.get("leak_periods")) for r in neg),
        "leaks_all": sum(bool(r.get("leak_companies") or r.get("leak_periods")) for r in follow),
        "omissions_all": sum(bool(r.get("miss_companies") or r.get("miss_periods")) for r in follow),
        "ambiguous_clarified": f"{sum(r['got'] == 'clarify' for r in ambig)}/{len(ambig)}",
        "unjustified_clarifications": sum(r["got"] == "clarify" and r["category"] != "ambigu" for r in follow),
        "by_category": {k: f"{v['ok']}/{v['n']}" for k, v in sorted(by_cat.items())},
    }
    return {"summary": summary, "rows": rows}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--split", choices=["construction", "controle", "tout"], default="construction")
    ap.add_argument("--no-cues", action="store_true", help="sans indices de societe (data/chunks.jsonl absent)")
    ap.add_argument("--show", action="store_true", help="affiche les tours en echec")
    args = ap.parse_args()
    digest = check_frozen()
    cues = None
    if not args.no_cues:
        from src.cues import question_cues
        cues = question_cues
    out = run(args.split, cues)
    out["summary"]["data_sha256"] = digest
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{args.split}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out["summary"], ensure_ascii=False, indent=1))
    if args.show:
        for r in out["rows"]:
            if r["category"] != "initial" and not r["ok"]:
                print(f"- {r['conv']}.{r['turn']} [{r['category']}/{r['route']}] {r['message']!r} -> {r['question']!r}")


if __name__ == "__main__":
    main()
