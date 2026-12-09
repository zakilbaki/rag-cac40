import json

from eval.run import first_rank, load, mrr, recall


def test_first_rank_needs_company_and_page():
    hits = [
        {"company": "LVMH", "page": 5, "pages": [5, 6]},  # bonne page, mauvaise societe
        {"company": "Safran", "page": 9, "pages": [9]},
        {"company": "Safran", "page": 4, "pages": [4, 5]},
    ]
    assert first_rank(hits, "Safran", [5]) == 3
    assert first_rank(hits, "Safran", [99]) is None


def test_first_rank_falls_back_to_page():
    assert first_rank([{"company": "LVMH", "page": 7}], "LVMH", [7]) == 1


def test_recall_and_mrr():
    ranks = [1, 4, 15, None]
    assert recall(ranks, 10) == 0.5
    assert recall(ranks, 20) == 0.75
    assert mrr(ranks) == (1 + 1 / 4 + 1 / 15) / 4


def test_load_skips_questions_without_pages(tmp_path):
    f = tmp_path / "q.jsonl"
    rows = [{"id": "a", "pages": [3]}, {"id": "b", "pages": []}, {"id": "c", "pages": None}]
    f.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    assert [q["id"] for q in load({"x": f})] == ["a"]
