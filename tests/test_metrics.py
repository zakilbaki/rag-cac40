import math

import numpy as np
import pytest

from eval.bm25 import BM25
from eval.metrics import boot_ci, evidence_hit, per_question, union_topk

DOCS = {
    "a": {"company": "LVMH", "pages": [10], "raw": "Le chiffre d'affaires est de 80 807 millions d’euros."},
    "b": {"company": "LVMH", "pages": [10, 11], "raw": "suite"},
    "c": {"company": "Safran", "pages": [10], "raw": "80 807 millions d'euros"},
    "d": {"company": "LVMH", "pages": [12], "raw": "autre"},
    "e": {"company": "LVMH", "pages": [99], "raw": "rien"},
}
Q = {"company": "LVMH", "pages": [10, 11, 12], "evidence": "80 807 millions d'euros"}


def test_hit_and_first_rank_ignore_wrong_company():
    r = per_question(["c", "e", "a"], Q, DOCS)
    assert r["first"] == 3
    assert r["hit@1"] == 0 and r["hit@3"] == 1
    assert r["mrr@20"] == pytest.approx(1 / 3)


def test_recall_deduplicates_pages():
    r = per_question(["a", "b", "d"], Q, DOCS)
    # a -> {10}, b -> {10, 11} (10 deja vue), d -> {12}
    assert r["recall@1"] == pytest.approx(1 / 3)
    assert r["recall@3"] == pytest.approx(1.0)
    assert r["recall@20"] == pytest.approx(1.0)  # moins de 20 resultats : derniere valeur


def test_ndcg_dedup_gain():
    # a apporte 10, a2 (doublon de page 10) n'apporte rien, d apporte 12
    docs = DOCS | {"a2": {"company": "LVMH", "pages": [10], "raw": ""}}
    r = per_question(["a", "a2", "d"], Q, docs)
    dcg = 1 / math.log2(2) + 1 / math.log2(4)
    idcg = 1 / math.log2(2) + 1 / math.log2(3) + 1 / math.log2(4)
    assert r["ndcg@3"] == pytest.approx(dcg / idcg)
    assert per_question(["a", "b", "d"], Q, DOCS)["ndcg@3"] == pytest.approx(1.0)


def test_no_relevant_result():
    r = per_question(["e", "c"], Q, DOCS)
    assert r["first"] is None and r["mrr@20"] == 0 and r["hit@20"] == 0 and r["ndcg@10"] == 0


def test_wrong_company_rate():
    r = per_question(["c", "a", "e", "d", "b"], Q, DOCS)
    assert r["wrong@5"] == pytest.approx(1 / 5)


def test_evidence_hit_normalizes_and_checks_company():
    assert evidence_hit(["c"], Q, DOCS) == 0.0  # bon texte, mauvaise societe
    assert evidence_hit(["e", "a"], Q, DOCS, k=2) == 1.0  # apostrophe typographique normalisee
    assert evidence_hit(["e", "a"], Q, DOCS, k=1) == 0.0
    assert evidence_hit(["a"], {"company": "LVMH", "pages": [10]}, DOCS) is None  # hors denominateur


def test_union_same_budget():
    a = [f"a{i}" for i in range(20)]
    b = ["a0", "a1"] + [f"b{i}" for i in range(18)]
    u = union_topk(a, b, 10, 20)
    assert len(u) == 20 and len(set(u)) == 20
    assert u[:10] == a[:10]
    assert u[10:18] == [f"b{i}" for i in range(8)]  # b[:10] sans les doublons a0, a1
    assert u[18:] == ["a10", "b8"]  # puis alternance a / b


def test_union_short_lists():
    assert union_topk(["x"], ["y", "x"], 10, 20) == ["x", "y"]


def test_boot_ci_paired():
    rng = np.random.default_rng(0)
    d, lo, hi = boot_ci([1, 1, 1, 1], [0, 0, 0, 0], rng, 1000)
    assert (d, lo, hi) == (1.0, 1.0, 1.0)
    d, lo, hi = boot_ci([1, 0, 1, 0], [0, 0, 0, 0], rng, 1000)
    assert d == 0.5 and lo <= 0.5 <= hi


def test_bm25_matches_formula_and_mask():
    idx = BM25([["a", "b"], ["a"], ["c"]])
    s = idx.scores(["a"])
    n, df, avg = 3, 2, 4 / 3
    idf = math.log(1 + (n - df + 0.5) / (df + 0.5))
    expect0 = idf * 1 * 2.2 / (1 + 1.2 * (1 - 0.75 + 0.75 * 2 / avg))
    assert s[0] == pytest.approx(expect0)
    assert idx.top(["a"], 5) == [1, 0]  # doc court d'abord
    assert idx.top(["a"], 5, mask=np.array([True, False, True])) == [0]
    assert idx.top(["zz"], 5) == []


def test_sommaire_locate():
    from eval.ablation_ctx import locate, meta_text, parse_sommaire

    som = parse_sommaire("- A (x, y) : p. 1 à 10\n  - A1 : p. 2 à 4\n- B : p. 11 à 20")
    assert som == [(0, "A (x, y)", 1, 10), (1, "A1", 2, 4), (0, "B", 11, 20)]
    assert locate(som, 3) == ("A (x, y)", "A1")
    assert locate(som, 8) == ("A (x, y)", "")
    assert locate(som, 99) == ("", "")
    assert meta_text("LVMH", 2025, "B", "") == "LVMH 2025 B"
