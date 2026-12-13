"""Parent Store des tableaux et chunker exclusivement tabulaire (preparation du Table Retriever, hors pipeline).

Source : les tableaux de data/extracted (un par tableau PyMuPDF, 2 420 pour les cinq rapports), pas les chunks.

Parent (data/tables/parents.jsonl), un par tableau extrait :
    table_id (<document_id>-p<page>-t<indice>, stable tant que l'extraction ne change pas), company, document_id,
    pages, title (ligne de texte juste au-dessus du tableau dans le PDF, si elle ressemble a un titre),
    markdown (original, preuve), header (lignes d'en-tete), columns (intitules aplatis), units, periods,
    structure (ok / ambigue + raison), group (tableaux multipages associes de facon fiable), geometry.
Fragment (data/tables/fragments.jsonl), un ou plusieurs par tableau :
    chunk_id, table_id, fragment_index, total_fragments, row_start, row_end (lignes du Markdown original,
    a partir de 0), page_numbers, company, document_id, header_repeated, n_tokens, flag, text.
    Texte = titre, en-tete du tableau (ou du premier tableau du groupe pour une suite sans en-tete),
    puis un groupe de lignes entieres, sans chevauchement. Jamais de texte hors tableau, jamais deux tableaux.
    Les lignes entierement vides sont retirees ; toutes les autres cellules sont recopiees telles quelles.

Recuperation directe, sans recherche vectorielle : Store.parent(table_id), Store.fragments(table_id),
Store.group(table_id), Store.parent_of(chunk_id).

    python -m src.table_store   # geometrie (PDF, en cache), parents, fragments, bilan results/table_store.md
"""

from __future__ import annotations

import json
import re
from collections import Counter
from functools import lru_cache

from . import table_repr as tr
from .config import CHUNK_TOKENS, EMBED_MODEL, EXTRACT_DIR, PDF_DIR, REPORTS, RESULTS_DIR, ROOT

OUT_DIR = ROOT / "data" / "tables"  # hors git (donnees derivees des rapports)
GEOMETRY = ROOT / ".cache" / "tables" / "geometry.jsonl"
VERSION = "store-v1"
BUDGET = CHUNK_TOKENS  # 400 tokens (tokenizer e5, meme compte que BGE-M3 et le reranker)
TITLE_GAP = 40  # points : distance maximale entre le titre et le haut du tableau
EDGE = 0.25  # part de la page : un tableau qui finit dans le dernier quart / commence dans le premier quart

UNIT = re.compile(r"\((?:en |in )?[^()]*?(?:euros?|€|dollars?|\$|%|tonnes?|tCO2e?|MWh|GWh|TWh|salariés|"
                  r"nombre|millions?|milliards?|milliers|k€|M€|Md€|heures?|jours?|m3|km)[^()]*\)|"
                  r"\b(?:en )?(?:millions|milliards|milliers) d[e’'] ?(?:euros|dollars)\b|"
                  r"\b(?:M€|Md€|k€|M\$|Md\$|MUSD|tCO2e|MtCO2e|ktCO2e|GWh|TWh|MWh)\b", re.I)
PERIOD = re.compile(r"\b(?:(?:S|H|T|Q)[1-4]\s*(?:19|20)\d\d|(?:19|20)\d\d\s*/\s*(?:19|20)?\d\d|"
                    r"\d{1,2}[/.]\d{1,2}[/.](?:19|20)\d\d|31 décembre (?:19|20)\d\d|30 juin (?:19|20)\d\d|"
                    r"(?:exercice|année) (?:19|20)\d\d|(?:19|20)\d\d)\b", re.I)


# ---------- geometrie (PDF) ----------

def title_of(blocks: list, bbox: list[float]) -> str | None:
    """Derniere ligne du bloc de texte juste au-dessus du tableau, si elle ressemble a un titre."""
    x0, y0, x1, _ = bbox
    above = [b for b in blocks if b[3] <= y0 + 2 and b[3] >= y0 - TITLE_GAP and b[2] > x0 and b[0] < x1 and b[4].strip()]
    if not above:
        return None
    line = re.sub(r"\s+", " ", max(above, key=lambda b: b[3])[4].strip().split("\n")[-1]).strip()
    return line if good_title(line) else None


def good_title(line: str | None) -> bool:
    """Ligne courte, commencant par une majuscule ou un chiffre, qui ne finit pas une phrase ni n'annonce une suite."""
    return bool(line) and 3 <= len(line) <= 150 and re.search(r"[A-Za-zÀ-ÿ]{3}", line) is not None \
        and not line[0].islower() and not line.endswith((".", ";", ",", ":"))


def geometry() -> dict[str, dict]:
    """Position, nombre de colonnes et titre de chaque tableau, refaits avec PyMuPDF (meme strategie que
    src.extract) ; le Markdown refait doit etre identique a celui de data/extracted. En cache."""
    if GEOMETRY.exists():
        return {g["table_id"]: g for g in (json.loads(x) for x in GEOMETRY.read_text(encoding="utf-8").split("\n") if x.strip())}
    import pymupdf

    from .extract import table_markdown

    out = {}
    for r in REPORTS:
        doc_id = r["file"].removesuffix(".pdf")
        pages = read_pages(r)
        pdf = pymupdf.open(PDF_DIR / r["file"])
        for p in pages:
            if not p["tables"]:
                continue
            page = pdf[p["page"] - 1]
            try:
                found = list(page.find_tables(strategy="lines_strict").tables)
            except Exception:
                found = []
            kept = [(t, md) for t, md in ((t, table_markdown(t)) for t in found) if md]
            blocks = page.get_text("blocks", sort=True)
            same = [md for _, md in kept] == p["tables"]
            for k, md in enumerate(p["tables"]):
                g = {"table_id": table_id(doc_id, p["page"], k), "match": same, "page_height": page.rect.height}
                if same:
                    t = kept[k][0]
                    g |= {"bbox": [round(v, 1) for v in t.bbox], "ncols": t.col_count, "title": title_of(blocks, list(t.bbox))}
                out[g["table_id"]] = g
        pdf.close()
    GEOMETRY.parent.mkdir(parents=True, exist_ok=True)
    GEOMETRY.write_text("".join(json.dumps(g, ensure_ascii=False) + "\n" for g in out.values()), encoding="utf-8")
    return out


# ---------- parents ----------

def read_pages(report: dict) -> list[dict]:
    path = EXTRACT_DIR / report["file"].replace(".pdf", ".jsonl")
    return [json.loads(x) for x in path.read_text(encoding="utf-8").split("\n") if x.strip()]


def table_id(doc_id: str, page: int, k: int) -> str:
    return f"{doc_id}-p{page:04d}-t{k}"


def found(pattern: re.Pattern, texts: list[str]) -> list[str]:
    return list(dict.fromkeys(m.group(0).strip() for t in texts if t for m in pattern.finditer(t)))


def describe(md: str) -> dict:
    """En-tete, colonnes, unites, periodes et structure d'un tableau (src/table_repr.parse, sans rien changer)."""
    t = tr.parse(md)
    lines = t["lines"]
    head = [lines[i] for i in t["head"] if i < len(lines) and not tr.SEP.fullmatch(lines[i])]
    widths = {len(tr.cells(ln)) for ln in lines if tr.is_row(ln)}
    rows = [i for i in range(len(lines)) if i not in t["head"] and not tr.SEP.fullmatch(lines[i])]
    issue = t["issue"] or ("colonnes en nombre variable" if len(widths) > 1 else None) or \
        ("aucune ligne de données" if not rows else None)
    head_cells = [tr.clean(c) for ln in head for c in tr.cells(ln)]
    first_col = [tr.clean(tr.cells(lines[i])[0]) for i in rows[:3] if tr.is_row(lines[i])]
    return {"lines": lines, "head_idx": t["head"], "header": head, "columns": t["labels"],
            "units": found(UNIT, head_cells + first_col), "periods": found(PERIOD, head_cells),
            "structure": {"ok": issue is None, "issue": issue}, "rows": rows}


def starts_with_data(lines: list[str]) -> bool:
    """Premiere ligne du tableau : contient une valeur (le tableau continue un tableau precedent sans en-tete)."""
    return bool(lines) and tr.is_row(lines[0]) and any(tr.is_value(tr.clean(c)) for c in tr.cells(lines[0])[1:])


def link_groups(parents: list[dict]) -> None:
    """Associe un tableau a la suite sur la page suivante, seulement si c'est fiable : dernier tableau de la page p
    finissant dans le dernier quart, premier tableau de p + 1 commencant dans le premier quart, meme nombre de
    colonnes, et meme ligne d'en-tete repetee ou suite commencant directement par des valeurs."""
    by_page = {}
    for p in parents:
        by_page.setdefault((p["document_id"], p["pages"][0]), []).append(p)
    for p in parents:
        p["group"] = {"group_id": p["table_id"], "members": [p["table_id"]], "position": 0}
    for p in parents:
        page = by_page[(p["document_id"], p["pages"][0])]
        nxt = by_page.get((p["document_id"], p["pages"][0] + 1))
        if p is not page[-1] or not nxt:
            continue
        q, ga, gb = nxt[0], p["geometry"], nxt[0]["geometry"]
        if not (ga.get("bbox") and gb.get("bbox")) or ga["ncols"] != gb["ncols"]:
            continue
        if ga["bbox"][3] < ga["page_height"] * (1 - EDGE) or gb["bbox"][1] > gb["page_height"] * EDGE:
            continue
        same_head = bool(p["header"]) and p["header"] == q["header"]
        if not (same_head or starts_with_data(q["markdown_lines"])):
            continue
        g = p["group"]
        g["members"].append(q["table_id"])
        q["group"] = g  # meme objet : le groupe grandit page apres page
        q["continuation"] = {"of": g["group_id"], "header_repeated_in_pdf": same_head}
    for p in parents:
        g = p["group"]
        p["group"] = {"group_id": g["group_id"], "members": list(g["members"]), "position": g["members"].index(p["table_id"])}


def build_parents() -> list[dict]:
    geo = geometry()
    parents = []
    for r in REPORTS:
        doc_id = r["file"].removesuffix(".pdf")
        for page in read_pages(r):
            for k, md in enumerate(page["tables"]):
                tid = table_id(doc_id, page["page"], k)
                d, g = describe(md), geo.get(tid, {"match": False})
                parents.append({
                    "table_id": tid, "version": VERSION, "company": r["company"], "document_id": doc_id,
                    "year": r["year"], "pages": [page["page"]], "index_on_page": k, "title": g.get("title") if good_title(g.get("title")) else None,
                    "markdown": md, "header": d["header"], "columns": d["columns"],
                    "units": found(UNIT, [g.get("title")]) + [u for u in d["units"] if u not in found(UNIT, [g.get("title")])],
                    "periods": found(PERIOD, [g.get("title")] + d["header"]) or d["periods"],
                    "structure": d["structure"], "geometry": g,
                    "markdown_lines": d["lines"], "head_idx": d["head_idx"], "row_idx": d["rows"]})
    link_groups(parents)
    return parents


# ---------- fragments ----------

@lru_cache(maxsize=1)
def tokenizer():
    from transformers import AutoTokenizer

    return AutoTokenizer.from_pretrained(EMBED_MODEL)


def count(text: str) -> int:
    return len(tokenizer().encode(text, add_special_tokens=False))


def empty_row(line: str) -> bool:
    return tr.is_row(line) and not any(c.strip() for c in tr.cells(line))


def header_for(p: dict, by_id: dict) -> tuple[list[str], bool]:
    """Lignes d'en-tete a repeter (avec la ligne de separation) ; pour une suite sans en-tete, celles du premier
    tableau du groupe. Second element : en-tete emprunte au tableau precedent."""
    lines = p["markdown_lines"]
    c = p.get("continuation")
    if c and not c["header_repeated_in_pdf"]:
        first = by_id[c["of"]]
        return [first["markdown_lines"][i] for i in first["head_idx"] if i < len(first["markdown_lines"])], True
    if not p["structure"]["ok"] and p["structure"]["issue"] == "pas de ligne de séparation":
        return [], False
    return [lines[i] for i in p["head_idx"] if i < len(lines)], False


def fragments_of(p: dict, by_id: dict, budget: int = BUDGET, n=count) -> list[dict]:
    """Groupes de lignes entieres, en-tete repete, budget de tokens ; signale ce qui ne tient pas."""
    lines = p["markdown_lines"]
    head, borrowed = header_for(p, by_id)
    if borrowed:
        rows = [i for i, ln in enumerate(lines) if not tr.SEP.fullmatch(ln)]  # suite sans en-tete : tout est donnee
    else:
        rows = p["row_idx"] if head else list(range(len(lines)))
    rows = [i for i in rows if not empty_row(lines[i])]
    title = f"{p['company']} — {p['title']}" if p["title"] else p["company"]
    title += f" (page {p['pages'][0]})"
    prefix = "\n".join([title] + head)
    base = n(prefix)
    groups, cur, size = [], [], base
    for i in rows:
        t = n(lines[i]) + 1
        if cur and size + t > budget:
            groups.append(cur)
            cur, size = [], base
        cur.append(i)
        size += t
    if cur or not groups:
        groups.append(cur)
    out = []
    for k, g in enumerate(groups):
        text = "\n".join([prefix] + [lines[i] for i in g])
        tokens = n(text)
        flag = None
        if base > budget // 2:
            flag = "en-tête trop long (plus de la moitié du budget)"
        if tokens > budget:
            flag = "ligne seule au-dessus du budget" if len(g) == 1 else "au-dessus du budget"
        if not p["structure"]["ok"]:
            flag = (flag + " ; " if flag else "") + f"structure ambiguë : {p['structure']['issue']}"
        out.append({"chunk_id": f"{p['table_id']}-f{k}", "table_id": p["table_id"], "fragment_index": k,
                    "total_fragments": len(groups), "row_start": g[0] if g else None, "row_end": g[-1] if g else None,
                    "page_numbers": p["pages"], "company": p["company"], "document_id": p["document_id"],
                    "group_id": p["group"]["group_id"], "header_repeated": bool(head) and (k > 0 or borrowed),
                    "header_borrowed": borrowed, "n_tokens": tokens, "flag": flag, "version": VERSION, "text": text})
    return out


# ---------- recuperation directe ----------

class Store:
    """Parents et fragments en memoire, acces par identifiant (aucune recherche vectorielle)."""

    def __init__(self, parents: list[dict], fragments: list[dict]):
        self.parents = {p["table_id"]: p for p in parents}
        self.frags, self.by_chunk = {}, {}
        for f in fragments:
            self.frags.setdefault(f["table_id"], []).append(f)
            self.by_chunk[f["chunk_id"]] = f
        for v in self.frags.values():
            v.sort(key=lambda f: f["fragment_index"])

    @classmethod
    def load(cls, folder=OUT_DIR) -> "Store":
        read = lambda name: [json.loads(x) for x in (folder / name).read_text(encoding="utf-8").split("\n") if x.strip()]
        return cls(read("parents.jsonl"), read("fragments.jsonl"))

    def parent(self, table_id: str) -> dict:
        return self.parents[table_id]

    def fragments(self, table_id: str) -> list[dict]:
        return self.frags.get(table_id, [])

    def group(self, table_id: str) -> list[dict]:
        """Le tableau et ses suites sur les pages voisines (association fiable seulement), dans l'ordre."""
        return [self.parents[t] for t in self.parents[table_id]["group"]["members"]]

    def parent_of(self, chunk_id: str) -> dict:
        return self.parents[self.by_chunk[chunk_id]["table_id"]]


# ---------- bilan ----------

def summary(parents: list[dict], frags: list[dict], store: Store, examples: list[str]) -> str:
    import numpy as np

    toks = np.array([f["n_tokens"] for f in frags])
    groups = Counter(p["group"]["group_id"] for p in parents)
    multi = {g: n for g, n in groups.items() if n > 1}
    amb = Counter(p["structure"]["issue"] for p in parents if not p["structure"]["ok"])
    over = [f for f in frags if f["n_tokens"] > BUDGET]
    single = sum(f["flag"] is not None and "ligne seule" in f["flag"] for f in over)
    long_head = {f["table_id"] for f in frags if f["flag"] and "en-tête trop long" in f["flag"]}
    geo_ok = sum(p["geometry"].get("match", False) for p in parents)
    per = Counter(len(store.fragments(p["table_id"])) for p in parents)
    bins = [0, 50, 100, 200, 300, 400, 512, 10 ** 6]
    hist = np.histogram(toks, bins=bins)[0]
    L = ["# Parent Store des tableaux et chunker tabulaire (préparation, sans index ni embedding)", "",
         f"Source : les tableaux de `data/extracted` (PyMuPDF `lines_strict`), version `{VERSION}`. Données dans "
         "`data/tables/` (hors git). Code : `src/table_store.py`. Aucun embedding, aucun index, aucun appel.", "",
         "## Chiffres", "",
         f"- Tableaux parents : **{len(parents)}** (" + ", ".join(
             f"{c} {n}" for c, n in Counter(p["company"] for p in parents).items()) + ").",
         f"- Géométrie retrouvée dans le PDF (Markdown refait identique) : {geo_ok} / {len(parents)} ; titre identifié : "
         f"{sum(bool(p['title']) for p in parents)} ; unités trouvées : {sum(bool(p['units']) for p in parents)} ; "
         f"périodes trouvées : {sum(bool(p['periods']) for p in parents)}.",
         f"- Nouveaux chunks tabulaires (fragments) : **{len(frags)}** ; tableaux en un seul fragment : {per[1]} ; "
         f"en plusieurs : {len(parents) - per[1]} (maximum {max(per)} fragments).",
         f"- Longueur en tokens (tokenizer e5, comme les chunks actuels) : médiane {int(np.median(toks))}, "
         f"P90 {int(np.percentile(toks, 90))}, P99 {int(np.percentile(toks, 99))}, max {int(toks.max())} ; total "
         f"{int(toks.sum())} tokens.", "",
         "| tokens | " + " | ".join(f"{a}–{b if b < 10 ** 6 else '…'}" for a, b in zip(bins, bins[1:])) + " |",
         "|---|" + "---|" * len(hist), "| fragments | " + " | ".join(str(x) for x in hist) + " |", "",
         f"- Au-dessus du budget de {BUDGET} tokens : {len(over)} fragments, dont {single} formés d'une seule ligne "
         f"trop longue (impossible à couper sans casser la ligne) ; en-tête de plus de {BUDGET // 2} tokens : "
         f"{len(long_head)} tableaux (souvent du texte pivoté mal lu par PyMuPDF). Ces cas sont signalés dans `flag`.",
         f"- Tableaux multipages associés : **{len(multi)} groupes**, {sum(multi.values())} tableaux "
         f"(suites avec en-tête répété dans le PDF : {sum(1 for p in parents if p.get('continuation', {}).get('header_repeated_in_pdf'))}, "
         f"sans en-tête, en-tête emprunté : {sum(1 for p in parents if p.get('continuation') and not p['continuation']['header_repeated_in_pdf'])}).",
         f"- Structures ambiguës : **{sum(amb.values())}** (" + ", ".join(f"{k} {v}" for k, v in amb.most_common()) + ") ; "
         "elles sont gardées, fragmentées ligne à ligne et signalées.",
         f"- Futurs embeddings nécessaires : **{len(frags)}** (un par fragment ; les parents ne sont pas encodés), contre "
         "6 313 chunks avec tableau aujourd'hui.", "",
         "## Exemples de reconstruction et de récupération", ""]
    for tid in examples:
        p = store.parent(tid)
        fr = store.fragments(tid)
        grp = store.group(tid)
        L += [f"### `{tid}`", "",
              f"Société {p['company']}, document `{p['document_id']}`, pages {p['pages']}, titre : "
              f"{p['title'] or '—'} ; unités : {', '.join(p['units']) or '—'} ; périodes : {', '.join(p['periods']) or '—'} ; "
              f"structure : {'ok' if p['structure']['ok'] else p['structure']['issue']} ; groupe : "
              f"{' → '.join(p['group']['members'])}.", "",
              f"`Store.fragments('{tid}')` : {len(fr)} fragment(s) ; " + " ; ".join(
                  f"`{f['chunk_id']}` lignes {f['row_start']}–{f['row_end']}, {f['n_tokens']} tokens"
                  + (", en-tête répété" if f["header_repeated"] else "") + (f", {f['flag']}" if f["flag"] else "")
                  for f in fr) + ".",
              f"`Store.parent_of('{fr[-1]['chunk_id']}')['table_id']` = `{store.parent_of(fr[-1]['chunk_id'])['table_id']}` ; "
              f"`Store.group('{tid}')` : {len(grp)} tableau(x).", "",
              f"Dernier fragment (`{fr[-1]['chunk_id']}`) :", "", "````text", fr[-1]["text"], "````", ""]
    L += ["## Limites", "",
          "- Titre : ligne juste au-dessus du tableau dans le PDF, à 40 points au plus ; pas toujours un vrai titre.",
          "- Association multipage : seulement page suivante, même nombre de colonnes, tableau en bas puis en haut de "
          "page, et en-tête identique ou suite commençant par des valeurs ; d'autres suites réelles restent séparées.",
          "- Un tableau dont PyMuPDF a mal lu la structure reste mal lu : le Markdown original est gardé tel quel.",
          "- Les fragments ne sont pas encore indexés ; la représentation à indexer (Markdown, C...) reste à choisir."]
    return "\n".join(L) + "\n"


def main() -> None:
    parents = build_parents()
    by_id = {p["table_id"]: p for p in parents}
    frags = [f for p in parents for f in fragments_of(p, by_id)]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    keep = lambda p: {k: v for k, v in p.items() if k not in ("markdown_lines", "head_idx", "row_idx")}
    (OUT_DIR / "parents.jsonl").write_text("".join(json.dumps(keep(p), ensure_ascii=False) + "\n" for p in parents), encoding="utf-8")
    (OUT_DIR / "fragments.jsonl").write_text("".join(json.dumps(f, ensure_ascii=False) + "\n" for f in frags), encoding="utf-8")
    store = Store(parents, frags)
    pick = lambda cond: next((p["table_id"] for p in parents if cond(p)), None)
    examples = [x for x in dict.fromkeys([
        "safran_2025-p0064-t0",  # tableau R&D (revue)
        pick(lambda p: len(store.fragments(p["table_id"])) >= 3 and p["structure"]["ok"] and p["title"]),
        pick(lambda p: p.get("continuation") and not p["continuation"]["header_repeated_in_pdf"]),
        pick(lambda p: p.get("continuation") and p["continuation"]["header_repeated_in_pdf"]),
        pick(lambda p: not p["structure"]["ok"] and len(p["markdown_lines"]) > 3),
    ]) if x and x in by_id]
    (RESULTS_DIR / "table_store.md").write_text(summary(parents, frags, store, examples), encoding="utf-8")
    print(f"{len(parents)} parents, {len(frags)} fragments -> data/tables/, results/table_store.md")


if __name__ == "__main__":
    main()
