"""Relit les fichiers rendus par ChatGPT et ecrit data/contexts.jsonl.

Lit tous les fichiers de data/chatgpt/<societe>/reponses/, dans n'importe
quel ordre. Une ligne utile ressemble a "chunk 437 : contexte" (gras,
tirets ou puces Markdown toleres). En cas de doublon, la premiere gagne.

Usage :
    python -m src.chatgpt_import                  # LVMH
    python -m src.chatgpt_import --company Safran --lots 20
"""

from __future__ import annotations

import argparse
import json
import re

from .chatgpt_export import OUT_DIR, load, slug, split, write_lot
from .config import CONTEXTS_PATH

# "chunk 437 : ...", "**chunk 437** : ...", "- Chunk 437 - ...", "| chunk 437 | ... |"
LINE = re.compile(
    r"^[\s>*\-|#]*chunk\s*(\d+)\s*\**\s*[:\-–|]\s*(.+?)\s*\|?\s*$", re.IGNORECASE
)
NUM = re.compile(r"\d[\d   .,]*")


def parse(text: str) -> dict[int, str]:
    found: dict[int, str] = {}
    for line in text.splitlines():
        m = LINE.match(line)
        if m and m.group(2).strip():
            found.setdefault(int(m.group(1)), m.group(2).strip())
    return found


def invented(context: str, chunk: str, year: int) -> bool:
    """Vrai si le contexte cite un nombre (2 chiffres ou plus) absent du chunk.

    L'exercice du rapport est autorise : la consigne demande de le citer.
    """
    norm = lambda s: re.sub(r"[   .,]", "", s)
    known = {norm(m.group()) for m in NUM.finditer(chunk)} | {str(year)}
    return any(
        len(norm(m.group())) >= 2 and norm(m.group()) not in known
        for m in NUM.finditer(context)
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--company", default="LVMH")
    ap.add_argument("--lots", type=int, help="meme valeur qu'a l'export (defaut : environ 105 chunks par lot)")
    args = ap.parse_args()

    chunks = load(args.company)
    folder = OUT_DIR / slug(args.company)
    files = sorted(p for p in (folder / "reponses").glob("*") if p.is_file())
    if not files:
        raise SystemExit(f"aucun fichier dans {folder.name}/reponses/")

    found: dict[int, str] = {}
    for path in files:
        for n, ctx in parse(path.read_text(encoding="utf-8", errors="replace")).items():
            found.setdefault(n, ctx)
    unknown = sorted(n for n in found if not 1 <= n <= len(chunks))
    found = {n: v for n, v in found.items() if 1 <= n <= len(chunks)}

    # On garde les contextes des autres societes deja presents dans le fichier.
    others = []
    if CONTEXTS_PATH.exists():
        others = [
            r
            for r in map(json.loads, CONTEXTS_PATH.open(encoding="utf-8"))
            if r["company"] != args.company
        ]
    with CONTEXTS_PATH.open("w", encoding="utf-8") as fh:
        for r in others:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        for n, chunk in enumerate(chunks, 1):
            if n in found:
                fh.write(json.dumps({**chunk, "context": found[n]}, ensure_ascii=False) + "\n")

    bad = sum(
        invented(v, chunks[n - 1]["text"], chunks[n - 1]["year"]) for n, v in found.items()
    )

    # Un lot sans aucune reponse n'est pas encore fait ; un lot entame mais
    # incomplet, c'est ChatGPT qui a saute ou abrege.
    lots = split(len(chunks), args.lots or -(-len(chunks) // 105))
    complete = [k for k, r in enumerate(lots, 1) if all(n in found for n in r)]
    todo = [k for k, r in enumerate(lots, 1) if not any(n in found for n in r)]
    holes = [n for r in lots if any(x in found for x in r) for n in r if n not in found]

    print(f"{len(files)} fichiers lus, {len(found)} / {len(chunks)} contextes pour {args.company}")
    print(f"lots complets {len(complete)} / {len(lots)}" + (f", à faire : {', '.join(f'lot_{k:02d}' for k in todo)}" if todo else ""))
    if found:
        print(f"chiffres absents du chunk : {bad} ({100 * bad / len(found):.1f} %)")
    if unknown:
        print(f"{len(unknown)} numéros hors limites ignorés, ex. {unknown[:5]}")

    (folder / "lot_manquants.md").unlink(missing_ok=True)
    if holes:
        write_lot(folder / "lot_manquants.md", chunks, holes, "contextes_manquants.md")
        print(f"{len(holes)} chunks sautés -> lot_manquants.md à renvoyer")
    if len(found) == len(chunks):
        print("complet")


if __name__ == "__main__":
    main()
