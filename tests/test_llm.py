"""Tests sans reseau : quotas, retries, journal, absence de la cle dans les sorties."""

import json
import subprocess
from pathlib import Path

import pytest

from src.llm import LLM, QuotaExceeded, RateLimiter, RetryableError, backoff, gemini_retry_delay

ROOT = Path(__file__).resolve().parent.parent
FAKE_KEY = "AIza" + "x" * 35  # construite ici pour ne pas declencher le precheck sur ce fichier


class Clock:
    def __init__(self, t=1_800_000_000.0):
        self.t = t

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s


class FakeProvider:
    name, model = "gemini", "fake-model"

    def __init__(self, fails=()):
        self.fails, self.calls = list(fails), 0

    def call(self, prompt, system, max_tokens, temperature):
        self.calls += 1
        if self.fails:
            raise self.fails.pop(0)
        return "OK", 10, 2


def test_rate_limiter_waits_for_rpm(tmp_path):
    c = Clock()
    lim = RateLimiter(rpm=2, tpm=10_000, rpd=100, usage_path=tmp_path / "u.jsonl", clock=c, sleep=c.sleep)
    t0 = c.t
    for _ in range(3):
        lim.acquire(10)
    assert c.t - t0 >= 60  # la 3e requete attend que la 1re sorte de la fenetre


def test_rate_limiter_waits_for_tpm(tmp_path):
    c = Clock()
    lim = RateLimiter(rpm=100, tpm=1000, rpd=100, usage_path=tmp_path / "u.jsonl", clock=c, sleep=c.sleep)
    lim.acquire(800)
    t0 = c.t
    lim.acquire(800)
    assert c.t - t0 >= 59


def test_request_larger_than_tpm_fails_fast(tmp_path):
    c = Clock()
    lim = RateLimiter(rpm=100, tpm=1000, rpd=100, usage_path=tmp_path / "u.jsonl", clock=c, sleep=c.sleep)
    t0 = c.t
    with pytest.raises(ValueError, match="1001"):
        lim.acquire(1001)
    assert c.t == t0 and lim.today == 0  # ni attente ni requete comptee


def test_daily_quota_counts_existing_log(tmp_path):
    c = Clock()
    path = tmp_path / "u.jsonl"
    lim = RateLimiter(rpm=100, tpm=10**6, rpd=3, usage_path=path, clock=c, sleep=c.sleep)
    rec = {"day": lim.day, "provider": "gemini"}
    path.write_text("\n".join(json.dumps(rec) for _ in range(3)) + "\n")
    lim = RateLimiter(rpm=100, tpm=10**6, rpd=3, usage_path=path, clock=c, sleep=c.sleep)
    with pytest.raises(QuotaExceeded):
        lim.acquire(1)


def test_retry_on_429_then_success(tmp_path):
    waits = []
    p = FakeProvider(fails=[RetryableError(429, 7.0), RetryableError(503)])
    llm = LLM(p, usage_path=tmp_path / "u.jsonl", sleep=waits.append)
    r = llm.generate("q")
    assert r.text == "OK" and r.attempts == 3 and p.calls == 3
    assert waits[0] == 8.0  # delai demande par l'API + 1 s
    rows = [json.loads(x) for x in (tmp_path / "u.jsonl").read_text().splitlines()]
    assert [x["status"] for x in rows] == [429, 503, 200] and rows[-1]["input_tokens"] == 10


def test_gives_up_after_max_attempts(tmp_path):
    p = FakeProvider(fails=[RetryableError(429)] * 10)
    with pytest.raises(RuntimeError, match="429"):
        LLM(p, usage_path=tmp_path / "u.jsonl", sleep=lambda s: None).generate("q")


def test_backoff_is_exponential_and_capped():
    assert 2 <= backoff(1, None) <= 2.5 and 8 <= backoff(3, None) <= 10
    assert backoff(10, None) <= 60 * 1.25 and backoff(1, 120.0) == 60


def test_retry_delay_parsing():
    details = {"error": {"code": 429, "details": [{"@type": "type.googleapis.com/google.rpc.RetryInfo", "retryDelay": "17s"}]}}
    assert gemini_retry_delay(details) == 17.0 and gemini_retry_delay({"error": {}}) is None


def test_key_never_in_repr_or_log(tmp_path, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", FAKE_KEY)
    from src.llm import GeminiProvider

    g = GeminiProvider("gemini-3.5-flash-lite")  # aucun appel reseau a la creation
    assert FAKE_KEY not in repr(g) and FAKE_KEY not in str(vars(g))
    llm = LLM(FakeProvider(), usage_path=tmp_path / "u.jsonl", sleep=lambda s: None)
    llm.generate("q")
    assert FAKE_KEY not in (tmp_path / "u.jsonl").read_text()


def test_precheck_blocks_google_key(tmp_path):
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    file = tmp_path / "config.txt"
    file.write_text(f"GEMINI_API_KEY={FAKE_KEY}\n")
    subprocess.run(["git", "add", "config.txt"], cwd=tmp_path, check=True)
    file.write_text("GEMINI_API_KEY=\n")

    result = subprocess.run(["bash", str(ROOT / "scripts/precheck.sh")],
                            cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 1
    assert "Possible secret in config.txt" in result.stdout
    assert FAKE_KEY not in result.stdout + result.stderr


def test_env_is_ignored_by_git():
    out = subprocess.run(["git", "check-ignore", ".env"], cwd=ROOT, capture_output=True, text=True)
    assert out.stdout.strip() == ".env"


def test_daily_quota_is_counted_per_model(tmp_path):
    c = Clock()
    path = tmp_path / "u.jsonl"
    day = RateLimiter(rpm=100, tpm=10**6, rpd=2, usage_path=path, clock=c, sleep=c.sleep).day
    gen = {"day": day, "provider": "gemini", "model": "gemini-3.5-flash-lite"}
    path.write_text("\n".join(json.dumps(gen) for _ in range(2)) + "\n")
    judge = RateLimiter(rpm=100, tpm=10**6, rpd=2, usage_path=path, model="gemini-3.1-flash-lite", clock=c, sleep=c.sleep)
    assert judge.today == 0
    judge.acquire(1)  # le quota du juge est intact
    gen_lim = RateLimiter(rpm=100, tpm=10**6, rpd=2, usage_path=path, model="gemini-3.5-flash-lite", clock=c, sleep=c.sleep)
    with pytest.raises(QuotaExceeded, match="gemini-3.5-flash-lite"):
        gen_lim.acquire(1)


def test_context_client_uses_its_own_key_and_quota(tmp_path, monkeypatch):
    """Client secondaire : CONTEXT_API_KEY, journal et quota separes ; le client de la generation ne change pas."""
    from src import llm as L
    from src.llm import GeminiProvider

    monkeypatch.delenv("CONTEXT_API_KEY", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", FAKE_KEY)
    with pytest.raises(RuntimeError, match="CONTEXT_API_KEY absente"):
        L.get_context_llm("gemini-3.5-flash-lite")
    GeminiProvider("gemini-3.5-flash-lite")  # generateur inchange : GEMINI_API_KEY
    monkeypatch.setenv("CONTEXT_API_KEY", FAKE_KEY)
    c = L.get_context_llm("gemini-3.5-flash-lite")
    assert c.usage_path == L.CONTEXT_USAGE_PATH != L.LLM_USAGE_PATH and c.limiter.path == L.CONTEXT_USAGE_PATH
    g = L.get_context_llm("gemma-4-26b-a4b-it")  # meme cle, meme journal, limites du modele
    assert (g.limiter.rpm, g.limiter.tpm, g.limiter.rpd, g.limiter.model) == (30, 16000, 14400, "gemma-4-26b-a4b-it")
    assert g.limiter.path == c.limiter.path and c.limiter.model == "gemini-3.5-flash-lite"
    monkeypatch.setattr(L, "CONTEXT_MODEL", "claude-haiku-5-5")
    with pytest.raises(RuntimeError, match="modele inconnu"):
        L.get_context_llm()


def test_gemma_gets_instructions_and_schema_in_the_message():
    """Gemma sur l'API Gemini : pas de consigne systeme ni de JSON contraint ; le schema passe par le message."""
    from src.conversation import RewriteOut, Summary
    from src.llm import GeminiProvider, LLM, parse_json

    seen = {}

    class Models:
        def generate_content(self, model, contents, config):
            seen.update(model=model, contents=contents, config=config)
            return type("R", (), {"text": '```json\n{"question": "Q ?"}\n```', "usage_metadata": None})()

    for model, system_ok in (("gemma-4-26b-a4b-it", False), ("gemini-3.5-flash-lite", True)):
        p = GeminiProvider.__new__(GeminiProvider)
        from google.genai import types
        p._types, p.model, p._client = types, model, type("C", (), {"models": Models()})()
        r = LLM(p, usage_path=Path("/dev/null")).generate("Nouveau message", system="Consigne", schema=RewriteOut)
        assert r.parsed.question == "Q ?" and (seen["config"].system_instruction == "Consigne") == system_ok
        assert (seen["config"].response_schema is None) != system_ok
        assert ("Consigne" in seen["contents"] and '"question"' in seen["contents"]) != system_ok
        assert seen["config"].max_output_tokens == 1024 + (0 if system_ok else 2048)
    assert parse_json('{"companies": ["Safran"]}', Summary).companies == ["Safran"]
