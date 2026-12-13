"""Index specialise cac40_tables : un document par chunk avec tableau, texte de recherche = representation C.

- texte de recherche (champ `text`, BM25 et vecteur BGE-M3) : C (src/table_repr.py) si au moins un bloc est
  transforme, B sinon (repli) ;
- `chunk` : texte original du chunk, seul texte a lire pour la reponse et les citations ;
- tracabilite : meme _id que le chunk de cac40_bgem3, `version` de la transformation, etat de C.
L'index cac40_bgem3 et ses embeddings ne sont pas touches : seuls les chunks avec tableau sont encodes ici
(BGE-M3, meme configuration que cac40_bgem3 : meme revision, pas de prefixe, normalisation L2).
Vecteurs en cache (.cache/tables/), cle = empreinte des textes.

    python -m src.table_index            # encode (si absent du cache) et cree l'index
    python -m src.table_index --recreate # refait l'index (vecteurs repris du cache)
"""

from __future__ import annotations

import argparse
import hashlib
import json

import numpy as np
from elasticsearch.helpers import bulk

from . import es as es_mod
from . import table_repr as tr
from .config import BGEM3_DIM, BGEM3_REVISION, CHUNKS_PATH, EXTRACT_DIR, REPORTS, ROOT

ES_INDEX_TABLES = "cac40_tables"
CACHE = ROOT / ".cache" / "tables"
INDEX_OPTIONS = {"type": "hnsw", "m": 16, "ef_construction": 100}  # comme cac40_bgem3


def load_tables(extract_dir=EXTRACT_DIR) -> dict[tuple[str, int], list[str]]:
    """Tableaux de chaque page, tels que src.extract les a ecrits."""
    out = {}
    for r in REPORTS:
        for x in (extract_dir / r["file"].replace(".pdf", ".jsonl")).read_text(encoding="utf-8").split("\n"):
            if x.strip():
                p = json.loads(x)
                out[(r["company"], p["page"])] = p["tables"]
    return out


def page_tables(chunk: dict, tables: dict) -> list[tuple[int, int, str]]:
    return [(p, k, md) for p in chunk["pages"] for k, md in enumerate(tables.get((chunk["company"], p), []))]


def search_text(rep: dict) -> str:
    return rep["C"] if rep["status"]["C"] in ("transformé", "partiel") else rep["B"]


def documents(chunks: list[dict], tables: dict) -> list[dict]:
    """Un document par chunk avec tableau."""
    docs = []
    for c in chunks:
        if c["has_table"]:
            rep = tr.represent(c, page_tables(c, tables))
            docs.append({"id": c["id"], "company": c["company"], "year": c["year"], "page": c["page"], "pages": c["pages"],
                         "has_table": True, "n_tokens": c["n_tokens"], "text": search_text(rep), "chunk": c["text"],
                         "context": "", "version": tr.VERSION, "status_c": rep["status"]["C"]})
    return docs


def vectors(texts: list[str]) -> np.ndarray:
    """Vecteurs BGE-M3 des textes de recherche, en cache."""
    h = hashlib.sha256(json.dumps({"model": "BAAI/bge-m3", "revision": BGEM3_REVISION, "normalize": True}).encode())
    for t in texts:
        h.update(t.encode("utf-8") + b"\x00")
    path = CACHE / f"bge-m3_{tr.VERSION}_{h.hexdigest()[:16]}.npy"
    if path.exists():
        return np.load(path)
    from .embed import bgem3

    order = sorted(range(len(texts)), key=lambda i: len(texts[i]))  # lots de longueur proche : plus rapide
    vecs = np.zeros((len(texts), BGEM3_DIM), dtype=np.float32)
    enc = bgem3().encode([texts[i] for i in order], batch_size=16, normalize_embeddings=True, show_progress_bar=True)
    vecs[order] = enc
    CACHE.mkdir(parents=True, exist_ok=True)
    np.save(path, vecs)
    return vecs


def build(docs: list[dict], vecs: np.ndarray, recreate: bool) -> int:
    es = es_mod.client()
    if es.indices.exists(index=ES_INDEX_TABLES) and not recreate:
        raise SystemExit(f"{ES_INDEX_TABLES} existe deja : --recreate pour le refaire")
    es_mod.create_index(es, ES_INDEX_TABLES, recreate=recreate, dims=BGEM3_DIM, index_options=INDEX_OPTIONS)
    for s in range(0, len(docs), 256):
        batch = [{"_op_type": "index", "_index": ES_INDEX_TABLES, "_id": d["id"],
                  "_source": {**{k: v for k, v in d.items() if k != "id"}, "vector": v.tolist()}}
                 for d, v in zip(docs[s:s + 256], vecs[s:s + 256])]
        _, errors = bulk(es, batch, raise_on_error=False)
        if errors:
            raise RuntimeError(f"bulk en echec : {errors[:2]}")
    es.indices.refresh(index=ES_INDEX_TABLES)
    es.indices.forcemerge(index=ES_INDEX_TABLES, max_num_segments=1)
    return es.count(index=ES_INDEX_TABLES)["count"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--recreate", action="store_true")
    args = ap.parse_args()
    chunks = [json.loads(x) for x in CHUNKS_PATH.read_text(encoding="utf-8").split("\n") if x.strip()]
    docs = documents(chunks, load_tables())
    vecs = vectors([d["text"] for d in docs])
    n = build(docs, vecs, args.recreate)
    print(f"{ES_INDEX_TABLES} : {n} documents (chunks avec tableau : {len(docs)}), version {tr.VERSION}")


if __name__ == "__main__":
    main()
