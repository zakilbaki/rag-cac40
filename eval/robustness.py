"""Robustesse semantique du retrieval : questions originales vs trois reformulations.

Reformulations (eval/questions_paraphrases.jsonl, une ligne par question et par type) :
    syn      synonymes : mots porteurs remplaces, structure gardee
    syntax   reformulation syntaxique : structure changee, vocabulaire proche
    concept  reformulation conceptuelle : l'idee decrite sans le terme technique
Entites gardees telles quelles (societe, annee, noms propres, produits) ; meme sens,
meme reponse attendue, memes pages de reference.

Methodes, sur le meme corpus (5 rapports, 14 036 chunks), texte raw et ctx :
    bm25, e5-small, e5-base, bge-m3 (dense seul, cosinus exact NumPy),
    rrf-<dense> = RRF(BM25 top 50, dense top 50), k = 60.
Pas de filtre par societe. Metriques : eval/metrics.py.
IC 95 % : bootstrap groupe par question originale (on tire des questions ; les
reformulations d'une question restent ensemble).

Rien n'est modifie dans la pipeline ni dans les index (ES sert seulement a _analyze).

Usage :
    python -m eval.robustness encode --name e5-small   # corpus (+ requetes si le fichier existe)
    python -m eval.robustness encode-all               # les 3 modeles, un processus chacun
    python -m eval.robustness run                      # evaluation + tableaux
"""

from __future__ import annotations

import argparse
import json
import os
import statistics
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from eval.ablation_ctx import cached_analyze, load_docs
from eval.bench_embed import cache_key, mps_mb, rss_mb, snapshot_info
from eval.bm25 import BM25, analyze_one
from eval.metrics import KS, TOP, boot_ci, per_question
from eval.run import load as load_questions

ROOT = Path(__file__).resolve().parent.parent
PARA = ROOT / "eval/questions_paraphrases.jsonl"
CACHE = ROOT / ".cache/robustness"
OUT = ROOT / "results/robustness"
MODELS = {  # nom court : (depot, prefixe requete, prefixe passage)
    "e5-small": ("intfloat/multilingual-e5-small", "query: ", "passage: "),
    "e5-base": ("intfloat/multilingual-e5-base", "query: ", "passage: "),
    "bge-m3": ("BAAI/bge-m3", "", ""),
}
VARIANTS = ("raw", "ctx")
TYPES = ("orig", "syn", "syntax", "concept")
CAND = 50
RRF_K = 60
BATCH = 32
SEED = 0
N_BOOT = 10_000
MAIN = ("hit@10", "recall@10", "mrr@20", "ndcg@10")


# ---------- donnees ----------

def doc_text(d: dict, variant: str) -> str:
    return d["raw"] if variant == "raw" else f"{d['context']}\n\n{d['raw']}".strip()


def queries() -> list[dict]:
    """Toutes les requetes : originales + reformulations, avec la question originale attachee."""
    qs = load_questions()
    out = [{"qid": f"{q['id']}#orig", "orig": q, "type": "orig", "text": q["question"]} for q in qs]
    if PARA.exists():
        by_id = {q["id"]: q for q in qs}
        for line in PARA.read_text(encoding="utf-8").splitlines():
            p = json.loads(line)
            if p["id"] in by_id:
                out.append({"qid": f"{p['id']}#{p['type']}", "orig": by_id[p["id"]], "type": p["type"], "text": p["question"]})
    return out


# ---------- encodage ----------

def encode(short: str) -> None:
    import sentence_transformers
    from sentence_transformers import SentenceTransformer

    repo, qpre, ppre = MODELS[short]
    docs = load_docs()
    m = SentenceTransformer(repo)
    snap = snapshot_info(repo)
    info = {"model": repo, "revision": snap["revision"], "files": snap["files"], "disk_mb": snap["disk_mb"],
            "modules": [type(x).__name__ for x in m], "pooling": m[1].get_config_dict() if len(m) > 1 else {},
            "dim": m.get_sentence_embedding_dimension(), "max_seq_length": m.max_seq_length, "device": str(m.device),
            "prefixes": [qpre, ppre], "variants": {}}
    tok = m.tokenizer
    CACHE.mkdir(parents=True, exist_ok=True)
    for v in VARIANTS:
        texts = [f"{ppre}{doc_text(d, v)}" for d in docs]
        params = {"model": repo, "revision": snap["revision"], "variant": v, "prefix": ppre, "normalize": True,
                  "max_seq_length": m.max_seq_length, "sentence_transformers": sentence_transformers.__version__}
        key = cache_key(params, texts)
        path, meta = CACHE / f"{short}_{v}_{key}.npy", CACHE / f"{short}_{v}_{key}.json"
        if not (path.exists() and meta.exists()):
            lens = [len(x) for x in tok(texts, add_special_tokens=True)["input_ids"]]
            t0 = time.perf_counter()
            emb = m.encode(texts, batch_size=BATCH, normalize_embeddings=True, convert_to_numpy=True,
                           show_progress_bar=True).astype(np.float32)
            dt = time.perf_counter() - t0
            np.save(path, emb)
            meta.write_text(json.dumps({"params": params, "key": key, "n_docs": len(docs), "encode_s": dt,
                                        "docs_per_s": len(docs) / dt, "batch_size": BATCH, "peak_rss_mb": rss_mb(),
                                        "mps_driver_mb": mps_mb(), "max_tokens": max(lens),
                                        "truncated": sum(x > m.max_seq_length for x in lens)}, indent=1))
        info["variants"][v] = json.loads(meta.read_text()) | {"file": path.name}
        print(f"{short} {v}: {info['variants'][v]['encode_s']:.0f} s, tronques {info['variants'][v]['truncated']}")

    qs = queries()
    for _ in range(3):
        m.encode(f"{qpre}chauffe", normalize_embeddings=True)
    vecs, ms = [], []
    for q in qs:  # une requete a la fois, comme en production
        t0 = time.perf_counter()
        vecs.append(m.encode(f"{qpre}{q['text']}", normalize_embeddings=True))
        ms.append((time.perf_counter() - t0) * 1000)
    np.save(CACHE / f"q_{short}.npy", np.asarray(vecs, dtype=np.float32))
    (CACHE / f"q_{short}.json").write_text(json.dumps({"qids": [q["qid"] for q in qs], "encode_ms": ms,
                                                       "texts_sha": cache_key({}, [q["text"] for q in qs])}))
    (OUT / "stats").mkdir(parents=True, exist_ok=True)
    (OUT / "stats" / f"{short}.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))
    print(f"{short}: {len(qs)} requetes encodees")


# ---------- evaluation ----------

def topk(scores: np.ndarray, k: int) -> list[int]:
    idx = np.argpartition(-scores, k)[:k]
    return [int(i) for i in idx[np.argsort(-scores[idx], kind="stable")]]


def rrf(lists: list[list[str]], k: int = RRF_K) -> list[str]:
    s: dict[str, float] = {}
    for lst in lists:
        for r, x in enumerate(lst, 1):
            s[x] = s.get(x, 0.0) + 1 / (k + r)
    return sorted(s, key=lambda x: -s[x])


def run() -> None:
    from src.es import client

    es = client()
    docs = load_docs()
    ids = [d["id"] for d in docs]
    doc_by_id = {d["id"]: d for d in docs}
    qs = queries()
    q_texts_sha = cache_key({}, [q["text"] for q in qs])

    # BM25 : memes tokens que l'ablation (chunk, contexte + chunk)
    chunk = cached_analyze(es, "chunk", [d["raw"] for d in docs])
    ctx = cached_analyze(es, "context", [d["context"] for d in docs])
    bm = {"raw": BM25(chunk), "ctx": BM25([a + b for a, b in zip(ctx, chunk)])}
    analyze_one(es, "chauffe")
    q_tok, a_ms = [], []
    for q in qs:
        t0 = time.perf_counter()
        q_tok.append(analyze_one(es, q["text"]))
        a_ms.append((time.perf_counter() - t0) * 1000)

    tops: dict[str, dict[str, list[str]]] = {}
    lat: dict[str, list[float]] = {}
    for v in VARIANTS:
        name = f"bm25_{v}"
        tops[name], lat[name] = {}, []
        for q, qt, ams in zip(qs, q_tok, a_ms):
            t0 = time.perf_counter()
            tops[name][q["qid"]] = [ids[i] for i in bm[v].top(qt, CAND)]
            lat[name].append(ams + (time.perf_counter() - t0) * 1000)
    for short in MODELS:
        qmeta_p = CACHE / f"q_{short}.json"
        if not qmeta_p.exists():
            print(f"{short} : requetes non encodees, ignore")
            continue
        qmeta = json.loads(qmeta_p.read_text())
        assert qmeta["texts_sha"] == q_texts_sha, f"{short} : requetes encodees perimees, relancer encode"
        qv = np.load(CACHE / f"q_{short}.npy")
        info = json.loads((OUT / "stats" / f"{short}.json").read_text())
        for v in VARIANTS:
            emb = np.load(CACHE / info["variants"][v]["file"])
            assert emb.shape[0] == len(docs)
            name = f"{short}_{v}"
            tops[name], lat[name] = {}, []
            for q, vec, ems in zip(qs, qv, qmeta["encode_ms"]):
                t0 = time.perf_counter()
                tops[name][q["qid"]] = [ids[i] for i in topk(emb @ vec, CAND)]
                lat[name].append(ems + (time.perf_counter() - t0) * 1000)
            rname = f"rrf-{short}_{v}"
            tops[rname], lat[rname] = {}, []
            for j, q in enumerate(qs):
                t0 = time.perf_counter()
                tops[rname][q["qid"]] = rrf([tops[f"bm25_{v}"][q["qid"]], tops[name][q["qid"]]])[:TOP]
                lat[rname].append(lat[f"bm25_{v}"][j] + lat[name][j] + (time.perf_counter() - t0) * 1000)

    (OUT / "runs").mkdir(parents=True, exist_ok=True)
    res: dict[str, dict[str, dict]] = {}
    for name, t in tops.items():
        with (OUT / "runs" / f"{name}.jsonl").open("w", encoding="utf-8") as fh:
            for q in qs:
                fh.write(json.dumps({"qid": q["qid"], "top": t[q["qid"]][:TOP]}) + "\n")
        res[name] = {q["qid"]: per_question(t[q["qid"]][:TOP], q["orig"], doc_by_id) for q in qs}

    overlap = lexical_overlap(qs, q_tok, chunk, docs)
    S = summarize(qs, res, lat, overlap)
    (OUT / "summary.json").write_text(json.dumps(S, indent=1, ensure_ascii=False))
    (OUT / "tables.md").write_text(tables(S), encoding="utf-8")
    print(f"-> {OUT / 'tables.md'}")


def lexical_overlap(qs, q_tok, chunk_tok, docs) -> dict[str, float]:
    """Part des tokens (analyses) de la requete presents dans le meilleur chunk pertinent (texte brut).
    Mesure la proximite lexicale requete / source, sans regarder les resultats d'une methode."""
    by_company_page: dict[tuple, list[int]] = {}
    for i, d in enumerate(docs):
        for p in d["pages"]:
            by_company_page.setdefault((d["company"], p), []).append(i)
    out = {}
    for q, qt in zip(qs, q_tok):
        qset = set(qt)
        gold = {i for p in q["orig"]["pages"] for i in by_company_page.get((q["orig"]["company"], p), [])}
        out[q["qid"]] = max((len(qset & set(chunk_tok[i])) / len(qset) for i in gold), default=0.0) if qset else 0.0
    return out


# ---------- analyse ----------

def per_orig(res_c: dict, oids: list[str], types, m: str) -> np.ndarray:
    """Valeur par question originale : moyenne sur les types demandes (regroupement par question)."""
    return np.array([statistics.mean(res_c[f"{o}#{t}"][m] for t in types) for o in oids])


def summarize(qs, res, lat, overlap) -> dict:
    oids = [q["orig"]["id"] for q in qs if q["type"] == "orig"]
    o_by = {q["orig"]["id"]: q["orig"] for q in qs}
    present = sorted({q["type"] for q in qs}, key=TYPES.index)
    paras = [t for t in present if t != "orig"]
    configs = list(res)
    metrics = [f"hit@{k}" for k in KS] + [f"recall@{k}" for k in KS] + ["mrr@20"] + [f"ndcg@{k}" for k in (5, 10, 20)]
    rng = np.random.default_rng(SEED)
    S = {"n_questions": len(oids), "types": present, "seed": SEED, "n_boot": N_BOOT, "configs": {},
         "overlap": {t: statistics.mean(overlap[f"{o}#{t}"] for o in oids) for t in present}}
    for c in configs:
        lv = {t: {m: float(per_orig(res[c], oids, [t], m).mean()) for m in metrics} for t in present}
        if paras:
            lv["para"] = {m: float(per_orig(res[c], oids, paras, m).mean()) for m in metrics}
        S["configs"][c] = {"levels": lv, "latency_ms": {"p50": float(np.percentile(lat[c], 50)), "p95": float(np.percentile(lat[c], 95))}}
        if paras:
            S["configs"][c]["degradation"] = {
                t: {m: boot_ci(per_orig(res[c], oids, [t] if t != "para" else paras, m), per_orig(res[c], oids, ["orig"], m), rng, N_BOOT)
                    for m in MAIN} for t in paras + ["para"]}
            S["configs"][c]["by_company_para"] = {
                co: float(per_orig(res[c], [o for o in oids if o_by[o]["company"] == co], paras, "hit@10").mean())
                for co in sorted({o_by[o]["company"] for o in oids})}
            S["configs"][c]["by_set"] = {
                s: {t: float(per_orig(res[c], [o for o in oids if o_by[o]["set"] == s], [t], "hit@10").mean()) for t in present}
                for s in ("claude", "user")}
    if paras:
        # difference des degradations et des niveaux : dense / RRF vs BM25 (meme variante)
        S["vs_bm25"] = {}
        for c in configs:
            if c.startswith("bm25"):
                continue
            b = f"bm25_{c.rsplit('_', 1)[1]}"
            S["vs_bm25"][c] = {
                "level_para": {m: boot_ci(per_orig(res[c], oids, paras, m), per_orig(res[b], oids, paras, m), rng, N_BOOT) for m in MAIN},
                "level_orig": {m: boot_ci(per_orig(res[c], oids, ["orig"], m), per_orig(res[b], oids, ["orig"], m), rng, N_BOOT) for m in MAIN},
                "degradation_diff": {m: boot_ci(per_orig(res[c], oids, paras, m) - per_orig(res[c], oids, ["orig"], m),
                                                per_orig(res[b], oids, paras, m) - per_orig(res[b], oids, ["orig"], m), rng, N_BOOT)
                                     for m in MAIN}}
        S["ctx_vs_raw_para"] = {c: {m: boot_ci(per_orig(res[f"{c}_ctx"], oids, paras, m), per_orig(res[f"{c}_raw"], oids, paras, m), rng, N_BOOT)
                                    for m in MAIN} for c in {x.rsplit("_", 1)[0] for x in configs} if f"{c}_ctx" in res}
        # cas ou le dense resiste : BM25 trouve l'originale, perd la reformulation, le dense la trouve
        S["dense_resists"] = {}
        for c in configs:
            if c.startswith("bm25") or c.startswith("rrf"):
                continue
            b = f"bm25_{c.rsplit('_', 1)[1]}"
            S["dense_resists"][c] = [
                f"{o}#{t}" for o in oids for t in paras
                if res[b][f"{o}#orig"]["hit@10"] == 1 and res[b][f"{o}#{t}"]["hit@10"] == 0 and res[c][f"{o}#{t}"]["hit@10"] == 1]
            S["dense_resists"][c + " (inverse)"] = [
                f"{o}#{t}" for o in oids for t in paras
                if res[c][f"{o}#orig"]["hit@10"] == 1 and res[c][f"{o}#{t}"]["hit@10"] == 0 and res[b][f"{o}#{t}"]["hit@10"] == 1]
        # recouvrement lexical vs succes BM25 sur les reformulations
        S["overlap_vs_hit"] = {}
        for v in VARIANTS:
            pts = [(overlap[f"{o}#{t}"], res[f"bm25_{v}"][f"{o}#{t}"]["hit@10"]) for o in oids for t in present]
            lo = [h for x, h in pts if x < 0.5]
            hi = [h for x, h in pts if x >= 0.5]
            S["overlap_vs_hit"][f"bm25_{v}"] = {"hit@10 overlap<0.5": statistics.mean(lo) if lo else None, "n<0.5": len(lo),
                                                "hit@10 overlap>=0.5": statistics.mean(hi) if hi else None, "n>=0.5": len(hi)}
    S["per_query"] = {c: {q: {k: r[k] for k in ("first", "hit@10", "mrr@20")} for q, r in res[c].items()} for c in configs}
    S["overlap_per_query"] = overlap
    return S


def tables(S: dict) -> str:
    f3 = lambda x: f"{x:.3f}"  # noqa: E731
    ci = lambda t: f"{t[0]:+.3f} [{t[1]:+.3f}, {t[2]:+.3f}]"  # noqa: E731
    C, types = S["configs"], S["types"]
    paras = [t for t in types if t != "orig"]
    L = [f"# Robustesse aux reformulations ({S['n_questions']} questions × {len(types)} formulations, 5 rapports, sans filtre)", "",
         "Métriques : `eval/metrics.py`. IC 95 % : bootstrap groupé par question originale "
         f"({S['n_boot']} tirages, graine {S['seed']}). « reform. » = moyenne des {len(paras)} reformulations d'une question.", "",
         "## Recouvrement lexical requête / meilleur chunk pertinent", "",
         "| " + " | ".join(types) + " |", "|---" * len(types) + "|",
         "| " + " | ".join(f3(S["overlap"][t]) for t in types) + " |", "",
         "Part des tokens analysés (analyseur français, mots vides retirés, racinisation) de la requête présents dans le chunk pertinent le plus proche.", ""]
    L += ["## Hit@10 par formulation", "", "| Config | " + " | ".join(types) + (" | reform. |" if paras else " |"),
          "|---" * (len(types) + 1 + bool(paras)) + "|"]
    for c, d in C.items():
        L.append(f"| {c} | " + " | ".join(f3(d['levels'][t]['hit@10']) for t in types)
                 + (f" | {f3(d['levels']['para']['hit@10'])} |" if paras else " |"))
    for m in ("recall@10", "mrr@20", "ndcg@10"):
        L += ["", f"## {m} par formulation", "", "| Config | " + " | ".join(types) + (" | reform. |" if paras else " |"),
              "|---" * (len(types) + 1 + bool(paras)) + "|"]
        for c, d in C.items():
            L.append(f"| {c} | " + " | ".join(f3(d['levels'][t][m]) for t in types)
                     + (f" | {f3(d['levels']['para'][m])} |" if paras else " |"))
    L += ["", "## Tous les K (formulation originale / moyenne des reformulations)", "",
          "| Config | " + " | ".join(f"Hit@{k}" for k in KS) + " | " + " | ".join(f"R@{k}" for k in KS) + " | nDCG@5 | nDCG@20 |",
          "|---" * 13 + "|"]
    for c, d in C.items():
        o, p = d["levels"]["orig"], d["levels"].get("para", d["levels"]["orig"])
        cell = lambda m: f"{f3(o[m])} / {f3(p[m])}"  # noqa: E731
        L.append(f"| {c} | " + " | ".join(cell(f"hit@{k}") for k in KS) + " | " + " | ".join(cell(f"recall@{k}") for k in KS)
                 + f" | {cell('ndcg@5')} | {cell('ndcg@20')} |")
    L += ["", "## Latence par requête (ms, P50 / P95)", "",
          "BM25 : analyse `_analyze` + score. Dense : encodage de la requête (MPS) + cosinus exact. RRF : somme des deux + fusion.", "",
          "| Config | P50 | P95 |", "|---|---|---|"]
    for c, d in C.items():
        L.append(f"| {c} | {d['latency_ms']['p50']:.1f} | {d['latency_ms']['p95']:.1f} |")
    if not paras:
        return "\n".join(L) + "\n"
    L += ["", "## Dégradation (reformulation − originale), IC 95 %", "", "| Config | Type | ΔHit@10 | ΔR@10 | ΔMRR@20 | ΔnDCG@10 |", "|---|---|---|---|---|---|"]
    for c, d in C.items():
        for t in paras + ["para"]:
            L.append(f"| {c} | {t if t != 'para' else 'toutes'} | " + " | ".join(ci(d['degradation'][t][m]) for m in MAIN) + " |")
    L += ["", "## Comparaison à BM25 (même texte indexé), IC 95 %", "",
          "| Config | ΔHit@10 orig | ΔHit@10 reform. | Δ dégradation Hit@10 | ΔMRR orig | ΔMRR reform. | Δ dégradation MRR |", "|---|---|---|---|---|---|---|"]
    for c, d in S["vs_bm25"].items():
        L.append(f"| {c} | {ci(d['level_orig']['hit@10'])} | {ci(d['level_para']['hit@10'])} | {ci(d['degradation_diff']['hit@10'])} | "
                 f"{ci(d['level_orig']['mrr@20'])} | {ci(d['level_para']['mrr@20'])} | {ci(d['degradation_diff']['mrr@20'])} |")
    L.append("\nΔ dégradation > 0 : la méthode perd moins que BM25 après reformulation.")
    L += ["", "## Contexte (ctx − raw) sur les reformulations, IC 95 %", "", "| Méthode | ΔHit@10 | ΔR@10 | ΔMRR@20 | ΔnDCG@10 |", "|---|---|---|---|---|"]
    for c, d in sorted(S["ctx_vs_raw_para"].items()):
        L.append(f"| {c} | " + " | ".join(ci(d[m]) for m in MAIN) + " |")
    L += ["", "## Hit@10 reformulations par entreprise", ""]
    cos = list(next(iter(C.values()))["by_company_para"])
    L += ["| Config | " + " | ".join(cos) + " |", "|---" * (len(cos) + 1) + "|"]
    for c, d in C.items():
        L.append(f"| {c} | " + " | ".join(f3(d['by_company_para'][co]) for co in cos) + " |")
    L += ["", "## Hit@10 par auteur des questions", "", "| Config | Claude : " + " / ".join(types) + " | Utilisateur : " + " / ".join(types) + " |", "|---|---|---|"]
    for c, d in C.items():
        L.append(f"| {c} | " + " / ".join(f3(d['by_set']['claude'][t]) for t in types) + " | "
                 + " / ".join(f3(d['by_set']['user'][t]) for t in types) + " |")
    L += ["", "## Cas où le dense résiste (BM25 trouve l'originale, rate la reformulation, le dense la trouve) — Hit@10", "",
          "| Dense | Nombre | Requêtes |", "|---|---|---|"]
    for c, lst in S["dense_resists"].items():
        L.append(f"| {c} | {len(lst)} | {', '.join(lst[:40])}{' …' if len(lst) > 40 else ''} |")
    L.append("\n« (inverse) » : le dense trouve l'originale, rate la reformulation, BM25 la trouve.")
    L += ["", "## Recouvrement lexical et succès BM25 (toutes formulations)", "", "| Config | Hit@10 si recouvrement < 0,5 (n) | Hit@10 si ≥ 0,5 (n) |", "|---|---|---|"]
    for c, d in S["overlap_vs_hit"].items():
        L.append(f"| {c} | {f3(d['hit@10 overlap<0.5'])} ({d['n<0.5']}) | {f3(d['hit@10 overlap>=0.5'])} ({d['n>=0.5']}) |")
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["encode", "encode-all", "run"])
    ap.add_argument("--name", choices=list(MODELS))
    args = ap.parse_args()
    if args.cmd == "encode":
        encode(args.name)
    elif args.cmd == "encode-all":
        for m in MODELS:
            subprocess.run([sys.executable, "-m", "eval.robustness", "encode", "--name", m], check=True, cwd=ROOT,
                           env=os.environ | {"PYTHONPATH": str(ROOT)})
    else:
        run()


if __name__ == "__main__":
    main()
