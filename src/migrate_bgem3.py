"""Migration du dense vers BGE-M3 : nouvel index cac40_bgem3, sans recalculer les embeddings.

Les vecteurs documents existent deja (eval/robustness.py, texte brut, ordre de
data/contexts.jsonl). Ce script :
  1. verifie que chunks.jsonl et contexts.jsonl contiennent les memes chunks ;
  2. verifie que les vecteurs correspondent exactement a ces textes (empreinte
     sha256 des textes et des parametres d'encodage, forme, normes) ;
  3. reencode quelques documents et requetes avec src/embed.py pour prouver que
     l'encodage des requetes utilise la meme configuration que les documents ;
  4. cree cac40_bgem3 (1024 dims, cosinus, HNSW sans quantification) et l'alimente ;
  5. compare la recherche kNN d'Elasticsearch au cosinus exact.
Les index cac40_raw et cac40_ctx ne sont pas touches.

    python -m src.migrate_bgem3 check     # etapes 1 a 3, rien n'est ecrit dans ES
    python -m src.migrate_bgem3 index     # etapes 1 a 5
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random

import numpy as np
from elasticsearch.helpers import bulk

from . import es as es_mod
from .config import (BGEM3_DIM, BGEM3_REVISION, BGEM3_VECTORS, CHUNKS_PATH, CONTEXTS_PATH, ES_INDEX_BGEM3,
                     RESULTS_DIR, ROOT)
from .index import actions, read_chunks

QUERY_VECTORS = ROOT / ".cache" / "robustness" / "q_bge-m3.npy"
QUERY_META = ROOT / ".cache" / "robustness" / "q_bge-m3.json"
INDEX_OPTIONS = {"type": "hnsw", "m": 16, "ef_construction": 100}  # vecteurs float, pas de quantification int8
SEED = 0
N_SPOT = 8


def cache_key(params: dict, texts: list[str]) -> str:
    """Meme empreinte que eval/bench_embed.cache_key (parametres + textes, dans l'ordre)."""
    h = hashlib.sha256(json.dumps(params, sort_keys=True).encode())
    for t in texts:
        h.update(t.encode("utf-8"))
        h.update(b"\x00")
    return h.hexdigest()[:16]


def load_aligned() -> tuple[list[dict], np.ndarray]:
    """Chunks dans l'ordre des vecteurs, apres verification de la correspondance exacte."""
    ctx = list(read_chunks(CONTEXTS_PATH))
    chunks = {r["id"]: r for r in read_chunks(CHUNKS_PATH)}
    assert len(chunks) == len(ctx) and set(chunks) == {r["id"] for r in ctx}, "ids differents"
    keys = ("text", "company", "year", "page", "pages", "has_table", "n_tokens")
    diff = [r["id"] for r in ctx if any(r[k] != chunks[r["id"]][k] for k in keys)]
    assert not diff, f"{len(diff)} chunks differents, ex. {diff[:3]}"

    meta = json.loads(BGEM3_VECTORS.with_suffix(".json").read_text())
    p = meta["params"]
    assert p["model"] == "BAAI/bge-m3" and p["revision"] == BGEM3_REVISION, p
    assert p["variant"] == "raw" and p["prefix"] == "" and p["normalize"] is True, p
    texts = [r["text"] for r in ctx]  # variante raw de eval/robustness.doc_text
    assert cache_key(p, texts) == meta["key"], "les vecteurs ne correspondent pas a ces textes"
    vecs = np.load(BGEM3_VECTORS)
    assert vecs.shape == (len(ctx), BGEM3_DIM) and vecs.dtype == np.float32, vecs.shape
    norms = np.linalg.norm(vecs, axis=1)
    assert np.allclose(norms, 1, atol=1e-3), (norms.min(), norms.max())
    print(f"correspondance ok : {len(ctx)} chunks, empreinte {meta['key']}, revision {BGEM3_REVISION[:7]}, "
          f"normes {norms.min():.4f}-{norms.max():.4f}, tronques a l'encodage {meta['truncated']}")
    return [chunks[r["id"]] for r in ctx], vecs


def spot_check(docs: list[dict], vecs: np.ndarray) -> dict:
    """Reencode quelques documents et requetes avec le code de la pipeline (src/embed.py)."""
    from eval.robustness import queries
    from .embed import bgem3, encode_query_bgem3

    m = bgem3()
    rng = random.Random(SEED)
    idx = rng.sample(range(len(docs)), N_SPOT)
    d_new = m.encode([docs[i]["text"] for i in idx], normalize_embeddings=True)
    d_cos = [float(a @ vecs[i]) for a, i in zip(d_new, idx)]

    qmeta, qv = json.loads(QUERY_META.read_text()), np.load(QUERY_VECTORS)
    qs = {q["qid"]: q["text"] for q in queries()}
    qi = rng.sample(range(len(qmeta["qids"])), N_SPOT)
    q_cos = [float(encode_query_bgem3(qs[qmeta["qids"][i]]) @ qv[i]) for i in qi]
    print(f"reencodage : documents cos min {min(d_cos):.5f}, requetes cos min {min(q_cos):.5f}")
    assert min(d_cos) > 0.999 and min(q_cos) > 0.999, (d_cos, q_cos)
    return {"doc_cos_min": min(d_cos), "query_cos_min": min(q_cos), "n": N_SPOT}


def build_index(docs: list[dict], vecs: np.ndarray, recreate: bool) -> None:
    es = es_mod.client()
    if es.indices.exists(index=ES_INDEX_BGEM3) and not recreate:
        raise SystemExit(f"{ES_INDEX_BGEM3} existe deja : --recreate pour le refaire")
    es_mod.create_index(es, ES_INDEX_BGEM3, recreate=recreate, dims=BGEM3_DIM, index_options=INDEX_OPTIONS)
    for start in range(0, len(docs), 256):
        batch = list(actions(docs[start:start + 256], ES_INDEX_BGEM3))
        for a, v in zip(batch, vecs[start:start + 256]):
            a["_source"]["vector"] = v.tolist()
        ok, errors = bulk(es, batch, raise_on_error=False)
        if errors:
            raise RuntimeError(f"bulk en echec : {errors[:2]}")
    es.indices.refresh(index=ES_INDEX_BGEM3)
    es.indices.forcemerge(index=ES_INDEX_BGEM3, max_num_segments=1)  # un seul graphe HNSW, recherche plus stable


def validate(docs: list[dict], vecs: np.ndarray) -> dict:
    """Comptes, mapping, vecteurs stockes, et kNN ES contre cosinus exact sur les 178 questions originales."""
    es = es_mod.client()
    count = es.count(index=ES_INDEX_BGEM3)["count"]
    vec_map = es.indices.get_mapping(index=ES_INDEX_BGEM3)[ES_INDEX_BGEM3]["mappings"]["properties"]["vector"]
    rng = random.Random(SEED)
    stored = []
    for i in rng.sample(range(len(docs)), N_SPOT):
        src = es.get(index=ES_INDEX_BGEM3, id=docs[i]["id"])["_source"]
        stored.append(float(np.max(np.abs(np.asarray(src["vector"], dtype=np.float32) - vecs[i]))))
        assert src["text"] == docs[i]["text"]

    qmeta, qv = json.loads(QUERY_META.read_text()), np.load(QUERY_VECTORS)
    ids = [d["id"] for d in docs]
    orig = [i for i, q in enumerate(qmeta["qids"]) if q.endswith("#orig")]
    overlap = []
    for i in orig:
        exact = [ids[j] for j in np.argsort(-(vecs @ qv[i]), kind="stable")[:10]]
        r = es.search(index=ES_INDEX_BGEM3, knn={"field": "vector", "query_vector": qv[i].tolist(), "k": 10,
                                                "num_candidates": 100}, source=False, size=10)
        got = [h["_id"] for h in r["hits"]["hits"]]
        overlap.append(len(set(got) & set(exact)) / 10)
    out = {"index": ES_INDEX_BGEM3, "count": count, "vector_mapping": vec_map,
           "stored_vs_npy_max_abs_diff": max(stored), "knn_vs_exact_top10_overlap_mean": float(np.mean(overlap)),
           "knn_vs_exact_top10_identical": sum(o == 1 for o in overlap), "n_queries": len(orig)}
    print(f"{ES_INDEX_BGEM3} : {count} documents, {vec_map['dims']} dims, {vec_map['similarity']}, "
          f"{vec_map['index_options']['type']} ; ecart max vecteur stocke {max(stored):.2e} ; "
          f"kNN vs exact : recouvrement top 10 moyen {out['knn_vs_exact_top10_overlap_mean']:.3f}, "
          f"identique sur {out['knn_vs_exact_top10_identical']}/{len(orig)} questions")
    assert count == len(docs) and vec_map["dims"] == BGEM3_DIM and max(stored) < 1e-6
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["check", "index"])
    ap.add_argument("--recreate", action="store_true")
    args = ap.parse_args()
    docs, vecs = load_aligned()
    spot = spot_check(docs, vecs)
    if args.cmd == "index":
        build_index(docs, vecs, args.recreate)
        report = {"spot_check": spot, **validate(docs, vecs)}
        (RESULTS_DIR / "migration_bgem3.json").write_text(json.dumps(report, indent=1))
        print(f"-> {RESULTS_DIR / 'migration_bgem3.json'}")


if __name__ == "__main__":
    main()
