"""API HTTP du RAG adaptatif (FastAPI) : POST /ask, GET /health, GET /documents/{document}/pages/{page} et
/sessions (contexte conversationnel). Choix : docs/api_architecture.md, docs/context_engineering.md.

Lancement (un seul processus : modeles et compteur de quota vivent dans le processus) :
    .venv/bin/python -m src.api --host 127.0.0.1 --port 8000

Expose baseline-dev-v5 sans la modifier : mode "v5" = src.graph.answer, mode "v4" = src.rag.answer (memes appels
que eval/rag_eval.py). Les calculs passent un par un dans un thread dedie (MPS, limiteur LLM non protege pour
plusieurs threads) ; au plus API_MAX_WAITING requetes attendent, 503 au-dela.

Delai (API_TIMEOUT_S, 90 s) : compte depuis l'arrivee de la requete, attente dans la file comprise. Expire dans la
file : la question sort de la file sans etre calculee. Expire pendant le calcul, ou client deconnecte : le calcul
va a son terme et garde le creneau jusque-la ; son resultat n'est pas renvoye.

Journal : une ligne JSON par requete, sans le texte des questions ; cles API et question masquees partout.

Sessions (session_id dans /ask, facultatif) : le message est d'abord transforme en question autonome par
src.conversation (Groq for every follow-up) ; le RAG ne recoit que cette question.
Sans session_id, le comportement est celui de la baseline.
"""
from __future__ import annotations

import argparse
import asyncio
import concurrent.futures
import contextvars
import hashlib
import json
import logging
import os
import re
import threading
import time
import uuid
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path as FilePath
from typing import Annotated, Literal

from fastapi import Body, FastAPI, Path, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from starlette.exceptions import HTTPException

BASELINE = "baseline-dev-v5"
TIMEOUT_S = float(os.getenv("API_TIMEOUT_S", "90"))
MAX_WAITING = int(os.getenv("API_MAX_WAITING", "4"))
PRELOAD = os.getenv("API_PRELOAD", "true").lower() in ("1", "true", "yes")
REQUEST_ID = re.compile(r"[A-Za-z0-9._-]{1,64}")
SECRET_ENV = ("GEMINI_API_KEY", "ANTHROPIC_API_KEY", "CONTEXT_API_KEY", "GROQ_API_KEY", "CONTEXT_GEMINI_TEST_API_KEY")
SESSION_ID = r"^[A-Za-z0-9_-]{16,64}$"

log = logging.getLogger("src.api")
request_id_var: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="-")
question_var: contextvars.ContextVar[str] = contextvars.ContextVar("question", default="")


# ---------- schemas ----------

SessionIdPath = Annotated[str, Path(pattern=SESSION_ID)]

class AskRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=1000)] = Field(
        description="Question en français sur les DEU 2025 de BNP Paribas, TotalEnergies, Schneider Electric, LVMH ou Safran.")
    mode: Literal["v5", "v4"] = Field("v5", description="v5 : graphe adaptatif (défaut). v4 : premier passage seul.")
    include_excerpts: bool = Field(False, description="Ajoute le texte de chaque extrait transmis au générateur (sources[].excerpt).")
    include_trace: bool = Field(False, description="Ajoute la trace des décisions du graphe (diagnostic).")
    session_id: Annotated[str, StringConstraints(pattern=SESSION_ID)] | None = Field(
        None, description="Session créée par POST /sessions : le message est interprété dans le contexte de la "
                          "conversation avant le RAG. Sans session : question traitée seule (baseline).")
    use_cache: bool = Field(True, description="Faux : recalcul complet de la réponse, qui remplace l'entrée du cache.")


class Citation(BaseModel):
    label: str = Field(description="Label de l'extrait cité (S1, S2...), présent dans sources.")
    chunk_id: str = Field(description="Identifiant du chunk, identique à celui de sources pour ce label.")


class Claim(BaseModel):
    statement: str
    kind: Literal["extracted", "computed"]
    calculation: str = Field("", description="Calcul effectué (kind = computed), vérifié par le code.")
    sources: list[Citation]


class Source(BaseModel):
    label: str
    chunk_id: str
    company: str
    document: str = Field(description="Fichier PDF du DEU.")
    pages: list[int] = Field(description="Pages physiques du PDF.")
    score: float | None = Field(description="Score du reranker (ou de fusion si l'extrait n'est pas reranké).")
    cited: bool = Field(description="Vrai si au moins une affirmation cite cet extrait.")
    excerpt: str | None = Field(None, description="Texte transmis au générateur (si include_excerpts).")


class Usage(BaseModel):
    llm_calls: int
    input_tokens: int
    output_tokens: int


class Timings(BaseModel):
    queue_ms: float = Field(description="Attente dans la file avant le calcul.")
    retrieval_ms: float
    llm_ms: float
    total_ms: float = Field(description="De l'arrivée de la requête à la réponse.")


class SystemInfo(BaseModel):
    mode: Literal["v5", "v4"]
    baseline: str
    model: str
    prompt: str = Field(description="Empreinte du prompt système du générateur.")


class CacheInfo(BaseModel):
    hit: bool = Field(description="Vrai : réponse déjà calculée pour la même question autonome, le même mode et le "
                                  "même pipeline ; aucun appel LLM.")
    age_s: int | None = Field(None, description="Âge de l'entrée, en secondes (si hit).")


class CacheHealth(BaseModel):
    enabled: bool
    store: str | None = None
    entries: int = 0
    max_entries: int | None = None
    ttl_s: int | None = None
    fingerprint: str | None = Field(None, description="Empreinte courte du pipeline (code, modèles, réglages, index).")
    answers: dict = Field(default_factory=dict, description="Succès, échecs, stockages, refus, évictions, expirations.")
    retrieval: dict | None = None


class TaskUsage(BaseModel):
    calls: int
    input_tokens: int
    output_tokens: int
    ms: float
    attempts: int
    fallback: str | None = Field(None, description="Repli déterministe et sa raison (client absent, erreur, garde-fous).")
    error: str | None = None
    guard: list[str] = Field(description="Violations des garde-fous et ajouts forcés par le code.")


class ContextLLM(BaseModel):
    rewrite: TaskUsage = Field(description="Reformulation conversationnelle (client secondaire).")
    compaction: TaskUsage = Field(description="Compression de l'historique (client secondaire).")


class ContextInfo(BaseModel):
    session_id: str
    turn: int
    question: str = Field(description="Question autonome effectivement envoyée au RAG (vide si clarification).")
    route: Literal["autonome", "llm", "clarification"]
    inherited: dict = Field(description="Ce qui a été repris du contexte : companies, periods.")
    changes: list[str]
    options: list[str] = Field(description="Sociétés proposées quand la route est clarification.")
    compacted: bool = Field(description="Vrai si l'historique a été compressé pendant ce tour.")
    history_tokens: int = Field(description="Taille estimée de la vue d'historique après le tour.")
    llm: ContextLLM


class AskResponse(BaseModel):
    request_id: str
    status: Literal["answer", "partial", "abstain", "clarify"] = Field(description=(
        "answer : réponse vérifiée. partial : partie vérifiée, reason dit ce qui manque. abstain : les extraits ne "
        "suffisent pas, reason dit pourquoi. clarify : reason est la question à poser à l'utilisateur."))
    answer: str = Field(description="Texte de la réponse (vide pour abstain et clarify).")
    reason: str
    claims: list[Claim] = Field(description="Affirmations vérifiées, chacune avec ses citations.")
    sources: list[Source] = Field(description="Extraits transmis au générateur, dans l'ordre des labels.")
    companies: list[str] = Field(description="Sociétés détectées dans la question.")
    warnings: list[str]
    usage: Usage
    timings_ms: Timings
    system: SystemInfo
    trace: dict | None = Field(None, description="Si include_trace : étapes du graphe (steps) et budget (adaptive).")
    context: ContextInfo | None = Field(None, description="Interprétation du message dans la session (si session_id). "
                                                          "usage ne compte que le RAG ; le client secondaire est dans context.llm.")
    cache: CacheInfo | None = Field(None, description="Cache des réponses (absent s'il est désactivé). Sur un succès, "
                                                      "usage est à 0 et timings_ms donne la durée réelle.")


class SessionCreated(BaseModel):
    session_id: str
    expires_at: str


class ErrorDetail(BaseModel):
    code: str
    message: str
    phase: Literal["file", "calcul"] | None = Field(None, description="Pour timeout : où le délai a expiré.")
    details: list[dict] | None = None


class ErrorResponse(BaseModel):
    request_id: str
    error: ErrorDetail


class LocalCounter(BaseModel):
    day: str
    requests: int
    limit: int
    note: str


class LLMState(BaseModel):
    provider: str
    model: str
    key_configured: bool
    local_counter: LocalCounter


class ModelsState(BaseModel):
    state: Literal["loading", "ready", "failed", "lazy"] = Field(description=(
        "loading : chargement en cours. ready : chargés et préchauffés. failed : échec. lazy : préchargement "
        "désactivé (API_PRELOAD=false), chargement à la première question."))
    load_s: float | None = None
    device: str | None = None
    error: str | None = None


class ServerState(BaseModel):
    started_at: str
    uptime_s: float


class QueueState(BaseModel):
    running: int
    waiting: int
    max_waiting: int


class ContextHealth(BaseModel):
    sessions: int
    store: Literal["memory"]
    history_budget_tokens: int
    history_strategy: str
    client: dict = Field(description="Client secondaire : modèle, clé présente, compteur local du jour.")
    tasks: dict = Field(description="Depuis le démarrage, par tâche : appels, erreurs, replis, tokens.")


class HealthResponse(BaseModel):
    status: Literal["ok", "starting", "degraded", "error"] = Field(description=(
        "ok : prêt (HTTP 200). starting : serveur démarré, modèles en chargement. degraded : modèles prêts mais "
        "Elasticsearch injoignable ou clé absente. error : échec du chargement des modèles. HTTP 503 sauf ok."))
    baseline: str
    server: ServerState
    models: ModelsState
    elasticsearch: Literal["ok", "unreachable"]
    llm: LLMState
    queue: QueueState
    context: ContextHealth | None = None
    cache: CacheHealth | None = None


# ---------- documentation OpenAPI ----------

def _err(code: str, message: str, phase: str | None = None) -> dict:
    return {"value": {"request_id": "4f1c2e9a0b7d4c3e8a6b5d2f1e0c9b8a", "error": {"code": code, "message": message} |
                                                                          ({"phase": phase} if phase else {})}}


def _ok(status: str, answer: str, reason: str, claims: list, source: dict) -> dict:
    return {"summary": status, "value": {
        "request_id": "4f1c2e9a0b7d4c3e8a6b5d2f1e0c9b8a", "status": status, "answer": answer, "reason": reason,
        "claims": claims, "sources": [source], "companies": [source["company"]] if status != "clarify" else [],
        "warnings": [], "usage": {"llm_calls": 1, "input_tokens": 5600, "output_tokens": 240},
        "timings_ms": {"queue_ms": 0.4, "retrieval_ms": 2900.0, "llm_ms": 1600.0, "total_ms": 4520.0},
        "system": {"mode": "v5", "baseline": BASELINE, "model": "gemini/gemini-3.5-flash-lite", "prompt": "e6859530d7039bdc"},
        "trace": None}}


_LVMH = {"label": "S1", "chunk_id": "LVMH-2025-00108", "company": "LVMH", "document": "lvmh_2025.pdf", "pages": [35, 36],
         "score": 0.9978, "cited": True, "excerpt": None}
ASK_EXAMPLES = {
    "v5": {"summary": "Question (v5, défaut)", "value": {"question": "Quel est le montant des ventes de LVMH en 2025 ?"}},
    "v4": {"summary": "Mode v4 avec extraits", "value": {
        "question": "Quel est le montant des ventes de LVMH en 2025 ?", "mode": "v4", "include_excerpts": True}},
    "ambigue": {"summary": "Question sans société (clarify possible)", "value": {
        "question": "Quelles Maisons présentent des actifs incorporels proches de leur valeur recouvrable ?"}},
}
STATUS_EXAMPLES = {
    "answer": _ok("answer", "Les ventes de LVMH s'élèvent à 80,8 milliards d'euros au 31 décembre 2025.", "", [{
        "statement": "Les ventes de LVMH s'élèvent à 80,8 milliards d'euros au 31 décembre 2025.", "kind": "extracted",
        "calculation": "", "sources": [{"label": "S1", "chunk_id": "LVMH-2025-00108"}]}], _LVMH),
    "partial": _ok("partial", "Au 1er mars 2026, TotalEnergies s'est engagé à plafonner le prix de l'essence à 1,99 €/l.",
                   "Les extraits ne précisent pas explicitement le prix du SP95.", [{
                       "statement": "En mars 2026, TotalEnergies s'engage à plafonner le prix de l'essence à 1,99 €/l.",
                       "kind": "extracted", "calculation": "",
                       "sources": [{"label": "S1", "chunk_id": "TotalEnergies-2025-02118"}]}],
                   {"label": "S1", "chunk_id": "TotalEnergies-2025-02118", "company": "TotalEnergies",
                    "document": "totalenergies_2025.pdf", "pages": [409], "score": 0.9697, "cited": True, "excerpt": None}),
    "abstain": _ok("abstain", "", "Les extraits ne contiennent pas le prix unitaire d'un moteur LEAP.", [],
                   {"label": "S1", "chunk_id": "Safran-2025-00008", "company": "Safran", "document": "safran_2025.pdf",
                    "pages": [5, 6], "score": 0.5206, "cited": False, "excerpt": None}),
    "clarify": _ok("clarify", "", "La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : "
                   "LVMH. De quelle entreprise parlez-vous ?", [], _LVMH | {"chunk_id": "LVMH-2025-01444", "pages": [358],
                                                                           "score": 0.9998, "cited": False}),
}
ASK_RESPONSES = {
    200: {"description": "Réponse du RAG pour les quatre statuts (une abstention ou une demande de précision n'est pas "
                         "une erreur HTTP).", "content": {"application/json": {"examples": STATUS_EXAMPLES}}},
    422: {"model": ErrorResponse, "description": "Requête invalide ou contexte trop long.", "content": {"application/json": {"examples": {
        "context_budget": _err("context_budget", "historique trop long"),
        "invalid_request": _err("invalid_request", "requête invalide")}}}},
    404: {"model": ErrorResponse, "description": "Session inconnue ou expirée (session_id).", "content": {
        "application/json": {"examples": {"session_not_found": _err("session_not_found", "session inconnue ou expirée")}}}},
    409: {"model": ErrorResponse, "description": "Une question de la même session est déjà en cours.", "content": {
        "application/json": {"examples": {"session_busy": _err("session_busy", "une question de cette session est déjà en cours")}}}},
    429: {"model": ErrorResponse, "description": "Quota atteint. En-tête Retry-After.", "content": {"application/json": {"examples": {
        "context_quota": _err("context_quota", "quota de contextualisation atteint"),
        "quota_exceeded": _err("quota_exceeded", "quota journalier atteint selon le compteur local du service"),
        "upstream_rate_limited": _err("upstream_rate_limited", "Gemini refuse les requêtes (429) après plusieurs essais")}}}},
    500: {"model": ErrorResponse, "description": "Erreur interne ou sortie incohérente (citation absente des extraits).",
          "content": {"application/json": {"examples": {
              "internal_error": _err("internal_error", "erreur interne ; détail dans le journal du service"),
              "inconsistent_output": _err("inconsistent_output", "citation S3 / X-2025-00001 absente des extraits transmis")}}}},
    502: {"model": ErrorResponse, "description": "Reformulation ou résumé invalide.",
          "content": {"application/json": {"examples": {
              "context_invalid": _err("context_invalid", "réponse du contextualiseur refusée")}}}},
    503: {"model": ErrorResponse, "description": "Service occupé, pas prêt, ou dépendance indisponible. En-tête Retry-After.",
          "content": {"application/json": {"examples": {
              "busy": _err("busy", "file d'attente pleine (1 calcul en cours, 4 en attente)"),
              "not_ready": _err("not_ready", "modèles en cours de chargement"),
              "context_unavailable": _err("context_unavailable", "contextualisation indisponible"),
              "llm_unavailable": _err("llm_unavailable", "Gemini indisponible (erreur 503) après plusieurs essais"),
              "search_unavailable": _err("search_unavailable", "Elasticsearch injoignable")}}}},
    504: {"model": ErrorResponse, "description": "Délai dépassé.", "content": {"application/json": {"examples": {
        "file": _err("timeout", "délai de 90 s dépassé dans la file d'attente : question non traitée", "file"),
        "calcul": _err("timeout", "délai de 90 s dépassé pendant le calcul : il se termine sans être renvoyé", "calcul")}}}},
}
DESCRIPTION = """RAG sur les DEU 2025 de cinq sociétés du CAC 40, `baseline-dev-v5` (graphe adaptatif ; mode v4 en option).

* **Statuts** : `answer`, `partial`, `abstain`, `clarify`, tous en HTTP 200. Chaque affirmation cite ses extraits par
  label et identifiant de chunk ; le service vérifie qu'ils correspondent aux extraits renvoyés dans `sources`.
* **Concurrence** : une question calculée à la fois, au plus 4 en attente ; au-delà, 503 `busy`.
* **Délai** : 90 s par défaut, attente dans la file comprise. Expiré dans la file : question non traitée. Expiré
  pendant le calcul : 504, le calcul se termine et garde sa place jusque-là.
* **Quota** : le compteur affiché est celui du service (fichier local) ; le quota réel est géré par Google.
* **Identifiant** : en-tête `X-Request-ID` repris s'il est fourni, sinon généré ; renvoyé dans chaque réponse.
"""


# ---------- erreurs ----------

class ApiError(Exception):
    def __init__(self, status: int, code: str, message: str, retry_after: int | None = None, phase: str | None = None,
                 details: list | None = None):
        super().__init__(message)
        self.status, self.code, self.message = status, code, message
        self.retry_after, self.phase, self.details = retry_after, phase, details


class Busy(Exception):
    pass


def seconds_to_reset(now: datetime | None = None) -> int:
    """Secondes jusqu'a minuit (Pacifique), quand le quota journalier Gemini repart."""
    from .llm import PACIFIC

    now = now or datetime.now(PACIFIC)
    midnight = (now + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    return max(1, int((midnight - now).total_seconds()))


def is_search_error(e: Exception) -> bool:
    try:
        from elastic_transport import TransportError
        from elasticsearch import ApiError as ESApiError
    except ImportError:
        return False
    return isinstance(e, (TransportError, ESApiError))


def map_error(e: Exception) -> ApiError:
    """Exception du RAG -> erreur HTTP. Le detail des erreurs internes reste dans le journal."""
    from .llm import QuotaExceeded, RetryableError

    if isinstance(e, ApiError):
        return e
    if isinstance(e, QuotaExceeded):
        return ApiError(429, "quota_exceeded", "quota journalier atteint selon le compteur local du service "
                        "(estimation ; le quota réel est géré par Google)", retry_after=seconds_to_reset())
    if isinstance(e.__context__, RetryableError):  # src.llm : RuntimeError apres le dernier essai
        code = e.__context__.code
        if code == 429:
            return ApiError(429, "upstream_rate_limited", "Gemini refuse les requêtes (429) après plusieurs essais",
                            retry_after=60)
        return ApiError(503, "llm_unavailable", f"Gemini indisponible (erreur {code}) après plusieurs essais", retry_after=30)
    if is_search_error(e):
        return ApiError(503, "search_unavailable", "Elasticsearch injoignable", retry_after=30)
    log.error("erreur interne", exc_info=e)
    return ApiError(500, "internal_error", "erreur interne ; détail dans le journal du service")


def error_response(e: ApiError) -> JSONResponse:
    err = {"code": e.code, "message": e.message} | ({"phase": e.phase} if e.phase else {}) | \
        ({"details": e.details} if e.details else {})
    return JSONResponse({"request_id": request_id_var.get(), "error": err}, status_code=e.status,
                        headers={"Retry-After": str(e.retry_after)} if e.retry_after else None)


# ---------- conversion de la sortie du RAG ----------

def to_response(out: dict, req: AskRequest, request_id: str, system: dict, excerpts: dict | None,
                queue_ms: float, total_ms: float, context: dict | None = None, cache: dict | None = None) -> AskResponse:
    """Leve ApiError(500, inconsistent_output) si une citation ne correspond pas, label ET chunk, a un extrait."""
    from .rag import DOCUMENTS

    def bad(msg: str) -> ApiError:
        log.error("sortie incohérente : %s", msg)
        return ApiError(500, "inconsistent_output", msg)

    retrieved = out.get("retrieved", [])
    by_label = {s["label"]: s["chunk_id"] for s in retrieved}
    claims, cited = [], set()
    for c in out.get("claims", []):
        refs = []
        for s in c["sources"]:
            if by_label.get(s["label"]) != s["chunk_id"]:
                raise bad(f"citation {s['label']} / {s['chunk_id']} absente des extraits transmis")
            refs.append(Citation(label=s["label"], chunk_id=s["chunk_id"]))
            cited.add(s["label"])
        if not refs:
            raise bad("affirmation sans citation")
        claims.append(Claim(statement=c["statement"], kind=c["kind"], calculation=c.get("calculation") or "", sources=refs))
    if out["status"] in ("answer", "partial") and not claims:
        raise bad(f"statut {out['status']} sans affirmation vérifiée")

    sources = [Source(label=s["label"], chunk_id=s["chunk_id"], company=s["company"],
                      document=DOCUMENTS.get(s["company"], "?"), pages=s["pages"], score=s.get("score"),
                      cited=s["label"] in cited, excerpt=excerpts.get(s["chunk_id"]) if excerpts is not None else None)
               for s in retrieved]
    adaptive = out.get("adaptive")
    tokens, timings = out.get("tokens", {}), out.get("timings_ms", {})
    return AskResponse(
        request_id=request_id, status=out["status"], answer=out.get("answer", ""), reason=out.get("reason", ""),
        claims=claims, sources=sources, companies=out.get("companies", []),
        warnings=out.get("warnings", []) + out.get("errors", []),
        usage=Usage(llm_calls=adaptive["budget"]["llm"] if adaptive else int(bool(out.get("model"))),
                    input_tokens=tokens.get("input", 0), output_tokens=tokens.get("output", 0)),
        timings_ms=Timings(queue_ms=round(queue_ms, 1), retrieval_ms=round(timings.get("retrieval", 0.0), 1),
                           llm_ms=round(timings.get("llm", 0.0), 1), total_ms=round(total_ms, 1)),
        system=SystemInfo(mode=req.mode, baseline=BASELINE, model=out.get("model") or system["model"], prompt=system["prompt"]),
        trace={"steps": out.get("trace", []), "adaptive": adaptive} if req.include_trace else None,
        context=ContextInfo(**context) if context else None, cache=CacheInfo(**cache) if cache else None)


# ---------- pages des PDF ----------

@lru_cache(maxsize=64)
def render_page(path: FilePath, page: int, highlight: str | None = None, zoom: float = 1.5) -> tuple[bytes, int]:
    """Page (numerotee a partir de 1) en PNG et nombre de pages ; highlight : texte surligne s'il est trouve.
    IndexError si la page n'existe pas."""
    import pymupdf

    with pymupdf.open(path) as doc:
        if not 1 <= page <= doc.page_count:
            raise IndexError(page)
        p = doc[page - 1]
        for rect in p.search_for(highlight)[:5] if highlight else []:
            p.add_highlight_annot(rect)
        return p.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), annots=True).tobytes("png"), doc.page_count


# ---------- acces au RAG reel ----------

class Backend:
    """RAG reel (modeles, Elasticsearch, Gemini). Les tests passent un faux avec les memes methodes."""

    def __init__(self):
        self.llm = None
        self.ctx_llm = None
        self.pdf_lock = threading.Lock()  # PyMuPDF n'est pas fait pour plusieurs threads
        from .cache import MemoryStore
        from .config import CACHE_ENABLED, CACHE_TTL_S, RETRIEVAL_CACHE_MAX

        self.retrieval_store = MemoryStore(RETRIEVAL_CACHE_MAX, CACHE_TTL_S) if CACHE_ENABLED else None
        self._fingerprint = None

    def load(self) -> dict:
        """Chargement unique et prechauffage (appele une fois, dans le thread de calcul)."""
        from .config import TABLE_RETRIEVER
        from .embed import encode_query_bgem3
        from .search import _page_tables, _reranker, rerank_scores

        encode_query_bgem3("préchauffage")
        rerank_scores("préchauffage", ["préchauffage du reranker"])
        if TABLE_RETRIEVER:
            _page_tables()
        return {"device": str(_reranker().device)}

    def answer(self, question: str, mode: str) -> dict:
        from .config import GEMINI_MODEL
        from .llm import get_llm

        if self.llm is None:  # une seule instance : le limiteur garde ses compteurs entre les requetes
            self.llm = get_llm("gemini", GEMINI_MODEL)
        retrieve = None
        if self.retrieval_store is not None:  # injection par les points d'entree existants : pipelines inchanges
            from . import search
            from .cache import CachedRetrieve

            retrieve = CachedRetrieve(search.retrieve, self.retrieval_store, self.fingerprint())
        if mode == "v4":
            from .rag import answer

            return answer(question, llm=self.llm, retrieve_fn=retrieve)
        from .graph import Deps, answer

        return answer(question, llm=self.llm, deps=Deps(retrieve=retrieve) if retrieve else None)

    def fingerprint(self) -> str:
        """Empreinte du pipeline : code, modeles, prompt, reglages et index (nombre de documents). Calculee une fois."""
        if self._fingerprint is None:
            from . import config as c
            from .cache import pipeline_fingerprint
            from .search import _client, index_name

            es = _client()
            names = {"bgem3": index_name("bgem3"), "tables": index_name("tables")}
            settings = {k: getattr(c, k) for k in (
                "GEMINI_MODEL", "BGEM3_MODEL", "BGEM3_REVISION", "RERANK_MODEL", "RERANK_REVISION", "RERANK_MAX_LEN",
                "RERANK_ENABLED", "RERANK_DEPTH", "RETRIEVAL_CANDIDATES", "RRF_K", "TABLE_RETRIEVER", "TABLE_QUOTA",
                "RAG_TOP_K", "RAG_MAX_OUTPUT_TOKENS", "RAG_WEAK_RERANK_SCORE", "NUMERIC_CHECK", "RAG_PROMPT",
                "RAG_ADAPTIVE")} | {"system": self.system(), "indexes": {
                    k: {"name": n, "count": es.count(index=n)["count"]} for k, n in names.items()}}
            self._fingerprint = pipeline_fingerprint(settings)
        return self._fingerprint

    def retrieval_cache_state(self) -> dict | None:
        s = self.retrieval_store
        return None if s is None else {"entries": s.count(), "max_entries": s.max_entries} | dict(s.stats)

    def excerpts(self, ids: list[str]) -> dict[str, str]:
        """Texte exact transmis au generateur (champ "chunk", comme eval.rag_eval.fetch_chunks)."""
        from .search import _client, index_name

        resp = _client().mget(index=index_name("bgem3"), ids=list(dict.fromkeys(ids)), source=["chunk"])
        return {d["_id"]: d["_source"]["chunk"] for d in resp["docs"] if d.get("found")}

    def page(self, document: str, page: int, highlight: str | None, zoom: float) -> tuple[bytes, int]:
        """PNG d'une page d'un DEU du corpus. KeyError : document inconnu ou absent ; IndexError : page hors du PDF."""
        from .config import PDF_DIR, REPORTS

        path = PDF_DIR / document
        if document not in {r["file"] for r in REPORTS} or not path.exists():
            raise KeyError(document)
        with self.pdf_lock:
            return render_page(path, page, highlight, zoom)

    def search_ok(self) -> bool:
        from .search import _client

        try:
            return bool(_client().options(request_timeout=2, max_retries=0).ping())
        except Exception:
            return False

    def llm_state(self) -> dict:
        """Sans appel a Gemini : cle presente et compteur local du jour (.cache/llm/usage.jsonl)."""
        from .config import GEMINI_MODEL, GEMINI_RPD
        from .llm import usage_today

        u = usage_today()
        return {"provider": "gemini", "model": GEMINI_MODEL,
                "key_configured": bool(os.environ.get("GEMINI_API_KEY", "").strip()),
                "local_counter": {"day": u["day"], "requests": u["requests_by_model"].get(GEMINI_MODEL, 0),
                                  "limit": GEMINI_RPD, "note": "compteur local de ce poste (estimation) ; le quota "
                                  "réel est géré par Google et peut différer"}}

    def context_llm(self):
        """Client secondaire (CONTEXT_MODEL, cle selon le fournisseur) ; None si la cle est absente ou le modele
        inconnu. Les relances sont alors bloquees."""
        from .config import CONTEXT_MODEL, context_key_env

        if self.ctx_llm is None:
            try:
                if os.environ.get(context_key_env(CONTEXT_MODEL), "").strip():
                    from .llm import get_context_llm

                    self.ctx_llm = get_context_llm(CONTEXT_MODEL)
            except (ValueError, RuntimeError) as e:
                log.warning("client secondaire indisponible : %s", e)
        return self.ctx_llm

    def context_state(self) -> dict:
        from .config import CONTEXT_MODEL, CONTEXT_USAGE_PATH, context_key_env, context_limits, context_provider
        from .llm import RateLimiter

        try:
            provider, key_env = context_provider(CONTEXT_MODEL), context_key_env(CONTEXT_MODEL)
        except ValueError:
            return {"model": CONTEXT_MODEL, "provider": None, "key_configured": False, "local_counter": None}
        rpm, tpm, rpd, tpd = context_limits(CONTEXT_MODEL)
        lim = RateLimiter(rpm, tpm, rpd, CONTEXT_USAGE_PATH, provider=provider, model=CONTEXT_MODEL, tpd=tpd)
        return {"model": CONTEXT_MODEL, "provider": provider, "key_env": key_env,
                "key_configured": bool(os.environ.get(key_env, "").strip()),
                "limits": {"rpm": rpm, "tpm": tpm, "rpd": rpd, "tpd": tpd},
                "local_counter": {"day": lim.day, "requests": lim.today, "limit": rpd, "tokens": lim.tokens_today,
                                  "tokens_limit": tpd, "note": "compteur local de ce poste, pour ce modèle (estimation)"}}

    def system(self) -> dict:
        from . import rag
        from .config import GEMINI_MODEL

        prompt = hashlib.sha256(json.dumps(rag.system_prompt(), ensure_ascii=False).encode()).hexdigest()[:16]
        return {"model": f"gemini/{GEMINI_MODEL}", "prompt": prompt}  # meme empreinte que eval.rag_eval.digest


# ---------- file d'execution ----------

class Runner:
    """Un calcul a la fois, dans un thread dedie ; au plus max_waiting calculs en attente. Un calcul commence n'est
    jamais interrompu : son creneau n'est rendu qu'a sa fin reelle (delai depasse ou client deconnecte compris)."""

    def __init__(self, max_waiting: int):
        self.max_waiting = max_waiting
        self.pool = concurrent.futures.ThreadPoolExecutor(max_workers=1, thread_name_prefix="rag")
        self.lock = threading.Lock()
        self.pending = 0  # soumis et pas termines, en cours compris
        self.running = 0

    def state(self) -> dict:
        with self.lock:
            return {"running": self.running, "waiting": self.pending - self.running, "max_waiting": self.max_waiting}

    def submit(self, fn) -> concurrent.futures.Future:
        """Leve Busy si la file est pleine. fn s'execute avec le contexte courant (request_id du journal)."""
        with self.lock:
            if self.pending > self.max_waiting:
                raise Busy
            self.pending += 1
        ctx = contextvars.copy_context()

        def job():
            with self.lock:
                self.running += 1
            try:
                return ctx.run(fn)
            finally:
                with self.lock:
                    self.running -= 1

        cf = self.pool.submit(job)
        cf.add_done_callback(self._release)
        return cf

    def _release(self, _cf) -> None:
        with self.lock:
            self.pending -= 1


# ---------- journal ----------

class JsonFormatter(logging.Formatter):
    """Une ligne JSON par evenement. Cles API et question en cours masquees, meme dans une trace d'erreur."""

    def format(self, record: logging.LogRecord) -> str:
        d = {"ts": datetime.fromtimestamp(record.created, timezone.utc).isoformat(timespec="milliseconds"),
             "level": record.levelname, "logger": record.name, "request_id": request_id_var.get(), "msg": record.getMessage()}
        d |= getattr(record, "fields", {})
        if record.exc_info:
            d["exc"] = self.formatException(record.exc_info)
        line = json.dumps(d, ensure_ascii=False, default=str)
        for secret in [os.environ.get(k, "").strip() for k in SECRET_ENV] + [question_var.get()]:
            if len(secret) >= 3:
                line = line.replace(secret, "[masqué]").replace(json.dumps(secret, ensure_ascii=False)[1:-1], "[masqué]")
        return line


def setup_logging(level: int = logging.INFO) -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    for name in ("src.api", "llm"):  # "llm" : attentes et nouveaux essais de src/llm.py
        lg = logging.getLogger(name)
        lg.handlers, lg.propagate = [handler], False
        lg.setLevel(level)


# ---------- application ----------

def context_info(sess, res: dict, turn: int) -> dict:
    from .conversation import history_size

    return {"session_id": sess.id, "turn": turn, "question": res["question"], "route": res["route"],
            "inherited": res["inherited"], "changes": res["changes"], "options": res["options"],
            "compacted": res["compacted"], "history_tokens": history_size(sess.conv), "llm": res["llm"]}


def create_app(backend=None, timeout_s: float = TIMEOUT_S, max_waiting: int = MAX_WAITING, preload: bool = PRELOAD,
               sessions=None, answer_cache="config") -> FastAPI:
    """answer_cache : "config" = selon CACHE_ENABLED et CACHE_STORE ; None = desactive ; ou un magasin (tests)."""
    from . import cache as kc
    from . import conversation as cv
    from . import config as cfg
    from .config import CONTEXT_HISTORY_TOKENS
    from .sessions import SessionStore

    backend = backend or Backend()
    if answer_cache == "config":
        answer_cache = (kc.make_store(cfg.CACHE_STORE, cfg.CACHE_PATH, cfg.CACHE_MAX_ENTRIES, cfg.CACHE_TTL_S)
                        if cfg.CACHE_ENABLED else None)
    fingerprint_fn = getattr(backend, "fingerprint", lambda: "sans-empreinte")
    retrieval_state = getattr(backend, "retrieval_cache_state", lambda: None)
    fp_box: dict = {}

    def fingerprint() -> str | None:
        """None si l'empreinte ne peut pas etre calculee (ex. Elasticsearch injoignable) : cache ignore."""
        if "fp" not in fp_box:
            try:
                fp_box["fp"] = fingerprint_fn()
            except Exception as e:
                log.warning("empreinte du pipeline indisponible : cache ignoré", extra={"fields": {"error": type(e).__name__}})
                return None
        return fp_box["fp"]

    sessions = sessions or SessionStore()
    ctx_llm = getattr(backend, "context_llm", lambda: None)  # les faux RAG des tests n'ont pas de client secondaire
    ctx_state = getattr(backend, "context_state", lambda: {"model": "-", "key_configured": False, "local_counter": None})
    ctx_stats = {task: {"calls": 0, "errors": 0, "fallbacks": 0, "input_tokens": 0, "output_tokens": 0}
                 for task in cv.TASKS}
    stats_lock = threading.Lock()

    def count(usage: dict) -> None:
        with stats_lock:
            for task, u in usage.items():
                s = ctx_stats[task]
                s["calls"] += u["calls"]
                s["errors"] += bool(u["error"])
                s["fallbacks"] += bool(u["fallback"]) and u["fallback"] != "client absent"
                s["input_tokens"] += u["input_tokens"]
                s["output_tokens"] += u["output_tokens"]
    runner = Runner(max_waiting)
    models = {"state": "loading" if preload else "lazy", "load_s": None, "device": None, "error": None}
    started = datetime.now(timezone.utc)

    def load_models() -> None:
        t0 = time.perf_counter()
        try:
            info = backend.load()
            models.update(state="ready", load_s=round(time.perf_counter() - t0, 1), **info)
            log.info("modèles chargés", extra={"fields": {"models": dict(models)}})
        except Exception as e:
            models.update(state="failed", error=type(e).__name__)
            log.error("échec du chargement des modèles", exc_info=e)

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        if preload:  # meme thread que les calculs : aucune question ne passe avant la fin du chargement
            runner.pool.submit(load_models)
        yield
        runner.pool.shutdown(wait=False, cancel_futures=True)

    app = FastAPI(title="RAG CAC 40", version="1.0.0", description=DESCRIPTION, lifespan=lifespan)
    app.state.runner, app.state.models, app.state.timeout_s, app.state.sessions = runner, models, timeout_s, sessions
    system: dict = {}

    @app.middleware("http")
    async def request_context(request: Request, call_next):
        rid = request.headers.get("x-request-id", "")
        rid = rid if REQUEST_ID.fullmatch(rid) else uuid.uuid4().hex
        token = request_id_var.set(rid)
        request.state.log = {}
        t0, status = time.perf_counter(), 500
        try:
            response = await call_next(request)
            status = response.status_code
            response.headers["X-Request-ID"] = rid
            return response
        except asyncio.CancelledError:
            status = 499  # client deconnecte
            raise
        finally:
            log.info("requête", extra={"fields": {"method": request.method, "path": request.url.path, "http_status": status,
                                                   "duration_ms": round((time.perf_counter() - t0) * 1000, 1)} | request.state.log})
            request_id_var.reset(token)

    @app.exception_handler(ApiError)
    async def on_api_error(request: Request, e: ApiError):
        request.state.log["error"] = e.code
        return error_response(e)

    @app.exception_handler(RequestValidationError)
    async def on_invalid(request: Request, e: RequestValidationError):
        details = [{"loc": list(x["loc"]), "msg": x["msg"]} for x in e.errors()]  # sans la valeur recue
        return await on_api_error(request, ApiError(422, "invalid_request", "requête invalide", details=details))

    @app.exception_handler(HTTPException)
    async def on_http(request: Request, e: HTTPException):
        return await on_api_error(request, ApiError(e.status_code, "http_error", str(e.detail)))

    def not_ready() -> str | None:
        if models["state"] == "loading":
            return "modèles en cours de chargement"
        if models["state"] == "failed":
            return "échec du chargement des modèles (voir le journal du service)"
        if not backend.llm_state()["key_configured"]:
            return "clé GEMINI_API_KEY absente"
        return None

    @app.post("/ask", response_model=AskResponse, responses=ASK_RESPONSES, tags=["RAG"],
              summary="Interroger le RAG", description="Renvoie le statut, la réponse vérifiée, ses citations et les extraits.")
    async def ask(request: Request, req: Annotated[AskRequest, Body(openapi_examples=ASK_EXAMPLES)]) -> AskResponse:
        t0 = time.perf_counter()
        question_var.set(req.question)
        info = request.state.log
        info |= {"mode": req.mode, "question_chars": len(req.question)}
        if (why := not_ready()) is not None:
            raise ApiError(503, "not_ready", why, retry_after=5)
        system.update(system or backend.system())
        ticket = {"abandoned": False}
        fp = fingerprint() if answer_cache is not None else None
        info["cache_hit"] = False

        def lookup(question: str):
            if fp is None or not req.use_cache:
                return None
            return answer_cache.get(kc.answer_key(req.mode, question, fp))

        def store(question: str, out: dict) -> None:
            """Seules les sorties du pipeline valides (citations coherentes) sont stockees ; jamais une erreur."""
            if fp is None or out.get("status") not in kc.CACHEABLE_STATUSES:
                return
            try:
                all_excerpts = backend.excerpts([s["chunk_id"] for s in out.get("retrieved", [])])
                to_response(out, req, "", system, all_excerpts, 0.0, 0.0)
                answer_cache.set(kc.answer_key(req.mode, question, fp), {"out": out, "excerpts": all_excerpts})
            except Exception:
                answer_cache.stats["skipped"] += 1

        def cached_response(got, queue_ms: float = 0.0, ctx: dict | None = None) -> AskResponse:
            entry, age = got
            excerpts = entry["excerpts"] if req.include_excerpts else None
            resp = to_response(entry["out"], req, request_id_var.get(), system, excerpts, queue_ms,
                               (time.perf_counter() - t0) * 1000, context=ctx, cache={"hit": True, "age_s": int(age)})
            resp.usage = Usage(llm_calls=0, input_tokens=0, output_tokens=0)
            resp.timings_ms.retrieval_ms = resp.timings_ms.llm_ms = 0.0
            info.update(cache_hit=True, cache_age_s=int(age))
            return resp

        if req.session_id is None and (got := lookup(req.question)) is not None:  # avant la file, sans quota
            try:
                resp = cached_response(got)
            except Exception as e:
                raise map_error(e) from None
            info |= {"rag_status": resp.status, "llm_calls": 0, "sources": len(resp.sources), "claims": len(resp.claims)}
            return resp
        sess = None
        if req.session_id:
            sess = sessions.get(req.session_id)
            if sess is None:
                raise ApiError(404, "session_not_found", "session inconnue ou expirée : en créer une avec POST /sessions")
            if not sess.lock.acquire(blocking=False):
                raise ApiError(409, "session_busy", "une question de cette session est déjà en cours", retry_after=5)
            info["session"] = sess.tag

        def work():
            started = time.perf_counter()
            try:
                res, question = None, req.question
                if sess is not None:  # le RAG ne recoit que la question autonome
                    try:
                        llm = ctx_llm() if sess.conv["state"]["turn"] else None
                        res = cv.resolve(sess.conv, req.question, llm=llm)
                    except cv.ContextError as exc:
                        count(exc.usage)
                        status = {"context_quota": 429, "context_invalid": 502,
                                  "context_budget": 422}.get(exc.code, 503)
                        raise ApiError(status, exc.code, "Contexte non résolu. Aucune recherche lancée.") from None
                    if ticket["abandoned"]:
                        raise ApiError(504, "timeout", "Traitement interrompu.")
                    question = res["question"]
                    count(res["llm"])
                got = None
                if res is not None and res["route"] == "clarification":
                    out = cv.clarify_output(res)
                elif (got := lookup(question)) is not None:  # meme question deja calculee (ex. doublon en file)
                    out = got[0]["out"]
                else:
                    out = backend.answer(question, req.mode)
                    store(question, out)
                if got is not None:
                    excerpts = got[0]["excerpts"] if req.include_excerpts else None
                else:
                    excerpts = backend.excerpts([s["chunk_id"] for s in out.get("retrieved", [])]) if req.include_excerpts else None
                ctx = None
                if sess is not None and not ticket["abandoned"]:  # l'etat n'avance que si la reponse est rendue
                    turn = cv.record(sess.conv, req.question, res, out)
                    sessions.touch(sess)
                    ctx = context_info(sess, res, turn["n"])
                if ticket["abandoned"]:
                    log.info("calcul abandonné terminé", extra={"fields": {
                        "rag_status": out.get("status"), "run_ms": round((time.perf_counter() - started) * 1000, 1)}})
                return out, excerpts, (started - t0) * 1000, ctx, got
            finally:
                if sess is not None:
                    sess.lock.release()

        try:
            cf = runner.submit(work)
        except Busy:
            if sess is not None:
                sess.lock.release()
            raise ApiError(503, "busy", f"file d'attente pleine (1 calcul en cours, {runner.max_waiting} en attente)",
                           retry_after=10) from None
        fut = asyncio.wrap_future(cf)
        fut.add_done_callback(lambda f: f.cancelled() or f.exception())  # erreur d'un calcul abandonne : lue ici
        try:
            done, _ = await asyncio.wait({fut}, timeout=max(0.0, t0 + app.state.timeout_s - time.perf_counter()))
        except asyncio.CancelledError:  # client deconnecte : retire de la file s'il n'a pas commence
            ticket["abandoned"] = True
            if cf.cancel() and sess is not None:
                sess.lock.release()
            raise
        if not done:
            ticket["abandoned"] = True
            delay = f"{app.state.timeout_s:g} s"
            if cf.cancel():
                if sess is not None:
                    sess.lock.release()
                raise ApiError(504, "timeout", f"délai de {delay} dépassé dans la file d'attente : question non traitée",
                               phase="file")
            raise ApiError(504, "timeout", f"délai de {delay} dépassé pendant le calcul : il se termine sans être renvoyé",
                           phase="calcul")
        try:
            out, excerpts, queue_ms, ctx, got = fut.result()
            if got is not None:
                resp = cached_response(got, queue_ms, ctx)
            else:
                resp = to_response(out, req, request_id_var.get(), system, excerpts, queue_ms,
                                   (time.perf_counter() - t0) * 1000, context=ctx,
                                   cache={"hit": False} if fp is not None else None)
        except Exception as e:
            raise map_error(e) from None
        info |= {"rag_status": resp.status, "queue_ms": resp.timings_ms.queue_ms, "llm_calls": resp.usage.llm_calls,
                 "input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens,
                 "sources": len(resp.sources), "claims": len(resp.claims)}
        if ctx:  # sans le texte du message ni de la question autonome
            u = ctx["llm"]
            info |= {"turn": ctx["turn"], "route": ctx["route"], "compacted": ctx["compacted"],
                     "history_tokens": ctx["history_tokens"]}
            for task in cv.TASKS:
                info |= {f"ctx_{task}_calls": u[task]["calls"], f"ctx_{task}_input_tokens": u[task]["input_tokens"],
                         f"ctx_{task}_output_tokens": u[task]["output_tokens"], f"ctx_{task}_ms": u[task]["ms"],
                         f"ctx_{task}_fallback": u[task]["fallback"]}
        return resp

    def session_or_404(session_id: str):
        sess = sessions.get(session_id)
        if sess is None:
            raise ApiError(404, "session_not_found", "session inconnue ou expirée")
        return sess

    def iso(ts: float) -> str:
        return datetime.fromtimestamp(ts, timezone.utc).isoformat(timespec="seconds")

    @app.post("/sessions", response_model=SessionCreated, status_code=201, tags=["Sessions"],
              summary="Créer une conversation", description="Session en mémoire, sans persistance ; expire après "
              "une période d'inactivité. L'identifiant est un secret : le transmettre dans session_id de /ask.")
    def create_session() -> SessionCreated:
        s = sessions.create()
        return SessionCreated(session_id=s.id, expires_at=iso(sessions.expires_at(s)))

    @app.get("/sessions/{session_id}", tags=["Sessions"], summary="État d'une conversation",
             responses={404: {"model": ErrorResponse}},
             description="État structuré, tours (message, question autonome, route, statut) et résumé des tours compressés.")
    def get_session(session_id: SessionIdPath) -> dict:
        s = session_or_404(session_id)
        return {"session_id": s.id, "expires_at": iso(sessions.expires_at(s))} | cv.public_view(s.conv)

    @app.delete("/sessions/{session_id}", status_code=204, response_class=Response, tags=["Sessions"],
                summary="Supprimer une conversation", responses={404: {"model": ErrorResponse}})
    def delete_session(session_id: SessionIdPath):
        if not sessions.delete(session_id):
            raise ApiError(404, "session_not_found", "session inconnue ou expirée")
        return Response(status_code=204)

    @app.get("/documents/{document}/pages/{page}", response_class=Response, tags=["Documents"],
             summary="Page d'un DEU en image", responses={
                 200: {"content": {"image/png": {}}, "description": "Image PNG ; en-tête X-Page-Count : nombre de pages."},
                 404: {"model": ErrorResponse, "description": "Document ou page introuvable."},
                 422: {"model": ErrorResponse, "description": "Paramètre invalide."}},
             description="Rend une page du PDF original (pages physiques, à partir de 1), sans appel au RAG. "
                         "`highlight` : texte à surligner s'il est trouvé sur la page (début d'un extrait cité).")
    def document_page(document: str, page: Annotated[int, Path(ge=1)],
                      highlight: Annotated[str | None, Query(max_length=300)] = None,
                      zoom: Annotated[float, Query(ge=0.5, le=3.0)] = 1.5):
        try:
            png, count = backend.page(document, page, highlight or None, zoom)
        except KeyError:
            raise ApiError(404, "document_not_found", f"document inconnu : {document}") from None
        except IndexError:
            raise ApiError(404, "page_not_found", f"page {page} absente de {document}") from None
        return Response(png, media_type="image/png", headers={"X-Page-Count": str(count), "Cache-Control": "private, max-age=3600"})

    def cache_health() -> CacheHealth:
        if answer_cache is None:
            return CacheHealth(enabled=False, retrieval=retrieval_state())
        fp = fp_box.get("fp")  # pas de calcul ici : /health reste rapide
        return CacheHealth(enabled=True, store=answer_cache.kind, entries=answer_cache.count(),
                           max_entries=answer_cache.max_entries, ttl_s=int(answer_cache.ttl_s),
                           fingerprint=fp[:12] if fp else None, answers=dict(answer_cache.stats), retrieval=retrieval_state())

    @app.get("/health", response_model=HealthResponse, responses={503: {"model": HealthResponse}}, tags=["Service"],
             summary="État du service", description="Serveur, modèles, Elasticsearch, clé et compteur local. Aucun appel à Gemini.")
    def health():
        llm, es = backend.llm_state(), "ok" if backend.search_ok() else "unreachable"
        status = {"loading": "starting", "failed": "error"}.get(models["state"]) or \
            ("ok" if es == "ok" and llm["key_configured"] else "degraded")
        h = HealthResponse(status=status, baseline=BASELINE, models=ModelsState(**models), elasticsearch=es, llm=llm,
                           server=ServerState(started_at=started.isoformat(timespec="seconds"),
                                              uptime_s=round((datetime.now(timezone.utc) - started).total_seconds(), 1)),
                           queue=QueueState(**runner.state()),
                           context=ContextHealth(sessions=sessions.count(), store="memory",
                                                 history_budget_tokens=CONTEXT_HISTORY_TOKENS,
                                                 history_strategy="rolling_summary", client=ctx_state(),
                                                 tasks={k: dict(v) for k, v in ctx_stats.items()}),
                           cache=cache_health())
        return JSONResponse(h.model_dump(), status_code=200 if status == "ok" else 503)

    return app


def main() -> None:
    import uvicorn

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    setup_logging()
    uvicorn.run(create_app(), host=args.host, port=args.port, access_log=False)  # instance : un seul processus


if __name__ == "__main__":
    main()
