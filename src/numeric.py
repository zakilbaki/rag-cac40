"""Normalize and verify financial numbers, units, and computed claims."""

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
