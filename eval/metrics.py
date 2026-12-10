"""Metriques de retrieval au niveau page, partagees par les benchmarks.

Un resultat est une liste ordonnee d'identifiants de chunks. Chaque chunk a une
societe et une liste de pages. Un chunk est pertinent pour une question s'il
vient de la bonne societe et touche au moins une page de reference.

- Hit@K     : 1 si au moins un chunk pertinent est dans les K premiers chunks.
- Recall@K  : |pages de reference couvertes par les K premiers chunks| / |pages de reference|.
              Les pages sont dedupliquees ; K compte des chunks, pas des pages.
- MRR@20    : 1 / rang du premier chunk pertinent, 0 s'il n'y en a pas dans le top 20.
- nDCG@K    : gain binaire au niveau chunk, avec deduplication des pages :
              gain(rang i) = 1 si le chunk de rang i apporte au moins une page de
              reference pas encore couverte par les chunks de rang < i, sinon 0.
              DCG@K = somme gain(i) / log2(i + 1).
              IDCG@K = somme_{i=1..min(|pages de reference|, K)} 1 / log2(i + 1)
              (cas ideal : chaque chunk apporte une page nouvelle).
              C'est une variante "page-dedupliquee" : un chunk qui couvre deux pages
              de reference compte une seule fois, donc nDCG peut rester < 1 meme
              quand toutes les pages sont trouvees.
- Mauvaise societe@K : part des K premiers chunks qui viennent d'une autre societe.
- Extrait@K : 1 si un des K premiers chunks de la bonne societe contient l'extrait
              exact (texte normalise). Denominateur : seulement les questions qui
              ont un champ "evidence" (questions ecrites par Claude).
"""

from __future__ import annotations

import math
import re
from itertools import zip_longest

import numpy as np

KS = (1, 3, 5, 10, 20)
TOP = 20


def per_question(top_ids: list[str], q: dict, docs: dict, ks=KS) -> dict:
    gold = set(q["pages"])
    seen: set[int] = set()
    first = None
    dcg = {k: 0.0 for k in ks}
    recall_at: dict[int, float] = {}
    for rank, cid in enumerate(top_ids[: max(ks)], start=1):
        d = docs[cid]
        hit_pages = set(d["pages"]) & gold if d["company"] == q["company"] else set()
        if hit_pages and first is None:
            first = rank
        new = hit_pages - seen
        if new:
            for k in ks:
                if rank <= k:
                    dcg[k] += 1 / math.log2(rank + 1)
        seen |= new
        recall_at[rank] = len(seen) / len(gold)
    out = {}
    last = len(seen) / len(gold)
    for k in ks:
        out[f"recall@{k}"] = recall_at.get(k, last)
        out[f"hit@{k}"] = float(first is not None and first <= k)
        ideal = sum(1 / math.log2(i + 1) for i in range(1, min(len(gold), k) + 1))
        out[f"ndcg@{k}"] = dcg[k] / ideal
    out["mrr@20"] = 1 / first if first and first <= TOP else 0.0
    out["first"] = first
    for k in (5, 10, 20):
        top = top_ids[:k]
        out[f"wrong@{k}"] = sum(docs[c]["company"] != q["company"] for c in top) / len(top) if top else 0.0
    return out


def norm(s: str) -> str:
    s = s.replace("\xa0", " ").replace(" ", " ").replace("’", "'")
    return re.sub(r"\s+", " ", s).lower().strip()


def evidence_hit(top_ids: list[str], q: dict, docs: dict, k: int = 10, field: str = "raw") -> float | None:
    """None si la question n'a pas d'extrait (elle sort du denominateur)."""
    ev = q.get("evidence")
    if not ev:
        return None
    ev = norm(ev)
    return float(any(docs[c]["company"] == q["company"] and ev in norm(docs[c][field]) for c in top_ids[:k]))


def union_topk(a: list[str], b: list[str], each: int = 10, total: int = 20) -> list[str]:
    """a[:each] puis b[:each] sans doublons, complete en alternant a et b jusqu'a `total` chunks.
    Meme budget de candidats que a[:total], pour une comparaison equitable."""
    out: list[str] = []
    for x in a[:each] + b[:each]:
        if x not in out:
            out.append(x)
    rest = [x for pair in zip_longest(a[each:], b[each:]) for x in pair if x is not None]
    for x in rest:
        if len(out) >= total:
            break
        if x not in out:
            out.append(x)
    return out[:total]


def boot_ci(a: list[float], b: list[float], rng: np.random.Generator, n_boot: int = 10_000) -> tuple[float, float, float]:
    """Difference moyenne a - b et IC 95 % par bootstrap apparie (on retire les memes questions)."""
    d = np.asarray(a, dtype=float) - np.asarray(b, dtype=float)
    idx = rng.integers(0, len(d), size=(n_boot, len(d)))
    means = d[idx].mean(axis=1)
    return float(d.mean()), float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))
