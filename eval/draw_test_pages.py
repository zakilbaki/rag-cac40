"""Tirage au hasard des pages de depart du jeu de test independant (docs/protocole_eval_finale.md).

Ne lit ni n'ecrit aucune question de test. Pages candidates : pages du PDF couvertes par au moins un chunk,
hors pages de preuve du dev et leurs voisines (+/- 1). Graine fixe : tirage reproductible.

    python -m eval.draw_test_pages
"""

from __future__ import annotations

import json
import random
from collections import defaultdict
from pathlib import Path

SEED = 20261214
PER_COMPANY = {"A, société nommée": 12, "A, sans société": 4, "réserve": 4}
PDF = {"BNP Paribas": "bnpparibas_2025.pdf", "LVMH": "lvmh_2025.pdf", "Safran": "safran_2025.pdf",
       "Schneider Electric": "schneider_2025.pdf", "TotalEnergies": "totalenergies_2025.pdf"}
OUT = Path("docs/test_pages_tirage.md")


def rows(path: str):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").split("\n") if l.strip()]


def main() -> None:
    pages = defaultdict(set)
    for c in rows("data/chunks.jsonl"):
        pages[c["company"]].update(c["pages"])
    dev = defaultdict(set)
    for f in ("eval/questions_claude.jsonl", "eval/questions_user.jsonl"):
        for q in rows(f):
            dev[q["company"]].update(q.get("pages") or [])
    for a in rows("eval/rag_annotations.jsonl"):
        for f in a["key_facts"]:
            dev[a["company"]].update(f.get("evidence_pages") or [])
    rng = random.Random(SEED)
    lines = [
        "# Tirage des pages de départ du jeu de test indépendant",
        "",
        f"Généré par `eval/draw_test_pages.py` (graine {SEED}). Protocole : `docs/protocole_eval_finale.md`.",
        "Numéros de page du PDF (ceux du lecteur), pas les folios imprimés. Pages exclues : celles du dev et leurs",
        "voisines. Une page sans matière (sommaire, illustration) se remplace par la première page de réserve.",
        "",
    ]
    for comp in sorted(PDF):
        cand = sorted(p for p in pages[comp] if not any(p + d in dev[comp] for d in (-1, 0, 1)))
        drawn = rng.sample(cand, sum(PER_COMPANY.values()))
        lines += [f"## {comp} (`data/pdfs/{PDF[comp]}`)", "",
                  f"{len(cand)} pages candidates sur {len(pages[comp])}.", "", "| Rôle | Pages |", "|---|---|"]
        i = 0
        for role, n in PER_COMPANY.items():
            lines.append(f"| {role} | {', '.join(map(str, drawn[i:i + n]))} |")
            i += n
        lines.append("")
    lines += [
        "## Saisie",
        "",
        "Une ligne JSON par question dans `eval/test_questions.jsonl` (à créer par vous). Les 20 questions sans réponse",
        "(4 par société, dont 5 en tout proches d'un sujet traité) ne partent pas d'une page : `pages` vide.",
        "",
        "```json",
        '{"id": "t-saf-01", "company": "Safran", "company_in_question": true, "category": "factuel", '
        '"expected": "answer", "question": "...", "answer": "...", "pages": [123]}',
        "```",
        "",
        "- `category` : factuel, tableau, contexte ou multi-hop (15 de chaque sur les 60 questions avec société nommée).",
        "- `expected` : answer, abstain (sans réponse) ou clarify (sans société, vraiment ambiguë).",
        "- Les faits clés sont proposés ensuite à partir des pages, puis validés par vous (`validated: true`).",
    ]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"-> {OUT}")


if __name__ == "__main__":
    main()
