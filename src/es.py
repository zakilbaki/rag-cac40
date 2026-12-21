"""Elasticsearch connection and index mappings."""

from __future__ import annotations

from elasticsearch import Elasticsearch

from .config import EMBED_DIM, ES_URL


def client() -> Elasticsearch:
    return Elasticsearch(ES_URL, request_timeout=120, retry_on_timeout=True)


def mapping(dims: int = EMBED_DIM, index_options: dict | None = None) -> dict:
    """Un seul mapping pour les deux index (brut et contextuel).

    - text : analyseur francais integre (racines, mots vides, elision)
    - vector : e5-small, 384 dims, cosinus (cac40_raw, cac40_ctx) ;
      BGE-M3, 1024 dims, cosinus, HNSW sans quantification (cac40_bgem3)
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
                    "dims": dims,
                    "index": True,
                    "similarity": "cosine",
                    **({"index_options": index_options} if index_options else {}),
                },
            }
        },
    }


def create_index(es: Elasticsearch, name: str, recreate: bool = False, **mapping_kw) -> None:
    if es.indices.exists(index=name):
        if not recreate:
            return
        es.indices.delete(index=name)
    es.indices.create(index=name, **mapping(**mapping_kw))
