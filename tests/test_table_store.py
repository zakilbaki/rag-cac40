from src import table_store as ts

HEAD = "|(en millions d’euros)|2024|2025|\n|---|---|---|"
SMALL = HEAD + "\n|Chiffre d'affaires|1 200|1 300|\n||||\n|Résultat|(45)|50|"
n = lambda text: len(text.split())  # compte de tokens factice : un mot = un token


def parent(md, tid="doc-p0001-t0", page=1, title="Compte de résultat", bbox=(0, 600, 500, 790), **kw):
    d = ts.describe(md)
    p = {"table_id": tid, "company": "Safran", "document_id": "doc", "pages": [page], "title": title,
         "markdown": md, "header": d["header"], "columns": d["columns"], "units": d["units"], "periods": d["periods"],
         "structure": d["structure"], "markdown_lines": d["lines"], "head_idx": d["head_idx"], "row_idx": d["rows"],
         "geometry": {"match": True, "bbox": list(bbox), "ncols": 3, "page_height": 800}}
    return p | kw


def test_describe_units_periods_structure():
    d = ts.describe(SMALL)
    assert d["units"] == ["(en millions d’euros)"] and d["periods"] == ["2024", "2025"]
    assert d["structure"] == {"ok": True, "issue": None}
    assert ts.describe("|a|b|\n|---|---|\n|x|1|2|")["structure"]["issue"] == "nombre de cellules irrégulier"


def test_small_table_one_fragment_keeps_values_drops_empty_rows():
    p = parent(SMALL)
    p["group"] = {"group_id": p["table_id"], "members": [p["table_id"]], "position": 0}
    [f] = ts.fragments_of(p, {p["table_id"]: p}, n=n)
    assert f["total_fragments"] == 1 and f["row_start"] == 2 and f["row_end"] == 4
    assert "||||" not in f["text"] and "(45)" in f["text"] and "1 300" in f["text"]
    assert f["text"].startswith("Safran — Compte de résultat (page 1)\n|(en millions d’euros)|2024|2025|")
    assert {"chunk_id", "table_id", "fragment_index", "total_fragments", "row_start", "row_end", "page_numbers",
            "company", "document_id"} <= set(f)


def test_large_table_split_by_rows_with_header_no_overlap():
    rows = "\n".join(f"|Ligne {i}|{i}|{i + 1}|" for i in range(40))
    p = parent(HEAD + "\n" + rows)
    p["group"] = {"group_id": p["table_id"], "members": [p["table_id"]], "position": 0}
    frags = ts.fragments_of(p, {p["table_id"]: p}, budget=30, n=n)
    assert len(frags) > 1 and all(f["total_fragments"] == len(frags) for f in frags)
    assert all("|(en millions d’euros)|2024|2025|\n|---|---|---|" in f["text"] for f in frags)
    covered = [i for f in frags for i in range(f["row_start"], f["row_end"] + 1)]
    assert covered == list(range(2, 42))  # chaque ligne une seule fois, dans l'ordre
    assert all(f["n_tokens"] <= 30 for f in frags) and frags[1]["header_repeated"]


def test_too_long_row_is_flagged():
    p = parent(HEAD + "\n|" + "mot " * 50 + "|1|2|")
    p["group"] = {"group_id": p["table_id"], "members": [p["table_id"]], "position": 0}
    [f] = ts.fragments_of(p, {p["table_id"]: p}, budget=30, n=n)
    assert f["flag"] == "ligne seule au-dessus du budget"


def test_multipage_link_and_borrowed_header():
    a = parent(SMALL, "doc-p0001-t0", 1, bbox=(0, 500, 500, 780))
    b = parent("|Autres charges|(10)|(12)|\n|---|---|---|\n|Total|1 145|1 238|", "doc-p0002-t0", 2, title=None,
               bbox=(0, 40, 500, 200))
    c = parent(SMALL, "doc-p0004-t0", 4)  # page non contigue : jamais associee
    ps = [a, b, c]
    ts.link_groups(ps)
    assert a["group"]["members"] == ["doc-p0001-t0", "doc-p0002-t0"] and b["group"]["position"] == 1
    assert b["continuation"] == {"of": "doc-p0001-t0", "header_repeated_in_pdf": False}
    assert c["group"]["members"] == ["doc-p0004-t0"]
    [f] = ts.fragments_of(b, {p["table_id"]: p for p in ps}, n=n)
    assert f["header_borrowed"] and "|(en millions d’euros)|2024|2025|" in f["text"]
    assert "|Autres charges|(10)|(12)|" in f["text"] and "|Total|1 145|1 238|" in f["text"]


def test_no_link_when_columns_differ_or_not_at_page_edge():
    a = parent(SMALL, "doc-p0001-t0", 1)
    b = parent(SMALL, "doc-p0002-t0", 2, bbox=(0, 400, 500, 700))  # commence au milieu de la page
    ts.link_groups([a, b])
    assert a["group"]["members"] == ["doc-p0001-t0"]


def test_store_direct_access():
    a = parent(SMALL)
    ts.link_groups([a])
    frags = ts.fragments_of(a, {a["table_id"]: a}, n=n)
    s = ts.Store([a], frags)
    assert s.parent("doc-p0001-t0")["markdown"] == SMALL
    assert [f["chunk_id"] for f in s.fragments("doc-p0001-t0")] == ["doc-p0001-t0-f0"]
    assert s.parent_of("doc-p0001-t0-f0")["table_id"] == "doc-p0001-t0"
    assert [p["table_id"] for p in s.group("doc-p0001-t0")] == ["doc-p0001-t0"]


def test_title_of_picks_line_just_above():
    blocks = [(0, 100, 400, 120, "Texte courant.\n", 0, 0), (0, 540, 400, 590, "Note 5\nCompte de résultat consolidé\n", 1, 0)]
    assert ts.title_of(blocks, [0, 600, 400, 700]) == "Compte de résultat consolidé"
    assert ts.title_of(blocks, [0, 300, 400, 400]) is None
