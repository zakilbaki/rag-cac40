"""RAG standard : recherche finale -> LLM (sortie structuree) -> controle des citations.

    from src.rag import answer
    r = answer("Quel est le chiffre d'affaires de Safran en 2025 ?")
    r["status"]   # "answer" | "abstain" | "clarify"

Etapes :
1. retrieve() (BM25 + BGE-M3 -> RRF -> reranker, filtre par societe) : top RAG_TOP_K chunks,
   etiquetes [S1]..[Sk] avec societe, document, pages et identifiant ;
2. le LLM renvoie un objet structure : statut, reponse, affirmations avec leurs sources ;
3. controles dans le code, independants du score du reranker :
   - une source doit etre une etiquette transmise, sinon elle est retiree (erreur signalee) ;
   - chaque nombre d'une affirmation doit figurer dans un de ses extraits cites ;
   - une reponse sans aucune affirmation correctement sourcee devient une abstention ;
   - aucune societe dans la question, mais une reponse sur une seule societe alors que les
     extraits en melangent plusieurs : la reponse devient une demande de clarification ;
   - score du reranker faible : simple avertissement.

    python -m src.rag "Quel est le résultat net de LVMH en 2025 ?"
"""

from __future__ import annotations

import argparse
import json
import re
import time
from typing import Literal

from pydantic import BaseModel

from .config import RAG_MAX_OUTPUT_TOKENS, RAG_TOP_K, RAG_WEAK_RERANK_SCORE, REPORTS

DOCUMENTS = {r["company"]: r["file"] for r in REPORTS}

SYSTEM = """Tu es un analyste financier. Tu réponds en français, uniquement à partir des extraits fournis, \
tirés des documents annuels 2025 de BNP Paribas, TotalEnergies, Schneider Electric, LVMH et Safran.

Règles :
1. N'utilise aucune connaissance extérieure aux extraits. Si les extraits ne permettent pas de répondre \
(information absente, autre période, autre entreprise), mets status = "abstain" et explique dans reason ce qui manque.
2. Si la question ne précise pas l'entreprise alors que la réponse en dépend, mets status = "clarify" et écris \
dans reason la question à poser à l'utilisateur. Ne choisis jamais une entreprise à sa place.
3. Sinon, mets status = "answer". answer : réponse courte et directe. claims : chaque information importante \
(chiffre, date, fait), une par élément, avec dans sources les étiquettes des extraits qui la prouvent (ex. "S3").
4. Recopie les chiffres exactement comme dans les extraits, avec leur unité et leur période. Pas de calcul ni de \
conversion non demandés ; si tu calcules un écart, cite les extraits de chaque chiffre utilisé.
5. Comparaison entre entreprises : traite chaque entreprise demandée ; si l'information manque pour l'une, dis-le.
6. Ne cite que des étiquettes présentes dans les extraits. Réponse partielle : réponds à ce qui est prouvé et \
indique dans reason ce qui manque."""


class Claim(BaseModel):
    statement: str
    sources: list[str]


class RAGOutput(BaseModel):
    status: Literal["answer", "abstain", "clarify"]
    answer: str
    claims: list[Claim]
    reason: str


def label(i: int) -> str:
    return f"S{i}"


def build_prompt(question: str, hits: list[dict], companies: list[str]) -> str:
    blocks = []
    for i, h in enumerate(hits, 1):
        pages = ", ".join(map(str, h.get("pages") or [h["page"]]))
        blocks.append(f"[{label(i)}] Entreprise : {h['company']} | Document : {DOCUMENTS.get(h['company'], '?')} | "
                      f"Pages : {pages} | Chunk : {h['id']}\n{h['chunk']}")
    detected = ", ".join(companies) if companies else "aucune"
    return f"Question : {question}\nEntreprises citées dans la question : {detected}\n\nExtraits :\n\n" + "\n\n".join(blocks)


# ---------- controles ----------

_SPACE_IN_NUMBER = re.compile(r"(?<=\d)[\s  ](?=\d{3}\b)")


def numbers(text: str) -> set[str]:
    """Nombres d'un texte, normalises : '7 177' -> '7177', '0,85' -> '0.85'."""
    t = _SPACE_IN_NUMBER.sub("", text)
    return {n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", t)}


def check(out: RAGOutput, hits: list[dict], companies: list[str]) -> dict:
    """Valide la sortie du LLM contre les extraits transmis et fixe le statut final."""
    by_label = {label(i): h for i, h in enumerate(hits, 1)}
    errors, warnings, claims = [], [], []
    for c in out.claims:
        valid = [s for s in dict.fromkeys(x.strip().strip("[]") for x in c.sources) if s in by_label]
        bad = [s for s in c.sources if s.strip().strip("[]") not in by_label]
        if bad:
            errors.append(f"source inconnue {bad} pour : {c.statement[:80]}")
        if not valid:
            errors.append(f"affirmation sans source valide, retiree : {c.statement[:80]}")
            continue
        cited = set().union(*(numbers(by_label[s]["chunk"]) for s in valid))
        missing = sorted(numbers(c.statement) - cited)
        if missing:
            warnings.append(f"nombre(s) {missing} absent(s) des extraits cites : {c.statement[:80]}")
        claims.append({"statement": c.statement, "numbers_verified": not missing, "sources": [
            {"label": s, "chunk_id": by_label[s]["id"], "company": by_label[s]["company"],
             "document": DOCUMENTS.get(by_label[s]["company"], "?"), "pages": by_label[s].get("pages") or [by_label[s]["page"]]}
            for s in valid]})

    status, reason = out.status, out.reason
    if status == "answer" and not claims:
        status, reason = "abstain", "réponse du modèle sans aucune citation valide : non retenue"
    cited_companies = {s["company"] for c in claims for s in c["sources"]}
    if status == "answer" and not companies and len(cited_companies) == 1 and len({h["company"] for h in hits}) > 1:
        status = "clarify"
        reason = (f"La question ne précise pas l'entreprise ; la réponse ne porterait que sur {next(iter(cited_companies))}. "
                  f"De quelle entreprise parlez-vous ?")
    top = max((h["score"] for h in hits if "rrf_score" in h), default=None)
    if status == "answer" and top is not None and top < RAG_WEAK_RERANK_SCORE:
        warnings.append(f"preuves faibles : meilleur score du reranker {top:.2f}")
    return {"status": status, "answer": out.answer if status == "answer" else "", "claims": claims if status == "answer" else [],
            "reason": reason, "model_status": out.status, "errors": errors, "warnings": warnings}


# ---------- pipeline ----------

def answer(question: str, k: int = RAG_TOP_K, llm=None, retrieve_fn=None, **retrieve_kw) -> dict:
    from .llm import get_llm
    from .search import retrieve

    llm = llm or get_llm()
    t0 = time.perf_counter()
    r = (retrieve_fn or retrieve)(question, size=k, **retrieve_kw)
    t_ret = (time.perf_counter() - t0) * 1000
    hits = r["hits"][:k]
    retrieved = [{"label": label(i), "chunk_id": h["id"], "company": h["company"], "pages": h.get("pages") or [h["page"]],
                  "score": round(float(h["score"]), 4)} for i, h in enumerate(hits, 1)]
    base = {"question": question, "companies": r["companies"], "retrieved": retrieved}
    if not hits:
        return base | {"status": "abstain", "answer": "", "claims": [], "reason": "aucun extrait trouvé", "errors": [],
                       "warnings": [], "timings_ms": {"retrieval": t_ret, "llm": 0.0}, "tokens": {"input": 0, "output": 0}}
    resp = llm.generate(build_prompt(question, hits, r["companies"]), system=SYSTEM, max_tokens=RAG_MAX_OUTPUT_TOKENS,
                        schema=RAGOutput, tag="rag")
    res = check(resp.parsed, hits, r["companies"])
    return base | res | {"timings_ms": {"retrieval": t_ret, "llm": resp.latency_ms, **r.get("timings_ms", {})},
                         "tokens": {"input": resp.input_tokens, "output": resp.output_tokens},
                         "model": f"{resp.provider}/{resp.model}"}


def show(r: dict) -> str:
    L = [f"Statut : {r['status']}" + (f" (modèle : {r['model_status']})" if r.get("model_status") not in (None, r["status"]) else "")]
    if r["answer"]:
        L.append(f"Réponse : {r['answer']}")
    for c in r["claims"]:
        src = "; ".join(f"{s['label']} {s['company']}, {s['document']}, p. {','.join(map(str, s['pages']))}, {s['chunk_id']}"
                        for s in c["sources"])
        L.append(f"  - {c['statement']}  [{src}]" + ("" if c["numbers_verified"] else "  (chiffre non retrouvé)"))
    if r["reason"]:
        L.append(f"Motif : {r['reason']}")
    L += [f"Erreur : {e}" for e in r["errors"]] + [f"Avertissement : {w}" for w in r["warnings"]]
    t = r["timings_ms"]
    L.append(f"Latence : recherche {t['retrieval']:.0f} ms, LLM {t['llm']:.0f} ms | tokens : {r['tokens']['input']} entrée, "
             f"{r['tokens']['output']} sortie")
    return "\n".join(L)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("question")
    ap.add_argument("--k", type=int, default=RAG_TOP_K, help="chunks transmis au LLM")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    r = answer(args.question, k=args.k)
    print(json.dumps(r, ensure_ascii=False, indent=1) if args.json else show(r))


if __name__ == "__main__":
    main()
