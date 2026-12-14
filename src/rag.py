"""RAG standard : recherche finale -> LLM (sortie structuree) -> controle des citations.

    from src.rag import answer
    r = answer("Quel est le chiffre d'affaires de Safran en 2025 ?")
    r["status"]   # "answer" | "partial" | "abstain" | "clarify"

Etapes :
1. retrieve() (BM25 + BGE-M3 -> RRF -> reranker, filtre par societe) : top RAG_TOP_K chunks,
   etiquetes [S1]..[Sk] avec societe, document, pages et identifiant ;
2. le LLM renvoie un objet structure : statut, reponse, affirmations avec leurs sources ;
   une affirmation est soit extraite (chiffres recopies), soit calculee (calcul explicite) ;
3. controles dans le code, independants du score du reranker :
   - une source doit etre une etiquette transmise, sinon elle est ignoree (erreur signalee) ;
   - affirmation extraite : chacun de ses nombres doit figurer dans un de ses extraits cites ;
   - affirmation calculee : les operandes doivent figurer dans les extraits cites et le
     resultat annonce doit correspondre au calcul refait par le code ;
   - une affirmation qui echoue n'est pas presentee : elle passe dans `rejected_claims` ;
   - le champ answer ne doit contenir aucun nombre absent des affirmations retenues
     (ou de la question), sinon il est reconstruit a partir de ces affirmations ;
   - des affirmations rejetees, ou un modele qui signale un manque : statut "partial" ;
   - aucune affirmation retenue : abstention ;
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

from . import numeric
from .config import CONTEXTS_PATH, NUMERIC_CHECK, RAG_ADAPTIVE, RAG_MAX_OUTPUT_TOKENS, RAG_PROMPT, RAG_TOP_K, RAG_WEAK_RERANK_SCORE, REPORTS

DOCUMENTS = {r["company"]: r["file"] for r in REPORTS}

SYSTEM = """Tu es un analyste financier. Tu réponds en français, uniquement à partir des extraits fournis, \
tirés des documents annuels 2025 de BNP Paribas, TotalEnergies, Schneider Electric, LVMH et Safran.

Règles :
1. N'utilise aucune connaissance extérieure aux extraits. Si les extraits ne permettent pas de répondre \
(information absente, autre période, autre entreprise), mets status = "abstain" et explique dans reason ce qui manque.
2. Si la question ne précise pas l'entreprise alors que la réponse en dépend, mets status = "clarify" et écris \
dans reason la question à poser à l'utilisateur. Ne choisis jamais une entreprise à sa place.
3. Si les extraits répondent entièrement, mets status = "answer". S'ils ne répondent qu'à une partie de la question \
(une entreprise d'une comparaison, un des chiffres demandés…), mets status = "partial" : réponds à ce qui est prouvé \
et écris dans reason ce qui manque. Ne t'abstiens pas si une partie est prouvée.
4. answer : réponse courte et directe, qui ne contient que des informations présentes dans claims. claims : chaque \
information importante (chiffre, date, fait), une par élément, avec dans sources les étiquettes des extraits qui la \
prouvent (ex. "S3").
5. Recopie les chiffres exactement comme dans les extraits, avec leur unité et leur période (kind = "extracted", \
calculation = ""). Pas de conversion d'unité. Si la question demande un écart, une somme, un ratio ou une évolution \
absents des extraits, tu peux calculer : kind = "computed", calculation = l'opération avec les chiffres des extraits \
écrits sans espace et le résultat, par exemple "12858-12226=632" ; cite les extraits de chaque chiffre utilisé.
6. Comparaison entre entreprises : traite chaque entreprise demandée ; si l'information manque pour l'une, dis-le.
7. Ne cite que des étiquettes présentes dans les extraits."""

# Option experimentale « contexte enrichi », desactivee par defaut (with_context=False) : le contexte explicatif
# (Contextual Retrieval, data/contexts.jsonl) est transmis au generateur pour situer l'extrait ; les controles du
# code ne lisent que le contenu original. Essai A/B sur 40 questions : prometteur, non concluant (results/rag_eval/ctx_ab).
CONTEXT_RULES = """8. Chaque extrait a trois parties : les métadonnées, un contexte explicatif généré automatiquement, puis le contenu original du document.
- Utilise le contexte explicatif pour situer et interpréter le contenu original (section, tableau, indicateur, entité, période).
- Fonde toutes les affirmations factuelles et toutes les citations exclusivement sur le contenu original : chaque chiffre ou fait de claims doit figurer dans le contenu original des extraits cités.
- Le contexte explicatif n'est jamais une preuve à lui seul : une information qui ne figure que dans le contexte explicatif ne doit pas être affirmée.
- En cas de contradiction entre le contexte explicatif et le contenu original, suis le contenu original."""


# Prompt v2, par defaut depuis la baseline v4 (RAG_PROMPT=v1 : baseline v3) : vise les omissions et abstentions a tort observees
# sur full_v3 et gen_tables (faits presents dans les extraits mais absents de la reponse). Le controle du code est
# inchange ; avec v2, utiliser NUMERIC_CHECK=v2 (les conversions d'unite sont alors verifiables).
SYSTEM_V2 = SYSTEM.replace(
    "Pas de conversion d'unité.",
    "Une conversion d'unité (millions en euros, fraction en pourcentage) est un calcul : kind = \"computed\", "
    "avec l'opération écrite dans calculation.") + """
8. Avant de répondre, découpe la question en ses parties (chaque entité, indicateur, période, explication demandée). \
Pour chaque partie, relis tous les extraits, y compris les tableaux, et mets dans claims tout ce qui y répond. \
Une question qui demande une liste ou une décomposition attend tous les éléments présents dans les extraits.
9. Tableaux : une ligne « intitulé : colonne = valeur » ou une cellule de tableau est une preuve au même titre qu'une phrase ; \
l'en-tête de colonne donne la période ou l'entité. Un chiffre lu dans un tableau suffit, même sans phrase qui le commente.
10. Une explication (« pourquoi », « comment expliquer ») se construit à partir des facteurs cités dans les extraits, \
même s'ils ne sont pas présentés comme une explication complète : réponds avec ces facteurs (status = "partial" si \
d'autres manquent) plutôt que de t'abstenir.
11. status = "abstain" seulement si aucune partie de la question n'est couverte. Dans reason, nomme précisément \
chaque élément manquant."""


def system_prompt(with_context: bool = False, version: str | None = None) -> str:
    base = SYSTEM_V2 if (version or RAG_PROMPT) == "v2" else SYSTEM
    return base + ("\n" + CONTEXT_RULES if with_context else "")


def load_contexts(ids: set[str], path=CONTEXTS_PATH) -> dict[str, str]:
    """Contexte explicatif de chaque chunk demande (fichier local, non versionne)."""
    out = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            d = json.loads(line)
            if d["id"] in ids:
                out[d["id"]] = d.get("context") or ""
    return out


class Claim(BaseModel):
    statement: str
    sources: list[str]
    kind: Literal["extracted", "computed"] = "extracted"
    calculation: str = ""


class RAGOutput(BaseModel):
    status: Literal["answer", "partial", "abstain", "clarify"]
    answer: str
    claims: list[Claim]
    reason: str


def label(i: int) -> str:
    return f"S{i}"


def build_prompt(question: str, hits: list[dict], companies: list[str], with_context: bool = False) -> str:
    blocks = []
    for i, h in enumerate(hits, 1):
        pages = ", ".join(map(str, h.get("pages") or [h["page"]]))
        meta = (f"Entreprise : {h['company']} | Document : {DOCUMENTS.get(h['company'], '?')} | "
                f"Pages : {pages} | Chunk : {h['id']}")
        if with_context:
            blocks.append(f"[{label(i)}]\nMétadonnées : {meta}\n"
                          f"Contexte explicatif (généré automatiquement, pas une preuve) : {h.get('context') or '(aucun)'}\n"
                          f"Contenu original du document :\n{h['chunk']}")
        else:
            blocks.append(f"[{label(i)}] {meta}\n{h['chunk']}")
    detected = ", ".join(companies) if companies else "aucune"
    return f"Question : {question}\nEntreprises citées dans la question : {detected}\n\nExtraits :\n\n" + "\n\n".join(blocks)


# ---------- controles ----------

_SPACE_IN_NUMBER = re.compile(r"(?<=\d)[\s  ](?=\d{3}\b)")


_MONTHS = "janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|septembre|octobre|novembre|décembre|decembre"
_DAY_OF_MONTH = re.compile(rf"\b\d{{1,2}}(?:er)?\s+(?={_MONTHS})", re.I)


def _numbers_v1(text: str) -> set[str]:
    """Nombres d'un texte, normalises : '7 177' -> '7177', '0,85' -> '0.85'.
    Le jour d'une date ('31 décembre') est ignore : c'est un repere, pas un chiffre a prouver."""
    t = _SPACE_IN_NUMBER.sub("", _DAY_OF_MONTH.sub("", text))
    return {n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", t)}


def numbers(text: str) -> set[str]:
    """Nombres d'un texte selon NUMERIC_CHECK (v1 : reference ; v2 : src/numeric.py)."""
    return numeric.numbers(text) if NUMERIC_CHECK == "v2" else _numbers_v1(text)


def evaluate(expression: str) -> float:
    """Calcule + - * / et parentheses, rien d'autre (pas d'eval)."""
    import ast
    import operator

    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}

    def ev(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            return ops[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand)
        raise ValueError("operation non autorisee")

    return ev(ast.parse(expression, mode="eval").body)


def check_calculation(calculation: str, cited: set[str], allowed: set[str], version: str = "v1") -> tuple[str | None, str | None]:
    """Calcul 'a-b=c' : operandes dans les extraits (ou la question), resultat refait par le code.
    Renvoie (resultat normalise, None) si valide, sinon (None, motif).
    version v2 : blancs multiples dans les nombres, operandes compares sous forme canonique (src/numeric.py)."""
    space = numeric._SPACE_IN_NUMBER if version == "v2" else _SPACE_IN_NUMBER
    t = space.sub("", calculation).replace(",", ".").replace("%", "").replace("×", "*").replace("÷", "/")
    if t.count("=") != 1:
        return None, "calcul sans '=' unique"
    left, right = t.split("=")
    result = re.findall(r"-?\d+(?:\.\d+)?", right)
    if len(result) != 1:
        return None, "resultat du calcul illisible"
    operands = set(re.findall(r"\d+(?:\.\d+)?", left))
    if version == "v2":
        operands = {numeric.canon(float(x)) for x in operands}
    missing = sorted(operands - cited - allowed)
    if missing:
        return None, f"operande(s) {missing} absent(s) des extraits cites"
    try:
        value = evaluate(left)
    except (ValueError, SyntaxError, ZeroDivisionError):
        return None, "calcul non evaluable"
    r = float(result[0])
    if abs(value - r) > max(0.01 * abs(r), 0.051):  # tolerance d'arrondi
        return None, f"resultat faux : {value:.4g} et non {r:g}"
    return result[0].lstrip("-"), None


def check(out: RAGOutput, hits: list[dict], companies: list[str], question: str = "", version: str | None = None,
          keep_verified: bool = False) -> dict:
    """Valide la sortie du LLM contre les extraits transmis et fixe le statut final.
    version : normalisation numerique, "v1" (reference) ou "v2" (src/numeric.py) ; par defaut NUMERIC_CHECK.
    keep_verified : ajoute "verified_claims", les affirmations verifiees meme si le statut final les retire
    (clarification, abstention) ; utilise par le graphe adaptatif, absent de la sortie par defaut."""
    version = version or NUMERIC_CHECK
    numbers = numeric.numbers if version == "v2" else _numbers_v1
    by_label = {label(i): h for i, h in enumerate(hits, 1)}
    allowed = numbers(question)  # les nombres de la question (annee...) ne sont pas des faits nouveaux
    errors, warnings, claims, rejected = [], [], [], []
    for c in out.claims:
        valid = [s for s in dict.fromkeys(x.strip().strip("[]") for x in c.sources) if s in by_label]
        bad = [s for s in c.sources if s.strip().strip("[]") not in by_label]
        if bad:
            errors.append(f"source inconnue {bad} pour : {c.statement[:80]}")
        cited = set().union(*(numbers(by_label[s]["chunk"]) for s in valid)) if valid else set()
        if version == "v2" and any(numeric.has_scale(by_label[s]["chunk"]) for s in valid):
            cited = cited | numeric.scaled(cited)  # meme montant a une autre echelle (millions, milliards...)
        why, ok_numbers = None, cited | allowed
        if not valid:
            why = "aucune source valide"
        elif c.kind == "computed":
            result, why = check_calculation(c.calculation, cited, allowed, version)
            if result:
                ok_numbers = ok_numbers | {result} | numbers(c.calculation)
                if version == "v2":  # resultat canonique et fraction calculee ecrite en pourcentage
                    ok_numbers = ok_numbers | {numeric.canon(float(result)), numeric.percent(result)}
        if not why:
            missing = sorted(numbers(c.statement) - ok_numbers)
            if missing:
                why = f"nombre(s) {missing} absent(s) des extraits cites"
        item = {"statement": c.statement, "kind": c.kind, "calculation": c.calculation, "sources": [
            {"label": s, "chunk_id": by_label[s]["id"], "company": by_label[s]["company"],
             "document": DOCUMENTS.get(by_label[s]["company"], "?"), "pages": by_label[s].get("pages") or [by_label[s]["page"]]}
            for s in valid]}
        if why:
            rejected.append(item | {"rejected_because": why})
            warnings.append(f"affirmation rejetee ({why}) : {c.statement[:80]}")
        else:
            claims.append(item | {"_numbers": ok_numbers & (numbers(c.statement) | numbers(c.calculation))})

    status, reason, text = out.status, out.reason, out.answer
    if status in ("answer", "partial"):
        if not claims:
            status, reason = "abstain", "aucune affirmation vérifiée dans les extraits cités : réponse non retenue"
        else:
            if rejected:
                status = "partial"
                reason = (reason + " " if reason and out.status == "partial" else "") + \
                    f"{len(rejected)} affirmation(s) non vérifiée(s) retirée(s)."
            said = set().union(*(c["_numbers"] for c in claims)) | allowed
            extra = sorted(numbers(text) - said)
            if extra or rejected:  # le texte libre ne doit rien affirmer de plus que les affirmations retenues
                if extra:
                    warnings.append(f"réponse reconstruite : nombre(s) {extra} hors des affirmations vérifiées")
                text = " ".join(c["statement"] for c in claims)
    for c in claims:
        c.pop("_numbers")
    cited_companies = {s["company"] for c in claims for s in c["sources"]}
    if status in ("answer", "partial") and not companies and len(cited_companies) == 1 and len({h["company"] for h in hits}) > 1:
        status = "clarify"
        reason = (f"La question ne précise pas l'entreprise ; la réponse ne porterait que sur {next(iter(cited_companies))}. "
                  f"De quelle entreprise parlez-vous ?")
    top = max((h["score"] for h in hits if "rrf_score" in h), default=None)
    if status in ("answer", "partial") and top is not None and top < RAG_WEAK_RERANK_SCORE:
        warnings.append(f"preuves faibles : meilleur score du reranker {top:.2f}")
    keep = status in ("answer", "partial")
    res = {"status": status, "answer": text if keep else "", "claims": claims if keep else [],
           "rejected_claims": rejected, "reason": reason, "model_status": out.status, "model_answer": out.answer,
           "errors": errors, "warnings": warnings}
    return res | ({"verified_claims": claims} if keep_verified else {})


# ---------- pipeline ----------

def answer(question: str, k: int = RAG_TOP_K, llm=None, retrieve_fn=None, with_context: bool = False,
           **retrieve_kw) -> dict:
    """with_context : chaque extrait est transmis avec son contexte explicatif (config B de l'essai A/B)."""
    from .llm import get_llm
    from .search import retrieve

    llm = llm or get_llm()
    t0 = time.perf_counter()
    r = (retrieve_fn or retrieve)(question, size=k, **retrieve_kw)
    t_ret = (time.perf_counter() - t0) * 1000
    hits = r["hits"][:k]
    if not hits:
        return {"question": question, "companies": r["companies"], "retrieved": []} | {
            "status": "abstain", "answer": "", "claims": [], "rejected_claims": [], "reason": "aucun extrait trouvé", "errors": [],
            "warnings": [], "timings_ms": {"retrieval": t_ret, "llm": 0.0}, "tokens": {"input": 0, "output": 0}}
    res = generate(question, hits, r["companies"], llm, with_context)
    res["timings_ms"] = {"retrieval": t_ret, "llm": res["timings_ms"]["llm"], **r.get("timings_ms", {})}
    return res


def retrieved_of(hits: list[dict]) -> list[dict]:
    return [{"label": label(i), "chunk_id": h["id"], "company": h["company"], "pages": h.get("pages") or [h["page"]],
             "score": round(float(h["score"]), 4)} for i, h in enumerate(hits, 1)]


def generate(question: str, hits: list[dict], companies: list[str], llm, with_context: bool = False,
             keep_verified: bool = False) -> dict:
    """Generation seule, sur des extraits deja choisis : un appel LLM puis le controle du code (check).
    Meme sortie que answer, sans le temps de retrieval ; keep_verified : voir check."""
    if with_context and any("context" not in h for h in hits):
        ctx = load_contexts({h["id"] for h in hits})
        hits = [h if "context" in h else {**h, "context": ctx.get(h["id"], "")} for h in hits]
    resp = llm.generate(build_prompt(question, hits, companies, with_context), system=system_prompt(with_context),
                        max_tokens=RAG_MAX_OUTPUT_TOKENS, schema=RAGOutput, tag="rag")
    res = check(resp.parsed, hits, companies, question, keep_verified=keep_verified)
    return {"question": question, "companies": companies, "retrieved": retrieved_of(hits)} | res | {
        "timings_ms": {"llm": resp.latency_ms}, "tokens": {"input": resp.input_tokens, "output": resp.output_tokens},
        "model": f"{resp.provider}/{resp.model}"}


def show(r: dict) -> str:
    L = [f"Statut : {r['status']}" + (f" (modèle : {r['model_status']})" if r.get("model_status") not in (None, r["status"]) else "")]
    if r["answer"]:
        L.append(f"Réponse : {r['answer']}")
    for c in r["claims"]:
        src = "; ".join(f"{s['label']} {s['company']}, {s['document']}, p. {','.join(map(str, s['pages']))}, {s['chunk_id']}"
                        for s in c["sources"])
        calc = f"  (calcul vérifié : {c['calculation']})" if c["kind"] == "computed" else ""
        L.append(f"  - {c['statement']}  [{src}]{calc}")
    for c in r.get("rejected_claims", []):
        L.append(f"  x non retenue ({c['rejected_because']}) : {c['statement']}")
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
    ap.add_argument("--with-context", action="store_true", help="transmet le contexte explicatif de chaque extrait")
    ap.add_argument("--adaptive", action="store_true", default=RAG_ADAPTIVE, help="RAG adaptatif (src/graph.py)")
    args = ap.parse_args()
    if args.adaptive:
        from .graph import answer as adaptive_answer

        r = adaptive_answer(args.question)
    else:
        r = answer(args.question, k=args.k, with_context=args.with_context)
    print(json.dumps(r, ensure_ascii=False, indent=1) if args.json else show(r))


if __name__ == "__main__":
    main()
