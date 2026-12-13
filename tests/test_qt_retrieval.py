"""Tests du banc d'essai Query Transformations (phase 0), sans reseau : recherche et reranker simules."""

from eval import qt_retrieval as qt


def h(i, company="LVMH", pages=(1,), text=None):
    return {"id": i, "company": company, "page": pages[0], "pages": list(pages), "text": text or f"texte {i}",
            "chunk": text or f"texte {i}"}


def test_fmt_value_and_leak_query():
    assert qt.fmt_value("6602") == "6 602" and qt.fmt_value("22.6") == "22,6" and qt.fmt_value("abc") == "abc"
    ann = {"key_facts": [
        {"id": "f1", "fact": "Ventes Vins et Spiritueux", "value": "6602", "unit": "M€", "period": "2023", "scope": "",
         "type": "number", "required": True, "evidence_pages": [14]},
        {"id": "f2", "fact": "Optionnel", "value": "1", "type": "number", "required": False, "evidence_pages": [2]}]}
    q = qt.leak_query(ann)
    assert "Ventes Vins et Spiritueux" in q and "6 602" in q and "M€" in q and "2023" in q and "Optionnel" not in q


def test_reranker_cache_scores_only_missing_pairs(tmp_path):
    calls = []
    scorer = lambda q, texts: calls.append(list(texts)) or [float(len(t)) for t in texts]
    r = qt.Reranker(path=tmp_path / "s.jsonl", scorer=scorer, seed=False)
    r.scores("q", [h("a", text="aa"), h("b", text="bbb")])
    r.scores("q", [h("a", text="aa"), h("c", text="c")])
    assert calls == [["aa", "bbb"], ["c"]] and r.computed == 3
    again = qt.Reranker(path=tmp_path / "s.jsonl", scorer=scorer, seed=False)
    assert again.scores("q", [h("b"), h("c")]) == [3.0, 1.0] and again.computed == 0


def test_search_fuses_dedups_and_reranks_with_original_question(tmp_path):
    lists = {"q": [h("a"), h("b")], "x": [h("b"), h("c")]}
    bm25 = lambda t, index, size, c: lists[t]
    knn = lambda v, index, size, c: []
    seen = []
    scorer = lambda q, texts: seen.append(q) or [{"texte a": 0.1, "texte b": 0.5, "texte c": 0.9}[t] for t in texts]
    r = qt.search("q", [], ["q", "x"], [], qt.Reranker(path=tmp_path / "s.jsonl", scorer=scorer, seed=False), bm25, knn)
    assert [x["id"] for x in r["pool"]] == ["b", "a", "c"]  # b trouve deux fois : premier par RRF, une seule fois
    assert [x["id"] for x in r["final"]] == ["c", "b", "a"] and seen == ["q"]
    assert r["final"][0]["text"] == "texte c" and "text" not in r["pool"][0]


def test_search_interleaves_companies(tmp_path):
    bm25 = lambda t, index, size, c: [h(f"{c}-1", c), h(f"{c}-2", c)]
    knn = lambda v, index, size, c: []
    r = qt.search("q", ["A", "B"], ["q"], [], qt.Reranker(path=tmp_path / "s.jsonl", scorer=lambda q, t: [0.0] * len(t),
                                                          seed=False), bm25, knn)
    assert [x["id"] for x in r["final"]] == ["A-1", "B-1", "A-2", "B-2"]


def test_question_scores_margin_and_value_recall():
    ann = {"id": "q", "company": "LVMH", "company_in_question": True, "accepted_companies": ["LVMH"], "key_facts": [
        {"id": "f1", "type": "number", "fact": "CA", "value": "6602", "required": True, "evidence_pages": [1]},
        {"id": "f2", "type": "number", "fact": "marge", "value": "19", "required": True, "evidence_pages": [2]},
        {"id": "f3", "type": "number", "fact": "dette", "value": "5", "required": True, "evidence_pages": [3]},
        {"id": "f4", "type": "number", "fact": "effectif", "value": "7", "required": True, "evidence_pages": [4]}]}
    run = {"final": [h("a", pages=(1,), text="ventes de 6 602 M€")],
           "top": [h("a", pages=(1,)), h("b", pages=(2,))],
           "pool": [h("a", pages=(1,)), h("b", pages=(2,)), h("c", pages=(3,))]}
    s = qt.question_scores(ann, run)
    assert s["page_recall"] == 0.25 and not s["complete"] and s["rr"] == 1.0 and s["hit1"]
    assert s["value_found"] == 1 and s["value_total"] == 4 and s["wrong_company"] is None
    assert [m["where"] for m in s["missing"]] == qt.WHERES


def test_read_jsonl_keeps_paragraph_separator_inside_text(tmp_path):
    from eval import rag_eval as ev

    path = tmp_path / "r.jsonl"
    ev.append_jsonl(path, {"key": "k", "text": "avant\u2029après"})
    assert ev.read_jsonl(path)["k"]["text"] == "avant\u2029après"


def test_search_depth_limits_reranked_candidates(tmp_path):
    bm25 = lambda t, index, size, c: [h("a"), h("b"), h("c")]
    knn = lambda v, index, size, c: []
    seen = []
    scorer = lambda q, texts: seen.extend(texts) or [1.0] * len(texts)
    r = qt.search("q", [], ["q"], [], qt.Reranker(path=tmp_path / "s.jsonl", scorer=scorer, seed=False), bm25, knn, depth=2)
    assert seen == ["texte a", "texte b"] and [x["id"] for x in r["top"]] == ["a", "b"] and len(r["pool"]) == 3
