"""Build the two indexes used by the evaluated v5 configuration from local chunks."""

from __future__ import annotations

import argparse

import numpy as np

from . import es, table_index
from .config import CHUNKS_PATH, ES_INDEX_BGEM3, ES_INDEX_TABLES
from .embed import bgem3
from .index import read_chunks
from .migrate_bgem3 import build_index


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    client = es.client()
    for name in (ES_INDEX_BGEM3, ES_INDEX_TABLES):
        if client.indices.exists(index=name):
            parser.error(f"{name} already exists. Use an empty Elasticsearch instance.")
    chunks = list(read_chunks(CHUNKS_PATH))
    if not chunks:
        parser.error(f"No chunks found in {CHUNKS_PATH}")
    tables = table_index.documents(chunks, table_index.load_tables())
    if not tables:
        parser.error("No table chunks found. Run document extraction first.")

    embeddings = bgem3().encode(
        [chunk["text"] for chunk in chunks],
        batch_size=16,
        normalize_embeddings=True,
        show_progress_bar=True,
    )
    build_index(chunks, np.asarray(embeddings, dtype=np.float32), recreate=False)
    count = table_index.build(tables, table_index.vectors([doc["text"] for doc in tables]), recreate=False)
    print(f"{ES_INDEX_BGEM3}: {len(chunks)} chunks")
    print(f"{ES_INDEX_TABLES}: {count} table chunks")


if __name__ == "__main__":
    main()
