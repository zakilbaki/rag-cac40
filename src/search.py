"""Recherche : BM25, vecteurs e5, fusion RRF, reranking optionnel.

Chaque fonction prend index="raw" (chunks seuls) ou index="ctx"
(contexte + chunk) et renvoie une liste de dicts triee par score.

Usage :
    python -m src.search "Quel est le chiffre d'affaires de Safran ?"
    python -m src.search "..." --mode bm25 --index raw --company Safran
    python -m src.search "..." --rerank
"""

from __future__ import annotations

import argparse
from functools import lru_cache

from . import es as es_mod
from .config import ES_INDEX_CTX, ES_INDEX_RAW
from .embed import encode_query

INDEXES = {"raw": ES_INDEX_RAW, "ctx": ES_INDEX_CTX}
RERANK_MODEL = "BAAI/bge-reranker-base"
SOURCE = ["company", "year", "page", "pages", "has_table", "text", "chunk", "context"]


def index_name(index: str) -> str:
    return INDEXES.get(index, index)


@lru_cache(maxsize=1)
def _client():
    return es_mod.client()


def _filters(company: str | None) -> list[dict]:
    return [{"term": {"company": company}}] if company else []


def _hits(resp: dict) -> list[dict]:
    return [{"id": h["_id"], "score": h["_score"], **h["_source"]} for h in resp["hits"]["hits"]]


def bm25(query: str, index: str = "raw", size: int = 10, company: str | None = None, es=None) -> list[dict]:
    es = es or _client()
    resp = es.search(
        index=index_name(index),
        size=size,
        query={"bool": {"must": [{"match": {"text": query}}], "filter": _filters(company)}},
        source=SOURCE,
    )
    return _hits(resp)


def dense(query: str, index: str = "raw", size: int = 10, company: str | None = None, es=None) -> list[dict]:
    es = es or _client()
    knn = {
        "field": "vector",
        "query_vector": [float(x) for x in encode_query(query)],
        "k": size,
        "num_candidates": max(100, size * 5),
    }
    if company:
        knn["filter"] = _filters(company)
    resp = es.search(index=index_name(index), size=size, knn=knn, source=SOURCE)
    return _hits(resp)


def fuse(rankings: list[list[dict]], k: int = 60) -> list[dict]:
    """Reciprocal Rank Fusion : score = somme de 1 / (k + rang), rang a partir de 1."""
    scores: dict[str, float] = {}
    docs: dict[str, dict] = {}
    for ranking in rankings:
        for rank, hit in enumerate(ranking, start=1):
            scores[hit["id"]] = scores.get(hit["id"], 0.0) + 1.0 / (k + rank)
            docs.setdefault(hit["id"], hit)
    order = sorted(scores, key=lambda i: scores[i], reverse=True)
    return [{**docs[i], "score": scores[i]} for i in order]


def rrf(
    query: str,
    index: str = "raw",
    k: int = 60,
    size: int = 10,
    candidates: int = 50,
    company: str | None = None,
    es=None,
) -> list[dict]:
    es = es or _client()
    lists = [
        bm25(query, index, candidates, company, es),
        dense(query, index, candidates, company, es),
    ]
    return fuse(lists, k)[:size]


@lru_cache(maxsize=1)
def _reranker():
    from sentence_transformers import CrossEncoder

    return CrossEncoder(RERANK_MODEL)


def rerank(query: str, hits: list[dict], size: int = 10, model=None) -> list[dict]:
    """Reclasse les hits (ex. top 50) avec bge-reranker-base et garde les `size` premiers."""
    if not hits:
        return []
    model = model or _reranker()
    scores = model.predict([(query, h["text"]) for h in hits])
    ranked = sorted(zip(hits, scores), key=lambda p: float(p[1]), reverse=True)
    return [{**h, "score": float(s)} for h, s in ranked[:size]]


MODES = {"bm25": bm25, "dense": dense, "rrf": rrf}


def search(
    query: str,
    mode: str = "rrf",
    index: str = "ctx",
    size: int = 10,
    company: str | None = None,
    use_rerank: bool = False,
    es=None,
) -> list[dict]:
    fetch = 50 if use_rerank else size
    hits = MODES[mode](query, index=index, size=fetch, company=company, es=es)
    return rerank(query, hits, size) if use_rerank else hits


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query")
    ap.add_argument("--mode", choices=MODES, default="rrf")
    ap.add_argument("--index", choices=INDEXES, default="ctx")
    ap.add_argument("--company")
    ap.add_argument("--size", type=int, default=10)
    ap.add_argument("--rerank", action="store_true", help="top 50 -> top 10 avec bge-reranker-base")
    args = ap.parse_args()

    hits = search(args.query, args.mode, args.index, args.size, args.company, args.rerank)
    for i, h in enumerate(hits, 1):
        extrait = h["chunk"][:120].replace("\n", " ")
        print(f"{i:2}. {h['score']:.4f}  {h['company']} p{h['page']}  {extrait}")


if __name__ == "__main__":
    main()
