"""Analyse causale avec l'Oracle : selection, contexte de reference verifie, attribution (sans reseau ni LLM)."""

from eval import oracle_causes as oc

NUM = {"id": "q#1", "type": "number", "value": "12858", "evidence_pages": [203], "required": True, "fact": "RN"}
TXT = {"id": "q#2", "type": "text", "evidence_pages": [204], "required": True, "fact": "Explication"}
CALC = {"id": "q#3", "type": "computed", "evidence_pages": [203], "required": True, "fact": "Écart",
        "operands": [{"value": "12858", "evidence_pages": [203]}, {"value": "10254", "evidence_pages": [203]}]}


def score(i, status="partial", incorrect=0, extra_wrong=0, company="A", ok=False):
    return {"id": i, "expected": "answer", "justified_clarify": False, "status": status, "incorrect": incorrect,
            "extra_wrong": extra_wrong, "question_correct": ok, "complete": ok}


def test_select_cases_takes_wrong_values_then_refusals_then_omissions_by_company():
    scores = [score("o1"), score("o2"), score("o3"), score("w1", "answer", incorrect=1), score("r1", "abstain"),
              score("x1", "answer", extra_wrong=1), score("s1", "answer", ok=True)]
    anns = {s["id"]: {"company": "A" if s["id"] in ("o1", "o2") else "B"} for s in scores}
    cases = oc.select_cases(scores, anns, n=5)
    assert cases[:3] == ["w1", "x1", "r1"]
    assert len(cases) == 5 and "s1" not in cases and {anns[i]["company"] for i in cases[3:]} == {"A", "B"}
    assert oc.select_cases(scores, anns, n=5) == cases  # graine fixe
    assert oc.select_witnesses(scores, anns, n=1) == ["s1"]


def test_verified_context_keeps_every_reference_passage_beyond_k():
    ann = {"key_facts": [NUM, TXT]}
    chunks = {"a": {"pages": [203], "chunk": "Résultat net : 12 858 M€"}, "b": {"pages": [203], "chunk": "autre"},
              "c": {"pages": [204], "chunk": "explication"}, "d": {"pages": [204], "chunk": "suite"}}
    scores = {"a": -5.0, "b": 3.0, "c": 1.0, "d": 2.0}
    ctx = oc.verified_context(ann, chunks, scores, k=2)
    # le passage chiffre "a", mal classe par le reranker, est garde ; ordre final par score
    assert [h["id"] if "id" in h else h["chunk"] for h in ctx] == ["suite", "Résultat net : 12 858 M€"]
    assert len(oc.verified_context(ann, chunks, scores, k=10)) == 4


def unit(value="12858", sent=False, anywhere=False, pool=True, deep=True, chunks=("a",), where=("tables",)):
    return {"value": value, "sent": sent, "anywhere": anywhere, "pool": pool, "deep": deep, "chunks": list(chunks),
            "found_in_page": list(where), "table": True, "artefact": False}


def test_short_values_need_the_judge():
    assert oc.unit_in_context(unit(sent=True), judge_in_context=False)
    assert not oc.unit_in_context(unit("5", sent=True), judge_in_context=False)
    assert oc.unit_in_context(unit("5", sent=True), judge_in_context=True)
    assert not oc.unit_in_context(unit("5", anywhere=True), judge_in_context=True)  # "5" ailleurs : fortuit
    assert not oc.unit_in_context(unit(anywhere=True), judge_in_context=False)  # le juge doit confirmer
    assert oc.unit_in_context(unit(anywhere=True), judge_in_context=True)


def test_diagnose_follows_the_pipeline_order():
    d = oc.diagnose
    assert d(NUM, "absent", False, "partial", [unit(chunks=())]) == "extraction des tableaux"
    assert d(NUM, "absent", False, "partial", [unit(chunks=(), where=())]) == "extraction du texte"
    assert d(NUM, "absent", True, "partial", [unit(pool=False)]) == "retrieval"  # juge seul : pas assez
    assert d(NUM, "absent", False, "partial", [unit()]) == "reranking"
    assert d(NUM, "absent", False, "abstain", [unit(sent=True)]) == "abstention"
    assert d(NUM, "incorrect", False, "answer", [unit(sent=True)]) == "génération : valeur erronée"
    assert d(NUM, "absent", False, "answer", [unit(sent=True)]) == "génération : omission"
    assert d(CALC, "absent", False, "answer", [unit(sent=True), unit("10254", sent=True)]) == "calcul"
    assert d(CALC, "absent", False, "answer", [unit(sent=True), unit("10254", pool=False)]) == "retrieval"
    assert d(TXT, "absent", True, "partial", [unit(None, sent=True)]) == "génération : omission"
    assert d(TXT, "absent", False, "partial", [unit(None, sent=True)]) == "reranking"


def test_confirmation_reads_the_oracle_per_side():
    assert oc.confirm("reranking", "correct").startswith("confirmée")
    assert oc.confirm("retrieval", "absent").startswith("non confirmée")
    assert oc.confirm("génération : omission", "absent").startswith("confirmée")
    assert oc.confirm("abstention", "correct").startswith("corrigé")
    assert oc.confirm("annotation à revoir", "absent") == "à relire"
    assert oc.confirm("reranking", None) == "non teste"


def test_paired_gain_and_question_cause():
    a = [{"r": 0, "n": 2}, {"r": 1, "n": 2}]
    b = [{"r": 2, "n": 2}, {"r": 2, "n": 2}]
    g = oc.paired_gain(a, b, lambda s: s["r"], lambda s: s["n"])
    assert g["value"] == 0.75 and g["ci95"][0] <= 0.75 <= g["ci95"][1] and g["n"] == 2
    assert oc.paired_gain([], [], lambda s: 0, lambda s: 1)["value"] is None
    rows = [{"id": "q", "cause": "reranking"}, {"id": "q", "cause": "retrieval"}, {"id": "q", "cause": "reranking"}]
    assert oc.question_cause(rows, {"id": "q", "extra_wrong": 0}) == "reranking"
    assert oc.question_cause([], {"id": "z", "extra_wrong": 1}) == "affirmation supplémentaire fausse"
