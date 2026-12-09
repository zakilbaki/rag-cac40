"""Tests unitaires de src.search, sans Elasticsearch ni modele : tout est simule."""

import pytest

from src import search


def hit(id_, page=1, company="Safran", text=None):
    return {
        "_id": id_,
        "_score": 1.0,
        "_source": {"company": company, "year": 2025, "page": page, "pages": [page],
                    "has_table": False, "text": text or f"texte {id_}", "chunk": f"chunk {id_}", "context": ""},
    }


class FakeES:
    """Renvoie des hits fixes et garde les arguments de chaque appel."""

    def __init__(self, bm25_ids=(), knn_ids=()):
        self.bm25_ids, self.knn_ids, self.calls = list(bm25_ids), list(knn_ids), []

    def search(self, **kw):
        self.calls.append(kw)
        ids = self.knn_ids if "knn" in kw else self.bm25_ids
        return {"hits": {"hits": [hit(i, page=n) for n, i in enumerate(ids[: kw["size"]], 1)]}}


@pytest.fixture(autouse=True)
def fake_query_vector(monkeypatch):
    monkeypatch.setattr(search, "encode_query", lambda q: [0.1] * 384)


def test_bm25_query_and_index():
    es = FakeES(bm25_ids=["a", "b"])
    hits = search.bm25("chiffre d'affaires", index="raw", size=5, company="Safran", es=es)
    call = es.calls[0]
    assert call["index"] == "cac40_raw"
    assert call["query"]["bool"]["must"] == [{"match": {"text": "chiffre d'affaires"}}]
    assert call["query"]["bool"]["filter"] == [{"term": {"company": "Safran"}}]
    assert [h["id"] for h in hits] == ["a", "b"]
    assert hits[0]["company"] == "Safran" and hits[0]["page"] == 1


def test_bm25_without_company_has_no_filter():
    es = FakeES(bm25_ids=["a"])
    search.bm25("q", es=es)
    assert es.calls[0]["query"]["bool"]["filter"] == []


def test_dense_uses_knn_on_ctx_index():
    es = FakeES(knn_ids=["x", "y", "z"])
    hits = search.dense("q", index="ctx", size=2, company="LVMH", es=es)
    call = es.calls[0]
    assert call["index"] == "cac40_ctx"
    assert call["knn"]["field"] == "vector"
    assert len(call["knn"]["query_vector"]) == 384
    assert call["knn"]["k"] == 2 and call["knn"]["num_candidates"] >= 100
    assert call["knn"]["filter"] == [{"term": {"company": "LVMH"}}]
    assert [h["id"] for h in hits] == ["x", "y"]


def test_fuse_rrf_scores():
    a = [{"id": "d1"}, {"id": "d2"}, {"id": "d3"}]
    b = [{"id": "d3"}, {"id": "d1"}]
    fused = search.fuse([a, b], k=60)
    scores = {h["id"]: h["score"] for h in fused}
    assert scores["d1"] == pytest.approx(1 / 61 + 1 / 62)
    assert scores["d3"] == pytest.approx(1 / 63 + 1 / 61)
    assert scores["d2"] == pytest.approx(1 / 62)
    assert [h["id"] for h in fused] == ["d1", "d3", "d2"]


def test_rrf_fuses_bm25_and_dense():
    es = FakeES(bm25_ids=["a", "b", "c"], knn_ids=["c", "d"])
    hits = search.rrf("q", index="ctx", size=2, candidates=10, es=es)
    assert len(es.calls) == 2
    assert all(c["index"] == "cac40_ctx" for c in es.calls)
    assert [h["id"] for h in hits] == ["c", "a"]  # c present dans les deux listes


def test_rerank_orders_by_model_score():
    class FakeModel:
        def predict(self, pairs):
            return [len(text) for _, text in pairs]

    hits = [{"id": "a", "text": "court"}, {"id": "b", "text": "un texte bien plus long"}, {"id": "c", "text": "moyen texte"}]
    out = search.rerank("q", hits, size=2, model=FakeModel())
    assert [h["id"] for h in out] == ["b", "c"]


def test_rerank_empty():
    assert search.rerank("q", [], model=object()) == []


def test_search_with_rerank_fetches_50(monkeypatch):
    seen = {}

    def fake_rrf(query, index, size, company, es):
        seen["size"] = size
        return [{"id": str(i), "text": "t" * i} for i in range(size)]

    monkeypatch.setitem(search.MODES, "rrf", fake_rrf)
    monkeypatch.setattr(search, "rerank", lambda q, hits, size: hits[-size:][::-1])
    out = search.search("q", mode="rrf", size=10, use_rerank=True, es=object())
    assert seen["size"] == 50
    assert len(out) == 10
