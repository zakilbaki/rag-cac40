"""RAG adaptatif (src/graph.py) sans reseau : LLM, recherche et reranker factices."""

import json
from pathlib import Path

from src import graph, rag
from src.llm import LLM


def hit(cid, company="Safran", chunk="Le chiffre d'affaires atteint 31 329 M€ en 2025.", score=0.9):
    return {"id": cid, "company": company, "page": 10, "pages": [10], "chunk": chunk, "text": chunk, "score": score,
            "rrf_score": 0.03}


FIRST = [hit("S-1"), hit("S-2", chunk="La marge opérationnelle est de 15,1 % en 2025.")]
SECOND = [hit("S-9", chunk="Le résultat net s'élève à 4 410 M€ en 2025."), hit("S-1")]


class Seq:
    """Fournisseur LLM factice : une reponse JSON par appel, dans l'ordre."""
    name, model = "fake", "fake-1"

    def __init__(self, *payloads):
        self.payloads, self.prompts = list(payloads), []

    def call(self, prompt, system, max_tokens, temperature, schema=None):
        self.prompts.append((system, prompt))
        p = self.payloads.pop(0)
        if isinstance(p, Exception):
            raise p
        return json.dumps(p), 100, 10


def gen(status="answer", claims=(("Le chiffre d'affaires est de 31 329 M€ en 2025.", ["S1"]),), reason=""):
    return {"status": status, "answer": "...", "reason": reason,
            "claims": [{"statement": s, "sources": src} for s, src in claims]}


class Calls:
    def __init__(self, first=FIRST, second=SECOND):
        self.first, self.second, self.searches, self.reranks = first, second, [], 0

    def retrieve(self, q, size, companies=None, use_rerank=True, **kw):
        self.searches.append((q, use_rerank, companies))
        return {"hits": (self.first if use_rerank else self.second)[:size], "companies": companies, "timings_ms": {}}

    def rerank(self, q, texts):
        self.reranks += 1
        return [1.0 if "résultat" in t else len(t) / 1000 for t in texts]  # deterministe


def run(question, *payloads, cues=None, calls=None):
    p = Seq(*payloads)
    c = calls or Calls()
    llm = LLM(p, usage_path=Path("/dev/null"), sleep=lambda s: None)
    deps = graph.Deps(llm=llm, retrieve=c.retrieve, rerank_scores=c.rerank, read=lambda h: h["text"],
                      cues=lambda q: cues or {})
    return graph.answer(question, deps=deps), p, c


def nodes(r):
    return [t["noeud"] for t in r["trace"]]


def test_first_pass_is_baseline_v4():
    """Une reponse complete du premier passage : meme sortie que src.rag.answer, un seul appel LLM."""
    r, p, c = run("Quel est le CA de Safran en 2025 ?", gen())
    base = rag.answer("Quel est le CA de Safran en 2025 ?", llm=LLM(Seq(gen()), usage_path=Path("/dev/null")),
                      retrieve_fn=lambda q, size, **kw: {"hits": FIRST[:size], "companies": ["Safran"], "timings_ms": {}})
    for k in ("status", "answer", "claims", "retrieved", "rejected_claims", "reason", "model_status", "companies"):
        assert r[k] == base[k], k
    assert nodes(r) == ["analyser", "rechercher", "generer", "evaluer", "finaliser"]
    assert len(p.prompts) == 1 and r["adaptive"]["budget"] == {"llm": 1, "searches": 1, "reranks": 1}
    assert "verified_claims" not in r and r["trace"][3]["motif"].endswith("(completude non garantie)")


def test_partial_triggers_rewrite_second_search_and_fusion():
    second = gen(claims=(("Le résultat net s'élève à 4 410 M€ en 2025.", ["S2"]),
                         ("Le chiffre d'affaires est de 31 329 M€ en 2025.", ["S1"])))
    r, p, c = run("Quel est le résultat net de Safran ?", gen("partial", reason="résultat net absent"),
                  {"query": "résultat net consolidé Safran"}, second)
    assert nodes(r) == ["analyser", "rechercher", "generer", "evaluer", "reformuler", "rechercher_plus", "generer",
                        "evaluer", "finaliser"]
    assert r["adaptive"]["budget"] == {"llm": 3, "searches": 2, "reranks": 2} and len(p.prompts) == 3
    assert c.searches[1] == ("résultat net consolidé Safran", False, ["Safran"])  # filtre societe conserve
    gen2 = [t for t in r["trace"] if t["noeud"] == "generer"][1]
    assert gen2["choix"] == "nouvelle" and r["status"] == "answer"
    assert r["adaptive"]["provenance"]["S-9"] == ["passe 2 : résultat net consolidé Safran"]
    assert r["adaptive"]["provenance"]["S-1"] == ["passe 1", "passe 2 : résultat net consolidé Safran"]
    # question d'origine pour la generation, jamais la requete reformulee
    assert "Question : Quel est le résultat net de Safran ?" in p.prompts[2][1]


def test_cited_first_pass_chunk_is_kept_in_second_context():
    r, p, c = run("Quel est le résultat net de Safran ?", gen("partial"), {"query": "résultat net"}, gen("partial"))
    assert "[S1] Entreprise : Safran | Document : safran_2025.pdf | Pages : 10 | Chunk : S-1" in p.prompts[2][1]


def test_dec_failure_does_not_trigger_a_fourth_call():
    q = "Quel est le CA et la marge de Safran en 2025 ?"
    r, p, c = run(q, gen("partial", reason="marge absente"), {"sub_questions": ["CA et marge de Safran en 2025"]},
                  gen("partial"))
    ref = [t for t in r["trace"] if t["noeud"] == "reformuler"][0]
    assert ref["technique"] == "DEC -> repli sans LLM" and len(p.prompts) == 3
    assert r["adaptive"]["requetes"] == [f"{q} marge absente"]
    assert r["adaptive"]["budget"]["llm"] == 3


def test_reformulation_error_counts_as_a_call_and_falls_back():
    r, p, c = run("Quel est le résultat net de Safran ?", gen("partial", reason="manque"), RuntimeError("boom"),
                  gen("partial"))
    ref = [t for t in r["trace"] if t["noeud"] == "reformuler"][0]
    assert "boom" in ref["erreur"] and r["adaptive"]["budget"]["llm"] == 3 and r["adaptive"]["passages"] == 2


def test_budget_stops_after_second_pass():
    r, p, c = run("Quel est le résultat net de Safran ?", gen("partial"), {"query": "x"}, gen("partial"))
    last = [t for t in r["trace"] if t["noeud"] == "evaluer"][-1]
    assert last["decision"] == "fin" and last["motif"] == "budget atteint" and r["adaptive"]["passages"] == 2
    assert len(c.searches) == 2 and c.reranks == 1  # 1 reranking dans retrieve (factice), 1 pour la fusion


def test_abstention_becomes_answer_only_with_new_evidence():
    # seconde reponse fondee uniquement sur un extrait du premier contexte (S-1) : abstention gardee
    old_only = gen(claims=(("Le chiffre d'affaires est de 31 329 M€ en 2025.", ["S2"]),))  # S2 = S-1 au 2e passage
    calls = Calls(second=[hit("S-1")])
    r, *_ = run("Quel est le CA de Safran ?", gen("abstain", claims=(), reason="rien"), {"query": "CA"}, old_only,
                calls=calls)
    assert r["status"] == "abstain"
    # fondee sur un extrait nouveau : reponse
    new = gen(claims=(("Le résultat net s'élève à 4 410 M€ en 2025.", ["S1"]),))
    r, *_ = run("Quel est le résultat net de Safran ?", gen("abstain", claims=(), reason="rien"), {"query": "résultat"},
                new, calls=Calls(second=[hit("S-9", chunk="Le résultat net s'élève à 4 410 M€ en 2025.")]))
    assert r["status"] == "answer"


def test_fusion_keeps_facts_drops_duplicates_and_conflicts():
    prev = {"status": "partial", "claims": [
        {"statement": "Le chiffre d'affaires de Safran est de 31 329 M€ en 2025.", "sources": [{"chunk_id": "a", "label": "S1"}]}],
        "rejected_claims": []}
    new = {"status": "answer", "retrieved": [{"chunk_id": "a", "label": "S3"}], "rejected_claims": [], "claims": [
        {"statement": "Le chiffre d'affaires de Safran est de 30 000 M€ en 2025.", "sources": [{"chunk_id": "b", "label": "S1"}]},
        {"statement": "Le résultat net de Safran atteint 4 410 M€.", "sources": [{"chunk_id": "c", "label": "S2"}]}]}
    best, info = graph.select_best(prev, new, {"a"})
    assert info == {"choix": "fusion", "faits_gardes": 1, "faits_ajoutes": 1, "conflits_ecartes": 1}
    assert [c["statement"][:15] for c in best["claims"]] == ["Le chiffre d'af", "Le résultat net"]
    assert "31 329" in best["claims"][0]["statement"]  # le fait deja verifie gagne sur la valeur contradictoire
    assert best["claims"][0]["sources"][0]["label"] == "S3" and best["status"] == "partial"
    dup = {**new, "claims": [prev["claims"][0]]}
    assert graph.select_best(prev, dup, {"a"})[1]["choix"] == "nouvelle"  # couvre le fait precedent, sans ajout


def test_relation():
    a = {"statement": "Le chiffre d'affaires est de 31 329 M€ en 2025."}
    assert graph.relation({"statement": "Chiffre d'affaires 2025 : 31 329 M€."}, [a]) == "same"
    assert graph.relation({"statement": "Le chiffre d'affaires est de 30 000 M€ en 2024."}, [a]) == "conflict"
    assert graph.relation({"statement": "Le résultat net atteint 4 410 M€."}, [a]) == "new"


def test_constraints_kept_in_reformulated_queries():
    q, added = graph.keep_constraints("CA de Safran en 2024 et 2025 ?", ["chiffre d'affaires Safran 2025"])
    assert q == ["chiffre d'affaires Safran 2025 2024"] and added == ["2024"]


MIXED = [hit("S-1"), hit("L-1", company="LVMH")]


def test_no_cue_single_company_claims_still_asks_for_clarification():
    """Les societes du contexte ne levent pas l'ambiguite : sans indice dans la question, clarification."""
    r, p, _ = run("Quel est le chiffre d'affaires en 2025 ?", gen(), calls=Calls(first=MIXED))
    assert r["status"] == "clarify" and "Safran" in r["reason"] and len(p.prompts) == 1
    assert [t for t in r["trace"] if t["noeud"] == "clarifier"][0]["decision"] == "clarification"


def test_cue_matching_verified_claims_gives_scoped_answer():
    r, *_ = run("Quel est le chiffre d'affaires des moteurs LEAP ?", gen(), cues={"Safran": ["moteurs leap"]},
                calls=Calls(first=MIXED))
    assert r["status"] == "answer" and r["answer"].startswith("Réponse pour Safran (indice dans la question : « moteurs leap »)")
    assert len(r["claims"]) == 1


def test_cue_for_another_company_asks_for_clarification():
    r, *_ = run("Quel est le chiffre d'affaires des Maisons ?", gen(), cues={"LVMH": ["maisons"]}, calls=Calls(first=MIXED))
    assert r["status"] == "clarify"


def test_named_company_never_clarifies():
    r, *_ = run("Quel est le CA de Safran ?", gen("clarify", claims=()), calls=Calls(first=MIXED))
    assert r["status"] == "abstain" and r["reason"].startswith("La question cite Safran : pas de clarification.")


def test_question_cues_from_corpus_vocabulary():
    from collections import Counter

    from src.cues import question_cues

    df = {"global banking": Counter({"BNP Paribas": 12}), "global": Counter({"BNP Paribas": 30, "Safran": 4}),
          "banking": Counter({"BNP Paribas": 40}), "maisons": Counter({"LVMH": 50, "Safran": 1}),
          "aveva": Counter({"Schneider Electric": 3})}
    assert question_cues("Résultat de Global Banking ?", df) == {"BNP Paribas": ["banking", "global banking"]}
    assert question_cues("Combien de Maisons ?", df) == {}       # present dans deux documents
    assert question_cues("Revenus d'AVEVA ?", df) == {}          # trop rare (3 chunks < 5)
    assert question_cues("Revenus d'AVEVA ?", df, min_df=3) == {"Schneider Electric": ["aveva"]}


def test_seed_reuses_v4_first_pass_only_for_identical_context():
    q = "Quel est le CA de Safran en 2025 ?"
    v4, _, _ = run(q, gen())
    cached = {**{k: v for k, v in v4.items() if k not in ("adaptive", "trace")}, "key": "k4", "config": {"x": 1},
              "timings_ms": {"llm": 900.0}}
    p, c = Seq(), Calls()
    deps = graph.Deps(llm=LLM(p, usage_path=Path("/dev/null"), sleep=lambda s: None), retrieve=c.retrieve,
                      rerank_scores=c.rerank, read=lambda h: h["text"], cues=lambda q: {}, seed={q: cached})
    r = graph.answer(q, deps=deps)
    assert p.prompts == [] and r["trace"][2]["cache"] is True and r["claims"] == v4["claims"]
    assert "key" not in r and "config" not in r and r["adaptive"]["budget"]["llm"] == 1
    # contexte different : pas de reprise, generation reelle
    p2 = Seq(gen())
    deps.llm, deps.seed = LLM(p2, usage_path=Path("/dev/null"), sleep=lambda s: None), {q: {**cached, "retrieved": []}}
    assert graph.answer(q, deps=deps)["trace"][2]["cache"] is False and len(p2.prompts) == 1
    # clarification en cache : regeneree
    p3 = Seq(gen())
    deps.llm, deps.seed = LLM(p3, usage_path=Path("/dev/null"), sleep=lambda s: None), {q: {**cached, "status": "clarify"}}
    graph.answer(q, deps=deps)
    assert len(p3.prompts) == 1


def test_partial_not_upgraded_to_answer_without_new_chunk():
    first = [{"chunk_id": "S-1", "label": "S1"}]
    claim = {"statement": "Le chiffre d'affaires est de 31 329 M€ en 2025.",
             "sources": [{"chunk_id": "S-1", "label": "S1", "company": "Safran"}]}
    prev = {"status": "partial", "claims": [claim], "retrieved": first}
    new = {"status": "answer", "claims": [claim], "retrieved": first}
    best, info = graph.select_best(prev, new, {"S-1"})
    assert best["status"] == "partial" and info["statut_garde"] == "partial"
    # extrait nouveau cite : la montee est permise
    fresh = {**claim, "sources": [{"chunk_id": "S-9", "label": "S2", "company": "Safran"}]}
    best, info = graph.select_best(prev, {**new, "claims": [claim, fresh]}, {"S-1"})
    assert best["status"] == "answer" and "statut_garde" not in info


def test_no_relaunch_of_abstention_on_weak_first_context():
    weak = [hit("S-1", score=0.1), hit("S-2", score=0.05)]
    r, p, c = run("Quel est le CA de Safran en 2025 ?", gen("abstain", claims=()), calls=Calls(first=weak))
    assert nodes(r)[-2:] == ["evaluer", "finaliser"] and len(p.prompts) == 1 and len(c.searches) == 1
    assert "contexte faible" in r["trace"][3]["motif"]
    # contexte fort : relance
    r, p, _ = run("Quel est le CA de Safran en 2025 ?", gen("abstain", claims=()), {"query": "CA Safran 2025"},
                  gen("abstain", claims=()))
    assert "reformuler" in nodes(r)


def test_partial_guard_keeps_status_reason_and_trace_consistent():
    # 2e passage « answer » sur le seul extrait du 1er contexte (S-1, cite en S1 ou relabellise) : partial garde
    r, p, c = run("Quel est le chiffre d'affaires de Safran ?", gen("partial", reason="ventilation absente"),
                  {"query": "chiffre d'affaires Safran"}, gen())
    g2 = [t for t in r["trace"] if t["noeud"] == "generer"][1]
    ev = [t for t in r["trace"] if t["noeud"] == "evaluer"][1]
    assert r["status"] == "partial" and r["reason"] == "ventilation absente"
    assert g2["statut"] == "answer" and g2["statut_garde"] == g2["statut_retenu"] == "partial"
    assert ev["decision"] == "fin" and ev["motif"] == "budget atteint"


def test_citations_consistent_after_fusion():
    # fusion : fait ancien (S-1) garde, fait nouveau (S-9) ajoute ; chaque label pointe vers son extrait
    # 2e contexte : S1 = S-1 (cite au 1er passage, garde en tete), S2 = S-9 (nouveau)
    second = gen(claims=(("Le résultat net s'élève à 4 410 M€ en 2025.", ["S2"]),))
    r, _, _ = run("Quel est le résultat net de Safran ?", gen("partial"), {"query": "résultat net"}, second)
    assert [t for t in r["trace"] if t["noeud"] == "generer"][1]["choix"] == "fusion"
    labels = {x["label"]: x["chunk_id"] for x in r["retrieved"]}
    assert len(labels) == len(r["retrieved"]) and len(r["claims"]) == 2
    for c in r["claims"]:
        for s in c["sources"]:
            assert labels[s["label"]] == s["chunk_id"] and s["chunk_id"] in r["adaptive"]["provenance"]
