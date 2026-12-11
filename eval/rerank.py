"""Evaluation du reranking (cross-encoder) au-dessus de BM25, BGE-M3 et RRF.

Grille :
    recherche   bm25, bge-m3 (dense seul, cosinus exact), rrf (BM25 top 100 + BGE-M3 top 100, k = 60)
    texte       raw (chunk seul) ou ctx (contexte LLM + chunk) ; le reranker lit le meme texte que l'index
    reranker    aucun, bge-reranker-base, bge-reranker-v2-m3 (max 512 tokens chacun)
    profondeur  20, 50, 100 candidats reranges ; on garde ensuite le top 20
Requetes : 178 questions originales + 534 reformulations (eval/questions_paraphrases.jsonl).
Embeddings BGE-M3 et tokens BM25 : caches existants (eval/robustness.py, eval/ablation_ctx.py).
Rien n'est modifie dans la pipeline ni dans les index (ES sert seulement a _analyze).

Usage :
    python -m eval.rerank cands                    # listes top 100 + latence de recherche
    python -m eval.rerank score --model base       # scores du reranker (reprend la ou il s'est arrete)
    python -m eval.rerank latency --model base     # latence du reranking par profondeur (50 questions)
    python -m eval.rerank run                      # metriques, IC, tableaux
Option --sample : echantillon stratifie de 40 questions originales (4 par societe et par auteur)
avec leurs reformulations, profondeurs 20 et 50 seulement ; sorties dans results/rerank_s40/.
Option --rrf : toutes les questions, candidats RRF seuls, profondeurs 20 et 50 ; sorties dans results/rerank_rrf/.
"""

from __future__ import annotations

import argparse
import json
import random
import statistics
import time
from pathlib import Path

import numpy as np

from eval.ablation_ctx import cached_analyze, load_docs
from eval.bench_embed import snapshot_info
from eval.bm25 import BM25, analyze_one
from eval.metrics import KS, TOP, boot_ci, per_question
from eval.robustness import CACHE as EMB_CACHE, OUT as ROB_OUT, doc_text, per_orig, queries, rrf, topk

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache/rerank"
OUT = ROOT / "results/rerank"
RERANKERS = {"base": "BAAI/bge-reranker-base", "v2m3": "BAAI/bge-reranker-v2-m3"}
RETRIEVERS = ("bm25", "bge-m3", "rrf")
VARIANTS = ("raw", "ctx")
DEPTHS = (20, 50, 100)
MAXD = max(DEPTHS)
MAX_LEN = 512
BATCH = 32
TYPE_ORDER = ("orig", "concept", "syn", "syntax")  # ordre de scoring : un arret laisse des types complets
N_LAT = 50
SEED = 0
N_BOOT = 10_000
MAIN = ("hit@1", "hit@5", "hit@10", "recall@10", "mrr@20", "ndcg@10")
N_SAMPLE = 40
# perimetre courant ; set_sample() le restreint a l'echantillon
SCOPE = {"depths": DEPTHS, "oids": None, "out": OUT, "suffix": "", "retrievers": RETRIEVERS}


def sample_oids() -> list[str]:
    """40 questions originales : 4 par (societe, auteur), tirees avec une graine fixe."""
    cells: dict[tuple, list[str]] = {}
    for q in queries():
        if q["type"] == "orig":
            cells.setdefault((q["orig"]["company"], q["orig"]["set"]), []).append(q["orig"]["id"])
    per = N_SAMPLE // len(cells)
    assert per * len(cells) == N_SAMPLE and all(len(v) >= per for v in cells.values())
    rng = random.Random(SEED)
    return sorted(o for k in sorted(cells) for o in rng.sample(sorted(cells[k]), per))


def set_sample() -> None:
    SCOPE.update(depths=(20, 50), oids=sample_oids(), out=ROOT / "results/rerank_s40", suffix="_s40")


def set_rrf() -> None:
    """Toutes les questions, candidats RRF seuls, profondeurs 20 et 50 ; latence reprise de l'echantillon (memes candidats RRF)."""
    SCOPE.update(depths=(20, 50), out=ROOT / "results/rerank_rrf", suffix="_s40", retrievers=("rrf",))


def scoped_queries() -> list[dict]:
    qs = queries()
    return qs if SCOPE["oids"] is None else [q for q in qs if q["orig"]["id"] in set(SCOPE["oids"])]


# ---------- candidats ----------

def cands() -> None:
    from src.es import client

    es = client()
    docs = load_docs()
    ids = [d["id"] for d in docs]
    qs = queries()
    chunk = cached_analyze(es, "chunk", [d["raw"] for d in docs])
    ctx = cached_analyze(es, "context", [d["context"] for d in docs])
    bm = {"raw": BM25(chunk), "ctx": BM25([a + b for a, b in zip(ctx, chunk)])}
    analyze_one(es, "chauffe")
    q_tok, a_ms = [], []
    for q in qs:
        t0 = time.perf_counter()
        q_tok.append(analyze_one(es, q["text"]))
        a_ms.append((time.perf_counter() - t0) * 1000)
    qmeta = json.loads((EMB_CACHE / "q_bge-m3.json").read_text())
    assert qmeta["qids"] == [q["qid"] for q in qs], "requetes BGE-M3 perimees : relancer eval.robustness encode"
    qv = np.load(EMB_CACHE / "q_bge-m3.npy")
    info = json.loads((ROB_OUT / "stats" / "bge-m3.json").read_text())

    lists: dict[str, dict[str, list[str]]] = {}
    lat: dict[str, list[float]] = {}
    for v in VARIANTS:
        b, d, r = f"bm25_{v}", f"bge-m3_{v}", f"rrf_{v}"
        emb = np.load(EMB_CACHE / info["variants"][v]["file"])
        for n in (b, d, r):
            lists[n], lat[n] = {}, []
        for q, qt, ams, vec, ems in zip(qs, q_tok, a_ms, qv, qmeta["encode_ms"]):
            t0 = time.perf_counter()
            lists[b][q["qid"]] = [ids[i] for i in bm[v].top(qt, MAXD)]
            lat[b].append(ams + (time.perf_counter() - t0) * 1000)
            t0 = time.perf_counter()
            lists[d][q["qid"]] = [ids[i] for i in topk(emb @ vec, MAXD)]
            lat[d].append(ems + (time.perf_counter() - t0) * 1000)
            t0 = time.perf_counter()
            lists[r][q["qid"]] = rrf([lists[b][q["qid"]], lists[d][q["qid"]]])[:MAXD]
            lat[r].append(lat[b][-1] + lat[d][-1] + (time.perf_counter() - t0) * 1000)
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / "cands.json").write_text(json.dumps({"qids": [q["qid"] for q in qs], "lists": lists, "latency_ms": lat}))
    for v in VARIANTS:
        for dep in DEPTHS:
            n = sum(len(set().union(*(lists[f"{x}_{v}"][q["qid"]][:dep] for x in RETRIEVERS))) for q in qs)
            print(f"{v} profondeur {dep} : {n} paires uniques")


def load_cands() -> dict:
    return json.loads((CACHE / "cands.json").read_text())


def needed(C: dict, qid: str, v: str, depth: int = MAXD) -> list[str]:
    seen: dict[str, None] = {}
    for x in SCOPE["retrievers"]:
        for d in C["lists"][f"{x}_{v}"][qid][:depth]:
            seen.setdefault(d)
    return list(seen)


# ---------- reranker ----------

def load_model(short: str):
    import torch
    from sentence_transformers import CrossEncoder

    return CrossEncoder(RERANKERS[short], max_length=MAX_LEN, device="mps" if torch.backends.mps.is_available() else "cpu",
                        model_kwargs={"torch_dtype": torch.float16})


def score(short: str) -> None:
    """Score toutes les paires (requete, candidat) une fois ; reprise possible (une ligne par requete et variante)."""
    m = load_model(short)
    docs = {d["id"]: d for d in load_docs()}
    C = load_cands()
    qs = sorted(scoped_queries(), key=lambda q: TYPE_ORDER.index(q["type"]))
    path = CACHE / f"scores_{short}.jsonl"
    have = load_scores(short)
    depth = max(SCOPE["depths"])
    todo = []
    for q in qs:
        for v in VARIANTS:
            miss = [d for d in needed(C, q["qid"], v, depth) if d not in have.get((q["qid"], v), {})]
            if miss:
                todo.append((q, v, miss))
    tok = m.tokenizer
    n_pairs = n_trunc = 0
    t_start = time.perf_counter()
    with path.open("a", encoding="utf-8") as fh:
        for i, (q, v, cand) in enumerate(todo, 1):
            pairs = [(q["text"], doc_text(docs[d], v)) for d in cand]
            lens = tok([p[0] for p in pairs], [p[1] for p in pairs], add_special_tokens=True)["input_ids"]
            n_trunc += sum(len(x) > MAX_LEN for x in lens)
            s = m.predict(pairs, batch_size=BATCH, show_progress_bar=False)
            fh.write(json.dumps({"qid": q["qid"], "v": v, "scores": dict(zip(cand, map(float, s)))}) + "\n")
            fh.flush()
            n_pairs += len(pairs)
            if i % 20 == 0 or i == len(todo):
                el = time.perf_counter() - t_start
                print(f"{short} {i}/{len(todo)} ({q['type']}) {n_pairs / el:.1f} paires/s, "
                      f"reste ~{(len(todo) - i) * el / i / 60:.0f} min, tronquees {n_trunc}/{n_pairs}", flush=True)
    meta = {"model": RERANKERS[short], **snapshot_info(RERANKERS[short]), "max_length": MAX_LEN, "dtype": "float16",
            "device": str(m.model.device), "batch_size": BATCH}
    mp = CACHE / f"scores_{short}.meta.json"
    old = json.loads(mp.read_text()) if mp.exists() else {}
    meta["truncated_pairs"] = old.get("truncated_pairs", 0) + n_trunc
    meta["scored_pairs"] = old.get("scored_pairs", 0) + n_pairs
    mp.write_text(json.dumps(meta, indent=1))


def latency(short: str) -> None:
    """Latence du seul reranking, une requete a la fois (candidats RRF), apres un passage de chauffe."""
    m = load_model(short)
    docs = {d["id"]: d for d in load_docs()}
    C = load_cands()
    orig = [q for q in scoped_queries() if q["type"] == "orig"]
    sample = orig if SCOPE["oids"] else random.Random(SEED).sample(orig, N_LAT)
    out = {}
    for timed in (False, True):  # 1er passage non chronometre : MPS compile chaque forme une seule fois
        for v in VARIANTS:
            for dep in SCOPE["depths"]:
                ms = []
                for q in sample:
                    pairs = [(q["text"], doc_text(docs[d], v)) for d in C["lists"][f"rrf_{v}"][q["qid"]][:dep]]
                    t0 = time.perf_counter()
                    m.predict(pairs, batch_size=BATCH, show_progress_bar=False)
                    ms.append((time.perf_counter() - t0) * 1000)
                if timed:
                    out[f"{v}@{dep}"] = {"qids": [q["qid"] for q in sample], "ms": ms}
                    print(f"{short} {v}@{dep} : P50 {np.percentile(ms, 50):.0f} ms, P95 {np.percentile(ms, 95):.0f} ms", flush=True)
    (CACHE / f"latency_{short}{SCOPE['suffix']}.json").write_text(json.dumps(out))


# ---------- evaluation ----------

def load_scores(short: str) -> dict[tuple[str, str], dict[str, float]]:
    p = CACHE / f"scores_{short}.jsonl"
    if not p.exists():
        return {}
    out = {}
    for line in p.read_text().splitlines():
        try:
            r = json.loads(line)
        except json.JSONDecodeError:  # ligne coupee par un arret brutal
            continue
        out.setdefault((r["qid"], r["v"]), {}).update(r["scores"])
    return out


def run() -> None:
    docs = load_docs()
    doc_by_id = {d["id"]: d for d in docs}
    C = load_cands()
    qs = scoped_queries()
    oids = [q["orig"]["id"] for q in qs if q["type"] == "orig"]
    scores = {s: load_scores(s) for s in RERANKERS}
    OUT = SCOPE["out"]

    tops: dict[str, dict[str, list[str]]] = {}
    for x in SCOPE["retrievers"]:
        for v in VARIANTS:
            base = C["lists"][f"{x}_{v}"]
            tops[f"{x}_{v}"] = {q["qid"]: base[q["qid"]][:TOP] for q in qs}
            for s, sc in scores.items():
                for dep in SCOPE["depths"]:
                    if not all(set(base[q["qid"]][:dep]) <= set(sc.get((q["qid"], v), {})) for q in qs):
                        continue  # scores incomplets : config ignoree
                    tops[f"{x}_{v}+{s}@{dep}"] = {
                        q["qid"]: sorted(base[q["qid"]][:dep], key=lambda d: -sc[(q["qid"], v)][d])[:TOP] for q in qs}
    res = {c: {q["qid"]: per_question(t[q["qid"]], q["orig"], doc_by_id) for q in qs} for c, t in tops.items()}

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "runs").mkdir(exist_ok=True)
    for c, t in tops.items():
        with (OUT / "runs" / f"{c}.jsonl").open("w", encoding="utf-8") as fh:
            for q in qs:
                fh.write(json.dumps({"qid": q["qid"], "top": t[q["qid"]]}) + "\n")

    S = summarize(qs, oids, res, C)
    S["sample"] = SCOPE["oids"]
    (OUT / "summary.json").write_text(json.dumps(S, indent=1, ensure_ascii=False))
    (OUT / "tables.md").write_text(tables(S), encoding="utf-8")
    print(f"-> {OUT / 'tables.md'}")


def split(c: str) -> tuple[str, str | None, int | None]:
    """'rrf_ctx+base@50' -> ('rrf_ctx', 'base', 50)."""
    if "+" not in c:
        return c, None, None
    b, r = c.split("+")
    s, d = r.split("@")
    return b, s, int(d)


def latency_ms(C: dict, c: str, qids_all: list[str]) -> dict | None:
    b, s, dep = split(c)
    ret = C["latency_ms"][b]
    if s is None:
        return {"p50": float(np.percentile(ret, 50)), "p95": float(np.percentile(ret, 95)), "n": len(ret)}
    p = CACHE / f"latency_{s}{SCOPE['suffix']}.json"
    if not p.exists():
        return None
    L = json.loads(p.read_text())[f"{b.rsplit('_', 1)[1]}@{dep}"]
    idx = {q: i for i, q in enumerate(qids_all)}
    tot = [ret[idx[f"{o}"]] + ms for o, ms in zip(L["qids"], L["ms"])]
    return {"p50": float(np.percentile(tot, 50)), "p95": float(np.percentile(tot, 95)), "n": len(tot),
            "rerank_p50": float(np.percentile(L["ms"], 50)), "rerank_p95": float(np.percentile(L["ms"], 95))}


def flips(res: dict, a: str, b: str, oids: list[str], types: list[str], m: str) -> tuple[int, int]:
    """(gagnees, perdues) par b par rapport a a, sur les requetes des types donnes."""
    g = l = 0
    for o in oids:
        for t in types:
            x, y = res[a][f"{o}#{t}"][m], res[b][f"{o}#{t}"][m]
            g += x == 0 and y == 1
            l += x == 1 and y == 0
    return g, l


def summarize(qs, oids, res, C) -> dict:
    types = [t for t in TYPE_ORDER if any(q["type"] == t for q in qs)]
    types = ["orig"] + sorted([t for t in types if t != "orig"], key=("syn", "syntax", "concept").index)
    paras = [t for t in types if t != "orig"]
    metrics = [f"hit@{k}" for k in KS] + [f"recall@{k}" for k in KS] + ["mrr@20"] + [f"ndcg@{k}" for k in (5, 10, 20)]
    rng = np.random.default_rng(SEED)
    qids_all = C["qids"]
    S = {"n_questions": len(oids), "types": types, "seed": SEED, "n_boot": N_BOOT, "configs": {}, "vs_norerank": {},
         "v2m3_vs_base": {}, "depth": {}, "ctx_vs_raw": {}}
    for c in res:
        lv = {t: {m: float(per_orig(res[c], oids, [t], m).mean()) for m in metrics} for t in types}
        lv["para"] = {m: float(per_orig(res[c], oids, paras, m).mean()) for m in metrics}
        S["configs"][c] = {"levels": lv, "latency_ms": latency_ms(C, c, qids_all)}
    groups = {"orig": ["orig"], "para": paras}
    for c in res:
        b, s, dep = split(c)
        if s is None:
            continue
        S["vs_norerank"][c] = {g: {m: boot_ci(per_orig(res[c], oids, ts, m), per_orig(res[b], oids, ts, m), rng, N_BOOT) for m in MAIN}
                               for g, ts in groups.items()}
        S["vs_norerank"][c]["flips"] = {g: {m: flips(res, b, c, oids, ts, m) for m in ("hit@1", "hit@10")} for g, ts in groups.items()}
        if s == "v2m3" and f"{b}+base@{dep}" in res:
            o = f"{b}+base@{dep}"
            S["v2m3_vs_base"][c] = {g: {m: boot_ci(per_orig(res[c], oids, ts, m), per_orig(res[o], oids, ts, m), rng, N_BOOT) for m in MAIN}
                                    for g, ts in groups.items()}
        D = SCOPE["depths"]
        if dep != D[0]:
            prev = f"{b}+{s}@{D[D.index(dep) - 1]}"
            S["depth"][c] = {g: {m: boot_ci(per_orig(res[c], oids, ts, m), per_orig(res[prev], oids, ts, m), rng, N_BOOT) for m in MAIN}
                             for g, ts in groups.items()}
        if b.endswith("_ctx"):
            raw = c.replace("_ctx", "_raw")
            S["ctx_vs_raw"][c] = {g: {m: boot_ci(per_orig(res[c], oids, ts, m), per_orig(res[raw], oids, ts, m), rng, N_BOOT) for m in MAIN}
                                  for g, ts in groups.items()}
    # meilleure config (moyenne orig + reformulations, Hit@10) vs RRF ctx sans reranking (reference de l'etude de robustesse)
    allq = types
    best = max(res, key=lambda c: (per_orig(res[c], oids, allq, "hit@10").mean(), per_orig(res[c], oids, allq, "mrr@20").mean()))
    S["best_all_hit10"] = best
    S["ceiling"] = ceiling(qs, oids, C, paras)
    S["per_query"] = {c: {q: {k: r[k] for k in ("first", "hit@10", "mrr@20")} for q, r in res[c].items()} for c in res}
    return S


def ceiling(qs, oids, C, paras) -> dict:
    """Plafond du reranking : part des requetes avec au moins un candidat pertinent dans le top d."""
    docs = {d["id"]: d for d in load_docs()}
    by = {q["qid"]: q for q in qs}

    def hit(qid, lst):
        o = by[qid]["orig"]
        return float(any(docs[d]["company"] == o["company"] and set(docs[d]["pages"]) & set(o["pages"]) for d in lst))

    out = {}
    for x in SCOPE["retrievers"]:
        for v in VARIANTS:
            L = C["lists"][f"{x}_{v}"]
            out[f"{x}_{v}"] = {g: {d: statistics.mean(statistics.mean(hit(f"{o}#{t}", L[f"{o}#{t}"][:d]) for t in ts) for o in oids)
                                   for d in SCOPE["depths"]} for g, ts in (("orig", ["orig"]), ("para", paras))}
    return out


def tables(S: dict) -> str:
    f3 = lambda x: f"{x:.3f}"  # noqa: E731
    ci = lambda t: f"{t[0]:+.3f} [{t[1]:+.3f}, {t[2]:+.3f}]"  # noqa: E731
    C, types = S["configs"], S["types"]
    n_o, n_p = S["n_questions"], S["n_questions"] * (len(types) - 1)
    lt0 = next((d["latency_ms"] for d in C.values() if d["latency_ms"] and "rerank_p50" in d["latency_ms"]), None)
    n_lat = lt0["n"] if lt0 else "?"
    L = [f"# Reranking ({S['n_questions']} questions × {len(types)} formulations, 5 rapports, sans filtre)", "",
         "Métriques : `eval/metrics.py`, calculées sur le top 20 final. IC 95 % : bootstrap groupé par question originale "
         f"({S['n_boot']} tirages, graine {S['seed']}). « reform. » = moyenne des reformulations d'une question.",
         "`x_v+r@d` : recherche x, texte v, top d reclassé par le reranker r. Profondeur 20 : le Hit@20 ne peut pas changer.", ""]
    L += ["## Niveaux (originale / reformulations)", "",
          "| Config | Hit@1 | Hit@5 | Hit@10 | Hit@20 | R@10 | MRR@20 | nDCG@10 | Latence P50 / P95 (ms) |", "|---" * 9 + "|"]
    for c, d in C.items():
        o, p = d["levels"]["orig"], d["levels"]["para"]
        cell = lambda m: f"{f3(o[m])} / {f3(p[m])}"  # noqa: E731
        lt = d["latency_ms"]
        lat = f"{lt['p50']:.0f} / {lt['p95']:.0f}" if lt else "—"
        L.append(f"| {c} | " + " | ".join(cell(m) for m in ("hit@1", "hit@5", "hit@10", "hit@20", "recall@10", "mrr@20", "ndcg@10")) + f" | {lat} |")
    L += ["", f"Latence : recherche (toutes les requêtes) ; avec reranking, recherche + reranking mesurés une requête à la fois sur {n_lat} questions originales "
          "après un passage de chauffe (candidats RRF de la même variante, MPS, float16, lots de 32).", ""]
    L += ["## Hit@10 par formulation", "", "| Config | " + " | ".join(types) + " |", "|---" * (len(types) + 1) + "|"]
    for c, d in C.items():
        L.append(f"| {c} | " + " | ".join(f3(d['levels'][t]['hit@10']) for t in types) + " |")
    L += ["", "## MRR@20 par formulation", "", "| Config | " + " | ".join(types) + " |", "|---" * (len(types) + 1) + "|"]
    for c, d in C.items():
        L.append(f"| {c} | " + " | ".join(f3(d['levels'][t]['mrr@20']) for t in types) + " |")
    for key, title in (("vs_norerank", "Reranking − sans reranking (même recherche, même texte)"),
                       ("v2m3_vs_base", "bge-reranker-v2-m3 − bge-reranker-base (même recherche, texte, profondeur)"),
                       ("depth", "Profondeur d − profondeur précédente (50 − 20, 100 − 50)"),
                       ("ctx_vs_raw", "ctx − raw (même recherche, reranker, profondeur)")):
        if not S[key]:
            continue
        L += ["", f"## {title}, IC 95 %", "", "| Config | Requêtes | " + " | ".join(f"Δ{m}" for m in MAIN) + " |", "|---" * (len(MAIN) + 2) + "|"]
        for c, d in S[key].items():
            for g in ("orig", "para"):
                L.append(f"| {c} | {g if g == 'orig' else 'reform.'} | " + " | ".join(ci(d[g][m]) for m in MAIN) + " |")
    L += ["", "## Gains et pertes du reranking (nombre de requêtes)", "",
          f"Gagnée : ratée sans reranking, trouvée avec. Perdue : l'inverse. Originales : {n_o} requêtes ; reformulations : {n_p}.", "",
          "| Config | Hit@1 orig (+ / −) | Hit@10 orig (+ / −) | Hit@1 reform. (+ / −) | Hit@10 reform. (+ / −) |", "|---|---|---|---|---|"]
    for c, d in S["vs_norerank"].items():
        f = d["flips"]
        L.append(f"| {c} | {f['orig']['hit@1'][0]} / {f['orig']['hit@1'][1]} | {f['orig']['hit@10'][0]} / {f['orig']['hit@10'][1]} | "
                 f"{f['para']['hit@1'][0]} / {f['para']['hit@1'][1]} | {f['para']['hit@10'][0]} / {f['para']['hit@10'][1]} |")
    L += ["", "## Plafond : part des requêtes avec au moins un candidat pertinent dans le top d (originale / reform.)", "",
          "| Recherche | " + " | ".join(f"top {d}" for d in SCOPE["depths"]) + " |", "|---" * (len(SCOPE["depths"]) + 1) + "|"]
    for c, d in S["ceiling"].items():
        L.append(f"| {c} | " + " | ".join(f"{f3(d['orig'][k])} / {f3(d['para'][k])}" for k in SCOPE["depths"]) + " |")
    L += ["", f"Meilleure config (Hit@10 moyen sur toutes les formulations, puis MRR) : `{S['best_all_hit10']}`."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["cands", "score", "latency", "run"])
    ap.add_argument("--model", choices=list(RERANKERS))
    ap.add_argument("--sample", action="store_true", help="echantillon stratifie de 40 questions, profondeurs 20 et 50")
    ap.add_argument("--rrf", action="store_true", help="toutes les questions, candidats RRF seuls, profondeurs 20 et 50")
    args = ap.parse_args()
    if args.sample:
        set_sample()
    if args.rrf:
        set_rrf()
    if args.cmd == "cands":
        cands()
    elif args.cmd == "score":
        score(args.model)
    elif args.cmd == "latency":
        latency(args.model)
    else:
        run()


if __name__ == "__main__":
    main()
