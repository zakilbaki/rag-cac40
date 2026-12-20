"""Report issuer detection and normalization for French financial queries."""

from __future__ import annotations

import re
import unicodedata

from .config import REPORTS

ALIASES: dict[str, list[str]] = {
    "BNP Paribas": ["bnp paribas", "bnp", "bnpp"],
    "TotalEnergies": ["totalenergies", "total energies"],
    "Schneider Electric": ["schneider electric", "schneider"],
    # Marques du groupe : une question sur Louis Vuitton ou Sephora porte sur le rapport LVMH.
    "LVMH": ["lvmh", "moet hennessy", "louis vuitton", "christian dior", "dior", "sephora", "tiffany", "hennessy"],
    "Safran": ["safran"],
}
assert set(ALIASES) == {r["company"] for r in REPORTS}, "un alias par societe du corpus"


def normalize(text: str) -> str:
    """Minuscules, sans accents, ponctuation remplacee par des espaces."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text).split())


_PATTERNS = [(c, re.compile(rf"\b{re.escape(normalize(a))}\b")) for c, aliases in ALIASES.items() for a in aliases]


def detect_companies(question: str) -> list[str]:
    q = normalize(question)
    first: dict[str, int] = {}
    for company, pat in _PATTERNS:
        m = pat.search(q)
        if m and m.start() < first.get(company, len(q) + 1):
            first[company] = m.start()
    return sorted(first, key=first.get)
