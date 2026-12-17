"""Cache applicatif (src/cache.py) : magasins, cles, empreinte, recherche en cache. Hors ligne."""
import json
import re
from pathlib import Path

import pytest

from src import cache as kc

ROOT = Path(__file__).resolve().parent.parent


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


@pytest.fixture(params=["memory", "sqlite"])
def store_factory(request, tmp_path):
    def make(**kw):
        if request.param == "memory":
            return kc.MemoryStore(**kw)
        return kc.SqliteStore(tmp_path / "c.sqlite", **kw)
    return make


def test_get_returns_a_copy_with_age(store_factory):
    clock = Clock()
    s = store_factory(clock=clock, ttl_s=60)
    s.set("k", {"out": {"answer": "a", "claims": [1]}})
    clock.t += 30
    v, age = s.get("k")
    v["out"]["claims"].append(2)  # modifier la copie ne change pas l'entree
    assert s.get("k")[0] == {"out": {"answer": "a", "claims": [1]}} and age == 30
    clock.t += 31
    assert s.get("k") is None and s.stats["expired"] == 1 and s.count() == 0


def test_lru_eviction(store_factory):
    clock = Clock()
    s = store_factory(clock=clock, max_entries=2)
    s.set("a", 1)
    clock.t += 1
    s.set("b", 2)
    clock.t += 1
    s.get("a")  # a devient le plus recent
    clock.t += 1
    s.set("c", 3)
    assert s.get("b") is None and s.get("a")[0] == 1 and s.get("c")[0] == 3 and s.stats["evictions"] == 1


def test_sqlite_survives_restart_and_never_stores_the_question(tmp_path):
    q = "Quelle est la marge opérationnelle de Safran en 2025 ?"
    key = kc.answer_key("v5", q, "fp")
    kc.SqliteStore(tmp_path / "c.sqlite").set(key, {"out": {"answer": "15,3 %"}})
    assert kc.SqliteStore(tmp_path / "c.sqlite").get(key)[0] == {"out": {"answer": "15,3 %"}}
    raw = (tmp_path / "c.sqlite").read_bytes()
    assert q.encode() not in raw and "Safran".encode() not in raw and re.fullmatch(r"[0-9a-f]{64}", key)


def test_sqlite_refuses_non_json_values(tmp_path):
    with pytest.raises(TypeError):
        kc.SqliteStore(tmp_path / "c.sqlite").set("k", {"x": object()})


def test_key_normalisation_is_minimal():
    k = lambda q, mode="v5", fp="fp": kc.answer_key(mode, q, fp)
    base = k("Quelle est la dette de Safran ?")
    assert k("  Quelle  est la\tdette de Safran ? ") == base
    assert k("Quelle est la dette de Safran ?".replace("é", "é")) == base  # NFD -> NFC
    assert k("quelle est la dette de safran ?") != base  # casse gardee
    assert k("Quelle est la dette de Safran ?", mode="v4") != base
    assert k("Quelle est la dette de Safran ?", fp="autre") != base
    assert k("Quelle est la dette de Safran en 2024 ?") != base


def test_fingerprint_covers_code_and_settings(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src/rag.py").write_text("PROMPT = 1")
    fp = lambda settings: kc.pipeline_fingerprint(settings, root=tmp_path, files=["src/rag.py"])
    a = fp({"RERANK_DEPTH": 20})
    assert fp({"RERANK_DEPTH": 20}) == a and fp({"RERANK_DEPTH": 30}) != a
    (tmp_path / "src/rag.py").write_text("PROMPT = 2")
    assert fp({"RERANK_DEPTH": 20}) != a
    assert all((ROOT / f).exists() for f in kc.PIPELINE_FILES)


def test_cached_retrieve_is_exact_and_isolated():
    calls = []

    def retrieve(query, size=10, companies=None, use_rerank=True):
        calls.append((query, size, companies, use_rerank))
        return {"hits": [{"id": "c1", "score": 0.9}], "companies": companies or [], "timings_ms": {"encode": 40.0, "rerank": 2500.0}}

    cr = kc.CachedRetrieve(retrieve, kc.MemoryStore(), "fp")
    first = cr("q", size=10, companies=["Safran"])
    first["hits"].clear()  # le pipeline modifie sa copie
    again = cr("q", size=10, companies=["Safran"])
    assert again["hits"] == [{"id": "c1", "score": 0.9}] and again["timings_ms"] == {"encode": 0.0, "rerank": 0.0}
    cr("q", size=10, companies=["Safran"], use_rerank=False)
    cr("q", size=20, companies=["Safran"])
    kc.CachedRetrieve(retrieve, cr.store, "autre empreinte")("q", size=10, companies=["Safran"])
    assert len(calls) == 4


def test_backend_injects_the_cached_retrieve_without_touching_pipelines(monkeypatch):
    import src.graph as graph
    import src.rag as rag
    from src import api, search

    seen = {}
    monkeypatch.setattr(graph, "answer", lambda q, llm=None, deps=None: seen.update(v5=deps) or {"status": "answer"})
    monkeypatch.setattr(rag, "answer", lambda q, llm=None, retrieve_fn=None: seen.update(v4=retrieve_fn) or {"status": "answer"})
    b = api.Backend()
    b.llm, b._fingerprint = object(), "fp"
    b.answer("q", "v5")
    b.answer("q", "v4")
    assert isinstance(seen["v5"].retrieve, kc.CachedRetrieve) and seen["v5"].retrieve.retrieve is search.retrieve
    assert isinstance(seen["v4"], kc.CachedRetrieve) and seen["v4"].store is b.retrieval_store


def test_pipelines_and_evals_do_not_use_the_cache():
    for f in ["src/graph.py", "src/rag.py", "src/search.py"] + [str(p.relative_to(ROOT)) for p in (ROOT / "eval").glob("*.py")]:
        text = (ROOT / f).read_text(encoding="utf-8")
        assert not re.search(r"\bsrc\.cache\b|from \.cache\b|from src import cache\b|from \. import cache\b", text), f


def test_env_example_matches_the_code():
    """Chaque variable active de .env.example est lue par le code, et chaque variable lue est documentee."""
    example = (ROOT / ".env.example").read_text()
    active = set(re.findall(r"^([A-Z][A-Z0-9_]+)=", example, re.M))
    documented = active | set(re.findall(r"^# ([A-Z][A-Z0-9_]+)=", example, re.M))
    code = "".join(p.read_text(encoding="utf-8") for d in ("src", "ui") for p in (ROOT / d).glob("*.py"))
    read = set(re.findall(r'os\.(?:getenv|environ\.get)\("([A-Z0-9_]+)"', code)) | set(re.findall(r'key_env"?\s*[=:]\s*"([A-Z_]+)"', code))
    assert active <= read, active - read
    assert read <= documented, read - documented
    assert re.search(r"^GEMINI_MODEL=gemini-3\.5-flash-lite$", example, re.M)
    assert re.search(r"^CONTEXT_MODEL=gemini-3\.5-flash-lite$", example, re.M)
    assert re.search(r"^LLM_PROVIDER=gemini$", example, re.M) and not re.search(r"^ANTHROPIC", example, re.M)
    assert "bge-m3" in example and "bge-reranker-v2-m3" in example and "ES_INDEX_BGEM3=cac40_bgem3" in example
