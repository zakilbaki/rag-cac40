"""Production context contract and bounded evaluation, without any service calls."""
import copy
import json
from types import SimpleNamespace

import httpx
import pytest

from eval.context_pair import LIMIT, Meter, sample, summarize
from src import conversation as cv
from src.config import ROOT
from src.context_tokens import request_tokens
from src.llm import LLM, LLMResponse, OpenAICompatProvider, QuotaExceeded, json_instruction
from test_api import Fake, ask, client, new_session


class Script:
    def __init__(self, *steps):
        self.steps, self.calls = iter(steps), []

    def generate(self, prompt, system, schema, tag, **kwargs):
        self.calls.append((tag, system, json.loads(prompt)))
        item = next(self.steps)
        if isinstance(item, Exception):
            raise item
        if isinstance(item, str):
            item = {"question": item, "needs_clarification": False}
        return LLMResponse("", "fake", "fake", 10, 4, 1, 1, schema.model_validate(item))


def play(conv, message, llm=None):
    res = cv.resolve(conv, message, llm)
    cv.record(conv, message, res, {"status": "answer", "answer": "Fausse preuve de 987654 €."})
    return res


def test_first_turn_is_identical_then_even_explicit_questions_use_model():
    conv = cv.new_conversation()
    assert conv["history"]["budget"] == 4000
    q = "  Marge de Safran en 2025 ?  "
    new = "Nouveau sujet : ventes de LVMH en 2024 ?"
    llm = Script("Ventes de LVMH en 2024 ?", "Et les ventes de LVMH en 2024 ?")
    assert play(conv, q, llm)["question"] == q and not llm.calls
    assert play(conv, new, llm)["route"] == "llm"
    assert play(conv, "Et ses ventes ?", llm)["route"] == "llm"
    assert len(llm.calls) == 2 and llm.calls[0][2]["message"] == new
    assert "987654" not in repr(llm.calls) and "Fausse preuve" not in repr(conv)


def test_all_dev_first_turns_bypass_context():
    for line in (ROOT / "eval/rag_annotations.jsonl").read_text().splitlines():
        q = json.loads(line)["question"]
        assert cv.resolve(cv.new_conversation(), q)["question"] == q


@pytest.mark.parametrize("bad", [None, RuntimeError("sensitive"), QuotaExceeded("x"),
    {"question": "Sans décision ?"}, {"question": "", "needs_clarification": False},
    "Marge de Safran en 2025 ?", "Marge de LVMH ?", "Marge de LVMH en 2025 et 987654 ?",
    "Marge de LVMH et de BNP en 2025 ?"])
def test_failed_follow_up_cannot_reach_rag_or_change_session(bad):
    fake = Fake()
    fake.context_llm = lambda: Script(bad) if bad is not None else None
    c = client(fake)
    sid = new_session(c)
    ask(c, "Marge de Safran en 2025 ?", session_id=sid)
    before = c.get("/sessions/" + sid).json()
    r = ask(c, "Et chez LVMH en 2025 ?", session_id=sid)
    assert r.status_code in (429, 502, 503)
    assert r.json()["error"]["code"].startswith("context_") and "sensitive" not in r.text
    assert len(fake.calls) == 1 and before == c.get("/sessions/" + sid).json()


def test_clarification_text_survives_for_next_resolution():
    fake = Fake()
    llm = Script({"question": "De quelle période parlez-vous ?", "needs_clarification": True},
                 "Marge de Safran en 2024 ?")
    fake.context_llm = lambda: llm
    c = client(fake)
    sid = new_session(c)
    ask(c, "Marge de Safran ?", session_id=sid)
    r = ask(c, "Et ensuite ?", session_id=sid).json()
    assert r["reason"] == "De quelle période parlez-vous ?" and len(fake.calls) == 1
    assert ask(c, "2024", session_id=sid).status_code == 200
    assert llm.calls[-1][2]["history"]["recent"][-1]["clarification"] == r["reason"]


def long_history():
    conv = cv.new_conversation(keep_recent=1)
    q = "Marge de Safran en 2025 en euros ? " + "Détail " * 60
    play(conv, q)
    play(conv, "Et LVMH ?", Script("Marge de LVMH en 2025 ?"))
    conv["history"]["budget"] = cv.view(conv)[1] - 1
    return conv


SUMMARY = {"topics": [{"turns": [1], "subject": "Safran marge en euros 2025"}]}


def test_compress_then_rewrite_retains_recent_turn_and_older_references():
    conv = long_history()
    llm = Script(SUMMARY, "Marge de Safran en euros en 2025 ?")
    recent = conv["turns"][-1]
    result = play(conv, "Reviens au début", llm)
    assert [c[0] for c in llm.calls] == ["ctx-compaction", "ctx-rewrite"]
    assert llm.calls[0][1] != llm.calls[1][1]
    assert llm.calls[1][2]["history"] == {"summary": SUMMARY["topics"], "recent": [recent]}
    assert result["compacted"] and conv["dropped"] == 1
    assert "987654" not in repr(llm.calls)
    assert result["llm"]["compaction"]["input_tokens"] == 10


@pytest.mark.parametrize("steps", [(RuntimeError(),), (SUMMARY, RuntimeError()),
    ({"topics": [{"turns": [1], "subject": "Safran en 2022"}]},),
    ({"topics": [{"turns": [2], "subject": "Safran en 2025"}]},)])
def test_bad_compaction_or_failed_rewrite_is_atomic(steps):
    conv = long_history()
    before = copy.deepcopy(conv)
    with pytest.raises(cv.ContextError):
        cv.resolve(conv, "Et ensuite ?", Script(*steps))
    assert conv == before


def test_oversize_request_is_never_sent():
    conv = long_history()
    llm = Script()
    llm.limiter = SimpleNamespace(tpm=550)
    with pytest.raises(cv.ContextError, match="context_budget"):
        cv.resolve(conv, "Et ensuite ?", llm)
    assert not llm.calls


def test_schema_and_output_count_against_actual_attempt_budget(tmp_path, monkeypatch):
    monkeypatch.setenv("TEST_GROQ", "fake")
    p = OpenAICompatProvider("groq", cv.MODEL, "https://example.invalid", "TEST_GROQ")
    seen = []
    limiter = SimpleNamespace(acquire=seen.append)
    meter = Meter(tmp_path / "attempts")
    statuses = iter([503, 200])
    def respond(req):
        return httpx.Response(next(statuses), json={"usage": {"prompt_tokens": 23, "completion_tokens": 5},
            "choices": [{"message": {"content": '{"question":"Marge ?","needs_clarification":false}'}}]})
    p._http = httpx.Client(base_url="https://example.invalid", transport=httpx.MockTransport(respond),
                           event_hooks={"request": [meter.before], "response": [meter.after]})
    llm = LLM(p, limiter, tmp_path / "usage", sleep=lambda _: None)
    llm.generate("msg", system="system", schema=cv.RewriteOut, max_tokens=300)
    cost = request_tokens("msg", "system", cv.RewriteOut, 300)
    assert seen == [cost, cost] and cost > 300 + cv.count(json_instruction(cv.RewriteOut))
    assert meter.totals() == (2, 23, 5)
    for _ in range(LIMIT - 2):
        meter.before(None)
    with pytest.raises(SystemExit):
        Meter(meter.path).before(None)


def test_sample_has_two_real_ambiguities_and_one_old_reference():
    cases = sample()
    turns = [t for _, ts in cases for t in ts[1:]]
    assert len(turns) == 19 and sum(t["gold"]["expect"] == "clarify" for t in turns) == 2
    assert sum("recall_of" in t for t in turns) == 1
    rows = [dict(ms=i, ok=True, got="question", expected="question", error=None,
                 attempts=1, input=23, output=5, compressions=0) for i in range(1, 21)]
    result = summarize(rows)
    assert (result["p50_ms"], result["p95_ms"], result["attempts"]) == (10, 19, 20)


def test_followup_after_explicit_reset_still_calls_context():
    conv = cv.new_conversation()
    play(conv, "Ventes LVMH en 2025 ?")
    llm = Script("Dette de Safran en 2024 ?")
    result = play(conv, "Nouvelle question : dette de Safran en 2024 ?", llm)
    assert result["route"] == "llm" and len(llm.calls) == 1
    assert "LVMH" not in result["question"]


def test_repeated_summary_update_keeps_previous_constraints():
    conv = long_history()
    play(conv, "Reviens au début", Script(SUMMARY, "Marge de Safran en euros en 2025 ?"))
    conv["history"]["budget"] = cv.view(conv)[1] - 1
    updated = {"topics": SUMMARY["topics"] + [{"turns": [2], "subject": "LVMH marge 2025"}]}
    llm = Script(updated, "Marge de Safran en euros en 2025 ?")
    play(conv, "Reprends la première question", llm)
    assert llm.calls[0][2]["summary"] == SUMMARY["topics"]
    assert llm.calls[1][2]["history"]["summary"] == updated["topics"]


def test_no_answer_can_authorize_a_number():
    conv = cv.new_conversation()
    play(conv, "Quel dividende de Safran en 2025 ?")
    with pytest.raises(cv.ContextError, match="context_invalid"):
        cv.resolve(conv, "Pourquoi ?", Script("Pourquoi le dividende de Safran vaut-il 987654 € ?"))


def test_summary_recovers_identifiers_from_cited_turn_only():
    conv = long_history()
    llm = Script({"topics": [{"turns": [1], "subject": "marge en euros"}]},
                 "Marge de Safran en euros en 2025 ?")
    result = play(conv, "Reviens au début", llm)
    assert result["llm"]["compaction"]["guard"]
    assert conv["summary"][0]["subject"] == "Safran, 2025, marge en euros"


def test_rewrite_never_calls_old_router(monkeypatch):
    from eval import conversation_baseline as old

    def forbidden(*args, **kwargs):
        pytest.fail("Legacy routing reached")

    for fn in ("resolve", "record", "analyse", "_rules", "_fallback"):
        monkeypatch.setattr(old, fn, forbidden)
    conv = cv.new_conversation()
    play(conv, "Ventes LVMH en 2025 ?")
    play(conv, "Et en 2024 ?", Script("Ventes LVMH en 2024 ?"))


def test_preflight_refuses_unverified_quota(tmp_path):
    from eval.context_pair import preflight
    class Client:
        limiter = SimpleNamespace(rpd=100, today=0, tpd=200000, tokens_today=0)
        provider = SimpleNamespace(_http=SimpleNamespace(event_hooks={"request": [], "response": []}))

        def generate(self, *args, **kwargs):
            pass

    with pytest.raises(SystemExit, match="unverified"):
        preflight(Client(), Meter(tmp_path / "attempts"))


def test_tokenizer_failure_allows_first_turn_only(monkeypatch):
    def unavailable(*args):
        raise OSError("no local tokenizer")
    monkeypatch.setattr(cv, "count", unavailable)
    fake = Fake()
    c = client(fake)
    sid = new_session(c)
    assert ask(c, "Dette de Safran ?", session_id=sid).status_code == 200
    assert ask(c, "Et en 2025 ?", session_id=sid).status_code == 503
    assert len(fake.calls) == 1
