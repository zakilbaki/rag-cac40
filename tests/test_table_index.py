from eval.table_index_eval import wfuse
from src.table_index import documents, search_text

TABLE = "| Indicateur | 2025 | 2024 |\n|---|---|---|\n| Chiffre d'affaires | 1 200 | 1 100 |"


def test_wfuse_weights_and_zero():
    gen = [{"id": "a"}, {"id": "b"}]
    tab = [{"id": "c"}, {"id": "a"}]
    assert [h["id"] for h in wfuse([(1, gen), (0, tab)])] == ["a", "b"]  # poids 0 : liste ignoree
    out = wfuse([(1, gen), (2, tab)])
    assert [h["id"] for h in out] == ["a", "c", "b"]
    assert abs(out[0]["score"] - (1 / 61 + 2 / 62)) < 1e-12


def test_documents_keep_original_and_trace():
    chunk = {"id": "X-1", "company": "Safran", "year": 2025, "page": 3, "pages": [3], "has_table": True,
             "n_tokens": 40, "text": TABLE}
    plain = {**chunk, "id": "X-2", "has_table": False, "text": "Texte."}
    docs = documents([chunk, plain], {("Safran", 3): [TABLE]})
    assert [d["id"] for d in docs] == ["X-1"]  # seuls les chunks avec tableau
    d = docs[0]
    assert d["chunk"] == TABLE and d["status_c"] == "transformé"
    assert "Chiffre d'affaires" in d["text"] and "1 200" in d["text"] and d["text"] != TABLE


def test_search_text_falls_back_to_b():
    rep = {"B": "b", "C": "c", "status": {"C": "repli"}}
    assert search_text(rep) == "b"
    assert search_text({**rep, "status": {"C": "partiel"}}) == "c"
