"""Run a bounded development check or a single frozen control replay."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

from dotenv import dotenv_values

from eval import conversation_eval as dataset
from eval.context_gemini import Attempts, LEDGER, LIMIT, cases
from eval.context_pair import step, summarize
from src import conversation as cv
from src.config import CONTEXT_GEMINI_TEST_KEY, CONTEXT_GEMINI_TEST_MODEL, ROOT, context_limits
from src.llm import get_context_llm

DEV_CASES = {"B/L4.5/2", "B/L4.5/3", "B/L4.24/2", "B/L1.1/2", "B/L1.1/3", "B/L1.1/12", "B/L1.13/3"}
AMBIGUITY_CASES = {"B/L4.5/3", "B/L4.24/2"}
CONTROL_LIMIT = 60
CONTROL_LEDGER = LEDGER.with_name("context_control_attempts.jsonl")
DEV_REPORT = ROOT / "results/context_gemini_prompt_check.json"
FINAL_DEV_REPORT = DEV_REPORT.with_name("context_gemini_prompt_frozen.json")
CONTROL_REPORT = CONTROL_LEDGER.with_name("context_control.json")


def fingerprint():
    names = ("src/conversation.py", "src/config.py", "src/context_tokens.py", "src/llm.py",
             "eval/context_validation.py", "eval/context_pair.py", "eval/context_gemini.py")
    digest = hashlib.sha256()
    for name in names:
        digest.update((ROOT / name).read_bytes())
    return digest.hexdigest()


def client(env_file):
    key = (dotenv_values(env_file).get(CONTEXT_GEMINI_TEST_KEY) or "").strip()
    if not key:
        raise SystemExit("Gemini context key missing")
    os.environ[CONTEXT_GEMINI_TEST_KEY] = key
    return get_context_llm(CONTEXT_GEMINI_TEST_MODEL)


def development(llm, final=False):
    report = FINAL_DEV_REPORT if final else DEV_REPORT
    if report.exists() or (final and not DEV_REPORT.exists()):
        raise SystemExit("Development check already completed")
    prior = len(LEDGER.read_text().splitlines())
    labels = AMBIGUITY_CASES if final else DEV_CASES
    selected = [case for case in cases() if case[0] in labels]
    if len(selected) != len(labels) or LIMIT - prior < len(selected):
        raise SystemExit("Insufficient development budget")
    meter = Attempts(LEDGER, llm.provider.call)
    llm.provider.call = meter.call
    rows = [step(label, cv, prefix, turn, llm, meter, None) for label, prefix, turn, _ in selected]
    data = {"fingerprint": fingerprint(), "summary": summarize(rows), "rows": rows,
            "attempts": meter.calls, "campaign_attempts": prior + meter.calls}
    report.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(data["summary"], ensure_ascii=False), flush=True)


def control(llm, frozen):
    if fingerprint() != frozen or json.loads(FINAL_DEV_REPORT.read_text())["fingerprint"] != frozen:
        raise SystemExit("Control requires the exact configuration validated in development")
    if min(context_limits(CONTEXT_GEMINI_TEST_MODEL)[2], llm.limiter.rpd) - llm.limiter.today < CONTROL_LIMIT:
        raise SystemExit("Insufficient daily quota in the local journal")
    print(f"Local daily allowance remaining: {llm.limiter.rpd - llm.limiter.today}", flush=True)
    data_hash = dataset.check_frozen()
    conversations = dataset.load("controle")
    followups = sum(len(c["turns"]) - 1 for c in conversations)
    if len(conversations) != 15 or followups + 1 > CONTROL_LIMIT:
        raise SystemExit("Unexpected control set size")
    CONTROL_LEDGER.touch(exist_ok=False)
    meter = Attempts(CONTROL_LEDGER, llm.provider.call, limit=CONTROL_LIMIT)
    llm.provider.call = meter.call
    try:
        # A structured request confirms service availability before any control prompt.
        llm.generate("Reformulez « Dette de Safran en 2025 ? ».",
                     system=cv.REWRITE_SYSTEM, schema=cv.RewriteOut, max_tokens=cv.REWRITE_OUTPUT,
                     tag="context-control-probe")
    except Exception:
        raise SystemExit("Gemini quota/availability probe failed") from None
    print(f"Gemini probe passed. Replaying {followups} follow-ups.", flush=True)
    rows = []
    for entry in conversations:
        conv = cv.new_conversation(budget=4000, keep_recent=3, summary_tokens=500)
        for i, turn in enumerate(entry["turns"], 1):
            label = f"{entry['conv']}/{i}"
            row = step(label, cv, conv, turn, llm, meter, None)
            rows.append(row | {"gold": turn["gold"], "first": i == 1})
        print(f"{entry['conv']} complete", flush=True)
    data = {"fingerprint": frozen, "dataset": data_hash, "conversations": len(conversations),
            "summary": summarize([row for row in rows if not row["first"]]),
            "totals_including_probe": meter.totals(), "rows": rows}
    CONTROL_REPORT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(data["summary"], ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=["development", "development-final", "control", "fingerprint"])
    parser.add_argument("--env-file", type=Path, default=ROOT / ".env")
    parser.add_argument("--frozen")
    opts = parser.parse_args()
    if opts.phase == "fingerprint":
        print(fingerprint())
    elif opts.phase.startswith("development"):
        development(client(opts.env_file), final=opts.phase == "development-final")
    else:
        control(client(opts.env_file), opts.frozen)


if __name__ == "__main__":
    main()
