"""Paths, model settings, and the annual report corpus manifest."""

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

# Generation providers and credentials. See src/llm.py.
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")  # gemini | claude
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")  # Answer generation
JUDGE_MODEL = os.getenv("JUDGE_MODEL", "gemini-3.1-flash-lite")  # Evaluation judge
# Local Gemini limiter defaults. Daily counters reset at midnight Pacific time.
GEMINI_RPM = int(os.getenv("GEMINI_RPM", "15"))
GEMINI_TPM = int(os.getenv("GEMINI_TPM", "250000"))
GEMINI_RPD = int(os.getenv("GEMINI_RPD", "500"))
GEMINI_LIMITS = {  # Model to (requests/minute, tokens/minute, requests/day).
    GEMINI_MODEL: (GEMINI_RPM, GEMINI_TPM, GEMINI_RPD),
    JUDGE_MODEL: (int(os.getenv("JUDGE_RPM", "15")), int(os.getenv("JUDGE_TPM", "250000")), int(os.getenv("JUDGE_RPD", "500"))),
}
LLM_USAGE_PATH = ROOT / ".cache" / "llm" / "usage.jsonl"  # Untracked local state.

# Optional secondary client for contextual resolution and history compression.
CONTEXT_MODEL = os.getenv("CONTEXT_MODEL", "openai/gpt-oss-20b")
# Model to (provider, requests/minute, tokens/minute, requests/day, tokens/day).
CONTEXT_MODELS = {
    "gemini-3.5-flash-lite": ("gemini", 15, 250000, 500, None),
    "gemma-4-26b-a4b-it": ("gemini", 30, 16000, 14400, None),   # AI Studio, using CONTEXT_API_KEY.
    "gemma-4-31b-it": ("gemini", 30, 16000, 14400, None),
    "openai/gpt-oss-120b": ("groq", 10, 8000, 100, 200000),     # Groq, cle GROQ_API_KEY
    "openai/gpt-oss-20b": ("groq", 10, 8000, 100, 200000),
    "qwen/qwen3.8-27b": ("groq", 10, 8000, 100, 200000),
}
# OpenAI-compatible endpoints and credential environment variables.
OPENAI_COMPAT = {"groq": {"base_url": "https://api.groq.com/openai/v1", "key_env": "GROQ_API_KEY"}}


def context_provider(model: str) -> str:
    if model in CONTEXT_MODELS:
        return CONTEXT_MODELS[model][0]
    if model.startswith(("gemini", "gemma")):
        return "gemini"
    raise ValueError(f"modele inconnu du client secondaire : {model!r} (CONTEXT_MODELS dans src/config.py)")


def context_limits(model: str = CONTEXT_MODEL) -> tuple[int, int, int, int | None]:
    """Return the model-specific local context limits."""
    _, rpm, tpm, rpd, tpd = CONTEXT_MODELS.get(model, CONTEXT_MODELS["gemini-3.5-flash-lite"])
    return rpm, tpm, rpd, tpd


def context_key_env(model: str = CONTEXT_MODEL) -> str:
    """Return the credential environment variable for the context provider."""
    p = context_provider(model)
    return "CONTEXT_API_KEY" if p == "gemini" else OPENAI_COMPAT[p]["key_env"]
CONTEXT_USAGE_PATH = ROOT / ".cache" / "llm" / "usage_context.jsonl"  # Untracked local state.
# Session history modes: sliding_window, rolling_summary, window_state.
CONTEXT_HISTORY_STRATEGY = os.getenv("CONTEXT_HISTORY_STRATEGY", "rolling_summary")
CONTEXT_HISTORY_TOKENS = int(os.getenv("CONTEXT_HISTORY_TOKENS", "16000"))  # Rewriter history budget.
CONTEXT_SUMMARY_TOKENS = int(os.getenv("CONTEXT_SUMMARY_TOKENS", "500"))  # Summary or structured-state budget.
CONTEXT_KEEP_RECENT = int(os.getenv("CONTEXT_KEEP_RECENT", "3"))  # Keep the latest turns intact.
CONTEXT_RAW_MAX_TURNS = int(os.getenv("CONTEXT_RAW_MAX_TURNS", "50"))  # Raw turns retained per session.
CONTEXT_RAW_MAX_CHARS = int(os.getenv("CONTEXT_RAW_MAX_CHARS", "200000"))
SESSION_TTL_S = int(os.getenv("SESSION_TTL_S", "7200"))  # In-memory sessions only.
SESSION_MAX = int(os.getenv("SESSION_MAX", "500"))

# Exact application caches use a fingerprint of the pipeline and index configuration.
CACHE_ENABLED = os.getenv("CACHE_ENABLED", "true").lower() in ("1", "true", "yes")
CACHE_STORE = os.getenv("CACHE_STORE", "memory")  # memory | sqlite
CACHE_PATH = ROOT / ".cache" / "app" / "answers.sqlite"  # Local SQLite cache.
CACHE_TTL_S = int(os.getenv("CACHE_TTL_S", str(7 * 86400)))
CACHE_MAX_ENTRIES = int(os.getenv("CACHE_MAX_ENTRIES", "1000"))
RETRIEVAL_CACHE_MAX = int(os.getenv("RETRIEVAL_CACHE_MAX", "256"))

# Historical cost parameters for the legacy provider.
PRICES = {
    "input": 0.10,
    "output": 0.50,
    "cache_write": 0.125,  # 1.25 times input cost, 5-minute TTL.
    "cache_read": 0.01,  # 0.1 times input cost.
}

# E5 tokens per section for the historical contextual retrieval pipeline.
SECTION_TOKENS = 12_000

ES_URL = os.getenv("ES_URL", "http://localhost:9200")
ES_INDEX_RAW = os.getenv("ES_INDEX_RAW", "cac40_raw")
ES_INDEX_CTX = os.getenv("ES_INDEX_CTX", "cac40_ctx")

EMBED_MODEL = os.getenv("EMBED_MODEL", "intfloat/multilingual-e5-small")
EMBED_DIM = 384

# Document and query embeddings use the same pinned revision, normalization and prefix policy.
ES_INDEX_BGEM3 = os.getenv("ES_INDEX_BGEM3", "cac40_bgem3")
BGEM3_MODEL = "BAAI/bge-m3"
BGEM3_REVISION = "5617a9f61b028005a4858fdac845db406aefb181"
BGEM3_DIM = 1024
BGEM3_VECTORS = ROOT / ".cache" / "robustness" / "bge-m3_raw_8a49f86ba3012bc0.npy"  # Order in data/contexts.jsonl.

# Stable retrieval: BM25 and BGE-M3, then RRF and reranking.
RETRIEVAL_CANDIDATES = int(os.getenv("RETRIEVAL_CANDIDATES", "100"))  # Candidates per BM25 or kNN list.
RRF_K = 60
RERANK_ENABLED = os.getenv("RERANK_ENABLED", "true").lower() in ("1", "true", "yes")
RERANK_DEPTH = int(os.getenv("RERANK_DEPTH", "20"))  # RRF candidates reranked per company.
RERANK_MODEL = "BAAI/bge-reranker-v2-m3"
RERANK_REVISION = "953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e"
RERANK_MAX_LEN = 512
RERANK_BATCH = 32

# Experimental v3 runs disable table candidates and use v1 prompts and numeric checks.
# The standard v4 and adaptive v5 profiles rank table candidates alongside general chunks.
ES_INDEX_TABLES = os.getenv("ES_INDEX_TABLES", "cac40_tables")
TABLE_RETRIEVER = os.getenv("TABLE_RETRIEVER", "true").lower() in ("1", "true", "yes")
TABLE_QUOTA = int(os.getenv("TABLE_QUOTA", "2"))

# Single-pass RAG settings.
RAG_TOP_K = int(os.getenv("RAG_TOP_K", "10"))  # Passages sent to the generator per pass.
RAG_MAX_OUTPUT_TOKENS = int(os.getenv("RAG_MAX_OUTPUT_TOKENS", "2048"))
# Low scores are a warning signal for the adaptive graph.
RAG_WEAK_RERANK_SCORE = float(os.getenv("RAG_WEAK_RERANK_SCORE", "0.2"))
# Numeric checks v2 handle scale conversion, separators and computed percentages.
NUMERIC_CHECK = os.getenv("NUMERIC_CHECK", "v2")
# Use the evaluated v2 generation prompt.
RAG_PROMPT = os.getenv("RAG_PROMPT", "v2")
# Enable conditional second-pass retrieval and generation in v5.
RAG_ADAPTIVE = os.getenv("RAG_ADAPTIVE", "true").lower() in ("1", "true", "yes")

# Leave room for contextual prefixes within the historical 512-token embedding limit.
CHUNK_TOKENS = 400
OVERLAP_TOKENS = 60

# Minimum image area relative to the page for OCR.
OCR_MIN_PAGE_RATIO = 0.30

REPORTS = [
    {"file": "schneider_2025.pdf", "company": "Schneider Electric", "year": 2025},
    {"file": "totalenergies_2025.pdf", "company": "TotalEnergies", "year": 2025},
    {"file": "lvmh_2025.pdf", "company": "LVMH", "year": 2025},
    {"file": "bnpparibas_2025.pdf", "company": "BNP Paribas", "year": 2025},
    {"file": "safran_2025.pdf", "company": "Safran", "year": 2025},
]
