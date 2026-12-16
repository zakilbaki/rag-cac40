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

Niveau 3 (--llm) : client Gemini secondaire reel (CONTEXT_API_KEY, quota et journal propres) pour la reformulation,
la compression et l'etat structure ; usage par tache (appels, tokens, latence, replis, garde-fous).

--data long : conversations longues annotees (eval/conversations_long_dev.jsonl, build_long_conversations.py), avec
des rappels de tours anciens ; --strategy, --budget et --summary-tokens choisissent la gestion de l'historique.
Aucun cache n'intervient (le cache applicatif ne vit que dans l'API).

    python -m eval.conversation_eval --split construction
    python -m eval.conversation_eval --split construction --llm
    python -m eval.conversation_eval --data long --strategy window_state --budget 800 --llm
    python -m eval.conversation_eval --split construction --llm --model gemma-4-26b-a4b-it

Resultats avec client reel : un dossier par modele (results/conversation_dev/<modele>/), jamais melanges.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from eval import conversation_baseline as cv
from src.companies import detect_companies, normalize

ROOT = Path(__file__).resolve().parent.parent
DATASETS = {"court": (ROOT / "eval" / "conversations_dev.jsonl", ROOT / "eval" / "conversations_dev.sha256"),
            "long": (ROOT / "eval" / "conversations_long_dev.jsonl", ROOT / "eval" / "conversations_long_dev.sha256")}
DATA, SHA = DATASETS["court"]
OUT = ROOT / "results" / "conversation_dev"


def check_frozen(data: str = "court") -> str:
    path, sha = DATASETS[data]
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    expected = sha.read_text().split()[0]
    if digest != expected:
        raise SystemExit(f"{path.name} modifie depuis son gel ({digest[:12]} != {expected[:12]})")
    return digest


def load(split: str, data: str = "court") -> list[dict]:
    rows = [json.loads(x) for x in DATASETS[data][0].read_text(encoding="utf-8").splitlines()]
    return [r for r in rows if split == "tout" or r["split"] == split]


def simulated_rag(turn: dict) -> dict:
    """Sortie du RAG simulee : statut annote, metadonnees des sources ; aucun fait."""
    st = turn["rag_status"]
    comps = turn["gold"]["companies"]
    return {"status": st, "answer": (turn.get("sim_answer") or "Réponse simulée.") if st in ("answer", "partial") else "",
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


def run(split: str, cues=None, llm=None, data: str = "court", strategy: str = cv.CONTEXT_HISTORY_STRATEGY,
        budget: int = cv.CONTEXT_HISTORY_TOKENS, summary_tokens: int = cv.CONTEXT_SUMMARY_TOKENS) -> dict:
    """llm : client secondaire (None : repli deterministe). Une session par conversation du jeu."""
    rows = []
    for conv_row in load(split, data):
        conv = cv.new_conversation(strategy=strategy, budget=budget, summary_tokens=summary_tokens)
        for i, turn in enumerate(conv_row["turns"]):
            res = cv.resolve(conv, turn["message"], llm=llm, cues=cues)
            out = cv.clarify_output(res) if res["route"] == "clarification" else simulated_rag(turn)
            cv.record(conv, turn["message"], res, out, llm=llm)
            s = score(turn, res)
            u = res["llm"]
            needs_llm = u["rewrite"]["fallback"] == "client absent" or u["rewrite"]["calls"] > 0
            rows.append({"conv": conv_row["conv"], "turn": i + 1, "category": turn["category"], "message": turn["message"],
                         "question": res["question"], "route": res["route"], "needs_llm": needs_llm,
                         "changes": res["changes"], "llm": u, "compacted": res["compacted"],
                         "view_tokens": cv.view(conv)[1]} | s)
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
    llm_turns = [r for r in follow if r["needs_llm"]]
    summary["llm_turns"] = {"n": len(llm_turns), "ok": round(sum(r["ok"] for r in llm_turns) / max(1, len(llm_turns)), 3),
                            "routes": dict(Counter(r["route"] for r in llm_turns)),
                            "leaks": sum(bool(r.get("leak_companies") or r.get("leak_periods")) for r in llm_turns)}
    recalls = [r for r in follow if r["category"].startswith("rappel_")]
    summary["recalls"] = {"n": len(recalls), "ok": round(sum(r["ok"] for r in recalls) / max(1, len(recalls)), 3),
                          "by_category": {k: f"{v['ok']}/{v['n']}" for k, v in sorted(by_cat.items())
                                          if k.startswith("rappel_")}}
    summary["view_tokens_max"] = max((r["view_tokens"] for r in rows), default=0)
    tasks = {}
    for task in cv.TASKS:
        us = [r["llm"][task] for r in rows]
        calls = [u for u in us if u["calls"]]
        ms = sorted(u["ms"] for u in calls)
        tasks[task] = {"calls": sum(u["calls"] for u in us), "input_tokens": sum(u["input_tokens"] for u in us),
                       "output_tokens": sum(u["output_tokens"] for u in us),
                       "ms_median": ms[len(ms) // 2] if ms else None, "ms_max": ms[-1] if ms else None,
                       "errors": sum(bool(u["error"]) for u in us),
                       "fallbacks": dict(Counter(u["fallback"] for u in us if u["fallback"])),
                       "guard_events": sum(len(u["guard"]) for u in us)}
    summary["llm_usage"] = tasks
    # cumul par conversation : tokens et latence de toutes les taches du client secondaire
    per_turn = [(sum(u["input_tokens"] + u["output_tokens"] for u in r["llm"].values()),
                 sum(u["ms"] for u in r["llm"].values())) for r in rows]
    ms_turns = sorted(m for _, m in per_turn if m)
    summary["cumulative"] = {"tokens": sum(k for k, _ in per_turn),
                             "tokens_per_conversation": round(sum(k for k, _ in per_turn) / max(1, summary["conversations"])),
                             "ms_total": round(sum(ms_turns)),
                             "ms_per_llm_turn_median": round(ms_turns[len(ms_turns) // 2]) if ms_turns else None}
    # propagation : un tour rate entraine-t-il des echecs aux tours suivants de la meme conversation ?
    after, run_len, max_run = [], 0, 0
    for prev, r in zip(rows, rows[1:]):
        if r["category"] == "initial":
            run_len = 0
            continue
        if prev["conv"] == r["conv"] and not prev["ok"] and prev["category"] != "initial":
            after.append(r["ok"])
        run_len = run_len + 1 if not r["ok"] else 0
        max_run = max(max_run, run_len)
    summary["propagation"] = {"errors": sum(not r["ok"] for r in follow),
                              "failed_after_error": f"{sum(not x for x in after)}/{len(after)}", "max_consecutive": max_run}
    summary["compactions"] = sum(r["compacted"] for r in rows)
    summary["config"] = {"llm": getattr(getattr(llm, "provider", None), "model", None) if llm else None,
                         "data": data, "strategy": strategy, "budget": budget, "summary_tokens": summary_tokens}
    return {"summary": summary, "rows": rows}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--split", choices=["construction", "controle", "tout"], default="construction")
    ap.add_argument("--no-cues", action="store_true", help="sans indices de societe (data/chunks.jsonl absent)")
    ap.add_argument("--show", action="store_true", help="affiche les tours en echec")
    ap.add_argument("--llm", action="store_true", help="client Gemini secondaire reel (CONTEXT_API_KEY ; consomme son quota)")
    ap.add_argument("--model", default=None, help="modele du client secondaire (defaut : CONTEXT_MODEL)")
    ap.add_argument("--data", choices=sorted(DATASETS), default="court", help="court : 4 tours ; long : 27 a 29 tours")
    ap.add_argument("--strategy", choices=cv.STRATEGIES, default=cv.CONTEXT_HISTORY_STRATEGY)
    ap.add_argument("--budget", type=int, default=cv.CONTEXT_HISTORY_TOKENS, help="budget de la vue d'historique (tokens)")
    ap.add_argument("--summary-tokens", type=int, default=cv.CONTEXT_SUMMARY_TOKENS, help="taille du resume ou de l'etat")
    args = ap.parse_args()
    if args.data == "long" and args.split != "construction":
        raise SystemExit("le jeu long ne contient que la partie construction")
    digest = check_frozen(args.data)
    cues = None
    if not args.no_cues:
        from src.cues import question_cues
        cues = question_cues
    llm = None
    if args.llm:
        from src.llm import get_context_llm
        llm = get_context_llm(args.model)
    out = run(args.split, cues, llm=llm, data=args.data, strategy=args.strategy, budget=args.budget,
              summary_tokens=args.summary_tokens)
    out["summary"]["data_sha256"] = digest
    OUT.mkdir(parents=True, exist_ok=True)
    default = (args.data, args.strategy, args.budget, args.summary_tokens) == (
        "court", cv.CONTEXT_HISTORY_STRATEGY, cv.CONTEXT_HISTORY_TOKENS, cv.CONTEXT_SUMMARY_TOKENS)
    name = args.split + ("_llm" if args.llm else "") + ("" if default else
                                                       f"_{args.data}_{args.strategy}_b{args.budget}_s{args.summary_tokens}")
    out_dir = OUT / llm.provider.model if args.llm else OUT  # un dossier par modele reel
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{name}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out["summary"], ensure_ascii=False, indent=1))
    if args.show:
        for r in out["rows"]:
            if r["category"] != "initial" and not r["ok"]:
                print(f"- {r['conv']}.{r['turn']} [{r['category']}/{r['route']}] {r['message']!r} -> {r['question']!r}")


if __name__ == "__main__":
    main()
