"""Charge les chunks dans Elasticsearch : BM25 + vecteur e5 dans le meme document.

Usage :
    python -m src.index                       # index brut, data/chunks.jsonl
    python -m src.index --recreate            # supprime l'index avant
    python -m src.index --limit 200           # essai rapide
    python -m src.index --input data/contexts.jsonl --index cac40_ctx
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from elasticsearch.helpers import bulk
from tqdm import tqdm

from . import es as es_mod
from .config import CHUNKS_PATH, ES_INDEX_RAW, ES_URL
from .embed import encode_passages

BATCH = 128


def read_chunks(path: Path, limit: int | None = None):
    with path.open(encoding="utf-8") as fh:
        for i, line in enumerate(fh):
            if limit is not None and i >= limit:
                return
            yield json.loads(line)


def actions(batch: list[dict], index: str):
    for rec in batch:
        # Avec un champ "context" (index ctx) on indexe contexte + chunk,
        # et on garde le chunk seul pour l'affichage.
        context = rec.get("context", "")
        chunk = rec["text"]
        yield {
            "_op_type": "index",
            "_index": index,
            "_id": rec["id"],
            "_source": {
                "company": rec["company"],
                "year": rec["year"],
                "page": rec["page"],
                "pages": rec["pages"],
                "has_table": rec["has_table"],
                "n_tokens": rec["n_tokens"],
                "text": f"{context}\n\n{chunk}".strip() if context else chunk,
                "chunk": chunk,
                "context": context,
            },
        }


def run(input_path: Path, index: str, recreate: bool, limit: int | None) -> None:
    es = es_mod.client()
    print(f"es {es.info()['version']['number']} sur {ES_URL}")

    es_mod.create_index(es, index, recreate=recreate)

    start = time.time()
    done = 0
    batch: list[dict] = []
    bar = tqdm(read_chunks(input_path, limit), unit="chunk")
    for rec in bar:
        batch.append(rec)
        if len(batch) == BATCH:
            done += flush(es, batch, index)
            batch = []
    if batch:
        done += flush(es, batch, index)
    bar.close()

    es.indices.refresh(index=index)
    count = es.count(index=index)["count"]
    dt = time.time() - start
    print(f"{done} chunks envoyes, {count} documents dans {index}, {dt / 60:.1f} min")


def flush(es, batch: list[dict], index: str) -> int:
    docs = list(actions(batch, index))
    # Le vecteur porte le meme texte que BM25 : contexte + chunk quand il y a un contexte.
    vectors = encode_passages([d["_source"]["text"] for d in docs])
    for doc, vec in zip(docs, vectors):
        doc["_source"]["vector"] = vec.tolist()
    ok, errors = bulk(es, docs, raise_on_error=False)
    if errors:
        raise RuntimeError(f"bulk en echec : {errors[:2]}")
    return ok


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, default=CHUNKS_PATH)
    ap.add_argument("--index", default=ES_INDEX_RAW)
    ap.add_argument("--recreate", action="store_true")
    ap.add_argument("--limit", type=int)
    args = ap.parse_args()
    run(args.input, args.index, args.recreate, args.limit)


if __name__ == "__main__":
    main()
