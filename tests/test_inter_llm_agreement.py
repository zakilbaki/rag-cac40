"""Accord inter-LLM : comparaison des verdicts par unite, sans appel reseau."""

from eval import inter_llm_agreement as ia
from test_rag_eval import ann, gen, jud


def mine(facts=("correct", "correct", "absent"), statements=(True, True), cites=(True,), supported=True, extra=()):
    return {"id": "q1", "facts": {f"q1#{k}": v for k, v in enumerate(facts, 1)},
            "statements": {str(k): v for k, v in enumerate(statements, 1)},
            "claims": {"1": {"supported": supported, "citations": {f"S{k}": u for k, u in enumerate(cites, 1)}}},
            "extra": list(extra), "notes": "note"}


def run(m, j=None, g=None):
    return ia.compare({"q1": ann()}, {"q1": g or gen()}, {"q1": j or jud()}, {"q1": m})


def test_full_agreement():
    res = run(mine())
    for m in ia.METRICS:
        assert res["by_metric"][m]["rate"] == 1 and res["by_metric"][m]["disagree"] == 0
    assert res["disagreements"] == []


def test_disagreements_are_counted_per_metric():
    res = run(mine(facts=("correct", "absent", "absent"), statements=(True, False), cites=(False,), supported=False))
    bm = res["by_metric"]
    assert bm["Correctness"]["disagree"] == 1 and bm["Correctness"]["agree"] == 2
    assert bm["Faithfulness"]["disagree"] == 1
    assert bm["Citation Recall"]["disagree"] == 1 and bm["Citation Precision"]["disagree"] == 1
    assert res["confusion_gemini_vs_claude"]["correct -> absent"] == 1
    assert {d["metric"] for d in res["disagreements"]} == set(ia.METRICS)


def test_uncertain_is_excluded_from_rate():
    res = run(mine(facts=("uncertain", "correct", "absent")))
    c = res["by_metric"]["Correctness"]
    assert c["uncertain"] == 1 and c["agree"] == 2 and c["rate"] == 1
    assert res["disagreements"][0]["claude"] == "uncertain"


def test_unanswered_and_forgotten_verdicts_count_absent_for_gemini():
    j = jud(verdicts=("correct", "correct"))  # q1#3 oublie par le juge
    units = ia.gemini_units(ann(), gen(), j)["Correctness"]
    assert units["q1#3"][0] == "absent"
    units = ia.gemini_units(ann(), gen(status="abstain"), jud())["Correctness"]
    assert {v for v, _ in units.values()} == {"absent"}


def test_extra_wrong_claims_listed_both_sides():
    j = jud(extras=(("7,5 G$ rachetés", "incorrect"),))
    res = run(mine(extra=({"statement": "autre", "verdict": "incorrect"},)), j=j)
    assert res["extra_wrong_claims"][0]["gemini"][0]["statement"] == "7,5 G$ rachetés"
    assert res["extra_wrong_claims"][0]["claude"][0]["statement"] == "autre"


def test_sample_metrics_compare_both_judges():
    sm = ia.sample_metrics({"q1": ann()}, {"q1": gen()}, {"q1": jud(verdicts=("correct", "incorrect", "absent"))},
                           {"q1": mine(statements=(True, False))})
    assert sm["correctness_facts_gemini"] == 0.5 and sm["correctness_facts_claude"] == 1
    assert sm["faithfulness_gemini"] == 1 and sm["faithfulness_claude"] == 0.5
