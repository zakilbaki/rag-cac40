"""Offline context fixtures. No tokenizer downloads or mixed-split data reads."""
import hashlib
import json
import socket
from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def isolated_unit_tests(monkeypatch):
    root = Path(__file__).resolve().parents[1]
    original = Path.open

    def checked_open(path, *args, **kwargs):
        target = path.resolve()
        if (target.is_relative_to(root / "question") or target == root / "eval/conversations_dev.jsonl"
                or target == root / "results/conversation_dev/controle.json"):
            pytest.fail("Reserved evaluation data accessed by a unit test")
        return original(path, *args, **kwargs)

    def offline(*args, **kwargs):
        pytest.fail("Unexpected network connection in a unit test")

    monkeypatch.setattr(Path, "open", checked_open)
    monkeypatch.setattr(socket.socket, "connect", offline)


@pytest.fixture(autouse=True)
def offline_encoding(monkeypatch):
    from src import context_tokens

    class Encoder:
        def encode_ordinary(self, text):
            return range((len(text) + 2) // 3)

    monkeypatch.setattr(context_tokens, "encoding", Encoder)


@pytest.fixture
def short_dev(tmp_path, monkeypatch):
    """Rebuild short segments from construction-only inputs for legacy replay tests."""
    from eval import build_long_conversations as builder, conversation_eval as ce

    cases = {}
    for row in ce.load("construction", "long"):
        for t in row["turns"]:
            if "source" in t:
                cases.setdefault(t["source"], []).append(
                    {k: v for k, v in t.items() if k not in ("segment", "source", "sim_answer")})
    # Two model-selection cases are absent from the long data. Only routing is
    # tested here, so use their recorded user messages with synthetic labels.
    for r in json.loads((ce.OUT / "construction.json").read_text())["rows"]:
        if r["conv"] in ("c11", "c43"):
            cases.setdefault(r["conv"], []).append({
                "category": r["category"], "message": r["message"], "rag_status": "answer",
                "gold": {"expect": "question", "companies": [], "periods": None, "contains": []}})
    data, sha = tmp_path / "short.jsonl", tmp_path / "short.sha256"
    data.write_text("".join(json.dumps(dict(conv=c, split="construction", turns=ts)) + "\n"
                            for c, ts in cases.items()))
    sha.write_text(hashlib.sha256(data.read_bytes()).hexdigest())
    monkeypatch.setitem(ce.DATASETS, "court", (data, sha))
    monkeypatch.setattr(builder, "SOURCE", data)
    return cases
