"""Interface de relecture humaine du jeu de test independant (Streamlit, sans LLM ni appel API).

Une question a la fois : reponse attendue, faits cles, extraits justificatifs et pages du PDF (PyMuPDF).
Seul le clic « Valider » passe `validated` a true, pour cette seule question, dans
question/test_annotations.jsonl. Rien d'autre n'est modifie : ni question, ni fait cle, ni composant du RAG.
Sauvegarde du fichier d'origine avant la premiere ecriture : question/test_annotations.backup.jsonl.
Decisions, commentaires et question en cours : question/review_state.json (reprise apres fermeture).
Corrections demandees : question/test_set_corrections.md (regenere a chaque enregistrement).

    .venv/bin/streamlit run eval/review_test_set.py

Raccourcis (hors champ de saisie) : v valider, c a corriger, p passer, n / b question suivante / precedente,
fleches droite / gauche page suivante / precedente.
"""

from __future__ import annotations

import json
import os
import re
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QDIR = ROOT / "question"
QUESTIONS = QDIR / "test_questions.jsonl"
ANNOTATIONS = QDIR / "test_annotations.jsonl"
REVIEW = QDIR / "test_set_review.md"
BACKUP = QDIR / "test_annotations.backup.jsonl"
STATE = QDIR / "review_state.json"
CORRECTIONS = QDIR / "test_set_corrections.md"
PDFS = ROOT / "data/pdfs"
PDF = {"BNP Paribas": "bnpparibas_2025.pdf", "LVMH": "lvmh_2025.pdf", "Safran": "safran_2025.pdf",
       "Schneider Electric": "schneider_2025.pdf", "TotalEnergies": "totalenergies_2025.pdf"}
STATUSES = ["non revue", "validée", "à corriger", "passée"]


# ---------- donnees (fonctions pures, testees sans Streamlit) ----------

def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").split("\n") if l.strip()]


def parse_review(text: str) -> tuple[list[str], dict[str, dict]]:
    """Questions signalees (ordre du document) et, par question : extraits par fait, page de depart,
    pages citees, paragraphes de note (recherche, note, incertitude)."""
    prio_block = text.split("## À regarder en priorité", 1)[1].split("\n## ", 1)[0] if "## À regarder en priorité" in text else ""
    priority = re.findall(r"^- \*\*(t-[a-z]+-\d+)\*\*", prio_block, re.M)
    out = {}
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        qid = block.split(" ", 1)[0].strip()
        block = block.split("\n## ", 1)[0]
        start = re.search(r"\*\*Page de départ tirée\*\* : (\d+)", block)
        facts_part = block.split("**Faits clés**", 1)[1] if "**Faits clés**" in block else ""
        quotes = []
        for item in re.split(r"^\d+\. ", facts_part, flags=re.M)[1:]:
            quotes.append([(int(m.group(1)), m.group(2).strip())
                           for m in re.finditer(r"^\s*> p\. (\d+) : (.+)$", item, re.M)])
        notes = re.findall(r"^\*\*(Recherche effectuée|Note|Incertitude)\*\* : (.+)$", block, re.M)
        cited = sorted({int(n) for _, t in notes for grp in re.findall(r"p\. (\d+(?:\s*[,-]\s*\d+)*)", t)
                    for n in re.findall(r"\d+", grp)})  # « p. 717, 794 » et « p. 618-619 »
        out[qid] = {"start": int(start.group(1)) if start else None, "quotes": quotes, "notes": notes, "cited": cited}
    return priority, out


def evidence_pages(ann: dict, review: dict) -> list[int]:
    """Page de depart d'abord, puis toutes les pages de preuve (et operandes), puis pages citees dans les notes."""
    pages = set()
    for f in ann["key_facts"]:
        pages.update(f.get("evidence_pages") or [])
        for o in f.get("operands") or []:
            pages.update(o.get("pages") or [])
    first = [review["start"]] if review.get("start") else []
    rest = sorted(pages - set(first))
    extra = [p for p in review.get("cited", []) if p not in pages and p not in first]
    return first + rest + extra


def order(questions: list[dict], priority: list[str]) -> list[str]:
    ids = [q["id"] for q in questions]
    return [i for i in priority if i in ids] + [i for i in ids if i not in priority]


def status_of(qid: str, ann: dict, state: dict) -> str:
    if ann["validated"] is True:
        return "validée"
    return state["decisions"].get(qid, {}).get("decision", "non revue")


def set_validated(path: Path, qid: str, value: bool, backup: Path) -> None:
    """Change le seul champ validated d'une ligne, sans reecrire le reste du fichier. Sauvegarde avant la 1re ecriture."""
    if not backup.exists():
        shutil.copy2(path, backup)
    lines = path.read_text(encoding="utf-8").split("\n")
    old, new = f'"validated": {json.dumps(not value)}', f'"validated": {json.dumps(value)}'
    hits = [k for k, l in enumerate(lines) if l.strip() and json.loads(l)["id"] == qid]
    assert len(hits) == 1, qid
    k = hits[0]
    if new in lines[k]:
        return
    assert lines[k].count(old) == 1, f"{qid} : champ validated introuvable"
    before = json.loads(lines[k])
    lines[k] = lines[k].replace(old, new)
    after = json.loads(lines[k])
    assert {**before, "validated": value} == after, qid  # seul validated change
    tmp = path.with_suffix(".tmp")
    tmp.write_text("\n".join(lines), encoding="utf-8")
    os.replace(tmp, path)


def load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"current": None, "decisions": {}}


def save_state(path: Path, state: dict, questions: dict, corrections: Path) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, path)
    rows = [(i, d) for i, d in state["decisions"].items() if d["decision"] == "à corriger"]
    L = ["# Corrections demandées lors de la relecture humaine", "",
         "Généré par `eval/review_test_set.py`. Les questions et faits ne sont pas modifiés par l'interface.", ""]
    for i, d in sorted(rows):
        L += [f"## {i}", "", f"**Question** : {questions[i]['question']}", "", d.get("comment") or "(sans commentaire)",
              "", f"_{d['ts']}_", ""]
    corrections.write_text("\n".join(L) + "\n", encoding="utf-8")


def record(state: dict, qid: str, decision: str, comment: str) -> None:
    state["decisions"][qid] = {"decision": decision, "comment": comment.strip(),
                               "ts": datetime.now().isoformat(timespec="seconds")}


# ---------- interface ----------

KEYS_JS = """
<script>
const doc = window.parent.document;
if (!doc._reviewKeys) {
  doc._reviewKeys = true;
  doc.addEventListener('keydown', e => {
    const t = (e.target.tagName || '').toUpperCase();
    if (t === 'TEXTAREA' || t === 'INPUT' || e.metaKey || e.ctrlKey || e.altKey) return;
    const map = {v: '✅ Valider', c: '✏️ À corriger', p: '⏭ Passer', n: 'Question suivante', b: 'Question précédente',
                 ArrowRight: 'Page suivante', ArrowLeft: 'Page précédente'};
    const label = map[e.key];
    if (!label) return;
    const btn = [...doc.querySelectorAll('button')].find(x => x.innerText.trim().startsWith(label));
    if (btn) { e.preventDefault(); btn.click(); }
  });
}
</script>
"""


def render_page(company: str, page: int, snippets: tuple[str, ...]) -> bytes:
    import pymupdf
    with pymupdf.open(PDFS / PDF[company]) as doc:
        p = doc[page - 1]
        for s in snippets:  # surligne le debut de chaque extrait trouve sur la page
            words = s.replace("…", "").split()[:7]
            for rect in p.search_for(" ".join(words))[:3] if len(words) >= 4 else []:
                p.add_highlight_annot(rect)
        return p.get_pixmap(dpi=110, annots=True).tobytes("png")


def fact_line(f: dict) -> str:
    tag = "**[R]**" if f.get("required") else "[o]"
    if f["type"] == "number":
        val = f" : **{f['value']} {f.get('unit', '')}**"
    elif f["type"] == "range":
        val = f" : **{f['range'][0]} – {f['range'][1]} {f.get('unit', '')}**"
    elif f["type"] == "computed":
        ops = " ; ".join(f"{o['name']} = {o['value']} {o.get('unit', '')} ({o.get('label', '')})" for o in f["operands"])
        val = f" : `{f['formula']}` = **{f['expected']} {f.get('unit', '')}** (tol. {f['tolerance']}) ; {ops}"
    else:
        val = ""
    ctx = " ; ".join(x for x in (f.get("period"), f.get("scope")) if x)
    return f"{tag} {f['fact']}{val}" + (f" — {ctx}" if ctx else "") + f" (p. {', '.join(map(str, f['evidence_pages']))})"


def main() -> None:
    import streamlit as st
    import streamlit.components.v1 as components

    st.set_page_config(page_title="Relecture du jeu de test", layout="wide")
    questions = {q["id"]: q for q in read_jsonl(QUESTIONS)}
    anns = {a["id"]: a for a in read_jsonl(ANNOTATIONS)}
    priority, review = parse_review(REVIEW.read_text(encoding="utf-8"))
    state = load_state(STATE)
    ids = order(list(questions.values()), priority)

    # filtres
    sb = st.sidebar
    sb.header("Filtres")
    comps = sb.multiselect("Société", sorted({q["company"] for q in questions.values()}))
    cats = sb.multiselect("Catégorie", sorted({q["category"] for q in questions.values()}))
    stats = sb.multiselect("Statut", STATUSES)
    prio_only = sb.checkbox("Seulement les 8 questions signalées")
    shown = [i for i in ids if (not comps or questions[i]["company"] in comps)
             and (not cats or questions[i]["category"] in cats)
             and (not stats or status_of(i, anns[i], state) in stats)
             and (not prio_only or i in priority)]
    counts = {s: sum(status_of(i, anns[i], state) == s for i in ids) for s in STATUSES}
    st.progress(counts["validée"] / len(ids), text=f"{counts['validée']} / {len(ids)} validées · "
                f"{counts['à corriger']} à corriger · {counts['passée']} passées · {counts['non revue']} non revues")
    if not shown:
        st.info("Aucune question pour ces filtres.")
        return
    if "qid" not in st.session_state or st.session_state.qid not in shown:
        st.session_state.qid = state["current"] if state["current"] in shown else shown[0]
    qid = st.session_state.qid
    pos = shown.index(qid)

    def go(delta: int) -> None:
        st.session_state.qid = shown[(pos + delta) % len(shown)]
        st.session_state.page_i = 0
        state["current"] = st.session_state.qid
        save_state(STATE, state, questions, CORRECTIONS)

    nav = st.columns([1, 1, 4])
    if nav[0].button("Question précédente (b)"):
        go(-1); st.rerun()
    if nav[1].button("Question suivante (n)"):
        go(1); st.rerun()
    pick = nav[2].selectbox("Aller à", shown, index=pos, label_visibility="collapsed",
                            format_func=lambda i: f"{i} · {status_of(i, anns[i], state)}{' · ⚠ signalée' if i in priority else ''}")
    if pick != qid:
        st.session_state.qid, st.session_state.page_i = pick, 0
        state["current"] = pick
        save_state(STATE, state, questions, CORRECTIONS)
        st.rerun()

    q, a, r = questions[qid], anns[qid], review.get(qid, {"quotes": [], "notes": [], "start": None, "cited": []})
    status = status_of(qid, a, state)
    left, right = st.columns([5, 6])
    with left:
        st.subheader(f"{qid} · {q['company']} · {q['category']} ({pos + 1}/{len(shown)})")
        flags = [f"statut : **{status}**", f"attendu : **{q['expected']}**",
                 "société nommée" if q["company_in_question"] else "sans société"]
        if a["ambiguous"]:
            flags.append("ambiguë (clarification acceptée)")
        if qid in priority:
            flags.append("⚠ **signalée**")
        st.markdown(" · ".join(flags))
        st.markdown(f"**Question** : {q['question']}")
        st.markdown(f"**Réponse attendue** : {a.get('reference_answer') or q.get('answer') or '(abstention attendue)'}")
        if a["key_facts"]:
            st.markdown("**Faits clés**")
        for k, f in enumerate(a["key_facts"]):
            st.markdown(f"{k + 1}. {fact_line(f)}")
            for p, t in (r["quotes"][k] if k < len(r["quotes"]) else []):
                st.caption(f"p. {p} : {t}")
        for name, t in r["notes"]:
            st.markdown(f"**{name}** : {t}")
        if a.get("notes"):
            st.markdown(f"**Note de l'annotation** : {a['notes']}")
        prev = state["decisions"].get(qid, {})
        comment = st.text_area("Commentaire (obligatoire pour « À corriger »)", value=prev.get("comment", ""),
                               key=f"comment_{qid}")
        b = st.columns(3)
        if b[0].button("✅ Valider (v)", type="primary"):
            set_validated(ANNOTATIONS, qid, True, BACKUP)
            record(state, qid, "validée", comment)
            go(1); st.rerun()
        if b[1].button("✏️ À corriger (c)"):
            if not comment.strip():
                st.warning("Ajoutez un commentaire décrivant la correction.")
            else:
                if a["validated"] is True:
                    set_validated(ANNOTATIONS, qid, False, BACKUP)
                record(state, qid, "à corriger", comment)
                go(1); st.rerun()
        if b[2].button("⏭ Passer (p)"):
            if status == "non revue":
                record(state, qid, "passée", comment)
            go(1); st.rerun()
        if prev:
            st.caption(f"Dernière décision : {prev['decision']} ({prev['ts']})")
    with right:
        pages = evidence_pages(a, r)
        if not pages:
            st.info("Aucune page de preuve (question sans réponse).")
        else:
            i = min(st.session_state.get("page_i", 0), len(pages) - 1)
            c = st.columns([1, 1, 4])
            if c[0].button("Page précédente (←)"):
                st.session_state.page_i = (i - 1) % len(pages); st.rerun()
            if c[1].button("Page suivante (→)"):
                st.session_state.page_i = (i + 1) % len(pages); st.rerun()
            labels = [f"p. {p}{' (départ)' if p == r.get('start') else ''}" for p in pages]
            choice = c[2].radio("Pages", labels, index=i, horizontal=True, label_visibility="collapsed")
            if labels.index(choice) != i:
                st.session_state.page_i = labels.index(choice); st.rerun()
            page = pages[i]
            snippets = tuple(t for qs in r["quotes"] for p, t in qs if p == page)
            st.image(render_page(q["company"], page, snippets), width="stretch")
            st.caption(f"{PDF[q['company']]} · page {page} du PDF (numéro du lecteur)"
                       + (" · début des extraits surligné quand il est retrouvé" if snippets else ""))
    components.html(KEYS_JS, height=0)


if __name__ == "__main__":
    main()
