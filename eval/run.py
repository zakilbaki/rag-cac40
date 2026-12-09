"""Evaluation du retrieval : 6 configurations (BM25, dense, RRF) x (raw, ctx).

Metriques au niveau page, sur les questions qui ont des pages de reference :
- Recall@k : part des questions dont au moins une page de reference
  apparait dans les k premiers chunks (un chunk couvre ses `pages`).
- MRR : moyenne de 1 / rang du premier chunk pertinent (0 si absent du top 20).
- Latence : mediane du temps d'une recherche, en ms.

Pas de filtre par societe : la question seule doit trouver le bon rapport.

Usage :
    python -m eval.run                 # ecrit results/results.md
    python -m eval.run --limit 10      # essai rapide
"""

from __future__ import annotations

import argparse
import json
import statistics
import time
from pathlib import Path

from src.search import search

ROOT = Path(__file__).resolve().parent.parent
FILES = {"claude": ROOT / "eval/questions_claude.jsonl", "user": ROOT / "eval/questions_user.jsonl"}
OUT = ROOT / "results/results.md"
CONFIGS = [(mode, index) for index in ("raw", "ctx") for mode in ("bm25", "dense", "rrf")]
TOP = 20


def load(files: dict[str, Path] = FILES) -> list[dict]:
    """Questions avec au moins une page de reference (les questions sans reponse sont ignorees)."""
    qs = []
    for name, path in files.items():
        for line in path.read_text(encoding="utf-8").splitlines():
            q = json.loads(line)
            if q.get("pages"):
                qs.append({**q, "set": name})
    return qs


def first_rank(hits: list[dict], company: str, gold: list[int]) -> int | None:
    """Rang (a partir de 1) du premier chunk de la bonne societe qui touche une page de reference."""
    gold = set(gold)
    for rank, h in enumerate(hits, start=1):
        pages = set(h.get("pages") or [h["page"]])
        if h["company"] == company and pages & gold:
            return rank
    return None


def recall(ranks: list[int | None], k: int) -> float:
    return sum(r is not None and r <= k for r in ranks) / len(ranks)


def mrr(ranks: list[int | None]) -> float:
    return sum(1 / r for r in ranks if r) / len(ranks)


def run(qs: list[dict], mode: str, index: str) -> tuple[list[int | None], list[float]]:
    ranks, times = [], []
    for q in qs:
        t0 = time.perf_counter()
        hits = search(q["question"], mode=mode, index=index, size=TOP)
        times.append((time.perf_counter() - t0) * 1000)
        ranks.append(first_rank(hits, q["company"], q["pages"]))
    return ranks, times


def table(rows: list[dict]) -> str:
    out = ["| Config | Recall@10 | Recall@20 | MRR | Latence médiane (ms) |", "|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['config']} | {r['r10']:.3f} | {r['r20']:.3f} | {r['mrr']:.3f} | {r['lat']:.0f} |")
    return "\n".join(out)


def report(rows: list[dict], qs: list[dict], by_set: dict[str, dict[str, float]]) -> str:
    n = {s: sum(q["set"] == s for q in qs) for s in FILES}
    sets = "\n".join(
        [f"| Config | Recall@10 Claude ({n['claude']} q) | Recall@10 utilisateur ({n['user']} q) |", "|---|---|---|"]
        + [f"| {c} | {v['claude']:.3f} | {v['user']:.3f} |" for c, v in by_set.items()]
    )
    return f"""# Résultats étape 4 : évaluation du retrieval

{len(qs)} questions avec pages de référence ({n['claude']} écrites par Claude, {n['user']} par l'utilisateur).
Les questions sans réponse dans les rapports sont exclues ici (elles servent à l'étape 5).
Pas de filtre par société. Un chunk compte s'il vient de la bonne société et touche une page de référence.
Recall@k = part des questions avec au moins un chunk pertinent dans le top k. MRR sur le top {TOP}.

{table(rows)}

## Par jeu de questions

{sets}
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--limit", type=int, help="nombre max de questions (essai)")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    qs = load()[: args.limit]
    search("échauffement", mode="dense", index="raw", size=1)  # charge le modele avant de chronometrer
    rows, by_set = [], {}
    for mode, index in CONFIGS:
        name = f"{mode} · {index}"
        ranks, times = run(qs, mode, index)
        rows.append({"config": name, "r10": recall(ranks, 10), "r20": recall(ranks, 20), "mrr": mrr(ranks),
                     "lat": statistics.median(times)})
        by_set[name] = {s: recall([r for r, q in zip(ranks, qs) if q["set"] == s] or [None], 10) for s in FILES}
        print(f"{name:12} R@10 {rows[-1]['r10']:.3f}  R@20 {rows[-1]['r20']:.3f}  MRR {rows[-1]['mrr']:.3f}  "
              f"{rows[-1]['lat']:.0f} ms")
    args.out.write_text(report(rows, qs, by_set), encoding="utf-8")
    print(f"-> {args.out}")


if __name__ == "__main__":
    main()
