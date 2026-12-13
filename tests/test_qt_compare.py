"""Tests des comparaisons avec et sans reranker, sans reseau."""

from types import SimpleNamespace

from eval import qt_compare as qc
from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from src import query_transform as qtf


def h(i, company="LVMH"):
    return {"id": i, "company": company, "page": 1, "pages": [1], "text": f"texte {i}"}


def fake_llm(parsed):
    class FakeLLM:
        def generate(self, prompt, **kw):
            return SimpleNamespace(parsed=parsed, model="m", input_tokens=10, output_tokens=5, latency_ms=8.0, attempts=1)
    return FakeLLM()


def test_rewrite_and_multi_query_apply_checks():
    q = "Quel CA de LVMH en 2025 ?"
    r = qtf.rewrite(q, fake_llm(qtf.Rewrite(query="chiffre d'affaires LVMH 2024")))
    assert r["kept"] == [] and r["rejected"][0]["numbers"] == ["2024"]
    m = qtf.multi_query(q, fake_llm(qtf.MultiQuery(queries=[q, "ventes LVMH 2025", "revenus LVMH 2025", "CA Safran 2025",
                                                             "produits LVMH 2025", "activité LVMH 2025"])))
    assert m["kept"] == ["ventes LVMH 2025", "revenus LVMH 2025", "produits LVMH 2025"]
    assert m["rejected"][0]["companies"] == ["Safran"] and set(qtf.TECHNIQUES) == {"DEC", "QR", "MQ"}


def test_queries_of_configs_and_fallbacks():
    q = "question"
    assert qc.queries_of("QR-ajout", q, ["r"]) == ["question", "r"] and qc.queries_of("QR-remplace-nr", q, ["r"]) == ["r"]
    assert qc.queries_of("MQ", q, ["a", "b"]) == ["question", "a", "b"] and qc.queries_of("MQ-nr", q, []) is None
    assert qc.queries_of("DEC-global", q, ["a", "b"]) == ["question", "a", "b"]
    assert qc.queries_of("DEC-quota-nr", q, ["a", "b"]) == ["a", "b"] and qc.queries_of("DEC-quota", q, ["a"]) is None


def test_search_without_reranker_keeps_rrf_order():
    bm25 = lambda t, index, size, c: [h("a"), h("b"), h("c")]
    knn = lambda v, index, size, c: [h("c"), h("b")]
    r = qt.search("q", [], ["q"], [None], None, bm25, knn)
    assert [x["id"] for x in r["final"]] == ["c", "b", "a"]  # RRF : 1/63 + 1/61 > 2/62 > 1/61
    rq = tg.search_quota(["s1", "s2"], [], [None, None], None, bm25, lambda v, index, size, c: [], depth=4)
    assert [x["id"] for x in rq["final"]] == ["a", "b"]


def test_run_variant_falls_back_without_search(tmp_path, monkeypatch):
    monkeypatch.setattr(qt, "CACHE", tmp_path)
    fallback = {"x": {"final": [h("a")], "top": [], "pool": []}}
    out = qc.run_variant("QR-ajout-nr", {"x": {"question": "q"}}, lambda i, a: None, fallback, None)
    assert out["x"]["fallback"] and out["x"]["final"] == [h("a")]


def test_transforms_dispatches_on_technique(tmp_path, monkeypatch):
    from eval import rag_eval as ev

    monkeypatch.setattr(tg, "TRANSFORMS", tmp_path / "t.jsonl")
    key = ev.digest(["QR", qtf.QR_VERSION, tg.GEMINI_MODEL, "q1"])
    ev.append_jsonl(tmp_path / "t.jsonl", {"key": key, "id": "a", "kept": ["r"]})
    assert tg.transforms({"a": {"question": "q1"}}, call=False, technique="QR")["a"]["kept"] == ["r"]
    assert tg.transforms({"a": {"question": "q1"}}, call=False, technique="MQ") == {}
