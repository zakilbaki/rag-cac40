"""RAG adaptatif reactif (LangGraph), option RAG_ADAPTIVE : premier passage = pipeline v4, puis intervention
conditionnelle. Conception : docs/rag_adaptatif.md. LangGraph orchestre ; chaque noeud appelle les composants du
projet (src.search, src.rag, src.query_transform). Pas de LangChain.

    analyser -> rechercher -> generer -> evaluer -> finaliser
                                           |  \\-> clarifier -> finaliser
                                           \\-> reformuler -> rechercher_plus -> generer -> evaluer ...

Bornes, verifiees par le code : MAX_ATTEMPTS passages de generation, MAX_LLM_CALLS appels LLM en tout (un echec
de la reformulation ne declenche pas d'autre appel), MAX_QUERIES recherches supplementaires sans reranking,
MAX_RERANKS reranking en tout.

    python -m src.graph "Quel est le résultat avant impôt de Global Banking en 2025 ?"
"""

from __future__ import annotations

import argparse
import json
import re
import time
from dataclasses import dataclass
from typing import Callable, TypedDict

from . import rag, search
from . import query_transform as qt
from .companies import detect_companies, normalize
from .config import RAG_TOP_K, RAG_WEAK_RERANK_SCORE, RERANK_DEPTH, TABLE_RETRIEVER
from .cues import question_cues
from .numeric import numbers

MAX_ATTEMPTS = 2   # passages retrieval + generation
MAX_LLM_CALLS = 3  # generation, reformulation, seconde generation
MAX_QUERIES = 3    # recherches de la seconde passe (RRF seule, sans reranking)
MAX_RERANKS = 2    # premier passage + fusion
MAX_NEW = 20       # nouveaux candidats au plus dans la fusion
RANK = {"abstain": 0, "clarify": 0, "partial": 1, "answer": 2}
YEAR = re.compile(r"(19|20)\d\d")
RUN_FIELDS = {"key", "id", "config", "limiter_wait_ms", "wall_ms", "reused_from"}  # champs du run, pas de la reponse
MULTI_PART = re.compile(r"\bet\b|\bpuis\b|\bainsi que\b|;", re.I)


class State(TypedDict, total=False):
    question: str
    companies: list[str]           # societes citees dans la question
    cues: dict[str, list[str]]     # indices de societe dans la question (src/cues.py), si aucune n'est citee
    attempt: int
    budget: dict[str, int]         # llm, searches, reranks consommes
    tokens: dict[str, int]
    first_hits: list[dict]         # contexte du premier passage
    hits: list[dict]               # contexte transmis a la derniere generation (avec provenance)
    queries: list[str]
    result: dict                   # sortie de la derniere generation
    best: dict                     # reponse retenue
    decision: str
    trace: list[dict]


@dataclass
class Deps:
    """Composants injectes (les tests remplacent LLM, recherche et reranker par des fonctions factices)."""
    llm: object = None
    retrieve: Callable = search.retrieve
    rerank_scores: Callable = search.rerank_scores
    read: Callable = search.table_text if TABLE_RETRIEVER else (lambda h: h["text"])
    decompose: Callable = qt.decompose
    rewrite: Callable = qt.rewrite
    cues: Callable = question_cues
    k: int = RAG_TOP_K
    seed: dict | None = None  # question -> sortie v4 en cache, reprise comme 1er passage si le contexte est identique


# ---------- heuristiques ----------

def _words(text: str) -> set[str]:
    return {w for w in normalize(text).split() if len(w) >= 4 and not w.isdigit()}


def _values(text: str) -> set[str]:
    """Nombres d'une affirmation, hors annees (une annee situe le fait, elle ne le distingue pas)."""
    return {x for x in numbers(text) if not YEAR.fullmatch(x)}


def relation(claim: dict, others: list[dict]) -> str:
    """'same' (meme fait), 'conflict' (meme sujet, autres valeurs) ou 'new'. Heuristique lexicale."""
    w, n = _words(claim["statement"]), _values(claim["statement"])
    for o in others:
        ow, on = _words(o["statement"]), _values(o["statement"])
        jac = len(w & ow) / len(w | ow) if w | ow else 0.0
        if n and n == on and jac >= 0.3 or not n and not on and jac >= 0.6:
            return "same"
        if jac >= 0.5 and n and on and not (n & on):
            return "conflict"
    return "new"


def select_best(prev: dict, new: dict, first_ids: set[str]) -> tuple[dict, dict]:
    """Heuristique de choix entre la reponse retenue et la nouvelle, pas une garantie de non-regression :
    - les faits verifies deja retenus sont gardes ; un fait nouveau qui les contredit est ecarte, un doublon aussi ;
    - le statut ne monte (abstention ou clarification -> reponse, partial -> answer) que si une affirmation cite un
      extrait absent du premier contexte (protection des questions sans reponse)."""
    old, add = prev["claims"], new["claims"] if new["status"] in ("answer", "partial") else []
    if not add:
        return prev, {"choix": "precedente", "motif": "nouvelle reponse sans affirmation verifiee"}
    if not old:
        fresh = [c for c in add if any(s["chunk_id"] not in first_ids for s in c["sources"])]
        if not fresh:
            return prev, {"choix": "precedente", "motif": "aucune affirmation sur un extrait nouveau"}
        return new, {"choix": "nouvelle", "motif": "premieres affirmations verifiees, sur extraits nouveaux"}
    rel = [relation(c, old) for c in add]
    covered = all(relation(o, add) == "same" for o in old)
    conflicts = rel.count("conflict")
    if covered and not conflicts:
        info = {"choix": "nouvelle", "motif": "couvre tous les faits precedents", "faits_nouveaux": rel.count("new")}
        if RANK[new["status"]] > RANK[prev["status"]] and not any(
                s["chunk_id"] not in first_ids for c in add for s in c["sources"]):
            # statut et motif de la reponse precedente : un partial garde explique ce qui manque
            return new | {"status": prev["status"], "reason": prev.get("reason", "")}, info | {"statut_garde": prev["status"]}
        return new, info
    extra = [c for c, r in zip(add, rel) if r == "new"]
    if not extra:
        return prev, {"choix": "precedente", "motif": "aucun fait nouveau compatible", "conflits": conflicts}
    labels = {r["chunk_id"]: r["label"] for r in new["retrieved"]}
    keep = [{**c, "sources": [{**s, "label": labels.get(s["chunk_id"], s["label"])} for s in c["sources"]]} for c in old]
    merged = keep + extra
    status = "answer" if prev["status"] == new["status"] == "answer" else "partial"
    return new | {"status": status, "claims": merged, "answer": " ".join(c["statement"] for c in merged)}, {
        "choix": "fusion", "faits_gardes": len(old), "faits_ajoutes": len(extra), "conflits_ecartes": conflicts}


def weak_first_pass(best: dict, hits: list[dict]) -> float | None:
    """Abstention sur un premier contexte faible (meilleur score du reranker < RAG_WEAK_RERANK_SCORE, seuil fixe
    avant le graphe) : question probablement sans reponse, pas de relance. Renvoie le score, None sinon."""
    top = max((h["score"] for h in hits if "rrf_score" in h), default=None)
    return top if best["status"] == "abstain" and top is not None and top < RAG_WEAK_RERANK_SCORE else None


def keep_constraints(question: str, queries: list[str]) -> tuple[list[str], list[str]]:
    """Les nombres de la question (annees, periodes) restent dans la recherche : ajoutes a une requete qui les perd.
    La societe est garantie par le filtre de la recherche ; unite et perimetre par la generation, faite avec la
    question d'origine et controlee par le code."""
    need = sorted(qt.numbers_in(question))
    fixed, added = [], []
    for q in queries:
        miss = [n for n in need if n not in qt.numbers_in(q)]
        fixed.append(q + (" " + " ".join(miss) if miss else ""))
        added += miss
    return fixed, sorted(set(added))


# ---------- graphe ----------

def build(deps: Deps):
    from langgraph.graph import END, START, StateGraph

    def log(s: State, node: str, t0: float, **info) -> list[dict]:
        return s.get("trace", []) + [{"noeud": node, "ms": round((time.perf_counter() - t0) * 1000, 1), **info}]

    def spend(s: State, **kw) -> dict:
        b = dict(s["budget"])
        for k, v in kw.items():
            b[k] += v
        assert b["llm"] <= MAX_LLM_CALLS and b["reranks"] <= MAX_RERANKS and b["searches"] <= 1 + MAX_QUERIES, b
        return b

    def tok(s: State, inp: int, out: int) -> dict:
        return {"input": s["tokens"]["input"] + inp, "output": s["tokens"]["output"] + out}

    def analyser(s: State) -> State:
        t0 = time.perf_counter()
        comp = detect_companies(s["question"])
        cues = {} if comp else deps.cues(s["question"])
        return {"companies": comp, "cues": cues, "attempt": 0, "budget": {"llm": 0, "searches": 0, "reranks": 0},
                "tokens": {"input": 0, "output": 0},
                "trace": log(s, "analyser", t0, societes=comp, indices=cues)}

    def rechercher(s: State) -> State:
        t0 = time.perf_counter()
        r = deps.retrieve(s["question"], size=deps.k, companies=s["companies"])
        hits = [{**h, "provenance": ["passe 1"]} for h in r["hits"][:deps.k]]
        return {"first_hits": hits, "hits": hits, "budget": spend(s, searches=1, reranks=1),
                "trace": log(s, "rechercher", t0, extraits=len(hits))}

    def generer(s: State) -> State:
        t0 = time.perf_counter()
        assert s["budget"]["llm"] < MAX_LLM_CALLS
        if not s["hits"]:
            res = {"question": s["question"], "companies": s["companies"], "retrieved": [], "status": "abstain", "answer": "",
                   "claims": [], "rejected_claims": [], "verified_claims": [], "reason": "aucun extrait trouvé",
                   "model_status": None, "model_answer": "", "errors": [], "warnings": [], "timings_ms": {"llm": 0.0},
                   "tokens": {"input": 0, "output": 0}}
            budget = s["budget"]
        else:
            cached = (deps.seed or {}).get(s["question"]) if s["attempt"] == 0 else None
            if cached and [r["chunk_id"] for r in cached["retrieved"]] == [h["id"] for h in s["hits"]] \
                    and cached["status"] != "clarify":  # clarification : affirmations non conservees, on regenere
                res = {k: v for k, v in cached.items() if k not in RUN_FIELDS} | {
                    "verified_claims": cached["claims"], "from_cache": True}
                t0 -= cached["timings_ms"]["llm"] / 1000  # latence de l'appel d'origine
            else:
                res = rag.generate(s["question"], s["hits"], s["companies"], deps.llm, keep_verified=True)
            budget = spend(s, llm=1)
        attempt = s["attempt"] + 1
        if attempt == 1:
            best, info = res, {"choix": "premiere"}
        else:
            best, info = select_best(s["best"], res, {h["id"] for h in s["first_hits"]})
        return {"result": res, "best": best, "attempt": attempt, "budget": budget,
                "tokens": tok(s, res["tokens"]["input"], res["tokens"]["output"]),
                "trace": log(s, "generer", t0, passage=attempt, cache=bool(res.get("from_cache")), statut=res["status"],
                             statut_modele=res["model_status"],
                             verifiees=len(res["verified_claims"]), rejetees=len(res["rejected_claims"]),
                             statut_retenu=best["status"], **info)}

    def evaluer(s: State) -> State:
        """Suffisance sans juge LLM : statut, affirmations rejetees, budget. « answer » sans rejet ne garantit pas
        la completude (le generateur peut omettre un fait present dans les extraits)."""
        t0 = time.perf_counter()
        b = s["best"]
        if b["status"] == "clarify":
            d, why = "clarifier", "clarification demandee"
        elif b["status"] == "answer" and not b["rejected_claims"]:
            d, why = "fin", "answer sans affirmation rejetee (completude non garantie)"
        elif s["attempt"] == 1 and (top := weak_first_pass(b, s["hits"])) is not None:
            d, why = "fin", f"abstention, contexte faible (score {top:.2f}) : pas de relance"
        elif s["attempt"] < MAX_ATTEMPTS and s["budget"]["llm"] + 1 < MAX_LLM_CALLS:
            d, why = "rechercher", f"{b['status']}, {len(b['rejected_claims'])} affirmation(s) rejetee(s)"
        else:
            d, why = "fin", "budget atteint"
        return {"decision": d, "trace": log(s, "evaluer", t0, decision=d, motif=why)}

    def reformuler(s: State) -> State:
        """Un seul appel LLM : DEC si la question a plusieurs parties, QR sinon. Echec ou DEC sans 2 sous-questions :
        requete construite sans LLM (question + elements manquants nommes par le generateur)."""
        t0 = time.perf_counter()
        q = s["question"]
        tech = "DEC" if MULTI_PART.search(q) else "QR"
        out, err = None, None
        try:
            out = (deps.decompose if tech == "DEC" else deps.rewrite)(q, deps.llm)
        except Exception as e:  # appel compte meme en echec : pas de second appel
            err = f"{type(e).__name__}: {e}"[:200]
        budget = spend(s, llm=1)
        tokens = tok(s, out.get("input_tokens", 0), out.get("output_tokens", 0)) if out else s["tokens"]
        queries = (out or {}).get("kept", [])
        if tech == "DEC" and len(queries) < 2:
            queries = []
        if not queries:
            tech += " -> repli sans LLM"
            queries = [f"{q} {s['best'].get('reason') or ''}".strip()[:500]]
        queries, added = keep_constraints(q, queries[:MAX_QUERIES])
        return {"queries": queries, "budget": budget, "tokens": tokens,
                "trace": log(s, "reformuler", t0, technique=tech, requetes=queries, nombres_ajoutes=added, erreur=err)}

    def rechercher_plus(s: State) -> State:
        """Fusion : le contexte du premier passage reste candidat, ses extraits cites par une affirmation verifiee
        sont gardes d'office ; nouveaux candidats par RRF seule, puis un reranking unique avec la question d'origine."""
        t0 = time.perf_counter()
        first = {h["id"]: h for h in s["first_hits"]}
        lists = []
        for q in s["queries"]:
            r = deps.retrieve(q, size=RERANK_DEPTH, companies=s["companies"], use_rerank=False)
            lists.append([{**h, "provenance": [f"passe 2 : {q}"]} for h in r["hits"]])
        budget = spend(s, searches=len(lists))
        for lst in lists:  # provenance ajoutee aux extraits deja vus
            for h in lst:
                if h["id"] in first:
                    first[h["id"]] = {**first[h["id"]], "provenance": first[h["id"]]["provenance"] + h["provenance"]}
        new = [h for h in search.interleave(lists, len(first) + MAX_NEW) if h["id"] not in first][:MAX_NEW]
        cited = {src["chunk_id"] for c in s["best"].get("verified_claims", s["best"]["claims"]) for src in c["sources"]}
        pinned = [h for i, h in first.items() if i in cited]
        pool = [h for i, h in first.items() if i not in cited] + new
        if pool and budget["reranks"] < MAX_RERANKS:
            scores = deps.rerank_scores(s["question"], [deps.read(h) for h in pool])
            budget = {**budget, "reranks": budget["reranks"] + 1}
            pool = [{**h, "rrf_score": h.get("rrf_score", h["score"]), "score": sc}
                    for h, sc in sorted(zip(pool, scores), key=lambda p: p[1], reverse=True)]
        hits = (pinned + pool)[:max(deps.k, len(pinned))]
        return {"hits": hits, "budget": budget,
                "trace": log(s, "rechercher_plus", t0, nouveaux=len(new), gardes=len(pinned),
                             nouveaux_retenus=sum(h["id"] not in first for h in hits))}

    def clarifier(s: State) -> State:
        """Indices de la question et societes du contexte sont distincts : seule la question peut lever l'ambiguite.
        Reponse cadree si un indice de la question designe une seule societe ET que toutes les affirmations verifiees
        portent sur elle ; sinon demande de precision, qui cite les societes trouvees dans les extraits."""
        t0 = time.perf_counter()
        b = s["best"]
        verified = b.get("verified_claims", [])
        claim_cos = sorted({src["company"] for c in verified for src in c["sources"]})
        ctx_cos = sorted({h["company"] for h in s["hits"]})
        text = " ".join(c["statement"] for c in verified)
        if s["companies"]:  # la question cite une societe : jamais de clarification
            res = b | ({"status": "partial", "claims": verified, "answer": text} if verified else
                       {"status": "abstain", "claims": [], "answer": ""})
            res["reason"] = f"La question cite {', '.join(s['companies'])} : pas de clarification. " + (b["reason"] or "")
            d = "pas de clarification (societe citee)"
        elif len(s["cues"]) == 1 and claim_cos == list(s["cues"]):
            c = claim_cos[0]
            st = b["model_status"] if b["model_status"] in ("answer", "partial") else "partial"
            res = b | {"status": st, "claims": verified,
                       "answer": f"Réponse pour {c} (indice dans la question : « {s['cues'][c][0]} »). {text}",
                       "reason": f"Question sans société citée ; l'indice « {s['cues'][c][0]} » désigne {c}, "
                                 f"seule société des affirmations vérifiées. Précisez l'entreprise si besoin."}
            d = f"reponse cadree sur {c}"
        else:
            found = claim_cos or ctx_cos
            res = b | {"status": "clarify", "claims": [], "answer": "",
                       "reason": "La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : "
                                 f"{', '.join(found)}. De quelle entreprise parlez-vous ?"}
            d = "clarification"
        return {"best": res, "trace": log(s, "clarifier", t0, decision=d, indices=s["cues"], societes_affirmations=claim_cos,
                                          societes_contexte=ctx_cos)}

    def finaliser(s: State) -> State:
        return {"trace": log(s, "finaliser", time.perf_counter())}

    g = StateGraph(State)
    for name, fn in [("analyser", analyser), ("rechercher", rechercher), ("generer", generer), ("evaluer", evaluer),
                     ("reformuler", reformuler), ("rechercher_plus", rechercher_plus), ("clarifier", clarifier),
                     ("finaliser", finaliser)]:
        g.add_node(name, fn)
    g.add_edge(START, "analyser")
    g.add_edge("analyser", "rechercher")
    g.add_edge("rechercher", "generer")
    g.add_edge("generer", "evaluer")
    g.add_conditional_edges("evaluer", lambda s: s["decision"],
                            {"fin": "finaliser", "clarifier": "clarifier", "rechercher": "reformuler"})
    g.add_edge("reformuler", "rechercher_plus")
    g.add_edge("rechercher_plus", "generer")
    g.add_edge("clarifier", "finaliser")
    g.add_edge("finaliser", END)
    return g.compile()


RECURSION_LIMIT = 12  # 10 noeuds au plus sur le chemin le plus long


def answer(question: str, llm=None, deps: Deps | None = None) -> dict:
    """Meme sortie que src.rag.answer, plus "adaptive" (budget, passages) et "trace" (decisions par noeud)."""
    from .llm import get_llm

    deps = deps or Deps()
    deps.llm = llm or deps.llm or get_llm()
    t0 = time.perf_counter()
    s = build(deps).invoke({"question": question}, {"recursion_limit": RECURSION_LIMIT})
    total = (time.perf_counter() - t0) * 1000
    out = {k: v for k, v in s["best"].items() if k not in ("verified_claims", "from_cache")}
    ms = lambda names: round(sum(t["ms"] for t in s["trace"] if t["noeud"] in names), 1)
    out["timings_ms"] = {"retrieval": ms({"rechercher", "rechercher_plus"}), "llm": ms({"generer", "reformuler"}),
                         "total": round(total, 1)}
    out["tokens"] = s["tokens"]
    out["adaptive"] = {"passages": s["attempt"], "budget": s["budget"], "requetes": s.get("queries", []),
                       "provenance": {h["id"]: h["provenance"] for h in s["hits"]}}
    out["trace"] = s["trace"]
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("question")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    r = answer(args.question)
    print(json.dumps(r, ensure_ascii=False, indent=1) if args.json else rag.show(r) + "\n\n" +
          "\n".join(f"- {t['noeud']} ({t['ms']} ms) : " + ", ".join(f"{k}={v}" for k, v in t.items() if k not in ("noeud", "ms"))
                    for t in r["trace"]))


if __name__ == "__main__":
    main()
