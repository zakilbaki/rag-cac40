"""Analyse causale des echecs du RAG v5 avec un Oracle alimente par les passages de reference verifies.

Analyse et propositions : results/analyse_causale_oracle.md. Sorties : results/oracle_causes/.

Jeu de developpement seulement : 20 echecs representatifs de v5 (adaptive_v2) et 5 reussites temoins.
- standard : v5 (adaptive_v2) et v4 (q2_v2), generations et jugements relus en cache, aucun appel ;
- oracle   : meme generateur, meme prompt, meme controle numerique (src.rag, un passage) ; le contexte est
             forme des passages de reference verifies, puis complete par le reranker jusqu'a 10 extraits.

Diagnostic sans LLM de chaque fait requis manque par v5, dans cet ordre :
1. le fait etait dans le contexte transmis (valeur trouvee dans un extrait de sa page, ou juge) :
   abstention (statut abstain/clarify), calcul (fait calcule), valeur erronee, ou omission ;
2. sinon : extraction (valeur absente de tous les chunks indexes de sa page), retrieval (passage de preuve
   hors des candidats reclasses), ou reranking (candidat reclasse, ecarte des 10 extraits transmis).
L'Oracle confirme ou non chaque cause.

    RAG_ADAPTIVE=false python -m eval.oracle_causes          # 50 appels Gemini au premier lancement, 0 ensuite
"""

from __future__ import annotations

import json
import logging
import random
from pathlib import Path

import numpy as np

from eval.check_rag_annotations import ARTEFACTS, EXTRACTED, _found, fact_values, load as load_annotations
from eval.rag_eval import (OUT, ROOT, SEED, compute_metrics, fetch_chunks, fmt, fmt_boot, generate, is_failure, judge,
                           question_scores, read_jsonl)
from src.config import RAG_TOP_K

RUN = ROOT / "results/oracle_causes"
STANDARD = {"v5": OUT / "adaptive_v2", "v4": OUT / "q2_v2"}
N_CASES, N_WITNESSES, N_BOOT = 20, 5, 10_000
GENERATION_SIDE = ("abstention", "calcul", "génération : valeur erronée", "génération : omission")
CAUSES = GENERATION_SIDE + ("extraction des tableaux", "extraction du texte", "retrieval", "reranking", "annotation à revoir")
# Relecture des chunks et des reponses (v5 et oracle) : cause retenue quand elle differe du diagnostic
# automatique. Le diagnostic automatique ne voit pas une valeur presente mais mal structuree dans un tableau.
REVIEW = {
    "tte-09#1": ("annotation à revoir", "question sans année : la p. 440 liste plusieurs augmentations de capital "
                 "(7 760 062 et 10 251 337 actions) ; v5 cite celle de juin 2025 (10 572 824), l'Oracle les deux"),
    "u-saf-09#3": ("extraction des tableaux", "deux camemberts côte à côte (p. 235 et 290) aplatis : « 8,57 % Salariés » "
                   "précède « 5,55 % Salariés » ; v5 inverse capital et droits de vote, l'Oracle (p. 486) non"),
    "u-saf-09#4": ("extraction des tableaux", "idem u-saf-09#3"),
    "u-saf-07#1": ("extraction des tableaux", "p. 73 : la ligne d'en-tête des divisions est perdue (colonnes « 2024 | "
                   "2025 » sans nom) ; l'Oracle désigne Propulsion au lieu d'Équipements & Défense. v5 : passage écarté "
                   "par le reranking"),
    "u-sch-17#1": ("extraction des tableaux", "tableau SSI p. 36 : colonne « Progrès en 2025 » extraite à « 0 % » ; "
                   "les résultats (862 M, 56 %, 75 %) ne sont que sur la page de chiffres clés, sans libellé apparié"),
    "u-sch-17#4": ("extraction des tableaux", "idem u-sch-17#1"),
    "u-sch-17#7": ("extraction des tableaux", "idem u-sch-17#1"),
    "u-lvmh-15#1": ("abstention", "le modèle répond juste (statut answer, 2 affirmations vérifiées sur LVMH) ; le graphe "
                    "impose une clarification : question sans société, contexte à 4 sociétés"),
    "u-lvmh-15#3": ("abstention", "idem u-lvmh-15#1"),
    # rejeu du 1er passage (eval/retrieval_proposals.py) : le contexte final de v5 n'est pas celui du 1er passage
    "u-lvmh-20#10": ("génération : omission", "le chunk LVMH-2025-00021 (p. 12-13, parts de marché Hennessy) est "
                     "transmis au 1er passage, omis par la réponse (15 faits), puis écarté par la fusion du 2e passage ; "
                     "l'Oracle l'omet aussi"),
    "u-lvmh-20#11": ("génération : omission", "idem u-lvmh-20#10"),
    "u-lvmh-20#12": ("génération : omission", "idem u-lvmh-20#10"),
}
log = logging.getLogger("oracle_causes")


# ---------- selection ----------

def round_robin(ids: list[str], anns: dict, n: int, rng: random.Random) -> list[str]:
    """n identifiants tires tour a tour dans chaque societe (ordre alphabetique des societes)."""
    by_comp = {}
    for i in sorted(ids):
        by_comp.setdefault(anns[i]["company"], []).append(i)
    out = []
    while len(out) < min(n, len(ids)):
        for comp in sorted(by_comp):
            if by_comp[comp] and len(out) < n:
                out.append(by_comp[comp].pop(rng.randrange(len(by_comp[comp]))))
    return out


def select_cases(scores: list[dict], anns: dict, n: int = N_CASES) -> list[str]:
    """Tous les echecs avec une valeur fausse, puis tous les refus (abstention, clarification), puis des omissions
    tirees par societe (graine 0) jusqu'a n."""
    fails = [s for s in scores if is_failure(s)]
    wrong = sorted(s["id"] for s in fails if s["incorrect"] or s["extra_wrong"])
    refusal = sorted(s["id"] for s in fails if s["id"] not in wrong and s["status"] in ("abstain", "clarify"))
    first = (wrong + refusal)[:n]
    rest = [s["id"] for s in fails if s["id"] not in first]
    return first + round_robin(rest, anns, n - len(first), random.Random(SEED))


def select_witnesses(scores: list[dict], anns: dict, n: int = N_WITNESSES) -> list[str]:
    ok = [s["id"] for s in scores if s["expected"] == "answer" and not s["justified_clarify"] and not is_failure(s)]
    return round_robin(ok, anns, n, random.Random(SEED))


# ---------- passages de reference ----------

def fact_units(f: dict) -> list[tuple[str | None, list[int]]]:
    """(valeur a trouver, pages) pour chaque chiffre du fait ; (None, pages) pour un fait textuel."""
    return fact_values(f) or [(None, f["evidence_pages"])]


def has_value(value: str | None, text: str) -> bool:
    from src.rag import numbers

    return value is None or _found(value, text, numbers(text))


def unit_chunks(value: str | None, pages: list[int], chunks: dict[str, dict]) -> list[str]:
    """Chunks qui couvrent une page de preuve et contiennent la valeur (tous ceux de la page si fait textuel)."""
    return [i for i, c in chunks.items() if set(c["pages"]) & set(pages) and has_value(value, c["chunk"])]


def evidence_chunks(ann: dict, es) -> dict[str, dict]:
    """Tous les chunks indexes qui recouvrent une page de preuve de la question."""
    from src.search import index_name

    pages = sorted({p for f in ann["key_facts"] for p in f["evidence_pages"]})
    resp = es.search(index=index_name("bgem3"), size=200, source=["company", "page", "pages", "text", "chunk", "has_table"],
                     query={"bool": {"filter": [{"term": {"company": ann["company"]}}, {"terms": {"pages": pages}}]}})
    return {h["_id"]: {"id": h["_id"], **h["_source"]} for h in resp["hits"]["hits"]}


def verified_context(ann: dict, chunks: dict[str, dict], scores: dict[str, float], k: int = RAG_TOP_K) -> list[dict]:
    """Contexte oracle : pour chaque valeur requise (ou fait textuel), le passage de preuve qui la contient et que le
    reranker classe le mieux ; puis les autres chunks des pages de preuve par score, jusqu'a k extraits.
    Plus de k passages verifies : tous sont gardes. Ordre final : score du reranker, comme le RAG standard."""
    must = []
    for f in ann["key_facts"]:
        if f["required"]:
            for value, pages in fact_units(f):
                cand = unit_chunks(value, pages, chunks)
                if cand:
                    must.append(max(cand, key=lambda i: scores[i]))
    must = list(dict.fromkeys(must))
    rest = sorted((i for i in chunks if i not in must), key=lambda i: -scores[i])
    keep = must + rest[:max(0, k - len(must))]
    return [{**chunks[i], "score": scores[i]} for i in sorted(keep, key=lambda i: -scores[i])]


# ---------- candidats du RAG standard (rejeu sans LLM) ----------

def candidate_pool(query: str, es) -> dict[str, list[str]]:
    """Rejeu du 1er etage de src.search.retrieve : "pool" = candidats lus par le reranker (RERANK_DEPTH + tableaux),
    "deep" = toutes les listes BM25 et kNN fusionnees (RETRIEVAL_CANDIDATES par methode)."""
    from src.companies import detect_companies
    from src.config import RERANK_DEPTH, RETRIEVAL_CANDIDATES, RRF_K, TABLE_QUOTA
    from src.embed import encode_query_bgem3
    from src.search import bm25, fuse, knn, with_tables

    vec = encode_query_bgem3(query)
    pool, deep = [], []
    for c in detect_companies(query) or [None]:
        gen = fuse([bm25(query, "bgem3", RETRIEVAL_CANDIDATES, c, es), knn(vec, "bgem3", RETRIEVAL_CANDIDATES, c, es)], RRF_K)
        tab = fuse([bm25(query, "tables", RETRIEVAL_CANDIDATES, c, es), knn(vec, "tables", RETRIEVAL_CANDIDATES, c, es)], RRF_K)
        pool += [h["id"] for h in with_tables(gen, tab, RERANK_DEPTH, TABLE_QUOTA)]
        deep += [h["id"] for h in gen + tab]
    return {"pool": list(dict.fromkeys(pool)), "deep": list(dict.fromkeys(deep))}


def page_parts(company: str, page: int, _cache: dict = {}) -> dict:
    """Texte extrait d'une page, separe en texte courant, tableaux et OCR (data/extracted/)."""
    if company not in _cache:
        path = ROOT / "data/extracted" / f"{EXTRACTED[company]}_2025.jsonl"
        _cache[company] = {d["page"]: d for d in map(json.loads, path.open(encoding="utf-8"))} if path.exists() else {}
    d = _cache[company].get(page, {})
    return {"text": d.get("text", ""), "tables": " ".join(d.get("tables", [])), "ocr": d.get("ocr") or ""}


def unit_trace(ann: dict, value: str | None, pages: list[int], chunks: dict, sent: set, pools: dict,
               sent_text: str = "") -> dict:
    """Ou se perd une valeur : page extraite, chunks indexes, candidats, extraits transmis. "anywhere" : la valeur
    figure dans un extrait transmis d'une autre page (les chiffres cles sont repetes dans le DEU)."""
    ids = unit_chunks(value, pages, chunks)
    where = [part for p in pages for part, text in page_parts(ann["company"], p).items() if value and has_value(value, text)]
    return {"value": value, "pages": pages, "chunks": ids, "table": any(chunks[i].get("has_table") for i in ids),
            "found_in_page": sorted(set(where)), "artefact": (ann["id"], value) in ARTEFACTS,
            "sent": bool(set(ids) & sent), "anywhere": bool(value) and has_value(value, sent_text), "pool": bool(set(ids) & set(pools["pool"])),
            "deep": bool(set(ids) & set(pools["deep"]))}


# ---------- attribution ----------

def strong(value: str | None) -> bool:
    """Valeur d'au moins 3 chiffres significatifs : sa presence dans un texte n'est pas fortuite ("5", "19" le sont)."""
    return bool(value) and len(value.replace(".", "").lstrip("0")) >= 3


def unit_in_context(u: dict, judge_in_context: bool) -> bool:
    """Chiffre dans le contexte transmis : passage de preuve transmis, ou valeur ecrite ailleurs dans le contexte ;
    le juge doit confirmer une valeur courte ou trouvee hors des pages de preuve (seul, il surestime la presence)."""
    if u["sent"] and (strong(u["value"]) or judge_in_context):
        return True
    return u["anywhere"] and strong(u["value"]) and judge_in_context


def diagnose(fact: dict, verdict: str, judge_in_context: bool, status: str, units: list[dict]) -> str:
    """Cause d'un fait requis manque par le RAG standard (voir l'en-tete du module)."""
    numeric = any(u["value"] for u in units)
    in_context = all(unit_in_context(u, judge_in_context) for u in units) if numeric else judge_in_context
    if in_context:
        if status in ("abstain", "clarify"):
            return "abstention"
        if fact["type"] == "computed":
            return "calcul"
        return "génération : valeur erronée" if verdict == "incorrect" else "génération : omission"
    lost = [u for u in units if not unit_in_context(u, judge_in_context)] or units
    if any(not u["chunks"] for u in lost):
        return "extraction des tableaux" if any("tables" in u["found_in_page"] for u in lost) else "extraction du texte"
    if any(not u["pool"] for u in lost):
        return "retrieval"
    return "reranking"


def confirm(cause: str, oracle_verdict: str | None) -> str:
    """Lecture de l'Oracle pour un fait : la cause est-elle confirmee ?"""
    if oracle_verdict is None:
        return "non teste"
    if cause == "annotation à revoir":
        return "à relire"
    fixed = oracle_verdict == "correct"
    if cause in GENERATION_SIDE:
        return "corrigé par l'oracle (contexte plus court et ciblé)" if fixed else "confirmée (échec aussi avec l'oracle)"
    return "confirmée (corrigé par l'oracle)" if fixed else "non confirmée (échec aussi avec l'oracle)"


def verdicts(jud: dict | None) -> dict[str, dict]:
    return {v["id"]: v for v in ((jud or {}).get("facts") or {}).get("facts", [])}


# ---------- mesures appariees ----------

def paired_gain(a: list[dict], b: list[dict], num, den) -> dict:
    """Ecart b - a du ratio somme(num) / somme(den), IC 95 % par bootstrap apparie sur les questions (graine 0)."""
    na, da = np.array([num(s) for s in a], float), np.array([den(s) for s in a], float)
    nb, db = np.array([num(s) for s in b], float), np.array([den(s) for s in b], float)
    if not len(a) or not da.sum() or not db.sum():
        return {"value": None, "ci95": None, "n": len(a)}
    idx = np.random.default_rng(SEED).integers(0, len(a), size=(N_BOOT, len(a)))
    sa, sb = da[idx].sum(1), db[idx].sum(1)
    ok = (sa > 0) & (sb > 0)
    diff = nb[idx].sum(1)[ok] / sb[ok] - na[idx].sum(1)[ok] / sa[ok]
    return {"value": nb.sum() / db.sum() - na.sum() / da.sum(), "ci95": [float(np.percentile(diff, 2.5)),
                                                                     float(np.percentile(diff, 97.5))], "n": len(a)}


MEASURES = {
    "Correctness (faits)": (lambda s: s["correct"], lambda s: s["correct"] + s["incorrect"] + s["extra_wrong"]),
    "Correctness (questions)": (lambda s: s["question_correct"], lambda s: 1),
    "Completeness": (lambda s: s["req_correct"], lambda s: s["n_required"]),
    "Réussite (juste et complète)": (lambda s: bool(s["question_correct"] and s["complete"]), lambda s: 1),
}


def measure_rows(scores: list[dict], measure: str) -> list[dict]:
    """Correctness : questions repondues seulement (definition de rag_eval) ; autres mesures : toutes."""
    return [s for s in scores if s["answered"]] if measure.startswith("Correctness") else scores


# ---------- orchestration ----------

def load_run(path: Path) -> tuple[dict, dict]:
    gens = {r["id"]: r for r in read_jsonl(path / "generations.jsonl").values()}
    juds = {r["id"]: r for r in read_jsonl(path / "judgments.jsonl").values()}
    return gens, juds


def analyse(anns: dict, cases: list[str], gens: dict, juds: dict, ogens: dict, ojuds: dict,
            chunks: dict, pools: dict, contexts: dict, sent_texts: dict) -> list[dict]:
    """Une ligne par fait requis manque par v5 : cause, trace de chaque valeur, verdict oracle."""
    rows = []
    for i in cases:
        ann, gen = anns[i], gens[i]
        sent = {r["chunk_id"] for r in gen["retrieved"]}
        v5, vo = verdicts(juds.get(i)), verdicts(ojuds.get(i))
        answered = gen["status"] in ("answer", "partial")
        for f in ann["key_facts"]:
            if not f["required"]:
                continue
            v = v5.get(f["id"], {"answer_verdict": "absent", "in_context": False})
            verdict = v["answer_verdict"] if answered else "absent"
            if verdict == "correct":
                continue
            units = [unit_trace(ann, val, pages, chunks[i], sent, pools[i], sent_texts[i]) for val, pages in fact_units(f)]
            auto = diagnose(f, verdict, bool(v["in_context"]), gen["status"], units)
            cause, note = REVIEW.get(f["id"], (auto, ""))
            og = ogens.get(i)
            o = vo.get(f["id"]) if og else None
            o_verdict = (o["answer_verdict"] if og["status"] in ("answer", "partial") else "absent") if o else None
            in_oracle = [u for val, pages in fact_units(f)
                         for u in [bool(set(unit_chunks(val, pages, chunks[i])) & {h["id"] for h in contexts[i]})]]
            rows.append({"id": i, "fact": f["id"], "type": f["type"], "text": f["fact"], "value": f.get("value"),
                         "status": gen["status"], "verdict": verdict, "judge_in_context": bool(v["in_context"]),
                         "auto_cause": auto, "cause": cause, "review": note, "units": units, "oracle_status": og["status"] if og else None,
                         "oracle_verdict": o_verdict, "oracle_in_context": all(in_oracle),
                         "confirmation": confirm(cause, o_verdict)})
    return rows


def question_cause(rows: list[dict], s: dict) -> str:
    """Cause dominante d'une question : la plus frequente parmi ses faits manques (ordre de CAUSES en cas d'egalite)."""
    causes = [r["cause"] for r in rows if r["id"] == s["id"]]
    if not causes:
        return "affirmation supplémentaire fausse" if s["extra_wrong"] else "—"
    return max(CAUSES, key=lambda c: (causes.count(c), -CAUSES.index(c)))


def main() -> None:
    from dotenv import load_dotenv

    from src.config import RAG_ADAPTIVE
    from src.search import _client, rerank_scores

    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "google_genai", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    if RAG_ADAPTIVE:
        raise SystemExit("l'oracle impose le contexte au generateur : lancer avec RAG_ADAPTIVE=false")
    load_dotenv(ROOT / ".env")
    anns = {a["id"]: a for a in load_annotations()}
    gens, juds = load_run(STANDARD["v5"])
    scores = {s["id"]: s for s in json.loads((STANDARD["v5"] / "metrics.json").read_text(encoding="utf-8"))["scores"]}
    cases = select_cases(list(scores.values()), anns)
    witnesses = select_witnesses(list(scores.values()), anns)
    chosen = cases + witnesses
    log.info("cas : %s ; temoins : %s", cases, witnesses)

    es = _client()
    chunks = {i: evidence_chunks(anns[i], es) for i in chosen}
    contexts, pools = {}, {}
    for i in chosen:
        ids = list(chunks[i])
        sc = dict(zip(ids, rerank_scores(anns[i]["question"], [chunks[i][c]["text"] for c in ids])))
        contexts[i] = verified_context(anns[i], chunks[i], sc)
        queries = [anns[i]["question"]] + (gens[i].get("adaptive") or {}).get("requetes", [])
        p = [candidate_pool(q, es) for q in queries]
        pools[i] = {k: list(dict.fromkeys(x for d in p for x in d[k])) for k in ("pool", "deep")}

    RUN.mkdir(parents=True, exist_ok=True)
    ogens = generate([anns[i] for i in chosen], RUN, oracle=True, contexts=contexts)
    ojuds = judge([anns[i] for i in chosen], ogens, RUN, oracle=True)

    v4g, v4j = load_run(STANDARD["v4"])
    runs = {"v4": (v4g, v4j), "v5": (gens, juds), "oracle": (ogens, ojuds)}
    sc = {name: {i: question_scores(anns[i], g[i], j.get(i)) for i in chosen} for name, (g, j) in runs.items()}
    gains = {}
    for group, ids in (("cas", cases), ("témoins", witnesses)):
        for m, (num, den) in MEASURES.items():
            # ensemble commun de questions pour l'ecart apparie (Correctness : repondues dans les deux runs)
            for base in ("v5", "v4"):
                common = [i for i in ids if not m.startswith("Correctness")
                          or (sc[base][i]["answered"] and sc["oracle"][i]["answered"])]
                gains[f"{group}|{m}|{base}"] = paired_gain([sc[base][i] for i in common], [sc["oracle"][i] for i in common],
                                                           num, den)
    metrics = {name: {group: compute_metrics({i: anns[i] for i in ids}, g, j)["metrics"]
                      for group, ids in (("cas", cases), ("témoins", witnesses))} for name, (g, j) in runs.items()}
    texts = fetch_chunks([r["chunk_id"] for i in cases for r in gens[i]["retrieved"]], es)
    sent_texts = {i: "\n".join(texts[r["chunk_id"]]["chunk"] for r in gens[i]["retrieved"] if r["chunk_id"] in texts)
                  for i in cases}
    facts = analyse(anns, cases, gens, juds, ogens, ojuds, chunks, pools, contexts, sent_texts)
    questions = [{"id": i, "company": anns[i]["company"], "level": anns[i]["level"], "status_v5": gens[i]["status"],
                  "status_oracle": ogens[i]["status"], "cause": question_cause(facts, scores[i]),
                  "v5": {k: sc["v5"][i][k] for k in ("req_correct", "n_required", "incorrect", "extra_wrong")},
                  "oracle": {k: sc["oracle"][i][k] for k in ("req_correct", "n_required", "incorrect", "extra_wrong")},
                  "oracle_context": [h["id"] for h in contexts[i]],
                  "success": {n: bool(sc[n][i]["question_correct"] and sc[n][i]["complete"]) for n in runs}}
                 for i in chosen]
    out = {"cases": cases, "witnesses": witnesses, "questions": questions, "facts": facts, "gains": gains,
           "metrics": {n: {g: {k: m[k] for k in ("correctness_facts", "correctness_questions", "completeness")}
                           for g, m in d.items()} for n, d in metrics.items()}}
    (RUN / "summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (RUN / "report.md").write_text(report(out, anns), encoding="utf-8")
    print(f"-> {(RUN / 'report.md').relative_to(ROOT)}")


# ---------- rapport ----------

def gain_txt(g: dict) -> str:
    if g["value"] is None:
        return "—"
    return f"{g['value'] * 100:+.0f} pts [{g['ci95'][0] * 100:+.0f} ; {g['ci95'][1] * 100:+.0f}] (n = {g['n']})"


def report(out: dict, anns: dict) -> str:
    facts, qs = out["facts"], {q["id"]: q for q in out["questions"]}
    L = ["# Oracle « passages vérifiés » : 20 échecs de v5 sur le jeu de développement", "",
         "Généré par `eval/oracle_causes.py`. Analyse et propositions : `results/analyse_causale_oracle.md`.", "",
         f"Cas : {', '.join(out['cases'])}.", "", f"Témoins (réussites v5) : {', '.join(out['witnesses'])}.", "",
         "## Mesures (cas en échec)", "", "| Mesure | v4 | v5 | Oracle | Oracle − v5 [IC 95 %] | Oracle − v4 |", "|---|---|---|---|---|---|"]
    keys = {"Correctness (faits)": "correctness_facts", "Correctness (questions)": "correctness_questions",
            "Completeness": "completeness"}
    for group in ("cas", "témoins"):
        if group == "témoins":
            L += ["", "## Mesures (témoins)", "", "| Mesure | v4 | v5 | Oracle | Oracle − v5 | Oracle − v4 |", "|---|---|---|---|---|---|"]
        for m in MEASURES:
            ids = out["cases"] if group == "cas" else out["witnesses"]
            vals = [fmt_boot(out["metrics"][n][group][keys[m]]) if m in keys else
                    f"{sum(qs[i]['success'][n] for i in ids)} / {len(ids)}" for n in ("v4", "v5", "oracle")]
            L.append(f"| {m} | {' | '.join(vals)} | {gain_txt(out['gains'][f'{group}|{m}|v5'])} | "
                     f"{gain_txt(out['gains'][f'{group}|{m}|v4'])} |")
    L += ["", "Correctness : questions répondues (écart apparié sur les questions répondues dans les deux runs). "
          "Completeness : toutes les questions. Bootstrap apparié, 10 000 tirages, graine 0.", "",
          "## Causes des faits requis manqués par v5", "",
          "| Cause | Faits | dont chiffrés | Valeur fausse | Absents | Corrigés par l'Oracle |", "|---|---|---|---|---|---|"]
    for c in CAUSES:
        rows = [r for r in facts if r["cause"] == c]
        if rows:
            L.append(f"| {c} | {len(rows)} | {sum(r['type'] != 'text' for r in rows)} | "
                     f"{sum(r['verdict'] == 'incorrect' for r in rows)} | {sum(r['verdict'] == 'absent' for r in rows)} | "
                     f"{sum(r['oracle_verdict'] == 'correct' for r in rows)} |")
    L += [f"| **Total** | {len(facts)} | {sum(r['type'] != 'text' for r in facts)} | "
          f"{sum(r['verdict'] == 'incorrect' for r in facts)} | {sum(r['verdict'] == 'absent' for r in facts)} | "
          f"{sum(r['oracle_verdict'] == 'correct' for r in facts)} |", "",
          "## Questions", "", "| Id | Société | Niveau | Statut v5 → Oracle | Faits requis v5 → Oracle | Cause dominante |",
          "|---|---|---|---|---|---|"]
    for i in out["cases"]:
        q = qs[i]
        L.append(f"| {i} | {q['company']} | {q['level'] or '—'} | {q['status_v5']} → {q['status_oracle']} | "
                 f"{q['v5']['req_correct']}/{q['v5']['n_required']} → {q['oracle']['req_correct']}/{q['oracle']['n_required']} | "
                 f"{q['cause']} |")
    L += ["", "## Faits manqués par v5", "",
          "| Fait | Type | v5 | Cause retenue (diagnostic automatique) | Trace (valeur : page, chunks, candidat, transmis) | "
          "Oracle | Lecture |", "|---|---|---|---|---|---|---|"]
    for r in facts:
        trace = "<br>".join(f"{u['value'] or 'texte'} : page {'/'.join(u['found_in_page']) or ('—' if u['value'] else 'n/a')}, "
                            f"{len(u['chunks'])} chunk(s){' tableau' if u['table'] else ''}, "
                            f"{'candidat' if u['pool'] else ('profond' if u['deep'] else 'hors candidats')}, "
                            f"{'transmis' if u['sent'] else 'ailleurs dans le contexte' if u['anywhere'] else 'non transmis'}{' (artefact PDF)' if u['artefact'] else ''}"
                            for u in r["units"])
        L.append(f"| {r['fact']} | {r['type']} | {r['verdict']}{' (juge : dans le contexte)' if r['judge_in_context'] else ''} | "
                 f"{r['cause']}{'' if r['cause'] == r['auto_cause'] else ' (' + r['auto_cause'] + ')'} | {trace} | "
                 f"{r['oracle_verdict'] or '—'} | {r['confirmation']}{'<br>Relecture : ' + r['review'] if r['review'] else ''} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
