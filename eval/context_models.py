"""Premiere selection de modeles pour le client secondaire du contexte (8 appels au plus par modele).

Pour chaque modele : 5 reformulations difficiles parmi les 24 de la partie construction confiees au LLM, une
compression et une mise a jour de l'etat structure (7 appels ; plafond dur de 8 requetes, nouveaux essais compris).
Les tours precedant chaque cas sont rejoues sans appel : reformulations deja obtenues de Gemini, pour que tous les
modeles partent du meme contexte. Reference Gemini : passage reel deja enregistre (aucun appel).

Mesures : disponibilite, validite du JSON (schemas Pydantic), exactitude (annotations du jeu gele), corrections
faites par les garde-fous, latence, tokens. Aucun cache ; tiers de controle non lu.

    python -m eval.context_models --model gemma-4-26b-a4b-it
    python -m eval.context_models --model openai/gpt-oss-120b
    python -m eval.context_models --table       # tableau des resultats deja enregistres, sans appel
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from eval import conversation_eval as ce
from eval import conversation_baseline as cv
from src.companies import detect_companies
from src.llm import LLMResponse

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "context_models"
GEMINI = ROOT / "results" / "conversation_dev" / "gemini-3.5-flash-lite" / "construction_llm.json"
MAX_REQUESTS = 8
# echecs du 1er passage Gemini (periode perdue) ou du repli deterministe (reference a une reponse, comparaison)
CASES = [("c11", 2), ("c26", 3), ("c40", 2), ("c08", 3), ("c43", 4)]


class Replay:
    """Reformulations Gemini deja obtenues, rejouees sans appel pour construire le contexte de chaque cas."""

    def __init__(self, rows: list[dict]):
        self.q = {(r["conv"], r["turn"]): r["question"] for r in rows if r["llm"]["rewrite"]["calls"]}
        self.key = None

    def generate(self, prompt, system=None, max_tokens=1024, temperature=0.0, tag="", schema=None):
        return LLMResponse("{}", "replay", "replay", 0, 0, 0.0, 1, schema.model_validate({"question": self.q[self.key]}))


def capped(llm, errors: list[str]):
    """Plafond dur de requetes reelles (nouveaux essais compris) ; garde le message de chaque erreur."""
    call, sent = llm.provider.call, {"n": 0}

    def wrapped(*a, **k):
        if sent["n"] >= MAX_REQUESTS:
            raise RuntimeError(f"plafond de {MAX_REQUESTS} requetes atteint")
        sent["n"] += 1
        try:
            return call(*a, **k)
        except Exception as e:
            errors.append(f"{type(e).__name__} : {str(e)[:200]}")
            raise
    llm.provider.call = wrapped
    return sent


def task_row(u: dict) -> dict:
    return {"json_ok": u["calls"] > 0 and not u["error"] and not u["fallback"], "error": u["error"],
            "fallback": u["fallback"], "guard": u["guard"], "ms": round(u["ms"]), "input_tokens": u["input_tokens"],
            "output_tokens": u["output_tokens"]}


def rewrite_case(conv_row: dict, turn_no: int, llm, replay: Replay, cues=None) -> dict:
    conv = cv.new_conversation()
    for i, t in enumerate(conv_row["turns"][:turn_no], 1):
        replay.key = (conv_row["conv"], i)
        res = cv.resolve(conv, t["message"], llm=llm if i == turn_no else replay, cues=cues)
        if i < turn_no:
            cv.record(conv, t["message"], res, cv.clarify_output(res) if res["route"] == "clarification" else ce.simulated_rag(t))
    s = ce.score(t, res)
    return {"case": f"{conv_row['conv']}.{turn_no}", "message": t["message"], "question": res["question"],
            "route": res["route"], "ok": s["ok"], "code_fixes": [c for c in res["changes"][1:]],
            **task_row(res["llm"]["rewrite"])}


def long_conv(name: str, n: int, strategy: str):
    row = next(r for r in ce.load("construction", "long") if r["conv"] == name)
    conv = cv.new_conversation(strategy=strategy)
    for t in row["turns"][:n]:  # regles et repli deterministe, sans appel
        res = cv.resolve(conv, t["message"])
        cv.record(conv, t["message"], res, cv.clarify_output(res) if res["route"] == "clarification" else ce.simulated_rag(t))
    return conv


def compaction_case(llm) -> dict:
    conv = long_conv("L1", 10, "rolling_summary")
    keep = cv.kept_turns(conv, 2)
    folded = [t for t in conv["turns"] if t["n"] not in keep]
    want = {c for t in folded for c in detect_companies(t["question"] or "")}
    u = cv.usage_entry()
    cv.compact(conv, llm, u, keep_recent=2)
    got = conv["summary"]["content"] if conv["summary"] else {}
    return {"task": "compaction", "folded_turns": len(folded), "companies_kept": sorted(want & set(got.get("companies", []))),
            "companies_lost": sorted(want - set(got.get("companies", []))),
            **(r := task_row(u)), "ok": r["json_ok"] and not (want - set(got.get("companies", []))) and bool(got.get("user_questions"))}


def state_case(llm) -> dict:
    conv = long_conv("L2", 8, "window_state")  # etat deterministe jusqu'ici
    before = set(conv["memory"]["content"]["companies"]) if conv.get("memory") else set()
    u = cv.usage_entry()
    cv.update_state(conv, conv["turns"][-1], llm, u)
    got = conv["memory"]["content"]
    last = set(detect_companies(conv["turns"][-1]["question"] or ""))
    return {"task": "state", "companies_expected": sorted(before | last), "companies": got.get("companies", []),
            **(r := task_row(u)), "ok": r["json_ok"] and (before | last) <= set(got.get("companies", [])) and bool(got.get("user_questions"))}


def gemini_reference() -> list[dict]:
    rows = {(r["conv"], r["turn"]): r for r in json.loads(GEMINI.read_text(encoding="utf-8"))["rows"]}
    out = []
    for c, n in CASES:
        r = rows[(c, n)]
        out.append({"case": f"{c}.{n}", "question": r["question"], "ok": r["ok"], **task_row(r["llm"]["rewrite"])})
    return out


def summarize(cases: list[dict], tasks: list[dict]) -> dict:
    allr = cases + tasks
    ms = sorted(r["ms"] for r in allr if r["ms"])
    return {"rewrite_ok": f"{sum(r['ok'] for r in cases)}/{len(cases)}",
            "rewrite_ok_without_code_fixes": f"{sum(r['ok'] and not r.get('code_fixes') for r in cases)}/{len(cases)}",
            "json_valid": f"{sum(r['json_ok'] for r in allr)}/{len(allr)}",
            "compaction_ok": next((r["ok"] for r in tasks if r["task"] == "compaction"), None),
            "state_ok": next((r["ok"] for r in tasks if r["task"] == "state"), None),
            "ms_median": ms[len(ms) // 2] if ms else None, "input_tokens": sum(r["input_tokens"] for r in allr),
            "output_tokens": sum(r["output_tokens"] for r in allr)}


def path_for(provider: str, model: str) -> Path:
    return OUT / provider / (model.replace("/", "__") + ".json")


def table() -> None:
    files = sorted(OUT.glob("*/*.json"))
    print(f"{'fournisseur/modele':42s} {'dispo':>5s} {'reform.':>7s} {'sans corr.':>10s} {'JSON':>5s} {'compr.':>6s} {'etat':>5s} "
          f"{'ms med':>7s} {'tok in':>7s} {'tok out':>7s} {'req':>4s}")
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        s = d["summary"]
        print(f"{d['provider'] + '/' + d['model']:42s} {str(d['available']):>5s} {s['rewrite_ok']:>7s} "
              f"{s['rewrite_ok_without_code_fixes']:>10s} {s['json_valid']:>5s} {str(s['compaction_ok']):>6s} "
              f"{str(s['state_ok']):>5s} {str(s['ms_median']):>7s} {s['input_tokens']:7d} {s['output_tokens']:7d} {d['requests']:4d}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--force", action="store_true", help="remesurer un modele deja enregistre")
    args = ap.parse_args()
    if args.table or not args.model:
        return table()
    ce.check_frozen("court")
    ce.check_frozen("long")
    from src.config import context_provider
    from src.cues import question_cues
    from src.llm import get_context_llm

    provider = context_provider(args.model)
    path = path_for(provider, args.model)
    if path.exists() and not args.force:
        raise SystemExit(f"deja mesure : {path.name} (--force pour remesurer)")
    llm = get_context_llm(args.model)
    errors: list[str] = []
    sent = capped(llm, errors)
    gem = json.loads(GEMINI.read_text(encoding="utf-8"))["rows"]
    replay, convs = Replay(gem), {r["conv"]: r for r in ce.load("construction")}
    cases, tasks = [], []
    for c, n in CASES:
        cases.append(rewrite_case(convs[c], n, llm, replay, question_cues))
        print(f"{cases[-1]['case']} : {'ok' if cases[-1]['ok'] else 'ECHEC'} | {cases[-1]['question']}", flush=True)
        if len(cases) == 1 and not cases[0]["json_ok"] and errors and "RetryableError" not in errors[-1]:
            break  # modele indisponible ou requete refusee : inutile de consommer le reste
    else:
        tasks = [compaction_case(llm), state_case(llm)]
    out = {"provider": provider, "model": args.model, "available": any(r["json_ok"] or r["output_tokens"] for r in cases + tasks),
           "requests": sent["n"], "errors": errors, "summary": summarize(cases, tasks), "cases": cases, "tasks": tasks,
           "gemini_reference": {"summary": summarize(gemini_reference(), []), "cases": gemini_reference()},
           "data_sha256": {"court": ce.check_frozen("court"), "long": ce.check_frozen("long")}}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("provider", "model", "available", "requests", "errors", "summary")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
