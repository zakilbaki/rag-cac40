"""Release indexing smoke tests with fake embeddings and Elasticsearch."""

from types import SimpleNamespace

import numpy as np
import pytest

from src import build_indexes


def test_build_indexes_uses_the_two_v5_builders(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["build_indexes"])
    chunks = [{"text": "raw passage"}]
    tabs = [{"text": "associated table cells"}]
    calls = []

    monkeypatch.setattr(build_indexes.es, "client",
                        lambda: SimpleNamespace(indices=SimpleNamespace(exists=lambda **_: False)))
    monkeypatch.setattr(build_indexes, "read_chunks", lambda path: iter(chunks))
    monkeypatch.setattr(build_indexes.table_index, "load_tables", lambda: {})
    monkeypatch.setattr(build_indexes.table_index, "documents", lambda docs, tables: tabs)

    def encode(texts, **options):
        assert texts == ["raw passage"] and options["normalize_embeddings"] is True
        return [[1.0, 0.0]]

    def build_general(docs, vectors, recreate):
        assert docs == chunks and vectors.dtype == np.float32
        assert not recreate
        calls.append("general")

    def build_tables(docs, vectors, recreate):
        assert docs == tabs and vectors == ["local table vector"]
        assert not recreate
        calls.append("tables")
        return len(docs)

    monkeypatch.setattr(build_indexes, "bgem3", lambda: SimpleNamespace(encode=encode))
    monkeypatch.setattr(build_indexes, "build_index", build_general)
    monkeypatch.setattr(build_indexes.table_index, "vectors", lambda texts: ["local table vector"])
    monkeypatch.setattr(build_indexes.table_index, "build", build_tables)

    build_indexes.main()

    assert calls == ["general", "tables"]
    out = capsys.readouterr().out
    assert "cac40_bgem3: 1 chunks" in out
    assert "cac40_tables: 1 table chunks" in out


def test_build_indexes_refuses_to_replace_existing_v5_index(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["build_indexes"])
    monkeypatch.setattr(build_indexes.es, "client",
                        lambda: SimpleNamespace(indices=SimpleNamespace(exists=lambda **_: True)))
    with pytest.raises(SystemExit) as exc:
        build_indexes.main()
    assert exc.value.code == 2
    assert "already exists" in capsys.readouterr().err
