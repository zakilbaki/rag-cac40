"""Mapping de l'index BGE-M3 et empreinte des embeddings (sans ES ni modele)."""

from eval.bench_embed import cache_key as eval_key
from src.es import mapping
from src.migrate_bgem3 import INDEX_OPTIONS, cache_key


def test_bgem3_mapping_is_1024_cosine_hnsw():
    v = mapping(dims=1024, index_options=INDEX_OPTIONS)["mappings"]["properties"]["vector"]
    assert v["dims"] == 1024 and v["similarity"] == "cosine" and v["index_options"]["type"] == "hnsw"


def test_default_mapping_unchanged_for_old_indexes():
    v = mapping()["mappings"]["properties"]["vector"]
    assert v["dims"] == 384 and "index_options" not in v


def test_fingerprint_matches_eval_code():
    p = {"model": "BAAI/bge-m3", "prefix": "", "normalize": True}
    assert cache_key(p, ["a", "b"]) == eval_key(p, ["a", "b"]) != cache_key(p, ["b", "a"])
