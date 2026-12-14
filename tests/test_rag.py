"""Tests du RAG sans reseau : recherche et LLM simules."""

import json

import pytest

from src import rag
from src.llm import LLM, parse_json


def hit(i, company="Safran", chunk="Le chiffre d'affaires atteint 31 329 M€ en 2025.", score=0.9):
    return {"id": f"{company}-{i}", "company": company, "page": 10 + i, "pages": [10 + i], "chunk": chunk, "text": chunk,
            "score": score, "rrf_score": 0.03}


def fake_retrieve(hits, companies):
    def f(question, size, **kw):
        return {"hits": hits[:size], "companies": companies, "timings_ms": {"rerank": 1.0}}
    return f


class FakeProvider:
    name, model = "fake", "fake-1"

    def __init__(self, payload):
        self.payload, self.prompts = payload, []

    def call(self, prompt, system, max_tokens, temperature, schema=None):
        self.prompts.append((system, prompt))
        return json.dumps(self.payload), 1234, 56


def run(payload, hits, companies=("Safran",), k=10):
    p = FakeProvider(payload)
    llm = LLM(p, usage_path=__import__("pathlib").Path("/dev/null"), sleep=lambda s: None)
    return rag.answer("Quel est le CA ?", k=k, llm=llm, retrieve_fn=fake_retrieve(hits, list(companies))), p


def out(status="answer", claims=(("Le chiffre d'affaires est de 31 329 M€ en 2025.", ["S1"]),), reason=""):
    return {"status": status, "answer": "31 329 M€", "reason": reason,
            "claims": [{"statement": s, "sources": src} for s, src in claims]}


def test_valid_answer_with_verifiable_citation():
    r, p = run(out(), [hit(1), hit(2)])
    assert r["status"] == "answer" and not r["errors"] and not r["warnings"]
    s = r["claims"][0]["sources"][0]
    assert s == {"label": "S1", "chunk_id": "Safran-1", "company": "Safran", "document": "safran_2025.pdf", "pages": [11]}
    assert r["tokens"] == {"input": 1234, "output": 56} and "llm" in r["timings_ms"]


def test_prompt_contains_labels_metadata_and_k_chunks():
    r, p = run(out(), [hit(i) for i in range(1, 15)], k=10)
    system, prompt = p.prompts[0]
    assert "uniquement à partir des extraits" in system
    assert "[S10]" in prompt and "[S11]" not in prompt and len(r["retrieved"]) == 10
    assert "Document : safran_2025.pdf | Pages : 11 | Chunk : Safran-1" in prompt
    assert "Entreprises citées dans la question : Safran" in prompt


def test_unknown_source_is_removed_and_reported():
    r, _ = run(out(claims=(("CA 31 329 M€", ["S1", "S9"]),)), [hit(1), hit(2)])
    assert r["status"] == "answer" and [s["label"] for s in r["claims"][0]["sources"]] == ["S1"]
    assert any("S9" in e for e in r["errors"])


def test_answer_without_valid_citation_becomes_abstention():
    r, _ = run(out(claims=(("CA 31 329 M€", ["S7"]),)), [hit(1)])
    assert r["status"] == "abstain" and r["model_status"] == "answer" and r["claims"] == []
    assert r["rejected_claims"][0]["rejected_because"] == "aucune source valide"


def test_number_not_in_cited_chunk_is_rejected_not_presented():
    r, _ = run(out(claims=(("Le CA est de 32 000 M€ en 2025.", ["S1"]),)), [hit(1)])
    assert r["status"] == "abstain" and r["claims"] == [] and r["answer"] == ""
    assert "32000" in r["rejected_claims"][0]["rejected_because"]


def test_partly_unverified_answer_becomes_partial_with_rebuilt_answer():
    payload = out(claims=(("Le chiffre d'affaires est de 31 329 M€ en 2025.", ["S1"]), ("La marge est de 15,1 %.", ["S1"])))
    payload["answer"] = "CA de 31 329 M€ et marge de 15,1 %."
    r, _ = run(payload, [hit(1)])
    assert r["status"] == "partial" and len(r["claims"]) == 1 and len(r["rejected_claims"]) == 1
    assert "15" not in r["answer"] and r["answer"] == "Le chiffre d'affaires est de 31 329 M€ en 2025."
    assert "non vérifiée" in r["reason"]


def test_answer_text_with_extra_number_is_rebuilt_from_claims():
    payload = out()
    payload["answer"] = "31 329 M€, en hausse de 18 %."  # 18 % n'est dans aucune affirmation
    r, _ = run(payload, [hit(1)])
    assert r["status"] == "answer" and "18" not in r["answer"]
    assert any("reconstruite" in w for w in r["warnings"])


def test_answer_text_may_repeat_numbers_from_question():
    payload = out()
    payload["answer"] = "En 2025 : 31 329 M€."
    r, _ = run(payload, [hit(1)])
    assert r["answer"] == "En 2025 : 31 329 M€." and not r["warnings"]


def test_computed_claim_verified():
    hits = [hit(1, chunk="Résultat net consolidé : 12 858 M€."), hit(2, chunk="Part du Groupe : 12 226 M€.")]
    payload = out(claims=(("L'écart est de 632 M€.", ["S1", "S2"]),))
    payload["claims"][0] |= {"kind": "computed", "calculation": "12858-12226=632"}
    payload["answer"] = "Écart de 632 M€."
    r, _ = run(payload, hits)
    assert r["status"] == "answer" and r["claims"][0]["kind"] == "computed" and r["answer"] == "Écart de 632 M€."


@pytest.mark.parametrize("calculation,reason", [("12858-12226=700", "resultat faux"), ("12858-999=11859", "absent"),
                                                ("12858-12226", "'='"), ("__import__('os')=1", "illisible|evaluable|absent")])
def test_computed_claim_rejected(calculation, reason):
    hits = [hit(1, chunk="Résultat net consolidé : 12 858 M€."), hit(2, chunk="Part du Groupe : 12 226 M€.")]
    payload = out(claims=(("L'écart est de 632 M€.", ["S1", "S2"]),))
    payload["claims"][0] |= {"kind": "computed", "calculation": calculation}
    r, _ = run(payload, hits)
    assert r["status"] == "abstain"
    import re
    assert re.search(reason, r["rejected_claims"][0]["rejected_because"])


def test_model_partial_status_is_kept():
    payload = out(status="partial", reason="chiffre de LVMH absent")
    r, _ = run(payload, [hit(1)])
    assert r["status"] == "partial" and r["reason"] == "chiffre de LVMH absent" and r["answer"] == "31 329 M€"


def test_evaluate_is_restricted():
    assert rag.evaluate("(10+5)*2/3") == 10
    with pytest.raises(ValueError):
        rag.evaluate("abs(-3)")


def test_ambiguous_company_answer_becomes_clarification():
    hits = [hit(1, "Safran"), hit(2, "LVMH", "Dividende de 13 € par action.")]
    r, _ = run(out(), hits, companies=())
    assert r["status"] == "clarify" and "entreprise" in r["reason"]


def test_model_abstention_and_clarification_are_kept():
    r, _ = run(out(status="abstain", claims=(), reason="cours de bourse absent"), [hit(1)])
    assert r["status"] == "abstain" and r["reason"] == "cours de bourse absent" and r["answer"] == ""
    r, _ = run(out(status="clarify", claims=(), reason="Quelle entreprise ?"), [hit(1, "Safran"), hit(2, "LVMH")], companies=())
    assert r["status"] == "clarify"


def test_weak_reranker_score_is_only_a_warning():
    r, _ = run(out(), [hit(1, score=0.05)])
    assert r["status"] == "answer" and any("preuves faibles" in w for w in r["warnings"])


def test_comparison_citing_two_companies_is_kept_without_company_detected():
    hits = [hit(1, "Safran"), hit(2, "LVMH", "Ventes de 80 805 M€ en 2025.")]
    payload = out(claims=(("Safran : 31 329 M€ en 2025", ["S1"]), ("LVMH : 80 805 M€ en 2025", ["S2"])))
    r, _ = run(payload, hits, companies=())
    assert r["status"] == "answer" and len(r["claims"]) == 2


def test_no_hits_abstains_without_llm_call():
    r, p = run(out(), [])
    assert r["status"] == "abstain" and p.prompts == []


def test_numbers_normalization():
    assert rag.numbers("7 177 millions, 0,85 € et 12,6%") == {"7177", "0.85", "12.6"}
    assert rag.numbers("2 501 millions") == {"2501"}


def test_parse_json_rejects_invalid_and_accepts_fenced():
    good = '```json\n{"status": "abstain", "answer": "", "claims": [], "reason": "x"}\n```'
    assert parse_json(good, rag.RAGOutput).status == "abstain"
    with pytest.raises(ValueError):
        parse_json('{"status": "peut-etre"}', rag.RAGOutput)


# ---------- option contexte enrichi (essai A/B) ----------

def run_ctx(payload, hits, companies=("Safran",)):
    p = FakeProvider(payload)
    llm = LLM(p, usage_path=__import__("pathlib").Path("/dev/null"), sleep=lambda s: None)
    return rag.answer("Quel est le CA ?", llm=llm, retrieve_fn=fake_retrieve(hits, list(companies)), with_context=True), p


def test_default_prompt_unchanged_without_context():
    _, p = run(out(), [dict(hit(1), context="Tableau du compte de résultat")])
    system, prompt = p.prompts[0]
    assert system == rag.system_prompt() and "Contexte explicatif" not in prompt and "Tableau du compte" not in prompt


def test_context_prompt_separates_metadata_context_and_original():
    _, p = run_ctx(out(), [dict(hit(1), context="Tableau du compte de résultat consolidé")])
    system, prompt = p.prompts[0]
    assert system == rag.system_prompt(True) and "jamais une preuve" in system and "suis le contenu original" in system
    meta = prompt.index("Métadonnées : Entreprise : Safran")
    ctx = prompt.index("Contexte explicatif (généré automatiquement, pas une preuve) : Tableau du compte")
    orig = prompt.index("Contenu original du document :\nLe chiffre d'affaires atteint 31 329 M€")
    assert meta < ctx < orig


def test_number_only_in_context_is_rejected():
    h = dict(hit(1), context="Chiffre d'affaires de 32 000 M€ selon le tableau.")  # absent du contenu original
    r, _ = run_ctx(out(claims=(("Le CA est de 32 000 M€ en 2025.", ["S1"]),)), [h])
    assert r["status"] == "abstain" and r["claims"] == []
    assert "32000" in r["rejected_claims"][0]["rejected_because"]


def test_load_contexts_reads_only_requested_ids(tmp_path):
    f = tmp_path / "contexts.jsonl"
    f.write_text("\n".join(json.dumps({"id": i, "context": f"ctx {i}", "text": "x"}) for i in ("a", "b", "c")),
                 encoding="utf-8")
    assert rag.load_contexts({"a", "c"}, path=f) == {"a": "ctx a", "c": "ctx c"}


def test_prompt_v1_kept_and_v2_targets_omissions():
    assert rag.system_prompt(version="v1") == rag.SYSTEM  # baseline v3 (full_v3) inchangee
    v2 = rag.system_prompt(version="v2")
    assert "Pas de conversion d'unité" not in v2 and "découpe la question" in v2
    assert rag.system_prompt(True, version="v2").endswith(rag.CONTEXT_RULES)


def test_answer_output_frozen_baseline_v4():
    """Sortie de answer figee avant l'extraction de generate (tests/data/rag_answer_v4.json)."""
    from pathlib import Path

    cases = {
        "answer": (out(), [hit(1), hit(2)], ("Safran",)),
        "rejet": (out(claims=(("CA 99 999 M€", ["S1"]),)), [hit(1)], ("Safran",)),
        "clarify_code": (out(), [hit(1), hit(2, company="LVMH")], ()),
        "partial": (out(status="partial", reason="manque X"), [hit(1)], ("Safran",)),
        "abstain": (out(status="abstain", claims=(), reason="rien"), [hit(1)], ("Safran",)),
        "computed": ({"status": "answer", "answer": "x", "reason": "", "claims": [
            {"statement": "Ecart 31329-31000=329", "sources": ["S1"], "kind": "computed", "calculation": "31329-31000=329"}]},
            [hit(1)], ("Safran",)),
        "nohits": (out(), [], ("Safran",)),
    }
    frozen = json.loads((Path(__file__).parent / "data" / "rag_answer_v4.json").read_text(encoding="utf-8"))
    for name, (payload, hits, comps) in cases.items():
        r = dict(run(payload, hits, comps)[0])
        r["timings_ms"] = sorted(r["timings_ms"])
        assert json.loads(json.dumps(r, ensure_ascii=False)) == frozen[name], name


def test_generate_keeps_verified_claims_of_a_clarification():
    p = FakeProvider(out())
    llm = LLM(p, usage_path=__import__("pathlib").Path("/dev/null"), sleep=lambda s: None)
    r = rag.generate("Quel est le CA ?", [hit(1), hit(2, company="LVMH")], [], llm, keep_verified=True)
    assert r["status"] == "clarify" and r["claims"] == [] and len(r["verified_claims"]) == 1
    assert "verified_claims" not in rag.generate("Quel est le CA ?", [hit(1)], ["Safran"], llm)
