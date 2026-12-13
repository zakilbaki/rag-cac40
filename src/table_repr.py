"""Representations des chunks tabulaires pour le reranking (essai, hors de la pipeline principale).

A : chunk original (data/chunks.jsonl).
B : chaque bloc de lignes de tableau du chunk est rattache a son tableau d'origine (data/extracted, memes pages) ;
    les lignes d'en-tete absentes du chunk sont remises en tete du bloc ; intitules artificiels ColN effaces,
    lignes et colonnes vides retirees. Le texte hors tableau reste tel quel.
C : comme B, mais chaque ligne du tableau devient « intitule : colonne = valeur ; ... ». En-tetes multiniveaux
    aplatis colonne par colonne ; une cellule vide d'en-tete herite de sa voisine de gauche seulement si une ligne
    d'en-tete plus basse repete la meme cellule sur les deux colonnes (cellule fusionnee). Structure douteuse :
    le bloc reste tel qu'il est dans le chunk (repli).
D : contexte enrichi existant, ligne vide, B (format de l'index ctx).

Deterministe, sans appel. Aucune valeur n'est changee : chaque cellule du chunk est recopiee telle quelle (seuls
**, _ et <br> de la mise en forme Markdown sont retires dans C) et un controle des nombres refuse tout bloc qui
perd ou ajoute un nombre.
"""

from __future__ import annotations

import re
from collections import Counter

VERSION = "tab-v2"

SEP = re.compile(r"\|(?:\s*:?-{3,}:?\s*\|)+")
ART = re.compile(r"Col\d+")
FOOT = r"(?:\s*\((?:\d{1,2}|[a-z]|\*+)\)|\*+)*"
VALUE = re.compile(r"[-+−–]?\s*\(?\s*[-+−–]?\s*\d[\d   ]*(?:[.,]\d+)?\s*(?:%|x|pts?|pb|€|\$)?\s*\)?" + FOOT)
YEAR = re.compile(r"(?:19|20)\d\d" + FOOT)
BIG = re.compile(r"\d[\d   ]{3,}\d")
DIGITS = re.compile(r"\d+")
MAX_HEAD = 4  # ligne d'en-tete Markdown + 3 lignes d'en-tete au plus
MAX_LABEL = 120


# ---------- cellules ----------

def is_row(line: str) -> bool:
    s = line.strip()
    return len(s) > 1 and s.startswith("|") and s.endswith("|")


def cells(line: str) -> list[str]:
    return line.strip()[1:-1].split("|")


def blank(cell: str) -> str:
    """Intitule artificiel de PyMuPDF (Col1, Col2...) -> cellule vide."""
    return "" if ART.fullmatch(cell.strip()) else cell


def clean(cell: str) -> str:
    """Texte de la cellule sans mise en forme Markdown (gras, italique, retour a la ligne)."""
    s = re.sub(r"\s+", " ", cell.replace("<br>", " ").replace("**", "").replace("_", " ")).strip()
    return "" if ART.fullmatch(s) else s


def is_value(cell: str) -> bool:
    """Nombre (signe, parentheses, %, appel de note) ; une annee seule n'en est pas un."""
    return bool(cell) and VALUE.fullmatch(cell) is not None and YEAR.fullmatch(cell) is None


def doubtful_head(cell: str) -> bool:
    """Cellule d'en-tete qui ressemble a une donnee : nombre (hors annee) ou texte trop long."""
    no_years = re.sub(r"\b(?:19|20)\d\d\b", "", cell)
    return is_value(cell) or BIG.search(no_years) is not None or len(cell) > MAX_LABEL


# ---------- tableau d'origine ----------

def table_lines(md: str) -> list[str]:
    return [ln.strip() for ln in md.split("\n") if ln.strip()]


def parse(md: str) -> dict:
    """Lignes du tableau, lignes d'en-tete, intitules aplatis des colonnes (ou la raison du doute)."""
    lines = table_lines(md)
    t = {"lines": lines, "head": [0, 1] if len(lines) > 1 else [0], "labels": None, "issue": None, "keep": None}
    if len(lines) < 2 or not SEP.fullmatch(lines[1]):
        t["issue"] = "pas de ligne de séparation"
        return t
    raw = [cells(ln) for k, ln in enumerate(lines) if k != 1]  # rangees (sans la ligne ---)
    n = len(raw[0])
    if any(len(r) != n for r in raw):
        t["issue"] = "nombre de cellules irrégulier"
        return t
    rows = [[clean(c) for c in r] for r in raw]
    t["keep"] = [j for j in range(n) if any(blank(r[j]).strip() for r in raw)]
    h = 1
    if any(is_value(c) for r in rows[1:] for c in r[1:]):  # tableau chiffre : en-tetes sur plusieurs lignes
        while h < min(len(rows), MAX_HEAD) and any(rows[h][1:]) and not any(is_value(c) for c in rows[h][1:]):
            h += 1
    t["head"] = [0, 1] + [r + 1 for r in range(1, h)]  # indices de lignes (la ligne 1 est ---)
    t["rows"], t["h"] = rows, h
    head = [list(r) for r in rows[:h]]
    if any(doubtful_head(c) for r in head for c in r):
        t["issue"] = "en-tête qui ressemble à une donnée"
        return t
    for r in range(h - 1):  # cellule fusionnee : la meme cellule repetee plus bas sur les deux colonnes
        for j in range(1, n):
            if not head[r][j] and head[r][j - 1] and any(
                    head[r2][j] and head[r2][j] == head[r2][j - 1] for r2 in range(r + 1, h)):
                head[r][j] = head[r][j - 1]
    for r in range(h):
        for j in range(1, n):
            c = head[r][j]
            if c and c[0].islower() and head[r][j - 1] and head[r][j - 1] != c and not (r > 0 and head[r - 1][j]):
                t["issue"] = "en-tête coupé sur plusieurs colonnes"
                return t
    labels = []
    for j in range(n):
        parts = []
        for r in range(h):
            if head[r][j] and (not parts or parts[-1] != head[r][j]):
                parts.append(head[r][j])
        labels.append(" ".join(parts))
    t["labels"] = labels
    return t


def row_labels(t: dict) -> dict[int, tuple[str, str, str]]:
    """Pour chaque rangee de donnees : (rubrique, intitule, sorte). Sortes : « donnée » ; « rubrique » (rangee sans
    cellule hors de la 1re colonne, qui s'applique aux rangees suivantes) ; « suite » (meme rangee, mais la suivante
    commence par une minuscule : intitule coupe sur deux rangees, joint a la rangee suivante) ; « vide ». Une 1re
    cellule vide reprend l'intitule de la rangee precedente (cellule fusionnee verticalement)."""
    rows, out, section, last, pending = t["rows"], {}, "", "", ""
    for r in range(t["h"], len(rows)):
        row = rows[r]
        if not any(row):
            out[r] = (section, "", "vide")
            continue
        if row[0] and not any(row[1:]):
            nxt = next((x for x in rows[r + 1:] if any(x)), None)
            if nxt is not None and nxt[0][:1].islower():
                pending = f"{pending} {row[0]}".strip()
                out[r] = (section, pending, "suite")
                continue
            section, last, pending = row[0], "", ""
            out[r] = (section, row[0], "rubrique")
            continue
        label = f"{pending} {row[0]}".strip() if (row[0] or pending) else last
        last, pending = label, ""
        out[r] = (section, label, "donnée")
    return out


# ---------- rattachement du chunk a ses tableaux ----------

def segments(lines: list[str], tables: list[tuple]) -> list[tuple]:
    """Decoupe le chunk en morceaux : ("texte", ligne), ("brut", ligne) pour une ligne de tableau introuvable,
    ("tableau", i, debut, fin) pour une suite de lignes consecutives du tableau i (indices de lignes du tableau)."""
    where: dict[str, list[tuple[int, int]]] = {}
    for i, t in enumerate(tables):
        for k, ln in enumerate(t["lines"]):
            where.setdefault(ln, []).append((i, k))

    def run(i: int, k: int, pos: int) -> int:
        n = 0
        while pos + n < len(lines) and k + n < len(tables[i]["lines"]) and lines[pos + n].strip() == tables[i]["lines"][k + n]:
            n += 1
        return n

    out, pos = [], 0
    while pos < len(lines):
        line = lines[pos].strip()
        if not is_row(line):
            out.append(("texte", lines[pos]))
            pos += 1
            continue
        cands = where.get(line, [])
        if not cands:
            out.append(("brut", lines[pos]))
            pos += 1
            continue
        i, k = max(cands, key=lambda c: (run(c[0], c[1], pos), -c[0], -c[1]))
        n = run(i, k, pos)
        out.append(("tableau", i, k, k + n - 1))
        pos += n
    return out


# ---------- representations ----------

def b_line(t: dict, k: int) -> str | None:
    """Ligne k du tableau pour B : ColN efface, colonnes vides retirees ; None si la ligne est vide."""
    keep = t["keep"] if t["keep"] is not None else list(range(len(cells(t["lines"][k]))))
    if k == 1 and SEP.fullmatch(t["lines"][1]):
        return "|" + "|".join("---" for _ in keep) + "|"
    c = cells(t["lines"][k])
    if t["keep"] is None or len(c) <= max(keep, default=-1):
        return t["lines"][k]
    kept = [blank(c[j]) for j in keep]
    return "|" + "|".join(kept) + "|" if any(x.strip() for x in kept) else None


def b_block(t: dict, s: int, e: int) -> tuple[list[str], int]:
    """Lignes d'en-tete absentes du morceau (s..e), puis le morceau ; nombre de lignes d'en-tete remises."""
    missing = [k for k in t["head"] if k < s and k < len(t["lines"])]
    out = [x for x in (b_line(t, k) for k in missing + list(range(s, e + 1))) if x is not None]
    return out, len(missing)


def c_block(t: dict, page: int, s: int, e: int) -> tuple[list[str] | None, str | None]:
    """Rangees du morceau en « intitule : colonne = valeur ; ... » ; (None, raison) si la structure est douteuse."""
    if t["issue"]:
        return None, t["issue"]
    labels, n = t["labels"], len(t["labels"])
    data = [k - 1 for k in range(max(s, 2), e + 1) if k - 1 >= t["h"]]  # rangees de donnees du morceau
    if not data:
        return None, "en-tête seul"
    raw = {r: cells(t["lines"][r + 1]) for r in data}
    for r in data:
        if any(sum(is_value(clean(p)) for p in c.split("<br>")) >= 2 for c in raw[r]):
            return None, "plusieurs valeurs dans une cellule"
        if any(is_value(clean(p)) for p in raw[r][0].split("<br>")):
            return None, "valeur dans l'intitulé de ligne"
    unlabeled = [j for j in range(1, n) if not labels[j]]
    if any(is_value(t["rows"][r][j]) for r in data for j in unlabeled):
        return None, "colonne de valeurs sans intitulé"
    if n > 1 and len(unlabeled) * 2 > n - 1:
        return None, "en-têtes manquants"
    names = row_labels(t)
    out = [f"[Tableau, page {page}]" + (f" {labels[0]}" if labels[0] else "")]
    for r in data:
        section, label, kind = names[r]
        row = t["rows"][r]
        if kind == "vide" or (kind == "suite" and r != data[-1]):  # « suite » : jointe a l'intitule suivant
            continue
        if kind != "donnée":
            out.append(f"{section} > {label}" if kind == "suite" and section else label)
            continue
        extra = [row[j] for j in unlabeled if row[j]]
        name = " ".join([label] + [f"({x})" if not x.startswith("(") else x for x in extra]).strip()
        if section and section != label:
            name = f"{section} > {name}"
        pairs = [f"{labels[j]} = {row[j]}" for j in range(1, n) if labels[j] and row[j]]
        out.append(f"{name} : {' ; '.join(pairs)}" if pairs else name)
    text = "\n".join(out[1:])  # sans la ligne de titre (numero de page)
    have = Counter(DIGITS.findall(text))
    need = Counter(DIGITS.findall(" ".join(clean(c) for r in data for c in raw[r])))
    if need - have or set(have) - set(DIGITS.findall("\n".join(t["lines"]))):
        return None, "contrôle des nombres"
    if any(c and c not in text for r in data for c in t["rows"][r]):
        return None, "contrôle des cellules"
    return out, None


def represent(chunk: dict, page_tables: list[tuple[int, int, str]]) -> dict:
    """B et C d'un chunk, avec la trace de chaque bloc (tableau d'origine, lignes, en-tetes remises, repli).
    page_tables : (page, indice, markdown) des tableaux des pages du chunk, dans l'ordre."""
    tables = [parse(md) for _, _, md in page_tables]
    lines = chunk["text"].split("\n")
    B, C, blocks = [], [], []
    for seg in segments(lines, tables):
        if seg[0] == "texte":
            B.append(seg[1])
            C.append(seg[1])
            continue
        if seg[0] == "brut":
            B.append(seg[1])
            C.append(seg[1])
            if blocks and blocks[-1]["table"] is None:
                blocks[-1]["lines"] += 1
            else:
                blocks.append({"table": None, "lines": 1, "restored": 0, "C": "tableau d'origine introuvable"})
            continue
        _, i, s, e = seg
        t, (page, k, _) = tables[i], page_tables[i]
        b, restored = b_block(t, s, e)
        c, why = c_block(t, page, s, e)
        B += b
        C += c if c is not None else [ln.strip() for ln in t["lines"][s:e + 1]]
        blocks.append({"table": [page, k], "lines": [s, e], "restored": restored, "C": why or "ok"})
    return {"id": chunk["id"], "version": VERSION, "B": "\n".join(B), "C": "\n".join(C), "blocks": blocks,
            "status": status(blocks)}


def status(blocks: list[dict]) -> dict[str, str]:
    """Etat du chunk pour B et pour C : transformé, partiel, repli (ou sans tableau reconnu)."""
    if not blocks:
        return {"B": "sans tableau reconnu", "C": "sans tableau reconnu"}
    found = [b["table"] is not None for b in blocks]
    okc = [b["C"] == "ok" for b in blocks]
    state = lambda xs: "transformé" if all(xs) else "repli" if not any(xs) else "partiel"
    return {"B": state(found), "C": state(okc)}


def ctx_text(context: str, text: str) -> str:
    """Format de l'index ctx (src/index.py) : contexte, ligne vide, texte."""
    return f"{context}\n\n{text}".strip() if context else text
