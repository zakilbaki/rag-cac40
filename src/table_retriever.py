"""Table Retriever experimental (Q2) et expansion Parent-Child, hors pipeline principale.

Table Retriever, par societe citee :
    1. BM25 et kNN BGE-M3 (top 100) sur cac40_table_fragments (une entree par piece) ;
    2. RRF interne (k = 60) sur les pieces, puis deduplication par chunk_id (meilleure piece gardee) ;
    3. injection de QUOTA (2) fragments parmi les 20 candidats : les 18 premiers du retriever general + 2 fragments,
       en sautant un fragment dont toutes les lignes sont deja dans un chunk general des 18 (correspondance par
       provenance : tableau d'origine et lignes, src/table_repr.represent, seulement si le chunk est rattache a
       son tableau) et en gardant au plus un fragment par tableau (ou groupe multipage) : diversite.
Le reranker lit la piece retenue pour un fragment, C pour un chunk general avec tableau, le chunk sinon.

Expansion Parent-Child, pour chaque fragment du top 10 :
    - groupe du tableau (tableau parent + suites multipages fiables, src/table_store.Store.group) ;
    - petit groupe (au plus SMALL tokens) : tableau(x) complet(s) ;
    - grand groupe : en-tete + fragments voisins du fragment retenu, par distance croissante, dans EXPAND_BUDGET ;
    - lignes deja presentes dans le contexte (fragment lui-meme, autres fragments, chunks generaux rattaches)
      retirees ; pages sources gardees pour les citations.
"""

from __future__ import annotations

from . import table_repr as tr
from .config import REPORTS, RRF_K
from .table_fragment_index import ES_INDEX_FRAGMENTS
from .table_store import Store, count

QUOTA = 2
SMALL = 600  # tokens : groupe recupere en entier
EXPAND_BUDGET = 600  # tokens ajoutes au plus par fragment du top 10
FIELDS = ["piece_id", "chunk_id", "table_id", "group_id", "fragment_index", "row_start", "row_end", "page_numbers",
          "company", "document_id", "representation_type", "text", "chunk"]
DOC_ID = {r["company"]: r["file"].removesuffix(".pdf") for r in REPORTS}


# ---------- recherche ----------

def search_pieces(question: str, vec, company: str | None, es, size: int = 100) -> list[list[dict]]:
    flt = [{"term": {"company": company}}] if company else []
    lex = es.search(index=ES_INDEX_FRAGMENTS, size=size, source=FIELDS,
                    query={"bool": {"must": [{"match": {"text": question}}], "filter": flt}})
    knn = {"field": "vector", "query_vector": [float(x) for x in vec], "k": size, "num_candidates": max(100, size * 2)}
    if flt:
        knn["filter"] = flt
    dense = es.search(index=ES_INDEX_FRAGMENTS, size=size, source=FIELDS, knn=knn)
    return [[h["_source"] for h in r["hits"]["hits"]] for r in (lex, dense)]


def fuse_pieces(lists: list[list[dict]], k: int = RRF_K) -> list[dict]:
    """RRF sur les pieces, puis un fragment par chunk_id (meilleure piece)."""
    score, first, piece = {}, {}, {}
    for ranking in lists:
        for r, p in enumerate(ranking, 1):
            score[p["piece_id"]] = score.get(p["piece_id"], 0.0) + 1 / (k + r)
            first.setdefault(p["piece_id"], len(first))
            piece[p["piece_id"]] = p
    out, seen = [], set()
    for pid in sorted(score, key=lambda i: (-score[i], first[i])):
        p = piece[pid]
        if p["chunk_id"] not in seen:
            seen.add(p["chunk_id"])
            out.append({**p, "score": score[pid]})
    return out


# ---------- provenance des chunks generaux ----------

def covered_rows(general: list[dict], reps: dict) -> dict[str, set[int]]:
    """Lignes de tableau (table_id -> indices du Markdown) contenues dans les chunks generaux rattaches."""
    out: dict[str, set[int]] = {}
    for h in general:
        r = reps.get(h["id"])
        for b in (r or {}).get("blocks", []):
            if b["table"] is not None:
                page, k = b["table"]
                tid = f"{DOC_ID[h['company']]}-p{page:04d}-t{k}"
                out.setdefault(tid, set()).update(range(b["lines"][0], b["lines"][1] + 1))
    return out


def frag_rows(f: dict) -> set[int]:
    return set(range(f["row_start"], f["row_end"] + 1)) if f.get("row_start") is not None else set()


def inject(fragments: list[dict], covered: dict[str, set[int]], quota: int = QUOTA) -> list[dict]:
    """Les `quota` premiers fragments nouveaux et divers (un par tableau ou groupe)."""
    out, tables = [], set()
    for f in fragments:
        if len(out) == quota:
            break
        rows = frag_rows(f)
        if rows and rows <= covered.get(f["table_id"], set()):
            continue  # deja dans un chunk general
        if f["table_id"] in tables or f["group_id"] in tables:
            continue  # diversite
        tables |= {f["table_id"], f["group_id"]}
        out.append(f)
    return out


# ---------- expansion Parent-Child ----------

def expand(fragment: dict, store: Store, present: dict[str, set[int]], budget: int = EXPAND_BUDGET, small: int = SMALL,
           n=count) -> dict:
    """Contexte ajoute pour un fragment du top 10 : texte (lignes Markdown originales), pages, tokens.
    `present` (table_id -> lignes deja dans le contexte) est mis a jour."""
    group = store.group(fragment["table_id"])
    parts, pages, total = [], [], 0
    full = sum(n(p["markdown"]) for p in group) <= small
    order = sorted(group, key=lambda p: p["table_id"] != fragment["table_id"])
    for p in order:
        lines = tr.table_lines(p["markdown"])
        have = present.setdefault(p["table_id"], set())
        head = [i for i in tr.parse(p["markdown"])["head"] if i < len(lines)] if p["header"] else []
        if full:
            wanted = [i for i in range(len(lines)) if i not in have or i in head]
        else:
            frags = store.fragments(p["table_id"])
            k0 = fragment["fragment_index"] if p["table_id"] == fragment["table_id"] else 0
            near = sorted(frags, key=lambda f: abs(f["fragment_index"] - k0))
            wanted = list(head)
            for f in near:
                rows = [i for i in frag_rows(f) if i not in have and i not in wanted]
                if not rows:
                    continue
                if total + n("\n".join(lines[i] for i in wanted + rows)) > budget:
                    break
                wanted += rows
        new = [i for i in wanted if i not in have and i not in head]
        if not new:
            continue
        text = "\n".join([f"{p['company']} — {p['title'] or 'tableau'} (page {p['pages'][0]})"]
                         + [lines[i] for i in sorted(set(wanted))])
        t = n(text)
        if not full and total + t > budget:
            break
        have.update(new)
        parts.append(text)
        pages += p["pages"]
        total += t
    return {"text": "\n\n".join(parts), "pages": sorted(set(pages)), "tokens": total,
            "tables": [p["table_id"] for p in group]}
