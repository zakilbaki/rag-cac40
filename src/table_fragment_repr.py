"""Representation de recherche des fragments du Parent Store (src/table_store.py) et pieces a indexer.

Representation (VERSION) : C (« intitule : colonne = valeur ; ... », src/table_repr.c_block) ; repli sur B
(intitules ColN effaces, lignes et colonnes vides retirees, src/table_repr.b_block) si la structure est douteuse.
Les replis ne sont pas forces : la raison est gardee.

Pieces de recherche (un embedding par piece), au plus BUDGET tokens comptes avec les tokenizers reels de
BGE-M3 et du reranker (le plus grand des deux) :
    - prefixe repete dans chaque piece : titre du fragment, puis titre C ou en-tete Markdown (B) ;
    - lignes entieres tant que possible ;
    - ligne trop longue, coupee entre cellules en gardant l'association : chaque morceau reprend l'intitule de
      la ligne (« intitule : colonne = valeur ; ... ») ; pour B, les cellules deviennent « colonne = valeur »
      avec les intitules de l'en-tete quand le nombre de colonnes correspond ;
    - valeur seule trop longue : coupee entre « atomes » (mots, nombres avec espaces, signe, parentheses et
      unite proteges), avec l'intitule et la colonne repetes ;
    - cas sans association possible (pas d'en-tete utilisable, en-tete trop long) : signale dans `flags`.
Controle : chaque nombre du corps de la representation se retrouve intact dans au moins une piece.
Preuve : le texte original du fragment (data/tables/fragments.jsonl) n'est jamais modifie.

    python -m src.table_fragment_repr   # data/tables/fragment_pieces.jsonl, bilan results/table_fragment_repr.md
"""

from __future__ import annotations

import json
import re
from collections import Counter
from functools import lru_cache

from . import table_repr as tr
from .config import BGEM3_MODEL, BGEM3_REVISION, RERANK_MODEL, RERANK_REVISION, RESULTS_DIR
from .table_store import BUDGET, OUT_DIR

VERSION = "frag-v2"
MIN_ROOM = 40  # tokens de donnees gardes par piece, meme si le prefixe est long
UNITS = r"(?:\s?(?:%|€|M€|Md€|k€|\$|M\$|pts?|pb|x))?"
NUM = (r"(?:[-+−–]\s?)?\(?[-+−–]?\d{1,3}(?:[   ]\d{3})+(?:[.,]\d+)?\)?" + UNITS +
       r"|(?:[-+−–]\s?)?\(?[-+−–]?\d+(?:[.,]\d+)?\)?" + UNITS)
ATOM = re.compile(rf"(?:{NUM})(?=\s|$|[;|,)])|\S+")
NUMBER = re.compile(r"\d{1,3}(?:[   ]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?")


@lru_cache(maxsize=1)
def tokenizers():
    from transformers import AutoTokenizer

    return (AutoTokenizer.from_pretrained(BGEM3_MODEL, revision=BGEM3_REVISION),
            AutoTokenizer.from_pretrained(RERANK_MODEL, revision=RERANK_REVISION))


def count(text: str) -> int:
    """Tokens du texte pour l'embedding BGE-M3 et pour le reranker (le plus grand des deux)."""
    return max(len(t.encode(text, add_special_tokens=False)) for t in tokenizers())


# ---------- decoupage ----------

def split_atoms(text: str, room: int, n) -> list[str]:
    """Coupe entre atomes (mots, nombres proteges), en gardant le texte original de chaque morceau."""
    spans = [m.span() for m in ATOM.finditer(text)]
    out, start, last = [], None, None
    for s, e in spans:
        if start is not None and n(text[start:e]) > room:
            out.append(text[start:last])
            start = None
        if start is None:
            start = s
        last = e
    if start is not None:
        out.append(text[start:last])
    return out


def pairs_of(line: str) -> tuple[str, list[str]] | None:
    """« intitule : a = 1 ; b = 2 » -> ("intitule", ["a = 1", "b = 2"])."""
    if " : " not in line:
        return None
    name, rest = line.split(" : ", 1)
    return name, rest.split(" ; ")


def b_pairs(row: str, labels: list[str] | None) -> tuple[str, list[str]] | None:
    """Ligne Markdown -> (intitule, ["colonne = valeur", ...]) si l'en-tete a le meme nombre de colonnes."""
    cs = [tr.clean(c) for c in tr.cells(row)] if tr.is_row(row) else None
    if not cs or not labels or len(labels) != len(cs):
        return None
    return cs[0], [f"{lab} = {v}" if lab else v for lab, v in zip(labels[1:], cs[1:]) if v]


def split_line(line: str, room: int, n, labels: list[str] | None, flags: list[str]) -> list[str]:
    """Une ligne trop longue en morceaux qui gardent l'association intitule / colonne / valeur."""
    if n(line) <= room:
        return [line]
    pr = pairs_of(line) if not tr.is_row(line) else b_pairs(line, labels)
    if pr is None:
        flags.append("ligne longue sans en-tête utilisable : association colonne perdue")
        return split_atoms(line, room, n)
    name, pairs = pr
    head = f"{name} : "
    out, cur = [], []
    for p in pairs:
        if n(head + p) > room:  # valeur seule trop longue : intitule et colonne repetes
            if cur:
                out.append(head + " ; ".join(cur))
                cur = []
            col, _, val = p.partition(" = ") if " = " in p else ("", "", p)
            pre = head + (f"{col} = " if val else "")
            out += [pre + x for x in split_atoms(val or p, max(room - n(pre), 5), n)]
            flags.append("valeur longue coupée (intitulé et colonne répétés)")
            continue
        if cur and n(head + " ; ".join(cur + [p])) > room:
            out.append(head + " ; ".join(cur))
            cur = []
        cur.append(p)
    if cur:
        out.append(head + " ; ".join(cur))
    return out


def pieces(prefix: list[str], body: list[str], labels: list[str] | None = None, budget: int = BUDGET,
           n=count) -> tuple[list[str], list[str]]:
    """Pieces de recherche (prefixe repete, lignes entieres si possible) et signalements."""
    flags: list[str] = []
    pre = "\n".join(prefix)
    if n(pre) > budget - MIN_ROOM:
        flags.append("en-tête trop long : réduit au titre dans les pièces")
        pre = prefix[0]
    room = max(budget - n(pre) - 1, MIN_ROOM)
    lines = [x for ln in body for x in split_line(ln, room, n, labels, flags)]
    out, cur = [], []
    for ln in lines:
        if cur and n("\n".join(cur + [ln])) > room:
            out.append(cur)
            cur = []
        cur.append(ln)
    out.append(cur)
    return [f"{pre}\n" + "\n".join(c) if c else pre for c in out], list(dict.fromkeys(flags))


def numbers(text: str) -> list[str]:
    return [m.group(0) for m in NUMBER.finditer(text)]


# ---------- representation ----------

def represent(frag: dict, n=count) -> dict:
    lines = frag["text"].split("\n")
    title, table = lines[0], lines[1:]
    t = tr.parse("\n".join(table))
    last = len(t["lines"]) - 1
    c_lines, why = tr.c_block(t, frag["page_numbers"][0], 0, last)
    if c_lines:
        kind, prefix, body, labels = "C", [title, c_lines[0]], c_lines[1:], None
    else:
        b_lines = tr.b_block(t, 0, last)[0] if not t["issue"] else list(t["lines"])
        nh = sum(1 for k in t["head"] if k < len(t["lines"])) if not t["issue"] else 0
        b_head = b_lines[:nh] if nh and len(b_lines) >= nh else []
        kind, prefix, body = "B", [title] + b_head, b_lines[len(b_head):]
        first = next((ln for ln in b_head if tr.is_row(ln) and not tr.SEP.fullmatch(ln)), None)
        labels = (t["labels"] if t["labels"] and not t["issue"] else
                  [tr.clean(c) for c in tr.cells(first)] if first else None)
    text = "\n".join(prefix + body)
    if n(text) <= BUDGET:
        ps, flags = [text], []
    else:
        ps, flags = pieces(prefix, body, labels, n=n)
    joined = "\n".join(ps)
    lost = [x for x in numbers("\n".join(body)) if x not in joined]
    if lost:
        flags.append(f"nombres absents des pièces : {len(lost)}")
    return {"chunk_id": frag["chunk_id"], "table_id": frag["table_id"], "version": VERSION, "type": kind,
            "c_status": "ok" if c_lines else why, "text": text, "tokens": n(text), "flags": flags,
            "pieces": [{"piece_id": f"{frag['chunk_id']}-p{k}", "text": p, "tokens": n(p)} for k, p in enumerate(ps)]}


# ---------- bilan ----------

def summary(reps: list[dict]) -> str:
    import numpy as np

    pt = np.array([p["tokens"] for r in reps for p in r["pieces"]])
    tok = np.array([r["tokens"] for r in reps])
    kinds = Counter(r["type"] for r in reps)
    flags = Counter(f.split(" : ")[0] if f.startswith("nombres") else f for r in reps for f in r["flags"])
    why = Counter(r["c_status"] for r in reps if r["c_status"] != "ok")
    split = [r for r in reps if len(r["pieces"]) > 1]
    L = ["# Pièces de recherche des fragments du Parent Store", "",
         f"Version `{VERSION}`. {len(reps)} fragments. Représentation C, repli sur B. Longueurs comptées avec les "
         "tokenizers réels de BGE-M3 et du reranker (identiques sur ce corpus ; le plus grand des deux est retenu). "
         "Code : `src/table_fragment_repr.py` ; données : `data/tables/fragment_pieces.jsonl` (hors git).", "",
         f"- Type : C {kinds['C']} ({kinds['C'] / len(reps):.0%}), B {kinds['B']} ; raisons du repli : "
         + ", ".join(f"{k} {v}" for k, v in why.most_common()) + ".",
         f"- Représentation : tokens médiane {int(np.median(tok))}, P90 {int(np.percentile(tok, 90))}, max {int(tok.max())} ; "
         f"> {BUDGET} : {int((tok > BUDGET).sum())} fragments, découpés en pièces.",
         f"- Pièces (= futurs embeddings) : **{len(pt)}** ; médiane {int(np.median(pt))}, max {int(pt.max())} tokens ; "
         f"> {BUDGET} : {int((pt > BUDGET).sum())}.",
         "- Signalements : " + (", ".join(f"{k} {v}" for k, v in flags.most_common()) or "aucun") + ".",
         f"- Fragments découpés : {len(split)}.", ""]
    ex = max((r for r in split if r["type"] == "C"), key=lambda r: len(r["pieces"]), default=None)
    if ex:
        L += [f"Exemple : `{ex['chunk_id']}`, {ex['tokens']} tokens → {len(ex['pieces'])} pièces. Deux premières :", "",
              "````text", ex["pieces"][0]["text"], "````", "", "````text", ex["pieces"][1]["text"], "````"]
    return "\n".join(L) + "\n"


def main() -> None:
    frags = [json.loads(x) for x in (OUT_DIR / "fragments.jsonl").read_text(encoding="utf-8").split("\n") if x.strip()]
    reps = [represent(f) for f in frags]
    (OUT_DIR / "fragment_pieces.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in reps),
                                                   encoding="utf-8")
    (RESULTS_DIR / "table_fragment_repr.md").write_text(summary(reps), encoding="utf-8")
    print(f"{len(reps)} fragments, {sum(len(r['pieces']) for r in reps)} pièces -> data/tables/fragment_pieces.jsonl")


if __name__ == "__main__":
    main()
