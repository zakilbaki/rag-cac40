from src import index as idx


class Vec:
    def tolist(self):
        return [0.0]


def test_vector_uses_context_plus_chunk(monkeypatch):
    seen = []
    monkeypatch.setattr(idx, "encode_passages", lambda texts: seen.extend(texts) or [Vec() for _ in texts])
    monkeypatch.setattr(idx, "bulk", lambda es, docs, raise_on_error: (len(docs), []))
    rec = {"id": "a", "company": "LVMH", "year": 2025, "page": 1, "pages": [1], "has_table": False,
           "n_tokens": 3, "text": "chunk", "context": "ctx"}
    assert idx.flush(None, [rec], "cac40_ctx") == 1
    assert seen == ["ctx\n\nchunk"]
