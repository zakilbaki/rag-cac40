"""Avec et sans reranker (docs/protocole_query_transformations.md), retrieval seul.

1. RRF seule (top 10 de la fusion, sans reranker) contre BASE, sur les 178 questions avec reponse.
2. Sur les 40 questions tableau et multi-hop : DEC-global, DEC-quota, QR-ajout, QR-remplace et MQ, chacune avec
   le reranker (question d'origine ; sous-question pour DEC-quota) et sans (suffixe -nr : ordre de la RRF).
   Transformations : un appel au generateur par question et par technique, en cache ; les decompositions
   de l'essai cible (eval/qt_targeted.py) sont reprises. Pas de transformation valide : repli sur BASE (ou RRF).
   Le reranker reste dans la pipeline principale : rien n'est change dans src/search.retrieve.

    python -m eval.qt_compare             # appels LLM seulement pour les transformations absentes du cache
    python -m eval.qt_compare --no-api    # depuis le cache, sans appel
"""

from __future__ import annotations

import argparse
import json
import logging
import time

import numpy as np

from eval import qt_retrieval as qt
from eval import qt_targeted as tg
from eval import rag_eval as ev
from eval.context_ab import paired_boot

TECHS = ["DEC-global", "DEC-quota", "QR-ajout", "QR-remplace", "MQ"]
RR = ["BASE"] + TECHS
NR = ["RRF"] + [f"{t}-nr" for t in TECHS]
MAIN = ["Page Recall@10", "Fact Page Recall@10", "Value Recall@10", "Contexte complet@10", "MRR@10"]
METRIC = {m[0]: m for m in qt.METRICS}

log = logging.getLogger("qt_compare")


# ---------- runs ----------

def queries_of(config: str, question: str, kept: list[str]) -> list[str] | None:
    """Requetes cherchees par config ; None = repli (transformation absente ou invalide)."""
    tech = config.removesuffix("-nr")
    if tech.startswith("DEC"):
        if len(kept) < 2:
            return None
        return [question] + kept if tech == "DEC-global" else kept
    if not kept:
        return None
    return {"QR-ajout": [question] + kept, "QR-remplace": kept, "MQ": [question] + kept}[tech]


def run_variant(config: str, anns: dict, qs_of, fallback: dict | None, reranker: qt.Reranker | None,
                encode=None) -> dict:
    """Une recherche par question, en cache (.cache/qt/runs/<config>.jsonl). "ms" : encodage + ES + fusion (+ reranker
    si present, scores en cache possibles) ; mesure fiable pour les configs sans reranker."""
    from src.companies import detect_companies

    path = qt.CACHE / "runs" / f"{config}.jsonl"
    cache, out = ev.read_jsonl(path), {}
    for i, a in anns.items():
        qs = qs_of(i, a)
        if qs is None:
            out[i] = {**fallback[i], "fallback": True}
            continue
        key = ev.digest([i, config, qs, qt.CANDIDATES, qt.DEPTH, qt.SIZE, qt.RRF_K])
        if key in cache:
            out[i] = cache[key]
            continue
        if encode is None:
            from src.embed import encode_query_bgem3 as encode

            encode("chauffe")
        companies = detect_companies(a["question"])  # societe : question d'origine seulement
        t0 = time.perf_counter()
        vectors = [encode(q) for q in qs]
        if config.removesuffix("-nr") == "DEC-quota":
            r = tg.search_quota(qs, companies, vectors, reranker)
        else:
            r = qt.search(a["question"], companies, qs, vectors, reranker)
        row = {"key": key, "id": i, "config": config, "queries": qs, "companies": companies, "fallback": False,
               "ms": round((time.perf_counter() - t0) * 1000), **r}
        ev.append_jsonl(path, row)
        out[i] = row
        log.info("%s %s", config, i)
    return out


# ---------- rapport ----------

def pts(d: dict) -> str:
    return f"{d['diff'] * 100:+.0f} [{d['ci95'][0] * 100:+.0f} ; {d['ci95'][1] * 100:+.0f}]"


def value(rows: list[dict], label: str) -> str:
    return ev.fmt(qt.boot_metric(rows, *METRIC[label][1:])["value"])


def values_table(scores: dict, configs: list[str], ids: list[str], extra: dict | None = None) -> list[str]:
    cols = MAIN + list(extra or {})
    L = ["| Config | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for c in configs:
        cells = [value([scores[c][i] for i in ids], lab) for lab in MAIN] + [f(c) for f in (extra or {}).values()]
        L.append(f"| {c} | " + " | ".join(cells) + " |")
    return L


def diff_table(scores: dict, pairs: list[tuple[str, str]], ids: list[str]) -> list[str]:
    L = ["| Écart (pts) [IC 95 %] | " + " | ".join(MAIN) + " |", "|---|" + "---|" * len(MAIN)]
    for a, b in pairs:
        cells = [pts(paired_boot([scores[b][i] for i in ids], [scores[a][i] for i in ids], *METRIC[lab][1:])) for lab in MAIN]
        L.append(f"| {a} − {b} | " + " | ".join(cells) + " |")
    return L


def changed(scores: dict, a: str, b: str, ids: list[str]) -> str:
    won = [i for i in ids if scores[a][i]["complete"] and not scores[b][i]["complete"]]
    lost = [i for i in ids if scores[b][i]["complete"] and not scores[a][i]["complete"]]
    return (f"contexte complet gagné {len(won)} ({', '.join(won) or '—'}), perdu {len(lost)} ({', '.join(lost) or '—'})")


def med(xs) -> float:
    return float(np.median(xs)) if len(xs) else 0.0


RECO = [
    "1. **Pipeline principale : garder BASE (RRF + reranker).** Sur les 178 questions, retirer le reranker fait perdre "
    "5 pts de MRR (IC excluant 0) et 6 pts de Hit@1, et 15 pts de Page Recall en factuel ; il ne gagne qu'en tableau "
    "et multi-hop, sans écart significatif hors Value Recall en tableau.",
    "2. **À confirmer en priorité : QR-ajout avec reranker.** Seul gain régulier avec le reranker : Page Recall@10 "
    "+6 pts (IC [+1 ; +12]), multi-hop +7, tableau +5, aucun contexte complet perdu, pour un appel court (environ "
    "240 tokens d'entrée, 22 de sortie, 0,5 s). La requête réécrite sert à amener de meilleurs candidats dans les 20 "
    "reclassés (Pool Recall@20 66 → 72 %) : sans reranker, elle ne fait pas mieux que RRF. Elle remplit les deux "
    "premières conditions de la règle de passage ; la troisième (bruit du LLM) reste à mesurer. Suite : 178 questions "
    "(138 appels) et une seconde génération sur ces 40 questions.",
    "3. **Piste exploratoire : la décomposition comme aiguillage (DEC-route).** DEC-global sans reranker est la "
    "meilleure configuration brute sur ces 40 questions ; utilisée seulement quand la question se décompose, avec BASE "
    "sinon, elle gagne environ 7 pts de Contexte complet (section 2, DEC-route). Ce choix est fait après coup sur les "
    "mêmes questions, et retirer le reranker nuit aux questions factuelles et de contexte : à tester sur les 178 "
    "questions (138 appels) avant toute conclusion, en surveillant les questions simples décomposées.",
    "4. **À écarter pour l'instant :** MQ (Contexte complet −8 pts avec reranker, rien de mieux sans), QR-remplace "
    "(4 contextes complets perdus), DEC-quota (première preuve plus haute, mais faits perdus en multi-hop) et le "
    "contexte enrichi pour le reranker (non concluant, `targeted40.md`).",
    "5. Hors Query Transformations : le reranker est le goulot sur les tableaux. Combiner son score avec le rang de la "
    "RRF, plutôt que de le remplacer, serait un essai local gratuit à faire avant de toucher à la pipeline.",
]


def report(anns178, s178, grp, cons, lat178, anns40, s40, cats, runs40, trans, lat40) -> str:
    ids178, ids40 = list(anns178), list(anns40)
    L = ["# Avec et sans reranker : RRF seule, décomposition, Query Rewriting, Multi-Query (retrieval seul)", "",
         f"Index `cac40_bgem3`, BM25 et kNN BGE-M3 top {qt.CANDIDATES}, RRF (k = {qt.RRF_K}), {qt.DEPTH} candidats "
         f"reclassés par bge-reranker-v2-m3, top {qt.SIZE}. Sans reranker : les {qt.SIZE} premiers de la fusion. "
         f"Écarts appariés en points, IC 95 % par bootstrap ({ev.N_BOOT} tirages). Le reranker reste dans la "
         "pipeline principale ; générateur, juge et jeu de test inchangés.", "",
         "## 1. RRF seule contre BASE (178 questions avec réponse)", "",
         f"Contrôle : top 10 de RRF = 10 premiers candidats de BASE pour {cons} / {len(ids178)} questions.", ""]
    L += values_table(s178, ["BASE", "RRF"], ids178, {
        "Page Hit@10": lambda c: value([s178[c][i] for i in ids178], "Page Hit@10"),
        "Hit@1": lambda c: value([s178[c][i] for i in ids178], "Hit@1"),
        "Mauvaise société@10 (sans société citée)": lambda c: value([s178[c][i] for i in ids178],
                                                                     "Mauvaise société@10 (sans société citée)")})
    L += ["", "### Écart RRF − BASE par groupe", "",
          "| Groupe | n | " + " | ".join(MAIN) + " |", "|---|---|" + "---|" * len(MAIN)]
    for gname, gvals in [("global", {"toutes": set(ids178)})] + list(grp.items()):
        for v, s in gvals.items():
            sub = [i for i in ids178 if i in s]
            cells = [pts(paired_boot([s178["BASE"][i] for i in sub], [s178["RRF"][i] for i in sub], *METRIC[lab][1:]))
                     for lab in MAIN]
            L.append(f"| {gname} : {v} | {len(sub)} | " + " | ".join(cells) + " |")
    L += ["", f"Questions qui changent : {changed(s178, 'RRF', 'BASE', ids178)}.", "",
          "Latence (Mac MPS) : reranker seul, 20 paires, P50 / P95 "
          f"{np.percentile(lat178['ms']['20'], 50) / 1000:.1f} / {np.percentile(lat178['ms']['20'], 95) / 1000:.1f} s "
          f"(`latency_rerank.json`, {lat178['n']} questions) ; RRF seule : encodage + ES + fusion, médiane "
          f"{med([r['ms'] for r in lat178['rrf_rows']]):.0f} ms. Aucun token LLM dans les deux cas.", ""]

    L += ["## 2. Transformations avec et sans reranker (40 questions tableau et multi-hop)", "",
          "Avec reranker : BASE, DEC-global, DEC-quota, QR-ajout, QR-remplace, MQ. Sans reranker (-nr) : les mêmes "
          "recherches, top 10 dans l'ordre de la RRF (pour DEC-quota : entrelacement des RRF des sous-questions). "
          "QR-ajout : question + requête réécrite (4 listes) ; QR-remplace : requête réécrite seule ; MQ : question "
          "+ 3 formulations (8 listes). Requêtes : `qt_transforms_40.jsonl` (QR, MQ) et `dec_transforms.jsonl`.", "",
          "### Transformations et coût", "",
          "| Technique | appels | replis | requêtes gardées | écartées (nombre / société) | tokens entrée / sortie (moyenne) | "
          "latence LLM médiane | appels > 10 s |", "|---|---|---|---|---|---|---|---|"]
    for tech, tr in trans.items():
        calls = [t for t in tr.values() if "latency_ms" in t]
        rej = [r for t in tr.values() for r in t.get("rejected", [])]
        kept = [len(t.get("kept", [])) for t in tr.values()]
        config = {"DEC": "DEC-global", "QR": "QR-ajout", "MQ": "MQ"}[tech]
        fb = sum(queries_of(config, anns40[i]["question"], tr.get(i, {}).get("kept", [])) is None for i in anns40)
        lat = [t["latency_ms"] for t in calls]
        L.append(f"| {tech} | {len(calls)} | {fb} | {dict(sorted((k, kept.count(k)) for k in set(kept)))} | "
                 f"{sum(bool(r['numbers']) for r in rej)} / {sum(bool(r['companies']) for r in rej)} | "
                 f"{np.mean([t['input_tokens'] for t in calls]):.0f} / {np.mean([t['output_tokens'] for t in calls]):.0f} | "
                 f"{med(lat) / 1000:.1f} s | {sum(x > 10000 for x in lat)} |")
    rr_p50 = np.percentile(lat40["original"], 50) / 1000
    llm_med = {tech: med([t["latency_ms"] for t in tr.values() if "latency_ms" in t]) / 1000 for tech, tr in trans.items()}
    local = {c: med([runs40[c][i]["ms"] for i in ids40 if "ms" in runs40[c][i] and not runs40[c][i].get("fallback")])
             for c in NR}
    L += ["", "Les appels > 10 s attendent le limiteur de débit local (15 requêtes par minute, appels en rafale) : la "
          "médiane est la valeur à retenir. Latence estimée par question (hors replis) = LLM (médiane) + recherche locale "
          f"(encodages + ES + fusion, médiane mesurée sans reranker) + reranker ({rr_p50:.1f} s en P50 pour 20 paires, "
          "`targeted40_latency.json`).", "",
          "| Config | LLM | recherche locale | reranker | total estimé |", "|---|---|---|---|---|"]
    for c in RR + NR:
        tech = c.removesuffix("-nr")
        llm_s = 0.0 if tech in ("BASE", "RRF") else llm_med[tech.split("-")[0]]
        loc = local["RRF" if tech in ("BASE", "RRF") else f"{tech}-nr"] / 1000
        rr_s = 0.0 if c in NR else rr_p50
        L.append(f"| {c} | {llm_s:.1f} s | {loc:.2f} s | {rr_s:.1f} s | {llm_s + loc + rr_s:.1f} s |")
    for scope, s in [("global", set(ids40))] + [(k, v) for k, v in cats.items()]:
        sub = [i for i in ids40 if i in s]
        L += ["", f"### Résultats : {scope} ({len(sub)} questions)", ""]
        L += values_table(s40, RR + NR, sub, {"Pool Recall@20": lambda c, sub=sub: value([s40[c][i] for i in sub], "Pool Recall@20")})
        L += [""] + diff_table(s40, [("RRF", "BASE")] + [(t, "BASE") for t in TECHS] + [(f"{t}-nr", "RRF") for t in TECHS]
                               + [(t, f"{t}-nr") for t in TECHS], sub)
    route = [i for i in ids40 if not runs40["DEC-global-nr"][i].get("fallback")]
    L += ["", "### DEC-route (exploratoire, défini après lecture des résultats)", "",
          f"DEC-global sans reranker quand la décomposition donne au moins 2 sous-questions ({len(route)} questions), "
          f"BASE sinon ({len(ids40) - len(route)} questions). L'appel de décomposition est fait pour toutes les questions : "
          f"latence estimée {llm_med['DEC'] + local['DEC-global-nr'] / 1000:.1f} s si décomposée, "
          f"{llm_med['DEC'] + local['RRF'] / 1000 + rr_p50:.1f} s sinon.", ""]
    for scope, s in [("global", set(ids40))] + [(k, v) for k, v in cats.items()]:
        sub = [i for i in ids40 if i in s]
        L += values_table(s40, ["BASE", "DEC-route"], sub) if scope == "global" else []
        L += ([""] if scope == "global" else []) + diff_table(s40, [("DEC-route", "BASE")], sub)[(0 if scope == "global" else 2):]
        L[-1] = L[-1].replace("| DEC-route − BASE |", f"| DEC-route − BASE ({scope}) |")
    L += ["", "### Questions qui changent (40 questions)", ""]
    for a, b in [("RRF", "BASE")] + [(t, "BASE") for t in TECHS] + [(f"{t}-nr", "RRF") for t in TECHS] + [("DEC-route", "BASE")]:
        L.append(f"- {a} contre {b} : {changed(s40, a, b, ids40)}.")
    L += ["", "## 3. Recommandation", ""] + RECO + ["", "## 4. Limites", "",
          "- 40 questions pour les transformations (20 par catégorie) : seuls des écarts d'environ 10 points sont lisibles ; "
          "les choix faits ici restent à confirmer sur d'autres questions.",
          "- Une seule génération par transformation : le bruit du LLM n'est pas mesuré.",
          "- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).",
          "- Retrieval seul : l'effet sur les réponses n'est pas mesuré (générateur et juge inchangés, aucun appel au juge).",
          "- Latences mesurées sur Mac (MPS) ; le reranker serait bien plus rapide sur un GPU serveur."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-api", action="store_true", help="transformations depuis le cache seulement")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "elastic_transport", "sentence_transformers", "google_genai"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    anns178 = {a["id"]: a for a in ev.load_annotations() if a["expected"] == "answer"}
    reranker = qt.Reranker()
    base = qt.run_config("BASE", list(anns178.values()), reranker)
    rrf = run_variant("RRF", anns178, lambda i, a: [a["question"]], None, None)
    cons = sum([h["id"] for h in rrf[i]["final"]] == [h["id"] for h in tg.final_of(tg.by_company(base[i]["top"], base[i]["companies"]))]
               for i in anns178)
    s178 = {c: {i: qt.question_scores(anns178[i], r[i]) for i in anns178} for c, r in (("BASE", base), ("RRF", rrf))}
    base_metrics = json.loads((ev.OUT / "full_v3/metrics.json").read_text(encoding="utf-8"))
    grp = qt.groups(anns178, base_metrics)
    lat178 = json.loads((qt.OUT / "latency_rerank.json").read_text(encoding="utf-8")) | {"rrf_rows": list(rrf.values())}

    anns40 = {i: a for i, a in anns178.items() if ev.question_level(a) in tg.LEVELS}
    cats = {lev: {i for i, a in anns40.items() if ev.question_level(a) == lev} for lev in tg.LEVELS}
    trans = {tech: tg.transforms(anns40, call=not args.no_api, technique=tech) for tech in ("DEC", "QR", "MQ")}
    runs40 = {"BASE": base, "RRF": rrf, **tg.dec_runs(anns40, base, trans["DEC"], reranker)}
    for c in TECHS + [f"{t}-nr" for t in TECHS]:
        if c in runs40:
            continue
        tech, nr = c.removesuffix("-nr"), c.endswith("-nr")
        tr = trans[tech.split("-")[0]]
        qs_of = lambda i, a, c=c, tr=tr: queries_of(c, a["question"], tr.get(i, {}).get("kept", []))
        runs40[c] = run_variant(c, anns40, qs_of, rrf if nr else base, None if nr else reranker)
    runs40["DEC-route"] = {i: base[i] if runs40["DEC-global-nr"][i].get("fallback") else runs40["DEC-global-nr"][i] for i in anns40}
    s40 = {c: {i: qt.question_scores(anns40[i], runs40[c][i]) for i in anns40} for c in RR + NR + ["DEC-route"]}
    lat40 = json.loads((qt.OUT / "targeted40_latency.json").read_text(encoding="utf-8"))

    with (qt.OUT / "qt_transforms_40.jsonl").open("w", encoding="utf-8") as fh:
        for tech in ("QR", "MQ"):
            for i in anns40:
                t = trans[tech].get(i, {})
                fh.write(json.dumps({"technique": tech, "id": i, "question": anns40[i]["question"], "raw": t.get("raw", []),
                                     "kept": t.get("kept", []), "rejected": t.get("rejected", []), "error": t.get("error")},
                                    ensure_ascii=False) + "\n")
    (qt.OUT / "compare.json").write_text(json.dumps({"consistency_rrf": cons, "scores_178": s178, "scores_40": s40},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    (qt.OUT / "compare.md").write_text(report(anns178, s178, grp, cons, lat178, anns40, s40, cats, runs40, trans, lat40),
                                       encoding="utf-8")
    print(f"-> {(qt.OUT / 'compare.md').relative_to(ev.ROOT)} ; paires reclassées calculées : {reranker.computed}")


if __name__ == "__main__":
    main()
