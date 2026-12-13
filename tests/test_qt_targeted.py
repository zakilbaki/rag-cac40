"""Tests de l'essai cible (reranking, decomposition), sans reseau : recherche, reranker et LLM simules."""

from types import SimpleNamespace

from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from src import query_transform as qtf


def h(i, company="LVMH", pages=(1,), text=None):
    return {"id": i, "company": company, "page": pages[0], "pages": list(pages), "text": text or f"texte {i}"}


def test_check_subs_rejects_added_numbers_and_companies():
    q = "Comment a évolué la marge de LVMH entre 2023 et 2025 ?"
    kept, rejected = qtf.check_subs(q, ["Marge de LVMH en 2023", "Marge de LVMH en 2024", "Marge de Safran en 2025",
                                        " ", "Marge de LVMH en 2023", "Marge de LVMH en 2025"])
    assert kept == ["Marge de LVMH en 2023", "Marge de LVMH en 2025"]
    assert [r["numbers"] for r in rejected] == [["2024"], []] and rejected[1]["companies"] == ["Safran"]
    assert len(qtf.check_subs("q", [f"s{k}" for k in "abcdef"])[0]) == qtf.MAX_SUBS


def test_decompose_uses_json_schema_and_checks():
    calls = []

    class FakeLLM:
        def generate(self, prompt, **kw):
            calls.append(kw)
            return SimpleNamespace(parsed=qtf.Decomposition(sub_questions=["CA 2025", "CA 2031"]), model="m",
                                   input_tokens=10, output_tokens=5, latency_ms=12.3, attempts=1)

    r = qtf.decompose("Quel CA en 2025 ?", FakeLLM())
    assert r["kept"] == ["CA 2025"] and r["rejected"][0]["numbers"] == ["2031"] and r["latency_ms"] == 12
    assert calls[0]["schema"] is qtf.Decomposition and calls[0]["temperature"] == 0.0


def test_ctx_text_and_company_groups():
    assert tg.ctx_text("Contexte.", "Chunk") == "Contexte.\n\nChunk" and tg.ctx_text("", "Chunk") == "Chunk"
    top = [h("a", "A"), h("b", "B"), h("c", "A")]
    assert tg.by_company(top, ["A"]) == [top]
    groups = tg.by_company(top, ["A", "B"])
    assert [[x["id"] for x in g] for g in groups] == [["a", "c"], ["b"]]
    assert [x["id"] for x in tg.final_of(groups)] == ["a", "b", "c"]


def test_rerank_runs_keep_candidates_and_change_only_order(tmp_path):
    anns = {"q": {"question": "q"}}
    base = {"q": {"top": [{"id": "a"}, {"id": "b"}], "pool": [{"id": "a"}, {"id": "b"}], "companies": []}}
    hits = {"a": h("a", text="aa"), "b": h("b", text="bbb")}
    contexts = {"a": "long contexte pour a", "b": ""}
    rr = qt.Reranker(path=tmp_path / "o.jsonl", scorer=lambda q, t: [float(len(x)) for x in t], seed=False)
    seen = []
    ctx = qt.Reranker(path=tmp_path / "c.jsonl", scorer=lambda q, t: seen.extend(t) or [float(len(x)) for x in t], seed=False)
    runs = tg.rerank_runs(anns, base, hits, contexts, rr, ctx)
    assert [x["id"] for x in runs["BASE*"]["q"]["final"]] == ["b", "a"]
    assert [x["id"] for x in runs["RRF"]["q"]["final"]] == ["a", "b"]
    assert [x["id"] for x in runs["CTX"]["q"]["final"]] == ["a", "b"] and seen[0].startswith("long contexte")
    assert runs["CTX"]["q"]["final"][0]["text"] == "aa"  # metriques sur le chunk original


def test_truncation_counts_long_pairs_and_proof():
    tok = lambda q, t: {"input_ids": [0] * (len(q) + len(t))}
    anns = {"q": {"question": "qq", "company": "LVMH", "key_facts": [{"required": True, "evidence_pages": [1]}]}}
    base = {"q": {"top": [{"id": "a"}, {"id": "b"}]}}
    hits = {"a": h("a", pages=(1,), text="x" * 500), "b": h("b", pages=(2,), text="y")}
    tr = tg.truncation(anns, base, hits, {"a": "c" * 20, "b": ""}, tok=tok)
    assert [r["n"] for r in tr["original"]] == [502, 3] and [r["n"] for r in tr["contexte"]] == [524, 3]
    assert tr["contexte"][0]["proof"] and not tr["contexte"][1]["proof"]


def test_search_quota_reranks_each_sub_question_with_itself(tmp_path):
    lists = {"s1": [h("a"), h("b"), h("c")], "s2": [h("b"), h("d"), h("e")]}
    bm25 = lambda t, index, size, c: lists[t]
    knn = lambda v, index, size, c: []
    seen = []
    rr = qt.Reranker(path=tmp_path / "s.jsonl", scorer=lambda q, t: seen.append(q) or [float(len(t) - k) for k in range(len(t))],
                     seed=False)
    r = tg.search_quota(["s1", "s2"], [], [None, None], rr, bm25, knn, depth=4)
    assert r["quota"] == 2 and seen == ["s1", "s2"]
    assert [x["id"] for x in r["final"]] == ["a", "b", "d"]  # a, b (s1) ; b (doublon), d (s2)


def test_dec_runs_fall_back_to_base_with_less_than_two_sub_questions(tmp_path, monkeypatch):
    monkeypatch.setattr(qt, "CACHE", tmp_path)
    base = {"q": {"final": [], "top": [], "pool": [], "companies": []}}
    runs = tg.dec_runs({"q": {"question": "q"}}, base, {"q": {"kept": ["une seule"]}}, None)
    assert runs["DEC-global"]["q"]["fallback"] and runs["DEC-quota"]["q"]["final"] == []


def test_transforms_without_api_reads_cache_only(tmp_path, monkeypatch):
    from eval import rag_eval as ev

    monkeypatch.setattr(tg, "TRANSFORMS", tmp_path / "t.jsonl")
    key = ev.digest(["DEC", qtf.DEC_VERSION, tg.GEMINI_MODEL, "q1"])
    ev.append_jsonl(tmp_path / "t.jsonl", {"key": key, "id": "a", "kept": ["x", "y"]})
    out = tg.transforms({"a": {"question": "q1"}, "b": {"question": "q2"}}, call=False)
    assert out == {"a": {"key": key, "id": "a", "kept": ["x", "y"]}}
