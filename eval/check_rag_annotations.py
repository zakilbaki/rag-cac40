"""Controle des annotations RAG (eval/rag_annotations.jsonl), sans LLM.

Un fait = une seule information (fait atomique), de l'un de ces types :
- number   : une valeur signee ("value"), avec unite, periode et perimetre ;
- range    : une fourchette ("range": [bas, haut]), par exemple un objectif « de 7 a 10 % » ;
- computed : un calcul ; "operands" (nom, libelle, valeur, unite, periode, pages), "formula"
             (sur les noms a, b, ...), "expected" et "tolerance" {"abs", "rel"} ;
- text     : une information sans chiffre a comparer.

Controles :
1. structure : 200 lignes, memes ids que les questions de developpement, champs attendus ;
2. coherence : expected / key_facts / ambiguous / accept_clarify ; chaque formule redonne
   le resultat attendu, a la tolerance pres ;
3. preuves (si data/extracted/ est present) : chaque valeur (number, range, operandes)
   figure sur une de ses pages de preuve. Les quelques valeurs coupees ou ecrites en lettres
   dans le PDF (ARTEFACTS) ont ete verifiees a la main.

    python -m eval.check_rag_annotations           # -> resume + liste des problemes
    python -m eval.check_rag_annotations --report  # -> docs/annotations_rag_relecture.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from src.rag import evaluate, numbers

ROOT = Path(__file__).resolve().parent.parent
ANNOTATIONS = ROOT / "eval/rag_annotations.jsonl"
QUESTIONS = [ROOT / "eval/questions_claude.jsonl", ROOT / "eval/questions_user.jsonl"]
# jeu de test independant (docs/protocole_eval_finale.md) : relu, jamais utilise pour developper
TEST_ANNOTATIONS = ROOT / "question/test_annotations.jsonl"
TEST_QUESTIONS = [ROOT / "question/test_questions.jsonl"]
# valeurs de "validated" qui autorisent une evaluation : reference de developpement, ou validation humaine (test).
# Une verification par un autre LLM n'est jamais une validation humaine.
VALIDATED = ("dev_reference", True)
EXTRACTED = {"BNP Paribas": "bnpparibas", "LVMH": "lvmh", "Safran": "safran", "Schneider Electric": "schneider",
             "TotalEnergies": "totalenergies"}
# valeurs coupees, collees ou ecrites en lettres dans le PDF, verifiees a la main (voir les notes)
ARTEFACTS = {("bnp-12", "8"), ("u-sch-20", "2472"), ("u-sch-17", "800"), ("u-lvmh-04", "29"), ("u-lvmh-04", "18"),
             ("u-lvmh-04", "4"), ("u-lvmh-04", "3")}
FIELDS = {"id", "question", "company", "expected", "accepted_companies", "ambiguous", "accept_clarify",
          "company_in_question", "key_facts", "origin", "notes", "validated"}
COMMON = {"id", "type", "fact", "period", "scope", "evidence_pages", "required"}
BY_TYPE = {"number": {"value", "unit"}, "range": {"range", "unit"}, "text": set(),
           "computed": {"operands", "formula", "expected", "tolerance", "unit"}}


def load(path: Path = ANNOTATIONS) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def formula_value(fact: dict) -> float:
    """Evalue la formule d'un fait calcule avec ses operandes (evaluateur sur de src.rag)."""
    values = {o["name"]: o["value"] for o in fact["operands"]}
    return evaluate(re.sub(r"\b([a-z])\b", lambda m: f"({values[m.group(1)]})", fact["formula"]))


def within(x: float, expected: float, tol: dict) -> bool:
    return abs(x - expected) <= max(tol["abs"], tol["rel"] * abs(expected))


def check_fact(qid: str, f: dict) -> list[str]:
    need = COMMON | BY_TYPE.get(f.get("type"), set())
    if f.get("type") not in BY_TYPE or need - set(f):
        return [f"{qid}: fait mal forme : {f.get('fact', '')[:50]}"]
    errors = []
    if not f["evidence_pages"]:
        errors.append(f"{f['id']}: aucune page de preuve")
    if f["type"] == "number" and not re.fullmatch(r"-?\d+(\.\d+)?", f["value"]):
        errors.append(f"{f['id']}: valeur non normalisee {f['value']!r}")
    if f["type"] == "range" and not float(f["range"][0]) <= float(f["range"][1]):
        errors.append(f"{f['id']}: fourchette inversee")
    if f["type"] == "computed":
        if {o["name"] for o in f["operands"]} != set(re.findall(r"\b([a-z])\b", f["formula"])):
            errors.append(f"{f['id']}: operandes et formule ne correspondent pas")
        elif not within(formula_value(f), float(f["expected"]), f["tolerance"]):
            errors.append(f"{f['id']}: {f['formula']} = {formula_value(f):.3f}, attendu {f['expected']}")
    return errors


def check_structure(rows: list[dict], question_ids: list[str]) -> list[str]:
    errors = []
    ids = [r["id"] for r in rows]
    if sorted(ids) != sorted(question_ids) or len(set(ids)) != len(ids):
        errors.append("ids differents de ceux du fichier de questions")
    for r in rows:
        missing = FIELDS - set(r)
        if missing:
            errors.append(f"{r['id']}: champs manquants {sorted(missing)}")
            continue
        if r["expected"] not in ("answer", "abstain"):
            errors.append(f"{r['id']}: expected invalide")
        if r["expected"] == "answer" and not any(f.get("required") for f in r["key_facts"]):
            errors.append(f"{r['id']}: aucun fait requis")
        if r["expected"] == "abstain" and r["key_facts"]:
            errors.append(f"{r['id']}: question sans reponse avec des faits")
        if r["accept_clarify"] != r["ambiguous"] or (r["ambiguous"] and r["company_in_question"]):
            errors.append(f"{r['id']}: accept_clarify/ambiguous incoherents")
        fids = [f.get("id") for f in r["key_facts"]]
        if fids != [f"{r['id']}#{i}" for i in range(1, len(fids) + 1)]:
            errors.append(f"{r['id']}: ids de faits non sequentiels")
        for f in r["key_facts"]:
            errors += check_fact(r["id"], f)
    return errors


def _found(value: str, text: str, nums: set[str]) -> bool:
    """Valeur normalisee ('12858', '0.85') presente dans le texte d'une page, avec ou sans espace des milliers."""
    if value in nums:
        return True
    ip, _, dec = value.partition(".")
    groups = re.sub(r"(?<=\d)(?=(\d{3})+$)", " ", ip).split(" ")
    pat = r"[\s  ]?".join(map(re.escape, groups)) + (r"[,.]" + dec if dec else "")
    return re.search(r"(?<![\d,.])(?<!\d[\s  ])" + pat + r"(?![\d]|[,.]\d)", text) is not None


def load_pages() -> dict:
    """(societe, page du PDF) -> (texte, nombres normalises) ; vide si data/extracted/ est absent (CI)."""
    folder = ROOT / "data/extracted"
    pages = {}
    if not folder.exists():
        return pages
    for company, stem in EXTRACTED.items():
        for line in (folder / f"{stem}_2025.jsonl").open(encoding="utf-8"):
            d = json.loads(line)
            text = d["text"] + " " + " ".join(d["tables"]) + " " + (d.get("ocr") or "")
            pages[(company, d["page"])] = (text, numbers(text))
    return pages


def fact_values(f: dict) -> list[tuple[str, list[int]]]:
    """(valeur sans signe, pages ou la chercher) pour chaque chiffre a prouver."""
    if f["type"] == "number":
        return [(f["value"].lstrip("-"), f["evidence_pages"])]
    if f["type"] == "range":
        return [(v.lstrip("-"), f["evidence_pages"]) for v in f["range"]]
    if f["type"] == "computed":
        return [(o["value"].lstrip("-"), o["evidence_pages"]) for o in f["operands"]]
    return []


def check_evidence(rows: list[dict]) -> list[str] | None:
    pages = load_pages()
    if not pages:
        return None
    errors = []
    for r in rows:
        for f in r["key_facts"]:
            for v, where in fact_values(f):
                if (r["id"], v) in ARTEFACTS:
                    continue
                if not any(_found(v, *pages.get((r["company"], p), ("", set()))) for p in where):
                    errors.append(f"{f['id']}: {v} absent des pages {where} ({f['fact'][:50]})")
    return errors


def describe(f: dict) -> str:
    sign = lambda v: v.replace(".", ",")
    if f["type"] == "number":
        what = f"**{sign(f['value'])} {f['unit']}**"
    elif f["type"] == "range":
        what = f"**{sign(f['range'][0])} à {sign(f['range'][1])} {f['unit']}**"
    elif f["type"] == "computed":
        ops = ", ".join(f"{o['name']} = {sign(o['value'])} {o['unit']} ({o['label']}, {o['period']})" for o in f["operands"])
        what = (f"`calcul` {f['formula']} = **{sign(f['expected'])} {f['unit']}** "
                f"(tolérance ±max({f['tolerance']['abs']:g} ; {f['tolerance']['rel']:.0%})) ; {ops}")
    else:
        what = ""
    ctx = " ; ".join(x for x in (f["period"], f["scope"]) if x)
    return f"{f['fact']}" + (f" : {what}" if what else "") + (f" — {ctx}" if ctx else "")


def report(rows: list[dict]) -> str:
    L = ["# Annotations RAG : document de relecture", "",
         "Généré par `python -m eval.check_rag_annotations --report` à partir de `eval/rag_annotations.jsonl`.",
         "Légende : **R** fait requis, *o* optionnel ; valeurs signées ; pages = index du PDF (pas le numéro imprimé).",
         "« Vérifié visuellement » : valeur contrôlée sur le rendu de la page du PDF.",
         "Statut : validées par l'utilisateur comme **référence de développement** (`validated: \"dev_reference\"`), "
         "sous réserve des limites documentaires. Elles **ne sont pas intégralement vérifiées par un humain** : "
         "faits proposés à partir du texte, contrôle automatique des valeurs, vérification visuelle des seuls cas incertains.", ""]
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
                L.append(f"- [{'R' if f['required'] else 'o'}] {describe(f)} (p. {', '.join(map(str, f['evidence_pages']))})")
            if r["notes"]:
                L.append(f"- Note : {r['notes']}")
            L.append("")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--test", action="store_true", help="jeu de test independant (question/) au lieu du dev")
    args = ap.parse_args()
    rows = load(TEST_ANNOTATIONS if args.test else ANNOTATIONS)
    qids = [json.loads(line)["id"] for path in (TEST_QUESTIONS if args.test else QUESTIONS)
            for line in path.open(encoding="utf-8")]
    errors = check_structure(rows, qids)
    ev = check_evidence(rows)
    errors += ev or []
    facts = [f for r in rows for f in r["key_facts"]]
    kinds = {t: sum(f["type"] == t for f in facts) for t in BY_TYPE}
    print(f"{len(rows)} questions, {len(facts)} faits {kinds}, {sum(r['ambiguous'] for r in rows)} ambigues, "
          f"{sum(r['validated'] == 'dev_reference' for r in rows)} validees comme reference de developpement, "
          f"{sum(r['validated'] is True for r in rows)} validees par un humain ; "
          f"preuves {'non verifiees (data/extracted absent)' if ev is None else 'verifiees'}")
    print("\n".join(errors) if errors else "aucun probleme")
    if args.report and not args.test:
        out = ROOT / "docs/annotations_rag_relecture.md"
        out.write_text(report(rows), encoding="utf-8")
        print(f"-> {out.relative_to(ROOT)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
