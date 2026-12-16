"""Interface Streamlit (ui/app.py) contre l'API reelle avec un faux RAG : aucun modele, aucun appel Gemini."""
import ast
import base64
import json
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient

from src import api
from src.llm import QuotaExceeded
from test_api import Fake, rag_out
from ui import app as ui

ROOT = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.filterwarnings("ignore:You should not use the 'timeout' argument")


def api_client(fake=None):
    return ui.ApiClient("http://testserver", http=TestClient(api.create_app(fake or Fake(), preload=False)))


def mock_client(handler):
    return ui.ApiClient("http://api.test", http=httpx.Client(base_url="http://api.test", transport=httpx.MockTransport(handler)))


HEALTH_OK = {"status": "ok", "elasticsearch": "ok", "queue": {"running": 0, "waiting": 0, "max_waiting": 4},
             "llm": {"key_configured": True, "local_counter": {"requests": 1, "limit": 500}}}


# ---------- regles ----------

def test_ui_never_imports_rag_components():
    tree = ast.parse((ROOT / "ui/app.py").read_text(encoding="utf-8"))
    names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names] + \
            [n.module or "" for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)]
    assert not [x for x in names if x.split(".")[0] in ("src", "eval")]


def test_examples_come_from_dev_set_only():
    dev = {json.loads(x)["question"] for x in (ROOT / "eval/rag_annotations.jsonl").read_text(encoding="utf-8").splitlines() if x}
    assert len(ui.EXAMPLES) == 6
    for _, q in ui.EXAMPLES:
        assert q in dev


# ---------- mise en forme ----------

def test_formatting():
    assert ui.pages_label([35, 36]) == "p. 35-36" and ui.pages_label([5]) == "p. 5" and ui.pages_label([3, 5]) == "p. 3, 5"
    assert ui.fmt_ms(420) == "420 ms" and ui.fmt_ms(4520) == "4,5 s"
    assert ui.duration(45) == "45 s" and ui.duration(600) == "10 min" and ui.duration(5 * 3600 + 1200) == "5 h 20"
    assert ui.md("1 $ et 2 $ | *x*") == r"1 \$ et 2 \$ \| \*x\*"


def test_excerpts_are_plain_text():
    # Un extrait de PDF ne doit pas devenir un titre Markdown (ligne suivie de « --- ») ni du HTML.
    assert ui.esc("Marge en hausse\n---\n<b>10 %</b>  & plus") == "Marge en hausse --- &lt;b&gt;10 %&lt;/b&gt; &amp; plus"
    assert ui.excerpt_text("|2024|2025|\n|---|---|\n|**Résultat**|**4 119**|") == "|2024|2025| |Résultat|4 119|"


def test_compose_question():
    q = "Quel est le résultat net part du Groupe en 2025 ?"
    assert ui.compose_question(q, "LVMH") == "Quel est le résultat net part du Groupe en 2025 pour LVMH ?"
    assert ui.compose_question("Résultat net 2025", "Safran") == "Résultat net 2025 (Safran)"
    assert ui.compose_question("Ventes de LVMH en 2025 ?", "LVMH") == "Ventes de LVMH en 2025 ?"


def test_clarify_options_start_with_companies_found():
    r = {"sources": [{"company": "Safran"}, {"company": "LVMH"}, {"company": "Safran"}]}
    assert ui.clarify_options(r) == ["Safran", "LVMH", "BNP Paribas", "Schneider Electric", "TotalEnergies"]


def test_highlight_for():
    text = "un deux trois quatre cinq six sept huit neuf dix"
    assert ui.highlight_for(text, 0) == "un deux trois quatre cinq six sept huit"
    assert ui.highlight_for(text, 1) == "trois quatre cinq six sept huit neuf dix"
    assert ui.highlight_for("trop court", 0) is None and ui.highlight_for(None, 0) is None


@pytest.mark.parametrize("err, level, phrase", [
    ({"code": "unreachable"}, "error", "python -m src.api"),
    ({"code": "busy", "retry_after": 10}, "warning", "Réessayez dans 10 s"),
    ({"code": "not_ready", "message": "modèles en cours de chargement"}, "warning", "chargement"),
    ({"code": "quota_exceeded", "retry_after": 7200}, "error", "estimation"),
    ({"code": "upstream_rate_limited", "retry_after": 60}, "warning", "limite les requêtes"),
    ({"code": "llm_unavailable"}, "warning", "momentanément indisponible"),
    ({"code": "search_unavailable"}, "error", "moteur de recherche"),
    ({"code": "timeout", "phase": "file"}, "warning", "n'a pas été traitée"),
    ({"code": "timeout", "phase": "calcul"}, "warning", "pendant le traitement"),
    ({"code": "client_timeout"}, "warning", "délai imparti"),
    ({"code": "inconsistent_output", "request_id": "r1"}, "error", "r1"),
    ({"code": "internal_error", "request_id": "r2"}, "error", "r2"),
    ({"code": "bad_response", "http_status": 502}, "error", "HTTP 502"),
])
def test_error_text(err, level, phrase):
    got_level, text = ui.error_text(err)
    assert got_level == level and phrase in text


# ---------- client HTTP ----------

def test_client_against_api_with_fake_rag():
    fake = Fake()
    c = api_client(fake)
    assert c.health()["status"] == "ok"
    r = c.ask("Quel est le montant des ventes de LVMH ?", "v4", include_trace=True)["response"]
    assert r["status"] == "answer" and r["sources"][0]["excerpt"] == "texte de LVMH-2025-00108" and r["trace"]
    assert fake.calls[-1][:2] == ("Quel est le montant des ventes de LVMH ?", "v4")
    assert c.page("lvmh_2025.pdf", 2, "début") == (b"\x89PNG-2", 3) and c.page("lvmh_2025.pdf", 9) is None


def test_client_reports_api_errors():
    def boom():
        raise QuotaExceeded("quota")
    err = api_client(Fake(raise_fn=boom)).ask("Question ?", "v5")["error"]
    assert err["code"] == "quota_exceeded" and err["http_status"] == 429 and err["retry_after"] > 0 and err["request_id"]


@pytest.mark.parametrize("exc, code", [(httpx.ConnectError("refusé"), "unreachable"),
                                       (httpx.ReadTimeout("lent"), "client_timeout")])
def test_client_network_failures(exc, code):
    def handler(request):
        raise exc
    c = mock_client(handler)
    assert c.ask("Question ?", "v5")["error"]["code"] == code
    assert c.health() == {"status": "unreachable"} and c.page("lvmh_2025.pdf", 1) is None


def test_client_non_json_error():
    c = mock_client(lambda request: httpx.Response(502, text="Bad Gateway"))
    assert c.ask("Question ?", "v5")["error"] | {"request_id": "-"} == {
        "code": "bad_response", "message": "", "phase": None, "retry_after": None, "http_status": 502, "request_id": "-"}


# ---------- interface (AppTest) ----------

AppTest = pytest.importorskip("streamlit.testing.v1").AppTest


def run_app(client):
    at = AppTest.from_file(str(ROOT / "ui/app.py"), default_timeout=30)
    at.session_state["client"] = client
    return at.run()


def texts(at) -> str:
    return "\n".join([m.value for m in at.markdown] + [c.value for c in at.caption] + [w.value for w in at.warning] +
                     [e.value for e in at.error])


def ask(at, question="Quel est le montant des ventes de LVMH en 2025 ?"):
    return at.chat_input[0].set_value(question).run()


def test_home_shows_examples_and_api_status():
    at = run_app(api_client())
    assert not at.exception
    assert [at.button(key=f"ex_{k}").label for k in range(6)] == [q for _, q in ui.EXAMPLES]
    assert "API disponible" in texts(at) and "Compteur local : 12 / 500" in texts(at)


def test_example_button_sends_question():
    fake = Fake()
    at = run_app(api_client(fake))
    at.button(key="ex_0").click().run()
    assert fake.calls[0][:2] == (ui.EXAMPLES[0][1], "v5") and "Réponse vérifiée" in texts(at)


def test_answer_with_citations_excerpts_and_collapsed_details():
    at = ask(run_app(api_client()))
    t = texts(at)
    assert not at.exception
    assert "Réponse vérifiée" in t and "Les ventes de LVMH s'élèvent à 80,8 milliards d'euros." in t
    assert '<span class="src">S1</span><span class="co">LVMH</span>' in t and "lvmh_2025.pdf · p. 35-36" in t
    assert "texte de LVMH-2025-00108" in t
    labels = [e.label for e in at.expander]
    assert "Détails techniques" in labels and "Affirmations (1) et extraits justificatifs (1)" in labels
    assert all(not e.proto.expanded for e in at.expander)  # replies par defaut
    assert {m.label: m.value for m in at.metric}["Appels LLM"] == "3"
    assert "Trace non demandée" in t


@pytest.mark.parametrize("status, expected", [
    ("partial", "Ce qui manque"), ("abstain", "Absent des documents"), ("clarify", "Précision nécessaire")])
def test_each_status_has_its_own_display(status, expected):
    at = ask(run_app(api_client(Fake(rag_out(status)))))
    t = texts(at)
    assert expected in t and not at.exception
    if status != "partial":
        assert "Les ventes de LVMH" not in t and "Sources" not in t
    assert bool(at.pills) == (status == "clarify")


def test_clarification_sends_a_complete_question():
    fake = Fake(rag_out("clarify"))
    at = ask(run_app(api_client(fake)), "Quel est le résultat net part du Groupe en 2025 ?")
    assert "De quelle entreprise parlez-vous ?" in texts(at)
    assert at.pills(key="cl_co_1").options[0] == "LVMH"  # societe des extraits proposee en premier
    at.pills(key="cl_co_1").set_value("LVMH").run()
    assert at.text_input(key="cl_q_1_LVMH").value == "Quel est le résultat net part du Groupe en 2025 pour LVMH ?"
    at.text_input(key="cl_q_1_LVMH").set_value("Quel est le résultat net part du Groupe LVMH en 2025 ?").run()
    at.button(key="cl_send_1").click().run()
    assert fake.calls[-1][0] == "Quel est le résultat net part du Groupe LVMH en 2025 ?"
    assert [m["role"] for m in at.session_state["messages"]] == ["user", "assistant", "user", "assistant"]


def test_mode_v4_and_trace_option():
    fake = Fake(rag_out(adaptive=False))
    at = run_app(api_client(fake))
    at.segmented_control(key="mode").set_value("v4").run()
    at = ask(at)
    assert fake.calls[-1][1] == "v4" and "v4 · passage unique" in texts(at) and "sans graphe" in texts(at)
    fake.out = rag_out()
    at.segmented_control(key="mode").set_value("v5").run()
    at.toggle(key="trace").set_value(True).run()
    at = ask(at)
    assert fake.calls[-1][1] == "v5" and "Trace LangGraph" in texts(at)
    assert any("Nœud" in df.value.columns for df in at.dataframe)


def test_quota_error_is_explained():
    def boom():
        raise QuotaExceeded("quota")
    at = ask(run_app(api_client(Fake(raise_fn=boom))))
    assert "Quota journalier atteint" in at.error[0].value and "estimation" in at.error[0].value
    assert not [b for b in at.button if b.key == "retry_1"]  # pas de nouvel essai propose avant minuit


def test_unreachable_api_banner_and_retry():
    calls = []

    def handler(request):
        calls.append(request.url.path)
        raise httpx.ConnectError("refusé")
    at = ask(run_app(mock_client(handler)))
    t = texts(at)
    assert "API injoignable" in t and "python -m src.api" in t
    at.button(key="retry_1").click().run()
    assert calls.count("/sessions") == 2 and "/ask" not in calls


def test_busy_and_timeout_are_retryable():
    answers = iter([httpx.Response(503, json={"request_id": "r", "error": {"code": "busy", "message": "file pleine"}},
                                   headers={"Retry-After": "10"}),
                    httpx.Response(504, json={"request_id": "r", "error": {"code": "timeout", "message": "délai",
                                                                                  "phase": "calcul"}})])

    def handler(request):
        if request.url.path == "/sessions":
            return httpx.Response(201, json={"session_id": "s" * 22, "expires_at": "2026-12-14T20:00:00+00:00"})
        return httpx.Response(200, json=HEALTH_OK) if request.url.path == "/health" else next(answers)
    at = ask(run_app(mock_client(handler)))
    assert "Réessayez dans 10 s" in texts(at)
    at.button(key="retry_1").click().run()
    assert "pendant le traitement" in texts(at)


def test_new_conversation_clears_history():
    at = ask(run_app(api_client()))
    assert len(at.session_state["messages"]) == 2
    next(b for b in at.button if b.label == "Nouvelle conversation").click().run()
    assert at.session_state["messages"] == [] and at.button(key="ex_0")


PNG_1PX = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")


class PdfFake(Fake):
    def page(self, document, page, highlight, zoom):
        self.pages = getattr(self, "pages", []) + [(document, page, highlight)]
        return PNG_1PX, 492


def test_page_viewer_fetches_page_through_api():
    fake = PdfFake()
    fake.excerpts = lambda ids: {i: "Les ventes du groupe LVMH atteignent 80,8 milliards d'euros en 2025." for i in ids}
    at = ask(run_app(api_client(fake)))
    at.button(key="pg_1_S1_35").click().run()
    assert not at.exception
    assert fake.pages[-1] == ("lvmh_2025.pdf", 35, "Les ventes du groupe LVMH atteignent 80,8 milliards")
    assert "page 35 / 492" in texts(at) and at.image


# ---------- contexte conversationnel ----------

class SessionFake(Fake):
    def __init__(self):
        super().__init__()
        self.questions = []

    def answer(self, question, mode):
        self.questions.append(question)
        return super().answer(question, mode)


def test_follow_up_is_interpreted_in_the_session():
    fake = SessionFake()
    at = ask(run_app(api_client(fake)), "Quelle est la marge opérationnelle de Safran en 2025 ?")
    sid = at.session_state["session_id"]
    at = ask(at, "Et pour LVMH ?")
    assert fake.questions[-1] == "Quelle est la marge opérationnelle de LVMH en 2025 ?"
    assert at.session_state["session_id"] == sid
    assert "Interprétée comme" in texts(at) and "reformulée par le modèle" in texts(at)


def test_context_toggle_off_sends_questions_alone():
    fake = SessionFake()
    at = run_app(api_client(fake))
    at.toggle(key="ctx").set_value(False).run()
    at = ask(at, "Et pour LVMH ?")
    assert fake.questions == ["Et pour LVMH ?"] and "session_id" not in at.session_state


def test_new_conversation_deletes_the_session():
    at = ask(run_app(api_client(SessionFake())))
    sid = at.session_state["session_id"]
    next(b for b in at.button if b.label == "Nouvelle conversation").click().run()
    assert "session_id" not in at.session_state
    assert at.session_state["client"].http.get(f"/sessions/{sid}").status_code == 404


def test_interpretation_line():
    assert ui.interpretation(None) == "" and ui.interpretation({"route": "autonome", "question": "q", "changes": []}) == ""
    line = ui.interpretation({"route": "llm", "question": "Pourquoi <b>?", "changes": ["reformulée par le modèle"]})
    assert "Pourquoi &lt;b&gt;?" in line and "reformulée par le modèle" in line


def test_cached_answer_is_marked_and_can_be_recomputed():
    fake = SessionFake()
    at = ask(run_app(api_client(fake)))
    at = ask(at)
    assert len(fake.questions) == 1 and "déjà calculée" in texts(at)
    at.button(key="recompute_3").click().run()
    assert len(fake.questions) == 2 and at.session_state["messages"][-1]["response"]["cache"]["hit"] is False


def test_ui_shows_the_context_client():
    from ui.app import context_client_line

    assert "gpt-oss-20b (groq) · 3 / 100" in context_client_line(
        {"model": "openai/gpt-oss-20b", "provider": "groq", "key_configured": True, "local_counter": {"requests": 3, "limit": 100}})
    assert "clé absente" in context_client_line({"model": "openai/gpt-oss-20b", "key_configured": False})
    assert context_client_line(None) == ""


def test_expired_session_never_resends_follow_up_without_context():
    fake = SessionFake()
    at = ask(run_app(api_client(fake)), "Ventes de Safran en 2025 ?")
    at.session_state["client"].delete_session(at.session_state["session_id"])
    at = ask(at, "Et en 2024 ?")
    assert "Conversation expirée" in texts(at)
    assert fake.questions == ["Ventes de Safran en 2025 ?"]
