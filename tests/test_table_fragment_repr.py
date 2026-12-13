import re

from src import table_fragment_repr as fr

n = lambda text: len(text.split())  # un mot = un token
FRAG = {"chunk_id": "doc-p0001-t0-f0", "table_id": "doc-p0001-t0", "page_numbers": [1],
        "text": "Safran — Compte de résultat (page 1)\n|(en millions d’euros)|2024|2025|\n|---|---|---|\n"
                "|**Chiffre d'affaires**|1 200|1 300|\n|Résultat|(45)|50|"}


def numbers(text):
    return sorted(re.findall(r"\d+", text))


def test_three_reprs_keep_values():
    r = fr.represent(FRAG, n=n)
    assert r["c_status"] == "ok" and set(r["reprs"]) == {"md", "B", "C"}
    assert r["reprs"]["md"]["text"] == FRAG["text"]
    assert "Chiffre d'affaires : 2024 = 1 200 ; 2025 = 1 300" in r["reprs"]["C"]["text"]
    assert r["reprs"]["B"]["text"].startswith("Safran — Compte de résultat (page 1)\n|(en millions d’euros)|2024|2025|")
    for x in "B", "C":
        for v in ("1 200", "1 300", "(45)", "50"):
            assert v in r["reprs"][x]["text"]


def test_long_line_split_on_cells_and_words_keeps_numbers():
    line = "|" + "|".join(f"valeur {i} 1 23{i}" for i in range(30)) + "|"
    parts = fr.split_line(line, 20, n)
    assert len(parts) > 1 and all(n(p) <= 20 for p in parts)
    assert numbers(" ".join(parts)) == numbers(line)
    words = fr.split_words("mot " * 50 + "12 345", 10, n)
    assert all(n(w) <= 10 for w in words) and "12 345" in " ".join(words)


def test_pieces_repeat_prefix_and_cover_all_rows():
    rows = [f"|ligne {i}|{i}|{i + 100}|" for i in range(30)]
    ps = fr.pieces(["Titre (page 1)", "|a|b|c|", "|---|---|---|"], rows, budget=40, n=n)
    assert len(ps) > 1 and all(p.startswith("Titre (page 1)\n|a|b|c|\n|---|---|---|") for p in ps)
    body = [ln for p in ps for ln in p.split("\n")[3:]]
    assert body == rows


def test_fallback_to_b_when_structure_doubtful():
    frag = {**FRAG, "text": "Titre (page 1)\n|1 200|2 300|\n|---|---|\n|a|1|"}
    r = fr.represent(frag, n=n)
    assert r["c_status"] != "ok" and r["reprs"]["C"]["text"] == r["reprs"]["B"]["text"]
