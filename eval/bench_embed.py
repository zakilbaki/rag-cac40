"""Benchmark des modeles d'embedding sur le sous-corpus LVMH + Safran.

Isole le modele d'embedding : memes chunks, memes questions, recherche exacte
(cosinus NumPy, pas de HNSW), et BM25 recalcule sur le meme sous-corpus.
Ne touche ni aux index Elasticsearch ni a la pipeline principale
(ES sert seulement, en lecture, a l'analyseur francais pour BM25).
Definitions des metriques : eval/metrics.py.

Usage :
    python -m eval.bench_embed all                      # tout, un modele par sous-processus
    python -m eval.bench_embed bm25
    python -m eval.bench_embed model --name e5-base
    python -m eval.bench_embed report
    python -m eval.bench_embed all --limit-docs 300     # essai rapide

Sorties :
    .cache/bench_embed/*.npy + *.json    embeddings et leurs parametres (hors git)
    results/bench_embed/runs/*.jsonl     top 20 par question et par config
    results/bench_embed/stats/*.json     temps, memoire, disque, troncature, versions
    results/bench_embed/summary.json     metriques agregees + bootstrap
    results/bench_embed/tables.md        tableaux

Cache des embeddings : le nom du fichier contient une empreinte SHA-256 de
(modele, revision, variante, textes du corpus, prefixe, normalisation,
max_seq_length, version de sentence-transformers). Si un seul de ces elements
change, l'empreinte change et les embeddings sont recalcules.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import resource
import statistics
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from eval.bm25 import BM25, analyze, analyze_one
from eval.metrics import KS, TOP, boot_ci, evidence_hit, per_question, union_topk
from eval.run import load as load_questions

ROOT = Path(__file__).resolve().parent.parent
CONTEXTS = ROOT / "data/contexts.jsonl"
CACHE = ROOT / ".cache/bench_embed"
OUT = ROOT / "results/bench_embed"
COMPANIES = ("LVMH", "Safran")
MODELS = {
    "e5-small": "intfloat/multilingual-e5-small",
    "e5-base": "intfloat/multilingual-e5-base",
    "e5-large": "intfloat/multilingual-e5-large",
}
VARIANTS = ("raw", "ctx")
BATCH = 64
SEED = 0
N_BOOT = 10_000
PASSAGE, QUERY = "passage: ", "query: "


# ---------- donnees ----------

def load_corpus(limit: int | None = None) -> list[dict]:
    docs = []
    with CONTEXTS.open(encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if r["company"] in COMPANIES:
                docs.append({"id": r["id"], "company": r["company"], "pages": r.get("pages") or [r["page"]],
                             "raw": r["text"], "ctx": f"{r['context']}\n\n{r['text']}".strip()})
    return docs[:limit] if limit else docs


def questions() -> list[dict]:
    return [q for q in load_questions() if q["company"] in COMPANIES]


def write_run(name: str, qs: list[dict], tops: list[list[int]], docs: list[dict], times: list[dict]) -> None:
    (OUT / "runs").mkdir(parents=True, exist_ok=True)
    with (OUT / "runs" / f"{name}.jsonl").open("w", encoding="utf-8") as fh:
        for q, top, t in zip(qs, tops, times):
            fh.write(json.dumps({"id": q["id"], "top": [docs[i]["id"] for i in top], **t}) + "\n")


def pct(xs: list[float], p: float) -> float:
    return float(np.percentile(xs, p))


def rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1e6 if sys.platform == "darwin" else 1e3)


def mps_mb() -> float | None:
    import torch

    return torch.mps.driver_allocated_memory() / 1e6 if torch.backends.mps.is_available() else None


def cache_key(params: dict, texts: list[str]) -> str:
    h = hashlib.sha256(json.dumps(params, sort_keys=True).encode())
    for t in texts:
        h.update(t.encode("utf-8"))
        h.update(b"\x00")
    return h.hexdigest()[:16]


# ---------- BM25 ----------

def bm25_run(limit_docs: int | None) -> None:
    from src.es import client

    es = client()
    docs, qs = load_corpus(limit_docs), questions()
    analyze_one(es, "chauffe")
    for v in VARIANTS:
        texts = [d[v] for d in docs]
        cache = CACHE / f"bm25_tokens_{v}_{cache_key({'analyzer': 'cac40_raw/text'}, texts)}.json"
        if cache.exists():
            d_tokens = json.loads(cache.read_text())
        else:
            d_tokens = analyze(es, texts)
            CACHE.mkdir(parents=True, exist_ok=True)
            cache.write_text(json.dumps(d_tokens))
        index = BM25(d_tokens)
        tops, times = [], []
        for q in qs:
            t0 = time.perf_counter()
            toks = analyze_one(es, q["question"])  # analyse de la requete comptee dans la latence
            t1 = time.perf_counter()
            tops.append(index.top(toks, TOP))
            t2 = time.perf_counter()
            times.append({"encode_ms": (t1 - t0) * 1000, "search_ms": (t2 - t1) * 1000})
        write_run(f"bm25_{v}", qs, tops, docs, times)
        print(f"bm25 {v}: {len(qs)} questions, {len(docs)} chunks")


# ---------- modeles denses ----------

def snapshot_info(repo: str) -> dict:
    from huggingface_hub import try_to_load_from_cache

    cfg = try_to_load_from_cache(repo, "config.json")
    snap = Path(cfg).parent if isinstance(cfg, str) else None
    size, files = 0, []
    if snap:
        for f in snap.rglob("*"):
            if f.is_file():
                size += f.resolve().stat().st_size
                files.append(str(f.relative_to(snap)))
    return {"revision": snap.name if snap else None, "disk_mb": size / 1e6, "files": sorted(files)}


def embed_params(repo: str, revision: str | None, variant: str, max_len: int) -> dict:
    import sentence_transformers

    return {"model": repo, "revision": revision, "variant": variant, "prefix": PASSAGE, "normalize": True,
            "max_seq_length": max_len, "sentence_transformers": sentence_transformers.__version__}


def model_run(short: str, limit_docs: int | None) -> None:
    import sentence_transformers
    import torch
    import transformers
    from sentence_transformers import SentenceTransformer

    repo = MODELS[short]
    docs, qs = load_corpus(limit_docs), questions()
    t0 = time.perf_counter()
    m = SentenceTransformer(repo)
    load_s = time.perf_counter() - t0
    modules = [type(x).__name__ for x in m]
    pooling = m[1].get_config_dict() if len(m) > 1 else {}
    tok, max_len = m.tokenizer, m.max_seq_length
    snap = snapshot_info(repo)

    def n_tok(texts):
        return [len(ids) for ids in tok(texts, add_special_tokens=True)["input_ids"]]

    q_texts = [f"{QUERY}{q['question']}" for q in qs]
    trunc = {"max_seq_length": max_len, "queries": {"max": max(n_tok(q_texts)), "over": sum(x > max_len for x in n_tok(q_texts))}}

    stats = {"model": repo, "short": short, "load_s": load_s, "modules": modules, "pooling": pooling,
             "normalize": "Normalize" in modules, "device": str(m.device), "dim": m.get_sentence_embedding_dimension(),
             "n_docs": len(docs), "n_questions": len(qs), "batch_size": BATCH, "prefixes": [QUERY, PASSAGE],
             "versions": {"sentence_transformers": sentence_transformers.__version__, "torch": torch.__version__,
                          "transformers": transformers.__version__, "numpy": np.__version__,
                          "python": platform.python_version()},
             "snapshot": snap, "truncation": trunc, "variants": {}}

    for _ in range(3):  # chauffe
        m.encode(f"{QUERY}chauffe", normalize_embeddings=True)
    q_vecs, enc_ms = [], []
    for t in q_texts:  # une requete a la fois, comme en production
        t1 = time.perf_counter()
        q_vecs.append(m.encode(t, normalize_embeddings=True))
        enc_ms.append((time.perf_counter() - t1) * 1000)
    q_vecs = np.asarray(q_vecs, dtype=np.float32)

    CACHE.mkdir(parents=True, exist_ok=True)
    for v in VARIANTS:
        texts = [f"{PASSAGE}{d[v]}" for d in docs]
        lens = n_tok(texts)
        trunc[v] = {"max": max(lens), "over": sum(x > max_len for x in lens), "mean": statistics.mean(lens)}
        params = embed_params(repo, snap["revision"], v, max_len)
        key = cache_key(params, texts)
        path, meta_path = CACHE / f"{short}_{v}_{key}.npy", CACHE / f"{short}_{v}_{key}.json"
        if path.exists() and meta_path.exists():
            emb = np.load(path)
            enc = json.loads(meta_path.read_text())["encoding"] | {"cached": True}
        else:
            t1 = time.perf_counter()
            emb = m.encode(texts, batch_size=BATCH, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
            dt = time.perf_counter() - t1
            np.save(path, emb)
            enc = {"n_docs": len(docs), "encode_s": dt, "docs_per_s": len(docs) / dt, "batch_size": BATCH,
                   "peak_rss_mb": rss_mb(), "mps_driver_mb": mps_mb()}
            meta_path.write_text(json.dumps({"params": params, "key": key, "encoding": enc}, indent=1))
            enc = enc | {"cached": False}
        assert emb.shape == (len(docs), stats["dim"]), emb.shape
        enc["cache_key"] = key
        enc["norm_min_max"] = [float(np.linalg.norm(emb, axis=1).min()), float(np.linalg.norm(emb, axis=1).max())]
        enc["npy_mb"] = path.stat().st_size / 1e6
        enc["float32_mb"] = emb.nbytes / 1e6
        stats["variants"][v] = enc

        tops, times = [], []
        for qv, e_ms in zip(q_vecs, enc_ms):
            t1 = time.perf_counter()
            scores = emb @ qv  # cosinus exact : vecteurs normalises
            top = np.argpartition(-scores, TOP)[:TOP]
            top = top[np.argsort(-scores[top], kind="stable")]
            times.append({"encode_ms": e_ms, "search_ms": (time.perf_counter() - t1) * 1000})
            tops.append([int(i) for i in top])
        write_run(f"{short}_{v}", qs, tops, docs, times)

    # memoire du run courant (sans encodage si tout vient du cache) et memoire mesuree a l'encodage
    stats["peak_rss_mb"], stats["mps_driver_mb"] = rss_mb(), mps_mb()
    stats["encode_peak_rss_mb"] = max(stats["variants"][v].get("peak_rss_mb") or 0 for v in VARIANTS)
    stats["encode_mps_driver_mb"] = max(stats["variants"][v].get("mps_driver_mb") or 0 for v in VARIANTS)
    (OUT / "stats").mkdir(parents=True, exist_ok=True)
    (OUT / "stats" / f"{short}.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False))
    print(f"{short}: dim {stats['dim']}, RSS max {stats['peak_rss_mb']:.0f} Mo, troncature {trunc}")


# ---------- rapport ----------

def report() -> None:
    docs = load_corpus()
    doc_by_id = {d["id"]: d for d in docs}
    qs = questions()
    q_by_id = {q["id"]: q for q in qs}
    configs = [f"bm25_{v}" for v in VARIANTS] + [f"{m}_{v}" for m in MODELS for v in VARIANTS]
    configs = [c for c in configs if (OUT / "runs" / f"{c}.jsonl").exists()]
    res: dict[str, dict] = {}
    tops: dict[str, dict] = {}
    lat: dict[str, dict] = {}
    for c in configs:
        rows = [json.loads(line) for line in (OUT / "runs" / f"{c}.jsonl").open()]
        res[c] = {r["id"]: per_question(r["top"], q_by_id[r["id"]], doc_by_id) for r in rows}
        tops[c] = {r["id"]: r["top"] for r in rows}
        enc = [r["encode_ms"] for r in rows]
        sea = [r["search_ms"] for r in rows]
        tot = [e + s for e, s in zip(enc, sea)]
        lat[c] = {"enc_p50": pct(enc, 50), "enc_p95": pct(enc, 95), "search_p50": pct(sea, 50),
                  "search_p95": pct(sea, 95), "total_p50": pct(tot, 50), "total_p95": pct(tot, 95)}
    ids = [q["id"] for q in qs]
    metrics = [f"hit@{k}" for k in KS] + [f"recall@{k}" for k in KS] + ["mrr@20"] + [f"ndcg@{k}" for k in (5, 10, 20)]

    def agg(c, keep=lambda q: True):
        sel = [i for i in ids if keep(q_by_id[i])]
        return {m: statistics.mean(res[c][i][m] for i in sel) for m in metrics} | {"n": len(sel)}

    ev_ids = [i for i in ids if q_by_id[i].get("evidence")]
    summary = {"n_questions": len(qs), "n_docs": len(docs), "configs": {}, "seed": SEED, "n_boot": N_BOOT,
               "evidence_denominator": len(ev_ids)}
    for c in configs:
        ev = [evidence_hit(tops[c][i], q_by_id[i], doc_by_id, 10) for i in ev_ids]
        summary["configs"][c] = {"all": agg(c), "latency_ms": lat[c], "evidence@10": statistics.mean(ev),
                                 "by_company": {co: agg(c, lambda q, co=co: q["company"] == co) for co in COMPANIES},
                                 "by_set": {s: agg(c, lambda q, s=s: q["set"] == s) for s in ("claude", "user")}}

    rng = np.random.default_rng(SEED)
    main_m = ("hit@10", "recall@10", "mrr@20", "ndcg@10")
    pairs = []
    for v in VARIANTS:
        pairs += [(f"{m}_{v}", f"e5-small_{v}") for m in ("e5-base", "e5-large")]
        pairs += [(f"{m}_{v}", f"bm25_{v}") for m in MODELS]
    pairs += [(f"{c}_ctx", f"{c}_raw") for c in ["bm25", *MODELS]]
    pairs = [(a, b) for a, b in pairs if a in res and b in res]
    summary["bootstrap"] = {f"{a} - {b}": {m: boot_ci([res[a][i][m] for i in ids], [res[b][i][m] for i in ids], rng, N_BOOT)
                                           for m in main_m} for a, b in pairs}

    # Complementarite a budget egal : 20 chunks pour chaque liste.
    hit = lambda c, i: res[c][i]["hit@10"] == 1.0  # noqa: E731
    comp = {}
    for v in VARIANTS:
        b = f"bm25_{v}"
        for m in MODELS:
            c = f"{m}_{v}"
            if c not in res:
                continue
            union = {i: per_question(union_topk(tops[b][i], tops[c][i], 10, 20), q_by_id[i], doc_by_id) for i in ids}
            comp[c] = {"dense_only@10": [i for i in ids if hit(c, i) and not hit(b, i)],
                       "bm25_only@10": [i for i in ids if hit(b, i) and not hit(c, i)],
                       "both_miss@10": [i for i in ids if not hit(b, i) and not hit(c, i)],
                       "bm25_top20": {k: statistics.mean(res[b][i][k] for i in ids) for k in ("hit@20", "recall@20")},
                       "dense_top20": {k: statistics.mean(res[c][i][k] for i in ids) for k in ("hit@20", "recall@20")},
                       "union_10+10": {k: statistics.mean(union[i][k] for i in ids) for k in ("hit@20", "recall@20")},
                       "union_minus_bm25_top20": {k: boot_ci([union[i][k] for i in ids], [res[b][i][k] for i in ids], rng, N_BOOT)
                                                  for k in ("hit@20", "recall@20")}}
    summary["complementarity"] = comp
    diff = {}
    for v in VARIANTS:
        for a, b in (("e5-large", "e5-small"), ("e5-base", "e5-small"), ("e5-large", "e5-base")):
            if f"{a}_{v}" in res and f"{b}_{v}" in res:
                diff[f"{a}_{v} vs {b}_{v}"] = {"gagne": [i for i in ids if hit(f"{a}_{v}", i) and not hit(f"{b}_{v}", i)],
                                               "perd": [i for i in ids if hit(f"{b}_{v}", i) and not hit(f"{a}_{v}", i)]}
    for c in ["bm25", *MODELS]:
        if f"{c}_ctx" in res:
            diff[f"{c}_ctx vs {c}_raw"] = {"gagne": [i for i in ids if hit(f"{c}_ctx", i) and not hit(f"{c}_raw", i)],
                                           "perd": [i for i in ids if hit(f"{c}_raw", i) and not hit(f"{c}_ctx", i)]}
    summary["disagreements_hit@10"] = diff
    summary["per_question"] = {c: {i: {k: res[c][i][k] for k in ("first", "hit@10", "recall@10", "mrr@20")} for i in ids}
                               for c in configs}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    (OUT / "tables.md").write_text(tables(summary, configs), encoding="utf-8")
    print(f"-> {OUT / 'tables.md'}")


def tables(s: dict, configs: list[str]) -> str:
    C = s["configs"]
    f3 = lambda x: f"{x:.3f}"  # noqa: E731
    ci = lambda t: f"{t[0]:+.3f} [{t[1]:+.3f}, {t[2]:+.3f}]"  # noqa: E731
    L = [f"# Benchmark embeddings : LVMH + Safran ({s['n_docs']} chunks, {s['n_questions']} questions)", "",
         "Définitions des métriques (Hit, Recall, nDCG dédupliqué, Extrait) : `eval/metrics.py`.", ""]
    L += ["## Qualité (top K en chunks, pages dédupliquées)", "",
          "| Config | " + " | ".join(f"Hit@{k}" for k in KS) + " | " + " | ".join(f"R@{k}" for k in KS)
          + " | MRR@20 | nDCG@5 | nDCG@10 | nDCG@20 | Extrait@10 |", "|---" * 16 + "|"]
    for c in configs:
        a = C[c]["all"]
        L.append(f"| {c} | " + " | ".join(f3(a[f'hit@{k}']) for k in KS) + " | "
                 + " | ".join(f3(a[f'recall@{k}']) for k in KS) + f" | {f3(a['mrr@20'])} | "
                 + " | ".join(f3(a[f'ndcg@{k}']) for k in (5, 10, 20)) + f" | {f3(C[c]['evidence@10'])} |")
    L.append(f"\nExtrait@10 : part des {s['evidence_denominator']} questions avec extrait exact (questions Claude) "
             "dont un chunk de la bonne société du top 10 contient l'extrait.")
    L += ["", "## Par entreprise et par auteur (Hit@10 / Recall@10 / MRR@20)", "",
          "| Config | LVMH | Safran | Claude | Utilisateur |", "|---|---|---|---|---|"]
    for c in configs:
        cell = lambda a: f"{f3(a['hit@10'])} / {f3(a['recall@10'])} / {f3(a['mrr@20'])}"  # noqa: E731
        L.append(f"| {c} | " + " | ".join(cell(C[c]['by_company'][co]) for co in COMPANIES) + " | "
                 + " | ".join(cell(C[c]['by_set'][x]) for x in ('claude', 'user')) + " |")
    n = {co: C[configs[0]]["by_company"][co]["n"] for co in COMPANIES} | {x: C[configs[0]]["by_set"][x]["n"] for x in ("claude", "user")}
    L.append(f"\nEffectifs : LVMH {n['LVMH']}, Safran {n['Safran']}, Claude {n['claude']}, utilisateur {n['user']}.")
    L += ["", "## Gains vs e5-small et vs BM25 (même variante de texte)", "",
          "| Config | ΔHit@10 vs e5-small | ΔR@10 vs e5-small | ΔMRR vs e5-small | ΔHit@10 vs BM25 | ΔR@10 vs BM25 | ΔMRR vs BM25 |",
          "|---|---|---|---|---|---|---|"]

    def g(a, b, m):
        x, y = C[a]["all"][m], C[b]["all"][m]
        return f"{x - y:+.3f} ({(x - y) / y * 100:+.0f} %)" if y else f"{x - y:+.3f}"
    for c in configs:
        if c.startswith("bm25"):
            continue
        v = c.split("_")[1]
        L.append(f"| {c} | " + " | ".join(g(c, f"e5-small_{v}", m) for m in ("hit@10", "recall@10", "mrr@20")) + " | "
                 + " | ".join(g(c, f"bm25_{v}", m) for m in ("hit@10", "recall@10", "mrr@20")) + " |")
    L += ["", f"## Bootstrap apparié, IC 95 % ({s['n_boot']} tirages, graine {s['seed']})", "",
          "| Comparaison | ΔHit@10 [IC] | ΔR@10 [IC] | ΔMRR@20 [IC] | ΔnDCG@10 [IC] |", "|---|---|---|---|---|"]
    for name, ms in s["bootstrap"].items():
        L.append(f"| {name} | " + " | ".join(ci(t) for t in ms.values()) + " |")
    L += ["", "## Complémentarité BM25 / dense à budget égal (20 chunks)", "",
          "Union 10 + 10 : BM25 top 10 puis dense top 10 sans doublons, complétée en alternant BM25 et dense jusqu'à 20 chunks.", "",
          "| Dense | Dense seul @10 | BM25 seul @10 | Ratées par les deux @10 | Hit@20 BM25 / dense / union | "
          "R@20 BM25 / dense / union | ΔHit@20 union − BM25 [IC] | ΔR@20 union − BM25 [IC] |", "|---|---|---|---|---|---|---|---|"]
    for c, d in s["complementarity"].items():
        L.append(f"| {c} | {len(d['dense_only@10'])} | {len(d['bm25_only@10'])} | {len(d['both_miss@10'])} | "
                 f"{f3(d['bm25_top20']['hit@20'])} / {f3(d['dense_top20']['hit@20'])} / {f3(d['union_10+10']['hit@20'])} | "
                 f"{f3(d['bm25_top20']['recall@20'])} / {f3(d['dense_top20']['recall@20'])} / {f3(d['union_10+10']['recall@20'])} | "
                 f"{ci(d['union_minus_bm25_top20']['hit@20'])} | {ci(d['union_minus_bm25_top20']['recall@20'])} |")
    L += ["", "## Désaccords (Hit@10) : questions gagnées / perdues", "", "| Comparaison | Gagnées | Perdues |", "|---|---|---|"]
    for name, d in s["disagreements_hit@10"].items():
        L.append(f"| {name} | {len(d['gagne'])} : {', '.join(d['gagne'])} | {len(d['perd'])} : {', '.join(d['perd'])} |")
    L += ["", "## Coûts", "",
          "Pour BM25, « encodage requête » = analyse linguistique de la requête par l'analyseur français d'Elasticsearch (appel HTTP local `_analyze`).", "",
          "| Config | Encodage / analyse requête P50 / P95 (ms) | Recherche P50 / P95 (ms) | Total P50 / P95 (ms) |", "|---|---|---|---|"]
    for c in configs:
        t = C[c]["latency_ms"]
        L.append(f"| {c} | {t['enc_p50']:.1f} / {t['enc_p95']:.1f} | {t['search_p50']:.2f} / {t['search_p95']:.2f} | "
                 f"{t['total_p50']:.1f} / {t['total_p95']:.1f} |")
    L += ["", "| Modèle | Dim | Encodage raw (s, chunks/s) | Encodage ctx (s, chunks/s) | RSS max encodage (Mo) | MPS encodage (Mo) | "
          "Poids sur disque (Mo) | Embeddings raw (Mo) | Tokens max doc raw / ctx | Tronqués raw / ctx / requêtes |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for m in MODELS:
        p = OUT / "stats" / f"{m}.json"
        if not p.exists():
            continue
        st = json.loads(p.read_text())
        V, T = st["variants"], st["truncation"]
        e = lambda v: f"{V[v]['encode_s']:.0f} s, {V[v]['docs_per_s']:.0f}/s"  # noqa: E731
        L.append(f"| {m} | {st['dim']} | {e('raw')} | {e('ctx')} | {st['encode_peak_rss_mb']:.0f} | {st['encode_mps_driver_mb']:.0f} | "
                 f"{st['snapshot']['disk_mb']:.0f} | {V['raw']['npy_mb']:.1f} | {T['raw']['max']} / {T['ctx']['max']} | "
                 f"{T['raw']['over']} / {T['ctx']['over']} / {T['queries']['over']} |")
    L.append("\nRSS max encodage : pic mémoire du processus Python qui a encodé le corpus (un modèle par processus). MPS : mémoire allouée par le pilote GPU Apple au même moment.")
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["all", "bm25", "model", "report"])
    ap.add_argument("--name", choices=list(MODELS), help="modele court (avec cmd=model)")
    ap.add_argument("--limit-docs", type=int)
    args = ap.parse_args()
    lim = ["--limit-docs", str(args.limit_docs)] if args.limit_docs else []
    if args.cmd == "bm25":
        bm25_run(args.limit_docs)
    elif args.cmd == "model":
        model_run(args.name, args.limit_docs)
    elif args.cmd == "report":
        report()
    else:
        bm25_run(args.limit_docs)
        for m in MODELS:  # un modele par processus : memoire mesuree proprement, un seul modele charge
            subprocess.run([sys.executable, "-m", "eval.bench_embed", "model", "--name", m, *lim], check=True,
                           cwd=ROOT, env=os.environ | {"PYTHONPATH": str(ROOT)})
        report()


if __name__ == "__main__":
    main()
