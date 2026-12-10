"""Ablation du Contextual Retrieval avec BM25, sur les 5 rapports (14 036 chunks).

D'ou vient le gain des contextes LLM ? Quatre textes indexes par BM25 :
    raw      chunk seul
    company  "<societe>" + chunk
    meta     "<societe> <annee> <chapitre> <section>" + chunk   (deterministe)
    llm      contexte ChatGPT existant + chunk                    (= index cac40_ctx)
Chapitre et section viennent du sommaire en pages PDF de src/chatgpt_export.py
(SOMMAIRES), d'apres la page de debut du chunk. Ce meme sommaire avait ete
donne a ChatGPT pour ecrire les contextes.

Chaque texte est teste sans filtre et avec un filtre "oracle" sur la societe
de la question (societe du ground truth : borne haute, pas une detection reelle).

Les 178 questions sont un jeu de developpement. Rien n'est regenere ni modifie :
ni contextes, ni index, ni pipeline, ni annotations. ES ne sert qu'a l'analyseur
francais (_analyze, lecture seule). Metriques : eval/metrics.py. BM25 : eval/bm25.py.

Usage :
    python -m eval.ablation_ctx            # calcule tout, ecrit results/ablation_ctx/
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import statistics
import time
from pathlib import Path

import numpy as np

from eval.bm25 import BM25, analyze, analyze_one
from eval.metrics import KS, TOP, boot_ci, norm, per_question
from eval.run import load as load_questions
from src.chatgpt_export import SOMMAIRES

ROOT = Path(__file__).resolve().parent.parent
CONTEXTS = ROOT / "data/contexts.jsonl"
CACHE = ROOT / ".cache/ablation_ctx"
OUT = ROOT / "results/ablation_ctx"
VARIANTS = ("raw", "company", "meta", "llm")
FILTERS = ("none", "oracle")
SEED = 0
N_BOOT = 10_000
MAIN = ("hit@10", "recall@10", "mrr@20", "ndcg@10", "wrong@10")
LINE = re.compile(r"^(\s*)- (.+?) : p\. (\d+) à (\d+)\s*$")


# ---------- metadonnees deterministes ----------

def parse_sommaire(text: str) -> list[tuple[int, str, int, int]]:
    out = []
    for line in text.splitlines():
        m = LINE.match(line)
        if m:
            out.append((len(m.group(1)) // 2, m.group(2).strip(), int(m.group(3)), int(m.group(4))))
    return out


def locate(entries: list[tuple[int, str, int, int]], page: int) -> tuple[str, str]:
    chapter = next((t for lvl, t, a, b in entries if lvl == 0 and a <= page <= b), "")
    section = next((t for lvl, t, a, b in entries if lvl == 1 and a <= page <= b), "")
    return chapter, section


def meta_text(company: str, year: int, chapter: str, section: str) -> str:
    return " ".join(x for x in (company, str(year), chapter, section) if x)


def load_docs() -> list[dict]:
    som = {c: parse_sommaire(t) for c, t in SOMMAIRES.items()}
    docs = []
    with CONTEXTS.open(encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            chapter, section = locate(som[r["company"]], r["page"])
            docs.append({"id": r["id"], "company": r["company"], "year": r["year"], "page": r["page"],
                         "pages": r.get("pages") or [r["page"]], "raw": r["text"], "context": r["context"],
                         "chapter": chapter, "section": section,
                         "meta": meta_text(r["company"], r["year"], chapter, section)})
    return docs


# ---------- tokens ----------

def cached_analyze(es, name: str, texts: list[str]) -> list[list[str]]:
    h = hashlib.sha256("\x00".join(texts).encode("utf-8")).hexdigest()[:16]
    path = CACHE / f"tokens_{name}_{h}.json"
    if path.exists():
        return json.loads(path.read_text())
    toks = analyze(es, texts)
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(toks))
    return toks


def variant_tokens(es, docs: list[dict]) -> dict[str, list[list[str]]]:
    """Tokens de prefixe + tokens du chunk : l'analyseur francais travaille token par token,
    donc analyser "prefixe\\n\\nchunk" donne la concatenation (verifie ci-dessous)."""
    chunk = cached_analyze(es, "chunk", [d["raw"] for d in docs])
    ctx = cached_analyze(es, "context", [d["context"] for d in docs])
    metas = sorted({d["meta"] for d in docs} | {d["company"] for d in docs})
    pre = dict(zip(metas, cached_analyze(es, "meta", metas)))
    out = {
        "raw": chunk,
        "company": [pre[d["company"]] + c for d, c in zip(docs, chunk)],
        "meta": [pre[d["meta"]] + c for d, c in zip(docs, chunk)],
        "llm": [x + c for x, c in zip(ctx, chunk)],
    }
    rnd = random.Random(SEED)
    for i in rnd.sample(range(len(docs)), 20):
        d = docs[i]
        assert analyze_one(es, f"{d['context']}\n\n{d['raw']}".strip()) == out["llm"][i], d["id"]
        assert analyze_one(es, f"{d['meta']}\n\n{d['raw']}") == out["meta"][i], d["id"]
    return out


# ---------- run ----------

def run() -> dict:
    from src.es import client

    es = client()
    docs, qs = load_docs(), load_questions()
    doc_by_id = {d["id"]: d for d in docs}
    companies = np.array([d["company"] for d in docs])
    toks = variant_tokens(es, docs)
    analyze_one(es, "chauffe")
    q_toks, q_ms = [], []
    for q in qs:
        t0 = time.perf_counter()
        q_toks.append(analyze_one(es, q["question"]))
        q_ms.append((time.perf_counter() - t0) * 1000)

    (OUT / "runs").mkdir(parents=True, exist_ok=True)
    res: dict[str, dict] = {}
    tops: dict[str, dict] = {}
    lat: dict[str, dict] = {}
    for v in VARIANTS:
        index = BM25(toks[v])
        for f in FILTERS:
            name = f"{v}_{f}"
            res[name], tops[name], total = {}, {}, []
            with (OUT / "runs" / f"{name}.jsonl").open("w", encoding="utf-8") as fh:
                for q, qt, a_ms in zip(qs, q_toks, q_ms):
                    t0 = time.perf_counter()
                    mask = companies == q["company"] if f == "oracle" else None
                    top = [docs[i]["id"] for i in index.top(qt, TOP, mask)]
                    s_ms = (time.perf_counter() - t0) * 1000
                    total.append(a_ms + s_ms)
                    tops[name][q["id"]] = top
                    res[name][q["id"]] = per_question(top, q, doc_by_id)
                    fh.write(json.dumps({"id": q["id"], "top": top, "analyze_ms": a_ms, "search_ms": s_ms}) + "\n")
            lat[name] = {"p50": float(np.percentile(total, 50)), "p95": float(np.percentile(total, 95))}
            print(f"{name:16} Hit@10 {statistics.mean(r['hit@10'] for r in res[name].values()):.3f}")
    return {"docs": docs, "doc_by_id": doc_by_id, "qs": qs, "res": res, "tops": tops, "lat": lat, "q_ms": q_ms}


# ---------- analyse ----------

def summarize(R: dict) -> dict:
    qs, res = R["qs"], R["res"]
    ids = [q["id"] for q in qs]
    q_by_id = {q["id"]: q for q in qs}
    configs = list(res)
    metrics = ([f"hit@{k}" for k in KS] + [f"recall@{k}" for k in KS] + ["mrr@20"]
               + [f"ndcg@{k}" for k in (5, 10, 20)] + [f"wrong@{k}" for k in (5, 10, 20)])

    def agg(c, sel):
        return {m: statistics.mean(res[c][i][m] for i in sel) for m in metrics} | {"n": len(sel)}

    comps = sorted({q["company"] for q in qs})
    S = {"n_questions": len(qs), "n_docs": len(R["docs"]), "seed": SEED, "n_boot": N_BOOT,
         "query_analyze_ms": {"p50": float(np.percentile(R["q_ms"], 50)), "p95": float(np.percentile(R["q_ms"], 95))},
         "configs": {}}
    for c in configs:
        S["configs"][c] = {"all": agg(c, ids), "latency_ms": R["lat"][c],
                           "by_company": {co: agg(c, [i for i in ids if q_by_id[i]["company"] == co]) for co in comps},
                           "by_set": {s: agg(c, [i for i in ids if q_by_id[i]["set"] == s]) for s in ("claude", "user")}}
    rng = np.random.default_rng(SEED)
    pairs = []
    for f in FILTERS:
        pairs += [(f"{a}_{f}", f"{b}_{f}") for a, b in (("company", "raw"), ("meta", "raw"), ("llm", "raw"),
                                                         ("meta", "company"), ("llm", "company"), ("llm", "meta"))]
    pairs += [(f"{v}_oracle", f"{v}_none") for v in VARIANTS]
    S["bootstrap"] = {f"{a} - {b}": {m: boot_ci([res[a][i][m] for i in ids], [res[b][i][m] for i in ids], rng, N_BOOT)
                                     for m in MAIN} for a, b in pairs}
    hit = lambda c, i: res[c][i]["hit@10"] == 1.0  # noqa: E731
    S["gained_lost_hit@10"] = {}
    for f in FILTERS:
        for a, b in (("company", "raw"), ("meta", "raw"), ("llm", "raw"), ("llm", "meta"), ("llm", "company")):
            x, y = f"{a}_{f}", f"{b}_{f}"
            S["gained_lost_hit@10"][f"{x} vs {y}"] = {"gagne": [i for i in ids if hit(x, i) and not hit(y, i)],
                                                      "perd": [i for i in ids if hit(y, i) and not hit(x, i)]}
    S["all_fail_hit@20"] = [i for i in ids if all(res[c][i]["hit@20"] == 0 for c in configs)]
    S["per_question"] = {c: {i: {k: res[c][i][k] for k in ("first", "hit@10", "recall@10", "mrr@20", "wrong@10")}
                             for i in ids} for c in configs}
    return S


def numbers(s: str) -> list[str]:
    return [n for n in (norm(x) for x in re.findall(r"\d[\d  ,.]*\d", s or "")) if len(re.sub(r"\D", "", n)) >= 2]


def failure_audit(R: dict, S: dict) -> list[dict]:
    """Pour chaque question ratee par toutes les configurations : ou se trouve vraiment la reponse ?
    Ne modifie pas les annotations ; produit une liste a relire."""
    docs, q_by_id = R["docs"], {q["id"]: q for q in R["qs"]}
    out = []
    for i in S["all_fail_hit@20"]:
        q = q_by_id[i]
        same = [d for d in docs if d["company"] == q["company"]]
        ev_pages = sorted({p for d in same if q.get("evidence") and norm(q["evidence"]) in norm(d["raw"]) for p in d["pages"]})
        nums = numbers(q.get("answer") or "")
        num_pages = sorted({p for d in same for p in d["pages"] if nums and all(n in norm(d["raw"]) for n in nums)})
        top = R["tops"]["llm_oracle"][i][:5]
        out.append({"id": i, "company": q["company"], "set": q["set"], "question": q["question"],
                    "answer": q.get("answer"), "gold_pages": q["pages"], "evidence_pages": ev_pages,
                    "answer_numbers": nums, "pages_with_all_answer_numbers": num_pages[:30],
                    "top5_llm_oracle": [{"id": t, "pages": R["doc_by_id"][t]["pages"]} for t in top]})
    return out


def tables(S: dict, audit: list[dict], sanity: dict) -> str:
    C = S["configs"]
    f3 = lambda x: f"{x:.3f}"  # noqa: E731
    ci = lambda t: f"{t[0]:+.3f} [{t[1]:+.3f}, {t[2]:+.3f}]"  # noqa: E731
    L = [f"# Ablation Contextual Retrieval (BM25, 5 rapports, {S['n_docs']} chunks, {S['n_questions']} questions de développement)", "",
         "Métriques : `eval/metrics.py`. Top K en chunks, pages dédupliquées. Filtre `oracle` = société du ground truth (borne haute).", "",
         f"Contrôle : BM25 Python `raw_none` Hit@10 = {sanity['python_raw_none_hit@10']:.3f} ; "
         f"Elasticsearch `bm25 · raw` (étape 4, même définition) = {sanity['es_bm25_raw_hit@10']:.3f}.", "",
         "## Qualité", "",
         "| Config | " + " | ".join(f"Hit@{k}" for k in KS) + " | " + " | ".join(f"R@{k}" for k in KS)
         + " | MRR@20 | nDCG@5 | nDCG@10 | nDCG@20 | Mauv. société @5 / @10 / @20 | Latence P50 / P95 (ms) |", "|---" * 18 + "|"]
    for c, d in C.items():
        a = d["all"]
        L.append(f"| {c} | " + " | ".join(f3(a[f'hit@{k}']) for k in KS) + " | " + " | ".join(f3(a[f'recall@{k}']) for k in KS)
                 + f" | {f3(a['mrr@20'])} | " + " | ".join(f3(a[f'ndcg@{k}']) for k in (5, 10, 20))
                 + f" | {f3(a['wrong@5'])} / {f3(a['wrong@10'])} / {f3(a['wrong@20'])} | "
                 f"{d['latency_ms']['p50']:.1f} / {d['latency_ms']['p95']:.1f} |")
    qa = S["query_analyze_ms"]
    L.append(f"\nLatence = analyse de la requête (`_analyze` ES, P50 {qa['p50']:.1f} ms) + score BM25 Python sur 14 036 chunks.")
    comps = list(next(iter(C.values()))["by_company"])
    L += ["", "## Par entreprise (Hit@10 / MRR@20)", "", "| Config | " + " | ".join(
        f"{co} ({C['raw_none']['by_company'][co]['n']})" for co in comps) + " |", "|---" * (len(comps) + 1) + "|"]
    for c, d in C.items():
        L.append(f"| {c} | " + " | ".join(f"{f3(d['by_company'][co]['hit@10'])} / {f3(d['by_company'][co]['mrr@20'])}" for co in comps) + " |")
    L += ["", "## Par auteur (Hit@10 / Recall@10 / MRR@20 / Mauv. société @10)", "",
          f"| Config | Claude ({C['raw_none']['by_set']['claude']['n']}) | Utilisateur ({C['raw_none']['by_set']['user']['n']}) |", "|---|---|---|"]
    for c, d in C.items():
        cell = lambda a: f"{f3(a['hit@10'])} / {f3(a['recall@10'])} / {f3(a['mrr@20'])} / {f3(a['wrong@10'])}"  # noqa: E731
        L.append(f"| {c} | {cell(d['by_set']['claude'])} | {cell(d['by_set']['user'])} |")
    L += ["", f"## Bootstrap apparié, IC 95 % ({S['n_boot']} tirages, graine {S['seed']})", "",
          "| Comparaison | ΔHit@10 | ΔR@10 | ΔMRR@20 | ΔnDCG@10 | ΔMauv. société @10 |", "|---|---|---|---|---|---|"]
    for name, ms in S["bootstrap"].items():
        L.append(f"| {name} | " + " | ".join(ci(ms[m]) for m in MAIN) + " |")
    L += ["", "## Questions gagnées / perdues (Hit@10)", "", "| Comparaison | Gagnées | Perdues |", "|---|---|---|"]
    for name, d in S["gained_lost_hit@10"].items():
        L.append(f"| {name} | {len(d['gagne'])} : {', '.join(d['gagne'])} | {len(d['perd'])} : {', '.join(d['perd'])} |")
    L += ["", f"## Questions ratées par les 8 configurations (Hit@20) : {len(audit)}", "",
          "Annotations non modifiées. Colonnes de contrôle : pages où l'extrait exact apparaît (questions Claude), "
          "pages où tous les nombres de la réponse apparaissent (si réponse connue).", "",
          "| Id | Question | Pages GT | Pages extrait | Pages avec les nombres de la réponse | Top 5 llm_oracle (pages) |", "|---|---|---|---|---|---|"]
    for a in audit:
        L.append(f"| {a['id']} | {a['question'][:90]} | {a['gold_pages']} | {a['evidence_pages'] or '—'} | "
                 f"{a['pages_with_all_answer_numbers'] or '—'} | {[t['pages'] for t in a['top5_llm_oracle']]} |")
    return "\n".join(L) + "\n"


def main() -> None:
    R = run()
    S = summarize(R)
    audit = failure_audit(R, S)
    es_hist = 0.831  # results/results.md, etape 4, "bm25 · raw" Recall@10 (= Hit@10 ici)
    sanity = {"python_raw_none_hit@10": S["configs"]["raw_none"]["all"]["hit@10"], "es_bm25_raw_hit@10": es_hist}
    S["sanity"] = sanity
    S["failure_audit"] = audit
    som = {d["id"]: {"chapter": d["chapter"], "section": d["section"]} for d in R["docs"]}
    S["meta_coverage"] = {"chunks_with_chapter": sum(bool(v["chapter"]) for v in som.values()),
                          "chunks_with_section": sum(bool(v["section"]) for v in som.values()), "n": len(som)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(S, indent=1, ensure_ascii=False))
    (OUT / "tables.md").write_text(tables(S, audit, sanity), encoding="utf-8")
    print(f"meta : {S['meta_coverage']}")
    print(f"-> {OUT / 'tables.md'}")


if __name__ == "__main__":
    main()
