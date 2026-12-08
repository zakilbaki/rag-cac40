"""Client Elasticsearch et mapping des index."""

from __future__ import annotations

from elasticsearch import Elasticsearch

from .config import EMBED_DIM, ES_URL


def client() -> Elasticsearch:
    return Elasticsearch(ES_URL, request_timeout=120, retry_on_timeout=True)


def mapping() -> dict:
    """Un seul mapping pour les deux index (brut et contextuel).

    - text : analyseur francais integre (racines, mots vides, elision)
    - vector : e5-small, 384 dims, cosinus
    - page / pages : le rappel de l'etape 4 se mesure au niveau page
    """
    return {
        "settings": {
            "number_of_shards": 1,
            "number_of_replicas": 0,
        },
        "mappings": {
            "properties": {
                "company": {"type": "keyword"},
                "year": {"type": "integer"},
                "page": {"type": "integer"},
                "pages": {"type": "integer"},
                "has_table": {"type": "boolean"},
                "n_tokens": {"type": "integer"},
                # Texte indexe : chunk brut, ou contexte + chunk a l'etape 2.
                "text": {"type": "text", "analyzer": "french"},
                # Chunk seul, garde tel quel pour l'affichage des sources.
                "chunk": {"type": "text", "index": False},
                "context": {"type": "text", "index": False},
                "vector": {
                    "type": "dense_vector",
                    "dims": EMBED_DIM,
                    "index": True,
                    "similarity": "cosine",
                },
            }
        },
    }


def create_index(es: Elasticsearch, name: str, recreate: bool = False) -> None:
    if es.indices.exists(index=name):
        if not recreate:
            return
        es.indices.delete(index=name)
    es.indices.create(index=name, **mapping())
