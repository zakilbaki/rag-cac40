"""Experimental baseline A. Frozen routing from 8cef2bb.

Contexte conversationnel (docs/context_engineering.md) : transforme un message de suite en question autonome
avant le RAG. Le generateur ne recoit que cette question et les extraits recuperes ; l'historique ne lui est
jamais transmis. Les baselines v4 et v5 ne sont pas modifiees.

    conv = new_conversation()
    res = resolve(conv, "Et pour LVMH ?", llm=None)      # route, question autonome, changements
    out = rag_answer(res["question"])                    # sauf route "clarification"
    record(conv, "Et pour LVMH ?", res, out)             # l'etat n'avance qu'apres une reponse

Routes, dans l'ordre :
- autonome : premier tour, ou message complet qui nomme sa societe : question = message ;
- regles : changement de societe, de periode ou d'indicateur, reponse a une precision, societe reprise (D1) ;
- llm : reference que les regles ne savent pas resoudre ; un appel au client secondaire, garde-fous du code ;
- repli : appel impossible ou refuse par les garde-fous ; enrichissement signale avec une seule societe active ;
- clarification : referent ambigu ; aucune societe n'est choisie a la place de l'utilisateur, pas d'appel au RAG.

Historique : brut dans la session (limites de stockage). Ce que la reformulation en lit depend de la strategie
choisie a la creation de la conversation (CONTEXT_HISTORY_STRATEGY), interchangeable pour les comparer :
- sliding_window : les derniers tours qui tiennent dans le budget ; les plus anciens sortent de la vue ;
- rolling_summary : resume progressif des tours anciens quand la vue depasse le budget (derniers tours intacts) ;
- window_state : fenetre glissante + etat structure mis a jour par le LLM a chaque tour.
Budget (CONTEXT_HISTORY_TOKENS) et taille du resume ou de l'etat (CONTEXT_SUMMARY_TOKENS) sont des parametres.
Les questions resolues par les regles ne lisent pas l'historique : elles ne declenchent ni reformulation ni
compression (l'etat structure de window_state, lui, est mis a jour a chaque tour).
"""

from __future__ import annotations

import json
import re
import time
import unicodedata
from typing import Callable

from pydantic import BaseModel, Field

from src.companies import ALIASES, detect_companies, normalize
from src.config import (CONTEXT_HISTORY_STRATEGY, CONTEXT_HISTORY_TOKENS, CONTEXT_KEEP_RECENT, CONTEXT_RAW_MAX_CHARS,
                     CONTEXT_RAW_MAX_TURNS, CONTEXT_SUMMARY_TOKENS, REPORTS)
from src.query_transform import numbers_in

REWRITE_VERSION = "ctx-rewrite-v1"
COMPACT_VERSION = "ctx-compact-v1"
STATE_VERSION = "ctx-state-v1"
STRATEGIES = ("sliding_window", "rolling_summary", "window_state")
TASKS = ("rewrite", "compaction", "state")
COMPANIES = [r["company"] for r in REPORTS]
ANSWER_MAX_CHARS = 4000            # reponse brute stockee par tour
VIEW_ANSWER_CHARS = (1200, 400, 0)  # reponse montree a la reformulation, reduite si le budget l'exige
YEAR = re.compile(r"\b(?:19|20)\d\d\b")


def estimate_tokens(text: str) -> int:
    """Estimation sans tokenizer : 4 caracteres par token."""
    return len(text) // 4 + 1


def mask_numbers(text: str) -> str:
    """Les chiffres des reponses ne sont jamais montres au LLM : une reponse n'est pas une preuve."""
    return re.sub(r"\d+(?:[.,   ]\d+)*", "[nombre]", text)


# ---------- lexique et extraction ----------

# canonique -> (famille, variantes normalisees). Construit a partir des questions de developpement.
INDICATORS: dict[str, tuple[str, list[str]]] = {
    "chiffre d'affaires": ("activité", ["chiffre d affaires", "chiffres d affaires"]),
    "ventes": ("activité", ["ventes"]),
    "produit net bancaire": ("activité", ["produit net bancaire", "pnb"]),
    "croissance organique": ("activité", ["croissance organique"]),
    "carnet de commandes": ("activité", ["carnet de commandes"]),
    "part de marché": ("activité", ["part de marche", "parts de marche"]),
    "marge opérationnelle": ("rentabilité", ["marge operationnelle"]),
    "résultat opérationnel courant": ("rentabilité", ["resultat operationnel courant", "resultats operationnels courants"]),
    "résultat opérationnel net ajusté": ("rentabilité", ["resultat operationnel net ajuste"]),
    "résultat net part du Groupe": ("rentabilité", ["resultat net part du groupe", "resultat net consolide part du groupe"]),
    "résultat net ajusté": ("rentabilité", ["resultat net ajuste"]),
    "résultat net": ("rentabilité", ["resultat net", "resultat net consolide"]),
    "résultat brut d'exploitation": ("rentabilité", ["resultat brut d exploitation"]),
    "résultat avant impôt": ("rentabilité", ["resultat avant impot"]),
    "EBITDA": ("rentabilité", ["ebitda"]),
    "EBITA": ("rentabilité", ["ebita ajuste", "ebita"]),
    "marge d'intérêts": ("rentabilité", ["marge d interets"]),
    "coefficient d'exploitation": ("rentabilité", ["coefficient d exploitation"]),
    "rentabilité des fonds propres": ("rentabilité", ["rentabilite des fonds propres", "rote"]),
    "point mort": ("rentabilité", ["point mort cash organique", "point mort"]),
    "dette financière nette": ("bilan", ["dette financiere nette", "dette nette", "endettement net"]),
    "capitaux propres": ("bilan", ["capitaux propres"]),
    "trésorerie": ("bilan", ["tresorerie", "flux de tresorerie"]),
    "cash-flow libre": ("bilan", ["cash flow libre", "free cash flow", "cash flow disponible"]),
    "besoin en fonds de roulement": ("bilan", ["besoin en fonds de roulement", "bfr"]),
    "lignes de crédit": ("bilan", ["lignes de credit"]),
    "ratio de levier": ("solvabilité", ["ratio de levier"]),
    "ratio CET1": ("solvabilité", ["ratio cet1", "cet1"]),
    "ratio MREL": ("solvabilité", ["ratio mrel", "mrel"]),
    "coût du risque": ("solvabilité", ["cout du risque"]),
    "charges financières": ("bilan", ["charges financieres", "charges financiers", "produits et charges financiers"]),
    "charge d'impôt": ("fiscalité", ["charge d impot", "impot sur le resultat"]),
    "dividende": ("actionnaires", ["dividende par action", "solde du dividende", "dividendes", "dividende"]),
    "taux de distribution": ("actionnaires", ["taux de distribution"]),
    "rachat d'actions": ("actionnaires", ["rachat d actions", "rachats d actions", "programme de rachat"]),
    "effectifs": ("social", ["effectifs", "collaborateurs", "salaries", "employes"]),
    "recrutements": ("social", ["recrutements", "recrutes"]),
    "rémunération": ("social", ["remuneration", "remunerations"]),
    "part de femmes": ("social", ["part de femmes", "proportion de femmes"]),
    "émissions de GES": ("climat", ["emissions de ges", "emissions de gaz a effet de serre", "scope 1", "scope 2",
                                    "scope 3", "emissions"]),
    "crédits carbone": ("climat", ["credits carbone"]),
    "recherche et développement": ("innovation", ["recherche et developpement", "r d"]),
    "investissements": ("innovation", ["investissements", "capex"]),
    "boutiques": ("réseau", ["boutiques", "magasins"]),
}

# Un possessif ne designe la societe que si la question de base ne porte pas sur une partie de celle-ci.
SCOPE_WORDS = {"activite", "activites", "segment", "segments", "division", "divisions", "branche", "metier", "metiers",
               "pole", "poles", "secteur", "secteurs", "filiale", "filiales", "maison", "maisons", "marque", "programme",
               "projet", "moteur", "moteurs", "directeur", "president", "dirigeant", "administrateur", "comite"}
FOLLOW = re.compile(r"^(et|meme question|idem|qu en est il|quid|pareil|compare|comparer|par rapport|en comparaison)\b")
RESET = re.compile(r"^\s*(nouvelle question|nouveau sujet|autre sujet|changeons de sujet|autre question)\s*[:,.-]?\s*", re.I)
COMPARE = re.compile(r"\b(compare|comparer|comparaison|comparee?s?|par rapport a(ux?)?|versus|vs|aussi|egalement)\b")
BOTH = re.compile(r"\b(les deux|des deux|aux deux|chacune|chacun|respectivement|lequel|laquelle|lesquels|lesquelles)\b")
POSSESSIVE = {"son", "sa", "ses"}
PLURAL_POSSESSIVE = {"leur", "leurs"}
PRONOUN = {"il", "elle", "ils", "elles"}
DEMONSTRATIVE = {"ce", "cet", "cette", "ces", "celui", "celle", "ceux", "celles", "lequel", "laquelle", "lesquels",
                 "lesquelles", "cela", "ca", "dernier", "derniere"}
EXPLETIVE = re.compile(r"\b(il y a|y a t il|s agit il|faut il|il faut|ce que|ce qui|ce dont)\b")
INTERROGATIVE = re.compile(r"^(quel|quelle|quels|quelles|comment|combien|pourquoi|quand|ou|qui|que|qu|est ce|de combien|"
                           r"a combien|a partir|depuis|dans quel|dans quelle|sur quel|sur quels|pour quel|pour quelle|"
                           r"lequel|laquelle|parmi|compare|comparer|detaille|detailler|donne|indique|explique|liste|decris)\b")
FILLER = set("""et pour chez en sur de du des la le les l d a au aux meme question idem quid pareil qu est il elle
compare comparer avec par rapport concernant cote ce celui celle ceux celles groupe s si y aussi egalement versus vs
comparaison maintenant alors puis""".split())
PREPOSITIONS = {"par", "pour", "chez", "au", "aux", "dans", "sur", "en", "avec", "depuis", "selon", "a", "vers", "hors",
                "parmi", "entre"}
PREV = re.compile(r"\b(l['’]\s*)?(ann[ée]e pr[ée]c[ée]dente|exercice pr[ée]c[ée]dent|ann[ée]e derni[èe]re|an dernier|N\s*-\s*1)\b",
                  re.I)
NEXT = re.compile(r"\b(l['’]\s*)?(ann[ée]e suivante|exercice suivant|N\s*\+\s*1)\b", re.I)
# Rappel d'un tour ancien (« Revenons à la question du début ») : toujours au LLM, qui lit l'historique.
RECALL = re.compile(r"\b(revenons|reviens|revenir|retournons|tout a l heure|plus tot|au debut|premiere question|"
                    r"question precedente|question d avant|dont (nous avons|on a) parle)\b")


def norm_map(text: str) -> tuple[str, list[int]]:
    """Texte normalise (comme companies.normalize) et position d'origine de chacun de ses caracteres."""
    out: list[str] = []
    idx: list[int] = []
    for i, ch in enumerate(text):
        for d in unicodedata.normalize("NFKD", ch):
            if unicodedata.combining(d):
                continue
            d = d.lower()
            if d.isascii() and d.isalnum():
                out.append(d)
                idx.append(i)
            elif out and out[-1] != " ":
                out.append(" ")
                idx.append(i)
    while out and out[-1] == " ":
        out.pop()
        idx.pop()
    return "".join(out), idx


def find_spans(text: str, variants: list[str]) -> list[tuple[int, int, str]]:
    """Occurrences (debut, fin dans le texte d'origine, variante), sans accents ni casse, sur des mots entiers."""
    n, idx = norm_map(text)
    spans = []
    for v in variants:
        for m in re.finditer(rf"\b{re.escape(v)}\b", n):
            spans.append((idx[m.start()], idx[m.end() - 1] + 1, v))
    return spans


def _no_overlap(spans: list[tuple]) -> list[tuple]:
    """Garde les plus longues occurrences sans chevauchement, dans l'ordre du texte."""
    kept: list[tuple] = []
    for s in sorted(spans, key=lambda x: (-(x[1] - x[0]), x[0])):
        if all(s[1] <= k[0] or s[0] >= k[1] for k in kept):
            kept.append(s)
    return sorted(kept)


def company_spans(text: str) -> list[tuple[int, int, str]]:
    spans = [(s, e, c) for c, aliases in ALIASES.items() for s, e, _ in find_spans(text, [normalize(a) for a in aliases])]
    return _no_overlap(spans)


def indicator_spans(text: str) -> list[tuple[int, int, str]]:
    spans = [(s, e, c) for c, (_, variants) in INDICATORS.items() for s, e, _ in find_spans(text, variants)]
    return _no_overlap(spans)


def years(text: str) -> list[str]:
    return list(dict.fromkeys(YEAR.findall(text)))


def analyse(message: str, active_periods: list[str]) -> dict:
    """Emplacements et marques d'un message, sans LLM."""
    n = normalize(message)
    comps = detect_companies(message)
    ind = indicator_spans(message)
    explicit = years(message)
    base = max((int(y) for y in active_periods), default=None)
    relative = []
    if base is not None:
        relative += [str(base - 1)] * bool(PREV.search(message)) + [str(base + 1)] * bool(NEXT.search(message))
    words = n.split()
    clean = EXPLETIVE.sub(" ", n).split()
    pronoun = bool(PRONOUN & set(clean)) and not comps  # "Safran a-t-il..." : inversion, pas une reference
    residual_text = YEAR.sub(" ", normalize(PREV.sub(" ", NEXT.sub(" ", message))))
    for c, aliases in ALIASES.items():
        for a in aliases:
            residual_text = re.sub(rf"\b{re.escape(normalize(a))}\b", " ", residual_text)
    residual = [w for w in BOTH.sub(" ", residual_text).split() if w not in FILLER and len(w) > 1]
    return {
        "companies": comps,
        "indicators": [c for _, _, c in ind],
        "periods": explicit + [y for y in relative if y not in explicit],
        "relative": bool(relative),
        "follow": bool(FOLLOW.match(n)),
        "compare": bool(COMPARE.search(n)) and bool(comps),
        "both": bool(BOTH.search(n)),
        "possessive": bool(POSSESSIVE & set(words)),
        "plural_possessive": bool(PLURAL_POSSESSIVE & set(words)),
        "pronoun": pronoun,
        "demonstrative": bool(DEMONSTRATIVE & set(clean)),
        "residual": residual,
        "short": len(words) <= 4,
        "question_like": bool(INTERROGATIVE.match(n)),
    }


def is_elliptic(a: dict) -> bool:
    """Message a completer par le contexte : marque de suite, reference, ou message court sans indicateur."""
    refs = a["possessive"] or a["plural_possessive"] or a["pronoun"] or a["demonstrative"]
    return a["follow"] or (refs and not a["companies"]) or (a["short"] and not a["indicators"])


# ---------- gabarits deterministes ----------

def join_companies(cs: list[str]) -> str:
    return " et ".join(cs)


def period_phrase(ps: list[str]) -> str:
    ps = sorted(ps)
    return f"en {ps[0]}" if len(ps) == 1 else f"entre {ps[0]} et {ps[-1]}"


def finish(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s*[?.!]+$", "", text).rstrip(" ,")
    return (text[:1].upper() + text[1:] + " ?") if text else ""


def append(question: str, phrase: str) -> str:
    return finish(re.sub(r"\s*[?.!]+\s*$", "", question.strip()) + " " + phrase)


def compose_question(question: str, company: str) -> str:
    """Question complete apres une precision : la societe est ajoutee, le reste ne change pas (comme ui/app.py)."""
    q = question.strip()
    if company.lower() in q.lower():
        return q
    return f"{q.rstrip(' ?')} pour {company} ?" if q.endswith("?") else f"{q} ({company})"


def substitute(base: str, companies: list[str] | None, periods: list[str] | None) -> str | None:
    """Question de base avec d'autres societes et/ou periodes ; None si la structure ne s'y prete pas."""
    q = base
    if companies:
        spans = company_spans(q)
        if not spans:
            q = append(q, "pour " + join_companies(companies))
        else:
            gaps = [q[a[1]:b[0]] for a, b in zip(spans, spans[1:])]
            if any(not re.fullmatch(r"[\s,]*((et|de|d['’]|du|ou)\s*)*", g, re.I) for g in gaps):
                return None
            q = q[:spans[0][0]] + join_companies(companies) + q[spans[-1][1]:]
    if periods:
        found = list(YEAR.finditer(q))
        if not found:
            q = append(q, period_phrase(periods))
        elif len(found) == 1 and len(periods) == 1:
            q = q[:found[0].start()] + periods[0] + q[found[0].end():]
        else:
            m = re.search(r"\b(entre|en|de|sur)\s+(?:19|20)\d\d(?:\s*(?:et|à|a|-)\s*(?:en\s+)?(?:19|20)\d\d)+", q, re.I)
            if not m:
                return None
            q = q[:m.start()] + period_phrase(periods) + q[m.end():]
    return finish(q)


ELISION = re.compile(r"^[aeiouyhéèêàâîôûœ]", re.I)


def fill(message: str, companies: list[str], periods: list[str] | None) -> str:
    """Message de suite qui nomme un indicateur : possessifs remplaces par l'article, societe et periode ajoutees
    si le message ne les donne pas. « Et son résultat net ? » -> « Quel est le résultat net de LVMH en 2024 ? »"""
    text = re.sub(r"^\s*et\b\s*,?\s*", "", message.strip(), flags=re.I)
    text = BOTH_ORIG.sub("", text)

    def article(m: re.Match) -> str:
        word, nxt = m.group(1).lower(), m.group(2)
        art = {"son": "le", "sa": "la", "ses": "les", "leur": "le", "leurs": "les"}[word]
        return ("l'" if art in ("le", "la") and ELISION.match(nxt) else art + " ") + nxt

    text = re.sub(r"\b(son|sa|ses|leur|leurs)\s+(\w)", article, text, flags=re.I)
    if periods and (PREV.search(text) or NEXT.search(text)):
        text = NEXT.sub(period_phrase(periods), PREV.sub(period_phrase(periods), text))
    if not INTERROGATIVE.match(normalize(text)):
        low = text[:1].lower() + text[1:]
        start = normalize(low).split()[:1]
        prefix = {"la": "Quelle est ", "les": "Quels sont ", "des": "Quels sont "}.get(start[0] if start else "", "Quel est ")
        text = prefix + low
    if companies and not detect_companies(text):
        ind = indicator_spans(text)
        phrase = " de " + " et de ".join(companies)
        if ind:
            text = text[:ind[0][1]] + phrase + text[ind[0][1]:]
        else:
            text = re.sub(r"\s*[?.!]*\s*$", "", text) + phrase
    if periods and not years(text):
        text = re.sub(r"\s*[?.!]*\s*$", "", text) + " " + period_phrase(periods)
    return finish(text)


BOTH_ORIG = re.compile(r",?\s*\b(des deux|les deux|aux deux|respectivement|chacune|chacun)\b", re.I)


# ---------- etat ----------

def empty_state() -> dict:
    return {"companies": [], "periods": [], "indicator": None, "topic": None, "base_question": None,
            "pending": None, "anchors": {}, "turn": 0}


def new_conversation(strategy: str = CONTEXT_HISTORY_STRATEGY, budget: int = CONTEXT_HISTORY_TOKENS,
                     summary_tokens: int = CONTEXT_SUMMARY_TOKENS, keep_recent: int = CONTEXT_KEEP_RECENT) -> dict:
    """turns : historique brut ; summary : resume des tours compresses ou sortis du stockage (None sinon) ;
    memory : etat structure du LLM (window_state) ; history : strategie et parametres, fixes pour la conversation."""
    if strategy not in STRATEGIES:
        raise ValueError(f"strategie d'historique inconnue : {strategy} ({', '.join(STRATEGIES)})")
    return {"state": empty_state(), "turns": [], "summary": None, "dropped": 0, "memory": None,
            "history": {"strategy": strategy, "budget": budget, "summary_tokens": summary_tokens,
                        "keep_recent": keep_recent}}


def params(conv: dict) -> dict:
    return conv.get("history") or {"strategy": "rolling_summary", "budget": CONTEXT_HISTORY_TOKENS,
                                   "summary_tokens": CONTEXT_SUMMARY_TOKENS, "keep_recent": CONTEXT_KEEP_RECENT}


def usage_entry() -> dict:
    return {"calls": 0, "input_tokens": 0, "output_tokens": 0, "ms": 0.0, "attempts": 0, "fallback": None,
            "error": None, "guard": []}


# ---------- appel du client secondaire ----------

class RewriteOut(BaseModel):
    question: str
    needs_clarification: bool = False


class Reference(BaseModel):
    expression: str
    designe: str
    tour: int | None = None


class Summary(BaseModel):
    companies: list[str] = Field(default_factory=list)
    periods: list[str] = Field(default_factory=list)
    topics: list[str] = Field(default_factory=list)
    constraints: list[str] = Field(default_factory=list)
    references: list[Reference] = Field(default_factory=list)
    open_points: list[str] = Field(default_factory=list)
    user_questions: list[str] = Field(default_factory=list)
    outcomes: list[str] = Field(default_factory=list)


REWRITE_SYSTEM = """Tu aides un assistant de recherche documentaire sur les documents d'enregistrement universel 2025 \
de BNP Paribas, TotalEnergies, Schneider Electric, LVMH et Safran. On te donne l'état d'une conversation, son \
historique et le nouveau message de l'utilisateur. Réécris le nouveau message en une question autonome, \
compréhensible sans l'historique, qui servira à une recherche documentaire.

Règles :
1. Reprends les mots de l'utilisateur. Remplace seulement les références implicites (pronoms, « ce segment », \
« la même chose », ellipses) par ce qu'elles désignent dans la conversation.
2. Les informations écrites dans le nouveau message (société, période, indicateur, périmètre) priment sur l'historique.
3. N'ajoute aucun nombre, aucune date et aucune année qui ne figure pas dans les messages de l'utilisateur ou dans \
l'état de la conversation.
4. N'ajoute aucune société absente des messages de l'utilisateur et de l'état de la conversation.
5. Les réponses précédentes ne sont pas des preuves : n'en reprends aucun chiffre ni aucun fait. Sers-t'en \
seulement pour identifier ce que désigne une référence.
6. Ne réponds pas à la question.
7. Si la référence peut désigner plusieurs sociétés ou plusieurs éléments et que la conversation ne permet pas de \
trancher, mets needs_clarification = true.

Réponds en JSON : {"question": "...", "needs_clarification": false}"""

COMPACT_SYSTEM = """Tu résumes la partie ancienne d'une conversation entre un utilisateur et un assistant de \
recherche documentaire sur les documents d'enregistrement universel 2025 de BNP Paribas, TotalEnergies, Schneider \
Electric, LVMH et Safran. Ce résumé sert uniquement à comprendre les références des questions suivantes ; il n'est \
jamais une preuve. On te donne le résumé précédent (s'il existe) et les tours à intégrer : produis un nouveau résumé \
qui remplace le précédent.

Règles :
1. Garde toutes les sociétés, périodes, sujets et indicateurs abordés, y compris ceux du résumé précédent.
2. Garde les contraintes posées par l'utilisateur (périmètre, segment, unité, mode de comparaison).
3. Garde les références utiles : pour chaque expression qui pourrait être reprise (« ce segment », « cette \
division »), indique ce qu'elle désigne et le numéro du tour.
4. Garde les points en suspens (précision demandée, question restée sans réponse).
5. Résume chaque question de l'utilisateur en une ligne, avec son numéro de tour, et note le statut de chaque \
réponse (réponse, partielle, abstention, précision demandée).
6. Ne reprends aucun chiffre, aucun fait et aucune conclusion des réponses de l'assistant. N'écris aucun nombre qui \
ne figure pas dans les messages de l'utilisateur.
7. N'invente rien. Sois concis.

Réponds en JSON avec les champs companies, periods, topics, constraints, references (expression, designe, tour), \
open_points, user_questions, outcomes."""

STATE_SYSTEM = """Tu tiens à jour l'état structuré d'une conversation entre un utilisateur et un assistant de \
recherche documentaire sur les documents d'enregistrement universel 2025 de BNP Paribas, TotalEnergies, Schneider \
Electric, LVMH et Safran. Cet état sert uniquement à comprendre les références des questions suivantes ; il n'est \
jamais une preuve. On te donne l'état précédent (s'il existe) et le dernier tour : produis l'état complet qui le \
remplace.

Règles :
1. Garde les sociétés, périodes, sujets et indicateurs abordés, ceux de l'état précédent compris ; place en premier \
ceux du dernier tour.
2. Garde les contraintes posées par l'utilisateur (périmètre, segment, unité, mode de comparaison).
3. Garde les références utiles : pour chaque expression qui pourrait être reprise (« ce segment », « la première \
société », « la question du début »), indique ce qu'elle désigne et le numéro du tour.
4. Garde les points en suspens (précision demandée, question restée sans réponse).
5. Résume chaque question de l'utilisateur en une ligne, avec son numéro de tour, et note le statut de chaque \
réponse (réponse, partielle, abstention, précision demandée).
6. Ne reprends aucun chiffre, aucun fait et aucune conclusion des réponses de l'assistant. N'écris aucun nombre qui \
ne figure pas dans les messages de l'utilisateur.
7. N'invente rien. Sois concis.

Réponds en JSON avec les champs companies, periods, topics, constraints, references (expression, designe, tour), \
open_points, user_questions, outcomes."""


def _call(llm, prompt: str, system: str, schema, tag: str, max_tokens: int, usage: dict):
    """Un appel instrumente ; leve l'exception du client (l'appelant decide du repli)."""
    t0 = time.perf_counter()
    usage["calls"] += 1
    try:
        resp = llm.generate(prompt, system=system, max_tokens=max_tokens, temperature=0.0, schema=schema, tag=tag)
    except Exception as e:
        usage["ms"] += round((time.perf_counter() - t0) * 1000, 1)
        usage["error"] = type(e).__name__
        raise
    usage["input_tokens"] += resp.input_tokens
    usage["output_tokens"] += resp.output_tokens
    usage["attempts"] += resp.attempts
    usage["ms"] += round(resp.latency_ms, 1)
    return resp.parsed


# ---------- historique, vue et compression ----------

def turn_text(t: dict, answer_chars: int) -> str:
    lines = [f"[Tour {t['n']}] Utilisateur : {t['message']}", f"Question autonome : {t['question']}",
             f"Statut : {t['status']}"]
    if answer_chars and t.get("answer"):
        a = mask_numbers(t["answer"])
        lines.append("Réponse affichée (pas une preuve, nombres masqués) : "
                     + (a[:answer_chars] + " […]" if len(a) > answer_chars else a))
    return "\n".join(lines)


def summary_text(conv: dict) -> str:
    s = conv["summary"]
    if not s:
        return ""
    body = json.dumps(s["content"], ensure_ascii=False)
    return f"Résumé des tours {s['first']} à {s['last']} (contexte conversationnel, pas une preuve) : {body}"


def history_view(conv: dict, budget: int = CONTEXT_HISTORY_TOKENS) -> tuple[str, int]:
    """Resume + tours bruts non compresses ; reponses reduites si la vue depasse le budget. (texte, tokens)"""
    turns = [t for t in conv["turns"] if not t.get("covered")]
    text = ""
    for chars in VIEW_ANSWER_CHARS:
        text = "\n\n".join(x for x in [summary_text(conv)] + [turn_text(t, chars) for t in turns] if x)
        if estimate_tokens(text) <= budget:
            break
    return text, estimate_tokens(text)


def raw_view_tokens(conv: dict) -> int:
    turns = [t for t in conv["turns"] if not t.get("covered")]
    return estimate_tokens("\n\n".join(x for x in [summary_text(conv)] +
                                       [turn_text(t, VIEW_ANSWER_CHARS[0]) for t in turns] if x))


def kept_turns(conv: dict, keep_recent: int = CONTEXT_KEEP_RECENT) -> set[int]:
    """Tours gardes intacts : les derniers, et ceux qui ont pose la societe, l'indicateur ou la precision en cours."""
    open_turns = [t["n"] for t in conv["turns"] if not t.get("covered")]
    keep = set(open_turns[-keep_recent:]) if keep_recent else set()
    return keep | {n for n in conv["state"]["anchors"].values() if n in open_turns}


def user_numbers(conv: dict, *extra: str) -> set[str]:
    """Nombres ecrits par l'utilisateur (messages bruts, questions resumees) et periodes deduites de l'etat."""
    texts = [t["message"] for t in conv["turns"]] + list(extra) + conv["state"]["periods"]
    if conv["summary"]:
        texts += conv["summary"]["content"].get("user_questions", []) + conv["summary"]["content"].get("periods", [])
    return set().union(*(numbers_in(x) for x in texts)) if texts else set()


def allowed_companies(conv: dict, *extra: str) -> set[str]:
    comps = set(conv["state"]["companies"])
    for t in conv["turns"]:
        comps |= set(detect_companies(t["message"])) | set(t["slots"]["companies"])
        comps |= {s["company"] for s in t.get("sources", [])}  # metadonnees des extraits, pas des faits
    for x in extra:
        comps |= set(detect_companies(x))
    if conv["summary"]:
        comps |= set(conv["summary"]["content"].get("companies", []))
    return comps


def deterministic_summary(prev: dict | None, turns: list[dict]) -> dict:
    """Resume sans LLM : emplacements, questions de l'utilisateur et statuts. Perd les references libres."""
    s = {k: list(v) for k, v in (prev or Summary().model_dump()).items()}
    for t in turns:
        sl = t["slots"]
        s["companies"] += [c for c in sl["companies"] if c not in s["companies"]]
        s["periods"] += [p for p in sl["periods"] if p not in s["periods"]]
        if sl.get("indicator") and sl["indicator"] not in s["topics"]:
            s["topics"].append(sl["indicator"])
        s["user_questions"].append(f"tour {t['n']} : {t['message'][:160]}")
        s["outcomes"].append(f"tour {t['n']} : {t['status']}")
        if t["status"] == "clarify":
            s["open_points"].append(f"tour {t['n']} : précision demandée sur l'entreprise")
    return s


def guard_summary(content: dict, turns: list[dict], prev: dict | None, conv: dict) -> tuple[dict, list[str], list[str]]:
    """Garde-fous du code : entites des tours garanties (ajoutees si oubliees), elements portant une societe ou un
    nombre non autorises retires. (resume, violations, ajouts)"""
    ok_comp = allowed_companies(conv)
    ok_num = user_numbers(conv) | {str(t["n"]) for t in conv["turns"]}  # numeros de tour ("tour 4 : ...")
    violations, added = [], []

    def clean(items: list, as_text=lambda x: x) -> list:
        kept = []
        for it in items:
            text = as_text(it)
            bad_n = numbers_in(text) - ok_num
            bad_c = set(detect_companies(text)) - ok_comp
            if bad_n or bad_c:
                violations.append(f"retiré : nombres {sorted(bad_n)} sociétés {sorted(bad_c)}")
            else:
                kept.append(it)
        return kept

    out = {k: clean(v) if k != "references" else clean(v, lambda r: f"{r['expression']} {r['designe']}")
           for k, v in content.items()}
    out["companies"] = [c for c in out["companies"] if c in COMPANIES]
    need = deterministic_summary(None, turns)
    for key in ("companies", "periods", "topics"):
        for x in need[key] + (prev or {}).get(key, []):
            if not any(normalize(x) == normalize(y) for y in out[key]):
                out[key].append(x)
                added.append(f"{key} : {x}")
    return out, violations, added


def trim_summary(content: dict, limit: int = CONTEXT_SUMMARY_TOKENS) -> dict:
    """Taille bornee : retire d'abord les plus anciennes questions et issues, puis les autres listes."""
    c = {k: list(v) for k, v in content.items()}
    order = ["user_questions", "outcomes", "open_points", "constraints", "references"]
    while estimate_tokens(json.dumps(c, ensure_ascii=False)) > limit:
        key = next((k for k in order if len(c[k]) > 1), None)
        if key is None:
            break
        c[key].pop(0)
    return c


def compact(conv: dict, llm, usage: dict, keep_recent: int | None = None) -> bool:
    """Integre au resume les tours non gardes. LLM si disponible, sinon resume deterministe. Vrai si compression."""
    keep = kept_turns(conv, params(conv)["keep_recent"] if keep_recent is None else keep_recent)
    fold = [t for t in conv["turns"] if not t.get("covered") and t["n"] not in keep]
    if not fold:
        return False
    prev = conv["summary"]["content"] if conv["summary"] else None
    content = None
    if llm is not None:
        body = "\n\n".join(turn_text(t, VIEW_ANSWER_CHARS[0]) for t in fold)
        prompt = (f"Résumé précédent : {json.dumps(prev, ensure_ascii=False) if prev else 'aucun'}\n\n"
                  f"Tours à intégrer :\n\n{body}\n\n{size_hint(conv)}")
        try:
            parsed = _call(llm, prompt, COMPACT_SYSTEM, Summary, "ctx-compact", output_cap(conv), usage)
            content, violations, added = guard_summary(parsed.model_dump(), fold, prev, conv)
            usage["guard"] += violations + [f"ajouté : {a}" for a in added]
            if len(violations) > 3:  # resume peu fiable : recalcule sans LLM, depuis les tours bruts si possible
                content, usage["fallback"] = None, "garde-fous"
        except Exception as e:
            usage["fallback"] = f"erreur : {type(e).__name__}"
    else:
        usage["fallback"] = "client absent"
    if content is None:
        covered = [t for t in conv["turns"] if t.get("covered")]
        raw_complete = conv["dropped"] == 0 and conv["summary"] and len(covered) == conv["summary"]["count"]
        content = deterministic_summary(None, covered + fold) if raw_complete else deterministic_summary(prev, fold)
    s = conv["summary"] or {"first": fold[0]["n"], "count": 0, "passes": 0}
    conv["summary"] = {"content": trim_summary(content, params(conv)["summary_tokens"]),
                       "first": min(s["first"], fold[0]["n"]), "last": fold[-1]["n"],
                       "count": s["count"] + len(fold), "passes": s["passes"] + 1,
                       "version": COMPACT_VERSION if usage.get("fallback") is None else "deterministe"}
    for t in fold:
        t["covered"] = True
    return True


def enforce_storage(conv: dict, max_turns: int = CONTEXT_RAW_MAX_TURNS, max_chars: int = CONTEXT_RAW_MAX_CHARS) -> None:
    """Limites de stockage : un tour ne sort de l'historique brut qu'apres avoir ete integre au resume."""
    def size() -> int:
        return sum(len(t["message"]) + len(t["question"]) + len(t.get("answer", "")) for t in conv["turns"])

    while conv["turns"] and (len(conv["turns"]) > max_turns or size() > max_chars):
        t = conv["turns"][0]
        if not t.get("covered"):
            prev = conv["summary"]
            content = deterministic_summary(prev["content"] if prev else None, [t])
            conv["summary"] = {"content": trim_summary(content, params(conv)["summary_tokens"]),
                               "first": prev["first"] if prev else t["n"],
                               "last": max(prev["last"] if prev else 0, t["n"]),
                               "count": (prev["count"] if prev else 0) + 1, "passes": (prev["passes"] if prev else 0) + 1,
                               "version": "deterministe"}
        conv["turns"].pop(0)
        conv["dropped"] += 1


# ---------- strategies d'historique (interchangeables) ----------

def window_text(turns: list[dict], budget: int) -> str:
    """Derniers tours qui tiennent dans le budget (le dernier toujours present, reponse retiree s'il le faut)."""
    parts, used = [], 0
    for t in reversed(turns):
        x = turn_text(t, VIEW_ANSWER_CHARS[0])
        n = estimate_tokens(x) + 1
        if parts and used + n > budget:
            break
        if not parts and n > budget:
            x = turn_text(t, 0)
            n = estimate_tokens(x) + 1
        parts.append(x)
        used += n
    return "\n\n".join(reversed(parts))


def memory_text(conv: dict) -> str:
    m = conv.get("memory")
    if not m:
        return ""
    body = json.dumps(m["content"], ensure_ascii=False)
    return f"État structuré de la conversation (mis à jour au tour {m['turn']} ; contexte, pas une preuve) : {body}"


def view(conv: dict, budget: int | None = None) -> tuple[str, int]:
    """Historique lu par la reformulation, selon la strategie. (texte, tokens estimes)"""
    budget = params(conv)["budget"] if budget is None else budget
    strategy = params(conv)["strategy"]
    if strategy == "rolling_summary":
        return history_view(conv, budget)
    head = memory_text(conv) if strategy == "window_state" else ""
    text = "\n\n".join(x for x in [head, window_text(conv["turns"], max(0, budget - estimate_tokens(head)))] if x)
    return text, estimate_tokens(text)


def prepare(conv: dict, llm, usage: dict, budget: int) -> None:
    """Avant une reformulation : rolling_summary compresse si la vue brute depasse le budget ; rien sinon."""
    if params(conv)["strategy"] == "rolling_summary" and raw_view_tokens(conv) > budget:
        compact(conv, llm, usage)


def size_hint(conv: dict) -> str:
    return (f"Taille maximale : environ {params(conv)['summary_tokens']} tokens. Si besoin, garde en priorité les "
            "sociétés, périodes et indicateurs de chaque question posée, dans l'ordre, et raccourcis le reste.")


def output_cap(conv: dict) -> int:
    """Plafond de sortie avec marge : un JSON tronque est invalide ; la taille est imposee ensuite par trim_summary."""
    return 2 * params(conv)["summary_tokens"] + 600


def update_state(conv: dict, turn: dict, llm, usage: dict) -> None:
    """window_state, apres chaque tour : l'etat structure integre le dernier tour (LLM, garde-fous du code ;
    sans client ou en cas d'echec, mise a jour deterministe)."""
    prev = conv["memory"]["content"] if conv.get("memory") else None
    content = None
    if llm is not None:
        prompt = (f"État précédent : {json.dumps(prev, ensure_ascii=False) if prev else 'aucun'}\n\n"
                  f"Dernier tour :\n\n{turn_text(turn, VIEW_ANSWER_CHARS[0])}\n\n{size_hint(conv)}")
        try:
            parsed = _call(llm, prompt, STATE_SYSTEM, Summary, "ctx-state", output_cap(conv), usage)
            content, violations, added = guard_summary(parsed.model_dump(), [turn], prev, conv)
            usage["guard"] += violations + [f"ajouté : {a}" for a in added]
            if len(violations) > 3:
                content, usage["fallback"] = None, "garde-fous"
        except Exception as e:
            usage["fallback"] = f"erreur : {type(e).__name__}"
    else:
        usage["fallback"] = "client absent"
    if content is None:
        content = deterministic_summary(prev, [turn])
    conv["memory"] = {"content": trim_summary(content, params(conv)["summary_tokens"]), "turn": turn["n"],
                      "version": STATE_VERSION if usage["fallback"] is None else "deterministe"}


# ---------- resolution ----------

def _result(route: str, question: str, **kw) -> dict:
    return {"route": route, "question": question, "changes": kw.pop("changes", []),
            "inherited": kw.pop("inherited", {}), "options": kw.pop("options", []),
            "reason": kw.pop("reason", ""), "pending_message": kw.pop("pending_message", None), **kw}


def _clarify(message: str, options: list[str], why: str) -> dict:
    reason = (f"Votre question peut porter sur plusieurs sociétés de la conversation : {', '.join(options)}. "
              "Laquelle visez-vous ?")
    return _result("clarification", "", options=options, reason=reason, changes=[why], pending_message=message)


def guard_rewrite(question: str, message: str, conv: dict) -> list[str]:
    """Violations de la question reformulee (liste vide si elle est acceptee)."""
    v = []
    q_comp, m_comp = set(detect_companies(question)), set(detect_companies(message))
    if not question.strip() or len(question) > 1000:
        v.append("question vide ou trop longue")
    if m_comp - q_comp:
        v.append(f"société du message perdue : {sorted(m_comp - q_comp)}")
    if extra := q_comp - allowed_companies(conv, message):
        v.append(f"société ajoutée : {sorted(extra)}")
    if extra := numbers_in(question) - user_numbers(conv, message):
        v.append(f"nombre ajouté : {sorted(extra)}")
    if miss := set(years(message)) - set(years(question)):
        v.append(f"année du message perdue : {sorted(miss)}")
    return v


def _fallback(conv: dict, message: str, a: dict, why: str) -> dict:
    """D2 : enrichissement signale avec une seule societe active ; sans societe, message tel quel ; sinon precision."""
    st = conv["state"]
    comps = a["companies"] or st["companies"]
    if len(comps) > 1 and not a["companies"] and not (a["both"] or a["plural_possessive"]):
        return _clarify(message, comps, f"repli ({why}) : plusieurs sociétés actives")
    q, inherited, changes = re.sub(r"^\s*et\b\s*,?\s*", "", message.strip(), flags=re.I), {}, [f"repli : {why}"]
    if a["relative"]:
        q = NEXT.sub(period_phrase(a["periods"]), PREV.sub(period_phrase(a["periods"]), q))
    if comps and not a["companies"]:
        q, inherited["companies"] = compose_question(finish(q), join_companies(comps)), comps
        changes.append(f"société reprise : {join_companies(comps)}")
    if st["periods"] and not a["periods"] and not a["companies"]:  # message qui nomme sa societe : pas d'heritage
        q, inherited["periods"] = append(q, period_phrase(st["periods"])), st["periods"]
        changes.append(f"période reprise : {', '.join(st['periods'])}")
    return _result("repli", finish(q), inherited=inherited, changes=changes)


def _rewrite(conv: dict, message: str, a: dict, llm, usage: dict, budget: int) -> dict:
    st = conv["state"]
    hist, _ = view(conv, budget)
    state_view = {k: st[k] for k in ("companies", "periods", "indicator", "topic")} | {"question_precedente": st["base_question"]}
    prompt = (f"État de la conversation : {json.dumps(state_view, ensure_ascii=False)}\n\n"
              f"Historique (contexte conversationnel, pas une preuve ; nombres des réponses masqués) :\n{hist}\n\n"
              f"Nouveau message : {message}")
    try:
        out = _call(llm, prompt, REWRITE_SYSTEM, RewriteOut, "ctx-rewrite", 256, usage)
    except Exception as e:
        if type(e).__name__ == "QuotaExceeded":
            usage["fallback"] = "quota du client secondaire"
        else:
            usage["fallback"] = f"erreur : {type(e).__name__}"
        return _fallback(conv, message, a, usage["fallback"])
    if out.needs_clarification and len(st["companies"]) == 1 and st.get("narrowed"):
        usage["fallback"] = "clarification après précision"  # l'utilisateur vient de trancher : pas de seconde question
        return _fallback(conv, message, a, usage["fallback"])
    if out.needs_clarification:
        opts = st["companies"] if len(st["companies"]) > 1 else COMPANIES
        return _clarify(message, opts, "référent ambigu (modèle)")
    violations = guard_rewrite(out.question, message, conv)
    if violations:
        usage["guard"] += violations
        usage["fallback"] = "garde-fous"
        return _fallback(conv, message, a, "garde-fous : " + "; ".join(violations))
    q_comp = detect_companies(out.question)
    inherited = {"companies": [c for c in q_comp if c not in a["companies"]]} if not a["companies"] else {}
    q, changes = out.question.strip(), ["reformulée par le modèle"]
    # periode active oubliee par le modele (« Et au premier trimestre ? », « par rapport a 2024 ») : reprise par le
    # code, comme au repli, si le message ne nomme pas de societe et ne remplace pas la periode
    lost = [p for p in st["periods"] if p not in years(q)]
    keeps = not a["periods"] or bool(COMPARE.search(normalize(message)))
    if lost and keeps and not a["companies"]:
        q = append(q, period_phrase(st["periods"]))
        inherited["periods"] = st["periods"]
        changes.append(f"période reprise par le code : {', '.join(st['periods'])}")
    return _result("llm", q, inherited={k: v for k, v in inherited.items() if v}, changes=changes)


def _rules(conv: dict, message: str, a: dict) -> dict | None:
    """Gabarits deterministes ; None si aucun ne s'applique."""
    st = conv["state"]
    pure = not a["residual"] and not a["indicators"]
    changes, inherited = [], {}

    if pure and (a["companies"] or a["periods"]) and st["base_question"]:  # « Et pour LVMH ? », « Et en 2024 ? »
        comps = None
        if a["companies"]:
            comps = list(dict.fromkeys(st["companies"] + a["companies"])) if a["compare"] else a["companies"]
            changes.append(f"comparaison : ajout de {join_companies(a['companies'])}" if a["compare"] else
                           f"société : {join_companies(st['companies']) or '—'} -> {join_companies(comps)}")
        else:
            inherited["companies"] = st["companies"]
        if a["periods"]:
            changes.append(f"période : {', '.join(st['periods']) or '—'} -> {', '.join(a['periods'])}")
        elif st["periods"]:
            inherited["periods"] = st["periods"]
        q = substitute(st["base_question"], comps, a["periods"] or None)
        if q is None:
            return None
        return _result("regles", q, changes=changes, inherited={k: v for k, v in inherited.items() if v})

    lead = normalize(re.sub(r"^\s*et\b\s*,?\s*", "", message, flags=re.I)).split()[:1]
    complement = bool(lead) and lead[0] in PREPOSITIONS  # « Et par les salariés ? » : complement de la question
    if a["indicators"] and not a["demonstrative"] and not complement:  # « Et son résultat net ? »
        base_scope = bool(SCOPE_WORDS & set(normalize(st["base_question"] or "").split()))
        if (a["possessive"] or a["pronoun"]) and base_scope:
            return None  # le possessif peut designer une activite ou une personne : au LLM
        if a["companies"]:
            comps = list(dict.fromkeys(st["companies"] + a["companies"])) if a["compare"] else a["companies"]
        else:
            comps = st["companies"]
            if len(comps) > 1 and not (a["both"] or a["plural_possessive"]):
                return _clarify(message, comps, "référent ambigu : plusieurs sociétés actives")
            if comps:
                inherited["companies"] = comps
        periods = a["periods"] or None
        if not periods and st["periods"]:
            periods, inherited["periods"] = st["periods"], st["periods"]
        old = st["indicator"]
        changes.append(f"indicateur : {old or '—'} -> {a['indicators'][0]}")
        if inherited.get("companies"):
            changes.append(f"société reprise : {join_companies(comps)}")
        if inherited.get("periods"):
            changes.append(f"période reprise : {', '.join(periods)}")
        return _result("regles", fill(message, comps if not a["companies"] else [], periods), changes=changes,
                       inherited=inherited)
    return None


def resolve(conv: dict, message: str, llm=None, cues: Callable[[str], dict] | None = None,
            budget: int | None = None) -> dict:
    """Question autonome pour le RAG. Ne modifie pas l'etat (record le fait apres la reponse) ; une compression
    eventuelle ne porte que sur les tours passes et reste acquise.

    Sortie : route, question, changes, inherited, options, reason, llm (usage par tache)."""
    usage = {task: usage_entry() for task in TASKS}
    budget = params(conv)["budget"] if budget is None else budget
    res = _resolve(conv, message.strip(), llm, cues, budget, usage)
    res["llm"] = usage
    res["compacted"] = usage["compaction"]["calls"] > 0 or usage["compaction"]["fallback"] is not None
    return res


def _resolve(conv: dict, message: str, llm, cues, budget: int, usage: dict, narrowed: list[str] | None = None) -> dict:
    st = conv["state"] if narrowed is None else conv["state"] | {"companies": narrowed, "pending": None, "narrowed": True}
    view_conv = conv if narrowed is None else conv | {"state": st}
    if m := RESET.match(message):
        rest = message[m.end():].strip()
        return _result("autonome", finish(rest) if rest else message, changes=["nouveau sujet : contexte remis à zéro"],
                       reset=True)
    if not st["base_question"] and not st["pending"]:
        return _result("autonome", message)
    a = analyse(message, st["periods"])

    pending = st["pending"]
    if pending and a["companies"] and not a["residual"] and not a["indicators"] and not a["periods"]:
        chosen = a["companies"]
        if pending["kind"] == "rag":
            q = compose_question(pending["question"], join_companies(chosen))
            return _result("regles", q, changes=[f"précision : {join_companies(chosen)}"])
        res = _resolve(conv, pending["message"], llm, cues, budget, usage, narrowed=chosen)
        res["changes"] = [f"précision : {join_companies(chosen)}"] + res["changes"]
        return res

    if RECALL.search(normalize(message)):  # reference a un tour ancien : ni gabarit ni message tel quel
        if llm is None:
            usage["rewrite"]["fallback"] = "client absent"
            return _fallback(view_conv, message, a, "rappel d'un tour ancien : client secondaire absent")
        prepare(conv, llm, usage["compaction"], budget)
        return _rewrite(view_conv, message, a, llm, usage["rewrite"], budget)

    if not is_elliptic(a):
        if a["companies"] or not st["companies"]:
            return _result("autonome", message)
        if len(st["companies"]) > 1:  # D1 : pas d'heritage force en cas d'ambiguite
            return _result("autonome", message, changes=["société non reprise : plusieurs sociétés actives"])
        found = {}
        if cues is not None:
            try:
                found = cues(message) or {}
            except Exception:
                found = {}
        if found and set(found) != set(st["companies"]):
            return _result("autonome", message, changes=["société non reprise : indice d'une autre société"])
        c = st["companies"][0]
        return _result("regles", compose_question(message, c), inherited={"companies": [c]},
                       changes=[f"société reprise : {c}"])

    if (res := _rules(view_conv, message, a)) is not None:
        return res
    singular = bool(set(normalize(message).split()) & {"il", "elle", "son", "sa", "ses"})
    if len(st["companies"]) > 1 and singular and not (a["both"] or a["plural_possessive"]):  # D1 : pas de choix a la
        return _clarify(message, st["companies"], "référent ambigu : plusieurs sociétés actives")  # place de l'utilisateur
    if llm is None:
        usage["rewrite"]["fallback"] = "client absent"
        return _fallback(view_conv, message, a, "client secondaire absent")
    prepare(conv, llm, usage["compaction"], budget)
    return _rewrite(view_conv, message, a, llm, usage["rewrite"], budget)


def record(conv: dict, message: str, res: dict, out: dict, llm=None) -> dict:
    """Ajoute le tour a l'historique et fait avancer l'etat. out : sortie du RAG (ou de clarify_output).
    window_state : met aussi a jour l'etat structure (llm : client secondaire ; usage dans res["llm"]["state"])."""
    st = conv["state"]
    if res.get("reset"):
        conv["state"] = st = empty_state() | {"turn": st["turn"]}
    n = st["turn"] + 1
    q = res["question"] or message
    q_comp = detect_companies(q) if res["route"] != "clarification" else []
    ind = indicator_spans(q)
    a = analyse(message, st["periods"])
    turn = {"n": n, "at": time.time(), "message": message, "question": q, "route": res["route"],
            "status": out.get("status", "?"), "answer": (out.get("answer") or out.get("reason") or "")[:ANSWER_MAX_CHARS],
            "sources": [{"company": s["company"], "pages": s.get("pages", [])} for s in out.get("retrieved", [])][:10],
            "slots": {"companies": q_comp, "periods": years(q) if res["route"] != "clarification" else [],
                      "indicator": ind[0][2] if ind else None}}
    conv["turns"].append(turn)
    if res["route"] != "clarification":
        st["companies"] = q_comp or st["companies"]
        st["periods"] = years(q)
        if ind:
            st["indicator"], st["topic"] = ind[0][2], INDICATORS[ind[0][2]][0]
        st["base_question"] = q
        if a["companies"]:
            st["anchors"]["companies"] = n
        if a["indicators"]:
            st["anchors"]["indicator"] = n
    if res["route"] == "clarification":
        st["pending"] = {"kind": "ambigu", "message": res["pending_message"], "options": res["options"]}
        st["anchors"]["pending"] = n
    elif out.get("status") == "clarify":
        found = list(dict.fromkeys(s["company"] for s in out.get("retrieved", [])))
        st["pending"] = {"kind": "rag", "question": q, "options": found + [c for c in COMPANIES if c not in found]}
        st["anchors"]["pending"] = n
    else:
        st["pending"] = None
        st["anchors"].pop("pending", None)
    st["turn"] = n
    enforce_storage(conv)
    if params(conv)["strategy"] == "window_state":
        usage = res.setdefault("llm", {}).setdefault("state", usage_entry())
        update_state(conv, turn, llm, usage)
    return turn


def clarify_output(res: dict) -> dict:
    """Sortie au format du RAG pour une demande de precision faite sans appel au RAG."""
    return {"status": "clarify", "answer": "", "reason": res["reason"], "claims": [], "retrieved": [], "companies": [],
            "warnings": [], "errors": [], "tokens": {"input": 0, "output": 0}, "timings_ms": {}, "model": None}


def public_view(conv: dict) -> dict:
    """Etat et tours, sans les reponses ni les extraits (GET /sessions/{id})."""
    st = conv["state"]
    return {"state": {k: st[k] for k in ("companies", "periods", "indicator", "topic", "base_question", "turn")} |
            {"pending": {k: v for k, v in (st["pending"] or {}).items() if k != "question"} or None},
            "turns": [{k: t[k] for k in ("n", "message", "question", "route", "status")} | {"compressed": bool(t.get("covered"))}
                      for t in conv["turns"]],
            "summary": ({k: v for k, v in conv["summary"].items()} if conv["summary"] else None),
            "dropped_turns": conv["dropped"], "history_tokens": view(conv)[1],
            "history": dict(params(conv)), "memory": conv.get("memory")}
