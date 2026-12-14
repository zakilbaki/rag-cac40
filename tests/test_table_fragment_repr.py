from src import table_fragment_repr as fr

n = lambda text: len(text.split())  # un mot = un token
FRAG = {"chunk_id": "doc-p0001-t0-f0", "table_id": "doc-p0001-t0", "page_numbers": [1],
        "text": "Safran — Compte de résultat (page 1)\n|(en millions d’euros)|2024|2025|\n|---|---|---|\n"
                "|**Chiffre d'affaires**|1 200|1 300|\n|Résultat|(45)|50|"}


def test_c_representation_one_piece():
    r = fr.represent(FRAG, n=n)
    assert r["type"] == "C" and r["c_status"] == "ok" and len(r["pieces"]) == 1
    assert "Chiffre d'affaires : 2024 = 1 200 ; 2025 = 1 300" in r["text"]
    assert r["pieces"][0]["piece_id"] == "doc-p0001-t0-f0-p0" and not r["flags"]


def test_numbers_with_spaces_signs_units_are_atoms():
    text = "a 1 234 567,8 € b (1 200) c -12,5 % d +3 pts"
    atoms = [text[s:e] for s, e in (m.span() for m in fr.ATOM.finditer(text))]
    assert "1 234 567,8 €" in atoms and "(1 200)" in atoms and "-12,5 %" in atoms and "+3 pts" in atoms
    parts = fr.split_atoms(text, 3, n)
    assert "1 234 567,8 €" in " ".join(parts) and all("1 234 567,8 €" in p or "567" not in p for p in parts)


def test_long_c_line_keeps_label_on_each_piece():
    line = "Ventes > Europe : " + " ; ".join(f"col{i} = {i} 00{i}" for i in range(30))
    flags = []
    parts = fr.split_line(line, 20, n, None, flags)
    assert len(parts) > 1 and all(p.startswith("Ventes > Europe : col") for p in parts)
    assert all(n(p) <= 20 for p in parts) and not flags
    assert " ; ".join(p.split(" : ", 1)[1] for p in parts) == line.split(" : ", 1)[1]


def test_long_markdown_row_becomes_pairs_with_headers():
    labels = ["Indicateur"] + [f"c{i}" for i in range(20)]
    row = "|Effectifs|" + "|".join(f"{i} 100" for i in range(20)) + "|"
    flags = []
    parts = fr.split_line(row, 15, n, labels, flags)
    assert all(p.startswith("Effectifs : c") for p in parts) and "c7 = 7 100" in " ".join(parts)
    assert not flags
    parts = fr.split_line(row, 15, n, None, flags)  # sans en-tete : signale
    assert flags == ["ligne longue sans en-tête utilisable : association colonne perdue"]


def test_long_value_repeats_label_and_column():
    line = "Risque : Description = " + "mot " * 30 + "fin"
    flags = []
    parts = fr.split_line(line, 12, n, None, flags)
    assert len(parts) > 1 and all(p.startswith("Risque : Description = ") for p in parts)
    assert flags == ["valeur longue coupée (intitulé et colonne répétés)"]


def test_pieces_repeat_prefix_cover_rows_and_numbers():
    rows = [f"ligne {i} : 2025 = {i} 100" for i in range(30)]
    ps, flags = fr.pieces(["Titre (page 1)", "[Tableau, page 1]"], rows, budget=60, n=n)
    assert len(ps) > 1 and all(p.startswith("Titre (page 1)\n[Tableau, page 1]\n") for p in ps)
    assert [ln for p in ps for ln in p.split("\n")[2:]] == rows and not flags


def test_fallback_to_b_and_evidence_untouched():
    frag = {**FRAG, "text": "Titre (page 1)\n|1 200|2 300|\n|---|---|\n|a|1|"}
    before = dict(frag)
    r = fr.represent(frag, n=n)
    assert r["type"] == "B" and r["c_status"] != "ok" and frag == before
