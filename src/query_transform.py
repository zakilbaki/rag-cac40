"""Transformations de requete pour la recherche (docs/protocole_query_transformations.md).

Pour l'instant : la decomposition (DEC), experimentale, hors de la pipeline principale.
Un appel LLM par question ; controles dans le code : une sous-question qui ajoute un nombre
ou une societe absents de la question d'origine est ecartee.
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


def decompose(question: str, llm) -> dict:
    """Un appel LLM (temperature 0, sortie JSON). Renvoie les sous-questions brutes, gardees, ecartees, et le cout."""
    resp = llm.generate(f"Question : {question}", system=DEC_SYSTEM, max_tokens=512, temperature=0.0,
                        schema=Decomposition, tag="qt-dec")
    kept, rejected = check_subs(question, resp.parsed.sub_questions)
    return {"raw": resp.parsed.sub_questions, "kept": kept, "rejected": rejected, "model": resp.model,
            "input_tokens": resp.input_tokens, "output_tokens": resp.output_tokens,
            "latency_ms": round(resp.latency_ms), "attempts": resp.attempts}
