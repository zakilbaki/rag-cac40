"""Indices de societe dans la question, sans LLM, independants des extraits recuperes.

Un terme de la question (mot de 4 lettres ou plus, ou paire de mots consecutifs, hors mots vides) est un indice
pour une societe s'il apparait dans au moins CUE_MIN_DF chunks de son document et dans aucun chunk des autres
documents : « Global Banking » -> BNP Paribas, « moteurs LEAP » -> Safran, « Maisons » non (present ailleurs).
Le vocabulaire vient de tout le corpus (data/chunks.jsonl), pas des extraits de la question : il ne depend pas
du retrieval.

Mesure sur les 53 questions de developpement sans societe citee (seuil 5) : bonne societe pour 22 des
25 questions non ambigues, jamais la mauvaise ; mais un indice unique pour 8 des 28 questions ambigues.
Un indice seul ne suffit donc pas a desambiguiser : le graphe le croise avec les affirmations verifiees
(src/graph.py, noeud clarifier).

    question_cues("Quel est le résultat avant impôt de Global Banking ?")  -> {"BNP Paribas": ["global banking", ...]}
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from functools import lru_cache

from .companies import normalize
from .config import CHUNKS_PATH

CUE_MIN_DF = 5
STOP = set("""dans pour avec entre quel quelle quels quelles comment combien sont leur leurs cette ces depuis selon
plus moins total groupe annee exercice montant part evolution niveau principaux principales societe entreprise ainsi
aussi apres avant elle elles ils sont etre avoir quoi dont votre notre""".split())


def terms(text: str) -> set[str]:
    words = [w for w in normalize(text).split() if len(w) >= 4 and w not in STOP and not w.isdigit()]
    return set(words) | {f"{a} {b}" for a, b in zip(words, words[1:])}


@lru_cache(maxsize=1)
def vocabulary(path=CHUNKS_PATH) -> dict[str, Counter]:
    """terme -> nombre de chunks par societe."""
    df: dict[str, Counter] = defaultdict(Counter)
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            c = json.loads(line)
            for t in terms(c["text"]):
                df[t][c["company"]] += 1
    return dict(df)


def question_cues(question: str, df: dict[str, Counter] | None = None, min_df: int = CUE_MIN_DF) -> dict[str, list[str]]:
    """Societe -> termes de la question propres a son document."""
    df = vocabulary() if df is None else df
    out: dict[str, list[str]] = {}
    for t in sorted(terms(question)):
        counts = df.get(t)
        if counts and len(counts) == 1 and sum(counts.values()) >= min_df:
            out.setdefault(next(iter(counts)), []).append(t)
    return out
