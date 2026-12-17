"""Offline dev replay for table geometry, rank fusion and context selection."""
from __future__ import annotations

import argparse
import json
import re
import time
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from statistics import median

import numpy as np

from eval.check_rag_annotations import load
from eval.oracle_causes import fact_units, has_value
from eval.retrieval_proposals import OUT as EXISTING, summarize
from src.companies import detect_companies
from src.config import REPORTS, ROOT
from src.table_repr import cells, clean, is_row, is_value, SEP, YEAR

VARIANTS = ("baseline", "geometry", "fusion", "adaptive", "fixed15")


def candidate_pool(scores):
    """The cache writes the baseline pool first, in RRF order per source."""
    return [(key.rsplit("|", 1)[0], key.rsplit("|", 1)[1], value)
            for key, value in list(scores.items())[:20]]


def rerank(pool, fuse=False):
    if not fuse:
        return sorted(pool, key=lambda x: -x[2])
    by_ce = {item[0]: rank for rank, item in enumerate(rerank(pool))}
    # The general and table candidates come from separate RRF lists.
    # Rank within each retained list, then blend with the shared CE rank.
    source_rank = defaultdict(int)
    scores = {}
    for chunk_id, source, _ in pool:
        rank = source_rank[source]
        source_rank[source] += 1
        scores[chunk_id] = 0.75 / (10 + by_ce[chunk_id]) + 0.25 / (10 + rank)
    return sorted(pool, key=lambda x: -scores[x[0]])


def select(pool, variant):
    ranked = rerank(pool, fuse=variant == "fusion")
    if variant == "adaptive":
        # Score gate requires both an absolute margin above 0.5 and proximity to rank 10.
        threshold = max(0.5, ranked[9][2] - 0.10)
        return ranked[:10] + [item for item in ranked[10:15] if item[2] >= threshold]
    return ranked[:15 if variant == "fixed15" else 10]


def normalized_row(row):
    return tuple(re.sub(r"\s+", " ", clean(cell or "")).strip() for cell in row)


def repeated_years(dates):
    return len(dates) >= 4 and len(set(dates)) < len(dates) and all(YEAR.fullmatch(x) for x in dates)


def geometry_rows(raw, rects):
    """Associate repeated year columns with header text by horizontal containment."""
    for r, line in enumerate(raw[:6]):
        dates = normalized_row(line)[1:]
        if not repeated_years(dates):
            continue
        columns = rects[r][1:]
        if any(box is None for box in columns):
            continue
        labels = []
        for j, box in enumerate(columns):
            midpoint = (box[0] + box[2]) / 2
            group = []
            for h in range(r):
                covering = [(text, span) for text, span in zip(normalized_row(raw[h]), rects[h])
                            if text and span and span[0] <= midpoint < span[2]]
                if len(covering) > 1:
                    break
                if covering:
                    text, span = covering[0]
                    spans = sum(span[0] <= (c[0] + c[2]) / 2 < span[2] for c in columns)
                    if spans > 1 and text not in group:
                        group.append(text)
            if not group:
                break
            labels.append(" ".join([*group, dates[j]]))
        if len(labels) != len(dates) or len(set(labels)) != len(labels):
            continue
        for line in raw[r+1:]:
            norm = normalized_row(line)
            if len(norm) == len(dates) + 1 and norm[0] and any(is_value(x) for x in norm[1:]):
                yield norm, labels, normalized_row(raw[r])[0]
        return


def annotate(text, tables):
    rows = defaultdict(set)
    for row, labels, unit in tables:
        rows[row].add((tuple(labels), unit))
    additions, facts = [], []
    for line in text.splitlines():
        if not is_row(line) or SEP.fullmatch(line.strip()):
            continue
        row = normalized_row(cells(line))
        match = rows.get(row, set())
        if len(match) != 1:
            continue
        labels, unit = next(iter(match))
        if (row, labels, unit) in facts:
            continue
        facts.append((row, labels, unit))
        entries = " | ".join(f"{label} = {value}" for label, value in zip(labels, row[1:]) if value)
        header = f" [table header: {unit}]" if unit else ""
        additions.append(f"{row[0]}: {entries}{header}")
    return ("\n".join(additions), facts)


class Corpus:
    def __init__(self, data):
        import pymupdf

        self.documents = {r["company"]: pymupdf.open(data / "pdfs" / r["file"]) for r in REPORTS}
        self.candidate_pages = set()
        for report in REPORTS:
            path = data / "extracted" / Path(report["file"]).with_suffix(".jsonl")
            with path.open(encoding="utf-8") as pages:
                for line in pages:
                    page = json.loads(line)
                    if any(repeated_years(normalized_row(cells(row))[1:])
                           for table in page["tables"] for row in table.splitlines() if is_row(row)):
                        self.candidate_pages.add((report["company"], page["page"]))
        self.chunks = {}
        with (data / "chunks.jsonl").open(encoding="utf-8") as f:
            for line in f:
                chunk = json.loads(line)
                self.chunks[chunk["id"]] = chunk

    def close(self):
        for doc in self.documents.values():
            doc.close()

    @lru_cache(maxsize=2048)
    def table_rows(self, company, page):
        if (company, page) not in self.candidate_pages:
            return ()
        pdf = self.documents[company][page - 1]
        tables = pdf.find_tables(strategy="lines_strict").tables
        return tuple(row for table in tables for row in geometry_rows(table.extract(), [r.cells for r in table.rows]))

    def enrich(self, chunk):
        if not any(is_row(line) for line in chunk["text"].splitlines()):
            return "", []
        evidence = (row for page in chunk["pages"] for row in self.table_rows(chunk["company"], page))
        return annotate(chunk["text"], evidence)


def measure(ann, hits, supplements):
    got_pages = {p for chunk in hits if chunk["company"] == ann["company"] for p in chunk["pages"]}
    rows = []
    for fact in ann["key_facts"]:
        if not fact["required"]:
            continue
        found = []
        associations = []
        for value, pages in fact_units(fact):
            eligible = [c for c in hits if c["company"] == ann["company"] and set(c["pages"]) & set(pages)]
            found.append(any(has_value(value, c["text"]) for c in eligible))
            associations.append(value is not None and any(
                has_value(value, cell)
                for chunk in eligible
                for row, _, _ in supplements.get(chunk["id"], (None, []))[1]
                for cell in row[1:] if is_value(cell)))
        rows.append({"fact": fact["id"], "page": bool(got_pages & set(fact["evidence_pages"])),
                     "passage": all(found), "units_found": sum(found), "units": len(found),
                     "geometry": all(associations)})
    return rows


def run(data):
    corpus = Corpus(data)
    scores = json.loads((EXISTING / "rerank_scores.json").read_text())
    reference = {}
    with (EXISTING / "selections.jsonl").open() as f:
        for line in f:
            r = json.loads(line)
            if r["variant"] in ("base", "P1b K = 15"):
                reference[r["variant"], r["id"]] = r
    rows = {name: [] for name in VARIANTS}
    geometry_rows_added = []
    try:
        for ann in load():
            qid = ann["id"]
            if qid not in scores:
                continue
            if len(detect_companies(ann["question"])) > 1:
                raise ValueError(f"{qid} needs multi-company candidate reconstruction")
            pool = candidate_pool(scores[qid])
            old = reference["base", qid]
            for name in VARIANTS:
                start = time.perf_counter_ns()
                ids = [r[0] for r in select(pool, name)]
                hits = [corpus.chunks[i] for i in ids]
                extra = {c["id"]: corpus.enrich(c) for c in hits} if name == "geometry" else {}
                chars = sum(len(c["text"]) + (1 + len(extra[c["id"]][0]) if extra.get(c["id"], ("",))[0] else 0)
                            for c in hits)
                latency = (time.perf_counter_ns() - start) / 1e6
                facts = measure(ann, hits, extra)
                if name in ("baseline", "fixed15"):
                    ref = reference["base" if name == "baseline" else "P1b K = 15", qid]
                    if (ids, chars, [f["passage"] for f in facts], [f["page"] for f in facts]) != (
                        ref["ids"], ref["chars"], [f["passage"] for f in ref["facts"]], [f["page"] for f in ref["facts"]]
                    ):
                        raise ValueError(f"Cached replay diverged: {name} {qid}")
                rows[name].append({"id": qid, "level": old["level"], "facts": facts,
                                   "n": len(ids), "chars": chars, "ms": latency, "ids": ids})
                if name == "geometry":
                    for chunk_id, (text, recovered) in extra.items():
                        if recovered:
                            geometry_rows_added.append((qid, chunk_id, len(recovered)))
    finally:
        corpus.close()
    if len(rows["baseline"]) != len(scores):
        raise ValueError("Missing annotated development questions")
    report = {}
    for name, result in rows.items():
        stats = summarize(result, rows["baseline"])
        stats.update(selection_ms_p50=median(r["ms"] for r in result),
                     selection_ms_p95=float(np.percentile([r["ms"] for r in result], 95)),
                     geometry_facts=sum(f["geometry"] for r in result for f in r["facts"]),
                     units_found=sum(f["units_found"] for r in result for f in r["facts"]),
                     units=sum(f["units"] for r in result for f in r["facts"]))
        levels = {}
        for level in sorted({r["level"] for r in result}):
            selected = [r for r in result if r["level"] == level]
            base = [r for r in rows["baseline"] if r["level"] == level]
            deltas = [(a["passage"], b["passage"])
                      for x, y in zip(base, selected) for a, b in zip(x["facts"], y["facts"])]
            levels[level] = summarize(selected, base) | {"n_questions": len(selected),
                "gained": sum(not before and after for before, after in deltas),
                "lost": sum(before and not after for before, after in deltas)}
        report[name] = stats | {"by_level": levels}
    return {"questions": len(scores), "facts": sum(len(r["facts"]) for r in rows["baseline"]),
            "metrics": report, "geometry_chunks": geometry_rows_added, "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    opts = parser.parse_args()
    outcomes = run(opts.data)
    opts.output.write_text(json.dumps(outcomes, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
