"""API FastAPI (src/api.py) avec un faux RAG : aucun modele charge, aucun appel Gemini ni Elasticsearch."""
import asyncio
import copy
import io
import json
import logging
import threading
import time
from datetime import datetime

import httpx
import pytest
from fastapi.testclient import TestClient

from src import api
from src.llm import LLM, PACIFIC, QuotaExceeded, RetryableError

S1 = {"label": "S1", "chunk_id": "LVMH-2025-00108", "company": "LVMH", "pages": [35, 36], "score": 0.99}
S2 = {"label": "S2", "chunk_id": "LVMH-2025-00200", "company": "LVMH", "pages": [40], "score": 0.5}
CLAIM = {"statement": "Les ventes de LVMH s'élèvent à 80,8 milliards d'euros.", "kind": "extracted", "calculation": "",
         "sources": [{"label": "S1", "chunk_id": "LVMH-2025-00108", "company": "LVMH", "document": "lvmh_2025.pdf", "pages": [35, 36]}]}


def rag_out(status="answer", adaptive=True, **kw):
    """Sortie au format de src.graph.answer (adaptive) ou src.rag.answer."""
    answered = status in ("answer", "partial")
    out = {"question": "q", "companies": ["LVMH"], "retrieved": [S1, S2], "status": status,
           "answer": CLAIM["statement"] if answered else "", "claims": [CLAIM] if answered else [],
           "rejected_claims": [], "reason": {"answer": "", "partial": "il manque 2024", "abstain": "rien dans les extraits",
                                             "clarify": "De quelle entreprise parlez-vous ?"}[status],
           "errors": [], "warnings": [], "timings_ms": {"retrieval": 10.0, "llm": 20.0}, "tokens": {"input": 100, "output": 10},
           "model": "gemini/fake"}
    if adaptive:
        out |= {"adaptive": {"passages": 1, "budget": {"llm": 3, "searches": 2, "reranks": 2}, "requetes": [], "provenance": {}},
                "trace": [{"noeud": "rechercher", "ms": 1.0}]}
    return copy.deepcopy(out | kw)


class Fake:
    """Faux RAG : compte les calculs simultanes ; gate (threading.Event) bloque chaque calcul jusqu'a set()."""

    def __init__(self, out=None, raise_fn=None, gate=None, delay=0.0, key=True, es=True, load_gate=None, load_error=None):
        self.out, self.raise_fn, self.gate, self.delay = out or rag_out(), raise_fn, gate, delay
        self.key, self.es, self.load_gate, self.load_error = key, es, load_gate, load_error
        self.lock = threading.Lock()
        self.calls, self.ends, self.active, self.max_active = [], [], 0, 0

    def context_llm(self):
        return self

    def generate(self, prompt, schema, **kwargs):
        from src.llm import LLMResponse
        msg = json.loads(prompt)["message"]
        scripted = {
            "Et pour LVMH ?": ("Quelle est la marge opérationnelle de LVMH en 2025 ?" if "2025" in prompt else "Quelle est la marge de LVMH ?", []),
            "Et son résultat net ?": ("De quelle société parlez-vous ?", ["LVMH", "Safran"]),
            "Safran": ("Quel est le résultat net de Safran en 2025 ?", []),
        }
        q, choices = scripted.get(msg, (msg, []))
        parsed = schema(question=q, needs_clarification=bool(choices), options=choices)
        return LLMResponse("{}", "fake", "fake", 10, 5, 1, 1, parsed)

    def load(self):
        if self.load_gate:
            assert self.load_gate.wait(5)
        if self.load_error:
            raise self.load_error
        return {"device": "cpu"}

    def answer(self, question, mode):
        with self.lock:
            self.active += 1
            self.max_active = max(self.max_active, self.active)
            self.calls.append((question, mode, time.perf_counter()))
        try:
            if self.gate:
                assert self.gate.wait(5)
            time.sleep(self.delay)
            if self.raise_fn:
                self.raise_fn()
            return copy.deepcopy(self.out)
        finally:
            with self.lock:
                self.active -= 1
                self.ends.append(time.perf_counter())

    def page(self, document, page, highlight, zoom):
        if document != "lvmh_2025.pdf":
            raise KeyError(document)
        if page > 3:
            raise IndexError(page)
        self.pages = getattr(self, "pages", []) + [(document, page, highlight, zoom)]
        return b"\x89PNG-" + str(page).encode(), 3

    def excerpts(self, ids):
        return {i: f"texte de {i}" for i in ids}

    def search_ok(self):
        return self.es

    def llm_state(self):
        return {"provider": "gemini", "model": "fake", "key_configured": self.key,
                "local_counter": {"day": "2026-12-14", "requests": 12, "limit": 500, "note": "compteur local (estimation)"}}

    def system(self):
        return {"model": "gemini/fake", "prompt": "abc"}


def client(fake=None, **kw):
    kw.setdefault("answer_cache", None)  # cache teste a part (section cache)
    return TestClient(api.create_app(fake or Fake(), preload=kw.pop("preload", False), **kw))


def ask(c, question="Quel est le montant des ventes de LVMH en 2025 ?", **body):
    return c.post("/ask", json={"question": question} | body)


def wait_until(cond, timeout=5.0):
    end = time.monotonic() + timeout
    while not cond():
        assert time.monotonic() < end, "condition jamais atteinte"
        time.sleep(0.01)


async def await_until(cond, timeout=5.0):
    end = time.monotonic() + timeout
    while not cond():
        assert time.monotonic() < end, "condition jamais atteinte"
        await asyncio.sleep(0.01)


def async_client(app):
    return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")


Q = {"question": "Quel est le montant des ventes de LVMH en 2025 ?"}


# ---------- /ask : statuts, citations, options ----------

@pytest.mark.parametrize("status", ["answer", "partial", "abstain", "clarify"])
def test_ask_returns_200_for_each_status(status):
    r = ask(client(Fake(rag_out(status))))
    assert r.status_code == 200
    b = r.json()
    assert b["status"] == status and b["request_id"] == r.headers["x-request-id"]
    assert [s["label"] for s in b["sources"]] == ["S1", "S2"]
    assert b["sources"][0]["document"] == "lvmh_2025.pdf" and b["sources"][0]["excerpt"] is None
    if status in ("answer", "partial"):
        assert b["claims"][0]["sources"] == [{"label": "S1", "chunk_id": "LVMH-2025-00108"}]
        assert [s["cited"] for s in b["sources"]] == [True, False]
    else:
        assert b["answer"] == "" and b["claims"] == [] and b["reason"]
        assert not any(s["cited"] for s in b["sources"])
    assert b["usage"] == {"llm_calls": 3, "input_tokens": 100, "output_tokens": 10}
    assert b["system"]["mode"] == "v5" and b["system"]["baseline"] == "baseline-dev-v5" and b["trace"] is None


def test_clarify_reason_is_the_question_to_ask():
    b = ask(client(Fake(rag_out("clarify")))).json()
    assert b["reason"] == "De quelle entreprise parlez-vous ?"


def test_mode_selects_v4_or_v5():
    fake = Fake(rag_out(adaptive=False))
    c = client(fake)
    assert ask(c).json()["system"]["mode"] == "v5"
    b = ask(c, mode="v4").json()
    assert [m for _, m, _ in fake.calls] == ["v5", "v4"]
    assert b["system"]["mode"] == "v4" and b["usage"]["llm_calls"] == 1


def test_v4_without_hits_counts_no_llm_call():
    out = rag_out("abstain", adaptive=False, retrieved=[], tokens={"input": 0, "output": 0})
    del out["model"]
    b = ask(client(Fake(out)), mode="v4").json()
    assert b["status"] == "abstain" and b["usage"]["llm_calls"] == 0 and b["sources"] == []


def test_excerpts_and_trace_only_on_request():
    c = client()
    b = ask(c, include_excerpts=True, include_trace=True).json()
    assert [s["excerpt"] for s in b["sources"]] == ["texte de LVMH-2025-00108", "texte de LVMH-2025-00200"]
    assert b["trace"]["steps"][0]["noeud"] == "rechercher" and b["trace"]["adaptive"]["budget"]["llm"] == 3
    b = ask(c).json()
    assert b["trace"] is None and all(s["excerpt"] is None for s in b["sources"])


@pytest.mark.parametrize("source", [
    {"label": "S3", "chunk_id": "LVMH-2025-00108"},  # label absent des extraits
    {"label": "S1", "chunk_id": "LVMH-2025-00200"},  # label present, identifiant d'un autre extrait
])
def test_citation_must_match_label_and_chunk(source):
    out = rag_out()
    out["claims"][0]["sources"] = [source]
    r = ask(client(Fake(out)))
    assert r.status_code == 500 and r.json()["error"]["code"] == "inconsistent_output"


def test_answer_without_claim_is_refused():
    r = ask(client(Fake(rag_out(claims=[]))))
    assert r.status_code == 500 and r.json()["error"]["code"] == "inconsistent_output"


@pytest.mark.parametrize("body", [{}, {"question": "  "}, {"question": "x" * 1001}, Q | {"mode": "v6"},
                                  Q | {"inconnu": 1}, Q | {"include_trace": "peut-être"}])
def test_invalid_request_gives_422(body):
    fake = Fake()
    r = client(fake).post("/ask", json=body)
    assert r.status_code == 422
    b = r.json()
    assert b["error"]["code"] == "invalid_request" and b["request_id"] == r.headers["x-request-id"]
    assert fake.calls == []


def test_question_is_stripped():
    fake = Fake()
    ask(client(fake), question="  Quelles ventes ?  ")
    assert fake.calls[0][0] == "Quelles ventes ?"


# ---------- erreurs ----------

class FailingProvider:
    name, model = "gemini", "fake"

    def __init__(self, code):
        self.code = code

    def call(self, *a, **kw):
        raise RetryableError(self.code)


def real_llm_failure(code, tmp_path):
    """Vrai src.llm.LLM, fournisseur factice : RuntimeError apres les essais, comme en production."""
    llm = LLM(FailingProvider(code), usage_path=tmp_path / "usage.jsonl", sleep=lambda s: None)
    return lambda: llm.generate("q")


def test_quota_exceeded_gives_429_with_retry_after():
    def boom():
        raise QuotaExceeded("quota")
    r = ask(client(Fake(raise_fn=boom)))
    assert r.status_code == 429 and r.json()["error"]["code"] == "quota_exceeded"
    assert "estimation" in r.json()["error"]["message"] and 0 < int(r.headers["retry-after"]) <= 25 * 3600


@pytest.mark.parametrize("code, status, err", [(503, 503, "llm_unavailable"), (500, 503, "llm_unavailable"),
                                               (429, 429, "upstream_rate_limited")])
def test_llm_failure_after_retries(code, status, err, tmp_path):
    r = ask(client(Fake(raise_fn=real_llm_failure(code, tmp_path))))
    assert r.status_code == status and r.json()["error"]["code"] == err and "retry-after" in r.headers


def test_search_failure_gives_503():
    from elastic_transport import ConnectionError as ESConnectionError

    def boom():
        raise ESConnectionError("connexion refusée")
    r = ask(client(Fake(raise_fn=boom)))
    assert r.status_code == 503 and r.json()["error"]["code"] == "search_unavailable"


def test_internal_error_hides_details():
    def boom():
        raise ValueError("détail interne")
    r = ask(client(Fake(raise_fn=boom)))
    assert r.status_code == 500 and r.json()["error"]["code"] == "internal_error"
    assert "détail interne" not in r.text


def test_missing_key_gives_503_not_ready():
    fake = Fake(key=False)
    r = ask(client(fake))
    assert r.status_code == 503 and r.json()["error"]["code"] == "not_ready" and fake.calls == []


def test_unknown_route_uses_error_format():
    r = client().get("/inconnu")
    assert r.status_code == 404 and r.json()["error"]["code"] == "http_error" and "x-request-id" in r.headers


def test_seconds_to_reset_at_pacific_midnight():
    assert api.seconds_to_reset(datetime(2026, 12, 14, 23, 59, 30, tzinfo=PACIFIC)) == 30
    assert api.seconds_to_reset(datetime(2026, 12, 14, 0, 0, 0, tzinfo=PACIFIC)) == 24 * 3600


# ---------- identifiant et journal ----------

def test_request_id_is_reused_or_generated():
    c = client()
    r = c.post("/ask", json=Q, headers={"X-Request-ID": "client-42"})
    assert r.headers["x-request-id"] == "client-42" and r.json()["request_id"] == "client-42"
    r = c.post("/ask", json=Q, headers={"X-Request-ID": "pas valide\n" + "x" * 100})
    assert len(r.headers["x-request-id"]) == 32 and r.json()["request_id"] == r.headers["x-request-id"]


@pytest.fixture
def logs():
    stream, handler = io.StringIO(), logging.StreamHandler()
    handler.stream = stream
    handler.setFormatter(api.JsonFormatter())
    lg = logging.getLogger("src.api")
    old = lg.handlers, lg.propagate, lg.level
    lg.handlers, lg.propagate = [handler], False
    lg.setLevel(logging.INFO)
    yield lambda: [json.loads(x) for x in stream.getvalue().splitlines()]
    lg.handlers, lg.propagate, lg.level = old


def test_one_json_line_per_request_without_question(logs):
    question = "Question confidentielle sur Safran numéro 4711 ?"
    r = client().post("/ask", json={"question": question}, headers={"X-Request-ID": "rid-1"})
    lines = logs()
    line = next(x for x in lines if x["msg"] == "requête")
    assert line["request_id"] == "rid-1" and line["http_status"] == 200 and line["rag_status"] == "answer"
    assert line["question_chars"] == len(question) and line["llm_calls"] == 3 and "duration_ms" in line
    assert "4711" not in json.dumps(lines) and r.status_code == 200


def test_keys_and_question_masked_in_error_traces(logs, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "cle-secrete-123456")
    question = "Question confidentielle 4711 ?"

    def boom():
        raise ValueError(f"échec avec cle-secrete-123456 pour « {question} »")
    assert ask(client(Fake(raise_fn=boom)), question=question).status_code == 500
    text = json.dumps(logs(), ensure_ascii=False)
    assert "erreur interne" in text and "[masqué]" in text
    assert "cle-secrete-123456" not in text and "4711" not in text


# ---------- /health ----------

def test_health_ok_without_llm_call():
    fake = Fake()
    r = client(fake).get("/health")
    b = r.json()
    assert r.status_code == 200 and b["status"] == "ok" and b["models"]["state"] == "lazy"
    assert b["elasticsearch"] == "ok" and b["llm"]["key_configured"] and "estimation" in b["llm"]["local_counter"]["note"]
    assert b["queue"] == {"running": 0, "waiting": 0, "max_waiting": 4} and b["server"]["uptime_s"] >= 0
    assert fake.calls == []


@pytest.mark.parametrize("fake", [Fake(es=False), Fake(key=False)])
def test_health_degraded(fake):
    r = client(fake).get("/health")
    assert r.status_code == 503 and r.json()["status"] == "degraded"


def test_health_follows_model_loading():
    gate = threading.Event()
    fake = Fake(load_gate=gate)
    with client(fake, preload=True) as c:
        b = c.get("/health").json()
        assert b["status"] == "starting" and b["models"]["state"] == "loading" and b["server"]["started_at"]
        r = ask(c)
        assert r.status_code == 503 and r.json()["error"]["code"] == "not_ready" and "retry-after" in r.headers
        gate.set()
        wait_until(lambda: c.get("/health").json()["models"]["state"] == "ready")
        r = c.get("/health")
        assert r.status_code == 200 and r.json()["models"]["device"] == "cpu" and r.json()["models"]["load_s"] >= 0
        assert ask(c).status_code == 200


def test_health_reports_load_failure():
    with client(Fake(load_error=OSError("modèle introuvable")), preload=True) as c:
        wait_until(lambda: c.get("/health").json()["models"]["state"] == "failed")
        r = c.get("/health")
        assert r.status_code == 503 and r.json()["status"] == "error" and r.json()["models"]["error"] == "OSError"
        assert ask(c).json()["error"]["code"] == "not_ready"


# ---------- concurrence, file d'attente, delais ----------

def test_one_computation_at_a_time():
    fake = Fake(delay=0.05)
    app = api.create_app(fake, preload=False, answer_cache=None)

    async def main():
        async with async_client(app) as c:
            return await asyncio.gather(*[c.post("/ask", json=Q) for _ in range(5)])
    rs = asyncio.run(main())
    assert [r.status_code for r in rs] == [200] * 5
    assert fake.max_active == 1 and len(fake.calls) == 5
    assert len({r.json()["request_id"] for r in rs}) == 5
    assert max(r.json()["timings_ms"]["queue_ms"] for r in rs) >= 150  # le dernier a attendu les autres


def test_full_queue_gives_503_busy():
    gate = threading.Event()
    fake = Fake(gate=gate)
    app = api.create_app(fake, preload=False, max_waiting=4, answer_cache=None)
    runner = app.state.runner

    async def main():
        async with async_client(app) as c:
            first = [asyncio.create_task(c.post("/ask", json=Q)) for _ in range(5)]  # 1 en cours + 4 en attente
            await await_until(lambda: runner.state() == {"running": 1, "waiting": 4, "max_waiting": 4})
            extra = await c.post("/ask", json=Q)
            health = (await c.get("/health")).json()["queue"]
            gate.set()
            return extra, health, await asyncio.gather(*first)
    extra, health, rs = asyncio.run(main())
    assert extra.status_code == 503 and extra.json()["error"]["code"] == "busy" and extra.headers["retry-after"] == "10"
    assert health == {"running": 1, "waiting": 4, "max_waiting": 4}
    assert [r.status_code for r in rs] == [200] * 5 and len(fake.calls) == 5 and fake.max_active == 1
    wait_until(lambda: runner.state()["waiting"] == 0 and runner.state()["running"] == 0)


def test_timeout_during_computation_keeps_the_slot(logs):
    gate = threading.Event()
    fake = Fake(gate=gate)
    app = api.create_app(fake, preload=False, timeout_s=0.3, answer_cache=None)
    runner = app.state.runner

    async def main():
        async with async_client(app) as c:
            a = await c.post("/ask", json=Q)
            state_after = runner.state()
            app.state.timeout_s = 5
            b = asyncio.create_task(c.post("/ask", json=Q))
            await await_until(lambda: runner.state()["waiting"] == 1)
            await asyncio.sleep(0.1)
            calls_before_release = len(fake.calls)
            gate.set()
            return a, state_after, calls_before_release, await b
    a, state_after, calls_before_release, b = asyncio.run(main())
    assert a.status_code == 504 and a.json()["error"] == {
        "code": "timeout", "message": "délai de 0.3 s dépassé pendant le calcul : il se termine sans être renvoyé",
        "phase": "calcul"}
    assert state_after["running"] == 1  # le 504 ne libere pas le creneau
    assert calls_before_release == 1  # B attend la fin reelle du calcul de A
    assert b.status_code == 200 and fake.max_active == 1
    assert fake.calls[1][2] >= fake.ends[0]  # B commence apres la fin de A
    wait_until(lambda: any(x["msg"] == "calcul abandonné terminé" for x in logs()))


def test_timeout_in_queue_never_computes():
    gate = threading.Event()
    fake = Fake(gate=gate)
    app = api.create_app(fake, preload=False, timeout_s=0.3, answer_cache=None)

    async def main():
        async with async_client(app) as c:
            return await asyncio.gather(c.post("/ask", json=Q), c.post("/ask", json=Q))
    rs = asyncio.run(main())
    assert sorted(r.json()["error"]["phase"] for r in rs) == ["calcul", "file"]
    assert all(r.status_code == 504 for r in rs)
    gate.set()
    wait_until(lambda: app.state.runner.state() == {"running": 0, "waiting": 0, "max_waiting": 4})
    assert len(fake.calls) == 1  # la question expiree dans la file n'est jamais calculee


def test_client_disconnect_keeps_running_computation_and_drops_waiting_one():
    gate = threading.Event()
    fake = Fake(gate=gate)
    app = api.create_app(fake, preload=False, answer_cache=None)
    runner = app.state.runner

    async def main():
        async with async_client(app) as c:
            a = asyncio.create_task(c.post("/ask", json={"question": "question A"}))
            await await_until(lambda: runner.state()["running"] == 1)
            b = asyncio.create_task(c.post("/ask", json={"question": "question B"}))
            await await_until(lambda: runner.state()["waiting"] == 1)
            a.cancel()  # deconnexions
            b.cancel()
            await asyncio.gather(a, b, return_exceptions=True)
            await await_until(lambda: runner.state()["waiting"] == 0)
            state = runner.state()
            d = asyncio.create_task(c.post("/ask", json={"question": "question D"}))
            await await_until(lambda: runner.state()["waiting"] == 1)
            gate.set()
            return state, await d
    state, d = asyncio.run(main())
    assert state["running"] == 1  # A continue apres la deconnexion et garde le creneau
    assert d.status_code == 200
    assert [q for q, _, _ in fake.calls] == ["question A", "question D"]  # B, retiree de la file, jamais calculee
    assert fake.max_active == 1


# ---------- pages PDF ----------

def test_document_page_returns_png():
    fake = Fake()
    r = client(fake).get("/documents/lvmh_2025.pdf/pages/2", params={"highlight": "Les ventes du groupe", "zoom": 2})
    assert r.status_code == 200 and r.headers["content-type"] == "image/png" and r.headers["x-page-count"] == "3"
    assert r.content == b"\x89PNG-2" and fake.pages == [("lvmh_2025.pdf", 2, "Les ventes du groupe", 2.0)]
    assert fake.calls == []  # aucun appel au RAG


@pytest.mark.parametrize("url, status, code", [
    ("/documents/inconnu.pdf/pages/1", 404, "document_not_found"),
    ("/documents/lvmh_2025.pdf/pages/9", 404, "page_not_found"),
    ("/documents/lvmh_2025.pdf/pages/0", 422, "invalid_request"),
    ("/documents/lvmh_2025.pdf/pages/1?zoom=9", 422, "invalid_request"),
])
def test_document_page_errors(url, status, code):
    r = client().get(url)
    assert r.status_code == status and r.json()["error"]["code"] == code


def test_render_page_with_real_pdf(tmp_path):
    pymupdf = pytest.importorskip("pymupdf")
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), "Chiffre d'affaires du groupe")
    doc.save(tmp_path / "x.pdf")
    png, count = api.render_page(tmp_path / "x.pdf", 1, "Chiffre d'affaires", 1.0)
    assert png.startswith(b"\x89PNG") and count == 1
    with pytest.raises(IndexError):
        api.render_page(tmp_path / "x.pdf", 2)


def test_real_backend_refuses_unknown_documents():
    with pytest.raises(KeyError):
        api.Backend().page("../../.env", 1, None, 1.0)


# ---------- OpenAPI ----------

def test_openapi_documents_contracts():
    spec = client().get("/openapi.json").json()
    ask_op = spec["paths"]["/ask"]["post"]
    assert set(ask_op["responses"]) >= {"200", "422", "429", "500", "503", "504"}
    assert set(ask_op["responses"]["200"]["content"]["application/json"]["examples"]) == {"answer", "partial", "abstain", "clarify"}
    assert set(ask_op["responses"]["503"]["content"]["application/json"]["examples"]) == {
        "busy", "not_ready", "llm_unavailable", "search_unavailable", "context_unavailable"}
    props = spec["components"]["schemas"]["AskRequest"]["properties"]
    assert set(props) == {"question", "mode", "include_excerpts", "include_trace", "session_id", "use_cache"}
    assert {"/sessions", "/sessions/{session_id}"} <= set(spec["paths"])
    assert "get" in spec["paths"]["/health"] and "HealthResponse" in spec["components"]["schemas"]
    assert "image/png" in spec["paths"]["/documents/{document}/pages/{page}"]["get"]["responses"]["200"]["content"]
    assert client().get("/docs").status_code == 200


# ---------- sessions et contexte conversationnel ----------

def new_session(c):
    r = c.post("/sessions")
    assert r.status_code == 201
    return r.json()["session_id"]


def test_session_follow_ups_send_standalone_questions_to_the_rag():
    fake = Fake()
    c = client(fake)
    sid = new_session(c)
    r1 = ask(c, "Quelle est la marge opérationnelle de Safran en 2025 ?", session_id=sid)
    r2 = ask(c, "Et pour LVMH ?", session_id=sid)
    assert r1.json()["context"]["route"] == "autonome" and r2.status_code == 200
    ctx = r2.json()["context"]
    assert ctx | {"route": "llm", "turn": 2, "question": "Quelle est la marge opérationnelle de LVMH en 2025 ?"} == ctx
    assert [q for q, _, _ in fake.calls] == ["Quelle est la marge opérationnelle de Safran en 2025 ?",
                                             "Quelle est la marge opérationnelle de LVMH en 2025 ?"]
    assert ctx["llm"]["rewrite"]["calls"] == 1 and r2.json()["usage"]["llm_calls"] == 3  # usage : le RAG seul
    view = c.get(f"/sessions/{sid}").json()
    assert [t["route"] for t in view["turns"]] == ["autonome", "llm"] and view["state"]["companies"] == ["LVMH"]
    assert "80,8" not in json.dumps(view, ensure_ascii=False)  # reponses non exposees


def test_without_session_the_api_is_unchanged():
    fake = Fake()
    c = client(fake)
    r = ask(c, "Et pour LVMH ?")
    assert r.json()["context"] is None and fake.calls[0][0] == "Et pour LVMH ?"


def test_ambiguous_follow_up_is_clarified_without_rag_call():
    fake = Fake()
    c = client(fake)
    sid = new_session(c)
    ask(c, "Compare le chiffre d'affaires de LVMH et de Safran en 2025", session_id=sid)
    r = ask(c, "Et son résultat net ?", session_id=sid).json()
    assert r["status"] == "clarify" and r["sources"] == [] and r["usage"]["llm_calls"] == 0
    assert r["context"]["options"] == ["LVMH", "Safran"] and len(fake.calls) == 1
    r = ask(c, "Safran", session_id=sid).json()
    assert r["context"]["question"] == "Quel est le résultat net de Safran en 2025 ?"


def test_unknown_session_and_bad_ids():
    c = client()
    assert ask(c, session_id="x" * 22).status_code == 404
    assert ask(c, session_id="court").status_code == 422
    assert c.get("/sessions/" + "y" * 22).json()["error"]["code"] == "session_not_found"
    sid = new_session(c)
    assert c.delete(f"/sessions/{sid}").status_code == 204 and c.delete(f"/sessions/{sid}").status_code == 404


def test_one_turn_at_a_time_per_session():
    gate = threading.Event()
    fake = Fake(gate=gate)
    c = client(fake)
    sid, other = new_session(c), new_session(c)
    results = {}
    t = threading.Thread(target=lambda: results.update(first=ask(c, "Quelle est la marge de Safran ?", session_id=sid)))
    t.start()
    wait_until(lambda: fake.active == 1)
    busy = ask(c, "Et pour LVMH ?", session_id=sid)
    assert busy.status_code == 409 and busy.json()["error"]["code"] == "session_busy"
    gate.set()
    t.join(5)
    assert results["first"].status_code == 200
    assert ask(c, "Et pour LVMH ?", session_id=sid).status_code == 200  # verrou rendu
    assert ask(c, "Quelle est la marge de LVMH ?", session_id=other).status_code == 200


def test_failed_turn_leaves_the_session_unchanged():
    def boom():
        raise QuotaExceeded("plein")
    fake = Fake()
    c = client(fake)
    sid = new_session(c)
    ask(c, "Quelle est la marge opérationnelle de Safran en 2025 ?", session_id=sid)
    fake.raise_fn = boom
    assert ask(c, "Et pour LVMH ?", session_id=sid).status_code == 429
    assert c.get(f"/sessions/{sid}").json()["state"]["turn"] == 1
    fake.raise_fn = None
    assert ask(c, "Et pour LVMH ?", session_id=sid).json()["context"]["turn"] == 2


def test_session_logs_have_route_and_usage_but_no_text(logs):
    c = client()
    sid = new_session(c)
    ask(c, "Quelle est la marge opérationnelle de Safran en 2025 ?", session_id=sid)
    ask(c, "Et pour LVMH ?", session_id=sid)
    line = [x for x in logs() if x.get("path") == "/ask"][-1]
    assert line["route"] == "llm" and line["turn"] == 2 and line["ctx_rewrite_calls"] == 1
    assert line["session"] != sid and sid not in json.dumps(logs())
    text = json.dumps(logs(), ensure_ascii=False)
    assert "LVMH" not in text and "marge" not in text


def test_health_reports_context_without_calls():
    c = client()
    sid = new_session(c)
    ask(c, "Quelle est la marge opérationnelle de Safran en 2025 ?", session_id=sid)
    h = c.get("/health").json()["context"]
    assert h["sessions"] == 1 and h["store"] == "memory" and h["history_budget_tokens"] == 4000 and h["history_strategy"] == "rolling_summary"
    assert h["client"]["key_configured"] is False and h["tasks"]["rewrite"]["calls"] == 0


# ---------- cache des reponses ----------

def cached_client(fake=None, store=None, **kw):
    fake = fake or Fake()
    return fake, client(fake, answer_cache=store if store is not None else api_cache(), **kw)


def api_cache():
    from src.cache import MemoryStore
    return MemoryStore()


def test_cache_hit_returns_the_same_answer_without_rag_call():
    fake, c = cached_client()
    r1 = ask(c, include_excerpts=True).json()
    r2 = ask(c, "  Quel est le montant des ventes de LVMH en 2025 ? ", include_excerpts=True).json()
    assert len(fake.calls) == 1 and r1["cache"] == {"hit": False, "age_s": None} and r2["cache"]["hit"] is True
    assert {k: r2[k] for k in ("status", "answer", "claims", "sources", "companies")} == \
        {k: r1[k] for k in ("status", "answer", "claims", "sources", "companies")}
    assert r2["usage"] == {"llm_calls": 0, "input_tokens": 0, "output_tokens": 0}
    assert r2["timings_ms"]["llm_ms"] == 0 and r2["request_id"] != r1["request_id"]
    assert ask(c).json()["sources"][0]["excerpt"] is None  # options de la requete, pas de l'entree


def test_cache_key_mode_question_and_bypass():
    fake, c = cached_client()
    ask(c)
    assert ask(c, mode="v4").json()["cache"]["hit"] is False
    assert ask(c, "Quel est le montant des ventes de LVMH en 2024 ?").json()["cache"]["hit"] is False
    assert ask(c, use_cache=False).json()["cache"]["hit"] is False
    assert len(fake.calls) == 4 and ask(c).json()["cache"]["hit"] is True


def test_errors_and_inconsistent_outputs_are_never_stored():
    def boom():
        raise QuotaExceeded("plein")
    fake, c = cached_client()
    fake.raise_fn = boom
    assert ask(c).status_code == 429
    fake.raise_fn = None
    bad = rag_out()
    bad["claims"][0]["sources"] = [{"label": "S3", "chunk_id": "x"}]
    fake.out = bad
    assert ask(c).status_code == 500 and ask(c).status_code == 500
    fake.out = rag_out()
    assert ask(c).json()["cache"]["hit"] is False and len(fake.calls) == 4


@pytest.mark.parametrize("status", ["partial", "abstain", "clarify"])
def test_pipeline_statuses_are_stored(status):
    fake, c = cached_client(Fake(rag_out(status)))
    ask(c)
    assert ask(c).json()["cache"]["hit"] is True and len(fake.calls) == 1


def test_fingerprint_change_invalidates():
    store = api_cache()

    class Fp(Fake):
        def __init__(self, fp):
            super().__init__()
            self.fp = fp

        def fingerprint(self):
            return self.fp
    a, b = Fp("v1"), Fp("v2")
    ask(client(a, answer_cache=store))
    assert ask(client(b, answer_cache=store)).json()["cache"]["hit"] is False
    assert ask(client(Fp("v1"), answer_cache=store)).json()["cache"]["hit"] is True


def test_fingerprint_failure_disables_the_cache_for_the_request():
    class Broken(Fake):
        def fingerprint(self):
            raise ConnectionError("es")
    fake, c = cached_client(Broken())
    assert ask(c).json()["cache"] is None and ask(c).json()["cache"] is None and len(fake.calls) == 2


def test_hit_is_served_while_the_queue_is_full_and_duplicates_compute_once():
    gate = threading.Event()
    fake = Fake(gate=gate)
    store = api_cache()
    app = api.create_app(fake, preload=False, max_waiting=2, answer_cache=store)
    runner = app.state.runner

    async def main():
        async with async_client(app) as c:
            gate.set()
            await c.post("/ask", json={"question": "Quelle est la dette de Safran ?"})
            gate.clear()
            first = [asyncio.create_task(c.post("/ask", json=Q)) for _ in range(3)]  # 3 identiques : 1 calcul
            await await_until(lambda: runner.state() == {"running": 1, "waiting": 2, "max_waiting": 2})
            busy = await c.post("/ask", json={"question": "Autre question sur LVMH ?"})
            hit = await c.post("/ask", json={"question": "Quelle est la dette de Safran ?"})
            gate.set()
            return busy, hit, await asyncio.gather(*first)
    busy, hit, rs = asyncio.run(main())
    assert busy.status_code == 503 and hit.status_code == 200 and hit.json()["cache"]["hit"] is True
    assert [r.status_code for r in rs] == [200] * 3 and sorted(r.json()["cache"]["hit"] for r in rs) == [False, True, True]
    assert len(fake.calls) == 2


def test_session_follow_up_hits_the_cache_and_records_the_turn():
    fake, c = cached_client()
    ask(c, "Quelle est la marge opérationnelle de LVMH en 2025 ?")
    sid = new_session(c)
    ask(c, "Quelle est la marge opérationnelle de Safran en 2025 ?", session_id=sid)
    r = ask(c, "Et pour LVMH ?", session_id=sid).json()
    assert r["cache"]["hit"] is True and r["context"]["turn"] == 2 and len(fake.calls) == 2
    assert c.get(f"/sessions/{sid}").json()["state"]["companies"] == ["LVMH"]


def test_cache_logs_and_health(logs):
    fake, c = cached_client()
    ask(c)
    ask(c)
    line = [x for x in logs() if x.get("path") == "/ask"][-1]
    assert line["cache_hit"] is True and "cache_age_s" in line and "LVMH" not in json.dumps(logs(), ensure_ascii=False)
    h = c.get("/health").json()["cache"]
    assert h["enabled"] and h["store"] == "memory" and h["entries"] == 1
    assert h["answers"]["hits"] == 1 and h["answers"]["stores"] == 1 and h["fingerprint"]
    assert client().get("/health").json()["cache"]["enabled"] is False


def test_context_client_follows_the_configured_model(monkeypatch):
    """Groq par defaut, Gemini en alternative : cle, limites et compteur suivent CONTEXT_MODEL ; cle absente -> None."""
    from src import api, config
    from src.api import Backend

    b = Backend.__new__(Backend)
    b.ctx_llm = None
    monkeypatch.setattr(config, "CONTEXT_MODEL", "openai/gpt-oss-20b")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    assert b.context_llm() is None and b.context_state()["key_configured"] is False
    monkeypatch.setenv("GROQ_API_KEY", "gsk_fake")
    s = b.context_state()
    assert (s["provider"], s["key_env"], s["limits"]["rpd"], s["limits"]["tpd"]) == ("groq", "GROQ_API_KEY", 100, 200000)
    assert b.context_llm().provider.name == "groq" and "GROQ_API_KEY" in api.SECRET_ENV
    b.ctx_llm = None
    monkeypatch.setattr(config, "CONTEXT_MODEL", "gemini-3.5-flash-lite")
    monkeypatch.setenv("CONTEXT_GEMINI_TEST_API_KEY", "AQ.fake")
    s = b.context_state()
    assert (s["provider"], s["key_env"], s["limits"]["rpd"]) == ("gemini", "CONTEXT_GEMINI_TEST_API_KEY", 500)
    assert b.context_llm().provider.model == "gemini-3.5-flash-lite"
    b.ctx_llm = None
    monkeypatch.setattr(config, "CONTEXT_MODEL", "inconnu-1b")
    assert b.context_llm() is None and b.context_state()["provider"] is None
