"""Extraction page par page des rapports annuels : texte, tableaux, OCR en option.

Usage :
    python -m src.extract                      # les 5 rapports
    python -m src.extract --only safran        # un seul
    python -m src.extract --only safran --ocr  # avec OCR (binaire tesseract requis)

Sortie : data/extracted/<societe>.jsonl, une ligne par page.
"""

import argparse
import json
import re
import sys
import time

import pymupdf

from src.config import EXTRACT_DIR, OCR_MIN_PAGE_RATIO, PDF_DIR, REPORTS


def table_markdown(table) -> str:
    """Rend un tableau en Markdown, avec repli si to_markdown echoue."""
    try:
        md = table.to_markdown()
    except Exception:
        md = ""
    if md.strip():
        return md.strip()
    try:
        rows = ["| " + " | ".join("" if c is None else str(c) for c in row) + " |" for row in table.extract()]
    except Exception:
        return ""
    return "\n".join(rows)


def covered(block_bbox, table_rects) -> bool:
    """Vrai si le bloc de texte est majoritairement dans un tableau deja extrait."""
    rect = pymupdf.Rect(block_bbox)
    area = abs(rect)
    if area <= 0:
        return False
    for t in table_rects:
        if abs(rect & t) / area > 0.5:
            return True
    return False


def ocr_page(page, min_ratio: float) -> str:
    """OCR des images qui couvrent au moins min_ratio de la page."""
    import pytesseract
    from PIL import Image

    page_area = abs(page.rect)
    if page_area <= 0:
        return ""

    big = []
    for info in page.get_images(full=True):
        xref = info[0]
        try:
            rects = page.get_image_rects(xref)
        except Exception:
            continue
        for r in rects:
            if abs(r) / page_area >= min_ratio:
                big.append(r)

    out = []
    for rect in big:
        pix = page.get_pixmap(clip=rect, dpi=300)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        try:
            text = pytesseract.image_to_string(img, lang="fra")
        except Exception as exc:  # tesseract absent ou langue manquante
            raise SystemExit(f"OCR impossible : {exc}")
        if text.strip():
            out.append(text.strip())
    return "\n\n".join(out)


def extract_pdf(path, company: str, year: int, use_ocr: bool) -> list[dict]:
    doc = pymupdf.open(path)
    pages = []
    for i, page in enumerate(doc, start=1):
        try:
            found = page.find_tables(strategy="lines_strict")
            tables_raw = list(found.tables)
        except Exception:
            tables_raw = []

        table_rects = [pymupdf.Rect(t.bbox) for t in tables_raw]
        tables = [md for md in (table_markdown(t) for t in tables_raw) if md]

        parts = []
        for block in page.get_text("blocks", sort=True):
            text = block[4]
            if not text.strip() or covered(block[:4], table_rects):
                continue
            parts.append(re.sub(r"[ \t]+", " ", text).strip())

        ocr = ocr_page(page, OCR_MIN_PAGE_RATIO) if use_ocr else ""

        pages.append(
            {
                "company": company,
                "year": year,
                "page": i,  # page physique du PDF, a partir de 1
                "text": "\n".join(parts),
                "tables": tables,
                "ocr": ocr,
            }
        )
    doc.close()
    return pages


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--only", help="sous-chaine du nom de fichier, pour n'en traiter qu'un")
    ap.add_argument("--ocr", action="store_true", help="active l'OCR Tesseract (fra)")
    args = ap.parse_args()

    EXTRACT_DIR.mkdir(parents=True, exist_ok=True)
    reports = [r for r in REPORTS if not args.only or args.only.lower() in r["file"].lower()]
    if not reports:
        print(f"aucun rapport ne correspond a --only {args.only!r}", file=sys.stderr)
        return 1

    total_pages = 0
    for report in reports:
        path = PDF_DIR / report["file"]
        if not path.exists():
            print(f"manquant : {path.name} (voir data/sources.md)", file=sys.stderr)
            return 1

        start = time.monotonic()
        pages = extract_pdf(path, report["company"], report["year"], args.ocr)

        stem = path.stem + (".ocr" if args.ocr else "")
        out = EXTRACT_DIR / f"{stem}.jsonl"
        with out.open("w", encoding="utf-8") as fh:
            for page in pages:
                fh.write(json.dumps(page, ensure_ascii=False) + "\n")

        n_tables = sum(len(p["tables"]) for p in pages)
        n_ocr = sum(1 for p in pages if p["ocr"])
        chars = sum(len(p["text"]) for p in pages)
        total_pages += len(pages)
        print(
            f"{report['company']:<20} {len(pages):>4} pages  {n_tables:>4} tableaux  "
            f"{n_ocr:>3} pages OCR  {chars // 1000:>5} k car.  {time.monotonic() - start:5.1f}s  -> {out.name}"
        )

    print(f"\ntotal : {total_pages} pages dans {EXTRACT_DIR.relative_to(EXTRACT_DIR.parent.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
