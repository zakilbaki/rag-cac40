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


def by_length(query, texts):
    return [float(len(t)) for t in texts]


def test_rerank_orders_by_model_score():
    hits = [{"id": "a", "text": "court", "score": 0.1}, {"id": "b", "text": "un texte bien plus long", "score": 0.2},
            {"id": "c", "text": "moyen texte", "score": 0.3}]
    out = search.rerank("q", hits, size=2, scorer=by_length)
    assert [h["id"] for h in out] == ["b", "c"] and out[0]["rrf_score"] == 0.2


def test_rerank_empty():
    assert search.rerank("q", [], scorer=by_length) == []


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


# ---------- pipeline finale ----------

class CompanyES:
    """Chaque societe a ses propres chunks ; sans filtre, Safran domine le haut du classement."""

    DOCS = {"Safran": [f"saf{i}" for i in range(30)], "LVMH": [f"lv{i}" for i in range(30)]}

    def __init__(self):
        self.calls = []

    def search(self, **kw):
        self.calls.append(kw)
        filt = kw["knn"].get("filter") if "knn" in kw else kw["query"]["bool"]["filter"]
        company = filt[0]["term"]["company"] if filt else None
        ids = self.DOCS[company] if company else self.DOCS["Safran"] + self.DOCS["LVMH"]
        comp = lambda i: "Safran" if i.startswith("saf") else "LVMH"  # noqa: E731
        return {"hits": {"hits": [hit(i, company=comp(i)) for i in ids[: kw["size"]]]}}


def call_companies(es):
    out = []
    for c in es.calls:
        filt = c["knn"].get("filter") if "knn" in c else c["query"]["bool"]["filter"]
        out.append(filt[0]["term"]["company"] if filt else None)
    return out


def run(q, **kw):
    es = CompanyES()
    r = search.retrieve(q, size=10, query_vector=[0.0] * 1024, scorer=by_length, es=es, **{"use_tables": False, **kw})
    return r, es


def test_retrieve_without_company_has_no_filter():
    r, es = run("Quel est le dividende par action ?")
    assert r["companies"] == [] and call_companies(es) == [None, None]
    assert all(c["index"] == "cac40_bgem3" for c in es.calls)


def test_retrieve_filters_on_detected_company():
    r, es = run("Quel est le chiffre d'affaires de LVMH ?")
    assert r["companies"] == ["LVMH"] and call_companies(es) == ["LVMH", "LVMH"]
    assert {h["company"] for h in r["hits"]} == {"LVMH"}


def test_retrieve_comparison_keeps_both_companies():
    r, es = run("Compare la dette de Safran et de LVMH", use_rerank=False)
    assert r["companies"] == ["Safran", "LVMH"]
    assert call_companies(es) == ["Safran", "Safran", "LVMH", "LVMH"]  # une recherche par societe
    assert [h["company"] for h in r["hits"][:4]] == ["Safran", "LVMH", "Safran", "LVMH"]


def test_retrieve_comparison_reranks_each_company_at_depth():
    seen = []

    def scorer(q, texts):
        seen.append(len(texts))
        return by_length(q, texts)

    es = CompanyES()
    r = search.retrieve("Safran ou LVMH ?", size=10, depth=5, query_vector=[0.0] * 1024, scorer=scorer, es=es, use_tables=False)
    assert seen == [10]  # 5 par societe, en un seul appel au modele
    assert {h["company"] for h in r["hits"]} == {"Safran", "LVMH"} and len(r["hits"]) == 10


def test_retrieve_no_filter_option_ignores_detection():
    r, es = run("Quel est le chiffre d'affaires de LVMH ?", use_filter=False)
    assert r["companies"] == [] and call_companies(es) == [None, None]


def test_retrieve_explicit_empty_companies():
    r, es = run("Chiffre d'affaires de LVMH", companies=[])
    assert call_companies(es) == [None, None]


def test_retrieve_rerank_depth_and_toggle():
    seen = []

    def scorer(q, texts):
        seen.append(len(texts))
        return by_length(q, texts)

    es = CompanyES()
    search.retrieve("q", size=10, depth=20, query_vector=[0.0] * 1024, scorer=scorer, es=es, use_tables=False)
    search.retrieve("q", size=10, use_rerank=False, query_vector=[0.0] * 1024, scorer=scorer, es=es, use_tables=False)
    assert seen == [20]


def test_interleave_dedup():
    a = [{"id": "1"}, {"id": "2"}, {"id": "3"}]
    b = [{"id": "x"}, {"id": "2"}]
    assert [h["id"] for h in search.interleave([a, b], 10)] == ["1", "x", "2", "3"]


def test_retrieve_size_larger_than_depth_keeps_rrf_tail():
    seen = []

    def scorer(q, texts):
        seen.append(len(texts))
        return [-float(len(t)) for t in texts]

    es = CompanyES()
    r = search.retrieve("LVMH", size=15, depth=5, query_vector=[0.0] * 1024, scorer=scorer, es=es, use_tables=False)
    ids = [h["id"] for h in r["hits"]]
    assert seen == [5] and len(ids) == 15 and len(set(ids)) == 15
    assert set(ids[:5]) == {f"lv{i}" for i in range(5)}  # top 5 reclasse
    assert ids[5:] == [f"lv{i}" for i in range(5, 15)]  # suite dans l'ordre RRF


def test_cli_rerank_default_follows_config(monkeypatch):
    calls = []
    monkeypatch.setattr(search, "retrieve", lambda *a, **kw: calls.append(kw["use_rerank"]) or
                        {"hits": [], "companies": [], "timings_ms": {}})
    cases = ((["q"], False, False), (["q"], True, True), (["q", "--rerank"], False, True), (["q", "--no-rerank"], True, False))
    for argv, cfg, expected in cases:
        monkeypatch.setattr(search, "RERANK_ENABLED", cfg)
        monkeypatch.setattr("sys.argv", ["search", *argv])
        search.main()
        assert calls[-1] is expected, (argv, cfg)


# ---------- option Table Retriever (Q2) ----------

class IndexES(FakeES):
    """Resultats differents selon l'index (general / tableaux)."""

    def __init__(self, general, tables):
        super().__init__()
        self.general, self.tables = general, tables

    def search(self, **kw):
        self.calls.append(kw)
        ids = self.tables if kw["index"] == "cac40_tables" else self.general
        return {"hits": {"hits": [hit(i, page=n, text=f"C {i}") for n, i in enumerate(ids[: kw["size"]], 1)]}}


def test_with_tables_adds_only_new_candidates_with_original_text():
    general = [{"id": f"g{i}", "text": f"g{i}"} for i in range(25)]
    tables = [{"id": "g3", "text": "C g3", "chunk": "g3"}, {"id": "t1", "text": "C t1", "chunk": "chunk t1"},
              {"id": "t2", "text": "C t2", "chunk": "chunk t2"}, {"id": "t3", "text": "C t3", "chunk": "chunk t3"}]
    out = search.with_tables(general, tables, depth=20, quota=2)
    assert len(out) == 20 and [h["id"] for h in out[-2:]] == ["t1", "t2"]
    assert out[-1]["text"] == "chunk t2" and [h["id"] for h in out[:18]] == [f"g{i}" for i in range(18)]


def test_retrieve_with_tables_off_by_default_and_quota_when_on():
    es = IndexES([f"g{i}" for i in range(30)], ["t1", "g0", "t2", "t3"])
    scorer = lambda q, texts: [float(len(texts) - k) for k in range(len(texts))]  # garde l'ordre
    off = search.retrieve("q", size=10, companies=[], depth=20, query_vector=[0.0] * 1024, scorer=scorer, es=es,
                          use_tables=False)
    assert all(c["index"] != "cac40_tables" for c in es.calls)
    on = search.retrieve("q", size=20, companies=[], depth=20, query_vector=[0.0] * 1024, scorer=scorer, es=es,
                         use_tables=True, quota=2)
    ids = [h["id"] for h in on["hits"]]
    assert ids[-2:] == ["t1", "t2"] and "g18" not in ids and [h["id"] for h in off["hits"]][:10] == ids[:10]
    assert on["hits"][-1]["text"] == "chunk t2"


def test_table_text_plain_chunk_unchanged():
    assert search.table_text({"id": "x", "has_table": False, "text": "abc"}) == "abc"
