"""Essai A/B : generation avec ou sans le contexte explicatif des chunks (Contextual Retrieval).

A  = generations de la baseline `full_v3` (cache, chunks originaux).
B  = memes chunks, dans le meme ordre, avec leur contexte explicatif et les regles CONTEXT_RULES.
A2 = configuration A regeneree maintenant : reference de bruit (meme prompt que A, autre tirage).
Meme retrieval (relu dans la baseline), meme modele, memes parametres. Juge v3, sur les contenus originaux seulement.

    python -m eval.context_ab --phases select generate judge report
"""

from __future__ import annotations

import argparse
import json
import logging
import random
import time

import numpy as np

from eval import rag_eval as ev
from eval.compare_runs import changes

BASE = ev.OUT / "full_v3"
OUT = ev.OUT / "ctx_ab"
VARIANTS = {"B": {"with_context": True}, "A2": {"with_context": False, "replicate": 2}}

# echantillon de 40 : echecs et reussites de la baseline par categorie, plus des questions sans reponse
STRATA = {"échec": {"tableau": 6, "factuel": 4, "multi-hop": 5, "contexte": 2, "non classées": 3},
          "réussite": {"tableau": 5, "factuel": 3, "multi-hop": 3, "non classées": 3},
          "sans réponse": {"non classées": 6}}

log = logging.getLogger("context_ab")


def kind(s: dict, gen: dict) -> str:
    """Role d'une question dans la baseline. Exclus de l'echantillon : clarifications justifiees, et echecs
    decides par la regle de clarification du code (le contexte ne peut pas les changer)."""
    if s["expected"] == "abstain":
        return "sans réponse"
    if s["justified_clarify"]:
        return "clarification justifiée"
    if gen["status"] == "clarify" and gen.get("model_status") in ("answer", "partial"):
        return "échec règle clarify"
    return "échec" if ev.is_failure(s) else "réussite"


def select_sample(scores: list[dict], anns: dict, gens: dict) -> list[dict]:
    pools = {}
    for s in sorted(scores, key=lambda s: s["id"]):
        pools.setdefault((kind(s, gens[s["id"]]), ev.question_level(anns[s["id"]])), []).append(s["id"])
    rng, out = random.Random(ev.SEED), []
    for k, levels in STRATA.items():
        for lvl, n in levels.items():
            pool = pools.get((k, lvl), [])
            out += [{"id": i, "kind": k, "level": lvl} for i in rng.sample(pool, min(n, len(pool)))]
    return out


def variant_config(name: str) -> dict:
    from src import rag

    v = VARIANTS[name]
    return ev.gen_config() | {"system": ev.digest(rag.system_prompt(v["with_context"])), **v}


def rebuild_hits(gen: dict, texts: dict, contexts: dict) -> list[dict]:
    """Chunks transmis dans la baseline, dans le meme ordre, avec leur contexte explicatif."""
    return [{"id": r["chunk_id"], "company": r["company"], "pages": r["pages"], "page": r["pages"][0],
             "score": r["score"], "chunk": texts[r["chunk_id"]]["chunk"], "context": contexts.get(r["chunk_id"], "")}
            for r in gen["retrieved"]]


def generate(name: str, anns: list[dict], base: dict, llm=None, answer_fn=None, fetch=ev.fetch_chunks,
             contexts=None) -> dict:
    from src import rag

    run = OUT / name
    path, cfg, out = run / "generations.jsonl", variant_config(name), {}
    cache = ev.read_jsonl(path)
    answer_fn = answer_fn or rag.answer
    todo = [a for a in anns if ev.digest([a["id"], a["question"], cfg, [r["chunk_id"] for r in base[a["id"]]["retrieved"]]])
            not in cache]
    ids = [r["chunk_id"] for a in todo for r in base[a["id"]]["retrieved"]]
    texts = fetch(ids) if todo else {}
    if todo and contexts is None:
        contexts = rag.load_contexts(set(ids))
    for a in anns:
        g = base[a["id"]]
        key = ev.digest([a["id"], a["question"], cfg, [r["chunk_id"] for r in g["retrieved"]]])
        if key in cache:
            out[a["id"]] = cache[key]
            continue
        if llm is None:
            from src.llm import get_llm
            llm = get_llm("gemini", ev.GEMINI_MODEL)
        hits = rebuild_hits(g, texts, contexts)
        timer = ev.Timed(llm)
        t0 = time.perf_counter()
        r = answer_fn(a["question"], llm=llm, with_context=VARIANTS[name]["with_context"],
                      retrieve_fn=lambda q, size, **kw: {"hits": hits[:size], "companies": g["companies"], "timings_ms": {}})
        row = {"key": key, "id": a["id"], "config": cfg, **r, "limiter_wait_ms": round(timer.wait_ms, 1),
               "wall_ms": round((time.perf_counter() - t0) * 1000, 1)}
        ev.append_jsonl(path, row)
        out[a["id"]] = row
        log.info("%s %s : %s", name, a["id"], r["status"])
    return out


# ---------- comparaison appariee ----------

def _answered_a(s):
    return s["expected"] == "answer" and s["answered"]


METRICS = [  # (libelle, filtre, numerateur, denominateur) : memes definitions que compute_metrics
    ("Correctness (faits)", _answered_a, lambda s: s["correct"], lambda s: s["correct"] + s["incorrect"] + s["extra_wrong"]),
    ("Correctness (questions)", _answered_a, lambda s: s["question_correct"], lambda s: 1),
    ("Completeness (A, abstention = 0)", lambda s: s["expected"] == "answer" and not s["justified_clarify"],
     lambda s: s["req_correct"], lambda s: s["n_required"]),
    ("Faithfulness", lambda s: s["answered"] and s["statements"], lambda s: s["supported"] / s["statements"], lambda s: 1),
    ("Citation Recall", lambda s: s["answered"], lambda s: s["claims_supported"], lambda s: s["claims_judged"]),
    ("Citation Precision", lambda s: s["answered"], lambda s: s["citations_useful"], lambda s: s["citations"]),
    ("Abstention Recall (U)", lambda s: s["expected"] == "abstain",
     lambda s: s["status"] == "abstain" or s["justified_clarify"], lambda s: 1),
    ("Abstention Precision", lambda s: s["status"] == "abstain", lambda s: s["expected"] == "abstain", lambda s: 1),
]

COSTS = [("Tokens d'entrée (génération)", lambda s: s["gen_tokens"].get("input", 0)),
         ("Tokens de sortie (génération)", lambda s: s["gen_tokens"].get("output", 0)),
         ("Latence LLM (ms, hors limiteur)", lambda s: s["llm_ms"])]


def columns(rows: list[dict], keep, num, den) -> tuple[np.ndarray, np.ndarray]:
    a = np.array([float(num(s)) if keep(s) else 0.0 for s in rows])
    b = np.array([float(den(s)) if keep(s) else 0.0 for s in rows])
    return a, b


def paired_boot(rows_a: list[dict], rows_b: list[dict], keep, num, den) -> dict:
    """Ecart B - A d'un ratio somme(num) / somme(den), IC 95 % par bootstrap apparie sur les questions."""
    assert [s["id"] for s in rows_a] == [s["id"] for s in rows_b]
    (na, da), (nb, db) = columns(rows_a, keep, num, den), columns(rows_b, keep, num, den)
    va, vb = ev.ratio(na.sum(), da.sum()), ev.ratio(nb.sum(), db.sum())
    idx = np.random.default_rng(ev.SEED).integers(0, len(rows_a), size=(ev.N_BOOT, len(rows_a)))
    sa, sda, sb, sdb = na[idx].sum(1), da[idx].sum(1), nb[idx].sum(1), db[idx].sum(1)
    ok = (sda > 0) & (sdb > 0)
    d = sb[ok] / sdb[ok] - sa[ok] / sda[ok]
    ci = [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))] if ok.any() else None
    return {"a": va, "b": vb, "diff": None if va is None or vb is None else vb - va, "ci95": ci,
            "n_a": int((da > 0).sum()), "n_b": int((db > 0).sum())}


def paired_mean(rows_a: list[dict], rows_b: list[dict], get) -> dict:
    """Ecart B - A de la moyenne par question, IC 95 % par bootstrap apparie."""
    a, b = np.array([get(s) for s in rows_a], float), np.array([get(s) for s in rows_b], float)
    idx = np.random.default_rng(ev.SEED).integers(0, len(a), size=(ev.N_BOOT, len(a)))
    d = (b - a)[idx].mean(1)
    return {"a": float(a.mean()), "b": float(b.mean()), "diff": float((b - a).mean()),
            "ci95": [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))],
            "a_p50": float(np.median(a)), "b_p50": float(np.median(b))}


def fmt_diff(d: dict, pts: bool = True) -> str:
    if d["diff"] is None:
        return "—"
    if pts:
        ci = f" [{d['ci95'][0] * 100:+.0f} ; {d['ci95'][1] * 100:+.0f}]" if d["ci95"] else ""
        return f"{d['diff'] * 100:+.0f} pts{ci}"
    return f"{d['diff']:+.0f} [{d['ci95'][0]:+.0f} ; {d['ci95'][1]:+.0f}]"


PAIRS = [("B", "A"), ("A2", "A"), ("B", "A2")]  # (config comparee, reference) ; B - A2 : deux tirages du meme moment


def fixed_scope(scores: dict[str, list[dict]]) -> tuple[list, int]:
    """Completeness sur les memes questions pour toutes les configs (les clarifications justifiees varient)."""
    common = {s["id"] for s in next(iter(scores.values())) if s["expected"] == "answer"}
    for rows in scores.values():
        common -= {s["id"] for s in rows if s["justified_clarify"]}
    req = (lambda s: s["req_correct"], lambda s: s["n_required"])
    return [(f"Completeness, périmètre commun ({len(common)} questions évaluables dans toutes les configs)",
             lambda s: s["id"] in common, *req),
            ("Completeness, toutes les questions avec réponse attendue (clarification = 0)",
             lambda s: s["expected"] == "answer", *req)], len(common)


def compare(sample: list[dict], anns: dict, runs: dict[str, tuple[dict, dict]]) -> dict:
    """runs : nom -> (generations, jugements). Scores par question, alignes sur l'echantillon."""
    scores = {name: [ev.question_scores(anns[x["id"]], g[x["id"]], j.get(x["id"])) for x in sample]
              for name, (g, j) in runs.items()}
    fixed, n_common = fixed_scope(scores)
    res = {"scores": scores, "pairs": {}, "fixed": {}, "costs": {}, "n_common": n_common}
    for new, ref in PAIRS:
        if new in scores and ref in scores:
            key = f"{new} − {ref}"
            res["pairs"][key] = {lab: paired_boot(scores[ref], scores[new], k, n, d) for lab, k, n, d in METRICS}
            res["fixed"][key] = {lab: paired_boot(scores[ref], scores[new], k, n, d) for lab, k, n, d in fixed}
            res["costs"][key] = {lab: paired_mean(scores[ref], scores[new], get) for lab, get in COSTS}
    return res


def same_answer(g: dict, ref: dict) -> bool:
    return g["status"] == ref["status"] and g["answer"] == ref["answer"] and \
        [c["statement"] for c in g["claims"]] == [c["statement"] for c in ref["claims"]]


def changed(rows: list[str]) -> dict[str, str]:
    """id -> sens, lu dans les lignes de compare_runs.changes."""
    return {r.split(" | ")[0].lstrip("| "): r.split(" | ")[1] for r in rows}


def report(sample: list[dict], res: dict, gens: dict[str, dict]) -> str:
    sc = res["scores"]
    comp = {}
    for x in sample:
        comp[(x["kind"], x["level"])] = comp.get((x["kind"], x["level"]), 0) + 1
    L = ["# Essai A/B : contexte explicatif transmis au générateur", "",
         f"Échantillon de {len(sample)} questions tirées de la baseline `full_v3` (graine {ev.SEED}). "
         f"Générateur `{ev.GEMINI_MODEL}`, température 0, top {ev.RAG_TOP_K} chunks identiques et dans le même ordre ; "
         f"juge `{ev.JUDGE_MODEL}` version {ev.JUDGE_VERSION}, qui ne voit que les contenus originaux. "
         "Le validateur Python ne lit lui aussi que les contenus originaux.", "",
         "- **A** : générations de la baseline (cache), chunks originaux.",
         "- **B** : mêmes chunks avec leur contexte explicatif (métadonnées / contexte / contenu original séparés) "
         "et la règle 8 du prompt système (`src/rag.py`, `CONTEXT_RULES`).",
         "- **A2** : configuration A regénérée pendant l'essai. A2 − A mesure le bruit d'un nouveau tirage, "
         "sans aucun changement.", "",
         "Métriques indicatives (pas de validation humaine). L'échantillon surreprésente les échecs : les écarts ne "
         "s'extrapolent pas aux 200 questions.", "",
         "Conclusion retenue : prometteur mais non concluant. L'option reste expérimentale et désactivée par défaut "
         "(`with_context=False`) ; pas d'extension aux 200 questions pour l'instant.", "",
         "## Échantillon", "", "| Rôle dans la baseline | Catégorie | Questions |", "|---|---|---|"]
    L += [f"| {k} | {lvl} | {n} |" for (k, lvl), n in comp.items()]
    pairs = list(res["pairs"])
    head = "| Métrique | A | B | A2 | " + " | ".join(f"{k} [IC 95 %]" for k in pairs) + " |"
    sep = "|---|---|---|---|" + "---|" * len(pairs)

    def values(block: dict, lab: str) -> str:
        ba, a2a = block["B − A"][lab], block.get("A2 − A", {}).get(lab)
        cells = [f"{ev.fmt(ba['a'])} (n = {ba['n_a']})", f"{ev.fmt(ba['b'])} (n = {ba['n_b']})",
                 f"{ev.fmt(a2a['b'])} (n = {a2a['n_b']})" if a2a else "—"]
        return "| " + lab + " | " + " | ".join(cells + [fmt_diff(block[k][lab]) for k in pairs]) + " |"

    L += ["", "## Métriques (comparaison appariée)", "",
          "Écart et IC 95 % par bootstrap apparié sur les questions (10 000 tirages). n = questions qui entrent dans "
          "la métrique pour chaque config. A2 − A = bruit d'un nouveau tirage ; B − A2 compare deux tirages faits au "
          "même moment.", "", head, sep]
    L += [values(res["pairs"], lab) for lab, *_ in METRICS]
    L += ["", "## Completeness à périmètre fixe", "",
          "La Completeness ci-dessus exclut les clarifications justifiées, qui diffèrent selon la config : les "
          "questions comptées ne sont pas les mêmes. Ici, mêmes questions pour A, B et A2.", "", head, sep]
    L += [values(res["fixed"], lab) for lab in res["fixed"]["B − A"]]
    slow = {n: [x["id"] for x, s in zip(sample, sc[n]) if s["llm_ms"] > 10_000] for n in sc}
    L += ["", "## Coût", "", "Moyenne par question ; médiane entre parenthèses. La latence de A a été mesurée lors du run "
          "de la baseline, celles de B et A2 pendant l'essai : pour la latence, lire B − A2. La latence LLM inclut les "
          "attentes de nouvel essai après une erreur 429 ou 503 : préférer la médiane."
          + (" Appels de plus de 10 s : " + ", ".join(f"{n} {v}" for n, v in slow.items() if v) + "."
             if any(slow.values()) else ""), "",
          "| Mesure | A | B | A2 | " + " | ".join(f"{k} [IC 95 %]" for k in pairs) + " |", sep]
    for lab, _ in COSTS:
        c = res["costs"]
        a2 = c.get("A2 − A", {}).get(lab)
        L.append(f"| {lab} | {c['B − A'][lab]['a']:.0f} ({c['B − A'][lab]['a_p50']:.0f}) | "
                 f"{c['B − A'][lab]['b']:.0f} ({c['B − A'][lab]['b_p50']:.0f}) | "
                 + (f"{a2['b']:.0f} ({a2['b_p50']:.0f})" if a2 else "—") + " | "
                 + " | ".join(fmt_diff(c[k][lab], False) for k in pairs) + " |")
    rej = {n: sum(s["rejected_claims"] for s in sc[n]) for n in sc}
    stat = {n: {st: sum(s["status"] == st for s in sc[n]) for st in ("answer", "partial", "abstain", "clarify")} for n in sc}
    L += ["", "## Statuts et contrôles du code", "", "| Config | answer | partial | abstain | clarify | affirmations rejetées |",
          "|---|---|---|---|---|---|"]
    L += [f"| {n} | {stat[n]['answer']} | {stat[n]['partial']} | {stat[n]['abstain']} | {stat[n]['clarify']} | {rej[n]} |"
          for n in sc]
    others = [n for n in sc if n != "A"]
    ident = {n: sum(same_answer(gens[n][x["id"]], gens["A"][x["id"]]) for x in sample) for n in others}
    L += ["", "## Bruit", "", "Réponses identiques à A (statut, texte et affirmations), température 0 : "
          + ", ".join(f"{n} {ident[n]} / {len(sample)}" for n in others) + ". "
          "Un écart B − A n'est attribuable au contexte que s'il dépasse le bruit A2 − A ; une question qui change "
          "de la même façon dans A2 n'est pas un effet du contexte."]
    noise = changed(changes({"scores": sc["A"]}, {"scores": sc["A2"]})) if "A2" in sc else {}
    for new, ref in PAIRS:
        if new not in sc or ref not in sc:
            continue
        ch = changes({"scores": sc[ref]}, {"scores": sc[new]})
        count = {t: sum(f"| {t} |" in r for r in ch) for t in ("mieux", "moins bien", "autre")}
        extra = new == "B" and ref == "A" and bool(noise)
        if extra:
            ch = [r + (f" {'oui, même sens' if noise.get(i) == t else 'oui, autre sens' if i in noise else 'non'} |")
                  for r, (i, t) in zip(ch, changed(ch).items())]
        L += ["", f"## Questions dont le verdict change : {new} vs {ref} ({len(ch)})", "",
              f"{count['mieux']} mieux, {count['moins bien']} moins bien, {count['autre']} autre "
              "(« autre » : même correction, autre nombre d'énoncés non prouvés ou autre statut).", "",
              f"| id | sens | {ref} | {new} |" + (" change aussi dans A2 |" if extra else ""),
              "|---|---|---|---|" + ("---|" if extra else "")] + ch
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--phases", nargs="+", default=["select", "generate", "judge", "report"])
    ap.add_argument("--variants", nargs="+", default=list(VARIANTS))
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "google_genai", "elastic_transport"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    from dotenv import load_dotenv
    load_dotenv(ev.ROOT / ".env")

    anns = {a["id"]: a for a in ev.load_annotations()}
    base = {r["id"]: r for r in ev.read_jsonl(BASE / "generations.jsonl").values()}
    base_j = {r["id"]: r for r in ev.read_jsonl(BASE / "judgments.jsonl").values()}
    OUT.mkdir(parents=True, exist_ok=True)
    sample_path = OUT / "sample.json"
    if "select" in args.phases and not sample_path.exists():  # echantillon fige au premier tirage
        scores = json.loads((BASE / "metrics.json").read_text(encoding="utf-8"))["scores"]
        sample_path.write_text(json.dumps(select_sample(scores, anns, base), ensure_ascii=False, indent=1), encoding="utf-8")
    sample = json.loads(sample_path.read_text(encoding="utf-8"))
    chosen = [anns[x["id"]] for x in sample]
    runs = {"A": (base, base_j)}
    for name in args.variants:
        gens = generate(name, chosen, base) if "generate" in args.phases else \
            {r["id"]: r for r in ev.read_jsonl(OUT / name / "generations.jsonl").values()}
        juds = ev.judge(chosen, gens, OUT / name) if "judge" in args.phases else \
            {r["id"]: r for r in ev.read_jsonl(OUT / name / "judgments.jsonl").values()}
        if all(x["id"] in gens for x in sample):
            runs[name] = (gens, juds)
    if "report" in args.phases and "B" in runs:
        res = compare(sample, anns, runs)
        (OUT / "comparison.json").write_text(json.dumps({k: v for k, v in res.items() if k != "scores"},
                                                        ensure_ascii=False, indent=1), encoding="utf-8")
        (OUT / "report.md").write_text(report(sample, res, {n: g for n, (g, _) in runs.items()}), encoding="utf-8")
        print(f"-> {(OUT / 'report.md').relative_to(ev.ROOT)}")


if __name__ == "__main__":
    main()
