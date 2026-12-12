"""Evaluation du RAG standard (protocole : docs/protocole_eval_rag.md).

Phases, chacune en cache ligne par ligne dans results/rag_eval/<run>/ :
1. generate : src.rag.answer sur chaque question (gemini-3.5-flash-lite), contexte transmis conserve (ids) ;
2. judge    : gemini-3.1-flash-lite, deux appels separes par question :
   - "facts" : faits cles (correct / incorrect / absent), presence de chaque fait dans le contexte,
               affirmations supplementaires, pertinence ;
   - "faith" : Faithfulness et citations, avec les SEULS chunks transmis au generateur
               (aucun fait ni aucune preuve de reference dans ce prompt) ;
3. oracle   : echecs + echantillon de reussites, regeneres avec les chunks de reference ;
              on verifie que ce contexte contient tous les faits requis avant d'accuser le generateur ;
4. metrics  : metrics.json et report.md (bootstrap 10 000 tirages, graine 0).

Rien n'est recalcule : une ligne en cache est reutilisee si sa cle (question, configuration, version du
prompt du juge, generation jugee) n'a pas change. Quotas par modele : src.llm.RateLimiter.

    python -m eval.rag_eval --run pilot --pilot            # 10 questions representatives
    python -m eval.rag_eval --run full --all               # 200 questions (apres validation du pilote)
    python -m eval.rag_eval --run pilot --pilot --phases metrics   # recalcul des metriques seulement
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import re
import time
from pathlib import Path
from typing import Literal

import numpy as np
from pydantic import BaseModel

from eval.check_rag_annotations import _found, fact_values, load as load_annotations
from src.config import GEMINI_MODEL, JUDGE_MODEL, RAG_TOP_K

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/rag_eval"
JUDGE_VERSION = "v2"  # v2 : unites equivalentes acceptees (constat du pilote)
SEED, N_BOOT = 0, 10_000
# 10 questions representatives : 5 societes, chiffre simple, tableau, calculs, multi-hop, explication,
# question ambigue, question sans societe non ambigue, questions sans reponse (dont le cas incertain u-bnp-20).
PILOT = ["tte-05", "lvmh-16", "u-sch-11", "u-saf-06", "u-lvmh-18", "u-bnp-17", "u-saf-20", "u-tte-02",
         "bnp-18", "u-bnp-20"]
UNCERTAIN = {"u-bnp-20"}
log = logging.getLogger("rag_eval")


# ---------- schemas du juge ----------

class FactVerdict(BaseModel):
    id: str
    answer_verdict: Literal["correct", "incorrect", "absent"]
    in_context: bool
    justification: str


class ExtraClaim(BaseModel):
    statement: str
    verdict: Literal["correct", "incorrect", "unverifiable"]


class FactsJudgment(BaseModel):
    facts: list[FactVerdict]
    extra_claims: list[ExtraClaim]
    relevancy: int


class Statement(BaseModel):
    statement: str
    supported: bool


class CitationVerdict(BaseModel):
    label: str
    useful: bool


class ClaimVerdict(BaseModel):
    claim: int
    supported_by_citations: bool
    citations: list[CitationVerdict]


class FaithJudgment(BaseModel):
    statements: list[Statement]
    claims: list[ClaimVerdict]


FACTS_SYSTEM = """Tu évalues la réponse d'un assistant qui répond sur des rapports annuels 2025 de sociétés du CAC 40.
On te donne la question, la réponse, les faits de référence attendus et les extraits que l'assistant a reçus.
Pour CHAQUE fait de référence (garde son id) :
- answer_verdict = "correct" seulement si la réponse donne ce fait avec la bonne valeur, le bon signe (hausse ou baisse, \
charge ou produit), la bonne unité, la bonne période, le bon périmètre (société, division, comptes sociaux ou consolidés) \
et le bon sens. La simple présence du même nombre ne suffit pas. Un arrondi est accepté s'il reste dans la précision \
affichée par la réponse (47,9 % donné comme « environ 48 % » : correct ; « 50 % » : incorrect). Une unité différente \
mais équivalente, correctement convertie, est acceptée (0,5187 M€ = 518,7 k€ ; 12,2 Md€ pour 12 225 M€) ; une conversion \
fausse est incorrecte. Pour un fait calculé, \
le résultat doit rester dans la tolérance indiquée. Pour une fourchette, les deux bornes doivent être justes.
- "incorrect" si la réponse donne ce fait avec une erreur (valeur, signe, unité, période, périmètre ou sens) ;
- "absent" si la réponse ne le mentionne pas (une abstention ou une demande de précision : tous les faits sont absents).
- in_context = true si le fait est écrit dans les EXTRAITS reçus par l'assistant, ou s'en déduit directement \
(pour un calcul : tous les opérandes y figurent). Juge cela d'après les extraits seulement.
- justification : une phrase courte.
extra_claims : chaque information de la réponse (chiffre, date, fait) qui ne correspond à AUCUN fait de référence. \
verdict = "correct" si elle est confirmée par les extraits ou les faits de référence, "incorrect" si elle est contredite \
ou mal attribuée (mauvaise période, mauvais périmètre, mauvais signe), "unverifiable" sinon. Liste vide si rien.
relevancy : 3 = répond directement à la question, 2 = en partie ou avec du hors-sujet, 1 = ne répond pas \
(une abstention ou une demande de précision vaut 1)."""

FAITH_SYSTEM = """Tu vérifies si la réponse d'un assistant est fidèle aux extraits qu'il a reçus. Tu ne disposes \
d'AUCUNE autre source : n'utilise aucune connaissance extérieure, même si tu penses qu'un énoncé est vrai.
statements : découpe le texte de la réponse en énoncés atomiques (une information chacun). supported = true seulement \
si l'énoncé est écrit dans les extraits ou s'en déduit directement (calcul simple sur des chiffres des extraits).
claims : pour chaque affirmation numérotée, supported_by_citations = true si le texte réuni des extraits qu'elle cite \
prouve tout l'énoncé. Pour chaque citation (label), useful = true si cet extrait prouve l'affirmation à lui seul, ou si \
le retirer rendrait la preuve incomplète ; false s'il n'apporte rien à la preuve."""


# ---------- utilitaires ----------

def digest(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def read_jsonl(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return {r["key"]: r for r in rows}  # la derniere ligne d'une cle l'emporte


def append_jsonl(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def fetch_chunks(ids: list[str], es=None) -> dict[str, dict]:
    """Texte exact des chunks (champ "chunk", le meme que celui du prompt du generateur)."""
    from src.search import _client, index_name

    if not ids:
        return {}
    es = es or _client()
    resp = es.mget(index=index_name("bgem3"), ids=list(dict.fromkeys(ids)),
                   source=["company", "page", "pages", "text", "chunk"])
    return {d["_id"]: {"id": d["_id"], **d["_source"]} for d in resp["docs"] if d.get("found")}


def show_fact(f: dict) -> str:
    v = lambda x: x.replace(".", ",")
    head = f"[{f['id']}] ({'requis' if f['required'] else 'optionnel'}) {f['fact']}"
    if f["type"] == "number":
        val = f"valeur : {v(f['value'])} {f['unit']}"
    elif f["type"] == "range":
        val = f"fourchette : {v(f['range'][0])} à {v(f['range'][1])} {f['unit']}"
    elif f["type"] == "computed":
        ops = ", ".join(f"{o['name']} = {v(o['value'])} {o['unit']} ({o['label']})" for o in f["operands"])
        val = (f"calcul : {f['formula']} = {v(f['expected'])} {f['unit']} avec {ops} ; "
               f"tolérance ±max({f['tolerance']['abs']:g} ; {f['tolerance']['rel']:.0%})")
    else:
        val = ""
    ctx = " ; ".join(x for x in (f"période : {f['period']}" if f["period"] else "",
                                 f"périmètre : {f['scope']}" if f["scope"] else "") if x)
    return " — ".join(x for x in (head, val, ctx) if x)


def show_chunks(chunks: list[dict]) -> str:
    return "\n\n".join(f"[{c['label']}] {c['company']} | pages {', '.join(map(str, c['pages']))}\n{c['chunk']}" for c in chunks)


def show_answer(gen: dict) -> str:
    if gen["status"] in ("abstain", "clarify"):
        return f"(statut {gen['status']} : aucune réponse) {gen.get('reason', '')}"
    claims = "\n".join(f"{i}. {c['statement']} [sources : {', '.join(s['label'] for s in c['sources'])}]"
                       for i, c in enumerate(gen["claims"], 1))
    return f"Texte : {gen['answer']}\nAffirmations :\n{claims}"


def facts_prompt(ann: dict, gen: dict, chunks: list[dict]) -> str:
    facts = "\n".join(show_fact(f) for f in ann["key_facts"]) or "(aucun : la question n'a pas de réponse dans le corpus)"
    return (f"Question : {ann['question']}\nSociété de référence : {ann['company']}\n\nRÉPONSE DE L'ASSISTANT\n"
            f"{show_answer(gen)}\n\nFAITS DE RÉFÉRENCE\n{facts}\n\nEXTRAITS REÇUS PAR L'ASSISTANT\n{show_chunks(chunks)}")


def faith_prompt(question: str, gen: dict, chunks: list[dict]) -> str:
    """Faithfulness : uniquement les chunks transmis au generateur, jamais les faits ni les preuves de reference."""
    return f"Question : {question}\n\nRÉPONSE\n{show_answer(gen)}\n\nEXTRAITS REÇUS PAR L'ASSISTANT\n{show_chunks(chunks)}"


def context_of(gen: dict, texts: dict[str, dict]) -> list[dict]:
    return [{**r, "chunk": texts[r["chunk_id"]]["chunk"]} for r in gen["retrieved"] if r["chunk_id"] in texts]


# ---------- phases ----------

class Timed:
    """Mesure l'attente imposee par le limiteur (exclue de la latence)."""

    def __init__(self, llm):
        self.llm, self.wait_ms = llm, 0.0
        if llm.limiter:
            acquire = llm.limiter.acquire

            def timed(tokens):
                t0 = time.perf_counter()
                acquire(tokens)
                self.wait_ms += (time.perf_counter() - t0) * 1000

            llm.limiter.acquire = timed


def gen_config() -> dict:
    from src import rag

    return {"model": GEMINI_MODEL, "top_k": RAG_TOP_K, "system": digest(rag.SYSTEM)}


def generate(anns: list[dict], run: Path, llm=None, answer_fn=None, oracle: bool = False, contexts=None) -> dict:
    """Genere (ou relit en cache) une reponse par question. contexts : id -> hits imposes (oracle)."""
    from src.companies import detect_companies
    from src.rag import answer

    path = run / ("oracle.jsonl" if oracle else "generations.jsonl")
    cache, cfg, out = read_jsonl(path), gen_config(), {}
    answer_fn = answer_fn or answer
    for ann in anns:
        hits = contexts[ann["id"]] if oracle else None
        key = digest([ann["id"], ann["question"], cfg, [h["id"] for h in hits] if hits else None])
        if key in cache:
            out[ann["id"]] = cache[key]
            continue
        if llm is None:
            from src.llm import get_llm
            llm = get_llm("gemini", GEMINI_MODEL)
        timer = Timed(llm)
        retrieve_fn = (lambda q, size, **kw: {"hits": hits[:size], "companies": detect_companies(q), "timings_ms": {}}) \
            if oracle else None
        t0 = time.perf_counter()
        r = answer_fn(ann["question"], llm=llm, retrieve_fn=retrieve_fn)
        wall = (time.perf_counter() - t0) * 1000
        row = {"key": key, "id": ann["id"], "config": cfg, **r, "limiter_wait_ms": round(timer.wait_ms, 1),
               "wall_ms": round(wall, 1)}
        append_jsonl(path, row)
        out[ann["id"]] = row
        log.info("%s %s : %s", "oracle" if oracle else "generation", ann["id"], r["status"])
    return out


def judge(anns: list[dict], gens: dict, run: Path, llm=None, fetch=fetch_chunks, oracle: bool = False) -> dict:
    """Deux appels par question repondue (facts, faith) ; un seul (facts) pour une question A sans reponse."""
    path = run / ("oracle_judgments.jsonl" if oracle else "judgments.jsonl")
    cache, out = read_jsonl(path), {}
    for ann in anns:
        gen = gens.get(ann["id"])
        if gen is None:
            continue
        answered = gen["status"] in ("answer", "partial")
        need_facts = ann["expected"] == "answer" or answered
        need_faith = answered and not oracle
        if not (need_facts or need_faith):
            out[ann["id"]] = {"id": ann["id"], "facts": None, "faith": None}
            continue
        key = digest([ann["id"], JUDGE_VERSION, JUDGE_MODEL, gen["key"], ann["key_facts"], need_facts, need_faith])
        if key in cache:
            out[ann["id"]] = cache[key]
            continue
        if llm is None:
            from src.llm import get_llm
            llm = get_llm("gemini", JUDGE_MODEL)
        chunks = context_of(gen, fetch([r["chunk_id"] for r in gen["retrieved"]]))
        row = {"key": key, "id": ann["id"], "judge_model": JUDGE_MODEL, "judge_version": JUDGE_VERSION,
               "facts": None, "faith": None, "tokens": {"input": 0, "output": 0}}
        for name, need, system, prompt, schema in (
                ("facts", need_facts, FACTS_SYSTEM, lambda: facts_prompt(ann, gen, chunks), FactsJudgment),
                ("faith", need_faith, FAITH_SYSTEM, lambda: faith_prompt(ann["question"], gen, chunks), FaithJudgment)):
            if not need:
                continue
            resp = llm.generate(prompt(), system=system, max_tokens=4096, schema=schema, tag=f"judge_{name}")
            row[name] = resp.parsed.model_dump()
            row["tokens"]["input"] += resp.input_tokens
            row["tokens"]["output"] += resp.output_tokens
        append_jsonl(path, row)
        out[ann["id"]] = row
        log.info("juge %s%s", "oracle " if oracle else "", ann["id"])
    return out


def oracle_context(ann: dict, es=None, scorer=None) -> list[dict]:
    """Chunks qui recouvrent les pages de preuve, classes par le reranker, au plus RAG_TOP_K."""
    from src.search import _client, index_name, rerank, rerank_scores

    pages = sorted({p for f in ann["key_facts"] for p in f["evidence_pages"]})
    es = es or _client()
    resp = es.search(index=index_name("bgem3"), size=100, source=["company", "page", "pages", "text", "chunk"],
                     query={"bool": {"filter": [{"term": {"company": ann["company"]}}, {"terms": {"pages": pages}}]}})
    hits = [{"id": h["_id"], "score": h["_score"], **h["_source"]} for h in resp["hits"]["hits"]]
    return rerank(ann["question"], hits, RAG_TOP_K, scorer=scorer or rerank_scores)


def oracle_coverage(ann: dict, hits: list[dict]) -> dict:
    """Controle sans LLM : chaque valeur des faits requis chiffres figure-t-elle dans le contexte oracle ?"""
    from src.rag import numbers

    text = "\n".join(h["chunk"] for h in hits)
    nums = numbers(text)
    missing = [f["id"] for f in ann["key_facts"] if f["required"]
               and not all(_found(v, text, nums) for v, _ in fact_values(f))]
    return {"numeric_complete": not missing, "missing_numeric": missing}


# ---------- metriques ----------

def auto_present(ann: dict, gen: dict) -> list[str]:
    """Diagnostic sans LLM : faits chiffres dont la valeur apparait dans la reponse (jamais une preuve de justesse)."""
    from src.rag import numbers

    text = " ".join([gen.get("answer") or ""] + [c["statement"] for c in gen.get("claims", [])])
    nums = numbers(text)
    return [f["id"] for f in ann["key_facts"] if f["type"] == "number" and gen["status"] in ("answer", "partial")
            and _found(f["value"].lstrip("-"), text, nums)]


def question_scores(ann: dict, gen: dict, jud: dict | None, ambiguous: bool | None = None) -> dict:
    """Mesures d'une question a partir de son annotation, de sa generation et de son jugement."""
    ambiguous = ann["accept_clarify"] if ambiguous is None else ambiguous
    status = gen["status"]
    answered = status in ("answer", "partial")
    facts = {f["id"]: f for f in ann["key_facts"]}
    fj = (jud or {}).get("facts") or {}
    verdicts = {v["id"]: v for v in fj.get("facts", []) if v["id"] in facts}
    missing_verdicts = [i for i in facts if i not in verdicts]
    for i in missing_verdicts:  # un fait oublie par le juge compte "absent", hors contexte
        verdicts[i] = {"id": i, "answer_verdict": "absent", "in_context": False, "justification": "non juge"}
    if not answered:  # pas de reponse : aucun fait ne peut etre affirme
        verdicts = {i: {**v, "answer_verdict": "absent"} for i, v in verdicts.items()}
    req = [i for i, f in facts.items() if f["required"]]
    correct = sum(v["answer_verdict"] == "correct" for v in verdicts.values())
    incorrect = sum(v["answer_verdict"] == "incorrect" for v in verdicts.values())
    extras = fj.get("extra_claims", []) if answered else []
    extra_wrong = sum(e["verdict"] == "incorrect" for e in extras)
    req_correct = sum(verdicts[i]["answer_verdict"] == "correct" for i in req)
    req_in_ctx = sum(bool(verdicts[i]["in_context"]) for i in req)
    faith = (jud or {}).get("faith") or {}
    st = faith.get("statements", [])
    cl = faith.get("claims", [])
    cites = [c for x in cl for c in x["citations"]]
    pages_ret = {p for r in gen["retrieved"] for p in r["pages"]}
    s = {"id": ann["id"], "expected": ann["expected"], "status": status, "answered": answered,
         "justified_clarify": status == "clarify" and ambiguous,
         "correct": correct, "incorrect": incorrect, "extra_wrong": extra_wrong,
         "extra_unverifiable": sum(e["verdict"] == "unverifiable" for e in extras),
         "n_required": len(req), "req_correct": req_correct, "req_in_context": req_in_ctx,
         "statements": len(st), "supported": sum(x["supported"] for x in st),
         "claims_judged": len(cl), "claims_supported": sum(x["supported_by_citations"] for x in cl),
         "citations": len(cites), "citations_useful": sum(c["useful"] for c in cites),
         "rejected_claims": len(gen.get("rejected_claims", [])), "kept_claims": len(gen.get("claims", [])),
         "relevancy": fj.get("relevancy") if answered else None, "missing_verdicts": missing_verdicts,
         "page_hit": any(p in pages_ret for f in ann["key_facts"] for p in f["evidence_pages"]),
         "page_recall": (sum(any(p in pages_ret for p in facts[i]["evidence_pages"]) for i in req) / len(req)) if req else None,
         "presence_not_correct": sum(1 for i in auto_present(ann, gen) if verdicts[i]["answer_verdict"] != "correct"),
         "presence_hits": len(auto_present(ann, gen)),
         "cited_companies": sorted({x["company"] for c in gen.get("claims", []) for x in c["sources"]}),
         "latency_ms": (gen["timings_ms"].get("retrieval", 0) + gen["timings_ms"].get("llm", 0)
                        - gen.get("limiter_wait_ms", 0)),
         "retrieval_ms": gen["timings_ms"].get("retrieval", 0),
         "llm_ms": gen["timings_ms"].get("llm", 0) - gen.get("limiter_wait_ms", 0),
         "gen_tokens": gen.get("tokens", {}), "judge_tokens": (jud or {}).get("tokens", {"input": 0, "output": 0})}
    s["question_correct"] = answered and correct >= 1 and incorrect == 0 and extra_wrong == 0
    s["wrong_company"] = answered and bool(s["cited_companies"]) and not set(s["cited_companies"]) & set(ann["accepted_companies"])
    s["complete"] = req_correct == len(req) if req else None
    return s


def ratio(num: float, den: float) -> float | None:
    return num / den if den else None


def boot(rows: list[dict], num, den) -> dict:
    """Ratio somme(num) / somme(den) et IC 95 % par bootstrap sur les questions (graine fixe)."""
    if not rows:
        return {"value": None, "ci95": None, "n": 0}
    a = np.array([num(r) for r in rows], float)
    b = np.array([den(r) for r in rows], float)
    value = ratio(a.sum(), b.sum())
    rng = np.random.default_rng(SEED)
    idx = rng.integers(0, len(rows), size=(N_BOOT, len(rows)))
    sa, sb = a[idx].sum(1), b[idx].sum(1)
    ok = sb > 0
    ci = [float(np.percentile(sa[ok] / sb[ok], 2.5)), float(np.percentile(sa[ok] / sb[ok], 97.5))] if ok.any() else None
    return {"value": value, "ci95": ci, "n": len(rows), "num": float(a.sum()), "den": float(b.sum())}


def pct(values: list[float], q: float) -> float | None:
    return float(np.percentile(values, q)) if values else None


def abstention(scores: list[dict]) -> dict:
    u = [s for s in scores if s["expected"] == "abstain"]
    ok = lambda s: s["status"] == "abstain" or s["justified_clarify"]
    abst = [s for s in scores if s["status"] == "abstain"]
    a_q = [s for s in scores if s["expected"] == "answer"]
    return {"recall": boot(u, lambda s: ok(s), lambda s: 1),
            "precision": boot(abst, lambda s: s["expected"] == "abstain", lambda s: 1),
            "u_total": len(u), "u_abstained": sum(ok(s) for s in u),
            "u_answered_invented": sum(s["answered"] for s in u),
            "u_unjustified_clarify": sum(s["status"] == "clarify" and not s["justified_clarify"] for s in u),
            "a_abstain": sum(s["status"] == "abstain" for s in a_q), "a_partial": sum(s["status"] == "partial" for s in a_q),
            "a_justified_clarify": sum(s["justified_clarify"] for s in a_q),
            "a_unjustified_clarify": sum(s["status"] == "clarify" and not s["justified_clarify"] for s in a_q)}


def compute_metrics(anns: dict, gens: dict, juds: dict, first_id: str | None = None) -> dict:
    scores = [question_scores(anns[i], gens[i], juds.get(i)) for i in anns if i in gens]
    A = [s for s in scores if s["expected"] == "answer"]
    A_eval = [s for s in A if not s["justified_clarify"]]  # clarification justifiee : hors calcul
    A_ans = [s for s in A if s["answered"]]
    answered = [s for s in scores if s["answered"]]
    lat = [s for s in scores if s["id"] != first_id]
    m = {
        "n_questions": len(scores),
        "correctness_facts": boot(A_ans, lambda s: s["correct"], lambda s: s["correct"] + s["incorrect"] + s["extra_wrong"]),
        "correctness_questions": boot(A_ans, lambda s: s["question_correct"], lambda s: 1),
        "completeness": boot(A_eval, lambda s: s["req_correct"], lambda s: s["n_required"]),
        "completeness_answered": boot([s for s in A_eval if s["answered"]], lambda s: s["req_correct"], lambda s: s["n_required"]),
        "completeness_partial": boot([s for s in A_eval if s["status"] == "partial"], lambda s: s["req_correct"], lambda s: s["n_required"]),
        "faithfulness": boot([s for s in answered if s["statements"]], lambda s: s["supported"] / s["statements"], lambda s: 1),
        "rejected_claims_rate": ratio(sum(s["rejected_claims"] for s in scores),
                                      sum(s["rejected_claims"] + s["kept_claims"] for s in scores)),
        "relevancy": boot([s for s in answered if s["relevancy"]], lambda s: (min(max(s["relevancy"], 1), 3) - 1) / 2, lambda s: 1),
        "citation_recall": boot(answered, lambda s: s["claims_supported"], lambda s: s["claims_judged"]),
        "citation_precision": boot(answered, lambda s: s["citations_useful"], lambda s: s["citations"]),
        "extra_claims": {"wrong": sum(s["extra_wrong"] for s in scores), "unverifiable": sum(s["extra_unverifiable"] for s in scores)},
        "abstention": abstention(scores),
        "clarification": {"justified": sum(s["justified_clarify"] for s in scores),
                          "unjustified": sum(s["status"] == "clarify" and not s["justified_clarify"] for s in scores),
                          "wrong_company": sum(s["wrong_company"] for s in scores)},
        "retrieval": {"page_hit@10": ratio(sum(s["page_hit"] for s in A), len(A)),
                      "page_recall@10": ratio(sum(s["page_recall"] or 0 for s in A), len([s for s in A if s["page_recall"] is not None])),
                      "required_facts_in_context_judge": ratio(sum(s["req_in_context"] for s in A), sum(s["n_required"] for s in A))},
        "latency_ms": {k: {"p50": pct([s[k] for s in lat], 50), "p95": pct([s[k] for s in lat], 95)}
                       for k in ("latency_ms", "retrieval_ms", "llm_ms")},
        "tokens": {ph: {d: {"mean": float(np.mean([s[f"{ph}_tokens"].get(d, 0) for s in scores])) if scores else None,
                            "p50": pct([s[f"{ph}_tokens"].get(d, 0) for s in scores], 50),
                            "p95": pct([s[f"{ph}_tokens"].get(d, 0) for s in scores], 95),
                            "total": sum(s[f"{ph}_tokens"].get(d, 0) for s in scores)} for d in ("input", "output")}
                   for ph in ("gen", "judge")},
        "judge_missing_verdicts": sum(len(s["missing_verdicts"]) for s in scores),
        "presence_vs_judge": {"value_present": sum(s["presence_hits"] for s in scores),
                              "present_but_not_correct": sum(s["presence_not_correct"] for s in scores)},
    }
    # cas incertain : effet de l'autre lecture (question ambigue, clarification acceptee) sur l'abstention
    alt = [question_scores(anns[i], gens[i], juds.get(i), ambiguous=(not anns[i]["accept_clarify"]) if i in UNCERTAIN else None)
           for i in anns if i in gens]
    m["uncertain"] = {i: {"status": gens[i]["status"], "as_annotated": m["abstention"]["recall"]["value"],
                          "other_reading": abstention(alt)["recall"]["value"]} for i in UNCERTAIN if i in gens}
    return {"metrics": m, "scores": scores}


def attribute(s: dict, oracle: dict | None) -> str:
    """Categorie d'echec (section 5 du protocole) pour une question A en echec."""
    if s["wrong_company"]:
        return "mauvaise société"
    if s["n_required"] and s["req_in_context"] == s["n_required"]:
        return "génération : erreur de valeur" if s["incorrect"] else "génération : omission ou abstention à tort"
    if not oracle:
        return "retrieval probable (oracle non lancé)"
    if not oracle["context_complete"]:
        return "contexte oracle incomplet : non attribuable"
    if oracle["success"]:
        return "retrieval : aucune preuve récupérée" if s["req_in_context"] == 0 else "retrieval : preuve partielle"
    return "échec aussi avec l'oracle : génération ou annotation à revoir"


def is_failure(s: dict) -> bool:
    return s["expected"] == "answer" and not s["justified_clarify"] and not (s["question_correct"] and s["complete"])


# ---------- rapport ----------

def fmt(x, p=True) -> str:
    if x is None:
        return "—"
    return f"{x:.0%}" if p else f"{x:,.0f}".replace(",", " ")


def fmt_boot(b: dict) -> str:
    if b["value"] is None:
        return "— (n = 0)"
    ci = f" [{b['ci95'][0]:.0%} ; {b['ci95'][1]:.0%}]" if b["ci95"] else ""
    return f"{b['value']:.0%}{ci} (n = {b['n']})"


def report(res: dict, anns: dict, gens: dict, juds: dict, oracle: dict, run_name: str) -> str:
    m, scores = res["metrics"], res["scores"]
    ab, cl = m["abstention"], m["clarification"]
    L = [f"# Évaluation RAG : run `{run_name}`", "",
         f"Générateur `{GEMINI_MODEL}`, juge `{JUDGE_MODEL}` (version de prompt {JUDGE_VERSION}), top {RAG_TOP_K}. "
         f"{m['n_questions']} questions. IC 95 % par bootstrap ({N_BOOT} tirages, graine {SEED}).",
         "Annotations : référence de développement validée par l'utilisateur, **non intégralement vérifiée par un humain**.",
         "Juge : métriques indicatives tant que la relecture humaine des jugements n'est pas faite.", "",
         "## Métriques", "", "| Métrique | Valeur |", "|---|---|",
         f"| Correctness (faits) | {fmt_boot(m['correctness_facts'])} |",
         f"| Correctness (questions) | {fmt_boot(m['correctness_questions'])} |",
         f"| Completeness (questions A, abstention = 0) | {fmt_boot(m['completeness'])} |",
         f"| Completeness (questions répondues) | {fmt_boot(m['completeness_answered'])} |",
         f"| Faithfulness | {fmt_boot(m['faithfulness'])} |",
         f"| Affirmations rejetées par le code | {fmt(m['rejected_claims_rate'])} |",
         f"| Answer Relevancy | {fmt_boot(m['relevancy'])} |",
         f"| Citation Recall | {fmt_boot(m['citation_recall'])} |",
         f"| Citation Precision | {fmt_boot(m['citation_precision'])} |",
         f"| Affirmations supplémentaires fausses / non vérifiables | {m['extra_claims']['wrong']} / {m['extra_claims']['unverifiable']} |",
         f"| Abstention Recall (U) | {fmt_boot(ab['recall'])} |",
         f"| Abstention Precision | {fmt_boot(ab['precision'])} |",
         f"| Réponses inventées sur U | {ab['u_answered_invented']} |",
         f"| Abstentions sur A / partial sur A | {ab['a_abstain']} / {ab['a_partial']} |",
         f"| Clarifications justifiées / non justifiées / mauvaise société | {cl['justified']} / {cl['unjustified']} / {cl['wrong_company']} |",
         f"| page_hit@10 / page_recall@10 (A) | {fmt(m['retrieval']['page_hit@10'])} / {fmt(m['retrieval']['page_recall@10'])} |",
         f"| Faits requis présents dans le contexte (juge) | {fmt(m['retrieval']['required_facts_in_context_judge'])} |",
         f"| Latence totale P50 / P95 (hors attente du limiteur, hors 1re question) | "
         f"{fmt(m['latency_ms']['latency_ms']['p50'], False)} / {fmt(m['latency_ms']['latency_ms']['p95'], False)} ms |",
         f"| Recherche P50 / P95 | {fmt(m['latency_ms']['retrieval_ms']['p50'], False)} / {fmt(m['latency_ms']['retrieval_ms']['p95'], False)} ms |",
         f"| LLM P50 / P95 | {fmt(m['latency_ms']['llm_ms']['p50'], False)} / {fmt(m['latency_ms']['llm_ms']['p95'], False)} ms |",
         f"| Tokens génération (entrée / sortie, total) | {fmt(m['tokens']['gen']['input']['total'], False)} / {fmt(m['tokens']['gen']['output']['total'], False)} |",
         f"| Tokens juge (entrée / sortie, total) | {fmt(m['tokens']['judge']['input']['total'], False)} / {fmt(m['tokens']['judge']['output']['total'], False)} |",
         f"| Verdicts oubliés par le juge | {m['judge_missing_verdicts']} |",
         f"| Diagnostic : valeur présente dans la réponse mais fait non correct selon le juge | "
         f"{m['presence_vs_judge']['present_but_not_correct']} sur {m['presence_vs_judge']['value_present']} |", ""]
    if m["uncertain"]:
        L += ["## Cas incertain", ""]
        for i, u in m["uncertain"].items():
            L.append(f"- **{i}** : statut `{u['status']}`. Abstention Recall selon l'annotation : {fmt(u['as_annotated'])} ; "
                     f"si la question était jugée ambiguë (clarification acceptée) : {fmt(u['other_reading'])}. "
                     "Aucune autre métrique n'en dépend (question sans réponse).")
        L.append("")
    L += ["## Détail par question", "",
          "| id | attendu | statut | faits corrects / faux / absents | suppl. fausses | requis dans le contexte | fidélité | catégorie |",
          "|---|---|---|---|---|---|---|---|"]
    for s in scores:
        absent = s["n_required"] - s["req_correct"]
        cat = attribute(s, oracle.get(s["id"])) if is_failure(s) else ("succès" if s["expected"] == "answer" and not s["justified_clarify"] else
                                                                        "clarification justifiée" if s["justified_clarify"] else
                                                                        "abstention correcte" if s["status"] == "abstain" else "échec sur U")
        faith = f"{s['supported']}/{s['statements']}" if s["statements"] else "—"
        L.append(f"| {s['id']} | {s['expected']} | {s['status']} | {s['correct']} / {s['incorrect']} / {absent} | "
                 f"{s['extra_wrong']} | {s['req_in_context']}/{s['n_required']} | {faith} | {cat} |")
    if oracle:
        L += ["", "## Oracle (chunks de référence)", "",
              "| id | rôle | contexte complet (chiffres) | contexte complet (juge) | statut oracle | réussite oracle |", "|---|---|---|---|---|---|"]
        for i, o in oracle.items():
            L.append(f"| {i} | {o['role']} | {'oui' if o['numeric_complete'] else 'non ' + str(o['missing_numeric'])} | "
                     f"{'oui' if o['judge_complete'] else 'non'} | {o['status']} | {'oui' if o['success'] else 'non'} |")
    L += ["", "## Réponses et jugements", ""]
    for s in scores:
        g, j = gens[s["id"]], juds.get(s["id"]) or {}
        L += [f"### {s['id']} : {anns[s['id']]['question']}", "", f"Statut `{g['status']}`. {g.get('answer') or g.get('reason', '')}", ""]
        for v in ((j.get("facts") or {}).get("facts") or []):
            L.append(f"- {v['id']} : **{v['answer_verdict']}**, dans le contexte : {'oui' if v['in_context'] else 'non'}. {v['justification']}")
        for e in ((j.get("facts") or {}).get("extra_claims") or []):
            L.append(f"- supplémentaire **{e['verdict']}** : {e['statement']}")
        for st in ((j.get("faith") or {}).get("statements") or []):
            if not st["supported"]:
                L.append(f"- énoncé non prouvé par le contexte : {st['statement']}")
        L.append("")
    return "\n".join(L) + "\n"


# ---------- relecture humaine du juge ----------

REVIEW_STRATA = [("réponse correcte", 8), ("réponse partielle", 5), ("fait faux ou affirmation fausse", 6),
                 ("abstention sur question avec réponse", 4), ("abstention sur question sans réponse", 2),
                 ("clarification justifiée", 3), ("clarification non justifiée", 2)]


def stratum(s: dict) -> str | None:
    if s["status"] == "clarify":
        return "clarification justifiée" if s["justified_clarify"] else "clarification non justifiée"
    if s["status"] == "abstain":
        return "abstention sur question avec réponse" if s["expected"] == "answer" else "abstention sur question sans réponse"
    if s["incorrect"] or s["extra_wrong"]:
        return "fait faux ou affirmation fausse"
    if s["status"] == "partial":
        return "réponse partielle"
    return "réponse correcte" if s["question_correct"] else None


def select_review(scores: list[dict], anns: dict) -> list[tuple[str, str]]:
    """30 jugements representatifs : tirage par strate (graine 0), en alternant les societes."""
    import random

    rng, chosen = random.Random(SEED), []
    for name, n in REVIEW_STRATA:
        pool = sorted(s["id"] for s in scores if stratum(s) == name)
        rng.shuffle(pool)
        by_comp = {}
        for i in pool:
            by_comp.setdefault(anns[i]["company"], []).append(i)
        picked = []
        while len(picked) < min(n, len(pool)):
            for comp in sorted(by_comp):
                if by_comp[comp] and len(picked) < n:
                    picked.append(by_comp[comp].pop(0))
        chosen += [(i, name) for i in picked]
    return chosen


def review_sheet(chosen: list[tuple[str, str]], anns: dict, gens: dict, juds: dict) -> str:
    L = ["# Relecture humaine de 30 jugements", "",
         f"Tirage stratifié, graine {SEED} (`eval/rag_eval.py`, `select_review`). Pour chaque question, cocher l'accord "
         "avec chaque verdict du juge. Le taux d'accord sera publié ; sous 85 %, les métriques jugées restent indicatives.", ""]
    for k, (i, name) in enumerate(chosen, 1):
        g, j, a = gens[i], juds.get(i) or {}, anns[i]
        L += [f"## {k}. {i} ({name}, {a['company']})", "", f"**Question** : {a['question']}", "",
              f"**Statut** `{g['status']}`. **Réponse** : {g.get('answer') or g.get('reason', '')}", ""]
        for f in a["key_facts"]:
            v = next((x for x in ((j.get("facts") or {}).get("facts") or []) if x["id"] == f["id"]), None)
            verdict = f"**{v['answer_verdict']}**, contexte : {'oui' if v['in_context'] else 'non'} — {v['justification']}" if v else "non jugé"
            L.append(f"- [ ] accord — {show_fact(f)} → {verdict}")
        for e in ((j.get("facts") or {}).get("extra_claims") or []):
            L.append(f"- [ ] accord — affirmation supplémentaire « {e['statement']} » → **{e['verdict']}**")
        for st in ((j.get("faith") or {}).get("statements") or []):
            L.append(f"- [ ] accord — fidélité : « {st['statement']} » → {'prouvé' if st['supported'] else '**non prouvé**'}")
        if not j.get("facts") and not j.get("faith"):
            L.append("- [ ] accord — aucun appel au juge (statut seul : métrique automatique)")
        L.append("")
    return "\n".join(L) + "\n"


# ---------- orchestration ----------

def run_oracle(anns: dict, scores: list[dict], gens: dict, run: Path, n_success: int) -> dict:
    """Echecs + echantillon stratifie de reussites (graine 0), regeneres avec les chunks de reference."""
    import random

    fails = [s["id"] for s in scores if is_failure(s)]
    ok = [s["id"] for s in scores if s["expected"] == "answer" and not s["justified_clarify"] and not is_failure(s)]
    rng, by_comp = random.Random(SEED), {}
    for i in sorted(ok):
        by_comp.setdefault(anns[i]["company"], []).append(i)
    witnesses = []
    while len(witnesses) < min(n_success, len(ok)):
        for comp in sorted(by_comp):
            if by_comp[comp] and len(witnesses) < n_success:
                witnesses.append(by_comp[comp].pop(rng.randrange(len(by_comp[comp]))))
    chosen = [anns[i] for i in fails + witnesses]
    ctx = {a["id"]: oracle_context(a) for a in chosen}
    ogens = generate(chosen, run, oracle=True, contexts=ctx)
    ojuds = judge(chosen, ogens, run, oracle=True)
    out = {}
    for a in chosen:
        s = question_scores(a, ogens[a["id"]], ojuds.get(a["id"]))
        cov = oracle_coverage(a, ctx[a["id"]])
        out[a["id"]] = {"role": "échec" if a["id"] in fails else "témoin", **cov,
                        "judge_complete": s["req_in_context"] == s["n_required"],
                        "context_complete": cov["numeric_complete"] and s["req_in_context"] == s["n_required"],
                        "status": ogens[a["id"]]["status"], "success": s["question_correct"] and bool(s["complete"]),
                        "chunks": [h["id"] for h in ctx[a["id"]]], "scores": s}
    (run / "oracle_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pilot", action="store_true")
    g.add_argument("--all", action="store_true")
    g.add_argument("--ids", nargs="+")
    ap.add_argument("--phases", nargs="+", default=["generate", "judge", "oracle", "metrics"])
    ap.add_argument("--oracle-successes", type=int, default=15)
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpcore", "google_genai", "elastic_transport", "sentence_transformers"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
    all_anns = {a["id"]: a for a in load_annotations()}
    if any(a["validated"] != "dev_reference" for a in all_anns.values()):
        raise SystemExit("annotations non validees : evaluation refusee")
    ids = PILOT if args.pilot else list(all_anns) if args.all else args.ids
    anns = {i: all_anns[i] for i in ids}
    run = OUT / args.run
    run.mkdir(parents=True, exist_ok=True)
    gens = generate(list(anns.values()), run) if "generate" in args.phases else \
        {r["id"]: r for r in read_jsonl(run / "generations.jsonl").values()}
    gens = {i: g for i, g in gens.items() if i in anns}
    juds = judge(list(anns.values()), gens, run) if "judge" in args.phases else \
        {r["id"]: r for r in read_jsonl(run / "judgments.jsonl").values()}
    res = compute_metrics(anns, gens, juds, first_id=ids[0])
    oracle = {}
    if "oracle" in args.phases:
        oracle = run_oracle(anns, res["scores"], gens, run, args.oracle_successes)
    elif (run / "oracle_summary.json").exists():
        oracle = json.loads((run / "oracle_summary.json").read_text(encoding="utf-8"))
    if "metrics" in args.phases:
        res["metrics"]["oracle"] = {i: {k: v for k, v in o.items() if k != "scores"} for i, o in oracle.items()}
        res["metrics"]["failure_categories"] = {s["id"]: attribute(s, oracle.get(s["id"])) for s in res["scores"] if is_failure(s)}
        (run / "metrics.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        (run / "report.md").write_text(report(res, anns, gens, juds, oracle, args.run), encoding="utf-8")
        if len(anns) >= 100:
            chosen = select_review(res["scores"], anns)
            (run / "judge_review.md").write_text(review_sheet(chosen, anns, gens, juds), encoding="utf-8")
        print(f"-> {(run / 'report.md').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
