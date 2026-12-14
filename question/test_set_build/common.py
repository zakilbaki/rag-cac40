"""Aides pour rédiger le jeu de test indépendant (source des livrables).

Les fichiers q_<société>.py décrivent les questions ; build.py en tire les quatre livrables
et lance les contrôles. Ces fichiers ne sont lus par aucun script de la pipeline RAG.
"""

PDF = {
    "BNP Paribas": "bnpparibas_2025.pdf",
    "LVMH": "lvmh_2025.pdf",
    "Safran": "safran_2025.pdf",
    "Schneider Electric": "schneider_2025.pdf",
    "TotalEnergies": "totalenergies_2025.pdf",
}


def _ex(pages, ex):
    """Extraits justificatifs : str (première page de preuve) ou liste de (page, extrait)."""
    if ex is None:
        return []
    if isinstance(ex, str):
        return [(pages[0], ex)]
    return [(p, q) for p, q in ex]


def N(fact, value, unit, period, scope, pages, ex, required=True):
    return {"type": "number", "fact": fact, "value": value, "unit": unit, "period": period, "scope": scope,
            "evidence_pages": pages, "required": required, "_ex": _ex(pages, ex)}


def T(fact, period, scope, pages, ex, required=True):
    return {"type": "text", "fact": fact, "period": period, "scope": scope, "evidence_pages": pages,
            "required": required, "_ex": _ex(pages, ex)}


def R(fact, lo, hi, unit, period, scope, pages, ex, required=True):
    return {"type": "range", "fact": fact, "range": [lo, hi], "unit": unit, "period": period, "scope": scope,
            "evidence_pages": pages, "required": required, "_ex": _ex(pages, ex)}


def O(name, label, value, unit, period, pages):
    return {"name": name, "label": label, "value": value, "unit": unit, "period": period, "evidence_pages": pages}


def C(fact, operands, formula, expected, unit, period, scope, ex, required=True, tol=(0.5, 0.01)):
    pages = sorted({p for o in operands for p in o["evidence_pages"]})
    return {"type": "computed", "fact": fact, "operands": operands, "formula": formula, "expected": expected,
            "tolerance": {"abs": tol[0], "rel": tol[1]}, "unit": unit, "period": period, "scope": scope,
            "evidence_pages": pages, "required": required, "_ex": _ex(pages, ex)}


def Q(qid, company, group, category, difficulty, question, answer, start_page, facts, notes=""):
    """group : factuel | tableau | contexte | multi-hop | implicite | ambigue."""
    named = group not in ("implicite", "ambigue")
    ambiguous = group == "ambigue"
    return {"id": qid, "company": company, "company_in_question": named, "group": group,
            "category": category, "difficulty": difficulty,
            "expected": "clarify" if ambiguous else "answer", "near_topic": False,
            "question": question, "answer": answer, "start_page": start_page, "facts": facts,
            "notes": notes, "search": ""}


def U(qid, company, difficulty, question, search, near=False, notes=""):
    """Question sans réponse : `search` décrit la recherche faite dans le corpus."""
    return {"id": qid, "company": company, "company_in_question": True, "group": "sans-reponse",
            "category": "sans-reponse", "difficulty": difficulty, "expected": "abstain", "near_topic": near,
            "question": question, "answer": "Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.",
            "start_page": None, "facts": [], "notes": notes, "search": search}
