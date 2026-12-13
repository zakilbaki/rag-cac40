"""Representations de recherche des fragments du Parent Store (src/table_store.py), sans embedding.

Pour chaque fragment (titre, en-tete, groupe de lignes) :
    md : le fragment tel quel (Markdown original, aussi la preuve) ;
    B  : comme dans la phase 2 : intitules ColN effaces, lignes et colonnes vides retirees (src/table_repr.b_block) ;
    C  : une ligne par rangee « intitule : colonne = valeur ; ... » (src/table_repr.c_block) ; repli sur B si la
         structure est douteuse (raison gardee).
Fragments trop longs : une representation de plus de BUDGET tokens est coupee en morceaux de recherche (pieces)
qui repetent le titre (et l'en-tete pour md et B), coupes aux frontieres de lignes, puis de cellules (« | » ou
« ; »), puis de mots : aucun nombre n'est coupe. Chaque piece pointe vers le meme chunk_id ; la preuve reste
le fragment original. Un embedding par piece.

    python -m src.table_fragment_repr   # data/tables/fragment_reprs.jsonl, bilan results/table_fragment_repr.md
"""

from __future__ import annotations

import json
from collections import Counter

from . import table_repr as tr
from .config import RESULTS_DIR
from .table_store import BUDGET, OUT_DIR, count

REPRS = ["md", "B", "C"]
RERANK_LIMIT = 512


def split_words(text: str, limit: int, n) -> list[str]:
    out, cur = [], []
    for w in text.split(" "):
        if cur and n(" ".join(cur + [w])) > limit:
            out.append(" ".join(cur))
            cur = []
        cur.append(w)
    return out + ([" ".join(cur)] if cur else [])


def split_line(line: str, limit: int, n) -> list[str]:
    """Une ligne trop longue : coupee entre cellules (« | » puis « ; »), puis entre mots."""
    if n(line) <= limit:
        return [line]
    sep = "|" if line.count("|") > 2 else " ; " if " ; " in line else None
    parts = [p for p in line.split(sep)] if sep else [line]
    if len(parts) == 1:
        return split_words(line, limit, n)
    out, cur = [], ""
    for p in parts:
        cand = cur + sep + p if cur else p
        if cur and n(cand) > limit:
            out.append(cur)
            cand = p
        cur = cand
    out.append(cur)
    return [x for piece in out for x in (split_words(piece, limit, n) if n(piece) > limit else [piece])]


def pieces(prefix: list[str], body: list[str], budget: int = BUDGET, n=count) -> list[str]:
    """Morceaux de recherche : prefixe repete, lignes entieres tant que possible."""
    pre = "\n".join(prefix)
    room = max(budget - n(pre) - 1, 40)  # en-tete enorme : garder au moins 40 tokens de donnees
    lines = [x for ln in body for x in split_line(ln, room, n)]
    out, cur = [], []
    for ln in lines:
        if cur and n("\n".join(cur + [ln])) > room:
            out.append(cur)
            cur = []
        cur.append(ln)
    out.append(cur)
    return ["\n".join([pre] + c) if pre else "\n".join(c) for c in out]


def represent(frag: dict, n=count) -> dict:
    """md, B, C d'un fragment, leurs pieces et leurs longueurs."""
    lines = frag["text"].split("\n")
    title, table = lines[0], lines[1:]
    t = tr.parse("\n".join(table))
    head = [t["lines"][k] for k in t["head"] if k < len(t["lines"])] if not t["issue"] else []
    body = [ln for ln in t["lines"] if ln not in head] if head else t["lines"]
    b_lines, _ = tr.b_block(t, 0, len(t["lines"]) - 1) if not t["issue"] else (t["lines"], 0)
    b_head = [x for x in (tr.b_line(t, k) for k in t["head"] if k < len(t["lines"])) if x is not None] if head else []
    b_body = b_lines[len(b_head):]
    c_lines, why = tr.c_block(t, frag["page_numbers"][0], 0, len(t["lines"]) - 1)
    rep = {"md": ([title] + head, body), "B": ([title] + b_head, b_body)}
    rep["C"] = ([title, c_lines[0]], c_lines[1:]) if c_lines else rep["B"]
    out = {"chunk_id": frag["chunk_id"], "table_id": frag["table_id"], "c_status": "ok" if c_lines else why,
           "reprs": {}}
    for name, (prefix, rows) in rep.items():
        full = "\n".join(prefix + rows)
        ps = pieces(prefix, rows, n=n) if n(full) > BUDGET else [full]
        out["reprs"][name] = {"text": full, "tokens": n(full), "pieces": ps, "piece_tokens": [n(p) for p in ps]}
    return out


def summary(reps: list[dict]) -> str:
    import numpy as np

    L = ["# Représentations de recherche des fragments du Parent Store (sans embedding)", "",
         f"{len(reps)} fragments (`data/tables/fragments.jsonl`). Code : `src/table_fragment_repr.py`. Données : "
         "`data/tables/fragment_reprs.jsonl` (hors git). md = fragment tel quel ; B = ColN effacés, lignes et colonnes vides retirées ; "
         "C = « intitulé : colonne = valeur », repli sur B si la structure est douteuse. Une représentation de "
         f"plus de {BUDGET} tokens est coupée en pièces de recherche (titre et en-tête répétés, coupe entre lignes, "
         "puis entre cellules, puis entre mots : aucun nombre coupé) ; la preuve reste le fragment original.", "",
         "| Représentation | tokens médiane | P90 | max | fragments > 400 | fragments > 512 (reranker) | "
         "pièces (= embeddings) | pièces > 400 |", "|---|---|---|---|---|---|---|---|"]
    for x in REPRS:
        tok = np.array([r["reprs"][x]["tokens"] for r in reps])
        pt = [t for r in reps for t in r["reprs"][x]["piece_tokens"]]
        L.append(f"| {x} | {int(np.median(tok))} | {int(np.percentile(tok, 90))} | {int(tok.max())} | "
                 f"{int((tok > BUDGET).sum())} | {int((tok > RERANK_LIMIT).sum())} | {len(pt)} | "
                 f"{sum(t > BUDGET for t in pt)} |")
    st = Counter(r["c_status"] for r in reps)
    L += ["", f"C transformé : {st['ok']} fragments ({st['ok'] / len(reps):.0%}) ; repli sur B : "
          f"{len(reps) - st['ok']} (" + ", ".join(f"{k} {v}" for k, v in st.most_common() if k != "ok") + ").", "",
          "Les pièces au-dessus de 400 tokens sont celles dont l'en-tête seul dépasse presque le budget "
          "(au moins 40 tokens de données sont gardés par pièce).", "",
          "## Exemple : fragment trop long", ""]
    long = max(reps, key=lambda r: r["reprs"]["C"]["tokens"] if r["c_status"] == "ok" else 0)
    L += [f"`{long['chunk_id']}` : C {long['reprs']['C']['tokens']} tokens → {len(long['reprs']['C']['pieces'])} pièces "
          f"({', '.join(map(str, long['reprs']['C']['piece_tokens']))} tokens).", "", "Première pièce :", "", "````text",
          long["reprs"]["C"]["pieces"][0], "````"]
    return "\n".join(L) + "\n"


def main() -> None:
    frags = [json.loads(x) for x in (OUT_DIR / "fragments.jsonl").read_text(encoding="utf-8").split("\n") if x.strip()]
    reps = [represent(f) for f in frags]
    (OUT_DIR / "fragment_reprs.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in reps),
                                                  encoding="utf-8")
    (RESULTS_DIR / "table_fragment_repr.md").write_text(summary(reps), encoding="utf-8")
    print(f"{len(reps)} fragments -> data/tables/fragment_reprs.jsonl, results/table_fragment_repr.md")


if __name__ == "__main__":
    main()
