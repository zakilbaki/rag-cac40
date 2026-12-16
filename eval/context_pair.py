"""Small, paired construction-only replay. No retrieval, generator, cache or judge."""
from __future__ import annotations

import argparse
import copy
import json
import math
import time
from functools import partial
from pathlib import Path

from eval import conversation_baseline as baseline, conversation_eval as scoring
from src import conversation as systematic
from src.companies import detect_companies
from src.config import CHUNKS_PATH, ROOT
from src.cues import question_cues, vocabulary
from src.llm import get_context_llm

SAMPLE = (("L1", 1, 12), ("L1", 13, 15), ("L4", 5, 8), ("L4", 24, 27))
LIMIT = 60
LEDGER = ROOT / ".cache/llm/context_pair_attempts.jsonl"
OUTPUT = ROOT / ".cache/llm/context_pair.json"


def sample():
    scoring.check_frozen("long")
    data = {x["conv"]: x["turns"] for x in scoring.load("construction", "long")}
    return [(f"{key}.{start}", data[key][start-1:end]) for key, start, end in SAMPLE]


class Meter:
    """Reserve each HTTP attempt on disk before sending, including probe and retries."""
    def __init__(self, path):
        self.path = path
        self.label = "quota"
        self.remaining = self.tpm = None
        self.calls = self.inputs = self.outputs = 0

    def before(self, request):
        import fcntl
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a+") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.seek(0)
            if sum(1 for _ in f) >= LIMIT or self.remaining == 0:
                raise SystemExit("Request budget exhausted")
            f.write(json.dumps({"case": self.label, "time": int(time.time())}) + "\n")
            f.flush()
        self.calls += 1

    def after(self, response):
        h = response.headers
        if "x-ratelimit-remaining-requests" in h:
            self.remaining = int(h["x-ratelimit-remaining-requests"])
        if "x-ratelimit-remaining-tokens" in h:
            self.tpm = int(h["x-ratelimit-remaining-tokens"])
        if response.status_code == 200:
            response.read()
            usage = response.json().get("usage") or {}
            self.inputs += usage.get("prompt_tokens", 0)
            self.outputs += usage.get("completion_tokens", 0)

    def totals(self):
        return self.calls, self.inputs, self.outputs


def preflight(llm, meter):
    lim = llm.limiter
    left = lim.rpd - lim.today
    tokens = lim.tpd - lim.tokens_today
    print("Local requests and tokens left", left, tokens, flush=True)
    if left < 40 or tokens < 80000:
        raise SystemExit("Insufficient local quota for the paired sample")
    http = llm.provider._http
    http.event_hooks["request"].append(meter.before)
    http.event_hooks["response"].append(meter.after)
    llm.generate("Return OK.", max_tokens=32, tag="ctx-quota")
    print("Groq remaining RPD and TPM", meter.remaining, meter.tpm, flush=True)
    if meter.remaining is None or meter.remaining < 39 or not meter.tpm:
        raise SystemExit("Insufficient or unverified Groq quota")
    return {"remaining_requests": meter.remaining, "remaining_tpm": meter.tpm,
            "attempts": meter.calls, "input": meter.inputs, "output": meter.outputs}


def step(label, engine, conv, turn, llm, meter, cues):
    meter.label = label
    before = meter.totals()
    t0 = time.perf_counter()
    error = None
    try:
        extra = {"cues": cues} if engine is baseline else {}
        res = engine.resolve(conv, turn["message"], llm=llm, **extra)
        # No gold entities or expected rewrite passed back to either engine.
        out = engine.clarify_output(res) if res["route"] == "clarification" else {
            "status": turn["rag_status"], "answer": turn.get("sim_answer", ""),
            "retrieved": [{"company": c} for c in detect_companies(res["question"])]}
        engine.record(conv, turn["message"], res, out)
        score = scoring.score(turn, res)
    except systematic.ContextError as exc:
        error = exc.code
        res = {"route": "error", "question": "", "llm": exc.usage}
        score = {"ok": False, "got": "error"}
    elapsed = (time.perf_counter() - t0) * 1000
    calls, inp, outp = (x-y for x, y in zip(meter.totals(), before))
    return dict(case=label, message=turn["message"], expected=turn["gold"]["expect"],
                category=turn["category"], question=res["question"], route=res["route"],
                clarification=res.get("reason") if res["route"] == "clarification" else None,
                error=error, ms=round(elapsed, 2), attempts=calls, input=inp, output=outp,
                compressions=res["llm"]["compaction"]["calls"], **score)


def summarize(rows):
    times = sorted(r["ms"] for r in rows)
    def pct(p):
        return times[math.ceil(p * len(times))-1]
    return dict(n=len(rows), correct=sum(r["ok"] for r in rows),
                justified=sum(r["got"] == r["expected"] == "clarify" for r in rows),
                unjustified=sum(r["got"] == "clarify" and r["expected"] != "clarify" for r in rows),
                missed=sum(r["got"] != "clarify" and r["expected"] == "clarify" for r in rows),
                errors=sum(bool(r["error"]) for r in rows),
                leaks=sum(bool(r.get("leak_companies") or r.get("leak_periods")) for r in rows),
                omissions=sum(bool(r.get("miss_companies") or r.get("miss_periods")) for r in rows),
                p50_ms=pct(.5), p95_ms=pct(.95),
                **{k: sum(r[k] for r in rows) for k in ("attempts", "input", "output", "compressions")})


def replay(cases, llm, meter, cues, arms="AB"):
    rows = {arm: [] for arm in arms}
    checks = {}
    for idx, (name, turns) in enumerate(cases):
        for arm in (arms if idx % 2 == 0 else arms[::-1]):
            engine = baseline if arm == "A" else systematic
            conv = engine.new_conversation(budget=4000)
            for i, t in enumerate(turns):
                label = f"{arm}/{name}/{i+1}"
                if name == "L1.1" and i == 11 and arm == "B":
                    checks["compression"] = (engine, copy.deepcopy(conv), t)
                if name == "L1.1" and i == 2:
                    bad = copy.deepcopy(conv)
                    bad["turns"][-1]["question"] = "Quelle est la marge opérationnelle de Safran en 2025 ?"
                    if arm == "A":
                        bad["state"]["base_question"] = bad["turns"][-1]["question"]
                        bad["state"]["companies"] = ["Safran"]
                    checks["propagation_" + arm] = (engine, bad, t)
                row = step(label, engine, conv, t, llm, meter, cues)
                if i:
                    rows[arm].append(row)
                print(label, row["route"], row["ok"], meter.calls, flush=True)
    probes = {}
    for name, (engine, conv, t) in checks.items():
        if name == "compression":
            size = systematic.view(conv)[1]
            conv["history"]["budget"] = int(size * .90)
        probes[name] = step(name, engine, conv, t, llm, meter, cues)
        if name == "compression":
            probes[name].update(history_before=size, reduced_budget=conv["history"]["budget"],
                                folded=conv["dropped"], summary=conv["summary"])
    return {"summary": {k: summarize(v) for k, v in rows.items()}, "checks": probes, "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--recheck-b", action="store_true", help="One B-only follow-up within the same cap")
    parser.add_argument("--chunks", type=Path, default=CHUNKS_PATH)
    args = parser.parse_args()
    cases = sample()
    print("Follow-ups per arm", sum(len(t)-1 for _, t in cases))
    if not args.live:
        return
    path = OUTPUT
    if args.recheck_b:
        path = path.with_name("context_pair_recheck.json")
        if not OUTPUT.exists() or not LEDGER.exists() or path.exists():
            raise SystemExit("Recheck requires exactly one completed paired run")
        log = LEDGER.read_text().splitlines()
        attempts = len(log)
        if attempts != json.loads(OUTPUT.read_text())["totals"][0] or LIMIT - attempts < 23:
            raise SystemExit("Attempt ledger mismatch or insufficient budget")
        # Start the new limiter outside the previous campaign's minute window.
        time.sleep(max(0, json.loads(log[-1])["time"] + 61 - time.time()))
    elif OUTPUT.exists() or LEDGER.exists():
        raise SystemExit("Existing campaign. Refusing to duplicate real calls.")
    cues = partial(question_cues, df=vocabulary(args.chunks))
    systematic.count("warmup")
    llm = get_context_llm(systematic.MODEL)
    meter = Meter(LEDGER)
    quota = preflight(llm, meter)
    report = replay(cases, llm, meter, cues, arms="B" if args.recheck_b else "AB")
    report.update(model=systematic.MODEL, preflight=quota, totals=meter.totals(),
                  data_sha256=scoring.check_frozen("long"))
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(report["summary"], report["totals"])


if __name__ == "__main__":
    main()
