"""Contexte conversationnel (src/conversation.py) avec des clients factices : aucun appel LLM, aucune recherche."""
import hashlib
import json
import re
from pathlib import Path

import pytest

from src import conversation as cv
from src.companies import detect_companies
from src.llm import LLMResponse, QuotaExceeded

ROOT = Path(__file__).resolve().parent.parent


def rag(status="answer", companies=("Safran",), answer="Réponse."):
    return {"status": status, "answer": answer if status in ("answer", "partial") else "", "reason": "",
            "retrieved": [{"company": c, "pages": [3]} for c in companies]}


def play(conv, message, llm=None, cues=None, status="answer", answer="Réponse.", budget=cv.CONTEXT_HISTORY_TOKENS):
    res = cv.resolve(conv, message, llm=llm, cues=cues, budget=budget)
    out = cv.clarify_output(res) if res["route"] == "clarification" else rag(
        status, detect_companies(res["question"]) or ["Safran"], answer)
    cv.record(conv, message, res, out)
    return res


def convo(*messages, **kw):
    conv = cv.new_conversation()
    return conv, [play(conv, m, **kw) for m in messages]


class FakeLLM:
    """Client secondaire factice : rewrite(prompt) et compact(prompt) renvoient les sorties ; raise_on : exception."""

    def __init__(self, rewrite=None, compact=None, raise_on=None):
        self.rewrite = rewrite or (lambda p: {"question": "Question reformulée de Safran ?"})
        self.compact = compact or (lambda p: {})
        self.raise_on, self.calls = raise_on or {}, []

    def generate(self, prompt, system=None, max_tokens=1024, temperature=0.0, tag="", schema=None):
        self.calls.append({"tag": tag, "prompt": prompt, "system": system})
        if tag in self.raise_on:
            raise self.raise_on[tag]
        data = self.rewrite(prompt) if tag == "ctx-rewrite" else self.compact(prompt)
        return LLMResponse("{}", "fake", "fake", len(prompt) // 4, 30, 12.0, 1, schema.model_validate(data))

    def tags(self):
        return [c["tag"] for c in self.calls]


# ---------- premier tour et baselines ----------

def test_first_turn_is_sent_unchanged_for_all_dev_questions():
    """Non-regression : au premier tour, la question transmise au RAG est le message, a l'octet pres."""
    for line in (ROOT / "eval/rag_annotations.jsonl").read_text(encoding="utf-8").splitlines():
        q = json.loads(line)["question"]
        res = cv.resolve(cv.new_conversation(), q)
        assert (res["route"], res["question"]) == ("autonome", q)


def test_conversations_dev_are_frozen():
    data = (ROOT / "eval/conversations_dev.jsonl").read_bytes()
    assert hashlib.sha256(data).hexdigest() == (ROOT / "eval/conversations_dev.sha256").read_text().split()[0]


def test_baseline_modules_do_not_import_the_context_layer():
    for name in ("graph.py", "rag.py", "search.py"):
        assert "conversation" not in (ROOT / "src" / name).read_text(encoding="utf-8")


# ---------- regles ----------

def test_company_period_and_indicator_changes():
    _, r = convo("Quelle est la marge opérationnelle de Safran en 2025 ?", "Et pour LVMH ?", "Et en 2024 ?",
                 "Et son résultat net part du Groupe ?", "Et l'année précédente ?")
    assert [x["route"] for x in r[1:]] == ["regles"] * 4
    assert r[1]["question"] == "Quelle est la marge opérationnelle de LVMH en 2025 ?"
    assert r[2]["question"] == "Quelle est la marge opérationnelle de LVMH en 2024 ?"
    assert r[3]["question"] == "Quel est le résultat net part du Groupe de LVMH en 2024 ?"
    assert r[3]["inherited"] == {"companies": ["LVMH"], "periods": ["2024"]}
    assert r[4]["question"] == "Quel est le résultat net part du Groupe de LVMH en 2023 ?"


def test_comparison_and_both_companies():
    _, r = convo("Quelle est la marge opérationnelle de Safran en 2025 ?", "Compare avec Schneider Electric",
                 "Et le chiffre d'affaires des deux ?")
    assert set(detect_companies(r[1]["question"])) == {"Safran", "Schneider Electric"}
    assert r[2]["question"] == "Quel est le chiffre d'affaires de Safran et de Schneider Electric en 2025 ?"


def test_ambiguous_referent_asks_without_rag_then_precision_resolves():
    conv, r = convo("Quel est le montant des ventes de LVMH en 2025 ?", "Et par rapport à Schneider Electric ?",
                    "Quelle est sa marge opérationnelle ?")
    assert r[2]["route"] == "clarification" and r[2]["options"] == ["LVMH", "Schneider Electric"]
    assert conv["turns"][-1]["status"] == "clarify"
    res = play(conv, "Schneider Electric")
    assert res["question"] == "Quelle est la marge opérationnelle de Schneider Electric en 2025 ?"
    assert res["changes"][0] == "précision : Schneider Electric"


def test_precision_after_a_rag_clarification():
    conv, _ = convo("Quel est le résultat net part du Groupe en 2025 ?", status="clarify")
    res = play(conv, "LVMH")
    assert res["question"] == "Quel est le résultat net part du Groupe en 2025 pour LVMH ?"


def test_complete_question_without_company_d1():
    # une seule societe active : reprise et affichee
    _, r = convo("Quel est le total des capitaux propres de LVMH fin 2025 ?",
                 "Quel est le montant des lignes de crédit confirmées non tirées ?")
    assert r[1]["route"] == "regles" and r[1]["inherited"] == {"companies": ["LVMH"]}
    assert r[1]["question"].endswith("pour LVMH ?") and "2025" not in r[1]["question"]  # nouveau sujet : pas de periode
    # plusieurs societes actives : pas d'heritage force
    _, r = convo("Compare le chiffre d'affaires de LVMH et de Safran en 2025",
                 "Quel est le montant des dépenses de recherche et développement en 2025 ?")
    assert r[1]["route"] == "autonome" and not detect_companies(r[1]["question"])
    # indice d'une autre societe dans la question : pas d'heritage
    _, r = convo("Quelle est la charge d'impôt de Safran en 2025 ?",
                 "Quel est le résultat avant impôt de Global Banking en 2025 ?",
                 cues=lambda q: {"BNP Paribas": ["global banking"]} if "Global" in q else {})
    assert r[1]["route"] == "autonome" and not detect_companies(r[1]["question"])


def test_explicit_message_wins_and_negative_controls_do_not_leak():
    _, r = convo("Quelle est la marge opérationnelle de Safran en 2025 ?",
                 "Combien de Maisons compte le groupe LVMH ?", "Safran a-t-il augmenté son dividende ?")
    assert r[1] == r[1] | {"route": "autonome", "question": "Combien de Maisons compte le groupe LVMH ?"}
    assert r[2]["route"] == "autonome"  # « a-t-il » : inversion, pas une reference


def test_reset_clears_the_state():
    conv, r = convo("Quelle est la marge opérationnelle de Safran en 2025 ?",
                    "Nouvelle question : quel est le ratio MREL subordonné de BNP Paribas ?", "Et en 2024 ?")
    assert r[1]["question"] == "Quel est le ratio MREL subordonné de BNP Paribas ?"
    assert conv["state"]["companies"] == ["BNP Paribas"]
    assert r[2]["question"] == "Quel est le ratio MREL subordonné de BNP Paribas en 2024 ?"


def test_prepositional_complement_and_demonstratives_go_to_the_llm_route():
    for follow in ("Et par les salariés ?", "Quelles difficultés sont anticipées pour cette activité ?", "Depuis quand ?"):
        conv, _ = convo("Quelle part du capital de Safran est détenue par l'État au 31 décembre 2025 ?")
        llm = FakeLLM()
        res = cv.resolve(conv, follow, llm=llm)
        assert res["route"] == "llm" and llm.tags() == ["ctx-rewrite"]


def test_rule_routes_never_call_the_secondary_client():
    llm = FakeLLM()
    convo("Quelle est la marge opérationnelle de Safran en 2025 ?", "Et pour LVMH ?", "Et en 2024 ?",
          "Et son résultat net ?", "Compare avec Safran", "Quel est le total des capitaux propres de LVMH ?", llm=llm)
    assert llm.calls == []


# ---------- route LLM et garde-fous ----------

def test_llm_rewrite_is_used_and_instrumented():
    conv, _ = convo("Quel est le résultat net ajusté part TotalEnergies en 2025 ?")
    llm = FakeLLM(rewrite=lambda p: {"question": "Pourquoi le résultat net ajusté de TotalEnergies a-t-il évolué en 2025 ?"})
    res = cv.resolve(conv, "Pourquoi a-t-il évolué ainsi ?", llm=llm)
    assert res["route"] == "llm" and res["question"].startswith("Pourquoi le résultat net ajusté")
    u = res["llm"]["rewrite"]
    assert (u["calls"], u["output_tokens"], u["ms"], u["fallback"]) == (1, 30, 12.0, None)
    assert res["llm"]["compaction"]["calls"] == 0
    assert llm.calls[0]["system"] == cv.REWRITE_SYSTEM


@pytest.mark.parametrize("bad, why", [
    ("Pourquoi le résultat net de TotalEnergies a-t-il atteint 15 800 M$ en 2025 ?", "nombre ajouté"),
    ("Pourquoi le résultat net de LVMH a-t-il évolué en 2025 ?", "société ajoutée"),
    ("", "question vide"),
])
def test_rewrite_guardrails_fall_back(bad, why):
    conv, _ = convo("Quel est le résultat net ajusté part TotalEnergies en 2025 ?", answer="Il atteint 15 800 M$.")
    res = cv.resolve(conv, "Pourquoi a-t-il évolué ainsi ?", llm=FakeLLM(rewrite=lambda p: {"question": bad}))
    assert res["route"] == "repli" and res["llm"]["rewrite"]["fallback"] == "garde-fous"
    assert any(why in g for g in res["llm"]["rewrite"]["guard"])
    assert "15" not in res["question"] and "TotalEnergies" in res["question"] and "LVMH" not in res["question"]


def test_rewrite_cannot_drop_a_company_or_year_of_the_message():
    conv, _ = convo("Quelle part de femmes compte le G70 de TotalEnergies ?")
    llm = FakeLLM(rewrite=lambda p: {"question": "Quelle part de femmes compte le comité exécutif ?"})
    res = cv.resolve(conv, "Et au comité exécutif de Safran en 2025 ?", llm=llm)
    assert res["route"] == "repli" and "Safran" in res["question"] and "2025" in res["question"]


def test_rewrite_ambiguity_and_failures():
    conv, _ = convo("Quel est le montant des ventes de LVMH en 2025 ?", "Et par rapport à Safran ?")
    res = cv.resolve(conv, "Pourquoi a-t-il baissé ?",
                     llm=FakeLLM(rewrite=lambda p: {"question": "x", "needs_clarification": True}))
    assert res["route"] == "clarification" and res["options"] == ["LVMH", "Safran"]
    conv, _ = convo("Quel est le résultat net ajusté part TotalEnergies en 2025 ?")
    for exc, fallback in [(QuotaExceeded("plein"), "quota du client secondaire"), (RuntimeError("503"), "erreur : RuntimeError")]:
        res = cv.resolve(conv, "Pourquoi a-t-il évolué ainsi ?", llm=FakeLLM(raise_on={"ctx-rewrite": exc}))
        assert res["route"] == "repli" and res["llm"]["rewrite"]["fallback"] == fallback
        assert res["question"] == "Pourquoi a-t-il évolué ainsi pour TotalEnergies en 2025 ?"
    res = cv.resolve(conv, "Pourquoi a-t-il évolué ainsi ?", llm=None)
    assert res["route"] == "repli" and res["llm"]["rewrite"]["fallback"] == "client absent"


def test_answers_reach_the_llm_with_numbers_masked():
    conv, _ = convo("Quel est le résultat net ajusté part TotalEnergies en 2025 ?",
                    answer="Le résultat net ajusté atteint 15 812 M$ (S1), en baisse de 21 %.")
    llm = FakeLLM()
    cv.resolve(conv, "Pourquoi a-t-il baissé ?", llm=llm)
    prompt = llm.calls[0]["prompt"]
    assert "15 812" not in prompt and "21 %" not in prompt and "[nombre]" in prompt
    assert "pas une preuve" in prompt


# ---------- historique, compression, stockage ----------

LONG = "Analyse détaillée des facteurs et des segments, sans chiffre. " * 40  # ~2 400 caracteres


def test_no_compaction_while_the_history_fits_the_budget():
    conv, _ = convo("Quelle est la marge opérationnelle de Safran en 2025 ?", "Et pour LVMH ?", answer=LONG)
    llm = FakeLLM()
    cv.resolve(conv, "Pourquoi a-t-elle baissé ?", llm=llm, budget=4000)
    assert llm.tags() == ["ctx-rewrite"] and conv["summary"] is None
    assert "[Tour 1]" in llm.calls[0]["prompt"]  # historique complet tant qu'il tient dans le budget


def test_compaction_keeps_recent_and_anchor_turns_and_guarantees_entities():
    conv = cv.new_conversation()
    msgs = ["Quelle est la marge opérationnelle de Safran en 2025 ?", "Et pour LVMH ?", "Et en 2024 ?",
            "Et son résultat net ?", "Et pour TotalEnergies ?", "Et en 2023 ?", "Et son coût du risque ?"]
    for m in msgs:
        play(conv, m, answer=LONG)
    llm = FakeLLM(compact=lambda p: {"references": [{"expression": "ce segment", "designe": "Vins et Spiritueux", "tour": 2}]})
    res = cv.resolve(conv, "Pourquoi a-t-il baissé ?", llm=llm, budget=1500)
    assert llm.tags() == ["ctx-compact", "ctx-rewrite"] and res["compacted"]
    s = conv["summary"]["content"]
    assert {"Safran", "LVMH"} <= set(s["companies"])  # ajoutees par le code : le modele factice les oublie
    assert {"2024", "2025"} <= set(s["periods"]) and s["references"][0]["designe"] == "Vins et Spiritueux"
    assert any(g.startswith("ajouté") for g in res["llm"]["compaction"]["guard"])
    open_turns = [t["n"] for t in conv["turns"] if not t.get("covered")]
    assert open_turns[-3:] == [5, 6, 7]
    assert conv["state"]["anchors"]["companies"] in open_turns  # tour qui a pose la societe active
    assert cv.history_view(conv, 1500)[1] <= 1500
    rewrite_prompt = llm.calls[1]["prompt"]
    assert "Résumé des tours" in rewrite_prompt and "[Tour 1]" not in rewrite_prompt


def test_compaction_guardrails_remove_foreign_facts():
    conv = cv.new_conversation()
    for m in ["Quelle est la marge opérationnelle de Safran en 2025 ?", "Et en 2024 ?", "Et son résultat net ?",
              "Et sa charge d'impôt ?", "Et en 2023 ?"]:
        play(conv, m, answer="La marge atteint 15,3 % (S1). " + LONG)
    llm = FakeLLM(compact=lambda p: {"companies": ["Safran", "BNP Paribas"],
                                     "topics": ["marge opérationnelle de 15,3 %", "résultat net"],
                                     "constraints": ["comparer avec BNP Paribas"], "user_questions": ["tour 1 : marge 2025"]})
    cv.resolve(conv, "Pourquoi a-t-elle baissé ?", llm=llm, budget=1200)
    s = conv["summary"]["content"]
    text = json.dumps(s, ensure_ascii=False)
    assert "15,3" not in text and "BNP" not in text  # chiffre d'une reponse, societe jamais citee : retires
    assert "résultat net" in s["topics"] and "tour 1 : marge 2025" in s["user_questions"]


def test_compaction_failure_uses_the_deterministic_summary():
    conv = cv.new_conversation()
    for m in ["Quelle est la marge opérationnelle de Safran en 2025 ?", "Et pour LVMH ?", "Et en 2024 ?", "Et en 2023 ?",
              "Et pour Safran ?"]:
        play(conv, m, answer=LONG)
    res = cv.resolve(conv, "Pourquoi ?", llm=FakeLLM(raise_on={"ctx-compact": RuntimeError("503")}), budget=1200)
    assert res["llm"]["compaction"]["fallback"] == "erreur : RuntimeError" and res["route"] == "llm"
    s = conv["summary"]  # tour 1 garde intact : il a pose l'indicateur actif
    assert s["version"] == "deterministe" and "LVMH" in s["content"]["companies"]
    assert s["content"]["user_questions"] == ["tour 2 : Et pour LVMH ?"] and not conv["turns"][0].get("covered")


def test_storage_limits_summarise_before_dropping():
    conv = cv.new_conversation()
    play(conv, "Quelle est la marge opérationnelle de Safran en 2025 ?")
    for i in range(70):
        play(conv, ["Et pour LVMH ?", "Et pour Safran ?", "Et en 2024 ?", "Et en 2025 ?"][i % 4], answer=LONG)
        assert len(conv["turns"]) <= cv.CONTEXT_RAW_MAX_TURNS
        assert sum(len(t["answer"]) for t in conv["turns"]) <= cv.CONTEXT_RAW_MAX_CHARS
    assert conv["dropped"] > 0 and conv["summary"]["count"] >= conv["dropped"]
    assert conv["summary"]["content"]["companies"][:2] == ["Safran", "LVMH"]
    cv.enforce_storage(conv, max_turns=5)
    assert len(conv["turns"]) == 5


def test_long_conversation_budget_storage_and_no_calls_on_rule_turns():
    """60 tours : budget de la vue respecte a chaque appel, stockage borne, aucun appel sur les tours a regles."""
    plan = ["Et pour LVMH ?", "Et en 2024 ?", "Et son résultat net ?", "Pourquoi ?", "Et pour Safran ?",
            "Et sa dette financière nette ?", "Et en 2025 ?", "Comment l'expliquer ?"]
    budget = 1500

    def compactor(prompt):
        return {"topics": ["marge"], "references": [{"expression": "ce point", "designe": "la marge", "tour": 1}]}

    llm, conv = FakeLLM(compact=compactor), cv.new_conversation()
    play(conv, "Quelle est la marge opérationnelle de Safran en 2025 ?", llm=llm)
    for i in range(60):
        before = len(llm.calls)
        res = play(conv, plan[i % len(plan)], llm=llm, answer=LONG, budget=budget)
        made = llm.tags()[before:]
        if res["route"] == "regles":
            assert made == []
        else:
            assert made in (["ctx-rewrite"], ["ctx-compact", "ctx-rewrite"])
            view = llm.calls[-1]["prompt"].split("Historique")[1].split("Nouveau message")[0]
            assert cv.estimate_tokens(view) <= budget + 50
        assert len(conv["turns"]) <= cv.CONTEXT_RAW_MAX_TURNS
    passes = conv["summary"]["passes"]
    assert passes >= 3 and llm.tags().count("ctx-compact") <= llm.tags().count("ctx-rewrite")
    assert {"Safran", "LVMH"} <= set(conv["summary"]["content"]["companies"])  # rien de perdu apres plusieurs passes


def test_compression_does_not_change_rule_resolutions():
    """Perte d'information : les regles lisent l'etat, pas l'historique ; avec ou sans compression, memes questions."""
    msgs = ["Quelle est la marge opérationnelle de Safran en 2025 ?"] + [
        "Et pour LVMH ?", "Pourquoi ?", "Et en 2024 ?", "Et son résultat net ?", "Comment l'expliquer ?",
        "Et pour TotalEnergies ?", "Et l'année précédente ?", "Pourquoi ?", "Compare avec Safran", "Et en 2025 ?"] * 3
    out = {}
    for budget in (300, 10 ** 9):
        conv, res = convo(*msgs, llm=FakeLLM(), answer=LONG, budget=budget)
        out[budget] = [(r["route"], r["question"]) for r in res if r["route"] == "regles"]
        assert (conv["summary"] is not None) == (budget == 300)
    assert out[300] == out[10 ** 9] and len(out[300]) > 15


def test_error_in_a_previous_answer_does_not_propagate():
    """Une reponse fausse (chiffre, societe) ne passe ni dans le resume, ni dans la question suivante."""
    conv = cv.new_conversation()
    play(conv, "Quelle est la marge opérationnelle de Safran en 2025 ?", answer="La marge de BNP Paribas atteint 99,9 %.")
    play(conv, "Et en 2024 ?", status="abstain", answer="Chez BNP Paribas : 99,9 %.")
    play(conv, "Et en 2023 ?", answer="BNP Paribas : 99,9 %. " + LONG)
    res = play(conv, "Et pour LVMH ?")
    assert res["question"] == "Quelle est la marge opérationnelle de LVMH en 2023 ?"
    play(conv, "Et pour Safran ?")
    echo = FakeLLM(rewrite=lambda p: {"question": re.search(r"Utilisateur : (.*)", p).group(1) + " BNP Paribas 99,9"},
                   compact=lambda p: {"constraints": ["marge de 99,9 % chez BNP Paribas"]})
    res = cv.resolve(conv, "Pourquoi ?", llm=echo, budget=50)
    assert res["route"] == "repli" and "99" not in res["question"] and "BNP" not in res["question"]
    assert "99" not in json.dumps(conv["summary"]["content"]) and "BNP" not in json.dumps(conv["summary"]["content"])


def test_corrupted_summary_never_overrides_the_message():
    conv, _ = convo("Quelle est la marge opérationnelle de Safran en 2025 ?", "Et pour LVMH ?", "Et en 2024 ?")
    conv["summary"] = {"content": cv.Summary(companies=["BNP Paribas"], periods=["2019"]).model_dump(),
                       "first": 1, "last": 1, "count": 1, "passes": 1, "version": "test"}
    res = cv.resolve(conv, "Et pour TotalEnergies en 2025 ?")
    assert res["question"] == "Quelle est la marge opérationnelle de TotalEnergies en 2025 ?"


def test_public_view_hides_answers():
    conv, _ = convo("Quelle est la marge opérationnelle de Safran en 2025 ?", answer="Secret 12 %.")
    view = cv.public_view(conv)
    assert "Secret" not in json.dumps(view, ensure_ascii=False) and view["turns"][0]["route"] == "autonome"


def test_record_after_clarify_output_keeps_the_state():
    conv, _ = convo("Compare le chiffre d'affaires de LVMH et de Safran en 2025")
    res = cv.resolve(conv, "Et son résultat net ?")
    cv.record(conv, "Et son résultat net ?", res, cv.clarify_output(res))
    st = conv["state"]
    assert st["companies"] == ["LVMH", "Safran"] and st["pending"]["kind"] == "ambigu"
    assert st["base_question"] == "Compare le chiffre d'affaires de LVMH et de Safran en 2025"


def test_conversation_eval_runs_with_a_fake_secondary_client():
    """Le script du niveau 3 tourne de bout en bout avec un client factice (aucun appel reel)."""
    from eval import conversation_eval as ce

    echo = FakeLLM(rewrite=lambda p: {"question": re.search(r"Nouveau message : (.*)", p).group(1)})
    out = ce.run("construction", llm=echo, chain=True, budget=600)
    s = out["summary"]
    assert s["llm_usage"]["rewrite"]["calls"] == s["llm_turns"]["n"] > 0 and s["compactions"] > 0
    assert s["llm_usage"]["compaction"]["calls"] > 0 and s["config"] == {"llm": None, "chain": True, "budget": 600}
    base = ce.run("construction")["summary"]
    assert base["llm_usage"]["rewrite"]["calls"] == 0 and "llm" not in base["llm_turns"]["routes"]  # niveau 1 : aucun appel
