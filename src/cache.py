"""Caching applicatif (docs/caching.md) : caches exacts, jamais semantiques.

- Reponses (src/api.py) : cle = mode + question autonome normalisee (NFC, espaces) + empreinte du pipeline.
- Recherche : `CachedRetrieve` est injecte dans les pipelines par leurs points d'entree existants
  (graph.Deps.retrieve, rag.answer(retrieve_fn=...)) ; leur code n'est pas modifie.

Un succes rend exactement la valeur stockee (copie). Toute modification du code, d'un modele, d'un reglage ou des
index change l'empreinte : les entrees anterieures ne sont plus jamais lues. Les cles sont des empreintes SHA-256 :
le texte des questions n'est stocke nulle part. Les evaluations (eval/) n'utilisent pas ce module.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import sqlite3
import threading
import time
import unicodedata
from collections import OrderedDict
from pathlib import Path
from typing import Callable

from .config import ROOT

# Code dont depend la sortie du RAG : toute modification invalide le cache.
PIPELINE_FILES = ["src/graph.py", "src/rag.py", "src/search.py", "src/query_transform.py", "src/cues.py",
                  "src/companies.py", "src/numeric.py", "src/embed.py", "src/table_repr.py", "src/llm.py", "src/config.py"]
CACHEABLE_STATUSES = {"answer", "partial", "abstain", "clarify"}


def normalize_question(q: str) -> str:
    """Normalisation minimale : NFC et espaces. Casse et ponctuation gardees (reranker, detection des societes)."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", q)).strip()


def digest(*parts) -> str:
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()


def pipeline_fingerprint(settings: dict, root: Path = ROOT, files: list[str] = PIPELINE_FILES) -> str:
    """Empreinte du code du pipeline (fichiers sources) et des reglages passes (modeles, prompts, index...)."""
    h = hashlib.sha256()
    for f in files:
        p = root / f
        h.update(f.encode() + b"\0" + (p.read_bytes() if p.exists() else b"<absent>") + b"\0")
    h.update(json.dumps(settings, sort_keys=True, default=str).encode())
    return h.hexdigest()


def answer_key(mode: str, question: str, fingerprint: str) -> str:
    return digest("answer", mode, normalize_question(question), fingerprint)


def new_stats() -> dict:
    return {"hits": 0, "misses": 0, "stores": 0, "skipped": 0, "evictions": 0, "expired": 0}


class MemoryStore:
    """TTL + LRU, protege par un verrou. get -> (valeur copiee, age en s) ou None."""

    kind = "memory"

    def __init__(self, max_entries: int = 1000, ttl_s: float = 7 * 86400, clock: Callable[[], float] = time.time):
        self.max_entries, self.ttl_s, self.clock = max_entries, ttl_s, clock
        self.data: OrderedDict[str, tuple[float, object]] = OrderedDict()
        self.lock = threading.Lock()
        self.stats = new_stats()

    def get(self, key: str):
        with self.lock:
            item = self.data.get(key)
            if item is not None and self.clock() - item[0] > self.ttl_s:
                del self.data[key]
                self.stats["expired"] += 1
                item = None
            if item is None:
                self.stats["misses"] += 1
                return None
            self.data.move_to_end(key)
            self.stats["hits"] += 1
            return copy.deepcopy(item[1]), self.clock() - item[0]

    def set(self, key: str, value) -> None:
        with self.lock:
            self.data[key] = (self.clock(), copy.deepcopy(value))
            self.data.move_to_end(key)
            self.stats["stores"] += 1
            while len(self.data) > self.max_entries:
                self.data.popitem(last=False)
                self.stats["evictions"] += 1

    def count(self) -> int:
        with self.lock:
            return len(self.data)


class SqliteStore:
    """Meme interface, persistante (survit aux redemarrages). Valeurs en JSON, cles en SHA-256."""

    kind = "sqlite"

    def __init__(self, path: Path, max_entries: int = 1000, ttl_s: float = 7 * 86400, clock: Callable[[], float] = time.time):
        self.max_entries, self.ttl_s, self.clock = max_entries, ttl_s, clock
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path), check_same_thread=False)
        self.db.execute("CREATE TABLE IF NOT EXISTS cache (key TEXT PRIMARY KEY, stored REAL, used REAL, value TEXT)")
        self.lock = threading.Lock()
        self.stats = new_stats()

    def get(self, key: str):
        with self.lock:
            row = self.db.execute("SELECT stored, value FROM cache WHERE key = ?", (key,)).fetchone()
            if row is not None and self.clock() - row[0] > self.ttl_s:
                self.db.execute("DELETE FROM cache WHERE key = ?", (key,))
                self.db.commit()
                self.stats["expired"] += 1
                row = None
            if row is None:
                self.stats["misses"] += 1
                return None
            self.db.execute("UPDATE cache SET used = ? WHERE key = ?", (self.clock(), key))
            self.db.commit()
            self.stats["hits"] += 1
            return json.loads(row[1]), self.clock() - row[0]

    def set(self, key: str, value) -> None:
        text = json.dumps(value, ensure_ascii=False)  # TypeError si non serialisable : l'appelant ne stocke pas
        with self.lock:
            now = self.clock()
            self.db.execute("INSERT OR REPLACE INTO cache VALUES (?, ?, ?, ?)", (key, now, now, text))
            n = self.db.execute("SELECT COUNT(*) FROM cache").fetchone()[0]
            if n > self.max_entries:
                self.db.execute("DELETE FROM cache WHERE key IN (SELECT key FROM cache ORDER BY used LIMIT ?)",
                                (n - self.max_entries,))
                self.stats["evictions"] += n - self.max_entries
            self.db.commit()
            self.stats["stores"] += 1

    def count(self) -> int:
        with self.lock:
            return self.db.execute("SELECT COUNT(*) FROM cache").fetchone()[0]


def make_store(kind: str, path: Path, max_entries: int, ttl_s: float):
    if kind == "memory":
        return MemoryStore(max_entries, ttl_s)
    if kind == "sqlite":
        return SqliteStore(path, max_entries, ttl_s)
    raise ValueError(f"CACHE_STORE inconnu : {kind} (memory ou sqlite)")


class CachedRetrieve:
    """Enveloppe exacte de search.retrieve : meme signature, resultat copie, durees mises a 0 sur un succes."""

    def __init__(self, retrieve: Callable, store: MemoryStore, fingerprint: str):
        self.retrieve, self.store, self.fingerprint = retrieve, store, fingerprint

    def __call__(self, query: str, *args, **kw) -> dict:
        key = digest("retrieve", query, args, kw, self.fingerprint)
        if (got := self.store.get(key)) is not None:
            r = got[0]
            r["timings_ms"] = {k: 0.0 for k in r.get("timings_ms", {})}
            return r
        r = self.retrieve(query, *args, **kw)
        self.store.set(key, r)
        return copy.deepcopy(r)
