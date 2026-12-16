"""Interface Streamlit de l'assistant d'analyse documentaire (DEU 2025 de cinq sociétés du CAC 40).

Parle uniquement à l'API FastAPI (src/api.py) en HTTP : aucun import du RAG. Avec le contexte conversationnel
(activé par défaut), chaque onglet a sa session côté API : les questions de suite (« Et pour LVMH ? ») y sont
réécrites en questions autonomes avant la recherche. Désactivé : chaque question est envoyée seule.

    .venv/bin/python -m src.api            # API sur http://127.0.0.1:8000
    .venv/bin/streamlit run ui/app.py      # interface sur http://localhost:8501

Variables : RAG_API_URL (adresse de l'API), UI_ASK_TIMEOUT_S (120 s, plus que le délai de l'API).
"""
from __future__ import annotations

import html
import os
import re
import uuid

import httpx

API_URL = os.getenv("RAG_API_URL", "http://127.0.0.1:8000")
ASK_TIMEOUT_S = float(os.getenv("UI_ASK_TIMEOUT_S", "120"))
COMPANIES = ["BNP Paribas", "LVMH", "Safran", "Schneider Electric", "TotalEnergies"]
# Questions du jeu de développement (identifiant en commentaire) ; aucune du jeu de test indépendant.
EXAMPLES = [  # (société · thème, question)
    ("LVMH · Bilan", "Quel est le total des capitaux propres de LVMH fin 2025 ?"),  # lvmh-11
    ("Schneider Electric · Activité", "Quel est le chiffre d'affaires total de Schneider Electric en 2025 ?"),  # sch-01
    ("TotalEnergies · Actionnaires", "Quel est le solde du dividende de TotalEnergies au titre de 2025 ?"),  # tte-07
    ("Safran · Rentabilité", "Quelle est la marge opérationnelle de Safran en 2025 ?"),  # saf-05
    ("BNP Paribas · Calcul", "Quelle est la différence entre la rentabilité des fonds propres tangibles réalisée "
                             "en 2025 et l'objectif fixé pour 2026 ?"),  # u-bnp-14
    ("Société non précisée · Demande de précision", "Quel est le résultat net part du Groupe en 2025 ?"),  # u-lvmh-02
]
MODES = {"v5": "v5 · adaptatif", "v4": "v4 · passage unique"}
STATUS = {  # libellé, classe CSS de la couleur du statut (DESIGN.md)
    "answer": ("Réponse vérifiée", "verified"),
    "partial": ("Réponse partielle", "partial"),
    "abstain": ("Absent des documents", "absent"),
    "clarify": ("Précision nécessaire", "clarify"),
}
HEALTH = {
    "ok": ("API disponible", "verified"),
    "starting": ("Démarrage : chargement des modèles", "partial"),
    "degraded": ("Service dégradé", "partial"),
    "error": ("Erreur du service", "error"),
    "unreachable": ("API injoignable", "error"),
}
RETRYABLE = {"unreachable", "client_timeout", "busy", "not_ready", "timeout", "llm_unavailable", "search_unavailable",
             "upstream_rate_limited", "session_busy"}
ROUTES = {"autonome": "question complète", "llm": "reformulée par le modèle",
          "clarification": "précision demandée par l'assistant"}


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

    def create_session(self) -> str | None:
        """Nouvelle conversation côté API ; None si l'API ne répond pas."""
        try:
            r = self.http.post("/sessions", timeout=5)
            return r.json()["session_id"] if r.status_code == 201 else None
        except (httpx.HTTPError, ValueError, KeyError):
            return None

    def delete_session(self, session_id: str) -> None:
        try:
            self.http.delete(f"/sessions/{session_id}", timeout=5)
        except httpx.HTTPError:
            pass

    def ask(self, question: str, mode: str, include_trace: bool = False, session_id: str | None = None,
            use_cache: bool = True) -> dict:
        """{"response": {...}} ou {"error": {"code", "message", "phase", "retry_after", "http_status", "request_id"}}."""
        rid = uuid.uuid4().hex
        body = {"question": question, "mode": mode, "include_excerpts": True, "include_trace": include_trace}
        if not use_cache:
            body["use_cache"] = False
        if session_id:
            body["session_id"] = session_id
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


def esc(text: str) -> str:
    """Texte brut pour un bloc HTML : espaces fusionnés (une ligne vide ou un « --- » ne devient pas du Markdown)."""
    return html.escape(" ".join(str(text).split()))


def excerpt_text(text: str) -> str:
    """Extrait lisible : marques de gras et lignes de séparation des tableaux Markdown retirées, texte inchangé sinon."""
    text = re.sub(r"\|(?:\s*:?-{3,}:?\s*\|)+", "", text.replace("**", ""))
    return esc(text)


def compose_question(question: str, company: str) -> str:
    """Question complète après une demande de précision : la société est ajoutée, le reste ne change pas."""
    q = question.strip()
    if company.lower() in q.lower():
        return q
    return f"{q.rstrip(' ?')} pour {company} ?" if q.endswith("?") else f"{q} ({company})"


def clarify_options(response: dict) -> list[str]:
    """Sociétés proposées : celles de la conversation si l'assistant hésite entre elles ; sinon d'abord celles des
    extraits trouvés, puis les autres."""
    if options := (response.get("context") or {}).get("options"):
        return [c for c in options if c in COMPANIES]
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
        "context_unavailable": ("error", "Contextualisation indisponible. Aucune recherche lancée."),
        "context_invalid": ("warning", "Reformulation refusée. Précisez votre question."),
        "context_quota": ("warning", "Quota du modèle de contextualisation atteint. Aucune recherche lancée."),
        "context_budget": ("warning", "Historique trop long. Ouvrez une conversation avec une question complète."),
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
        "session_busy": ("warning", "Une question de cette conversation est déjà en cours." + later),
        "session_not_found": ("warning", "Conversation expirée. Renvoyez une question complète dans une nouvelle conversation."),
        "inconsistent_output": ("error", "Réponse écartée : une citation ne correspondait pas aux extraits." + ref),
        "internal_error": ("error", "Erreur interne du service." + ref),
    }
    return messages.get(code, ("error", f"Réponse inattendue de l'API (HTTP {err.get('http_status', '?')})." + ref))


def interpretation(ctx: dict | None) -> str:
    """Ligne « Interprétée comme » quand la question envoyée au RAG diffère du message ; vide sinon."""
    if not ctx or ctx["route"] in ("autonome", "clarification") or not ctx["question"]:
        return ""
    notes = [ROUTES[ctx["route"]]] + [c for c in ctx["changes"] if not c.startswith("reformulée")]
    return (f'<div class="interp"><span class="k">Interprétée comme</span> {esc(ctx["question"])}'
            f'<span class="meta">{esc(" · ".join(notes))}</span></div>')


def context_client_line(c: dict | None) -> str:
    """Client secondaire du contexte, dans la colonne Service : modele, fournisseur, compteur local du jour."""
    if not c or not c.get("model"):
        return ""
    if not c.get("key_configured"):
        return f"Contexte : {c['model']} · clé absente, relances indisponibles."
    n = c.get("local_counter") or {}
    return (f"Contexte : {c['model']} ({c.get('provider')}) · {n.get('requests', 0)} / {n.get('limit', '?')} requêtes "
            "aujourd'hui (compteur local).")


def context_rows(ctx: dict) -> list[dict]:
    """Usage du client secondaire, par tâche."""
    names = {"rewrite": "Reformulation", "compaction": "Compression"}
    return [{"Tâche": names[k], "Appels": u["calls"], "Tokens entrée": u["input_tokens"], "Tokens sortie": u["output_tokens"],
             "Durée (ms)": u["ms"], "Tentatives": u["attempts"], "Garde-fous": " ; ".join(u["guard"])}
            for k, u in ctx["llm"].items()]


def trace_rows(steps: list[dict]) -> list[dict]:
    return [{"Nœud": s.get("noeud", "?"), "Durée": fmt_ms(s.get("ms", 0.0)),
             "Décisions": " · ".join(f"{k} = {v}" for k, v in s.items() if k not in ("noeud", "ms"))} for s in steps]


# ---------- interface ----------

# Direction artistique et valeurs : DESIGN.md (registre annoté : filets fins, une couleur d'action, quatre statuts).
CSS = """<style>
:root {
  --ink: #15191e; --ink-muted: #454d59; --ink-faint: #5f6773; --rule: #e3e6ea; --rule-strong: #cbd1d8;
  --panel: #f6f7f9; --prussian: #1c4a73; --prussian-tint: #eef3f8;
  --verified: #17703f; --partial: #8a5a00; --absent: #525b67; --error: #a32020;
  --mono: "Source Code Pro", SFMono-Regular, Menlo, monospace;
}
.stApp {font-variant-numeric: tabular-nums;}
::selection {background: #d6e2ee;}
.block-container {max-width: 1080px; padding-top: 2rem; padding-bottom: 1rem;}
[data-testid="stBottomBlockContainer"] {max-width: 1080px; margin: 0 auto;}
[data-testid="stSidebarHeader"] {padding-bottom: 0;}
[data-testid="stSidebarUserContent"] {padding-top: 0.5rem;}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {color: var(--ink-faint);}
h1 {letter-spacing: -0.01em;}
[data-testid="stMainBlockContainer"] h2 {text-transform: uppercase; letter-spacing: 0.06em;
                                         color: var(--ink-faint) !important;}
[role="dialog"] h2 {font-size: 1rem; font-weight: 600;}

/* rôles typographiques */
.label {font-size: 0.75rem; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase;
        color: var(--ink-faint); margin: 0.5rem 0 0.25rem;}
.meta {font-size: 0.8125rem; color: var(--ink-faint);}
.verified {color: var(--verified);} .partial {color: var(--partial);} .absent {color: var(--absent);}
.clarify {color: var(--prussian);} .error {color: var(--error);}

/* barre latérale */
.st-key-mode [data-testid="stWidgetLabel"] p {font-size: 0.75rem; font-weight: 600; letter-spacing: 0.06em;
                                             text-transform: uppercase; color: var(--ink-faint);}
.brand {font-size: 1rem; font-weight: 600; line-height: 1.3; color: var(--ink);}
.corpus {list-style: none; padding: 0; margin: 0; font-size: 0.875rem;}
.corpus li {margin: 0; padding: 4px 0; border-bottom: 1px solid var(--rule);}
.corpus li:first-child {border-top: 1px solid var(--rule);}
.health {display: flex; align-items: center; gap: 8px; font-size: 0.875rem; font-weight: 600;}
.dot {width: 8px; height: 8px; border-radius: 50%; background: currentColor; flex: none;}

/* échanges : la question ouvre l'échange, sans bulle ni avatar */
[data-testid="stChatMessageAvatarCustom"], [data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"] {display: none;}
[data-testid="stChatMessage"] {background: transparent; padding: 0; gap: 0;}
[data-testid="stChatMessage"]:has(.question) {border-top: 1px solid var(--rule); padding-top: 1.25rem; margin-top: 0.5rem;}
.question {font-size: 1.0625rem; font-weight: 600; line-height: 1.45; color: var(--ink); max-width: 72ch;}
[data-testid="stChatMessageContent"] p {max-width: 72ch; line-height: 1.6;}

/* ligne de verdict */
.verdict {display: flex; flex-wrap: wrap; align-items: center; gap: 2px 12px; font-size: 0.8125rem;
          color: var(--ink-faint); margin-top: 4px;}
.state {display: inline-flex; align-items: center; gap: 7px; font-size: 0.75rem; font-weight: 600;
        letter-spacing: 0.05em; text-transform: uppercase;}
.sq {width: 8px; height: 8px; background: currentColor; flex: none;}
.note {border: 1px solid #ecd9a6; background: #fbf5e6; border-radius: 4px; padding: 10px 14px; max-width: 72ch;
       line-height: 1.55;}
.note b {color: var(--partial); font-weight: 600;}
.interp {font-size: 0.875rem; color: var(--ink-muted); border-left: 2px solid var(--rule-strong); padding: 2px 0 2px 10px;
  margin: 0 0 8px; max-width: 72ch;}
.interp .k {font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--ink-faint); margin-right: 6px;}
.interp .meta {display: block; font-size: 0.75rem; color: var(--ink-faint);}

/* registre des sources */
[class*="st-key-ledger_"] {gap: 0;}
[class*="st-key-ledger_"] > div > [data-testid="stHorizontalBlock"] {border-bottom: 1px solid var(--rule);
                                                                     padding: 5px 0;}
[class*="st-key-ledger_"] > div:first-child > [data-testid="stHorizontalBlock"] {border-top: 1px solid var(--rule);}
.src {font-family: var(--mono); font-size: 0.75rem; font-weight: 600; color: var(--prussian);}
.row-src {display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 12px; font-size: 0.875rem;}
.row-src .co {font-weight: 600; color: var(--ink);}
.row-src .doc {font-size: 0.8125rem; color: var(--ink-faint);}
[class*="st-key-pg_"] button {min-height: 0; padding: 1px 9px; font-size: 0.8125rem; color: var(--prussian);
                              border-color: var(--rule-strong); background: #fff;}
[class*="st-key-pg_"] button:hover {background: var(--prussian-tint); border-color: var(--prussian);
                                    color: var(--prussian);}

/* affirmations et extraits */
.claims {margin: 0 0 0.25rem; padding-left: 1.4rem;}
.claims li {margin: 0 0 6px; line-height: 1.55; max-width: 72ch;}
.claims .src {margin-left: 6px;}
.claims .meta {display: block; margin-top: 2px;}
.excerpt {border-top: 1px solid var(--rule); padding: 10px 0 2px;}
.excerpt .row-src {font-size: 0.8125rem;}
.excerpt p {font-size: 0.875rem; line-height: 1.55; color: var(--ink-muted); margin: 4px 0 0; max-width: 80ch;}

/* volets repliés */
.ids {display: flex; flex-wrap: wrap; gap: 2px 18px; font-size: 0.8125rem; color: var(--ink-faint);}
.ids span {white-space: nowrap;}
.ids code {font-family: var(--mono); font-size: 0.75rem; color: var(--ink-muted); background: none; padding: 0;}
[data-testid="stExpander"] details {border-color: var(--rule);}
[data-testid="stExpander"] summary p {font-size: 0.875rem;}
[data-testid="stMetricLabel"] p {font-size: 0.75rem; color: var(--ink-faint);}

/* exemples : liste réglée, pas de cartes */
.st-key-examples {gap: 0;}
.st-key-examples > div > [data-testid="stHorizontalBlock"] {border-bottom: 1px solid var(--rule); padding: 7px 8px;}
.st-key-examples > div:first-child > [data-testid="stHorizontalBlock"] {border-top: 1px solid var(--rule);}
.st-key-examples > div > [data-testid="stHorizontalBlock"]:hover {background: var(--panel);}
.st-key-examples button {width: 100%; justify-content: flex-start; text-align: left; color: var(--ink);}
.st-key-examples button p {text-align: left;}
.st-key-examples button:hover {color: var(--prussian);}
.ex-co {display: block; font-size: 0.875rem; font-weight: 600; color: var(--ink); line-height: 1.35;}
.ex-th {display: block; font-size: 0.8125rem; color: var(--ink-faint); line-height: 1.35;}

/* petits écrans : colonnes empilées, sans grand écart */
@media (max-width: 640px) {
  .block-container {padding-top: 1rem;}
  .st-key-examples [data-testid="stHorizontalBlock"], [class*="st-key-ledger_"] [data-testid="stHorizontalBlock"]
    {row-gap: 2px;}
  .ex-co, .ex-th {display: inline; margin-right: 8px;}
  [class*="st-key-pg_"] button {min-height: 40px; padding: 4px 14px;}
}

/* demande de précision */
[class*="st-key-clarify_"] [data-testid="stButtonGroup"] button {border-radius: 3px;}

/* alertes : filet et fond teinté, sans aplat */
[data-testid="stAlertContainer"] {border: 1px solid; padding: 10px 14px;}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) {border-color: #efc4c4; background: #fbeeee;}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) {border-color: #ecd9a6; background: #fbf5e6;}
[data-testid="stAlertContentError"] p, [data-testid="stAlertContentWarning"] p {color: var(--ink);}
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

    def ask_later(question: str, use_cache: bool = True) -> None:
        ss.pending = question
        ss.nocache = not use_cache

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
        st.markdown('<div class="brand">Analyse documentaire</div><div class="meta">DEU 2025 · CAC 40</div>',
                    unsafe_allow_html=True)
        def new_conversation() -> None:
            ss.messages.clear()
            if sid := ss.pop("session_id", None):
                client.delete_session(sid)

        st.button("Nouvelle conversation", icon=":material/add:", width="stretch",
                  on_click=new_conversation, disabled=not ss.messages)
        st.segmented_control("Moteur", list(MODES), format_func=MODES.get, default="v5", required=True, key="mode",
                             help="v5 : graphe adaptatif (relance la recherche si la première réponse est incomplète). "
                                  "v4 : un seul passage, plus rapide.")
        st.toggle("Trace LangGraph", key="trace", help="Ajoute la trace des décisions du graphe aux détails techniques.")
        st.toggle("Contexte conversationnel", value=True, key="ctx",
                  help="Les questions de suite (« Et pour LVMH ? », « Et en 2024 ? ») sont réécrites en questions "
                       "complètes avant la recherche. Les réponses précédentes ne servent jamais de preuve.")
        st.markdown('<div class="label">Corpus</div><ul class="corpus">'
                    + "".join(f"<li>{c}</li>" for c in COMPANIES) + "</ul>", unsafe_allow_html=True)
        st.caption("Documents d'enregistrement universel 2025. "
                   + ("Les questions de suite sont interprétées dans le contexte de la conversation ; chaque réponse "
                      "repart des documents." if ss.get("ctx", True) else
                      "Chaque question est traitée indépendamment : l'assistant ne garde pas de mémoire des échanges."))
        st.markdown('<div class="label">Service</div>', unsafe_allow_html=True)
        health = client.health()
        label, tone = HEALTH.get(health.get("status"), ("État inconnu", "absent"))
        st.markdown(f'<div class="health {tone}"><span class="dot"></span>{label}</div>', unsafe_allow_html=True)
        if health.get("status") == "degraded":
            why = [x for x, bad in [("Elasticsearch injoignable", health.get("elasticsearch") != "ok"),
                                    ("clé API absente", not health.get("llm", {}).get("key_configured"))] if bad]
            st.caption(" ; ".join(why))
        if (q := health.get("queue")) and (q["running"] or q["waiting"]):
            st.caption(f"{q['running']} question en cours, {q['waiting']} en attente")
        if counter := health.get("llm", {}).get("local_counter"):
            st.caption(f"Compteur local : {counter['requests']} / {counter['limit']} requêtes aujourd'hui "
                       "(estimation ; le quota réel est géré par Google).")
        if line := context_client_line((health.get("context") or {}).get("client")):
            st.caption(line)
        st.caption(f"API : `{client.base_url}`")
        st.button("Actualiser l'état", icon=":material/refresh:", type="tertiary")

    # ----- en-tête -----
    st.title("Assistant d'analyse financière", anchor=False)
    st.caption("Réponses fondées uniquement sur les DEU 2025, avec des citations vérifiées et les pages d'origine.")
    if health.get("status") == "unreachable":
        st.error(f"L'API ne répond pas à l'adresse `{client.base_url}`. Lancez-la avec `python -m src.api`, "
                 "puis actualisez l'état.", icon=":material/cloud_off:")

    if not ss.messages:
        st.header("Exemples de questions", anchor=False)
        with st.container(key="examples", gap=None):
            for k, (tag, question) in enumerate(EXAMPLES):
                company, theme = tag.split(" · ")
                c1, c2 = st.columns([0.28, 0.72], vertical_alignment="center", gap="medium")
                c1.markdown(f'<span class="ex-co">{company}</span><span class="ex-th">{theme}</span>',
                            unsafe_allow_html=True)
                c2.button(question, key=f"ex_{k}", type="tertiary", on_click=ask_later, args=(question,), wrap=True)

    # ----- historique -----
    for i, m in enumerate(ss.messages):
        if m["role"] == "user":
            with st.chat_message("user", avatar=":material/person:"):
                st.markdown(f'<div class="question">{esc(m["content"])}</div>', unsafe_allow_html=True)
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
        use_cache = not ss.pop("nocache", False)
        ss.messages.append({"role": "user", "content": question, "mode": mode})
        with st.chat_message("user", avatar=":material/person:"):
            st.markdown(f'<div class="question">{esc(question)}</div>', unsafe_allow_html=True)
        with st.chat_message("assistant", avatar=":material/query_stats:"):
            with st.spinner("Recherche dans les documents et vérification des citations…"):
                sid = None
                if ss.get("ctx", True):
                    sid = ss.get("session_id") or client.create_session()
                    ss.session_id = sid
                if ss.get("ctx", True) and not sid:
                    result = {"error": {"code": "unreachable"}}
                else:
                    result = client.ask(question, mode, bool(ss.get("trace")), session_id=sid, use_cache=use_cache)
                if result.get("error", {}).get("code") == "session_not_found":
                    ss.pop("session_id", None)
        ss.messages.append({"role": "assistant", "question": question, "mode": mode} | result)
        st.rerun()


def source_line(s: dict) -> str:
    return (f'<span class="row-src"><span class="src">{esc(s["label"])}</span><span class="co">{esc(s["company"])}</span>'
            f'<span class="doc">{esc(s["document"])} · {pages_label(s["pages"])}</span></span>')


def render_response(st, ss, m: dict, i: int, last: bool, ask_later, page_dialog) -> None:
    r = m["response"]
    label, tone = STATUS[r["status"]]
    cited = [s for s in r["sources"] if s["cited"]]
    t, u, system = r["timings_ms"], r["usage"], r["system"]
    n = len(cited)
    cache = r.get("cache") or {}
    if line := interpretation(r.get("context")):
        st.markdown(line, unsafe_allow_html=True)
    hit = f' · déjà calculée il y a {duration(max(1, cache["age_s"] or 0))}' if cache.get("hit") else ""
    st.markdown(f'<div class="verdict"><span class="state {tone}"><span class="sq"></span>{label}</span>'
                f'<span>{MODES[system["mode"]]} · {fmt_ms(t["total_ms"])} · '
                f'{n} source{"s" if n > 1 else ""} citée{"s" if n > 1 else ""}{hit}</span></div>', unsafe_allow_html=True)
    if cache.get("hit") and last:  # question autonome : un nouveau calcul ne depend pas de l'etat de la session
        st.button("Recalculer", key=f"recompute_{i}", icon=":material/refresh:", on_click=ask_later,
                  args=((r.get("context") or {}).get("question") or m["question"], False),
                  help="Réponse reprise du cache : relance la recherche et la génération.")
    if r["status"] in ("answer", "partial"):
        st.markdown(md(r["answer"]))
    if r["status"] == "partial" and r["reason"]:
        st.markdown(f'<div class="note"><b>Ce qui manque.</b> {esc(r["reason"])}</div>', unsafe_allow_html=True)
    elif r["status"] == "abstain":
        st.markdown(md(r["reason"]))
        st.caption("Les extraits consultés ne permettent pas de répondre. Précisez l'indicateur, la période ou la société.")
    elif r["status"] == "clarify":
        st.markdown(md(r["reason"]))
        ctx = r.get("context") or {}
        if last and (ctx.get("route") != "clarification" or ctx.get("options")):
            with st.container(border=True, key=f"clarify_{i}"):
                company = st.pills("Préciser la société", clarify_options(r), key=f"cl_co_{i}")
                if company:
                    key = f"cl_q_{i}_{company}"
                    st.text_input("Question complète", value=compose_question(m["question"], company), key=key,
                                  max_chars=1000)
                    st.button("Envoyer la question complète", key=f"cl_send_{i}", type="primary",
                              icon=":material/send:", on_click=lambda: ask_later(ss[key]))

    if r["claims"]:
        st.markdown('<div class="label">Sources</div>', unsafe_allow_html=True)
        with st.container(key=f"ledger_{i}", gap=None):
            for s in cited:
                c1, c2 = st.columns([0.66, 0.34], vertical_alignment="center")
                c1.markdown(source_line(s), unsafe_allow_html=True)
                with c2.container(horizontal=True, horizontal_alignment="right", gap="small"):
                    for p in s["pages"][:4]:
                        if st.button(f"p. {p}", key=f"pg_{i}_{s['label']}_{p}", help=f"Ouvrir la page {p} du PDF"):
                            ss.viewer = {"source": s, "page": p}
                            page_dialog()
        with st.expander(f"Affirmations ({len(r['claims'])}) et extraits justificatifs ({n})"):
            items = []
            for c in r["claims"]:
                refs = "".join(f'<span class="src">{esc(x["label"])}</span>' for x in c["sources"])
                calc = (f'<span class="meta">Calcul vérifié : {esc(c["calculation"])}</span>'
                        if c["kind"] == "computed" and c["calculation"] else "")
                items.append(f"<li>{esc(c['statement'])}{refs}{calc}</li>")
            st.markdown(f'<ol class="claims">{"".join(items)}</ol>', unsafe_allow_html=True)
            for s in cited:
                excerpt = f"<p>{excerpt_text(s['excerpt'])}</p>" if s.get("excerpt") else ""
                st.markdown(f'<div class="excerpt">{source_line(s)}{excerpt}</div>', unsafe_allow_html=True)

    with st.expander("Détails techniques"):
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
        ids = [("Modèle", system["model"]), ("Prompt", system["prompt"]), ("Baseline", system["baseline"]),
               ("Requête", r["request_id"])]
        st.markdown('<div class="ids">' + "".join(f'<span>{k} <code>{esc(v)}</code></span>' for k, v in ids)
                    + "</div>", unsafe_allow_html=True)
        st.markdown('<div class="label">Extraits récupérés et scores</div>', unsafe_allow_html=True)
        st.dataframe([{"Label": s["label"], "Société": s["company"], "Pages": pages_label(s["pages"]),
                       "Score": s["score"], "Cité": s["cited"]} for s in r["sources"]], hide_index=True,
                     column_config={"Score": st.column_config.NumberColumn(format="%.3f")})
        if r["warnings"]:
            st.markdown('<div class="label">Avertissements du contrôle</div>', unsafe_allow_html=True)
            for w in r["warnings"]:
                st.caption(md(w))
        if ctx := r.get("context"):
            st.markdown('<div class="label">Contexte conversationnel</div>', unsafe_allow_html=True)
            st.caption(f"Tour {ctx['turn']} · route : {ROUTES[ctx['route']]} · historique : environ "
                       f"{fmt_int(ctx['history_tokens'])} tokens" + (" · historique compressé" if ctx["compacted"] else ""))
            if ctx["changes"]:
                st.caption(md(" ; ".join(ctx["changes"])))
            st.dataframe(context_rows(ctx), hide_index=True)
        if system["mode"] == "v4":
            st.caption("Mode v4 : un seul passage, sans graphe LangGraph.")
        elif r.get("trace"):
            st.markdown('<div class="label">Trace LangGraph</div>', unsafe_allow_html=True)
            st.dataframe(trace_rows(r["trace"]["steps"]), hide_index=True)
            if adaptive := r["trace"].get("adaptive"):
                b = adaptive.get("budget", {})
                st.caption(f"Passages : {adaptive.get('passages')} · appels LLM {b.get('llm')} · recherches "
                           f"{b.get('searches')} · rerankings {b.get('reranks')}")
        elif system["mode"] == "v5":
            st.caption("Trace non demandée : activez « Trace LangGraph » dans la barre latérale.")


if __name__ == "__main__":
    main()
