"""Variantes de selection des extraits (propositions 1 et 2), simulees sans Elasticsearch ni reranker."""

from eval import retrieval_proposals as rp


def hit(i, src="g", table=False, company="A", page=1):
    return {"id": i, "src": src, "has_table": table, "company": company, "pages": [page], "chunk": "x" * 10, "text": i}


def groups(n=30):
    gen = [hit(f"g{i}", table=i % 7 == 0, page=i) for i in range(n)]
    tab = [hit("g1", "t", True), hit("t1", "t", True, page=101), hit("t2", "t", True, page=102), hit("t3", "t", True)]
    return [(gen, tab)]


def scores_for(gr, low=("t1", "t2", "g14")):
    """Score decroissant avec le rang RRF ; les ids de `low` sont relegues en fin de classement."""
    gen, tab = gr[0]
    s = {rp.key(h): -float(n) - (100 if h["id"] in low else 0) for n, h in enumerate(gen + tab)}
    return s


def test_pool_replaces_the_last_candidates_with_new_table_hits():
    gen, tab = groups()[0]
    p, t = rp.pool(gen, tab, 20)
    assert len(p) == 20 and t == ["t1", "t2"] and [h["id"] for h in p[:18]] == [f"g{i}" for i in range(18)]


def test_base_selection_reranks_the_pool():
    gr = groups()
    ids = [h["id"] for h in rp.select(gr, scores_for(gr), 20, 10, None)]
    assert ids == [f"g{i}" for i in range(10)]
    deeper = [h["id"] for h in rp.select(gr, scores_for(gr, low=("g0",)), 40, 10, None)]
    assert "g0" not in deeper and len(deeper) == 10


def test_reserved_table_candidates_and_table_chunks():
    gr = groups()
    s = scores_for(gr)
    p1a = [h["id"] for h in rp.select(gr, s, 20, 10, "table_candidates")]
    assert p1a[:8] == [f"g{i}" for i in range(8)] and p1a[8:] == ["t1", "t2"]
    p1c = rp.select(gr, s, 20, 10, "table_chunks")
    assert len(p1c) == 10 and [h["id"] for h in p1c[8:]] == ["g14", "t1"]  # meilleurs chunks tableau hors des 8 premiers
    assert all(h["has_table"] for h in p1c[8:])


def test_fact_coverage_page_and_verified_passage():
    ann = {"company": "A", "key_facts": [
        {"id": "q#1", "type": "number", "value": "12858", "evidence_pages": [5], "required": True},
        {"id": "q#2", "type": "text", "evidence_pages": [6], "required": True},
        {"id": "q#3", "type": "text", "evidence_pages": [9], "required": False}]}
    chunks = {"c5": {"pages": [5], "chunk": "Résultat 12 858 M€"}, "d5": {"pages": [5], "chunk": "autre"},
              "c6": {"pages": [6], "chunk": "texte"}}
    hits = [{"id": "d5", "company": "A", "pages": [5]}, {"id": "c6", "company": "A", "pages": [6]}]
    cov = rp.fact_coverage(ann, hits, chunks)
    assert [(f["page"], f["passage"]) for f in cov] == [(True, False), (True, True)]  # bonne page, mauvais passage


def test_summarize_reports_paired_gain():
    base = [{"n": 10, "chars": 100, "facts": [{"page": True, "passage": False}]},
            {"n": 10, "chars": 100, "facts": [{"page": True, "passage": True}]}]
    var = [{"n": 12, "chars": 150, "facts": [{"page": True, "passage": True}]},
           {"n": 12, "chars": 150, "facts": [{"page": True, "passage": True}]}]
    s = rp.summarize(var, base)
    assert s["passage"]["value"] == 1.0 and s["passage"]["gain"]["value"] == 0.5 and s["questions_complete"] == 2
    assert s["caracteres"] == 150 and rp.summarize(base, base)["page"]["gain"]["value"] == 0
