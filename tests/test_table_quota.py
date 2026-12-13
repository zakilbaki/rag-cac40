from eval.table_quota import candidates, mix_order


def test_quota_counts_only_new_table_candidates():
    gen = [{"id": f"g{i}"} for i in range(30)]
    tab = [{"id": "g1"}, {"id": "t1"}, {"id": "g19"}, {"id": "t2"}, {"id": "t3"}]
    assert [c[0] for c in candidates(gen, tab, 0, depth=20)] == [f"g{i}" for i in range(20)]
    c = candidates(gen, tab, 2, depth=20)
    assert len(c) == 20 and [x[0] for x in c[-2:]] == ["t1", "t2"]  # g1 et g19 deja presents : pas nouveaux
    assert c[-1] == ("t2", "tableaux", 4) and c[0] == ("g0", "général", 1)


def test_quota_with_fewer_new_candidates_keeps_general():
    gen = [{"id": f"g{i}"} for i in range(30)]
    c = candidates(gen, [{"id": "t1"}], 5, depth=20)
    assert len(c) == 20 and [x[0] for x in c[:19]] == [f"g{i}" for i in range(19)]


def test_mix_order():
    cands = [("a", "général", 1), ("b", "général", 2), ("t", "tableaux", 1)]
    s = {"a": 0.1, "b": 0.9, "t": 0.5}
    assert mix_order(cands, s, 0.0) == ["b", "t", "a"]
    assert mix_order(cands, s, 1.0)[0] in ("b", "t")
    assert mix_order(cands, s, 100.0)[-1] == "b"  # poids enorme : ordre d'origine domine
