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


def test_number_not_in_cited_chunk_is_flagged():
    r, _ = run(out(claims=(("Le CA est de 32 000 M€ en 2025.", ["S1"]),)), [hit(1)])
    assert r["status"] == "answer" and r["claims"][0]["numbers_verified"] is False
    assert any("32000" in w for w in r["warnings"])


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
