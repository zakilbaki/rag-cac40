"""Compare Gemini with revised GPT-OSS on the same recorded conversation prefixes."""
from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path

from dotenv import dotenv_values

from eval.context_pair import sample, step, summarize
from src import conversation as cv
from src.config import CONTEXT_GEMINI_TEST_KEY, CONTEXT_GEMINI_TEST_MODEL, ROOT
from src.context_tokens import gemini_text_budget
from src.llm import get_context_llm

LIMIT = 30
REFERENCE = ROOT / "results/context_pair_recheck.json"
LEDGER = ROOT / ".cache/llm/context_gemini_attempts.jsonl"
REPORT = ROOT / "results/context_gemini.json"


def cases():
    rows = json.loads(REFERENCE.read_text())["rows"]["B"]
    indexed = {r["case"]: r for r in rows}
    pairs = []
    for name, turns in sample():
        conv = cv.new_conversation(budget=4000)
        first = turns[0]
        cv.record(conv, first["message"], cv.resolve(conv, first["message"]), {"status": first["rag_status"]})
        for i, turn in enumerate(turns[1:], 2):
            label = f"B/{name}/{i}"
            row = indexed[label]
            if row["message"] != turn["message"] or row["compressions"]:
                raise ValueError(f"Recorded history cannot be reproduced for {label}")
            # Record the reference outcome only after taking a snapshot of its input.
            prefix = conv | {"state": conv["state"].copy(), "turns": conv["turns"].copy()}
            if cv.view(prefix, gemini_text_budget)[1] > 4000:
                raise ValueError(f"Recorded history exceeds the Gemini replay budget for {label}")
            pairs.append((label, prefix, turn, row))
            if row["route"] == "error":
                continue
            status = "clarify" if row["route"] == "clarification" else turn["rag_status"]
            reason = row["clarification"] or ""
            cv.record(conv, turn["message"], row | {"compacted": False}, {"status": status, "reason": reason})
    if len(pairs) != 19 or len(indexed) != 19:
        raise ValueError("Expected the same 19 follow-ups as revised GPT-OSS")
    return pairs


class Attempts:
    def __init__(self, path, provider_call, limit=LIMIT):
        self.path, self.provider_call = path, provider_call
        self.limit = limit
        self.label = "key_check"
        self.calls = self.inputs = self.outputs = 0

    def call(self, *args, **kwargs):
        from fcntl import LOCK_EX, flock

        with self.path.open("a+") as ledger:
            flock(ledger, LOCK_EX)
            ledger.seek(0)
            if sum(1 for _ in ledger) >= self.limit:
                raise SystemExit("Gemini attempt limit reached")
            ledger.write(json.dumps({"case": self.label}) + "\n")
            ledger.flush()
            os.fsync(ledger.fileno())
        self.calls += 1
        try:
            content, inputs, outputs = self.provider_call(*args, **kwargs)
        except Exception as exc:
            if self.label == "key_check":
                status = re.match(r"Gemini (\d{3})\b", str(exc))
                code = status[1] if status else getattr(exc, "code", None)
                print(f"Gemini probe failure: {type(exc).__name__} (HTTP {code or 'unavailable'})", flush=True)
            raise
        self.inputs += inputs
        self.outputs += outputs
        return content, inputs, outputs

    def totals(self):
        return self.calls, self.inputs, self.outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--retry-key-check", action="store_true")
    parser.add_argument("--env-file", type=Path, default=ROOT / ".env")
    opts = parser.parse_args()
    pairs = cases()
    if not opts.live:
        print(f"{len(pairs)} fixed histories ready")
        return
    if not opts.env_file.is_file():
        raise SystemExit("The selected .env file is missing")
    key = (dotenv_values(opts.env_file).get(CONTEXT_GEMINI_TEST_KEY) or "").strip()
    if not key:
        raise SystemExit(f"Fill {CONTEXT_GEMINI_TEST_KEY} before starting")
    os.environ[CONTEXT_GEMINI_TEST_KEY] = key
    llm = get_context_llm(CONTEXT_GEMINI_TEST_MODEL, gemini_test=True)
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    if REPORT.exists():
        raise SystemExit("A Gemini report already exists")
    prior_attempts = 0
    if opts.retry_key_check:
        prior = [json.loads(line) for line in LEDGER.read_text().splitlines()]
        prior_attempts = len(prior)
        if not prior or any(row["case"] != "key_check" for row in prior) or LIMIT - prior_attempts < 20:
            raise SystemExit("Cannot resume this campaign")
    else:
        LEDGER.touch(exist_ok=False)
    meter = Attempts(LEDGER, llm.provider.call)
    llm.provider.call = meter.call
    try:
        # Anonymous synthetic history, with the same prompt and schema as the replay.
        probe = cv.new_conversation(budget=4000)
        cv.record(probe, "Quelle était la marge de Safran en 2025 ?",
                  cv.resolve(probe, "Quelle était la marge de Safran en 2025 ?"), {"status": "answer"})
        result = cv.resolve(probe, "Et en 2024 ?", llm)
        if result["route"] != "llm":
            raise SystemExit("Structured key check did not produce a standalone question")
        rows = [step(label, cv, prefix, turn, llm, meter, cues=None) for label, prefix, turn, _ in pairs]
    except cv.ContextError as exc:
        raise SystemExit(f"Gemini key check failed ({exc.code})") from None
    data = {"model": CONTEXT_GEMINI_TEST_MODEL, "history": "fixed revised GPT-OSS prefixes",
            "summary": {"gemini": summarize(rows), "gpt_oss": summarize([row for *_, row in pairs])},
            "totals_including_key_check": (prior_attempts + meter.calls, meter.inputs, meter.outputs), "rows": rows}
    REPORT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(data["summary"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
