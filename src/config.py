"""Chemins, reglages et liste des rapports."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
PDF_DIR = ROOT / "data" / "pdfs"
EXTRACT_DIR = ROOT / "data" / "extracted"
CHUNKS_PATH = ROOT / "data" / "chunks.jsonl"
RESULTS_DIR = ROOT / "results"

ES_URL = os.getenv("ES_URL", "http://localhost:9200")
ES_INDEX_RAW = os.getenv("ES_INDEX_RAW", "cac40_raw")
ES_INDEX_CTX = os.getenv("ES_INDEX_CTX", "cac40_ctx")

EMBED_MODEL = os.getenv("EMBED_MODEL", "intfloat/multilingual-e5-small")
EMBED_DIM = 384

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
