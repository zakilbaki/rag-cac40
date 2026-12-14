"""Structure des annotations RAG (sans les textes des PDF, absents de la CI)."""

import json

from eval import check_rag_annotations as c


def test_annotations_structure_matches_dev_questions():
    rows = c.load()
    qids = [json.loads(line)["id"] for path in c.QUESTIONS for line in path.open(encoding="utf-8")]
    assert c.check_structure(rows, qids) == []
    assert len(rows) == 200
    assert sum(r["expected"] == "abstain" for r in rows) == 22
    assert {"bnp-14", "u-bnp-03"} <= {r["id"] for r in rows if r["ambiguous"]}


def test_ambiguity_only_for_questions_without_company():
    for r in c.load():
        if r["ambiguous"]:
            assert not r["company_in_question"] and r["accept_clarify"]


def test_found_handles_french_number_formats():
    assert c._found("12858", "Résultat net 12 858 M€", set())
    assert c._found("0.85", "solde de 0,85 €", set())
    assert not c._found("858", "Résultat net 12 858 M€", set())
    assert not c._found("12.6", "12,65 %", set())


def test_structure_detects_errors():
    rows = c.load()
    bad = [dict(rows[0], expected="maybe")] + rows[1:]
    assert any("expected invalide" in e for e in c.check_structure(bad, [r["id"] for r in rows]))


def test_computed_facts_match_their_formula():
    computed = [f for r in c.load() for f in r["key_facts"] if f["type"] == "computed"]
    assert computed
    for f in computed:
        assert c.within(c.formula_value(f), float(f["expected"]), f["tolerance"]), f["id"]


def test_atomic_numbers_have_one_value():
    for r in c.load():
        for f in r["key_facts"]:
            if f["type"] == "number":
                assert isinstance(f["value"], str) and "values" not in f


def test_wrong_formula_is_detected():
    f = {"id": "x#1", "type": "computed", "fact": "écart", "period": "", "scope": "", "evidence_pages": [1],
         "required": True, "unit": "M€", "formula": "a - b", "expected": "10", "tolerance": {"abs": 0.5, "rel": 0.01},
         "operands": [{"name": "a", "value": "30"}, {"name": "b", "value": "15"}]}
    assert any("attendu 10" in e for e in c.check_fact("x", f))


def test_structure_checked_against_given_question_ids():
    from eval import check_rag_annotations as c
    row = {**c.load()[0], "id": "t-x-01"}
    row["key_facts"] = [{**f, "id": f"t-x-01#{k}"} for k, f in enumerate(row["key_facts"], 1)]
    assert c.check_structure([row], ["t-x-01"]) == []
    assert c.check_structure([row], ["saf-01"]) == ["ids differents de ceux du fichier de questions"]
