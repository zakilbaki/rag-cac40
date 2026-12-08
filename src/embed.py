"""Vecteurs e5 : un seul chargement du modele, prefixes e5 respectes.

multilingual-e5 attend "passage: " devant un document et "query: " devant
une question. Sans ces prefixes la qualite baisse nettement.
"""

from __future__ import annotations

from functools import lru_cache

from .config import EMBED_MODEL


@lru_cache(maxsize=1)
def model():
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(EMBED_MODEL)


def encode_passages(texts: list[str], batch_size: int = 64, progress: bool = False):
    return model().encode(
        [f"passage: {t}" for t in texts],
        batch_size=batch_size,
        normalize_embeddings=True,
        show_progress_bar=progress,
    )


def encode_query(text: str):
    return model().encode(
        f"query: {text}",
        normalize_embeddings=True,
    )
