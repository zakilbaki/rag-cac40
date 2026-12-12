"""Controle des annotations RAG (eval/rag_annotations.jsonl), sans LLM.

1. structure : 200 lignes, memes ids que les questions de developpement, champs attendus ;
2. coherence : expected / key_facts / accept_clarify ;
3. preuves (si data/extracted/ est present) : chaque valeur d'un fait "number" figure sur
   une de ses evidence_pages ; les faits "computed" et les artefacts notes sont exclus.

    python -m eval.check_rag_annotations           # -> resume + liste des problemes
    python -m eval.check_rag_annotations --report  # -> docs/annotations_rag_relecture.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from src.rag import numbers

ROOT = Path(__file__).resolve().parent.parent
ANNOTATIONS = ROOT / "eval/rag_annotations.jsonl"
QUESTIONS = [ROOT / "eval/questions_claude.jsonl", ROOT / "eval/questions_user.jsonl"]
EXTRACTED = {"BNP Paribas": "bnpparibas", "LVMH": "lvmh", "Safran": "safran", "Schneider Electric": "schneider",
             "TotalEnergies": "totalenergies"}
ARTEFACTS = {("u-sch-20", "2472"), ("u-sch-17", "800")}  # valeurs coupees ou collees par l extraction PDF, verifiees a la main
FIELDS = {"id", "question", "company", "expected", "accepted_companies", "ambiguous", "accept_clarify",
          "company_in_question", "key_facts", "origin", "notes", "validated"}
FACT_FIELDS = {"fact", "type", "values", "unit", "period", "evidence_pages", "required"}


def load(path: Path = ANNOTATIONS) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def check_structure(rows: list[dict], question_ids: list[str]) -> list[str]:
    errors = []
    ids = [r["id"] for r in rows]
    if sorted(ids) != sorted(question_ids) or len(set(ids)) != len(ids):
        errors.append("ids differents des questions de developpement")
    for r in rows:
        missing = FIELDS - set(r)
        if missing:
            errors.append(f"{r['id']}: champs manquants {sorted(missing)}")
            continue
        if r["expected"] not in ("answer", "abstain"):
            errors.append(f"{r['id']}: expected invalide")
        if r["expected"] == "answer" and not any(f["required"] for f in r["key_facts"]):
            errors.append(f"{r['id']}: aucun fait requis")
        if r["expected"] == "abstain" and r["key_facts"]:
            errors.append(f"{r['id']}: question sans reponse avec des faits")
        if r["accept_clarify"] != r["ambiguous"] or (r["ambiguous"] and r["company_in_question"]):
            errors.append(f"{r['id']}: accept_clarify/ambiguous incoherents")
        for f in r["key_facts"]:
            if FACT_FIELDS - set(f) or f["type"] not in ("number", "text", "computed"):
                errors.append(f"{r['id']}: fait mal forme : {f.get('fact', '')[:50]}")
            elif f["type"] in ("number", "computed") and not f["values"]:
                errors.append(f"{r['id']}: fait chiffre sans valeur : {f['fact'][:50]}")
            elif not f["evidence_pages"]:
                errors.append(f"{r['id']}: fait sans page de preuve : {f['fact'][:50]}")
    return errors


def _found(value: str, text: str, nums: set[str]) -> bool:
    """Valeur normalisee ('12858', '0.85') presente dans le texte d'une page, avec ou sans espace des milliers."""
    if value in nums:
        return True
    ip, _, dec = value.partition(".")
    groups = re.sub(r"(?<=\d)(?=(\d{3})+$)", " ", ip).split(" ")
    pat = r"[\s  ]?".join(map(re.escape, groups)) + (r"[,.]" + dec if dec else "")
    return re.search(r"(?<![\d,.])(?<!\d[\s\u00a0\u202f])" + pat + r"(?![\d]|[,.]\d)", text) is not None


def check_evidence(rows: list[dict]) -> list[str] | None:
    folder = ROOT / "data/extracted"
    if not folder.exists():
        return None
    pages = {}
    for company, stem in EXTRACTED.items():
        for line in (folder / f"{stem}_2025.jsonl").open(encoding="utf-8"):
            d = json.loads(line)
            text = d["text"] + " " + " ".join(d["tables"]) + " " + (d.get("ocr") or "")
            pages[(company, d["page"])] = (text, numbers(text))
    errors = []
    for r in rows:
        for f in r["key_facts"]:
            if f["type"] != "number":
                continue
            for v in f["values"]:
                if (r["id"], v) in ARTEFACTS:
                    continue
                if not any(_found(v, *pages.get((r["company"], p), ("", set()))) for p in f["evidence_pages"]):
                    errors.append(f"{r['id']}: {v} absent des pages {f['evidence_pages']} ({f['fact'][:50]})")
    return errors


def report(rows: list[dict]) -> str:
    L = ["# Annotations RAG : document de relecture", "",
         "Généré par `python -m eval.check_rag_annotations --report` à partir de `eval/rag_annotations.jsonl`.",
         "Légende : **R** fait requis, *o* optionnel ; `calcul` = valeur calculée ; ⚠ = note à vérifier en priorité.", ""]
    groups = [("Questions sans réponse (22)", [r for r in rows if r["expected"] == "abstain"]),
              ("Réponses existantes découpées (98)", [r for r in rows if r["origin"] == "existing"]),
              ("Faits proposés (80)", [r for r in rows if r["origin"] == "proposed"])]
    for title, part in groups:
        L += [f"## {title}", ""]
        for r in part:
            tags = [r["company"]] + (["ambiguë → clarification acceptée"] if r["ambiguous"] else []) + \
                   (["société non nommée, non ambiguë"] if not r["company_in_question"] and not r["ambiguous"] else [])
            L.append(f"**{r['id']}** ({', '.join(tags)}) : {r['question']}  ")
            if r.get("reference_answer"):
                L.append(f"Réponse existante : {r['reference_answer']}  ")
            for f in r["key_facts"]:
                req = "R" if f["required"] else "o"
                kind = " `calcul`" if f["type"] == "computed" else ""
                period = f" — {f['period']}" if f["period"] else ""
                L.append(f"- [{req}] {f['fact']}{kind}{period} (p. {', '.join(map(str, f['evidence_pages']))})")
            if r["notes"]:
                L.append(f"- ⚠ {r['notes']}" if r["expected"] == "answer" else f"- {r['notes']}")
            L.append("")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()
    rows = load()
    qids = [json.loads(line)["id"] for path in QUESTIONS for line in path.open(encoding="utf-8")]
    errors = check_structure(rows, qids)
    ev = check_evidence(rows)
    errors += ev or []
    n_facts = sum(len(r["key_facts"]) for r in rows)
    print(f"{len(rows)} questions, {n_facts} faits, {sum(r['validated'] for r in rows)} validees ; "
          f"preuves {'non verifiees (data/extracted absent)' if ev is None else 'verifiees'}")
    print("\n".join(errors) if errors else "aucun probleme")
    if args.report:
        out = ROOT / "docs/annotations_rag_relecture.md"
        out.write_text(report(rows), encoding="utf-8")
        print(f"-> {out.relative_to(ROOT)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
