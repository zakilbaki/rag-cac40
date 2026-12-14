"""Index cac40_table_fragments : une entree par piece de recherche des fragments du Parent Store.

Texte de recherche (`text`) : la piece (representation C, repli sur B, src/table_fragment_repr.py).
Preuve (`chunk`) : le fragment original (src/table_store.py), jamais modifie.
Metadonnees : piece_id, chunk_id, table_id, group_id, fragment_index, total_fragments, row_start, row_end,
page_numbers (et page / pages pour les fonctions de recherche existantes), company, document_id,
representation_type, version.
Embeddings BGE-M3 des pieces seulement (meme configuration que cac40_bgem3), en cache par contenu :
cle = empreinte (modele, revision, version de la representation, texte). cac40_bgem3 et cac40_tables ne sont pas touches.

    python -m src.table_fragment_index            # encode les pieces absentes du cache, cree l'index
    python -m src.table_fragment_index --recreate # refait l'index
"""

from __future__ import annotations

import argparse
import hashlib
import json

import numpy as np
from elasticsearch.helpers import bulk

from . import es as es_mod
from .config import BGEM3_DIM, BGEM3_MODEL, BGEM3_REVISION
from .table_fragment_repr import VERSION
from .table_index import CACHE
from .table_store import OUT_DIR

ES_INDEX_FRAGMENTS = "cac40_table_fragments"
VEC_CACHE = CACHE / "fragment_vectors"
INDEX_OPTIONS = {"type": "hnsw", "m": 16, "ef_construction": 100}


def read(name: str) -> list[dict]:
    return [json.loads(x) for x in (OUT_DIR / name).read_text(encoding="utf-8").split("\n") if x.strip()]


def key(text: str, version: str = VERSION) -> str:
    return hashlib.sha256(json.dumps([BGEM3_MODEL, BGEM3_REVISION, version, text], ensure_ascii=False).encode()).hexdigest()


def documents(frags: list[dict], reps: list[dict]) -> list[dict]:
    by_chunk = {f["chunk_id"]: f for f in frags}
    docs = []
    for r in reps:
        f = by_chunk[r["chunk_id"]]
        for p in r["pieces"]:
            docs.append({"piece_id": p["piece_id"], "chunk_id": f["chunk_id"], "table_id": f["table_id"],
                         "group_id": f["group_id"], "fragment_index": f["fragment_index"],
                         "total_fragments": f["total_fragments"], "row_start": f["row_start"], "row_end": f["row_end"],
                         "page_numbers": f["page_numbers"], "page": f["page_numbers"][0], "pages": f["page_numbers"],
                         "company": f["company"], "document_id": f["document_id"], "year": 2025, "has_table": True,
                         "representation_type": r["type"], "version": r["version"], "n_tokens": p["tokens"],
                         "text": p["text"], "chunk": f["text"], "context": ""})
    return docs


def vectors(texts: list[str]) -> np.ndarray:
    """Vecteurs en cache par contenu : un fichier .npy par lot encode, index des cles dans keys.json."""
    VEC_CACHE.mkdir(parents=True, exist_ok=True)
    index_path = VEC_CACHE / "keys.json"
    where = json.loads(index_path.read_text()) if index_path.exists() else {}  # cle -> [fichier, ligne]
    keys = [key(t) for t in texts]
    miss = list(dict.fromkeys(k for k in keys if k not in where))
    if miss:
        from .embed import bgem3

        text_of = dict(zip(keys, texts))
        order = sorted(miss, key=lambda k: len(text_of[k]))
        enc = bgem3().encode([text_of[k] for k in order], batch_size=16, normalize_embeddings=True, show_progress_bar=True)
        name = f"{len(list(VEC_CACHE.glob('*.npy'))):04d}.npy"
        np.save(VEC_CACHE / name, enc.astype(np.float32))
        where |= {k: [name, i] for i, k in enumerate(order)}
        index_path.write_text(json.dumps(where))
    files = {}
    out = np.zeros((len(texts), BGEM3_DIM), dtype=np.float32)
    for i, k in enumerate(keys):
        name, row = where[k]
        if name not in files:
            files[name] = np.load(VEC_CACHE / name)
        out[i] = files[name][row]
    return out


def build(docs: list[dict], vecs: np.ndarray, recreate: bool) -> int:
    es = es_mod.client()
    if es.indices.exists(index=ES_INDEX_FRAGMENTS) and not recreate:
        raise SystemExit(f"{ES_INDEX_FRAGMENTS} existe deja : --recreate pour le refaire")
    es_mod.create_index(es, ES_INDEX_FRAGMENTS, recreate=recreate, dims=BGEM3_DIM, index_options=INDEX_OPTIONS)
    es.indices.put_mapping(index=ES_INDEX_FRAGMENTS, properties={
        k: {"type": "keyword"} for k in ("piece_id", "chunk_id", "table_id", "group_id", "document_id",
                                         "representation_type", "version")})
    for s in range(0, len(docs), 256):
        batch = [{"_op_type": "index", "_index": ES_INDEX_FRAGMENTS, "_id": d["piece_id"],
                  "_source": {**d, "vector": v.tolist()}} for d, v in zip(docs[s:s + 256], vecs[s:s + 256])]
        _, errors = bulk(es, batch, raise_on_error=False)
        if errors:
            raise RuntimeError(f"bulk en echec : {errors[:2]}")
    es.indices.refresh(index=ES_INDEX_FRAGMENTS)
    es.indices.forcemerge(index=ES_INDEX_FRAGMENTS, max_num_segments=1)
    return es.count(index=ES_INDEX_FRAGMENTS)["count"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--recreate", action="store_true")
    args = ap.parse_args()
    docs = documents(read("fragments.jsonl"), read("fragment_pieces.jsonl"))
    vecs = vectors([d["text"] for d in docs])
    n = build(docs, vecs, args.recreate)
    print(f"{ES_INDEX_FRAGMENTS} : {n} pièces indexées ({len(docs)} attendues), version {VERSION}")


if __name__ == "__main__":
    main()
