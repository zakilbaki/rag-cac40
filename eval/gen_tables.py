"""Generation avec BASE, Q0 et Q2 sur les 40 questions tableau et multi-hop (juge v3, generateur inchange).

BASE = baseline full_v3 (generations et jugements en cache).
Q0   = src.search.retrieve(use_tables=True, quota=0) : representation C pour le reranker ;
Q2   = src.search.retrieve(use_tables=True, quota=2) : configuration retenue (cac40_tables, 2 candidats).
Scores du reranker relus dans les caches de l'etude (identiques a la recherche en direct, controle 178 / 178).
Une question dont les 10 chunks transmis sont ceux de BASE, dans le meme ordre, reprend la generation et le
jugement de BASE (meme prompt, meme contexte) ; les autres sont generees puis jugees.
Reference de bruit : ctx_ab (A2 − A, meme contexte regenere).

    python -m eval.gen_tables --phases retrieve generate judge report --configs Q0 Q2
    NUMERIC_CHECK=v2 RAG_PROMPT=v2 python -m eval.gen_tables --phases generate judge report --configs Q2_v2

Seules les configs de --configs sont generees et jugees ; les autres sont relues dans leur cache.
"""

from __future__ import annotations

import argparse
import json
import logging
import time

from eval import context_ab as ab
from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from eval import rag_eval as ev
from src import table_repr as tr

BASE = ev.OUT / "full_v3"
OUT = ev.OUT / "gen_tables"
CONFIGS = {"Q0": 0, "Q2": 2, "Q2_v2": 2}  # Q2_v2 : contexte Q2, RAG_PROMPT=v2 et NUMERIC_CHECK=v2
PAIRS = [("Q0", "BASE"), ("Q2", "BASE"), ("Q2", "Q0"), ("Q2_v2", "Q2")]
log = logging.getLogger("gen_tables")


def retrieve_all(anns: dict, base: dict) -> dict[str, dict[str, list[dict]]]:
    """Hits (top 10) de Q0 et Q2 par question, avec le texte transmis au generateur."""
    from eval.table_index_eval import query_vectors
    from src import search

    rA = qt.Reranker()
    rC = qt.Reranker(path=qt.CACHE / f"rerank_v2m3_tabC_{tr.VERSION}.jsonl", seed=False)
    vecs = query_vectors([a["question"] for a in anns.values()])
    orig, seen = search.table_text, {}

    def read(h):
        t = orig(h)
        seen[t] = (h["id"], t != h["text"])
        return t

    search.table_text = read
    out = {c: {} for c in CONFIGS}
    try:
        for i, a in anns.items():
            q = a["question"]

            def scorer(_, texts, q=q):
                vals = []
                for t in texts:
                    cid, changed = seen[t]
                    s = (rC if changed else rA).s.get(q, {}).get(cid)
                    vals.append(s if s is not None else (rC if changed else rA).scores(q, [{"id": cid, "text": t}])[0])
                return vals

            for c, quota in CONFIGS.items():
                r = search.retrieve(q, size=10, companies=base[i]["companies"], query_vector=vecs[q], use_tables=True,
                                    quota=quota, scorer=scorer)
                out[c][i] = r["hits"]
    finally:
        search.table_text = orig
    return out


def generate(name: str, anns: dict, base: dict, hits: dict, llm=None) -> dict:
    from src import rag

    path, cfg, out = OUT / name / "generations.jsonl", ev.gen_config(), {}
    cache = ev.read_jsonl(path)
    for i, a in anns.items():
        ids = [h["id"] for h in hits[i]]
        if ids == [r["chunk_id"] for r in base[i]["retrieved"]] and cfg == base[i]["config"]:
            out[i] = base[i]  # meme contexte que BASE : generation reprise
            continue
        key = ev.digest([i, a["question"], cfg, ids])
        if key in cache:
            out[i] = cache[key]
            continue
        if llm is None:
            from src.llm import get_llm
            llm = get_llm("gemini", ev.GEMINI_MODEL)
        timer = ev.Timed(llm)
        t0 = time.perf_counter()
        r = rag.answer(a["question"], llm=llm,
                       retrieve_fn=lambda q, size, **kw: {"hits": hits[i][:size], "companies": base[i]["companies"],
                                                          "timings_ms": {}})
        row = {"key": key, "id": i, "config": cfg, **r, "limiter_wait_ms": round(timer.wait_ms, 1),
               "wall_ms": round((time.perf_counter() - t0) * 1000, 1)}
        ev.append_jsonl(path, row)
        out[i] = row
        log.info("%s %s : %s", name, i, r["status"])
    return out


def report(anns: dict, runs: dict, same: dict) -> str:
    sample = [{"id": i} for i in anns]
    L = ["# Génération avec BASE, Q0 et Q2 (40 questions tableau et multi-hop)", "",
         "Même générateur, même prompt, juge v3. Q0 = BASE + représentation C pour le reranker ; Q2 = Q0 + 2 "
         "candidats de `cac40_tables` (configuration retenue). Une question au contexte identique à BASE reprend "
         "la génération et le jugement de BASE. Écarts appariés, IC 95 % par bootstrap (10 000 tirages).", "",
         "- Contexte identique à BASE (mêmes 10 chunks, même ordre) : " + " ; ".join(f"{c} {n} / {len(anns)}" for c, n in same.items()) + ".",
         "- Bruit de génération (ctx_ab, même contexte regénéré, 40 autres questions) : voir "
         "`results/rag_eval/ctx_ab/report.md`, ligne A2 − A.", ""]
    pairs = [(x, y) for x, y in PAIRS if x in runs and y in runs]
    if "Q2_v2" in runs:
        L += ["- Q2_v2 = contexte Q2, prompt v2 (`RAG_PROMPT=v2`) et contrôle numérique v2 (`NUMERIC_CHECK=v2`) ; "
              "Q2_v2 − Q2 mesure l'intervention sur la génération, à contexte identique.", ""]
    for lev in [None, "tableau", "multi-hop"]:
        ids = [i for i in anns if lev is None or ev.question_level(anns[i]) == lev]
        sub = [x for x in sample if x["id"] in ids]
        res = ab.compare(sub, {i: anns[i] for i in ids}, runs)
        L += [f"## {lev or 'Les 40 questions'} ({len(ids)})", "",
              "| Métrique | " + " | ".join(runs) + " | " + " | ".join(f"{x} − {y}" for x, y in pairs) + " |",
              "|---" * (1 + len(runs) + len(pairs)) + "|"]
        for lab, k, n, d in ab.METRICS:
            if lab.startswith("Abstention"):
                continue  # 40 questions a reponse attendue : pas de question sans reponse
            rows = {c: res["scores"][c] for c in runs}
            v = {c: ev.ratio(sum(float(n(s)) for s in rows[c] if k(s)), sum(float(d(s)) for s in rows[c] if k(s)))
                 for c in runs}
            diffs = [ab.fmt_diff(ab.paired_boot(rows[y], rows[x], k, n, d)) for x, y in pairs]
            L.append(f"| {lab} | " + " | ".join(ev.fmt(v[c]) for c in runs) + " | " + " | ".join(diffs) + " |")
        st = {c: {} for c in runs}
        for c in runs:
            for s in res["scores"][c]:
                st[c][s["status"]] = st[c].get(s["status"], 0) + 1
        L += ["", "Statuts : " + " ; ".join(f"{c} " + ", ".join(f"{k} {v}" for k, v in sorted(st[c].items())) for c in runs), ""]
    full = ab.compare(sample, anns, runs)["scores"]
    L += ["## Questions qui changent (correcte = toutes les affirmations justes et faits requis présents)", ""]
    for c, ref in [(x, y) for x, y in pairs if y != "Q0"]:
        L.append(f"### {c} contre {ref}")
        L.append("")
        for sb, sc in zip(full[ref], full[c]):
            if (sb["question_correct"], sb["req_correct"], sb["status"]) != (sc["question_correct"], sc["req_correct"], sc["status"]):
                L.append(f"- {sb['id']} ({ev.question_level(anns[sb['id']])}) : {ab_verdict(sb)} → {ab_verdict(sc)}")
        L.append("")
    return "\n".join(L) + "\n"


def ab_verdict(s: dict) -> str:
    return f"{s['status']}, {'correcte' if s['question_correct'] else 'non correcte'}, {s['req_correct']}/{s['n_required']} requis"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--phases", nargs="+", default=["retrieve", "generate", "judge", "report"])
    ap.add_argument("--configs", nargs="+", default=["Q0", "Q2"], choices=list(CONFIGS), help="configs a generer")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers", "qt_retrieval"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer" and ev.question_level(a) in tg.LEVELS}
    base = {r["id"]: r for r in ev.read_jsonl(BASE / "generations.jsonl").values()}
    base_j = {r["id"]: r for r in ev.read_jsonl(BASE / "judgments.jsonl").values()}
    hits_path = OUT / "hits.json"
    if "retrieve" in args.phases or not hits_path.exists():
        hits = retrieve_all(anns, base)
        OUT.mkdir(parents=True, exist_ok=True)
        hits_path.write_text(json.dumps(hits, ensure_ascii=False), encoding="utf-8")
    hits = json.loads(hits_path.read_text(encoding="utf-8"))
    runs, same = {"BASE": (base, base_j)}, {}
    from src.config import NUMERIC_CHECK, RAG_PROMPT

    for c in args.configs:  # chaque variante tourne avec ses propres options
        want = "v2" if c.endswith("_v2") else "v1"
        if (RAG_PROMPT, NUMERIC_CHECK) != (want, want):
            raise SystemExit(f"{c} : lancer avec RAG_PROMPT={want} NUMERIC_CHECK={want}")
    for c in [x for x in CONFIGS if x in args.configs or (OUT / x / "generations.jsonl").exists()]:
        run = c in args.configs
        if "generate" in args.phases and run:
            gens = generate(c, anns, base, hits[c.split("_")[0]])  # Q2_v2 : contextes de Q2
        else:  # relecture : contexte identique a BASE -> generation de BASE
            cached = {r["id"]: r for r in ev.read_jsonl(OUT / c / "generations.jsonl").values()}
            gens = {i: cached.get(i, base[i]) for i in anns}
        reused = {i for i in anns if gens.get(i, {}).get("key") == base[i]["key"]}
        same[c] = len(reused)
        new = {i: g for i, g in gens.items() if i not in reused}
        juds = ev.judge([anns[i] for i in new], new, OUT / c) if "judge" in args.phases and run else \
            {r["id"]: r for r in ev.read_jsonl(OUT / c / "judgments.jsonl").values()}
        runs[c] = (gens, {**{i: base_j[i] for i in reused}, **juds})
    if "report" in args.phases:
        (OUT / "report.md").write_text(report(anns, runs, same), encoding="utf-8")
        print("-> results/rag_eval/gen_tables/report.md")


if __name__ == "__main__":
    main()
