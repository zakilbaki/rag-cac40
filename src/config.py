"""Chemins, reglages et liste des rapports."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
PDF_DIR = ROOT / "data" / "pdfs"
EXTRACT_DIR = ROOT / "data" / "extracted"
CHUNKS_PATH = ROOT / "data" / "chunks.jsonl"
CONTEXTS_PATH = ROOT / "data" / "contexts.jsonl"
RESULTS_DIR = ROOT / "results"

ANSWER_MODEL = os.getenv("ANSWER_MODEL", "claude-sonnet-5-5")

# Generation (etape 5) : fournisseur interchangeable, voir src/llm.py.
# Les cles (GEMINI_API_KEY, CONTEXT_API_KEY ; ANTHROPIC_API_KEY pour le fournisseur historique) restent dans .env, lues par src/llm.py seulement.
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")  # gemini | claude
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")  # generation
JUDGE_MODEL = os.getenv("JUDGE_MODEL", "gemini-3.1-flash-lite")  # juge de l'evaluation
# Quotas du Free Tier Gemini, comptes par modele ; le jour se remet a zero a minuit, heure du Pacifique.
# RPD : 500 par modele, valeur affichee dans Google AI Studio pour ce compte (verifiee par l'utilisateur).
GEMINI_RPM = int(os.getenv("GEMINI_RPM", "15"))
GEMINI_TPM = int(os.getenv("GEMINI_TPM", "250000"))
GEMINI_RPD = int(os.getenv("GEMINI_RPD", "500"))
GEMINI_LIMITS = {  # modele -> (requetes/min, tokens/min, requetes/jour)
    GEMINI_MODEL: (GEMINI_RPM, GEMINI_TPM, GEMINI_RPD),
    JUDGE_MODEL: (int(os.getenv("JUDGE_RPM", "15")), int(os.getenv("JUDGE_TPM", "250000")), int(os.getenv("JUDGE_RPD", "500"))),
}
LLM_USAGE_PATH = ROOT / ".cache" / "llm" / "usage.jsonl"  # hors git

# Contexte conversationnel (docs/context_engineering.md) : client secondaire (reformulation, compression, etat),
# journal d'usage propre. Provisoire : gpt-oss-20b via Groq (GROQ_API_KEY) ; alternative : gemini-3.5-flash-lite
# (CONTEXT_API_KEY). Modeles disponibles et limites : CONTEXT_MODELS. Le generateur RAG reste sur Gemini.
CONTEXT_MODEL = os.getenv("CONTEXT_MODEL", "openai/gpt-oss-20b")
# modele -> (fournisseur, requetes/min, tokens/min, requetes/jour, tokens/jour ou None), offres gratuites du projet
CONTEXT_MODELS = {
    "gemini-3.5-flash-lite": ("gemini", 15, 250000, 500, None),
    "gemma-4-26b-a4b-it": ("gemini", 30, 16000, 14400, None),   # AI Studio, cle CONTEXT_API_KEY
    "gemma-4-31b-it": ("gemini", 30, 16000, 14400, None),
    "openai/gpt-oss-120b": ("groq", 10, 8000, 100, 200000),     # Groq, cle GROQ_API_KEY
    "openai/gpt-oss-20b": ("groq", 10, 8000, 100, 200000),
    "qwen/qwen3.8-27b": ("groq", 10, 8000, 100, 200000),
}
# fournisseurs OpenAI-compatibles (POST {base_url}/chat/completions) : en ajouter un = une ligne ici
OPENAI_COMPAT = {"groq": {"base_url": "https://api.groq.com/openai/v1", "key_env": "GROQ_API_KEY"}}


def context_provider(model: str) -> str:
    if model in CONTEXT_MODELS:
        return CONTEXT_MODELS[model][0]
    if model.startswith(("gemini", "gemma")):
        return "gemini"
    raise ValueError(f"modele inconnu du client secondaire : {model!r} (CONTEXT_MODELS dans src/config.py)")


def context_limits(model: str = CONTEXT_MODEL) -> tuple[int, int, int, int | None]:
    """(rpm, tpm, rpd, tpd) du modele, d'apres CONTEXT_MODELS (une seule source : changer de modele change les limites)."""
    _, rpm, tpm, rpd, tpd = CONTEXT_MODELS.get(model, CONTEXT_MODELS["gemini-3.5-flash-lite"])
    return rpm, tpm, rpd, tpd


def context_key_env(model: str = CONTEXT_MODEL) -> str:
    """Variable de .env qui porte la cle du modele : CONTEXT_API_KEY (Gemini, Gemma) ou celle du fournisseur."""
    p = context_provider(model)
    return "CONTEXT_API_KEY" if p == "gemini" else OPENAI_COMPAT[p]["key_env"]
CONTEXT_USAGE_PATH = ROOT / ".cache" / "llm" / "usage_context.jsonl"  # hors git
# Strategie d'historique (src/conversation.py) : sliding_window | rolling_summary | window_state
CONTEXT_HISTORY_STRATEGY = os.getenv("CONTEXT_HISTORY_STRATEGY", "rolling_summary")
CONTEXT_HISTORY_TOKENS = int(os.getenv("CONTEXT_HISTORY_TOKENS", "16000"))  # vue lue par la reformulation
CONTEXT_SUMMARY_TOKENS = int(os.getenv("CONTEXT_SUMMARY_TOKENS", "500"))  # resume ou etat structure ; a fixer par l'experience
CONTEXT_KEEP_RECENT = int(os.getenv("CONTEXT_KEEP_RECENT", "3"))  # derniers tours gardes intacts a la compression
CONTEXT_RAW_MAX_TURNS = int(os.getenv("CONTEXT_RAW_MAX_TURNS", "50"))  # historique brut stocke par session
CONTEXT_RAW_MAX_CHARS = int(os.getenv("CONTEXT_RAW_MAX_CHARS", "200000"))
SESSION_TTL_S = int(os.getenv("SESSION_TTL_S", "7200"))  # sessions en memoire, sans persistance
SESSION_MAX = int(os.getenv("SESSION_MAX", "500"))

# Caching applicatif (docs/caching.md, src/cache.py) : caches exacts des reponses (API) et de la recherche, invalides
# par l'empreinte du pipeline. Jamais utilise par les evaluations.
CACHE_ENABLED = os.getenv("CACHE_ENABLED", "true").lower() in ("1", "true", "yes")
CACHE_STORE = os.getenv("CACHE_STORE", "memory")  # memory | sqlite
CACHE_PATH = ROOT / ".cache" / "app" / "answers.sqlite"  # hors git, si CACHE_STORE=sqlite
CACHE_TTL_S = int(os.getenv("CACHE_TTL_S", str(7 * 86400)))
CACHE_MAX_ENTRIES = int(os.getenv("CACHE_MAX_ENTRIES", "1000"))
RETRIEVAL_CACHE_MAX = int(os.getenv("RETRIEVAL_CACHE_MAX", "256"))

# Tarifs Haiku 5.5, en dollars par million de tokens, pour un prompt
# d'au plus 100 000 tokens. Au-dela, l'entree passe a 0,50 et la sortie a
# 2,50 : c'est la raison principale de garder les sections courtes.
PRICES = {
    "input": 0.10,
    "output": 0.50,
    "cache_write": 0.125,  # 1,25 x l'entree, TTL 5 min
    "cache_read": 0.01,  # 0,1 x l'entree
}

# Taille d'une section, en tokens e5. L'article d'Anthropic passait le
# document entier ; ici la lecture de cache est facturee a chaque requete,
# donc une section de 12 000 tokens (environ 30 pages) suffit a situer un
# passage dans son chapitre pour un sixieme du prix d'une section de 80 000.
SECTION_TOKENS = 12_000

ES_URL = os.getenv("ES_URL", "http://localhost:9200")
ES_INDEX_RAW = os.getenv("ES_INDEX_RAW", "cac40_raw")
ES_INDEX_CTX = os.getenv("ES_INDEX_CTX", "cac40_ctx")

EMBED_MODEL = os.getenv("EMBED_MODEL", "intfloat/multilingual-e5-small")
EMBED_DIM = 384

# Dense BGE-M3 (etape 2 de la pipeline finale). Meme configuration que les
# embeddings documents deja calcules par eval/robustness.py : pas de prefixe,
# normalisation L2, revision figee. La requete DOIT etre encodee pareil.
ES_INDEX_BGEM3 = os.getenv("ES_INDEX_BGEM3", "cac40_bgem3")
BGEM3_MODEL = "BAAI/bge-m3"
BGEM3_REVISION = "5617a9f61b028005a4858fdac845db406aefb181"
BGEM3_DIM = 1024
BGEM3_VECTORS = ROOT / ".cache" / "robustness" / "bge-m3_raw_8a49f86ba3012bc0.npy"  # ordre de data/contexts.jsonl

# Recherche finale (src/search.retrieve) : BM25 + BGE-M3 -> RRF -> reranker, sur cac40_bgem3.
RETRIEVAL_CANDIDATES = int(os.getenv("RETRIEVAL_CANDIDATES", "100"))  # par methode (BM25, kNN)
RRF_K = 60
RERANK_ENABLED = os.getenv("RERANK_ENABLED", "true").lower() in ("1", "true", "yes")
RERANK_DEPTH = int(os.getenv("RERANK_DEPTH", "20"))  # candidats RRF reclasses (par societe si comparaison)
RERANK_MODEL = "BAAI/bge-reranker-v2-m3"
RERANK_REVISION = "953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e"
RERANK_MAX_LEN = 512
RERANK_BATCH = 32

# Baseline de developpement v4 (tag baseline-dev-v4, results/baseline_dev_v4.md) : TABLE_RETRIEVER=true,
# NUMERIC_CHECK=v2, RAG_PROMPT=v2. Reproduire la baseline v3 (full_v3) : TABLE_RETRIEVER=false NUMERIC_CHECK=v1 RAG_PROMPT=v1.
# Table Retriever (Q2, results/rapport_table_retriever.md), actif par defaut depuis v4 : le reranker lit la representation C des chunks avec tableau (src/table_repr.py) et
# TABLE_QUOTA nouveaux candidats de cac40_tables remplacent les derniers des RERANK_DEPTH candidats.
ES_INDEX_TABLES = os.getenv("ES_INDEX_TABLES", "cac40_tables")
TABLE_RETRIEVER = os.getenv("TABLE_RETRIEVER", "true").lower() in ("1", "true", "yes")
TABLE_QUOTA = int(os.getenv("TABLE_QUOTA", "2"))

# RAG standard (src/rag.py)
RAG_TOP_K = int(os.getenv("RAG_TOP_K", "10"))  # chunks transmis au LLM
RAG_MAX_OUTPUT_TOKENS = int(os.getenv("RAG_MAX_OUTPUT_TOKENS", "2048"))
# Signal faible seulement (avertissement), jamais seul critere d'abstention.
RAG_WEAK_RERANK_SCORE = float(os.getenv("RAG_WEAK_RERANK_SCORE", "0.2"))
# Controle des nombres (src/rag.check) : v1 = baseline v3 (full_v3) ; v2 = baseline v4, src/numeric.py (blancs
# multiples dans les nombres, ecriture anglaise, conversions d'echelle, pourcentage d'une fraction calculee).
NUMERIC_CHECK = os.getenv("NUMERIC_CHECK", "v2")
# Prompt du generateur (src/rag.system_prompt) : v1 = baseline v3 (full_v3) ; v2 = baseline v4, consignes contre les
# omissions et abstentions a tort (decoupage de la question, tableaux, explications, conversions en calcul).
RAG_PROMPT = os.getenv("RAG_PROMPT", "v2")
# RAG adaptatif reactif (src/graph.py, LangGraph, docs/rag_adaptatif.md) : active par defaut depuis la baseline v5
# (1er passage = pipeline v4, puis intervention conditionnelle). Revenir a v4 : RAG_ADAPTIVE=false.
RAG_ADAPTIVE = os.getenv("RAG_ADAPTIVE", "true").lower() in ("1", "true", "yes")

# Taille de chunk : 400 tokens au lieu des 600 demandes, parce que
# multilingual-e5-small tronque silencieusement au-dela de 512 tokens
# et qu'il faut laisser la place au contexte ajoute a l'etape 2.
CHUNK_TOKENS = 400
OVERLAP_TOKENS = 60

# Part de la page qu'une image doit couvrir pour declencher l'OCR.
OCR_MIN_PAGE_RATIO = 0.30

REPORTS = [
    {"file": "schneider_2025.pdf", "company": "Schneider Electric", "year": 2025},
    {"file": "totalenergies_2025.pdf", "company": "TotalEnergies", "year": 2025},
    {"file": "lvmh_2025.pdf", "company": "LVMH", "year": 2025},
    {"file": "bnpparibas_2025.pdf", "company": "BNP Paribas", "year": 2025},
    {"file": "safran_2025.pdf", "company": "Safran", "year": 2025},
]
