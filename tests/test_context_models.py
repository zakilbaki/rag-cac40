"""Adaptateur OpenAI-compatible, limiteur par jour de tokens, selection des modeles du contexte (sans reseau)."""
import json

import httpx
import pytest

from eval.conversation_baseline import RewriteOut, Summary
from src.llm import LLM, OpenAICompatProvider, QuotaExceeded, RateLimiter, RetryableError


def provider(handler, monkeypatch, extra=None):
    monkeypatch.setenv("TEST_COMPAT_KEY", "sk-test-0000")
    p = OpenAICompatProvider("groq", "openai/gpt-oss-20b", "https://example.invalid/v1", "TEST_COMPAT_KEY", extra=extra)
    p._http = httpx.Client(base_url="https://example.invalid/v1", transport=httpx.MockTransport(handler),
                           headers=p._http.headers)
    return p


def test_openai_compatible_provider_sends_json_mode_schema_and_extra(monkeypatch, tmp_path):
    seen = {}

    def handler(req):
        seen["auth"] = req.headers["authorization"]
        seen["body"] = json.loads(req.content)
        return httpx.Response(200, json={"choices": [{"message": {"content": '{"question": "Q ?"}'}}],
                                         "usage": {"prompt_tokens": 12, "completion_tokens": 5}})

    p = provider(handler, monkeypatch, extra={"reasoning_effort": "low"})
    r = LLM(p, usage_path=tmp_path / "u.jsonl").generate("msg", system="Consigne", schema=RewriteOut, tag="t")
    b = seen["body"]
    assert r.parsed.question == "Q ?" and (r.input_tokens, r.output_tokens) == (12, 5)
    assert b["response_format"] == {"type": "json_object"} and b["reasoning_effort"] == "low"
    assert b["messages"][0]["role"] == "system" and "Consigne" in b["messages"][0]["content"]
    assert '"question"' in b["messages"][0]["content"] and seen["auth"] == "Bearer sk-test-0000"
    log = (tmp_path / "u.jsonl").read_text()
    assert "sk-test" not in log and '"provider": "groq"' in log and "sk-test" not in repr(p)


def test_openai_compatible_provider_errors(monkeypatch):
    p = provider(lambda req: httpx.Response(429, headers={"retry-after": "3"}), monkeypatch)
    with pytest.raises(RetryableError) as e:
        p.call("m", None, 10, 0.0)
    assert e.value.retry_after == 3.0
    p = provider(lambda req: httpx.Response(400, json={"error": {"message": "json_validate_failed"}}), monkeypatch)
    with pytest.raises(RuntimeError, match="groq 400 : json_validate_failed"):
        p.call("m", None, 10, 0.0, schema=Summary)
    monkeypatch.delenv("TEST_COMPAT_KEY")
    with pytest.raises(RuntimeError, match="TEST_COMPAT_KEY absente"):
        OpenAICompatProvider("groq", "m", "https://example.invalid/v1", "TEST_COMPAT_KEY")


def test_rate_limiter_counts_tokens_per_day(tmp_path):
    path = tmp_path / "u.jsonl"
    path.write_text(json.dumps({"day": RateLimiter(1, 1, 1, path).day, "provider": "groq", "model": "m",
                                "input_tokens": 150000, "output_tokens": 40000}) + "\n")
    lim = RateLimiter(10, 8000, 100, path, provider="groq", model="m", sleep=lambda s: None, tpd=200000)
    assert (lim.today, lim.tokens_today) == (1, 190000)
    lim.acquire(5000)
    with pytest.raises(QuotaExceeded, match="tokens aujourd'hui"):
        lim.acquire(6000)


def test_context_client_registry(monkeypatch):
    from src import llm as L
    from src.config import CONTEXT_MODELS, context_limits

    monkeypatch.setenv("CONTEXT_API_KEY", "AQ.fake")
    monkeypatch.setenv("GROQ_API_KEY", "gsk_fake")
    for model in ("openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"):
        c = L.get_context_llm(model)
        assert c.provider.name == "groq" and context_limits(model) == (10, 8000, 100, 200000)
        assert (c.limiter.provider, c.limiter.tpd) == ("groq", 200000)
    assert L.get_context_llm("gemma-4-31b-it").limiter.rpm == 30 and CONTEXT_MODELS["gemma-4-31b-it"][0] == "gemini"
    monkeypatch.delenv("GROQ_API_KEY")
    with pytest.raises(RuntimeError, match="GROQ_API_KEY absente"):
        L.get_context_llm("openai/gpt-oss-20b")


def test_context_models_selection_stays_under_the_request_cap(monkeypatch, tmp_path, short_dev):
    from eval import context_models as cm
    from src import llm as L

    class Fake:
        name, model = "groq", "openai/gpt-oss-20b"

        def call(self, prompt, system, max_tokens, temperature, schema=None):
            if schema is RewriteOut:
                q = next(x for x in prompt.splitlines() if x.startswith("Nouveau message")).split(": ", 1)[1]
                return json.dumps({"question": q}), 100, 10
            return json.dumps({"companies": ["Safran", "LVMH", "TotalEnergies", "BNP Paribas", "Schneider Electric"],
                               "user_questions": ["tour 1 : question"]}), 200, 50

    monkeypatch.setattr(L, "get_context_llm", lambda model: LLM(Fake(), usage_path=tmp_path / "u.jsonl"))
    monkeypatch.setattr(cm, "OUT", tmp_path)
    monkeypatch.setattr("sys.argv", ["x", "--model", "openai/gpt-oss-20b"])
    cm.main()
    d = json.loads((tmp_path / "groq" / "openai__gpt-oss-20b.json").read_text())
    assert d["requests"] == 7 <= cm.MAX_REQUESTS and len(d["cases"]) == 5 and d["summary"]["json_valid"] == "7/7"
    assert d["summary"]["compaction_ok"] and d["summary"]["state_ok"]
    assert d["gemini_reference"]["summary"]["rewrite_ok"] == "5/5"
    with pytest.raises(SystemExit, match="deja mesure"):
        cm.main()
