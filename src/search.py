"""Recherche.

Pipeline finale (`retrieve`), sur l'index cac40_bgem3 (chunks bruts) :
    1. societes detectees dans la question (src/companies.py, sans LLM) ;
    2. BM25 + kNN BGE-M3, top 100 chacun, filtres sur la societe s'il y en a une ;
    3. fusion RRF (k = 60) ;
    4. reranking bge-reranker-v2-m3 du top 20 (desactivable, profondeur reglable).
Option Table Retriever (TABLE_RETRIEVER, desactivee par defaut) : BM25 + kNN sur cac40_tables, fusion RRF ;
les TABLE_QUOTA premiers resultats absents des 20 candidats remplacent les derniers ; le reranker lit la
representation C (src/table_repr.py) des chunks avec tableau. Le texte rendu reste le chunk original.
Question sur plusieurs societes : les etapes 2 a 4 tournent une fois par societe,
puis les listes sont entrelacees (A1, B1, A2, B2...) : aucune societe ne peut
occuper seule le haut du classement. Aucune societe citee : pas de filtre.

Fonctions historiques (`bm25`, `dense`, `rrf`, `search`) : e5-small sur cac40_raw /
cac40_ctx, gardees telles quelles pour reproduire les resultats de l'etape 4.

Usage :
    python -m src.search "Quel est le chiffre d'affaires de Safran ?"
    python -m src.search "Compare la dette de Safran et de Schneider" --no-rerank
    python -m src.search "..." --legacy --mode bm25 --index raw --company Safran
"""

from __future__ import annotations

import argparse
import time
from functools import lru_cache

from . import es as es_mod
from .companies import detect_companies
from .config import (ES_INDEX_BGEM3, ES_INDEX_CTX, ES_INDEX_RAW, ES_INDEX_TABLES, RERANK_BATCH, RERANK_DEPTH,
                     RERANK_ENABLED, RERANK_MAX_LEN, RERANK_MODEL, RERANK_REVISION, RETRIEVAL_CANDIDATES, RRF_K,
                     TABLE_QUOTA, TABLE_RETRIEVER)
from .embed import encode_query

INDEXES = {"raw": ES_INDEX_RAW, "ctx": ES_INDEX_CTX, "bgem3": ES_INDEX_BGEM3, "tables": ES_INDEX_TABLES}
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


def knn(vector, index: str, size: int, company: str | None = None, es=None, num_candidates: int | None = None) -> list[dict]:
    es = es or _client()
    spec = {"field": "vector", "query_vector": [float(x) for x in vector], "k": size,
            "num_candidates": num_candidates or max(100, size * 2)}
    if company:
        spec["filter"] = _filters(company)  # filtre applique pendant la recherche HNSW, pas apres
    return _hits(es.search(index=index_name(index), size=size, knn=spec, source=SOURCE))


def dense(query: str, index: str = "raw", size: int = 10, company: str | None = None, es=None) -> list[dict]:
    """Historique : vecteur e5-small, index cac40_raw / cac40_ctx."""
    return knn(encode_query(query), index, size, company, es, num_candidates=max(100, size * 5))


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


def rrf(query: str, index: str = "raw", k: int = 60, size: int = 10, candidates: int = 50,
        company: str | None = None, es=None) -> list[dict]:
    """Historique : BM25 + e5-small."""
    es = es or _client()
    return fuse([bm25(query, index, candidates, company, es), dense(query, index, candidates, company, es)], k)[:size]


# ---------- reranker ----------

@lru_cache(maxsize=1)
def _reranker():
    import torch
    from sentence_transformers import CrossEncoder

    mps = torch.backends.mps.is_available()
    return CrossEncoder(RERANK_MODEL, revision=RERANK_REVISION, max_length=RERANK_MAX_LEN, device="mps" if mps else "cpu",
                        model_kwargs={"torch_dtype": torch.float16 if mps else torch.float32})


def rerank_scores(query: str, texts: list[str]) -> list[float]:
    """Scores bge-reranker-v2-m3 (meme reglage que l'etude de reranking : fp16 sur MPS, 512 tokens)."""
    if not texts:
        return []
    return [float(s) for s in _reranker().predict([(query, t) for t in texts], batch_size=RERANK_BATCH, show_progress_bar=False)]


def rerank(query: str, hits: list[dict], size: int = 10, scorer=rerank_scores) -> list[dict]:
    """Reclasse les hits par score du reranker et garde les `size` premiers."""
    scores = scorer(query, [h["text"] for h in hits])
    ranked = sorted(zip(hits, scores), key=lambda p: p[1], reverse=True)
    return [{**h, "rrf_score": h["score"], "score": s} for h, s in ranked[:size]]


# ---------- Table Retriever (option) ----------

@lru_cache(maxsize=1)
def _page_tables():
    from .table_index import load_tables

    return load_tables()


def table_text(hit: dict) -> str:
    """Texte lu par le reranker : representation C pour un chunk avec tableau, chunk original sinon."""
    if not hit.get("has_table"):
        return hit["text"]
    from .table_index import page_tables
    from .table_repr import represent

    chunk = {"id": hit["id"], "company": hit["company"], "pages": hit.get("pages") or [hit["page"]], "text": hit["text"]}
    return represent(chunk, page_tables(chunk, _page_tables()))["C"]


def with_tables(general: list[dict], tables: list[dict], depth: int, quota: int) -> list[dict]:
    """Les depth - n premiers candidats generaux + les n (au plus quota) premiers resultats de cac40_tables absents
    des depth premiers generaux. Un resultat de cac40_tables garde le chunk original comme texte."""
    top = {h["id"] for h in general[:depth]}
    new = [{**h, "text": h.get("chunk") or h["text"]} for h in tables if h["id"] not in top][:quota]
    return general[:depth - len(new)] + new


# ---------- pipeline finale ----------

def interleave(lists: list[list[dict]], size: int) -> list[dict]:
    """A1, B1, C1, A2, B2... sans doublon, jusqu'a `size` resultats."""
    out, seen = [], set()
    for rank in range(max((len(x) for x in lists), default=0)):
        for lst in lists:
            if rank < len(lst) and lst[rank]["id"] not in seen:
                out.append(lst[rank])
                seen.add(lst[rank]["id"])
    return out[:size]


def retrieve(query: str, size: int = 10, companies: list[str] | None = None, use_rerank: bool = RERANK_ENABLED,
             depth: int = RERANK_DEPTH, candidates: int = RETRIEVAL_CANDIDATES, use_filter: bool = True,
             query_vector=None, scorer=rerank_scores, es=None, use_tables: bool = TABLE_RETRIEVER,
             quota: int = TABLE_QUOTA) -> dict:
    """Recherche finale. Renvoie {"hits", "companies", "timings_ms"}.

    companies : None = detection automatique dans la question ; [] = aucun filtre.
    use_filter=False : detection ignoree, recherche sur tout le corpus (pour comparer).
    query_vector : vecteur BGE-M3 deja calcule (sinon encode ici, meme configuration que les documents).
    use_tables : option Table Retriever (quota de candidats de cac40_tables, representation C pour le reranker).
    """
    from .embed import encode_query_bgem3

    es = es or _client()
    t = {}
    t0 = time.perf_counter()
    found = detect_companies(query) if companies is None else list(companies)
    groups = (found or [None]) if use_filter else [None]
    t["detect"] = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    vec = encode_query_bgem3(query) if query_vector is None else query_vector
    t["encode"] = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    keep = max(depth, size) if use_rerank else size
    fused = [fuse([bm25(query, "bgem3", candidates, c, es), knn(vec, "bgem3", candidates, c, es)], RRF_K)[:keep]
             for c in groups]
    if use_tables and use_rerank:
        tabs = [fuse([bm25(query, "tables", candidates, c, es), knn(vec, "tables", candidates, c, es)], RRF_K)
                for c in groups]
        fused = [with_tables(f, tb, depth, quota) + f[depth:size] for f, tb in zip(fused, tabs)]
    t["search"] = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    if use_rerank:
        tops = [f[:depth] for f in fused]
        read = table_text if use_tables else (lambda h: h["text"])
        scores = scorer(query, [read(h) for top in tops for h in top])  # un seul appel pour toutes les societes
        it = iter(scores)
        # size > depth : les candidats au-dela de depth gardent l'ordre RRF, apres les candidats reclasses
        fused = [rerank(query, top, depth, scorer=lambda q, texts: [next(it) for _ in texts]) + f[depth:size]
                 for top, f in zip(tops, fused)]
    t["rerank"] = (time.perf_counter() - t0) * 1000

    hits = fused[0][:size] if len(fused) == 1 else interleave(fused, size)
    return {"hits": hits, "companies": found if use_filter else [], "timings_ms": t}


MODES = {"bm25": bm25, "dense": dense, "rrf": rrf}


def search(query: str, mode: str = "rrf", index: str = "ctx", size: int = 10, company: str | None = None,
           use_rerank: bool = False, es=None) -> list[dict]:
    """Historique (etape 4) : e5-small sur cac40_raw / cac40_ctx."""
    fetch = 50 if use_rerank else size
    hits = MODES[mode](query, index=index, size=fetch, company=company, es=es)
    return rerank(query, hits, size) if use_rerank else hits


def parse_args(argv=None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query")
    ap.add_argument("--size", type=int, default=10)
    ap.add_argument("--rerank", dest="rerank", action="store_true", default=None, help="forcer le reranking")
    ap.add_argument("--no-rerank", dest="rerank", action="store_false", help="desactiver le reranking")
    ap.add_argument("--depth", type=int, default=RERANK_DEPTH)
    ap.add_argument("--no-filter", action="store_true", help="ignorer les societes detectees")
    ap.add_argument("--legacy", action="store_true", help="recherche historique e5-small (etape 4)")
    ap.add_argument("--mode", choices=MODES, default="rrf")
    ap.add_argument("--index", choices=["raw", "ctx"], default="ctx")
    ap.add_argument("--company")
    return ap.parse_args(argv)


def main() -> None:
    args = parse_args()

    if args.legacy:
        hits = search(args.query, args.mode, args.index, args.size, args.company, use_rerank=bool(args.rerank))
    else:
        use_rerank = RERANK_ENABLED if args.rerank is None else args.rerank  # par defaut : RERANK_ENABLED (.env)
        r = retrieve(args.query, args.size, use_rerank=use_rerank, depth=args.depth, use_filter=not args.no_filter)
        print("societes :", ", ".join(r["companies"]) or "aucune (pas de filtre)",
              "| " + ", ".join(f"{k} {v:.0f} ms" for k, v in r["timings_ms"].items()))
        hits = r["hits"]
    for i, h in enumerate(hits, 1):
        extrait = h["chunk"][:110].replace("\n", " ")
        print(f"{i:2}. {h['score']:.4f}  {h['company']} p{h['page']}  {extrait}")


if __name__ == "__main__":
    main()
