"""Construit les quatre livrables du jeu de test indépendant et lance les contrôles.

    .venv/bin/python question/test_set_build/build.py

Lit : q_*.py (source des questions), data/pdfs/ (preuves), docs/test_pages_tirage.md et,
pour la seule détection de doublons, les questions de développement et leurs paraphrases.
N'importe ni n'exécute la pipeline RAG ; ne lit ni chunks, ni index, ni résultats.

Ne réécrit rien si une annotation a déjà été validée (validated différent de false).
"""

from __future__ import annotations

import ast
import json
import math
import operator
import re
import runpy
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from alt_pages import ALT_FACTS, ALT_VALUES  # noqa: E402
from common import PDF  # noqa: E402

OUT_QUESTIONS = ROOT / "question/test_questions.jsonl"
OUT_ANNOTATIONS = ROOT / "question/test_annotations.jsonl"
OUT_REVIEW = ROOT / "question/test_set_review.md"
OUT_REPORT = ROOT / "question/test_set_quality_report.md"
DEV = ["eval/questions_claude.jsonl", "eval/questions_user.jsonl"]
PARAPHRASES = "eval/questions_paraphrases.jsonl"

KEYS = {"bnp": "BNP Paribas", "lvmh": "LVMH", "saf": "Safran", "sch": "Schneider Electric", "tte": "TotalEnergies"}
PREFIX = {"BNP Paribas": "bnp", "LVMH": "lvmh", "Safran": "saf", "Schneider Electric": "sch", "TotalEnergies": "tte"}
ALIASES = {"BNP Paribas": "bnp", "LVMH": "lvmh", "Safran": "safran", "Schneider Electric": "schneider",
           "TotalEnergies": "totalenergies"}
QUOTAS = {"factuel": 3, "tableau": 3, "contexte": 3, "multi-hop": 3, "implicite": 2, "ambigue": 2, "sans-reponse": 4}
LEVELS = ("factuel", "tableau", "contexte", "multi-hop")
GROUP_LABEL = {"factuel": "factuelle", "tableau": "lecture de tableau", "contexte": "compréhension contextuelle",
               "multi-hop": "multi-hop", "implicite": "société implicite", "ambigue": "ambiguë",
               "sans-reponse": "sans réponse"}
BEHAVIOUR = {"answer": "répondre", "clarify": "demander de quelle société il s'agit", "abstain": "s'abstenir"}

# pages tirées sans matière utilisable : (société, page tirée, page de réserve, question, motif)
SUBSTITUTIONS = [
    ("LVMH", 492, 149, "t-lvmh-10", "page de coordonnées de contact (4 lignes)"),
    ("LVMH", 481, 427, "t-lvmh-16", "page de titre de chapitre et sommaire"),
    ("TotalEnergies", 544, 314, "t-tte-16",
     "liste nominative de filiales consolidées, entièrement propre à TotalEnergies, donc impropre à une question "
     "ambiguë ; **écart à la règle écrite** (« page sans matière ») à approuver"),
]

# points à regarder en priorité (champ « uncertain » des annotations)
UNCERTAIN = {
    "t-bnp-12": "La p. 76 présente la nouvelle enveloppe comme une proposition à l'AG ; le vote n'y est pas rapporté, "
                "la question dit donc « proposée ».",
    "t-bnp-17": "La p. 795 donne des positions relatives (62 % des 13 entités au niveau ou au-dessus de leur marché) "
                "mais aucun score : l'abstention est attendue, une réponse partielle prudente serait discutable.",
    "t-lvmh-15": "Ambiguïté moins nette que les autres : « postes de responsabilité » est la formule de LVMH ; "
                 "les autres sociétés ont des objectifs comparables sous d'autres intitulés.",
    "t-saf-01": "La page de départ tirée (534) est un glossaire : à confirmer qu'elle a assez de matière.",
    "t-sch-09": "Le PDF se contredit sur le numéro de la résolution qui porte le plafond de 2 % : la 19e aux "
                "p. 618-619 (retenue), la 20e dans le rapport des commissaires aux comptes (p. 625).",
    "t-tte-15": "Ambiguïté plus faible : surtout entre industriels (TotalEnergies, Safran, LVMH).",
    "t-tte-16": "Page de réserve 314 substituée à la page 544 (à approuver).",
    "t-tte-17": "La p. 113 et la p. 126 donnent des volumes contractuels (800 kt puis jusqu'à 1,5 Mt), pas les "
                "livraisons 2025 : l'abstention est attendue.",
}

# paires jugées proches mais distinctes après lecture (similarité >= 0,45)
REVIEWED_PAIRS = {
    ("t-saf-08", "u-bnp-07"): "Autre société, autre demande : conclusion des vérificateurs contre liste des sujets matériels.",
    ("t-tte-04", "tte-10"): "Même provision, autre information : évolution du montant contre taux d'actualisation.",
}

# questions écartées au contrôle des doublons ou de l'absence, puis remplacées
REPLACED = [
    ("t-bnp-18", "Quel était en 2025 le montant moyen d'un crédit immobilier accordé par BNP Paribas en France ?",
     "gabarit proche de bnp-17 (taux d'un prêt immobilier)"),
    ("t-lvmh-04", "Comment la dette financière nette de LVMH a-t-elle évolué sur les trois derniers exercices, et de "
                  "combien a-t-elle reculé au total ?", "recoupait u-lvmh-19 (évolution de la dette nette)"),
    ("t-lvmh-07", "Comment le Conseil d'administration de LVMH s'organise-t-il pour suivre les enjeux de durabilité ?",
     "recoupait u-lvmh-05 (les trois comités du Conseil)"),
    ("t-lvmh-19", "Quel est le salaire d'embauche moyen d'un conseiller de vente chez Sephora en France ?",
     "même gabarit que bnp-20 et sch-20 (salaire d'embauche)"),
    ("t-lvmh-20", "Combien d'abonnés la marque Louis Vuitton comptait-elle sur Instagram fin 2025 ?",
     "paraphrase de lvmh-19 (abonnés Instagram de Dior)"),
    ("t-saf-18", "Quel salaire mensuel moyen Safran verse-t-il à ses opérateurs de production au Maroc ?",
     "même gabarit que les questions de salaire du développement"),
    ("t-sch-17", "Combien de collaborateurs de Schneider Electric ont suivi un parcours de la « Quality Academy » en 2025 ?",
     "même gabarit que bnp-14 (Sustainability Academy)"),
    ("t-sch-17", "Avec combien de fournisseurs Schneider Electric a-t-il mis fin à la relation commerciale en 2025 pour "
                 "non-conformité grave ?", "premier remplacement rejeté : la réponse figure p. 227 (quatre relations)"),
    ("t-sch-18", "Quel est le salaire moyen d'un opérateur de l'usine Schneider Electric du Vaudreuil ?",
     "même gabarit que les questions de salaire du développement"),
    ("t-sch-19", "Combien d'abonnés la page LinkedIn de Schneider Electric comptait-elle à fin 2025 ?",
     "même gabarit que les questions d'abonnés (lvmh-19, tte-18)"),
    ("t-sch-20", "Combien de bornes de recharge pour véhicules électriques Schneider Electric a-t-il vendues en France "
                 "en 2025 ?", "gabarit proche de sch-17 (voitures électriques vendues)"),
]

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


# ---------------------------------------------------------------- sources

def load_questions() -> list[dict]:
    qs = [q for k in KEYS for q in runpy.run_path(str(HERE / f"q_{k}.py"))["QUESTIONS"]]
    for q in qs:
        add_alternates(q)
    return qs


def add_alternates(q: dict) -> None:
    """Ajoute à evidence_pages les autres pages donnant la même information (alt_pages.py)."""
    values = ALT_VALUES.get(q["id"], {})
    for i, f in enumerate(q["facts"], 1):
        f["_primary"] = list(f["evidence_pages"])
        extra = set(ALT_FACTS.get(f"{q['id']}#{i}", []))
        if f["type"] == "computed":
            for o in f["operands"]:
                o["evidence_pages"] = sorted(set(o["evidence_pages"]) | set(values.get(o["value"], [])))
            f["evidence_pages"] = sorted({p for o in f["operands"] for p in o["evidence_pages"]})
        else:
            if f["type"] == "number":
                extra |= set(values.get(f["value"], []))
            f["evidence_pages"] = sorted(set(f["evidence_pages"]) | extra)


def check_alternates(qs: list[dict], pdfs: "Pdfs") -> None:
    """Chaque page alternative existe et contient bien la valeur annoncée."""
    by_id = {q["id"]: q for q in qs}
    for qid, values in ALT_VALUES.items():
        q = by_id[qid]
        known = {f.get("value") for f in q["facts"]} | {o["value"] for f in q["facts"] for o in f.get("operands", [])}
        for value, pages in values.items():
            if value not in known:
                fail(f"{qid}: valeur alternative {value} sans fait correspondant")
            for p in pages:
                if not 1 <= p <= pdfs.count(q["company"]) or not found(value.lstrip("-"), pdfs.cells(q["company"], p)):
                    fail(f"{qid}: page alternative {p} sans la valeur {value}")
    for fid, pages in ALT_FACTS.items():
        qid, i = fid.split("#")
        q = by_id[qid]
        if int(i) > len(q["facts"]) or any(not 1 <= p <= pdfs.count(q["company"]) for p in pages):
            fail(f"{fid}: page alternative invalide")


class Pdfs:
    def __init__(self) -> None:
        self.docs = {c: pymupdf.open(ROOT / "data/pdfs" / f) for c, f in PDF.items()}
        self.cache: dict = {}

    def count(self, company: str) -> int:
        return self.docs[company].page_count

    def text(self, company: str, page: int, layout: bool = False) -> str:
        key = (company, page, layout)
        if key not in self.cache:
            t = self.docs[company][page - 1].get_text("text", sort=layout)
            self.cache[key] = unicodedata.normalize("NFKC", t)
        return self.cache[key]

    def cells(self, company: str, page: int) -> str:
        """Texte des deux ordres de lecture, cellules séparées pour ne pas coller les nombres voisins."""
        raw = self.text(company, page).replace("\n", " | ")
        lay = re.sub(r" {2,}", " | ", self.text(company, page, True)).replace("\n", " | ")
        return raw + " | " + lay


def norm(t: str) -> str:
    t = unicodedata.normalize("NFKC", t).replace("­", "").replace("‑", "-").replace("‐", "-")
    return re.sub(r"\s+", " ", t.replace("’", "'")).strip().lower()


def found(value: str, text: str) -> bool:
    """Même règle que eval/check_rag_annotations.py : valeur normalisée, avec ou sans séparateur de milliers."""
    ip, _, dec = value.partition(".")
    groups = re.sub(r"(?<=\d)(?=(\d{3})+$)", " ", ip).split(" ")
    pat = r"\s?".join(map(re.escape, groups)) + (r"[,.]" + dec if dec else "")
    return re.search(r"(?<![\d,.])(?<!\d )" + pat + r"(?![\d]|[,.]\d)", text) is not None


def canon(value: str) -> str:
    v = value.replace(" ", "").replace(",", ".").lstrip("-")
    if "." in v:
        v = v.rstrip("0").rstrip(".")
    return v


NUMBER = re.compile(r"(?<![\w,.])\d{1,3}(?: \d{3})+(?:,\d+)?(?!\d)|(?<![\d,.])\d+(?:,\d+)?")


def evaluate(expr: str) -> float:
    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}

    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return float(n.value)
        if isinstance(n, ast.BinOp) and type(n.op) in ops:
            return ops[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -ev(n.operand)
        raise ValueError("opération non autorisée")

    return ev(ast.parse(expr, mode="eval").body)


# ---------------------------------------------------------------- construction

def evidence_pages(q: dict) -> list[int]:
    return sorted({p for f in q["facts"] for p in f["evidence_pages"]})


def question_row(q: dict) -> dict:
    return {"id": q["id"], "company": q["company"], "company_in_question": q["company_in_question"],
            "category": q["category"], "expected": q["expected"], "question": q["question"],
            "answer": q["answer"], "pages": evidence_pages(q), "group": q["group"],
            "difficulty": q["difficulty"], "near_topic": q["near_topic"]}


FACT_ORDER = ["id", "type", "fact", "value", "range", "operands", "formula", "expected", "tolerance", "unit",
              "period", "scope", "evidence_pages", "required"]


def annotation_row(q: dict) -> dict:
    unanswerable = q["group"] == "sans-reponse"
    ambiguous = q["group"] == "ambigue"
    facts = []
    for i, f in enumerate(q["facts"], 1):
        d = {"id": f"{q['id']}#{i}", **{k: v for k, v in f.items() if not k.startswith("_")}}
        facts.append({k: d[k] for k in FACT_ORDER if k in d})
    if unanswerable:
        notes = " ".join(x for x in ("Absence vérifiée par recherche textuelle automatique, non par un humain.",
                                     q["search"], q["notes"]) if x)
    else:
        notes = q["notes"]
    if ambiguous:
        notes = ("Jeu de test : comportement attendu « clarify » ; les faits portent sur la société de la page "
                 "tirée, à utiliser si le système répond pour elle en la nommant. " + notes)
    row = {"id": q["id"], "question": q["question"], "company": q["company"],
           "level": None if unanswerable else q["category"],
           "company_in_question": q["company_in_question"], "ambiguous": ambiguous, "accept_clarify": ambiguous,
           "expected": "abstain" if unanswerable else "answer", "accepted_companies": [q["company"]],
           "key_facts": facts, "origin": "verified_unanswerable" if unanswerable else "proposed",
           "reference_answer": None if unanswerable else q["answer"], "notes": notes, "validated": False}
    if q["id"] in UNCERTAIN:
        row["uncertain"] = True
    return row


# ---------------------------------------------------------------- similarité (doublons)

STOP = set("le la les de des du d l un une et en a au aux pour par sur dans est ce se son sa ses qu que qui quel quelle "
           "quels quelles combien comment pourquoi elle il ils elles ont avait ete etre sont fin 2025 2024 entre avec "
           "plus ou y t".split())
NAMES = {"bnp", "paribas", "lvmh", "safran", "schneider", "electric", "totalenergies", "groupe", "societe"}


def simple(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def words(s: str) -> list[str]:
    return [w[:6] for w in simple(s).split() if w not in STOP and w not in NAMES and len(w) > 1]


def grams(s: str) -> list[str]:
    t = " ".join(w for w in simple(s).split() if w not in NAMES)
    return [t[i:i + 4] for i in range(len(t) - 3)]


def vectorizer(corpus: list[str], tok):
    df = Counter()
    for s in corpus:
        df.update(set(tok(s)))
    n = len(corpus)

    def vec(s):
        v = {t: f * math.log((n + 1) / (df[t] + 1)) for t, f in Counter(tok(s)).items()}
        size = math.sqrt(sum(x * x for x in v.values())) or 1
        return {t: x / size for t, x in v.items()}

    return vec


def cosine(a: dict, b: dict) -> float:
    return sum(x * b.get(t, 0) for t, x in a.items())


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").split("\n") if line.strip()]


def similarity(qrows: list[dict]) -> dict:
    dev = [r for f in DEV for r in read_jsonl(ROOT / f)]
    para = read_jsonl(ROOT / PARAPHRASES)
    others = [(r["id"], r["question"]) for r in dev] + [(r["id"], r["question"]) for r in para]
    corpus = [q["question"] for q in qrows] + [t for _, t in others]
    vw, vg = vectorizer(corpus, words), vectorizer(corpus, grams)
    ov = [(i, t, vw(t), vg(t)) for i, t in others]
    mine = [(q["id"], q["question"], vw(q["question"]), vg(q["question"])) for q in qrows]
    score = lambda a, b, c, d: 0.5 * cosine(a, c) + 0.5 * cosine(b, d)
    pairs: dict = {}
    for qid, text, a, b in mine:
        for oid, other, c, d in ov:
            s = score(a, b, c, d)
            if simple(text) == simple(other):
                fail(f"{qid}: doublon exact de {oid}")
            key = (qid, oid)
            if s >= 0.45 and s > pairs.get(key, (0, ""))[0]:
                pairs[key] = (s, other)
    best_dev = max(score(a, b, c, d) for _, _, a, b in mine for _, _, c, d in ov)
    best_internal = max((score(a, b, c, d), i, j) for n, (i, _, a, b) in enumerate(mine) for j, _, c, d in mine[n + 1:])
    for (qid, oid), (s, other) in pairs.items():
        if s >= 0.75:
            fail(f"{qid}: paraphrase probable de {oid} ({s:.2f})")
        elif (qid, oid) not in REVIEWED_PAIRS:
            fail(f"{qid}: proche de {oid} ({s:.2f}) sans justification : {other}")
    if best_internal[0] >= 0.75 or len({simple(q["question"]) for q in qrows}) != len(qrows):
        fail(f"doublon interne au jeu de test : {best_internal}")
    return {"pairs": pairs, "max_dev": best_dev, "internal": best_internal, "n_dev": len(dev), "n_para": len(para)}


# ---------------------------------------------------------------- contrôles

def tirage() -> dict:
    out = {}
    md = (ROOT / "docs/test_pages_tirage.md").read_text(encoding="utf-8")
    for section in re.split(r"^## ", md, flags=re.M)[1:]:
        company = section.split(" (")[0].strip()
        if company not in PDF:
            continue
        roles = {}
        for role, key in (("A, société nommée", "named"), ("A, sans société", "unnamed"), ("réserve", "reserve")):
            line = re.search(rf"^\| {role} \| ([\d, ]+) \|", section, re.M).group(1)
            roles[key] = [int(x) for x in line.split(",")]
        out[company] = roles
    return out


def check_quotas(qs: list[dict]) -> None:
    if len(qs) != 100:
        fail(f"{len(qs)} questions au lieu de 100")
    ids = [q["id"] for q in qs]
    if len(set(ids)) != len(ids):
        fail("identifiants non uniques")
    for company in PDF:
        mine = [q for q in qs if q["company"] == company]
        got = Counter(q["group"] for q in mine)
        if dict(got) != QUOTAS:
            fail(f"{company}: quotas {dict(got)}")
        expected_ids = [f"t-{PREFIX[company]}-{i:02d}" for i in range(1, 21)]
        if [q["id"] for q in mine] != expected_ids:
            fail(f"{company}: identifiants {[q['id'] for q in mine]}")
        if sum(q["near_topic"] for q in mine) != 1:
            fail(f"{company}: il faut exactement une question sans réponse proche d'un sujet traité")
    named = Counter(q["category"] for q in qs if q["group"] in LEVELS)
    if dict(named) != {c: 15 for c in LEVELS}:
        fail(f"catégories des questions avec société nommée : {dict(named)}")


def check_statuses(q: dict) -> None:
    qid, group = q["id"], q["group"]
    want = {"ambigue": "clarify", "sans-reponse": "abstain"}.get(group, "answer")
    if q["expected"] != want:
        fail(f"{qid}: expected {q['expected']} au lieu de {want}")
    if q["company_in_question"] != (group not in ("implicite", "ambigue")):
        fail(f"{qid}: company_in_question incohérent")
    if group == "sans-reponse":
        if q["facts"] or q["category"] != "sans-reponse" or not q["search"]:
            fail(f"{qid}: question sans réponse mal formée")
    elif q["category"] not in LEVELS or not q["facts"]:
        fail(f"{qid}: catégorie ou faits manquants")
    if group in LEVELS and q["category"] != group:
        fail(f"{qid}: catégorie différente du groupe")
    text = q["question"].lower()
    if q["company_in_question"]:
        if ALIASES[q["company"]] not in text:
            fail(f"{qid}: société nommée attendue mais absente de la question")
    elif any(a in text for a in ALIASES.values()):
        fail(f"{qid}: la question ne devrait nommer aucune société")


def check_schema(rows: list[dict]) -> None:
    """Règles de eval/check_rag_annotations.py, rejouées ici (ce script impose les ids du développement)."""
    fields = {"id", "question", "company", "expected", "accepted_companies", "ambiguous", "accept_clarify",
              "company_in_question", "key_facts", "origin", "notes", "validated", "level", "reference_answer"}
    common = {"id", "type", "fact", "period", "scope", "evidence_pages", "required"}
    by_type = {"number": {"value", "unit"}, "range": {"range", "unit"}, "text": set(),
               "computed": {"operands", "formula", "expected", "tolerance", "unit"}}
    for r in rows:
        rid = r["id"]
        if fields - set(r) or set(r) - fields - {"uncertain"}:
            fail(f"{rid}: champs non conformes {sorted(fields ^ set(r))}")
        if r["validated"] is not False:
            fail(f"{rid}: validated doit valoir false")
        if r["expected"] not in ("answer", "abstain"):
            fail(f"{rid}: expected invalide")
        if r["expected"] == "answer" and not any(f["required"] for f in r["key_facts"]):
            fail(f"{rid}: aucun fait requis")
        if r["expected"] == "abstain" and (r["key_facts"] or r["reference_answer"] is not None):
            fail(f"{rid}: question sans réponse avec des faits")
        if r["accept_clarify"] != r["ambiguous"] or (r["ambiguous"] and r["company_in_question"]):
            fail(f"{rid}: accept_clarify / ambiguous incohérents")
        if [f["id"] for f in r["key_facts"]] != [f"{rid}#{i}" for i in range(1, len(r["key_facts"]) + 1)]:
            fail(f"{rid}: ids de faits non séquentiels")
        for f in r["key_facts"]:
            fid = f["id"]
            if f["type"] not in by_type or set(f) != common | by_type[f["type"]]:
                fail(f"{fid}: fait mal formé")
                continue
            if not f["evidence_pages"] or not f["fact"] or not f["scope"]:
                fail(f"{fid}: preuve, énoncé ou périmètre manquant")
            if f["type"] != "text" and not (f["unit"] and f["period"]):
                fail(f"{fid}: unité ou période manquante")
            if f["type"] == "number" and not re.fullmatch(r"-?\d+(\.\d+)?", f["value"]):
                fail(f"{fid}: valeur non normalisée {f['value']!r}")
            if f["type"] == "range" and not float(f["range"][0]) <= float(f["range"][1]):
                fail(f"{fid}: fourchette inversée")
            if f["type"] == "computed":
                names = {o["name"] for o in f["operands"]}
                if names != set(re.findall(r"\b([a-z])\b", f["formula"])):
                    fail(f"{fid}: opérandes et formule ne correspondent pas")
                    continue
                values = {o["name"]: o["value"] for o in f["operands"]}
                got = evaluate(re.sub(r"\b([a-z])\b", lambda m: f"({values[m.group(1)]})", f["formula"]))
                tol, exp = f["tolerance"], float(f["expected"])
                if abs(got - exp) > max(tol["abs"], tol["rel"] * abs(exp)):
                    fail(f"{fid}: {f['formula']} = {got:.3f}, attendu {f['expected']}")
                units = {o["unit"] for o in f["operands"]}
                if not re.search(r"[*/]", f["formula"]) and units != {f["unit"]} and (units, f["unit"]) != ({"%"}, "points"):
                    fail(f"{fid}: unités hétérogènes {units} -> {f['unit']}")


def check_evidence(q: dict, pdfs: Pdfs) -> None:
    company = q["company"]
    for i, f in enumerate(q["facts"], 1):
        fid = f"{q['id']}#{i}"
        pages = set(f["evidence_pages"]) | {p for p, _ in f["_ex"]}
        pages |= {p for o in f.get("operands", []) for p in o["evidence_pages"]}
        bad = [p for p in pages if not 1 <= p <= pdfs.count(company)]
        if bad:
            fail(f"{fid}: pages inexistantes {bad}")
            continue
        if not f["_ex"]:
            fail(f"{fid}: aucun extrait")
        for p, ex in f["_ex"]:
            if p not in f["evidence_pages"]:
                fail(f"{fid}: extrait hors des pages de preuve (p. {p})")
            if not any(norm(ex) in norm(pdfs.text(company, p, lay)) for lay in (False, True)):
                fail(f"{fid}: extrait introuvable p. {p} : {ex!r}")
        if f["type"] == "number":
            wanted = [(f["value"], f["evidence_pages"])]
        elif f["type"] == "range":
            wanted = [(v, f["evidence_pages"]) for v in f["range"]]
        else:
            wanted = [(o["value"], o["evidence_pages"]) for o in f.get("operands", [])]
        for value, where in wanted:
            if not any(found(value.lstrip("-"), pdfs.cells(company, p)) for p in where):
                fail(f"{fid}: valeur {value} absente des pages {where}")


def check_answer_figures(q: dict, pdfs: Pdfs) -> None:
    """Chiffres de la réponse <-> faits : aucun chiffre sans source, aucun chiffre requis oublié."""
    if not q["facts"]:
        return
    answer = unicodedata.normalize("NFKC", q["answer"])
    known = set()
    for f in q["facts"]:
        values = [f.get("value"), f.get("expected"), *f.get("range", []), *(o["value"] for o in f.get("operands", []))]
        known |= {canon(v) for v in values if v}
    known |= {canon(m) for m in NUMBER.findall(unicodedata.normalize("NFKC", q["question"]))}
    for m in NUMBER.findall(answer):
        v = canon(m)
        if v in known or (v.isdigit() and 1990 <= int(v) <= 2100):
            continue
        if not any(found(v, pdfs.cells(q["company"], p)) for p in evidence_pages(q)):
            fail(f"{q['id']}: le chiffre « {m} » de la réponse n'a pas de source")
    present = {canon(m) for m in NUMBER.findall(answer)}
    for i, f in enumerate(q["facts"], 1):
        if not f["required"] or f["type"] == "text":
            continue
        values = f["range"] if f["type"] == "range" else [f["value"] if f["type"] == "number" else f["expected"]]
        for v in values:
            if canon(v) not in present:
                fail(f"{q['id']}#{i}: le chiffre requis {v} n'apparaît pas dans la réponse")


def check_tirage(qs: list[dict]) -> None:
    drawn = tirage()
    for company in PDF:
        roles = drawn[company]
        subs = {s[3]: (s[1], s[2]) for s in SUBSTITUTIONS if s[0] == company}
        used = []
        for q in (q for q in qs if q["company"] == company and q["group"] != "sans-reponse"):
            page = q["start_page"]
            role = "unnamed" if q["group"] in ("implicite", "ambigue") else "named"
            if q["id"] in subs:
                old, new = subs[q["id"]]
                if page != new or new not in roles["reserve"] or old not in roles[role]:
                    fail(f"{q['id']}: substitution {old} -> {new} incohérente")
                used.append(old)
            else:
                if page not in roles[role]:
                    fail(f"{q['id']}: page de départ {page} absente du tirage ({role})")
                used.append(page)
            if page not in evidence_pages(q):
                fail(f"{q['id']}: page de départ {page} absente des preuves")
        if sorted(used) != sorted(roles["named"] + roles["unnamed"]):
            fail(f"{company}: pages tirées non utilisées exactement une fois")


def check_files(qs: list[dict]) -> None:
    """Relecture des fichiers écrits : JSONL valide et correspondance questions <-> annotations."""
    questions, annotations = read_jsonl(OUT_QUESTIONS), read_jsonl(OUT_ANNOTATIONS)
    if [r["id"] for r in questions] != [r["id"] for r in annotations] or len(questions) != len(qs):
        fail("questions et annotations : identifiants différents")
    mapping = {"answer": "answer", "clarify": "answer", "abstain": "abstain"}
    for q, a in zip(questions, annotations):
        same = all(q[k] == a[k] for k in ("question", "company", "company_in_question"))
        pages = sorted({p for f in a["key_facts"] for p in f["evidence_pages"]})
        if not same or mapping[q["expected"]] != a["expected"] or (q["expected"] == "clarify") != a["ambiguous"] \
                or q["pages"] != pages:
            fail(f"{q['id']}: question et annotation ne correspondent pas")


# ---------------------------------------------------------------- documents

NUMERIC_CELL = re.compile(r"^\(?[-+]?\s?\d[\d ]*(,\d+)?\s?\)?\s?(%|€|M€)?$")


def table_line(pdfs: Pdfs, company: str, page: int, target: str) -> str | None:
    """Ligne de tableau (ordre visuel) contenant l'extrait : au moins deux cellules purement numériques."""
    for ln in pdfs.text(company, page, True).split("\n"):
        cells = re.split(r" {2,}", ln.strip())
        if target in norm(ln) and sum(bool(NUMERIC_CELL.match(c)) for c in cells) >= 2 and len(ln.strip()) < 300:
            return "  ·  ".join(cells)
    return None


def sentences(flat: str, pos: int, size: int, width: int = 260) -> str:
    """Passage autour de [pos, pos+size], coupé aux limites de phrase quand il y en a."""
    a, b = max(0, pos - width), min(len(flat), pos + size + width)
    head = flat[a:pos]
    cut = [m.end() for m in re.finditer(r"(?<!\bM)(?<!\bp)\. (?=[A-ZÀÉ■•])|■ |• ", head)]
    start = a + cut[-1] if cut else a
    tail = flat[pos + size:b]
    m = re.search(r"(?<!\bM)(?<!\bp)\.(?= [A-ZÀÉ■•]|$)| (?=■|•)", tail)
    stop = pos + size + m.end() if m else b
    return ("" if cut or a == 0 else "…") + flat[start:stop].strip() + ("" if m or b == len(flat) else "…")


def excerpt_context(pdfs: Pdfs, company: str, page: int, ex: str, numeric: bool) -> str:
    target = norm(ex)
    if numeric and "\n" not in ex:
        line = table_line(pdfs, company, page, target)
        if line:
            return line
    for layout in (False, True):
        flat = pdfs.text(company, page, layout).replace("\u00ad", "").replace("\u2011", "-").replace("\u2010", "-")
        flat = re.sub(r"\s+", " ", flat.replace("\u2019", "'")).strip()
        pos = flat.lower().find(target)
        if pos >= 0:
            return sentences(flat, pos, len(target))
    return re.sub(r"\s+", " ", ex)


def fr(v: str) -> str:
    ip, _, dec = v.lstrip("-").partition(".")
    ip = re.sub(r"(?<=\d)(?=(\d{3})+$)", " ", ip) if len(ip) > 4 or (len(ip) == 4 and not 1990 <= int(ip) <= 2100) else ip
    return ("-" if v.startswith("-") else "") + ip + ("," + dec if dec else "")


def describe(f: dict) -> str:
    if f["type"] == "number":
        what = f" : **{fr(f['value'])} {f['unit']}**"
    elif f["type"] == "range":
        what = f" : **{fr(f['range'][0])} à {fr(f['range'][1])} {f['unit']}**"
    elif f["type"] == "computed":
        ops = " ; ".join(f"{o['name']} = {fr(o['value'])} {o['unit']} ({o['label']}, {o['period']})"
                         for o in f["operands"])
        what = f" : calcul `{f['formula']}` = **{fr(f['expected'])} {f['unit']}** (tolérance ±{f['tolerance']['abs']:g}) ; {ops}"
    else:
        what = ""
    ctx = " ; ".join(x for x in (f["period"], f["scope"]) if x)
    return f"{f['fact']}{what}" + (f" — {ctx}" if ctx else "")


def review(qs: list[dict], pdfs: Pdfs) -> str:
    L = ["# Jeu de test indépendant : document de relecture", "",
         "Généré par `question/test_set_build/build.py`. **Aucune annotation n'est validée par un humain** "
         "(`validated: false` partout).", "",
         "## Comment valider", "",
         "- Les pages sont les numéros **physiques** du PDF (ceux du lecteur), pas les folios imprimés.",
         "- **R** : fait requis ; **o** : fait optionnel. Sous chaque fait, le passage de la page de preuve.",
         "- « aussi p. » : autres pages donnant la même information (chacune suffit) ; leur extrait n'est pas recopié.",
         "- Les extraits viennent de l'extraction du texte : pour un tableau, ouvrir la page pour voir les colonnes.",
         "- Corriger dans `question/test_set_build/q_<société>.py` puis relancer `build.py`, qui régénère tout. "
         "Passer `validated` à `true` dans `question/test_annotations.jsonl` **en dernier** : `build.py` refuse ensuite "
         "d'écraser le fichier.", "",
         "## À regarder en priorité", ""]
    L += [f"- **{k}** : {v}" for k, v in sorted(UNCERTAIN.items())]
    L.append("")
    for company in PDF:
        L += [f"## {company} (`data/pdfs/{PDF[company]}`)", ""]
        for q in (q for q in qs if q["company"] == company):
            flag = " · **à regarder**" if q["id"] in UNCERTAIN else ""
            near = " · proche d'un sujet traité" if q["near_topic"] else ""
            L += [f"### {q['id']} · {GROUP_LABEL[q['group']]} · {q['difficulty']}{near}{flag}", "",
                  f"**Question** : {q['question']}", "",
                  f"**Comportement attendu** : {BEHAVIOUR[q['expected']]}", "",
                  f"**Réponse attendue** : {q['answer']}", ""]
            if q["group"] == "sans-reponse":
                L += [f"**Recherche effectuée** : {q['search']}", ""]
            else:
                L += [f"**Page de départ tirée** : {q['start_page']} · **pages de preuve** : "
                      f"{', '.join(map(str, evidence_pages(q)))}", "", "**Faits clés**", ""]
                for i, f in enumerate(q["facts"], 1):
                    others = [p for p in f["evidence_pages"] if p not in f["_primary"]]
                    also = f" ; aussi p. {', '.join(map(str, others))}" if others else ""
                    L.append(f"{i}. [{'R' if f['required'] else 'o'}] {describe(f)} (p. "
                             f"{', '.join(map(str, f['_primary']))}{also})")
                    seen = set()
                    for p, ex in f["_ex"]:
                        ctx = excerpt_context(pdfs, company, p, ex, f["type"] != "text")
                        if (p, ctx) not in seen:
                            seen.add((p, ctx))
                            L.append(f"   > p. {p} : {ctx.replace('*', '∗')}")
                L.append("")
            if q["notes"]:
                L += [f"**Note** : {q['notes']}", ""]
            if q["id"] in UNCERTAIN:
                L += [f"**Incertitude** : {UNCERTAIN[q['id']]}", ""]
            L += ["Validation : ☐ conforme ☐ à corriger", ""]
    return "\n".join(L) + "\n"


def table(header: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return out + ["| " + " | ".join(map(str, r)) + " |" for r in rows]


def quality_report(qs: list[dict], sim: dict, pdfs: Pdfs) -> str:
    facts = [f for q in qs for f in q["facts"]]
    groups = list(QUOTAS)
    dist = [[c] + [sum(q["company"] == c and q["group"] == g for q in qs) for g in groups] + [20] for c in PDF]
    dist.append(["**Total**"] + [sum(q["group"] == g for q in qs) for g in groups] + [len(qs)])
    diff = Counter(q["difficulty"] for q in qs)
    expected = Counter(q["expected"] for q in qs)
    types = Counter(f["type"] for f in facts)
    multi = [q for q in qs if q["group"] == "multi-hop"]
    one_page = [q["id"] for q in multi if len(evidence_pages(q)) == 1]
    dev_pages: dict = {}
    for f in DEV:
        for r in read_jsonl(ROOT / f):
            for p in r.get("pages") or []:
                dev_pages.setdefault((r["company"], int(p)), []).append(r["id"])
    overlap = []
    for q in qs:
        for p in evidence_pages(q):
            same = dev_pages.get((q["company"], p), [])
            near = sorted({i for d in (-1, 1) for i in dev_pages.get((q["company"], p + d), [])})
            if same or near:
                overlap.append([q["id"], p, "oui" if p == q["start_page"] else "non", ", ".join(same) or "—",
                                ", ".join(near) or "—"])

    L = ["# Jeu de test indépendant : rapport de qualité", "",
         "Généré par `question/test_set_build/build.py`. Le jeu **n'est pas figé** : aucune annotation n'est validée "
         "par un humain et le tag `test-set-v1` n'est pas créé.", "",
         "## Livrables", "",
         "- `question/test_questions.jsonl` : questions et réponses attendues (`pages` = pages de preuve ; champs "
         "ajoutés au format du tirage : `group`, `difficulty`, `near_topic`).",
         "- `question/test_annotations.jsonl` : annotations au format de `eval/rag_annotations.jsonl`.",
         "- `question/test_set_review.md` : relecture question par question.",
         "- `question/test_set_build/` : source des questions (`q_*.py`) et script de génération.", "",
         "## Répartition", ""]
    L += table(["Société", "factuel", "tableau", "contexte", "multi-hop", "implicite", "ambiguë", "sans réponse",
                "total"], dist)
    L += ["",
          f"- Comportement attendu : {expected['answer']} réponses, {expected['clarify']} demandes de précision, "
          f"{expected['abstain']} abstentions.",
          f"- Difficulté (estimation du rédacteur) : {diff['facile']} facile, {diff['moyen']} moyen, "
          f"{diff['difficile']} difficile.",
          f"- {len(facts)} faits clés ({sum(f['required'] for f in facts)} requis) : {types['number']} nombres, "
          f"{types['text']} textes, {types['computed']} calculs, {types['range']} fourchettes.",
          f"- Multi-hop : {len(multi) - len(one_page)} sur {len(multi)} s'appuient sur au moins deux pages"
          + (f" ; {', '.join(one_page)} rapprochent des passages d'une même page." if one_page else "."),
          "",
          "## Pages de départ et substitutions", "",
          "Les 80 pages tirées (`docs/test_pages_tirage.md`) servent chacune une fois, sauf trois, remplacées par "
          "une page de réserve :", ""]
    L += table(["Société", "Page tirée", "Réserve", "Question", "Motif"], [list(s) for s in SUBSTITUTIONS])
    n_alt = sum(1 for q in qs for f in q["facts"] if set(f["evidence_pages"]) - set(f["_primary"]))
    L += ["", "## Pages de preuve alternatives", "",
          f"{n_alt} faits listent, en plus de la page citée, d'autres pages donnant la même information "
          "(`question/test_set_build/alt_pages.py`), comme dans les annotations de développement : chacune suffit. "
          "La liste n'est **pas exhaustive** : un système peut citer une page correcte absente des preuves. "
          "Conséquence pour la mesure : dans `eval/rag_eval.py`, `page_recall` attend l'union des pages et baisse "
          "donc mécaniquement quand un fait a des alternatives ; `fact_page_recall` (une page du fait suffit) est "
          "la mesure adaptée."]
    L += ["", "## Recoupement de pages avec le développement", "",
          "Le tirage excluait les pages du développement et leurs voisines pour les **pages de départ**. Quelques "
          "pages de preuve complémentaires (second saut ou page alternative) les recoupent ; les questions posées "
          "diffèrent.", ""]
    L += table(["Question", "Page", "Page de départ ?", "Même page (dev)", "Page voisine (dev)"], overlap) if overlap \
        else ["Aucun."]
    L += ["", "## Doublons et paraphrases", "",
          f"Comparaison aux {sim['n_dev']} questions de développement (`questions_claude.jsonl`, "
          f"`questions_user.jsonl`) et, en plus, aux {sim['n_para']} entrées de `questions_paraphrases.jsonl` : "
          "similarité TF-IDF (mots et groupes de 4 caractères), complétée par une lecture société par société. "
          f"Aucun doublon exact. Similarité maximale restante : {sim['max_dev']:.2f} "
          f"(entre questions du test : {sim['internal'][0]:.2f}).", "",
          "Paires à 0,45 ou plus, conservées après lecture :", ""]
    L += table(["Test", "Développement", "Similarité", "Justification"],
               [[a, b, f"{s:.2f}", REVIEWED_PAIRS.get((a, b), "")] for (a, b), (s, _) in
                sorted(sim["pairs"].items(), key=lambda x: -x[1][0])])
    L += ["", "Proximités de thème sans redite, signalées pour information : t-sch-10 et u-sch-09 (critères "
          "environnementaux de la rémunération), t-tte-14 et u-tte-15 (paiements aux gouvernements).", "",
          f"### Questions écartées puis remplacées ({len(REPLACED)})", ""]
    L += table(["Id", "Question écartée", "Motif"], [list(r) for r in REPLACED])
    L += ["",
          "## Indépendance expérimentale", "",
          "- Jamais consultés : chunks, embeddings, index Elasticsearch, résultats du RAG, rapports d'erreurs, "
          "performances. La pipeline n'a pas été exécutée et aucune évaluation n'a été lancée.",
          "- Consultés : les cinq PDF, le tirage, le protocole, la structure de `rag_annotations.jsonl`, "
          "`check_rag_annotations.py`, `draw_test_pages.py`, des fonctions utilitaires de `rag_eval.py` et "
          "`src/rag.py` (lecture et calcul des nombres).",
          "- Les questions de développement n'ont été ouvertes qu'après la rédaction des 100 questions. "
          "**Réserve** : les remplacements ci-dessus ont donc été rédigés en les connaissant, pour s'en éloigner.",
          "- Aucun composant du système évalué n'a été modifié.",
          "",
          "## Incertitudes restantes", ""]
    L += [f"- **{k}** : {v}" for k, v in sorted(UNCERTAIN.items())]
    L += ["- **Sans réponse (20 questions)** : l'absence repose sur des recherches textuelles avec synonymes, pas sur "
          "une lecture intégrale des documents, et les images ne sont pas lues. Une première question de "
          "remplacement s'est révélée avoir une réponse (p. 227 de Schneider Electric), formulée autrement que la "
          "recherche : c'est le point à vérifier avec le plus d'attention.",
          "- **Ambiguës** : le protocole attend une demande de précision. Les annotations gardent le schéma existant "
          "(`expected: answer`, `ambiguous` et `accept_clarify: true`) avec les faits de la société de la page "
          "tirée. Un système qui répond pour une autre société en la nommant n'a pas de faits de référence : "
          "à décider avant l'évaluation.",
          "- **Valeurs et extraits** : contrôlés automatiquement sur le texte des PDF. Les tableaux des questions "
          "« tableau » et les principaux tableaux porteurs d'une valeur dans les autres questions ont aussi été "
          "regardés sur l'image de la page ; les passages de prose ne l'ont été que dans le texte extrait.",
          "- **t-bnp-15** : la p. 104 date la fin des mandats au 12 mai 2025, la p. 46 au 13 mai (la date n'est pas "
          "demandée).",
          "- **LVMH p. 126** : une évolution affichée « (24) » contredit les tonnages (2 905 → 3 616) ; ligne non "
          "utilisée.",
          "- **Outils d'évaluation** : `eval/rag_eval.py` n'accepte aujourd'hui que `validated: \"dev_reference\"` "
          "et `check_rag_annotations.py` impose les identifiants du développement. Il faudra les adapter avant "
          "l'évaluation (non modifiés ici).",
          "",
          "## Contrôles automatiques", "",
          "Tous passés à la génération de ce rapport (le script s'arrête sinon en erreur) :", "",
          "1. 100 questions, quotas par société et par catégorie, identifiants uniques, une question « proche » "
          "par société.",
          "2. JSONL relus et valides ; champs et types conformes au schéma ; formules recalculées.",
          "3. Statuts attendus cohérents ; société nommée ou non dans le texte ; `validated: false` partout.",
          "4. Pages référencées existantes (" + ", ".join(f"{c} : {pdfs.count(c)}" for c in PDF) + " pages).",
          "5. Correspondance questions ↔ annotations.",
          "6. Chaque extrait retrouvé sur sa page, chaque valeur et opérande présent sur une page de preuve.",
          "7. Chiffres des réponses tous sourcés, chiffres requis tous présents dans la réponse ; unités et "
          "périodes renseignées.",
          "8. Tirage respecté (hors substitutions listées) ; aucun doublon exact ni paraphrase à 0,75 ou plus.",
          ""]
    return "\n".join(L)


def main() -> int:
    if OUT_ANNOTATIONS.exists() and any(r.get("validated") is not False for r in read_jsonl(OUT_ANNOTATIONS)):
        print("Des annotations sont marquées validées : rien n'est réécrit.")
        return 2
    qs = load_questions()
    pdfs = Pdfs()
    qrows, arows = [question_row(q) for q in qs], [annotation_row(q) for q in qs]

    check_quotas(qs)
    for q in qs:
        check_statuses(q)
        check_evidence(q, pdfs)
        check_answer_figures(q, pdfs)
    check_tirage(qs)
    check_alternates(qs, pdfs)
    check_schema(arows)
    sim = similarity(qrows)

    for path, rows in ((OUT_QUESTIONS, qrows), (OUT_ANNOTATIONS, arows)):
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    check_files(qs)
    OUT_REVIEW.write_text(review(qs, pdfs), encoding="utf-8")

    facts = sum(len(q["facts"]) for q in qs)
    print(f"{len(qs)} questions, {facts} faits ; similarité max. au dev {sim['max_dev']:.2f}")
    if errors:
        OUT_REPORT.unlink(missing_ok=True)
        print(f"{len(errors)} problème(s) :")
        print("\n".join(errors))
        return 1
    OUT_REPORT.write_text(quality_report(qs, sim, pdfs), encoding="utf-8")
    print("tous les contrôles passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
