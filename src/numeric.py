"""Normalisation numerique v2 pour les controles de src/rag.py (option NUMERIC_CHECK=v2).

Corrige trois limites de la v1 (src/rag.numbers) :
1. separateurs de milliers : un ou plusieurs blancs entre groupes de chiffres, quelle que soit leur nature
   (espace, insecable U+00A0, fine insecable U+202F, U+2009, U+2007) : « 2  080 » -> 2080 ;
   un saut de ligne n'est jamais un separateur ;
2. ecriture anglaise : « 1,234,567.8 » ou « 1,234.5 » -> 1234567.8 / 1234.5 ; une virgule seule reste une
   decimale francaise (« 1,234 » -> 1.234) ;
3. conversions d'unites : un nombre peut etre prouve par le meme montant ecrit a une autre echelle (milliers,
   millions, milliards : 37 770 millions = 37 770 000 000 = 37,77 milliards) et un pourcentage par sa fraction
   calculee (0,6528 -> 65,28).
Le signe n'est pas lu (comme en v1) : « -45 », « (45) » et « 45 » donnent 45 ; le sens est verifie par le juge.
"""

from __future__ import annotations

import re

_MONTHS = "janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|septembre|octobre|novembre|décembre|decembre"
_DAY_OF_MONTH = re.compile(rf"\b\d{{1,2}}(?:er)?\s+(?={_MONTHS})", re.I)
_BLANK = r"[^\S\n]+"  # tout blanc sauf le saut de ligne
_SPACE_IN_NUMBER = re.compile(rf"(?<=\d){_BLANK}(?=\d{{3}}(?!\d))")
_ENGLISH = re.compile(r"\b\d{1,3}(?:,\d{3})+\.\d+\b|\b\d{1,3}(?:,\d{3}){2,}\b")
_NUMBER = re.compile(r"\d+(?:[.,]\d+)?")
SCALES = (1e3, 1e6, 1e9)


def canon(x: float) -> str:
    """Ecriture canonique d'un nombre : '2080', '0.85', '37.77'."""
    s = f"{x:.6f}".rstrip("0").rstrip(".")
    return s if s else "0"


def numbers(text: str) -> set[str]:
    """Nombres d'un texte, normalises comme en v1 ('7 177' -> '7177', '0,85' -> '0.85')."""
    t = _DAY_OF_MONTH.sub("", text)
    t = _ENGLISH.sub(lambda m: m.group(0).replace(",", ""), t)
    t = _SPACE_IN_NUMBER.sub("", t)
    return {canon(float(n.replace(",", "."))) for n in _NUMBER.findall(t)}


_SCALE_WORDS = re.compile(r"\b(?:milliers?|millions?|milliards?|Mds?|MUSD|bn|mn)\b|\b(?:k|M|Md)\s?(?:€|\$|EUR\b|USD\b)")


def has_scale(text: str) -> bool:
    """Le texte annonce une echelle (milliers, millions, milliards...) : une conversion est plausible."""
    return _SCALE_WORDS.search(text) is not None


def scaled(nums: set[str]) -> set[str]:
    """Le meme montant a une autre echelle : x ou / 1 000, 1 000 000, 1 000 000 000."""
    out = set()
    for n in nums:
        x = float(n)
        for s in SCALES:
            out |= {canon(x * s), canon(x / s)}
    return out


def percent(result: str) -> str:
    """Fraction calculee -> pourcentage : '0.6528' -> '65.28'."""
    return canon(round(float(result) * 100, 6))
