"""Representations des tableaux pour le reranking (src/table_repr.py), retrieval seul, 40 questions tableau et multi-hop.

Configurations, toutes sur les memes 20 candidats que BASE (premiers de la RRF), meme reranker, top 10 :
- A : chunk original (= BASE) ;
- B : en-tetes restaurees ; C : texte structure ; D : contexte enrichi + B ;
- RRF : ordre de la fusion, sans reranker.
Seuls les chunks avec tableau changent de texte. Un chunk dont le texte ne change pas garde le score de A (meme paire).
Scores en cache, un fichier par representation (.cache/qt/rerank_v2m3_tab<X>_<version>.jsonl).
Metriques sur le chunk original. Aucun appel API, aucune reindexation, pipeline principale inchangee.

    python -m eval.table_rerank                 # reranking (paires absentes du cache), latence en direct, rapport
    python -m eval.table_rerank --no-latency    # reprend la latence mesuree au lancement precedent
"""

from __future__ import annotations

import argparse
import json
import logging
import time
from collections import Counter

import numpy as np

from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from eval import rag_eval as ev
from eval.context_ab import paired_boot
from src import table_repr as tr
from src.config import CHUNKS_PATH, EXTRACT_DIR, RERANK_MAX_LEN, RERANK_MODEL, RERANK_REVISION, REPORTS

REPRS = ["A", "B", "C", "D"]
CONFIGS = ["A", "RRF", "B", "C", "D"]
MAIN = ["Page Recall@10", "Fact Page Recall@10", "Value Recall@10", "Contexte complet@10", "MRR@10"]
METRIC = {m[0]: m for m in qt.METRICS}
OUT = ev.ROOT / "results/table_repr"
# Exemples avant/apres (chunk avec tableau parmi les 20 candidats, question), choisis apres lecture des resultats :
# en-tete a deux niveaux restauree, chunk sur deux pages (deux tableaux, C partiel), C reussi, repli de C
# et effet indirect (les autres tableaux transformes passent devant), cellules a valeurs multiples.
EXAMPLES = [("Safran-2025-00244", "u-saf-08"), ("TotalEnergies-2025-02320", "u-tte-09"),
            ("Safran-2025-00240", "u-saf-06"), ("LVMH-2025-00006", "u-lvmh-18"), ("LVMH-2025-00218", "u-lvmh-10")]

log = logging.getLogger("table_rerank")


# ---------- donnees ----------

def load_chunks(path=CHUNKS_PATH) -> dict[str, dict]:
    return {c["id"]: c for c in (json.loads(x) for x in path.read_text(encoding="utf-8").split("\n") if x.strip())}


def load_tables(extract_dir=EXTRACT_DIR) -> dict[tuple[str, int], list[str]]:
    """Tableaux de chaque page, tels que src.extract les a ecrits."""
    out = {}
    for r in REPORTS:
        path = extract_dir / r["file"].replace(".pdf", ".jsonl")
        for x in path.read_text(encoding="utf-8").split("\n"):
            if x.strip():
                p = json.loads(x)
                out[(r["company"], p["page"])] = p["tables"]
    return out


def page_tables(chunk: dict, tables: dict) -> list[tuple[int, int, str]]:
    return [(p, k, md) for p in chunk["pages"] for k, md in enumerate(tables.get((chunk["company"], p), []))]


def representations(chunks: dict, tables: dict, ids) -> tuple[dict, dict]:
    """B et C (src/table_repr.py) de chaque chunk avec tableau ; temps de transformation par chunk (ms)."""
    reps, ms = {}, {}
    for i in ids:
        c = chunks[i]
        if c["has_table"]:
            t0 = time.perf_counter()
            reps[i] = tr.represent(c, page_tables(c, tables))
            ms[i] = (time.perf_counter() - t0) * 1000
    return reps, ms


def text_of(name: str, h: dict, reps: dict, contexts: dict) -> str:
    r = reps.get(h["id"])
    if name == "A" or r is None:
        return h["text"]
    return tr.ctx_text(contexts.get(h["id"], ""), r["B"]) if name == "D" else r[name]


# ---------- reranking ----------

def ranked(question: str, group: list[dict], base: qt.Reranker, rx: qt.Reranker | None, text) -> list[dict]:
    """Ordre du reranker : score de la representation pour un chunk dont le texte change, score de A sinon.
    Egalite : ordre de la RRF."""
    sc = dict(zip([h["id"] for h in group], base.scores(question, group)))
    changed = [h for h in group if text(h) != h["text"]]
    if rx is not None and changed:
        sc.update(zip([h["id"] for h in changed], rx.scores(question, [{**h, "text": text(h)} for h in changed])))
    return sorted(group, key=lambda h: -sc[h["id"]])


def runs_for(anns: dict, base_run: dict, hits: dict, reps: dict, contexts: dict, rerankers: dict) -> dict:
    runs = {c: {} for c in CONFIGS}
    for i, a in anns.items():
        groups = tg.by_company([hits[h["id"]] for h in base_run[i]["top"]], base_run[i]["companies"])
        for c in CONFIGS:
            if c == "RRF":
                g = groups
            else:
                text = lambda h, c=c: text_of(c, h, reps, contexts)
                g = [ranked(a["question"], grp, rerankers["A"], rerankers.get(c), text) for grp in groups]
            runs[c][i] = {"final": tg.final_of(g), "top": base_run[i]["top"], "pool": base_run[i]["pool"], "groups": g}
    return runs


def pair_lengths(anns: dict, base_run: dict, hits: dict, reps: dict, contexts: dict, tok) -> dict:
    """Tokens de chaque paire (question, texte) telle que le reranker la lit, par representation."""
    out = {x: [] for x in REPRS}
    for i, a in anns.items():
        req = {p for f in a["key_facts"] if f["required"] for p in f["evidence_pages"]}
        for h in (hits[x["id"]] for x in base_run[i]["top"]):
            for x in REPRS:
                out[x].append({"n": len(tok(a["question"], text_of(x, h, reps, contexts))["input_ids"]),
                               "table": h["id"] in reps, "proof": qt.on_pages(h, a["company"], req)})
    return out


def live_latency(anns: dict, base_run: dict, hits: dict, reps: dict, contexts: dict) -> dict:
    """Reranker seul, en direct (sans cache), 20 paires par question et par representation, apres chauffe."""
    from src.search import rerank_scores

    ms = {x: [] for x in REPRS}
    for k, (i, a) in enumerate(anns.items()):
        top = [hits[h["id"]] for h in base_run[i]["top"]]
        texts = {x: [text_of(x, h, reps, contexts) for h in top] for x in REPRS}
        if k == 0:
            rerank_scores(a["question"], texts["C"])  # chauffe
        for x, t in texts.items():
            t0 = time.perf_counter()
            rerank_scores(a["question"], t)
            ms[x].append(round((time.perf_counter() - t0) * 1000))
    return ms


# ---------- rapport ----------

def pts(d: dict) -> str:
    return f"{d['diff'] * 100:+.0f} [{d['ci95'][0] * 100:+.0f} ; {d['ci95'][1] * 100:+.0f}]"


def value(rows: list[dict], label: str) -> str:
    return ev.fmt(qt.boot_metric(rows, *METRIC[label][1:])["value"])


def values_table(scores: dict, ids: list[str]) -> list[str]:
    L = ["| Config | " + " | ".join(MAIN) + " |", "|---|" + "---|" * len(MAIN)]
    for c in CONFIGS:
        L.append(f"| {c} | " + " | ".join(value([scores[c][i] for i in ids], lab) for lab in MAIN) + " |")
    return L


def diff_table(scores: dict, pairs: list[tuple[str, str]], ids: list[str]) -> list[str]:
    L = ["| Écart (pts) [IC 95 %] | " + " | ".join(MAIN) + " |", "|---|" + "---|" * len(MAIN)]
    for a, b in pairs:
        cells = [pts(paired_boot([scores[b][i] for i in ids], [scores[a][i] for i in ids], *METRIC[lab][1:])) for lab in MAIN]
        L.append(f"| {a} − {b} | " + " | ".join(cells) + " |")
    return L


def q_cell(s: dict) -> str:
    vr = f"{s['value_found']}/{s['value_total']}" if s["value_total"] else "—"
    return f"{ev.fmt(s['page_recall'])} · {vr} · {'oui' if s['complete'] else 'non'} · {s['rr']:.2f}"


def changes(scores: dict, anns: dict) -> list[str]:
    ids = list(anns)
    key = lambda s: (s["page_recall"], s["value_found"], s["complete"], round(s["rr"], 4))
    L = []
    for c in ["RRF", "B", "C", "D"]:
        up = [i for i in ids if key(scores[c][i]) > key(scores["A"][i]) and key(scores[c][i]) != key(scores["A"][i])]
        better = [i for i in ids if scores[c][i]["complete"] and not scores["A"][i]["complete"]]
        worse = [i for i in ids if scores["A"][i]["complete"] and not scores[c][i]["complete"]]
        pr_up = [i for i in ids if scores[c][i]["page_recall"] > scores["A"][i]["page_recall"]]
        pr_down = [i for i in ids if scores[c][i]["page_recall"] < scores["A"][i]["page_recall"]]
        vr_up = [i for i in ids if scores[c][i]["value_found"] > scores["A"][i]["value_found"]]
        vr_down = [i for i in ids if scores[c][i]["value_found"] < scores["A"][i]["value_found"]]
        del up
        L.append(f"- {c} contre A : contexte complet gagné {len(better)} ({', '.join(better) or '—'}), perdu "
                 f"{len(worse)} ({', '.join(worse) or '—'}) ; Page Recall en hausse {len(pr_up)} "
                 f"({', '.join(pr_up) or '—'}), en baisse {len(pr_down)} ({', '.join(pr_down) or '—'}) ; valeurs "
                 f"trouvées en hausse {len(vr_up)} ({', '.join(vr_up) or '—'}), en baisse {len(vr_down)} "
                 f"({', '.join(vr_down) or '—'}).")
    moved = [i for i in ids if any(q_cell(scores[c][i]) != q_cell(scores["A"][i]) for c in CONFIGS)]
    L += ["", f"Détail des {len(moved)} questions dont un score change (Page Recall · valeurs trouvées · contexte "
          "complet · rang réciproque de la première preuve) :", "",
          "| Question | Catégorie | " + " | ".join(CONFIGS) + " |", "|---|---|" + "---|" * len(CONFIGS)]
    for i in moved:
        L.append(f"| {i} | {ev.question_level(anns[i])} | " + " | ".join(q_cell(scores[c][i]) for c in CONFIGS) + " |")
    return L


def proof_ranks(anns: dict, runs: dict, reps: dict) -> dict:
    """Rang (1 a 20, apres reranking) des chunks de preuve (sur une page requise), tableaux et texte separes."""
    out = {c: {"tableau": [], "texte": []} for c in CONFIGS}
    for i, a in anns.items():
        req = {p for f in a["key_facts"] if f["required"] for p in f["evidence_pages"]}
        for c in CONFIGS:
            for g in runs[c][i]["groups"]:
                for r, h in enumerate(g, 1):
                    if qt.on_pages(h, a["company"], req):
                        out[c]["tableau" if h["id"] in reps else "texte"].append(r)
    return out


def length_rows(lengths: dict) -> list[str]:
    L = [f"| Représentation | paires | tokens par paire (médiane) | paires > {RERANK_MAX_LEN} (toutes) | "
         f"paires > {RERANK_MAX_LEN} (chunks avec tableau) | tokens coupés (médiane / max) | paires de preuve tronquées |",
         "|---|---|---|---|---|---|---|"]
    for x, rows in lengths.items():
        cut = [r["n"] - RERANK_MAX_LEN for r in rows if r["n"] > RERANK_MAX_LEN]
        tab = [r for r in rows if r["table"]]
        proof = [r for r in rows if r["proof"]]
        L.append(f"| {x} | {len(rows)} | {int(np.median([r['n'] for r in rows]))} | {len(cut)} "
                 f"({ev.fmt(len(cut) / len(rows))}) | {sum(r['n'] > RERANK_MAX_LEN for r in tab)} / {len(tab)} "
                 f"({ev.fmt(sum(r['n'] > RERANK_MAX_LEN for r in tab) / len(tab))}) | "
                 f"{int(np.median(cut)) if cut else 0} / {max(cut, default=0)} | "
                 f"{sum(r['n'] > RERANK_MAX_LEN for r in proof)} / {len(proof)} |")
    return L


def status_rows(reps: dict, label: str) -> list[str]:
    n = len(reps)
    blocks = [b for r in reps.values() for b in r["blocks"]]
    L = [f"| {label} | chunks avec tableau | B transformé | B partiel | B repli | C transformé | C partiel | C repli | "
         "aucun tableau reconnu |", "|---|---|---|---|---|---|---|---|---|"]
    sb, sc = Counter(r["status"]["B"] for r in reps.values()), Counter(r["status"]["C"] for r in reps.values())
    f = lambda k: f"{k} ({ev.fmt(k / n)})"
    L.append(f"| chunks | {n} | {f(sb['transformé'])} | {f(sb['partiel'])} | {f(sb['repli'])} | {f(sc['transformé'])} | "
             f"{f(sc['partiel'])} | {f(sc['repli'])} | {f(sb['sans tableau reconnu'])} |")
    restored = sum(b["restored"] > 0 for b in blocks)
    why = Counter(b["C"] for b in blocks if b["C"] != "ok")
    L += ["", f"Blocs de tableau : {len(blocks)} ; tableau d'origine retrouvé : "
          f"{sum(b['table'] is not None for b in blocks)} ; en-têtes remises (B) : {restored} "
          f"({ev.fmt(restored / len(blocks)) if blocks else '—'}) ; C transformé : "
          f"{sum(b['C'] == 'ok' for b in blocks)}. Raisons du repli de C : "
          + " ; ".join(f"{k} {v}" for k, v in why.most_common()) + "."]
    return L


def example(cid: str, qid: str, anns: dict, hits: dict, reps: dict, contexts: dict, runs: dict, scores_by: dict, tok) -> list[str]:
    a, h, r = anns[qid], hits[cid], reps[cid]
    L = [f"### `{cid}` — question `{qid}` ({ev.question_level(a)})", "", f"Question : {a['question']}", "",
         f"Blocs : {json.dumps(r['blocks'], ensure_ascii=False)} ; état B / C : {r['status']['B']} / {r['status']['C']}.", "",
         "| Config | rang après reranking (sur 20) | score | tokens de la paire |", "|---|---|---|---|"]
    for c in CONFIGS:
        rank = next((k for g in runs[c][qid]["groups"] for k, x in enumerate(g, 1) if x["id"] == cid), None)
        sc = scores_by.get(c, {}).get(a["question"], {}).get(cid)
        n = len(tok(a["question"], text_of(c, h, reps, contexts))["input_ids"]) if c != "RRF" else "—"
        L.append(f"| {c} | {rank} | {f'{sc:.4f}' if sc is not None else '—'} | {n} |")
    for name, text in (("A (chunk original)", h["text"]), ("B", r["B"]), ("C", r["C"]),
                       ("D : contexte ajouté devant B", contexts.get(cid, ""))):
        L += ["", f"**{name}**", "", "````text", text, "````"]
    return L


READING = [
    "- **B (en-têtes restaurées) ne change presque rien pour les preuves** : le top 10 change pour 16 questions sur "
    "40, mais Page Recall et Contexte complet ne changent que pour deux d'entre elles (MRR +0) : gain sur u-saf-08 "
    "(en-tête à deux niveaux remise devant la fin d'un tableau coupé), perte sur u-tte-09. Le "
    "reranker lit déjà la plupart des tableaux avec leur en-tête : 23 % des blocs des candidats seulement en manquaient.",
    "- **C (texte structuré) est la seule représentation qui progresse sur toutes les métriques**, avec le reranker : "
    "global Page Recall +5, Contexte complet +5, MRR +8 [+2 ; +16] ; en tableau Page Recall +8, Value Recall +13, "
    "Contexte complet +10, MRR +8, toutes avec une borne basse de l'IC à 0. 3 contextes complets gagnés (u-tte-10, "
    "u-tte-16, u-saf-08), 1 perdu (u-lvmh-20) ; multi-hop neutre. C rejoint ainsi la RRF sans reranker sur ces 40 "
    "questions (C − RRF ≈ 0) tout en gardant le reranker, qui reste utile sur les questions factuelles "
    "(`compare.md` : RRF seule −15 pts de Page Recall en factuel).",
    "- **D (contexte + B)** gagne un peu en Contexte complet (+5 [+0 ; +12], aucun perdu) et en MRR multi-hop, mais "
    "rien en tableau sur le MRR : le contexte aide le reranker à trouver le sujet, pas la ligne du tableau. Comme dans "
    "`targeted40.md`, non concluant.",
    "- **Le gain de C est concentré** : le rang médian des preuves tabulaires ne bouge pas (8 → 9 ; dans le top 10 : 30 → 31 sur 49) ; C remonte "
    "fortement quelques tableaux bien structurés (u-saf-06 : 6 → 1, u-tte-09 : 9 → 2, u-saf-08 : 14 → 3) et "
    "en fait reculer d'autres, restés en repli (u-lvmh-18, exemple 4). 36 % des chunks avec tableau des candidats "
    "restent en repli (54 % du corpus) : en-têtes douteux, cellules à valeurs multiples, en-têtes coupés. Mêler "
    "tableaux transformés et tableaux en repli crée une concurrence inégale.",
    "- **Coûts** : transformation négligeable (0,2 ms par chunk, 1,8 s pour le corpus) ; reranker +0,22 s en P50 pour "
    "C (2,68 → 2,90 s), +0,45 s pour D ; troncature : 11 % des paires tabulaires dépassent 512 tokens avec C "
    "(10 paires de preuve sur 103), 18 % avec D, 0 % avec A.",
    "",
    "**Verdict.** C est la seule piste prometteuse, mais le gain n'est pas encore convaincant au sens strict : IC à "
    "borne basse nulle, 40 questions, et des questions déjà vues pendant la revue des 15 chunks qui a guidé les règles "
    "de transformation. Avant toute phase 3, deux contrôles locaux, sans appel ni réindexation : (1) C sur les 178 "
    "questions (reranking seul, environ 10 minutes sur le Mac) pour vérifier qu'il ne nuit pas aux questions "
    "factuelles et de contexte ; (2) réduire les replis de C (en-têtes douteux) puis refaire la mesure.",
    "",
    "**Phase 3, proposition non implémentée** (à lancer seulement si le contrôle sur 178 questions confirme C) :",
    "",
    "- Index général `cac40_bgem3` inchangé (BM25 + kNN BGE-M3, chunks originaux).",
    "- Index spécialisé `cac40_tables` : un document par chunk avec tableau, champ de recherche = représentation C "
    "(B en cas de repli), embedding BGE-M3 de ce champ ; champs de traçabilité : identifiant du chunk original, "
    "tableau d'origine (société, page, indice, lignes), version de la transformation. Les 14 036 embeddings existants "
    "ne sont pas recalculés : seuls les quelque 6 300 chunks avec tableau sont encodés dans le nouvel index.",
    "- Recherche : quatre listes (BM25 et kNN sur chaque index), fusion RRF pondérée "
    "score = Σ w_liste / (60 + rang), poids de l'index tableaux réglé sur le jeu de développement seulement ; "
    "dédoublonnage par chunk original.",
    "- Reranker : lit la représentation C pour un document de `cac40_tables`, le chunk original sinon.",
    "- Générateur et citations : toujours le chunk original (texte, pages), jamais la représentation C.",
    "- Mesures de passage : Page Recall@10 et Contexte complet@10 en tableau et multi-hop, aucune perte en factuel, "
    "latence ; jeu de test indépendant non touché.",
]


def report(anns, cats, scores, cons, lengths, lat, reps40, ms40, reps_all, ms_all, ranks, ex, same) -> str:
    ids = list(anns)
    n_tab = len(reps40)
    q = {k: np.percentile(v, [50, 95]) for k, v in lat.items()}
    L = ["# Représentations des tableaux pour le reranking (40 questions tableau et multi-hop)", "",
         f"{len(anns)} questions avec réponse (20 tableau, 20 multi-hop). Mêmes {qt.DEPTH} candidats que BASE (premiers "
         f"de la RRF, index `cac40_bgem3`), même reranker (bge-reranker-v2-m3, {RERANK_MAX_LEN} tokens), top {qt.SIZE}. "
         "Seuls les chunks avec tableau changent de texte ; un chunk dont le texte ne change pas garde le score de A. "
         "Métriques sur le chunk original (celui que lit le générateur). Écarts appariés en points, IC 95 % par "
         f"bootstrap ({ev.N_BOOT} tirages). Avec 20 questions par catégorie, seuls des écarts d'environ 10 points sont "
         "lisibles.", "",
         "- A : chunk original (BASE). B : en-têtes du tableau d'origine remises en tête de chaque bloc, intitulés "
         "artificiels `ColN` effacés, lignes et colonnes vides retirées. C : chaque ligne devient « intitulé : "
         "colonne = valeur ; ... » (en-têtes multiniveaux aplatis, rubrique en préfixe) ; repli sur le bloc original "
         "si la structure est douteuse. D : contexte enrichi existant, ligne vide, B. RRF : ordre de la fusion, sans "
         "reranker.",
         f"- Code : `src/table_repr.py` (version `{tr.VERSION}`), essai : `eval/table_rerank.py`. Caches de scores "
         "séparés : `.cache/qt/rerank_v2m3_tab{B,C,D}_" + tr.VERSION + ".jsonl`.",
         f"- Contrôle : A recalculée depuis les candidats = BASE en cache pour {cons} / {len(ids)} questions.", "",
         "## 1. Transformations", "",
         f"### Candidats des 40 questions ({n_tab} chunks avec tableau distincts)", ""]
    L += status_rows(reps40, "40 questions")
    L += ["", f"### Tout le corpus ({len(reps_all)} chunks avec tableau)", ""] + status_rows(reps_all, "corpus")
    L += ["", f"Temps de transformation : {sum(ms_all.values()) / 1000:.1f} s pour tout le corpus, médiane "
          f"{np.median(list(ms_all.values())):.2f} ms par chunk (Python pur, sans modèle).", "",
          "### Longueur des paires (tokenizer du reranker)", ""] + length_rows(lengths)
    L += ["", "## 2. Résultats", "", "### Global (40 questions)", ""] + values_table(scores, ids)
    L += ["", "Top 10 identique à A (mêmes chunks ; même ordre) : " + " ; ".join(
        f"{c} {same[c][0]} ; {same[c][1]}" for c in ["RRF", "B", "C", "D"]) + f" (sur {len(ids)} questions)."]
    L += [""] + diff_table(scores, [("RRF", "A"), ("B", "A"), ("C", "A"), ("D", "A"), ("C", "B"), ("D", "B"),
                                    ("B", "RRF"), ("C", "RRF"), ("D", "RRF")], ids)
    for name, s in cats.items():
        sub = [i for i in ids if i in s]
        L += ["", f"### {name} ({len(sub)} questions)", ""] + values_table(scores, sub)
        L += [""] + diff_table(scores, [("RRF", "A"), ("B", "A"), ("C", "A"), ("D", "A")], sub)
    L += ["", "### Rang des chunks de preuve parmi les 20 candidats (chunk sur une page requise)", "",
          "| Config | preuves tabulaires : rang médian | dans le top 10 | preuves textuelles : rang médian | dans le top 10 |",
          "|---|---|---|---|---|"]
    for c in CONFIGS:
        t, x = ranks[c]["tableau"], ranks[c]["texte"]
        L.append(f"| {c} | {np.median(t):.1f} | {sum(r <= qt.SIZE for r in t)} / {len(t)} | {np.median(x):.1f} | "
                 f"{sum(r <= qt.SIZE for r in x)} / {len(x)} |")
    L += ["", "### Questions améliorées et dégradées", ""] + changes(scores, anns)
    L += ["", "### Latence (Mac MPS, fp16, après chauffe ; reranker seul, 20 paires, en direct)", "",
          "| Représentation | reranker P50 | reranker P95 | transformation (médiane par question) |", "|---|---|---|---|",
          "| RRF | 0 s | 0 s | 0 ms |"]
    per_q = [sum(ms40.get(h, 0) for h in hs) for hs in ex["top_ids"]]
    for x in REPRS:
        tcost = "0 ms" if x == "A" else f"{np.median(per_q):.1f} ms"
        L.append(f"| {x} | {q[x][0] / 1000:.2f} s | {q[x][1] / 1000:.2f} s | {tcost} |")
    L += ["", "## 3. Exemples avant/après", "",
          "Rangs et scores de chaque configuration pour le chunk ; texte exact de chaque représentation. D = contexte "
          "ci-dessous, ligne vide, puis B.", ""]
    for block in ex["blocks"]:
        L += block + [""]
    L += ["## 4. Lecture et suite", ""] + ex["reading"]
    L += ["", "## 5. Limites", "",
          "- 40 questions, 20 par catégorie : seuls des écarts d'environ 10 points sont lisibles ; les exemples ont été "
          "choisis après lecture des résultats.",
          "- Les représentations ne changent que le texte lu par le reranker : candidats, embeddings et index sont ceux "
          "de BASE. Un index spécialisé changerait aussi les candidats (phase 3, non faite).",
          "- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).",
          "- Retrieval seul : l'effet sur les réponses n'est pas mesuré (générateur et juge inchangés, aucun appel)."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-latency", action="store_true", help="reprendre la latence mesuree au lancement precedent")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    from transformers import AutoTokenizer
    from transformers.utils import logging as hf_logging

    from src.rag import load_contexts

    hf_logging.set_verbosity_error()  # avertissement de longueur du tokenizer : la troncature est mesuree ici
    anns = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer" and ev.question_level(a) in tg.LEVELS}
    cats = {lev: {i for i, a in anns.items() if ev.question_level(a) == lev} for lev in tg.LEVELS}
    rerankers = {"A": qt.Reranker()}
    rerankers |= {x: qt.Reranker(path=qt.CACHE / f"rerank_v2m3_tab{x}_{tr.VERSION}.jsonl", seed=False) for x in "BCD"}
    base = qt.run_config("BASE", list(anns.values()), rerankers["A"])
    ids = list(dict.fromkeys(h["id"] for i in anns for h in base[i]["top"]))
    hits, contexts, chunks, tables = tg.fetch_hits(ids), load_contexts(set(ids)), load_chunks(), load_tables()
    assert all(hits[i]["text"] == chunks[i]["text"] for i in ids), "index et data/chunks.jsonl divergent"
    reps40, ms40 = representations(chunks, tables, ids)
    reps_all, ms_all = representations(chunks, tables, list(chunks))
    runs = runs_for(anns, base, hits, reps40, contexts, rerankers)
    cons = sum([h["id"] for h in runs["A"][i]["final"]] == [h["id"] for h in base[i]["final"]] for i in anns)
    scores = {c: {i: qt.question_scores(anns[i], runs[c][i]) for i in anns} for c in CONFIGS}
    tok = AutoTokenizer.from_pretrained(RERANK_MODEL, revision=RERANK_REVISION)
    lengths = pair_lengths(anns, base, hits, reps40, contexts, tok)
    OUT.mkdir(parents=True, exist_ok=True)
    lat_path = OUT / "latency.json"
    if args.no_latency and lat_path.exists():
        lat = json.loads(lat_path.read_text(encoding="utf-8"))
    else:
        lat = live_latency(anns, base, hits, reps40, contexts)
        lat_path.write_text(json.dumps(lat), encoding="utf-8")
    scores_by = {"A": rerankers["A"].s} | {x: {q: {**rerankers["A"].s.get(q, {}), **s} for q, s in rerankers[x].s.items()}
                                            for x in "BCD"}
    ex = {"top_ids": [[h["id"] for h in base[i]["top"]] for i in anns],
          "blocks": [example(c, q, anns, hits, reps40, contexts, runs, scores_by, tok) for c, q in EXAMPLES
                     if q in anns and c in reps40],  # exemple : chunk avec tableau parmi les candidats de la question
          "reading": READING}
    ranks = proof_ranks(anns, runs, reps40)
    ids_of = lambda c, i: [h["id"] for h in runs[c][i]["final"]]
    same = {c: (sum(set(ids_of(c, i)) == set(ids_of("A", i)) for i in anns), sum(ids_of(c, i) == ids_of("A", i) for i in anns))
            for c in CONFIGS}
    with (OUT / "representations_40.jsonl").open("w", encoding="utf-8") as fh:
        for i, r in reps40.items():
            fh.write(json.dumps({"id": i, "version": r["version"], "status": r["status"], "blocks": r["blocks"],
                                 "tokens": {x: len(tok(text_of(x, hits[i], reps40, contexts), add_special_tokens=False)["input_ids"])
                                            for x in REPRS}}, ensure_ascii=False) + "\n")
    (OUT / "scores.json").write_text(json.dumps({"consistency": cons, "scores": scores}, ensure_ascii=False, indent=1),
                                     encoding="utf-8")
    (OUT / "report.md").write_text(report(anns, cats, scores, cons, lengths, lat, reps40, ms40, reps_all, ms_all, ranks, ex, same),
                                   encoding="utf-8")
    print(f"-> {(OUT / 'report.md').relative_to(ev.ROOT)} ; paires calculées : "
          + ", ".join(f"{x} {r.computed}" for x, r in rerankers.items()))


if __name__ == "__main__":
    main()
