"""Offline safeguards for the dedicated Gemini context replay."""
from types import SimpleNamespace

import pytest

from eval.context_gemini import Attempts, LIMIT, cases
from src import conversation as cv
from src.config import CONTEXT_GEMINI_TEST_KEY, CONTEXT_GEMINI_TEST_MODEL
from src.context_tokens import gemini_request_tokens
from src.llm import get_context_llm


def test_replay_prefixes_are_taken_from_revised_gpt_oss():
    pairs = cases()
    assert len(pairs) == 19
    assert pairs[0][1]["state"]["turn"] == 1
    assert pairs[1][1]["turns"][-1]["question"] == pairs[0][3]["question"]


def test_dedicated_key_and_reservation(monkeypatch, tmp_path):
    from src import llm as module

    keys = []

    class Provider:
        name = "gemini"

        def __init__(self, model, key_env):
            self.model = model
            keys.append(key_env)

        def call(self, *args, **kwargs):
            return '{"question":"Dette de Safran en 2025 ?","needs_clarification":false}', 100, 8

    monkeypatch.setattr(module, "GeminiProvider", Provider)
    monkeypatch.setattr(module, "CONTEXT_USAGE_PATH", tmp_path / "usage.jsonl")
    llm = get_context_llm(CONTEXT_GEMINI_TEST_MODEL, gemini_test=True)
    observed = []
    llm.limiter = SimpleNamespace(acquire=observed.append)
    result = llm.generate("Dette ?", system=cv.REWRITE_SYSTEM, schema=cv.RewriteOut, max_tokens=512)
    assert keys == [CONTEXT_GEMINI_TEST_KEY]
    assert observed == [gemini_request_tokens("Dette ?", cv.REWRITE_SYSTEM, cv.RewriteOut, 512)]
    assert (result.input_tokens, result.output_tokens) == (100, 8)


def test_failed_attempts_share_the_persistent_limit(tmp_path):
    def failed(*args, **kwargs):
        raise RuntimeError("fake failure")

    ledger = tmp_path / "attempts"
    meter = Attempts(ledger, failed)
    for _ in range(LIMIT):
        with pytest.raises(RuntimeError):
            meter.call()
    with pytest.raises(SystemExit, match="limit"):
        Attempts(ledger, failed).call()
    assert len(ledger.read_text().splitlines()) == LIMIT
