"""Transformations de requete pour la recherche (docs/protocole_query_transformations.md).

Experimentales, hors de la pipeline principale : decomposition (DEC), reecriture (QR), multi-requetes (MQ).
Un appel LLM par question ; controles dans le code : une requete qui ajoute un nombre ou une societe
absents de la question d'origine est ecartee.
"""

from __future__ import annotations

import re

from pydantic import BaseModel

from .companies import detect_companies

DEC_VERSION = "dec-v1"
MAX_SUBS = 4

DEC_SYSTEM = """Tu prépares une recherche documentaire dans les documents d'enregistrement universel 2025 \
de grandes entreprises françaises. On te donne une question d'utilisateur. Découpe-la en sous-questions \
de recherche, une par information distincte à retrouver dans le rapport.

Règles :
1. De 1 à 4 sous-questions. Si la question ne demande qu'une seule information, renvoie une seule sous-question.
2. Chaque sous-question se comprend seule : reprends l'entreprise, l'activité, la période et le périmètre de la question.
3. N'ajoute aucun nombre, aucune date, aucune année et aucun nom d'entreprise qui ne figure pas dans la question.
4. Ne réponds pas à la question et ne fais aucune supposition sur la réponse.
5. Emploie le vocabulaire d'un rapport annuel quand il est utile (par exemple « chiffre d'affaires », \
« résultat opérationnel courant »).

Réponds en JSON : {"sub_questions": ["...", "..."]}"""


class Decomposition(BaseModel):
    sub_questions: list[str]


def numbers_in(text: str) -> set[str]:
    return set(re.findall(r"\d+", text))


def check_subs(question: str, subs: list[str]) -> tuple[list[str], list[dict]]:
    """Garde les sous-questions sans nombre ni societe absents de la question (au plus 4, sans doublon)."""
    q_nums, q_comp = numbers_in(question), set(detect_companies(question))
    kept, rejected = [], []
    for s in (x.strip() for x in subs):
        if not s or s in kept:
            continue
        extra_n, extra_c = numbers_in(s) - q_nums, set(detect_companies(s)) - q_comp
        if extra_n or extra_c:
            rejected.append({"sub": s, "numbers": sorted(extra_n), "companies": sorted(extra_c)})
        else:
            kept.append(s)
    return kept[:MAX_SUBS], rejected


QR_VERSION = "qr-v1"
QR_SYSTEM = """Tu prépares une recherche documentaire dans les documents d'enregistrement universel 2025 \
de grandes entreprises françaises. Réécris la question de l'utilisateur en une seule requête de recherche efficace.

Règles :
1. Emploie le vocabulaire d'un rapport annuel (par exemple « chiffre d'affaires », « résultat net part du Groupe », \
« flux de trésorerie »), développe les sigles et garde les termes techniques de la question.
2. Garde l'entreprise, l'activité, la période et le périmètre de la question.
3. N'ajoute aucun nombre, aucune date, aucune année et aucun nom d'entreprise qui ne figure pas dans la question.
4. Ne réponds pas à la question et ne fais aucune supposition sur la réponse.
5. Une seule requête, en français, sans mots inutiles.

Réponds en JSON : {"query": "..."}"""

MQ_VERSION = "mq-v1"
MQ_N = 3
MQ_SYSTEM = """Tu prépares une recherche documentaire dans les documents d'enregistrement universel 2025 \
de grandes entreprises françaises. Propose 3 formulations différentes de la question de l'utilisateur, \
pour retrouver les passages pertinents du rapport.

Règles :
1. Chaque formulation demande exactement la même information que la question, avec un vocabulaire différent : \
synonymes, autre tournure, terme comptable ou financier d'un rapport annuel.
2. Garde l'entreprise, l'activité, la période et le périmètre de la question.
3. N'ajoute aucun nombre, aucune date, aucune année et aucun nom d'entreprise qui ne figure pas dans la question.
4. Ne réponds pas à la question et ne fais aucune supposition sur la réponse.

Réponds en JSON : {"queries": ["...", "...", "..."]}"""


class Rewrite(BaseModel):
    query: str


class MultiQuery(BaseModel):
    queries: list[str]


def _call(question: str, llm, system: str, schema, tag: str, field: str) -> tuple[list[str], dict]:
    """Un appel LLM (temperature 0, sortie JSON) : requetes brutes et cout."""
    resp = llm.generate(f"Question : {question}", system=system, max_tokens=512, temperature=0.0, schema=schema, tag=tag)
    raw = getattr(resp.parsed, field)
    return ([raw] if isinstance(raw, str) else raw), {
        "model": resp.model, "input_tokens": resp.input_tokens, "output_tokens": resp.output_tokens,
        "latency_ms": round(resp.latency_ms), "attempts": resp.attempts}


def decompose(question: str, llm) -> dict:
    """DEC : sous-questions brutes, gardees (au plus 4), ecartees, et cout."""
    raw, cost = _call(question, llm, DEC_SYSTEM, Decomposition, "qt-dec", "sub_questions")
    kept, rejected = check_subs(question, raw)
    return {"raw": raw, "kept": kept, "rejected": rejected, **cost}


def rewrite(question: str, llm) -> dict:
    """QR : une requete de recherche ; kept est vide si elle ajoute un nombre ou une societe."""
    raw, cost = _call(question, llm, QR_SYSTEM, Rewrite, "qt-qr", "query")
    kept, rejected = check_subs(question, raw)
    return {"raw": raw, "kept": kept[:1], "rejected": rejected, **cost}


def multi_query(question: str, llm) -> dict:
    """MQ : jusqu'a 3 formulations gardees, differentes de la question."""
    raw, cost = _call(question, llm, MQ_SYSTEM, MultiQuery, "qt-mq", "queries")
    kept, rejected = check_subs(question, raw)
    return {"raw": raw, "kept": [k for k in kept if k != question.strip()][:MQ_N], "rejected": rejected, **cost}


TECHNIQUES = {"DEC": (DEC_VERSION, decompose), "QR": (QR_VERSION, rewrite), "MQ": (MQ_VERSION, multi_query)}
