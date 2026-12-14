"""Normalisation numerique v2 (src/numeric.py) et son effet sur src.rag.check, option NUMERIC_CHECK=v2."""

from src import numeric, rag


def test_thousands_separators_all_blank_kinds():
    for sep in (" ", " ", " ", " ", "  ", "  ", "  "):
        assert numeric.numbers(f"s'élèvent à 2{sep}080 millions") == {"2080"}, repr(sep)
    assert numeric.numbers("1 234 567 tonnes") == {"1234567"}
    assert numeric.numbers("2\n080") == {"2", "80"}  # saut de ligne : jamais un separateur
    assert numeric.numbers("en 2025 2024") == {"2025", "2024"}  # deux annees ne fusionnent pas


def test_decimals_french_and_english():
    assert numeric.numbers("0,85 € et 12,6 %") == {"0.85", "12.6"}
    assert numeric.numbers("1 234,50 M€") == {"1234.5"}
    assert numeric.numbers("1,234,567.8 USD et 1,234.5") == {"1234567.8", "1234.5"}
    assert numeric.numbers("1,234") == {"1.234"}  # virgule seule : decimale francaise


def test_negative_numbers_read_without_sign():
    assert numeric.numbers("(1 980) et -2 080 et −45,5") == {"1980", "2080", "45.5"}


def test_day_of_month_ignored():
    assert numeric.numbers("au 31 décembre 2025") == {"2025"}


def test_scales_and_percent():
    assert {"37770000000", "37.77", "37770000"} <= numeric.scaled({"37770"})
    assert numeric.percent("0.6528") == "65.28"
    assert numeric.has_scale("37 770 millions d'euros") and numeric.has_scale("12 M€")
    assert not numeric.has_scale("72 795 salariés")


def hit(text, company="LVMH"):
    return {"id": "c1", "company": company, "page": 3, "pages": [3], "chunk": text, "score": 0.9, "rrf_score": 0.1}


def out(statement, kind="extracted", calculation=""):
    return rag.RAGOutput(status="answer", answer=statement, reason="",
                         claims=[rag.Claim(statement=statement, sources=["S1"], kind=kind, calculation=calculation)])


def test_check_v2_accepts_nbsp_number_v1_rejects():
    h = [hit("Les dépenses s’élèvent à 2  080  millions d’euros.")]
    o = out("Les dépenses s'élèvent à 2 080 millions d'euros.")
    assert rag.check(o, h, ["LVMH"], version="v1")["status"] == "abstain"
    assert rag.check(o, h, ["LVMH"], version="v2")["status"] == "answer"


def test_check_v2_unit_conversion_in_calculation():
    h = [hit("Ventes Mode et Maroquinerie : 37 770 millions d'euros ; effectif : 72 795.")]
    o = out("Ventes par salarié : 37770000000/72795=518854.30 euros.", "computed", "37770000000/72795=518854.30")
    assert rag.check(o, h, ["LVMH"], version="v1")["status"] == "abstain"
    assert rag.check(o, h, ["LVMH"], version="v2")["status"] == "answer"


def test_check_v2_percent_of_computed_fraction():
    h = [hit("Production renouvelable 31,4 TWh sur 48,1 TWh.")]
    o = out("Part renouvelable : 31,4/48,1=0,6528, soit 65,28 %.", "computed", "31.4/48.1=0.6528")
    assert rag.check(o, h, ["LVMH"], version="v1")["status"] == "abstain"
    assert rag.check(o, h, ["LVMH"], version="v2")["status"] == "answer"


def test_check_v2_still_rejects_invented_number():
    h = [hit("Le résultat net est de 12 550 millions d'euros.")]
    assert rag.check(out("Le résultat net est de 13 100 millions d'euros."), h, ["LVMH"], version="v2")["status"] == "abstain"
    h2 = [hit("Effectif : 72 795 salariés.")]  # pas d'echelle annoncee : pas de conversion
    assert rag.check(out("Effectif : 72,795 milliers."), h2, ["LVMH"], version="v2")["status"] == "abstain"


def test_replay_rebuilds_model_output():
    from eval import replay_check as rc

    gen = {"id": "q", "question": "Q ?", "companies": ["LVMH"], "status": "abstain", "model_status": "answer",
           "answer": "", "model_answer": "2 080 millions", "reason": "", "claims": [],
           "retrieved": [{"chunk_id": "c1", "company": "LVMH", "pages": [3], "score": 0.9}],
           "rejected_claims": [{"statement": "2 080 millions", "kind": "extracted", "calculation": "",
                                "sources": [{"label": "S1"}], "rejected_because": "x"}]}
    fetch = lambda ids: {"c1": {"chunk": "Total : 2  080  millions d'euros."}}
    [row] = rc.replay({"q": gen}, fetch=fetch)
    assert (row["v1"], row["v2"]) == ("abstain", "answer") and row["recovered"] == ["2 080 millions"]
