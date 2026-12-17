"""Offline regression tests for the three proposed retrieval variants."""
from eval.tabular_replay import annotate, candidate_pool, geometry_rows, select


def test_fusion_can_preserve_a_high_rrf_candidate_over_a_nearby_cross_encoder_candidate():
    pool = [(str(i), "g", {0: 0.50, 19: 0.51}.get(i, (i + 11) / 30 if i >= 10 else 0.1))
            for i in range(20)]
    base = select(pool, "baseline")
    fused = select(pool, "fusion")
    assert len(base) == len(fused) == 10
    assert "0" not in {x[0] for x in base}
    assert "0" in {x[0] for x in fused}
    assert [r[0] for r in candidate_pool({f"{i}|g": i for i in range(22)})] == [str(i) for i in range(20)]


def test_adaptive_keeps_ten_when_tail_is_weak_and_never_exceeds_fifteen():
    weak = [(str(i), "g", 0.9 if i < 10 else 0.4) for i in range(20)]
    strong = [(str(i), "g", 0.9 if i < 10 else 0.85) for i in range(20)]
    assert select(weak, "adaptive") == weak[:10]
    assert select(strong, "adaptive") == strong[:15]
    threshold = [(str(i), "g", 0.9 if i < 10 else (0.82 if i < 12 else 0.79)) for i in range(20)]
    assert select(threshold, "adaptive") == threshold[:12]


def test_geometry_associates_split_merged_headers_with_individual_cells():
    unit = (0, 0, 1, 1)
    left, right = (1, 0, 3, 1), (3, 0, 5, 1)
    columns = [unit, (1, 0, 2, 1), (2, 0, 3, 1), (3, 0, 4, 1), (4, 0, 5, 1)]
    raw = [["", "Aerospace", None, "Defence", None],
           ["", "Systems", None, "", None],
           ["EUR million", "2024", "2025", "2024", "2025"],
           ["Sales", "10", "20", "30", "40"]]
    cells = [[unit, left, None, right, None]] * 2 + [columns] * 2
    table = list(geometry_rows(raw, cells))
    text, facts = annotate("|Sales|10|20|30|40|", table)
    assert len(facts) == 1
    assert "Aerospace Systems 2025 = 20" in text
    assert "Defence 2024 = 30" in text
    assert annotate("|Sales|10|20|40|30|", table) == ("", [])
    row, labels, unit = table[0]
    assert annotate("|Sales|10|20|30|40|", table + [(row, labels[::-1], unit)]) == ("", [])
