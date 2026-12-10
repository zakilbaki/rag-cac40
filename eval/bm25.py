"""BM25 en Python pour les benchmarks (meme formule qu'Elasticsearch).

Les tokens viennent de l'analyseur francais du champ `text` de cac40_raw,
appele en lecture seule via _analyze : meme analyse que la pipeline, sans
creer ni modifier d'index.

score(d, q) = somme sur les tokens t de q (doublons compris, comme une clause
`match` ES) de idf(t) * tf * (k1 + 1) / (tf + k1 * (1 - b + b * |d| / avgdl)),
idf(t) = ln(1 + (N - n_t + 0.5) / (n_t + 0.5)).
Ecarts connus avec ES : ES stocke |d| de facon approchee (norms sur 1 octet).
"""

from __future__ import annotations

import math
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np

K1, B = 1.2, 0.75


def analyze_one(es, text: str) -> list[str]:
    if not text.strip():
        return []
    return [t["token"] for t in es.indices.analyze(index="cac40_raw", field="text", text=text)["tokens"]]


def analyze(es, texts: list[str], workers: int = 8) -> list[list[str]]:
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda t: analyze_one(es, t), texts))


class BM25:
    def __init__(self, docs_tokens: list[list[str]], k1: float = K1, b: float = B):
        self.n = len(docs_tokens)
        self.k1, self.b = k1, b
        self.lens = np.array([len(t) for t in docs_tokens], dtype=float)
        self.avg = float(self.lens.mean())
        post: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for i, toks in enumerate(docs_tokens):
            for term, tf in Counter(toks).items():
                post[term].append((i, tf))
        self.post = {t: (np.array([p[0] for p in pl]), np.array([p[1] for p in pl], dtype=float)) for t, pl in post.items()}

    def scores(self, q_tokens: list[str]) -> np.ndarray:
        s = np.zeros(self.n)
        for term in q_tokens:
            if term not in self.post:
                continue
            ids, tf = self.post[term]
            idf = math.log(1 + (self.n - len(ids) + 0.5) / (len(ids) + 0.5))
            s[ids] += idf * tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * self.lens[ids] / self.avg))
        return s

    def top(self, q_tokens: list[str], k: int, mask: np.ndarray | None = None) -> list[int]:
        """Indices des k meilleurs documents de score > 0 ; `mask` restreint aux documents autorises
        (filtre : l'IDF reste celui de tout le corpus, comme un filtre Elasticsearch)."""
        s = self.scores(q_tokens)
        if mask is not None:
            s = np.where(mask, s, 0.0)
        order = np.argsort(-s, kind="stable")[:k]
        return [int(i) for i in order if s[i] > 0]
