from src import table_retriever as rt
from src.table_store import Store

n = lambda text: len(text.split())


def piece(pid, cid, tid, rows=(2, 4), gid=None):
    return {"piece_id": pid, "chunk_id": cid, "table_id": tid, "group_id": gid or tid, "row_start": rows[0],
            "row_end": rows[1], "page_numbers": [1], "company": "Safran", "text": pid}


def test_fuse_pieces_dedups_by_chunk():
    a = [piece("f0-p0", "f0", "t0"), piece("f1-p0", "f1", "t1")]
    b = [piece("f0-p1", "f0", "t0"), piece("f1-p0", "f1", "t1")]
    out = rt.fuse_pieces([a, b])
    assert [f["chunk_id"] for f in out] == ["f1", "f0"] or [f["chunk_id"] for f in out] == ["f0", "f1"]
    assert len(out) == 2 and len({f["chunk_id"] for f in out}) == 2


def test_inject_skips_covered_rows_and_keeps_diversity():
    frags = [piece("a", "t0-f0", "t0", (2, 4)), piece("b", "t0-f1", "t0", (5, 8)), piece("c", "t1-f0", "t1"),
             piece("d", "t2-f0", "t2")]
    out = rt.inject(frags, {"t0": {2, 3, 4}})
    assert [f["chunk_id"] for f in out] == ["t0-f1", "t1-f0"]  # t0-f0 deja couvert ; un seul fragment par tableau


def test_covered_rows_uses_provenance():
    general = [{"id": "Safran-1", "company": "Safran"}, {"id": "Safran-2", "company": "Safran"}]
    reps = {"Safran-1": {"blocks": [{"table": [64, 0], "lines": [2, 5]}, {"table": None, "lines": 1}]}}
    assert rt.covered_rows(general, reps) == {"safran_2025-p0064-t0": {2, 3, 4, 5}}


def table(tid, page, rows, title="Titre"):
    md = "|Indicateur|2025|\n|---|---|\n" + "\n".join(f"|l{i}|{i}|" for i in range(rows))
    return {"table_id": tid, "company": "Safran", "pages": [page], "title": title, "markdown": md,
            "header": ["|Indicateur|2025|"], "structure": {"ok": True, "issue": None},
            "group": {"group_id": tid, "members": [tid], "position": 0}}


def frags_of(p, per):
    rows = list(range(2, 2 + len(p["markdown"].split("\n")) - 2))
    out = []
    for k in range(0, len(rows), per):
        g = rows[k:k + per]
        out.append({"chunk_id": f"{p['table_id']}-f{k // per}", "table_id": p["table_id"], "fragment_index": k // per,
                    "row_start": g[0], "row_end": g[-1], "page_numbers": p["pages"]})
    return out


def test_expand_small_table_full_without_duplicates():
    p = table("t0", 3, 5)
    fr = frags_of(p, 2)
    store = Store([p], fr)
    present = {"t0": rt.frag_rows(fr[0])}
    e = rt.expand(fr[0], store, present, n=n)
    assert "|l0|0|" not in e["text"] and "|l4|4|" in e["text"] and "|Indicateur|2025|" in e["text"]
    assert e["pages"] == [3] and present["t0"] == set(range(2, 7))


def test_expand_large_table_neighbours_within_budget():
    p = table("t0", 3, 200)
    fr = frags_of(p, 10)
    store = Store([p], fr)
    e = rt.expand(fr[5], store, {"t0": rt.frag_rows(fr[5])}, budget=30, small=10, n=n)
    assert e["tokens"] <= 30 and "|l40|40|" in e["text"] and "|l0|0|" not in e["text"]
    assert "|l50|50|" not in e["text"]  # deja dans le fragment retenu


def test_expand_multipage_group():
    a, b = table("t0", 3, 3), table("t1", 4, 3)
    for p in (a, b):
        p["group"] = {"group_id": "t0", "members": ["t0", "t1"], "position": 0 if p is a else 1}
    store = Store([a, b], frags_of(a, 3) + frags_of(b, 3))
    e = rt.expand(store.fragments("t0")[0], store, {"t0": {2, 3, 4}}, n=n)
    assert e["pages"] == [4] and "(page 4)" in e["text"]
