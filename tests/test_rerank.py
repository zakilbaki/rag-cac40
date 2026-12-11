from collections import Counter

from eval.rerank import flips, needed, sample_oids, split
from eval.robustness import queries


def test_sample_is_stratified_and_stable():
    a, b = sample_oids(), sample_oids()
    assert a == b and len(a) == 40 == len(set(a))
    orig = {q["orig"]["id"]: q["orig"] for q in queries()}
    cells = Counter((orig[o]["company"], orig[o]["set"]) for o in a)
    assert set(cells.values()) == {4} and len(cells) == 10


def test_split():
    assert split("rrf_ctx+base@50") == ("rrf_ctx", "base", 50)
    assert split("bm25_raw") == ("bm25_raw", None, None)


def test_needed_is_ordered_union():
    C = {"lists": {"bm25_raw": {"q": ["a", "b", "c"]}, "bge-m3_raw": {"q": ["b", "d"]}, "rrf_raw": {"q": ["d", "a", "e"]}}}
    assert needed(C, "q", "raw", 2) == ["a", "b", "d"]


def test_flips_counts_gains_and_losses():
    res = {"x": {"o#orig": {"hit@10": 0}, "p#orig": {"hit@10": 1}},
           "y": {"o#orig": {"hit@10": 1}, "p#orig": {"hit@10": 0}}}
    assert flips(res, "x", "y", ["o", "p"], ["orig"], "hit@10") == (1, 1)
