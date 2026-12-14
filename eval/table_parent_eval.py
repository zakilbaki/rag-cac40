"""Table Retriever sur fragments et expansion Parent-Child : comparaison sur les 178 questions, retrieval seul.

Configurations (memes listes du retriever general pour toutes, top 10, metriques sur le texte de preuve) :
    A (BASE)       : pipeline principale actuelle ;
    Q0             : BASE + representation C pour le reranker ;
    Q2 ancien      : Q0 + 2 nouveaux candidats de cac40_tables (eval/table_quota.py) ;
    Q2 fragments   : Q0 + 2 fragments de cac40_table_fragments (src/table_retriever.py), preuve = fragment original ;
    Q2 + parent    : Q2 fragments + expansion Parent-Child des fragments du top 10 ;
    Q2 + reference : Q2 fragments + candidats suivants du classement (rangs 11 et plus), jusqu'au meme nombre de
                     tokens que l'expansion pour la question (budget comparable).
Aucun appel API, aucune reindexation des index existants, pipeline principale inchangee.

    python -m eval.table_parent_eval
"""

from __future__ import annotations

import json
import logging
import re
import time

import numpy as np

from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from eval import rag_eval as ev
from eval import table_rerank as trr
from eval.context_ab import paired_boot
from eval.table_index_eval import lists_for, query_vectors, wfuse
from eval.table_quota import candidates
from src import table_repr as tr
from src import table_retriever as rt
from src.table_fragment_repr import VERSION
from src.search import interleave
from src.table_store import Store, count

OUT = trr.OUT
NAMES = ["A (BASE)", "Q0", "Q2 ancien", "Q2 fragments", "Q2 + parent", "Q2 + référence"]
PAGE = re.compile(r"-p(\d{4})-t\d+$")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    from src.search import _client

    es = _client()
    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer"}
    rA = qt.Reranker()
    rC = qt.Reranker(path=qt.CACHE / f"rerank_v2m3_tabC_{tr.VERSION}.jsonl", seed=False)
    rF = qt.Reranker(path=qt.CACHE / f"rerank_v2m3_frag_{VERSION}.jsonl", seed=False)
    base = qt.run_config("BASE", list(anns.values()), rA)
    chunks, tables, store = trr.load_chunks(), trr.load_tables(), Store.load()
    vecs = query_vectors([a["question"] for a in anns.values()])
    ms = {"général + ancien index": [], "fragments": [], "expansion": []}
    lists, flists = {}, {}
    for i, a in anns.items():
        lists[i], t = lists_for(a["question"], vecs[a["question"]], base[i]["companies"])
        ms["général + ancien index"].append(t)
        t0 = time.perf_counter()
        flists[i] = [rt.search_pieces(a["question"], vecs[a["question"]], c, es) for c in base[i]["companies"] or [None]]
        ms["fragments"].append((time.perf_counter() - t0) * 1000)
    ids = {h["id"] for L in lists.values() for g in L for x in g["gen"] + g["tab"] for h in x[:qt.DEPTH]}
    reps, _ = trr.representations(chunks, tables, sorted(ids))
    meta = lambda i: {"id": i, "company": chunks[i]["company"], "pages": chunks[i]["pages"], "text": chunks[i]["text"],
                      "kind": "chunk"}

    def chunk_scores(q: str, hits: list[dict]) -> dict[str, float]:
        changed = [h for h in hits if trr.text_of("C", h, reps, {}) != h["text"]]
        same = [h for h in hits if h not in changed]
        s = dict(zip([h["id"] for h in same], rA.scores(q, same)))
        return s | dict(zip([h["id"] for h in changed], rC.scores(q, [{**h, "text": trr.text_of("C", h, reps, {})} for h in changed])))

    def frag_hit(f: dict) -> dict:
        return {"id": f["chunk_id"], "company": f["company"], "pages": f["page_numbers"], "text": f["chunk"],
                "kind": "fragment", "frag": f}

    runs = {n: {} for n in NAMES}
    extra = {n: {} for n in NAMES}  # tokens ajoutes, tableaux pertinents
    injected, dup_skipped = [], 0
    for i, a in anns.items():
        q = a["question"]
        groups = {n: [] for n in ["Q0", "Q2 ancien", "Q2 fragments"]}
        tops = {n: [] for n in groups}
        pool = []
        for g, fl in zip(lists[i], flists[i]):
            gen = wfuse([(1.0, g["gen"][0]), (1.0, g["gen"][1])])
            tab = wfuse([(1.0, g["tab"][0]), (1.0, g["tab"][1])])
            pool += [meta(h["id"]) for h in gen]
            frags = rt.fuse_pieces(fl)
            keep = [meta(h["id"]) for h in gen[:qt.DEPTH - rt.QUOTA]]
            cov = rt.covered_rows(keep, reps)
            inj = rt.inject(frags, cov)
            dup_skipped += sum(1 for f in frags[:10] if f.get("row_start") is not None
                               and rt.frag_rows(f) <= cov.get(f["table_id"], set()))
            injected.append(len(inj))
            cands = {"Q0": [meta(c[0]) for c in candidates(gen, tab, 0)],
                     "Q2 ancien": [meta(c[0]) for c in candidates(gen, tab, rt.QUOTA)],
                     "Q2 fragments": [meta(h["id"]) for h in gen[:qt.DEPTH - len(inj)]] + [frag_hit(f) for f in inj]}
            for n, cs in cands.items():
                ch = [h for h in cs if h["kind"] == "chunk"]
                fh = [h for h in cs if h["kind"] == "fragment"]
                s = chunk_scores(q, ch)
                s |= dict(zip([h["id"] for h in fh], rF.scores(q, [{"id": h["frag"]["piece_id"], "text": h["frag"]["text"]} for h in fh])))
                groups[n].append(sorted(cs, key=lambda h: -s[h["id"]]))
                tops[n] += cs
        for n in groups:
            runs[n][i] = {"final": tg.final_of(groups[n]), "top": tops[n], "pool": pool}
        runs["A (BASE)"][i] = base[i]
        # expansion Parent-Child
        t0 = time.perf_counter()
        final = runs["Q2 fragments"][i]["final"]
        present = rt.covered_rows([h for h in final if h.get("kind") == "chunk"], reps)
        for h in final:
            if h.get("kind") == "fragment":
                present.setdefault(h["frag"]["table_id"], set()).update(rt.frag_rows(h["frag"]))
        exp_final, added, exp_tables = [], 0, []
        for h in final:
            if h.get("kind") == "fragment":
                e = rt.expand(h["frag"], store, present)
                if e["text"]:
                    h = {**h, "text": h["text"] + "\n\n" + e["text"], "pages": sorted(set(h["pages"]) | set(e["pages"]))}
                    added += e["tokens"]
                    exp_tables += e["tables"]
            exp_final.append(h)
        ms["expansion"].append((time.perf_counter() - t0) * 1000)
        runs["Q2 + parent"][i] = {**runs["Q2 fragments"][i], "final": exp_final}
        # reference : candidats suivants du classement, meme budget de tokens
        order = groups["Q2 fragments"][0] if len(groups["Q2 fragments"]) == 1 else interleave(groups["Q2 fragments"], 100)
        seen = {h["id"] for h in final}
        ref, got = list(final), 0
        for h in order:
            if got >= added:
                break
            if h["id"] not in seen:
                ref.append(h)
                got += count(h["text"])
        runs["Q2 + référence"][i] = {**runs["Q2 fragments"][i], "final": ref}
        for n in NAMES:
            extra[n][i] = {"tokens": added if n == "Q2 + parent" else got if n == "Q2 + référence" else 0}
        extra["Q2 + parent"][i]["exp_tables"] = exp_tables
    # tableaux pertinents : tableaux distincts du contexte sur une page requise
    for n in NAMES:
        for i, a in anns.items():
            req = {p for f in a["key_facts"] if f["required"] for p in f["evidence_pages"]}
            tids = set()
            for h in runs[n][i]["final"]:
                if h.get("kind") == "fragment":
                    tids.add(h["frag"]["table_id"])
                elif h["id"] in reps:
                    tids |= {f"{rt.DOC_ID[h['company']]}-p{b['table'][0]:04d}-t{b['table'][1]}"
                             for b in reps[h["id"]]["blocks"] if b["table"] is not None}
            tids |= set(extra[n][i].get("exp_tables", []))
            extra[n][i]["tables"] = sum(1 for t in tids if t.startswith(rt.DOC_ID[a["company"]] + "-")
                                        and int(PAGE.search(t).group(1)) in req)
    sc = {n: {i: qt.question_scores(anns[i], runs[n][i]) for i in anns} for n in NAMES}
    metrics = trr.MAIN

    def table(ids: list[str]) -> list[str]:
        L = ["| Config | " + " | ".join(metrics) + " | valeurs trouvées | tableaux pertinents (moy.) | tokens ajoutés (moy.) |",
             "|---|" + "---|" * (len(metrics) + 3)]
        for n in NAMES:
            L.append(f"| {n} | " + " | ".join(trr.value([sc[n][i] for i in ids], m) for m in metrics)
                     + f" | {sum(sc[n][i]['value_found'] for i in ids)} / {sum(sc[n][i]['value_total'] for i in ids)}"
                     + f" | {np.mean([extra[n][i]['tables'] for i in ids]):.2f} | {np.mean([extra[n][i]['tokens'] for i in ids]):.0f} |")
        pairs = [("Q0", "A (BASE)"), ("Q2 ancien", "Q0"), ("Q2 fragments", "Q0"), ("Q2 fragments", "Q2 ancien"),
                 ("Q2 + parent", "Q2 fragments"), ("Q2 + parent", "Q2 + référence"), ("Q2 + parent", "A (BASE)")]
        L += ["", "| Écart (pts) [IC 95 %] | " + " | ".join(metrics) + " |", "|---|" + "---|" * len(metrics)]
        for x, y in pairs:
            L.append(f"| {x} − {y} | " + " | ".join(
                trr.pts(paired_boot([sc[y][i] for i in ids], [sc[x][i] for i in ids], *trr.METRIC[m][1:])) for m in metrics) + " |")
        return L

    exp_q = [i for i in anns if extra["Q2 + parent"][i]["tokens"] > 0]
    L = ["# Table Retriever sur fragments et expansion Parent-Child (178 questions, retrieval seul)", "",
         "A = BASE ; Q0 = BASE + C ; Q2 ancien = Q0 + 2 candidats de `cac40_tables` ; Q2 fragments = Q0 + 2 fragments "
         "de `cac40_table_fragments` (RRF interne BM25 + BGE-M3, dédoublonnage par chunk_id et par provenance, un "
         "fragment par tableau) ; Q2 + parent = expansion Parent-Child des fragments du top 10 ; Q2 + référence = "
         "candidats suivants du classement, même nombre de tokens que l'expansion. Métriques sur le texte de preuve "
         f"(fragment original, plus le contexte ajouté). Écarts appariés, IC 95 % par bootstrap ({ev.N_BOOT} tirages). "
         "Q2 a été choisi sur ces 178 questions : écarts optimistes. Jeu de test indépendant non touché.", "",
         f"- Fragments injectés par recherche de société : moyenne {np.mean(injected):.2f} ; fragments écartés parce "
         f"que déjà couverts par un chunk général (10 premiers du Table Retriever) : {dup_skipped}.",
         f"- Expansion : {len(exp_q)} questions sur {len(anns)} ; tokens ajoutés par question concernée : médiane "
         f"{np.median([extra['Q2 + parent'][i]['tokens'] for i in exp_q]) if exp_q else 0:.0f}, max "
         f"{max([extra['Q2 + parent'][i]['tokens'] for i in exp_q], default=0)}.",
         "- Latence (médiane par question) : " + " ; ".join(f"{k} {np.median(v):.0f} ms" for k, v in ms.items())
         + ". Le reranker lit toujours 20 paires par société : coût inchangé.",
         f"- Paires reclassées nouvelles : A {rA.computed}, C {rC.computed}, fragments {rF.computed}.", "",
         f"## Global ({len(anns)} questions)", ""] + table(list(anns))
    for lev in dict.fromkeys(ev.question_level(a) for a in anns.values()):
        sub = [i for i in anns if ev.question_level(anns[i]) == lev]
        L += ["", f"## {lev} ({len(sub)} questions)", ""] + table(sub)
    L += ["", "## Questions qui bougent (contexte complet)", ""]
    for x, y in [("Q2 fragments", "Q0"), ("Q2 fragments", "Q2 ancien"), ("Q2 + parent", "Q2 fragments"),
                 ("Q2 + parent", "Q2 + référence")]:
        up = [i for i in anns if sc[x][i]["complete"] and not sc[y][i]["complete"]]
        down = [i for i in anns if sc[y][i]["complete"] and not sc[x][i]["complete"]]
        L.append(f"- {x} contre {y} : gagné {len(up)} ({', '.join(up) or '—'}) ; perdu {len(down)} ({', '.join(down) or '—'}).")
    (OUT / "parent_child.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (OUT / "scores_parent_child.json").write_text(json.dumps({"scores": sc, "extra": extra}, ensure_ascii=False), encoding="utf-8")
    print(f"-> results/table_repr/parent_child.md ; paires calculées A {rA.computed}, C {rC.computed}, F {rF.computed}")


if __name__ == "__main__":
    main()
