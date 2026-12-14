"""Metriques et phases de l'evaluation RAG avec des reponses simulees (aucun appel reseau)."""

import json

from eval import rag_eval as ev
from src.llm import LLMResponse

FACTS = [
    {"id": "q1#1", "type": "number", "fact": "Charges 2025", "value": "-287", "unit": "M€", "period": "2025", "scope": "",
     "evidence_pages": [10], "required": True},
    {"id": "q1#2", "type": "number", "fact": "Charges 2024", "value": "-141", "unit": "M€", "period": "2024", "scope": "",
     "evidence_pages": [10], "required": True},
    {"id": "q1#3", "type": "text", "fact": "Détail", "period": "", "scope": "", "evidence_pages": [11], "required": False},
]


def ann(i="q1", expected="answer", facts=FACTS, clarify=False, company="Schneider Electric"):
    return {"id": i, "question": f"question {i} ?", "company": company, "expected": expected,
            "accepted_companies": [company], "ambiguous": clarify, "accept_clarify": clarify,
            "company_in_question": not clarify,
            "key_facts": [{**f, "id": f"{i}#{f['id'].split('#')[1]}"} for f in facts] if expected == "answer" else [],
            "origin": "proposed", "notes": "", "validated": "dev_reference"}


def gen(i="q1", status="answer", answer="Charges de 287 M€ en 2025 et 141 M€ en 2024.", company="Schneider Electric", pages=(10,)):
    claims = [{"statement": answer, "kind": "extracted", "calculation": "",
               "sources": [{"label": "S1", "chunk_id": "c1", "company": company, "pages": list(pages)}]}] \
        if status in ("answer", "partial") else []
    return {"key": f"g-{i}-{status}", "id": i, "status": status, "answer": answer if claims else "", "claims": claims,
            "rejected_claims": [], "reason": "", "retrieved": [{"label": "S1", "chunk_id": "c1", "company": company,
                                                                "pages": list(pages), "score": 1.0}],
            "timings_ms": {"retrieval": 300.0, "llm": 1500.0}, "limiter_wait_ms": 500.0,
            "tokens": {"input": 5000, "output": 100}}


def jud(i="q1", verdicts=("correct", "correct", "absent"), in_ctx=(True, True, True), extras=(), statements=(True, True),
        cites=(True,)):
    facts = [{"id": f"{i}#{k}", "answer_verdict": v, "in_context": c, "justification": ""}
             for k, (v, c) in enumerate(zip(verdicts, in_ctx), 1)]
    return {"id": i, "facts": {"facts": facts, "extra_claims": [{"statement": s, "verdict": v} for s, v in extras],
                               "relevancy": 3},
            "faith": {"statements": [{"statement": "x", "supported": b} for b in statements],
                      "claims": [{"claim": 1, "supported_by_citations": all(cites),
                                  "citations": [{"label": "S1", "useful": u} for u in cites]}]},
            "tokens": {"input": 7000, "output": 300}}


def test_perfect_answer():
    s = ev.question_scores(ann(), gen(), jud())
    assert s["question_correct"] and s["complete"] and s["req_correct"] == 2
    assert s["latency_ms"] == 1300.0  # attente du limiteur exclue
    assert s["presence_hits"] == 2 and s["presence_not_correct"] == 0  # diagnostic sans signe


def test_wrong_value_and_extra_wrong_claim_are_penalised():
    s = ev.question_scores(ann(), gen(), jud(verdicts=("correct", "incorrect", "absent"),
                                             extras=[("Hausse de 50 %", "incorrect"), ("Siège à Rueil", "unverifiable")]))
    assert not s["question_correct"]
    m = ev.compute_metrics({"q1": ann()}, {"q1": gen()}, {"q1": jud(extras=[("Hausse de 50 %", "incorrect")])})["metrics"]
    assert m["correctness_facts"]["value"] == 2 / 3  # 2 corrects / (2 + 0 faux + 1 affirmation supplementaire fausse)
    assert m["correctness_questions"]["value"] == 0


def test_presence_of_number_is_not_correctness():
    g = gen(answer="Charges de -287 M€ en 2024.")  # bon nombre, mauvaise periode
    s = ev.question_scores(ann(), g, jud(verdicts=("incorrect", "absent", "absent")))
    assert s["presence_hits"] == 1 and s["presence_not_correct"] == 1 and s["correct"] == 0


def test_justified_clarification_not_penalised():
    anns = {"q1": ann(clarify=True), "q2": ann("q2")}
    gens = {"q1": gen(status="clarify"), "q2": gen("q2")}
    juds = {"q1": jud(verdicts=("absent", "absent", "absent")), "q2": jud("q2")}
    m = ev.compute_metrics(anns, gens, juds)["metrics"]
    assert m["completeness"]["value"] == 1.0 and m["completeness"]["n"] == 1  # q1 hors calcul
    assert m["abstention"]["a_justified_clarify"] == 1 and m["abstention"]["precision"]["n"] == 0
    assert m["clarification"] == {"justified": 1, "unjustified": 0, "wrong_company": 0}


def test_unjustified_clarification_counts_zero():
    m = ev.compute_metrics({"q1": ann()}, {"q1": gen(status="clarify")}, {"q1": jud(verdicts=("absent",) * 3)})["metrics"]
    assert m["completeness"]["value"] == 0 and m["clarification"]["unjustified"] == 1


def test_abstention_metrics_and_uncertain_case():
    anns = {"u1": ann("u1", "abstain"), "u-bnp-20": ann("u-bnp-20", "abstain"), "q1": ann()}
    gens = {"u1": gen("u1", "abstain"), "u-bnp-20": gen("u-bnp-20", "clarify"), "q1": gen(status="abstain")}
    m = ev.compute_metrics(anns, gens, {"q1": jud(verdicts=("absent",) * 3)})["metrics"]
    ab = m["abstention"]
    assert ab["recall"]["value"] == 0.5 and ab["precision"]["value"] == 0.5 and ab["u_unjustified_clarify"] == 1
    assert m["uncertain"]["u-bnp-20"] == {"status": "clarify", "as_annotated": 0.5, "other_reading": 1.0}
    assert m["completeness"]["value"] == 0  # abstention sur une question A : 0


def test_faithfulness_and_citations():
    m = ev.compute_metrics({"q1": ann()}, {"q1": gen()}, {"q1": jud(statements=(True, False), cites=(True, False))})["metrics"]
    assert m["faithfulness"]["value"] == 0.5
    assert m["citation_precision"]["value"] == 0.5 and m["citation_recall"]["value"] == 0


def test_wrong_company():
    s = ev.question_scores(ann(), gen(company="LVMH"), jud(verdicts=("incorrect", "absent", "absent")))
    assert s["wrong_company"] and ev.attribute(s, None) == "mauvaise société"


def test_bootstrap_is_reproducible():
    rows = [{"n": i % 2, "d": 1} for i in range(30)]
    a = ev.boot(rows, lambda r: r["n"], lambda r: r["d"])
    assert a == ev.boot(rows, lambda r: r["n"], lambda r: r["d"])
    assert a["value"] == 0.5 and a["ci95"][0] < 0.5 < a["ci95"][1]


def test_attribution_requires_complete_oracle_context():
    s = ev.question_scores(ann(), gen(status="abstain"), jud(verdicts=("absent",) * 3, in_ctx=(False, False, False)))
    assert ev.is_failure(s)
    assert ev.attribute(s, {"context_complete": False, "success": False}) == "contexte oracle incomplet : non attribuable"
    assert ev.attribute(s, {"context_complete": True, "success": False}).startswith("échec aussi avec l'oracle")
    assert ev.attribute(s, {"context_complete": True, "success": True}) == "retrieval : aucune preuve récupérée"
    s2 = ev.question_scores(ann(), gen(), jud(verdicts=("incorrect", "correct", "absent")))
    assert ev.attribute(s2, None) == "génération : erreur de valeur"  # faits dans le contexte : pas besoin d'oracle


def test_oracle_coverage_checks_required_values():
    hits = [{"chunk": "Charges de restructuration : (287) en 2025 et (141) en 2024."}]
    assert ev.oracle_coverage(ann(), hits) == {"numeric_complete": True, "missing_numeric": []}
    assert ev.oracle_coverage(ann(), [{"chunk": "Charges : (287)."}])["missing_numeric"] == ["q1#2"]


def test_faith_prompt_never_contains_reference():
    chunks = [{"label": "S1", "company": "Schneider Electric", "pages": [10], "chunk": "texte transmis"}]
    p = ev.faith_prompt("question ?", gen(), chunks)
    assert "texte transmis" in p and "RÉFÉRENCE" not in p and "Charges 2024" not in p
    assert "FAITS DE RÉFÉRENCE" in ev.facts_prompt(ann(), gen(), chunks)


class FakeLLM:
    def __init__(self, parsed):
        self.parsed, self.calls, self.limiter = parsed, [], None

    def generate(self, prompt, system=None, max_tokens=0, schema=None, tag=""):
        self.calls.append((tag, prompt))
        return LLMResponse("{}", "fake", "fake", 100, 10, 1.0, 1, self.parsed[schema.__name__])


def test_generate_and_judge_use_cache(tmp_path):
    anns = [ann()]
    calls = []

    def fake_answer(q, llm=None, retrieve_fn=None):
        calls.append(q)
        return {k: v for k, v in gen().items() if k not in ("key", "id", "limiter_wait_ms")}

    llm = FakeLLM({})
    g1 = ev.generate(anns, tmp_path, llm=llm, answer_fn=fake_answer)
    g2 = ev.generate(anns, tmp_path, llm=llm, answer_fn=fake_answer)
    assert len(calls) == 1 and g1["q1"]["key"] == g2["q1"]["key"]

    j = jud()
    fake = FakeLLM({"FactsJudgment": ev.FactsJudgment(**j["facts"]), "FaithJudgment": ev.FaithJudgment(**j["faith"])})
    fetch = lambda ids: {"c1": {"id": "c1", "chunk": "Charges (287) et (141)."}}
    ev.judge(anns, g1, tmp_path, llm=fake, fetch=fetch)
    ev.judge(anns, g1, tmp_path, llm=fake, fetch=fetch)
    assert [t for t, _ in fake.calls] == ["judge_facts", "judge_faith"]  # 2 appels, puis cache
    faith_prompt = fake.calls[1][1]
    assert "FAITS DE RÉFÉRENCE" not in faith_prompt and "Charges (287)" in faith_prompt
    assert len((tmp_path / "judgments.jsonl").read_text().splitlines()) == 1


def test_no_judge_call_for_correct_abstention(tmp_path):
    fake = FakeLLM({})
    out = ev.judge([ann("u1", "abstain")], {"u1": gen("u1", "abstain")}, tmp_path, llm=fake, fetch=lambda ids: {})
    assert fake.calls == [] and out["u1"]["facts"] is None


def test_pilot_ids_exist_and_exclude_test_set():
    ids = {json.loads(line)["id"] for line in open(ev.ROOT / "eval/rag_annotations.jsonl")}
    assert set(ev.PILOT) <= ids and len(ev.PILOT) == 10


def test_page_metrics_use_company_and_page():
    # meme numero de page, autre societe : ne compte pas
    assert ev.page_metrics("Safran", [10], [{"company": "LVMH", "pages": [10]}]) == (False, 0.0)
    hit, recall = ev.page_metrics("Safran", [10, 11, 12], [{"company": "Safran", "pages": [10, 11]},
                                                          {"company": "LVMH", "pages": [12]}])
    assert hit and recall == 2 / 3
    assert ev.page_metrics("Safran", [], []) == (False, None)


def test_question_page_scores_ignore_other_company():
    s = ev.question_scores(ann(), gen(company="LVMH"), jud(), legacy_pages=[10])
    assert not s["page_hit"] and s["page_recall"] == 0 and s["fact_page_recall"] == 0 and s["legacy_page_hit"] is False
    s = ev.question_scores(ann(), gen(pages=(10,)), jud(), legacy_pages=[10, 99])
    # faits requis q1#1 et q1#2 sur p10 : recall 1 ; Hit compte aussi le fait optionnel (p11)
    assert s["page_hit"] and s["page_recall"] == 1 and s["fact_page_recall"] == 1 and s["legacy_page_recall"] == 0.5


def test_retrieval_metrics_are_question_means():
    anns = {"q1": ann(), "q2": ann("q2")}
    gens = {"q1": gen(), "q2": gen("q2", pages=(11,))}
    r = ev.compute_metrics(anns, gens, {"q1": jud(), "q2": jud("q2")})["metrics"]["retrieval"]
    assert r["page_hit@10"] == 1 and r["page_recall@10"] == 0.5 and r["n"] == 2


def test_question_set_split():
    assert ev.question_set("u-bnp-03") == "user" and ev.question_set("bnp-03") == "claude"
    lines = ev.by_set_table({"claude": ev.compute_metrics({"q1": ann()}, {"q1": gen()}, {"q1": jud()})["metrics"]})
    assert any("questions Claude" in x for x in lines) and any(x.startswith("| Correctness (faits) | 100%") for x in lines)


def test_review_sheet_has_chunks_evidence_and_metric_sections():
    texts = {"c1": {"chunk": "Les charges atteignent 287 M€."}}
    pages = {("Schneider Electric", 10): ("Tableau : charges de -287 M€ en 2025 et -141 M€ en 2024.", set())}
    sheet = ev.review_sheet([("q1", "réponse correcte")], {"q1": ann()}, {"q1": gen()}, {"q1": jud()}, texts, pages)
    assert "Les charges atteignent 287 M€." in sheet  # chunk transmis
    assert "q1#1 : p10 : « …" in sheet and "287" in sheet.split("q1#1 : p10")[1][:120]  # preuve de reference
    assert "q1#3 : p11 (fait texte : voir la page)" in sheet
    for title in ("### Correctness", "### Faithfulness", "### Citations"):
        assert title in sheet
    assert "citation [S1] → utile" in sheet and "par ses citations" in sheet


def test_review_agreement_is_per_metric():
    sheet = ev.review_sheet([("q1", "réponse correcte")], {"q1": ann()}, {"q1": gen()},
                            {"q1": jud(statements=(True, False), cites=(True,))})
    lines = sheet.splitlines()
    ticks = iter(["x ", " x", "x ", "x ", " x", "xx"])  # oui, non, ...
    for k, line in enumerate(lines):
        if line.startswith("- [ ] oui [ ] non"):
            a, b = next(ticks, "  ")
            lines[k] = line.replace("[ ] oui [ ] non", f"[{a}] oui [{b}] non", 1)
    agr = ev.review_agreement("\n".join(lines))
    # Correctness : 3 faits -> oui, non, oui ; Faithfulness : 2 enonces -> oui, non ; Citations : 2 lignes -> invalide, non relue
    assert agr["Correctness"] == {"agree": 2, "disagree": 1, "unreviewed": 0, "invalid": 0, "rate": 2 / 3}
    assert agr["Faithfulness"]["agree"] == 1 and agr["Faithfulness"]["disagree"] == 1
    assert agr["Citations"]["invalid"] == 1 and agr["Citations"]["unreviewed"] == 1 and agr["Citations"]["rate"] is None


def test_legacy_pages_match_question_files():
    legacy = ev.legacy_pages()
    assert len(legacy) == 200 and legacy["u-tte-02"] == [7, 425]


def test_judge_v3_rules_in_prompts():
    assert ev.JUDGE_VERSION == "v3"
    assert "Une omission n'est jamais \"incorrect\"" in ev.FACTS_SYSTEM
    assert "jamais correct" in ev.FACTS_SYSTEM and "entité" in ev.FACTS_SYSTEM
    assert "MÊME SI une autre citation la prouve aussi" in ev.FAITH_SYSTEM
    assert "faits de référence" not in ev.FAITH_SYSTEM.lower()  # faith : chunks transmis seulement


def test_cached_oracle_contexts_keep_order(tmp_path):
    row = {"key": "k", "id": "q1", "retrieved": [{"label": "S1", "chunk_id": "b"}, {"label": "S2", "chunk_id": "a"}]}
    (tmp_path / "oracle.jsonl").write_text(json.dumps(row) + "\n", encoding="utf-8")
    fetch = lambda ids: {i: {"id": i, "chunk": i.upper()} for i in ids}
    ctx = ev.cached_oracle_contexts(tmp_path, fetch=fetch)
    assert [h["id"] for h in ctx["q1"]] == ["b", "a"]


def test_question_level_default():
    assert ev.question_level({"level": "tableau"}) == "tableau"
    assert ev.question_level({"level": None}) == "non classées"


def test_compare_runs_lists_changed_questions():
    from eval import compare_runs as cr
    base = {"id": "q1", "answered": True, "status": "answer", "question_correct": False, "req_correct": 0,
            "n_required": 1, "incorrect": 1, "supported": 1, "statements": 1}
    same = dict(base, id="q2")
    a = {"scores": [base, same]}
    b = {"scores": [dict(base, question_correct=True, req_correct=1, incorrect=0), same]}
    rows = cr.changes(a, b)
    assert len(rows) == 1 and rows[0].startswith("| q1 | mieux |")
    resegmented = {"scores": [base, dict(same, supported=3, statements=3)]}  # meme verdict, autre decoupage
    assert cr.changes(a, resegmented) == []


# ---------- essai A/B contexte enrichi ----------

def test_paired_boot_zero_for_identical_runs():
    from eval import context_ab as ab
    rows = [{"id": f"q{i}", "x": i % 2} for i in range(10)]
    d = ab.paired_boot(rows, rows, lambda s: True, lambda s: s["x"], lambda s: 1)
    assert d["diff"] == 0 and d["ci95"] == [0.0, 0.0] and d["n_a"] == d["n_b"] == 10


def test_paired_boot_detects_shift_and_uses_each_filter():
    from eval import context_ab as ab
    a = [{"id": f"q{i}", "ok": False, "in": i < 5} for i in range(10)]
    b = [{"id": f"q{i}", "ok": True, "in": True} for i in range(10)]
    d = ab.paired_boot(a, b, lambda s: s["in"], lambda s: s["ok"], lambda s: 1)
    assert d["a"] == 0 and d["b"] == 1 and d["diff"] == 1 and d["n_a"] == 5 and d["n_b"] == 10


def test_ab_sample_excludes_clarify_rule_failures():
    from eval import context_ab as ab
    base = {"expected": "answer", "justified_clarify": False, "question_correct": True, "complete": True}
    scores = [dict(base, id="t1"), dict(base, id="t2", question_correct=False), dict(base, id="t3", complete=False),
              dict(base, id="u1", expected="abstain")]
    anns = {"t1": {"level": "tableau"}, "t2": {"level": "tableau"}, "t3": {"level": "tableau"}, "u1": {"level": None}}
    gens = {"t1": {"status": "answer"}, "t2": {"status": "answer"},
            "t3": {"status": "clarify", "model_status": "answer"}, "u1": {"status": "abstain"}}
    got = {x["id"]: x["kind"] for x in ab.select_sample(scores, anns, gens)}
    assert got == {"t1": "réussite", "t2": "échec", "u1": "sans réponse"}


def test_ab_rebuild_hits_keeps_order_and_original_text():
    from eval import context_ab as ab
    gen = {"retrieved": [{"label": "S1", "chunk_id": "b", "company": "LVMH", "pages": [3], "score": 0.9},
                         {"label": "S2", "chunk_id": "a", "company": "LVMH", "pages": [4, 5], "score": 0.8}]}
    texts = {"a": {"chunk": "texte a"}, "b": {"chunk": "texte b"}}
    hits = ab.rebuild_hits(gen, texts, {"b": "contexte b"})
    assert [h["id"] for h in hits] == ["b", "a"] and hits[0]["chunk"] == "texte b"
    assert hits[0]["context"] == "contexte b" and hits[1]["context"] == ""


def test_ab_changed_rows_and_same_answer():
    from eval import context_ab as ab
    rows = ["| q1 | mieux | a | b |", "| q2 | moins bien | a | b |"]
    assert ab.changed(rows) == {"q1": "mieux", "q2": "moins bien"}
    g = {"status": "answer", "answer": "x", "claims": [{"statement": "s"}]}
    assert ab.same_answer(g, dict(g)) and not ab.same_answer(g, dict(g, answer="y"))


def test_ab_fixed_scope_uses_same_questions_for_all_configs():
    from eval import context_ab as ab
    row = lambda i, jc=False, exp="answer": {"id": i, "expected": exp, "justified_clarify": jc}
    scores = {"A": [row("q1"), row("q2"), row("u1", exp="abstain")],
              "B": [row("q1"), row("q2", jc=True), row("u1", exp="abstain")]}
    specs, n = ab.fixed_scope(scores)
    assert n == 1
    common, all_a = specs[0][1], specs[1][1]
    assert [s["id"] for s in scores["A"] if common(s)] == ["q1"]
    assert [s["id"] for s in scores["B"] if all_a(s)] == ["q1", "q2"]


def _run_main(monkeypatch, tmp_path, validated):
    import sys

    import pytest
    path = tmp_path / "test_annotations.jsonl"
    path.write_text(json.dumps({**ann("t-sch-01"), "validated": validated}, ensure_ascii=False) + "\n", encoding="utf-8")
    monkeypatch.setattr(ev, "OUT", tmp_path / "out")
    monkeypatch.setattr(ev, "generate", lambda *a, **k: pytest.fail("generation lancee"))
    monkeypatch.setattr(sys, "argv", ["rag_eval", "--run", "x", "--all", "--annotations", str(path), "--phases", "generate"])
    return ev.main


def test_eval_refuses_test_annotations_not_human_validated(monkeypatch, tmp_path):
    import pytest
    for v in (False, "inter_llm", "true"):  # seuls True (humain) et "dev_reference" passent
        main = _run_main(monkeypatch, tmp_path, v)
        with pytest.raises(SystemExit, match="non validees"):
            main()


def test_eval_accepts_human_validated_test_annotations(monkeypatch, tmp_path):
    import pytest
    main = _run_main(monkeypatch, tmp_path, True)
    with pytest.raises(pytest.fail.Exception, match="generation lancee"):  # le controle est passe
        main()


def test_test_questions_have_their_own_set():
    assert ev.question_set("t-bnp-01") == "test" and ev.question_set("u-bnp-01") == "user"
    assert ev.question_set("bnp-01") == "claude"


def test_paired_comparison_refuses_incomplete_runs(monkeypatch, tmp_path):
    import pytest

    from eval import compare_paired as cp
    path = tmp_path / "a.jsonl"
    rows = [{**ann("t-sch-01"), "validated": True}, {**ann("t-sch-02", expected="abstain"), "validated": True}]
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    monkeypatch.setattr(ev, "OUT", tmp_path)
    for run, ids in (("a", ["t-sch-01", "t-sch-02"]), ("b", ["t-sch-01"])):  # b : une generation manque
        (tmp_path / run).mkdir()
        (tmp_path / run / "generations.jsonl").write_text(
            "".join(json.dumps({**gen(i, status="abstain"), "key": i}) + "\n" for i in ids), encoding="utf-8")
    with pytest.raises(SystemExit, match="b : t-sch-02 sans generation"):
        cp.report("a", "b", path, complete=True)
    # t-sch-01 attend une reponse : son jugement manque dans les deux runs
    assert cp.incomplete({r["id"]: r for r in rows}, "a", {"t-sch-01": {"status": "abstain"}, "t-sch-02": {"status": "abstain"}}, {}) == \
        ["a : t-sch-01 sans jugement"]
