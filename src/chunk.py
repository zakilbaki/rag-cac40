"""Decoupage des pages extraites en chunks d'environ 400 tokens e5.

Usage :
    python -m src.chunk

Entree  : data/extracted/*.jsonl (sortie de src.extract)
Sortie  : data/chunks.jsonl, une ligne par chunk.

Chaque chunk garde : societe, annee, pages couvertes, presence d'un tableau.
Le compte de tokens utilise le tokenizer de multilingual-e5-small, dont la
fenetre est de 512 tokens : d'ou 400 plutot que les 600 d'usage courant.
"""

import json
import sys
from collections import Counter

from transformers import AutoTokenizer

from src.config import CHUNK_TOKENS, CHUNKS_PATH, EMBED_MODEL, EXTRACT_DIR, OVERLAP_TOKENS, REPORTS


def page_units(page: dict) -> list[dict]:
    """Une page devient une suite de paragraphes et de tableaux."""
    units = []
    for para in page["text"].split("\n"):
        if para.strip():
            units.append({"page": page["page"], "text": para.strip(), "is_table": False})
    for table in page["tables"]:
        units.append({"page": page["page"], "text": table, "is_table": True})
    if page.get("ocr"):
        units.append({"page": page["page"], "text": page["ocr"], "is_table": False})
    return units


def split_oversized(unit: dict, tokenizer, limit: int) -> list[dict]:
    """Coupe une unite plus longue que la fenetre, par lignes puis par tokens."""
    n = len(tokenizer.encode(unit["text"], add_special_tokens=False))
    if n <= limit:
        return [unit]

    lines = [ln for ln in unit["text"].split("\n") if ln.strip()]
    if len(lines) > 1:
        out = []
        for line in lines:
            out.extend(split_oversized({**unit, "text": line}, tokenizer, limit))
        return out

    ids = tokenizer.encode(unit["text"], add_special_tokens=False)
    return [
        {**unit, "text": tokenizer.decode(ids[i : i + limit])}
        for i in range(0, len(ids), limit)
    ]


def pack(units: list[dict], counts: list[int], company: str, year: int) -> list[dict]:
    """Regroupe les unites en chunks, avec recouvrement par unites completes."""
    chunks = []
    start = 0
    while start < len(units):
        # On ajoute des unites tant qu'on ne depasse pas la cible, et au moins
        # une : depasser mettrait le chunk hors de la fenetre de 512 tokens d'e5.
        end, total = start, 0
        while end < len(units):
            if end > start and total + counts[end] > CHUNK_TOKENS:
                break
            total += counts[end]
            end += 1

        window = units[start:end]
        pages = sorted({u["page"] for u in window})
        chunks.append(
            {
                "id": f"{company}-{year}-{len(chunks):05d}".replace(" ", "_"),
                "company": company,
                "year": year,
                "page": pages[0],
                "pages": pages,
                "has_table": any(u["is_table"] for u in window),
                "n_tokens": total,
                "text": "\n".join(u["text"] for u in window),
            }
        )

        if end >= len(units):
            break

        # Recule d'assez d'unites pour couvrir le recouvrement demande.
        back, overlap = end, 0
        while back > start + 1 and overlap < OVERLAP_TOKENS:
            back -= 1
            overlap += counts[back]
        start = back
    return chunks


def main() -> int:
    if not EXTRACT_DIR.exists():
        print("data/extracted/ est vide : lancer d'abord python -m src.extract", file=sys.stderr)
        return 1

    tokenizer = AutoTokenizer.from_pretrained(EMBED_MODEL)
    all_chunks = []

    for report in REPORTS:
        path = EXTRACT_DIR / f"{report['file'].replace('.pdf', '')}.jsonl"
        if not path.exists():
            print(f"manquant : {path.name} (lancer src.extract)", file=sys.stderr)
            return 1

        units = []
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                units.extend(page_units(json.loads(line)))

        sized = []
        for unit in units:
            sized.extend(split_oversized(unit, tokenizer, CHUNK_TOKENS))

        counts = [
            len(ids)
            for ids in tokenizer([u["text"] for u in sized], add_special_tokens=False)["input_ids"]
        ]

        chunks = pack(sized, counts, report["company"], report["year"])
        all_chunks.extend(chunks)

        lengths = [c["n_tokens"] for c in chunks]
        print(
            f"{report['company']:<20} {len(chunks):>5} chunks  "
            f"median {sorted(lengths)[len(lengths) // 2]:>3} tokens  "
            f"max {max(lengths):>3}  {sum(c['has_table'] for c in chunks):>4} avec tableau"
        )

    CHUNKS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CHUNKS_PATH.open("w", encoding="utf-8") as fh:
        for chunk in all_chunks:
            fh.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    per_company = Counter(c["company"] for c in all_chunks)
    over = sum(1 for c in all_chunks if c["n_tokens"] > 512)
    print(f"\ntotal : {len(all_chunks)} chunks -> data/chunks.jsonl")
    print(f"au-dela de 512 tokens : {over}")
    print("  " + "  ".join(f"{k}={v}" for k, v in per_company.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
