import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ids(name):
    return {json.loads(l)["id"] for l in open(ROOT / "eval" / name, encoding="utf-8")}


def test_three_paraphrases_per_question():
    rows = [json.loads(l) for l in open(ROOT / "eval/questions_paraphrases.jsonl", encoding="utf-8")]
    count = Counter(r["id"] for r in rows)
    assert set(count.values()) == {3}
    assert {r["type"] for r in rows} == {"syn", "syntax", "concept"}
    assert all(r["question"].strip() for r in rows)
    assert set(count) <= ids("questions_claude.jsonl") | ids("questions_user.jsonl")
