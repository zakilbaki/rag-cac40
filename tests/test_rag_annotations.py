"""Structure des annotations RAG (sans les textes des PDF, absents de la CI)."""

import json

from eval import check_rag_annotations as c


def test_annotations_structure_matches_dev_questions():
    rows = c.load()
    qids = [json.loads(line)["id"] for path in c.QUESTIONS for line in path.open(encoding="utf-8")]
    assert c.check_structure(rows, qids) == []
    assert len(rows) == 200
    assert sum(r["expected"] == "abstain" for r in rows) == 22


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
