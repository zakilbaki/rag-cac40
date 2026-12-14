"""Interface Streamlit de l'assistant d'analyse documentaire (DEU 2025 de cinq sociétés du CAC 40).

Parle uniquement à l'API FastAPI (src/api.py) en HTTP : aucun import du RAG. Chaque question est envoyée seule
(l'API ne garde pas de mémoire) ; l'historique n'existe que dans la session du navigateur.

    .venv/bin/python -m src.api            # API sur http://127.0.0.1:8000
    .venv/bin/streamlit run ui/app.py      # interface sur http://localhost:8501

Variables : RAG_API_URL (adresse de l'API), UI_ASK_TIMEOUT_S (120 s, plus que le délai de l'API).
"""
from __future__ import annotations

import os
import re
import uuid

import httpx

API_URL = os.getenv("RAG_API_URL", "http://127.0.0.1:8000")
ASK_TIMEOUT_S = float(os.getenv("UI_ASK_TIMEOUT_S", "120"))
COMPANIES = ["BNP Paribas", "LVMH", "Safran", "Schneider Electric", "TotalEnergies"]
# Questions du jeu de développement (identifiant en commentaire) ; aucune du jeu de test indépendant.
EXAMPLES = [
    ("LVMH · bilan", "Quel est le total des capitaux propres de LVMH fin 2025 ?"),  # lvmh-11
    ("Schneider Electric · activité", "Quel est le chiffre d'affaires total de Schneider Electric en 2025 ?"),  # sch-01
    ("TotalEnergies · actionnaires", "Quel est le solde du dividende de TotalEnergies au titre de 2025 ?"),  # tte-07
    ("Safran · rentabilité", "Quelle est la marge opérationnelle de Safran en 2025 ?"),  # saf-05
    ("Calcul · BNP Paribas", "Quelle est la différence entre la rentabilité des fonds propres tangibles réalisée "
                             "en 2025 et l'objectif fixé pour 2026 ?"),  # u-bnp-14
    ("Question ambiguë · précision", "Quel est le résultat net part du Groupe en 2025 ?"),  # u-lvmh-02
]
MODES = {"v5": "v5 · adaptatif", "v4": "v4 · passage unique"}
STATUS = {  # libellé, couleur, icône
    "answer": ("Réponse vérifiée", "green", ":material/verified:"),
    "partial": ("Réponse partielle", "orange", ":material/rule:"),
    "abstain": ("Absent des documents", "gray", ":material/search_off:"),
    "clarify": ("Précision nécessaire", "blue", ":material/help:"),
}
HEALTH = {
    "ok": ("API disponible", "green"),
    "starting": ("Démarrage : chargement des modèles", "orange"),
    "degraded": ("Service dégradé", "orange"),
    "error": ("Erreur du service", "red"),
    "unreachable": ("API injoignable", "red"),
}
RETRYABLE = {"unreachable", "client_timeout", "busy", "not_ready", "timeout", "llm_unavailable", "search_unavailable",
             "upstream_rate_limited"}


# ---------- client de l'API ----------

class ApiClient:
    """Client HTTP de l'API, sans exception : les erreurs reviennent sous forme de dict.
    http : client httpx injectable (tests : TestClient de l'API avec un faux RAG)."""

    def __init__(self, base_url: str = API_URL, http: httpx.Client | None = None):
        self.base_url = base_url
        self.http = http or httpx.Client(base_url=base_url, timeout=httpx.Timeout(ASK_TIMEOUT_S, connect=3.0))

    def health(self) -> dict:
        try:
            return self.http.get("/health", timeout=5).json()
        except (httpx.HTTPError, ValueError):
            return {"status": "unreachable"}

    def ask(self, question: str, mode: str, include_trace: bool = False) -> dict:
        """{"response": {...}} ou {"error": {"code", "message", "phase", "retry_after", "http_status", "request_id"}}."""
        rid = uuid.uuid4().hex
        body = {"question": question, "mode": mode, "include_excerpts": True, "include_trace": include_trace}
        try:
            r = self.http.post("/ask", json=body, headers={"X-Request-ID": rid})
        except httpx.TimeoutException:
            return {"error": {"code": "client_timeout", "request_id": rid}}
        except httpx.HTTPError:
            return {"error": {"code": "unreachable", "request_id": rid}}
        try:
            data = r.json()
        except ValueError:
            data = None
        if r.status_code == 200 and isinstance(data, dict):
            return {"response": data}
        err = data.get("error", {}) if isinstance(data, dict) else {}
        wait = r.headers.get("retry-after", "")
        return {"error": {"code": err.get("code", "bad_response"), "message": err.get("message", ""),
                          "phase": err.get("phase"), "retry_after": int(wait) if wait.isdigit() else None,
                          "http_status": r.status_code, "request_id": (data or {}).get("request_id", rid)}}

    def page(self, document: str, page: int, highlight: str | None = None) -> tuple[bytes, int] | None:
        """(PNG, nombre de pages) ou None si la page n'est pas disponible."""
        try:
            r = self.http.get(f"/documents/{document}/pages/{page}", params={"highlight": highlight} if highlight else None,
                              timeout=20)
        except httpx.HTTPError:
            return None
        if r.status_code != 200:
            return None
        return r.content, int(r.headers.get("x-page-count", page))


# ---------- mise en forme ----------

def fmt_ms(ms: float) -> str:
    return f"{ms:.0f} ms" if ms < 1000 else f"{ms / 1000:.1f} s".replace(".", ",")


def fmt_int(n: int) -> str:
    return f"{n:,}".replace(",", " ")


def duration(seconds: int) -> str:
    if seconds < 90:
        return f"{seconds} s"
    if seconds < 3600:
        return f"{round(seconds / 60)} min"
    return f"{seconds // 3600} h {round(seconds % 3600 / 60):02d}"


def pages_label(pages: list[int]) -> str:
    if len(pages) > 1 and pages == list(range(pages[0], pages[-1] + 1)):
        return f"p. {pages[0]}-{pages[-1]}"
    return "p. " + ", ".join(map(str, pages))


def md(text: str) -> str:
    """Texte brut affichable en Markdown ($ : formule, * _ # | [ ] : mise en forme)."""
    return re.sub(r"([\\`*_{}\[\]<>#|$~])", r"\\\1", text)


def compose_question(question: str, company: str) -> str:
    """Question complète après une demande de précision : la société est ajoutée, le reste ne change pas."""
    q = question.strip()
    if company.lower() in q.lower():
        return q
    return f"{q.rstrip(' ?')} pour {company} ?" if q.endswith("?") else f"{q} ({company})"


def clarify_options(response: dict) -> list[str]:
    """Sociétés proposées : d'abord celles des extraits trouvés, puis les autres."""
    found = list(dict.fromkeys(s["company"] for s in response.get("sources", []) if s["company"] in COMPANIES))
    return found + [c for c in COMPANIES if c not in found]


def highlight_for(excerpt: str | None, index: int, words: int = 8) -> str | None:
    """Texte à surligner : début de l'extrait sur sa première page, fin de l'extrait sur les suivantes."""
    w = (excerpt or "").split()
    if len(w) < 4:
        return None
    return " ".join(w[:words] if index == 0 else w[-words:])


def error_text(err: dict, api_url: str = API_URL) -> tuple[str, str]:
    """(niveau, message) : niveau "warning" pour un incident passager, "error" sinon."""
    code, wait, rid = err.get("code"), err.get("retry_after"), err.get("request_id", "")
    later = f" Réessayez dans {duration(wait)}." if wait else " Réessayez dans un instant."
    ref = f" Référence : `{rid}`." if rid else ""
    if code == "timeout":
        if err.get("phase") == "file":
            return "warning", "Délai dépassé avant le traitement : la question n'a pas été traitée." + later
        return "warning", "Délai dépassé pendant le traitement : la réponse n'a pas pu être renvoyée." + later
    messages = {
        "unreachable": ("error", f"L'API ne répond pas ({api_url}). Lancez-la avec `python -m src.api`."),
        "client_timeout": ("warning", "Pas de réponse de l'API dans le délai imparti." + later),
        "busy": ("warning", "Le service traite déjà plusieurs questions." + later),
        "not_ready": ("warning", f"Le service n'est pas prêt ({err.get('message') or 'démarrage'})." + later),
        "quota_exceeded": ("error", "Quota journalier atteint selon le compteur local du service (estimation). "
                                    f"Nouvelles questions possibles dans {duration(wait or 0)}."),
        "upstream_rate_limited": ("warning", "Le fournisseur du modèle limite les requêtes." + later),
        "llm_unavailable": ("warning", "Le modèle de langage est momentanément indisponible." + later),
        "search_unavailable": ("error", "Le moteur de recherche documentaire est indisponible." + later),
        "invalid_request": ("error", "Question invalide : elle doit compter de 3 à 1 000 caractères."),
        "inconsistent_output": ("error", "Réponse écartée : une citation ne correspondait pas aux extraits." + ref),
        "internal_error": ("error", "Erreur interne du service." + ref),
    }
    return messages.get(code, ("error", f"Réponse inattendue de l'API (HTTP {err.get('http_status', '?')})." + ref))


def trace_rows(steps: list[dict]) -> list[dict]:
    return [{"Nœud": s.get("noeud", "?"), "Durée": fmt_ms(s.get("ms", 0.0)),
             "Décisions": " · ".join(f"{k} = {v}" for k, v in s.items() if k not in ("noeud", "ms"))} for s in steps]


# ---------- interface ----------

CSS = """<style>
[data-testid="stSidebarHeader"] {padding-bottom: 0;}
[data-testid="stChatMessage"] {padding: 0.75rem 0.25rem;}
.block-container {max-width: 1100px; padding-top: 2.5rem;}
[data-testid="stMetricValue"] {font-size: 1.25rem;}
</style>"""


def main() -> None:
    import streamlit as st

    st.set_page_config(page_title="Analyse documentaire · CAC 40", page_icon=":material/query_stats:", layout="wide")
    st.html(CSS)
    ss = st.session_state
    if "client" not in ss:
        ss.client = ApiClient()
    ss.setdefault("messages", [])
    client: ApiClient = ss.client

    def ask_later(question: str) -> None:
        ss.pending = question

    @st.dialog("Document source", width="large")
    def page_dialog() -> None:
        v = ss.viewer
        s, page = v["source"], v["page"]
        res = client.page(s["document"], page, highlight_for(s.get("excerpt"), s["pages"].index(page))
                          if page in s["pages"] else None)
        count = res[1] if res else page
        st.markdown(f"**{s['company']}** · `{s['document']}` · page {page} / {count}")
        c1, c2, c3 = st.columns([1, 1, 3])
        c1.button("Précédente", icon=":material/chevron_left:", disabled=page <= 1, width="stretch",
                  on_click=lambda: v.update(page=page - 1))
        c2.button("Suivante", icon=":material/chevron_right:", disabled=page >= count, width="stretch",
                  on_click=lambda: v.update(page=page + 1))
        if page not in s["pages"]:
            c3.button(f"Revenir à l'extrait {s['label']}", type="tertiary",
                      on_click=lambda: v.update(page=s["pages"][0]))
        if res:
            st.image(res[0], width="stretch")
            if page in s["pages"]:
                st.caption("Surligné : début de l'extrait cité, quand il est retrouvé tel quel sur la page.")
        else:
            st.warning("Page indisponible : le PDF n'est pas accessible depuis l'API.")

    # ----- barre latérale -----
    with st.sidebar:
        st.markdown("### Analyse documentaire")
        st.caption("Documents d'enregistrement universel 2025 : " + ", ".join(COMPANIES) + ".")
        health = client.health()
        label, color = HEALTH.get(health.get("status"), ("État inconnu", "gray"))
        st.badge(label, icon=":material/circle:", color=color)
        if health.get("status") == "degraded":
            why = [x for x, bad in [("Elasticsearch injoignable", health.get("elasticsearch") != "ok"),
                                    ("clé API absente", not health.get("llm", {}).get("key_configured"))] if bad]
            st.caption(" ; ".join(why))
        if (q := health.get("queue")) and (q["running"] or q["waiting"]):
            st.caption(f"{q['running']} question en cours, {q['waiting']} en attente")
        if counter := health.get("llm", {}).get("local_counter"):
            st.caption(f"Compteur local : {counter['requests']} / {counter['limit']} requêtes aujourd'hui "
                       "(estimation ; le quota réel est géré par Google).")
        st.button("Actualiser l'état", icon=":material/refresh:", type="tertiary")
        st.divider()
        st.segmented_control("Moteur", list(MODES), format_func=MODES.get, default="v5", required=True, key="mode",
                             help="v5 : graphe adaptatif (relance la recherche si la première réponse est incomplète). "
                                  "v4 : un seul passage, plus rapide.")
        st.toggle("Trace LangGraph", key="trace", help="Ajoute la trace des décisions du graphe aux détails techniques.")
        st.divider()
        st.button("Nouvelle conversation", icon=":material/add_comment:", width="stretch",
                  on_click=lambda: ss.messages.clear(), disabled=not ss.messages)
        st.caption("Chaque question est traitée indépendamment : l'assistant ne garde pas de mémoire des échanges.")
        st.caption(f"API : `{client.base_url}`")

    # ----- en-tête -----
    st.markdown("## Assistant d'analyse financière")
    st.caption("Réponses fondées uniquement sur les DEU 2025, avec des citations vérifiées et les pages d'origine.")
    if health.get("status") == "unreachable":
        st.error(f"L'API ne répond pas à l'adresse `{client.base_url}`. Lancez-la avec `python -m src.api`, "
                 "puis actualisez l'état.", icon=":material/cloud_off:")

    if not ss.messages:
        st.markdown("#### Explorer le corpus")
        cols = st.columns(3)
        for k, (tag, question) in enumerate(EXAMPLES):
            with cols[k % 3].container(border=True):
                st.caption(tag)
                st.button(question, key=f"ex_{k}", type="tertiary", on_click=ask_later, args=(question,))

    # ----- historique -----
    for i, m in enumerate(ss.messages):
        if m["role"] == "user":
            with st.chat_message("user", avatar=":material/person:"):
                st.markdown(md(m["content"]))
            continue
        with st.chat_message("assistant", avatar=":material/query_stats:"):
            last = i == len(ss.messages) - 1
            if "error" in m:
                level, text = error_text(m["error"], client.base_url)
                getattr(st, level)(text, icon=":material/error:" if level == "error" else ":material/schedule:")
                if last and m["error"].get("code") in RETRYABLE:
                    st.button("Réessayer", key=f"retry_{i}", icon=":material/replay:", on_click=ask_later,
                              args=(m["question"],))
                continue
            render_response(st, ss, m, i, last, ask_later, page_dialog)

    # ----- nouvelle question -----
    prompt = st.chat_input("Posez une question sur les DEU 2025 des cinq sociétés…", max_chars=1000)
    question = (prompt or ss.pop("pending", None) or "").strip()
    if question:
        mode = ss.get("mode") or "v5"
        ss.messages.append({"role": "user", "content": question, "mode": mode})
        with st.chat_message("user", avatar=":material/person:"):
            st.markdown(md(question))
        with st.chat_message("assistant", avatar=":material/query_stats:"):
            with st.spinner("Recherche dans les documents et vérification des citations…"):
                result = client.ask(question, mode, bool(ss.get("trace")))
        ss.messages.append({"role": "assistant", "question": question, "mode": mode} | result)
        st.rerun()


def render_response(st, ss, m: dict, i: int, last: bool, ask_later, page_dialog) -> None:
    r = m["response"]
    label, color, icon = STATUS[r["status"]]
    st.badge(label, icon=icon, color=color)
    if r["status"] in ("answer", "partial"):
        st.markdown(md(r["answer"]))
    if r["status"] == "partial" and r["reason"]:
        st.warning(f"**Ce qui manque.** {md(r['reason'])}", icon=":material/info:")
    elif r["status"] == "abstain":
        st.markdown(md(r["reason"]))
        st.caption("Les extraits consultés ne permettent pas de répondre. Précisez l'indicateur, la période ou la société.")
    elif r["status"] == "clarify":
        st.markdown(f"**{md(r['reason'])}**")
        if last:
            with st.container(border=True):
                company = st.pills("Préciser la société", clarify_options(r), key=f"cl_co_{i}")
                if company:
                    key = f"cl_q_{i}_{company}"
                    st.text_input("Question complète", value=compose_question(m["question"], company), key=key,
                                  max_chars=1000)
                    st.button("Envoyer la question complète", key=f"cl_send_{i}", type="primary",
                              icon=":material/send:", on_click=lambda: ask_later(ss[key]))

    cited = [s for s in r["sources"] if s["cited"]]
    if r["claims"]:
        st.markdown("**Sources** " + " ".join(
            f":blue-badge[{s['label']} · {s['company']} · {pages_label(s['pages'])}]" for s in cited))
        with st.expander(f"Affirmations ({len(r['claims'])}) et extraits justificatifs ({len(cited)})",
                         icon=":material/format_quote:"):
            for k, c in enumerate(r["claims"], 1):
                refs = " ".join(f"`{x['label']}`" for x in c["sources"])
                st.markdown(f"{k}. {md(c['statement'])} {refs}")
                if c["kind"] == "computed" and c["calculation"]:
                    st.caption(f"Calcul vérifié : {md(c['calculation'])}")
            for s in cited:
                with st.container(border=True):
                    st.markdown(f"**{s['label']}** · {s['company']} · `{s['document']}` · {pages_label(s['pages'])}")
                    if s.get("excerpt"):
                        st.caption(md(s["excerpt"]))
                    cols = st.columns(min(len(s["pages"]), 4) + 2)
                    for j, p in enumerate(s["pages"][:4]):
                        if cols[j].button(f"Page {p}", key=f"pg_{i}_{s['label']}_{p}", icon=":material/description:"):
                            ss.viewer = {"source": s, "page": p}
                            page_dialog()

    t, u, system = r["timings_ms"], r["usage"], r["system"]
    st.caption(f"{MODES[system['mode']]} · {fmt_ms(t['total_ms'])} · "
               f"{len(cited)} source{'s' if len(cited) > 1 else ''} citée{'s' if len(cited) > 1 else ''}")
    with st.expander("Détails techniques", icon=":material/tune:"):
        c = st.columns(4)
        c[0].metric("Durée totale", fmt_ms(t["total_ms"]))
        c[1].metric("Recherche", fmt_ms(t["retrieval_ms"]))
        c[2].metric("Génération", fmt_ms(t["llm_ms"]))
        c[3].metric("Attente", fmt_ms(t["queue_ms"]))
        c = st.columns(4)
        c[0].metric("Appels LLM", u["llm_calls"])
        c[1].metric("Tokens en entrée", fmt_int(u["input_tokens"]))
        c[2].metric("Tokens en sortie", fmt_int(u["output_tokens"]))
        c[3].metric("Moteur", system["mode"])
        st.caption(f"Modèle `{system['model']}` · prompt `{system['prompt']}` · `{system['baseline']}` · "
                   f"requête `{r['request_id']}`")
        st.markdown("**Extraits récupérés et scores**")
        st.dataframe([{"Label": s["label"], "Société": s["company"], "Pages": pages_label(s["pages"]),
                       "Score": s["score"], "Cité": s["cited"]} for s in r["sources"]], hide_index=True,
                     column_config={"Score": st.column_config.NumberColumn(format="%.3f")})
        if r["warnings"]:
            st.markdown("**Avertissements du contrôle**")
            for w in r["warnings"]:
                st.caption(md(w))
        if system["mode"] == "v4":
            st.caption("Mode v4 : un seul passage, sans graphe LangGraph.")
        elif r.get("trace"):
            st.markdown("**Trace LangGraph**")
            st.dataframe(trace_rows(r["trace"]["steps"]), hide_index=True)
            if adaptive := r["trace"].get("adaptive"):
                b = adaptive.get("budget", {})
                st.caption(f"Passages : {adaptive.get('passages')} · appels LLM {b.get('llm')} · recherches "
                           f"{b.get('searches')} · rerankings {b.get('reranks')}")
        elif system["mode"] == "v5":
            st.caption("Trace non demandée : activez « Trace LangGraph » dans la barre latérale.")


if __name__ == "__main__":
    main()
