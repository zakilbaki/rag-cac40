"""Interface de relecture du jeu de test : seules les fonctions de donnees (sans Streamlit, sans PDF)."""

import json

from eval import review_test_set as r

REVIEW = """# Relecture

## À regarder en priorité

- **t-x-02** : douteuse.

## Société

### t-x-01 · factuelle · facile

**Page de départ tirée** : 12 · **pages de preuve** : 12, 40

**Faits clés**

1. [R] Chiffre : **5 €** (p. 12 ; aussi p. 40)
   > p. 12 : Le chiffre est de 5 € en 2025.
2. [o] Détail (p. 12)
   > p. 12 : Détail du chiffre.

**Note** : voir aussi p. 41.

### t-x-02 · sans réponse · moyen

**Recherche effectuée** : recherche « NPS » (p. 717, 794) ; la p. 618-619 ne donne rien.
"""


def rows():
    fact = {"id": "t-x-01#1", "type": "number", "fact": "Chiffre", "value": "5", "unit": "€", "period": "2025",
            "scope": "", "evidence_pages": [12, 40], "required": True}
    return [{"id": "t-x-01", "question": "Q1 ?", "key_facts": [fact], "validated": False},
            {"id": "t-x-02", "question": "Q2 ?", "key_facts": [], "validated": False}]


def test_parse_review_priority_quotes_and_pages():
    prio, rev = r.parse_review(REVIEW)
    assert prio == ["t-x-02"]
    assert rev["t-x-01"]["start"] == 12 and rev["t-x-01"]["quotes"][0] == [(12, "Le chiffre est de 5 € en 2025.")]
    assert r.evidence_pages(rows()[0], rev["t-x-01"]) == [12, 40, 41]
    assert r.evidence_pages(rows()[1], rev["t-x-02"]) == [618, 619, 717, 794]
    assert r.order([{"id": "t-x-01"}, {"id": "t-x-02"}], prio) == ["t-x-02", "t-x-01"]


def test_validate_changes_only_that_field_and_backs_up_first(tmp_path):
    path, backup = tmp_path / "a.jsonl", tmp_path / "a.backup.jsonl"
    original = "\n".join(json.dumps(x, ensure_ascii=False) for x in rows()) + "\n"
    path.write_text(original, encoding="utf-8")
    r.set_validated(path, "t-x-01", True, backup)
    assert backup.read_text(encoding="utf-8") == original
    after = path.read_text(encoding="utf-8")
    assert after == original.replace('"validated": false', '"validated": true', 1)
    r.set_validated(path, "t-x-01", True, backup)  # deja valide : rien ne change
    assert path.read_text(encoding="utf-8") == after
    r.set_validated(path, "t-x-01", False, backup)  # « a corriger » apres validation
    assert path.read_text(encoding="utf-8") == original and backup.read_text(encoding="utf-8") == original


def test_state_saved_and_corrections_exported(tmp_path):
    state = r.load_state(tmp_path / "s.json")
    r.record(state, "t-x-02", "à corriger", " page 40 fausse ")
    r.save_state(tmp_path / "s.json", state, {x["id"]: x for x in rows()}, tmp_path / "c.md")
    again = r.load_state(tmp_path / "s.json")
    assert again["decisions"]["t-x-02"]["comment"] == "page 40 fausse"
    assert r.status_of("t-x-02", rows()[1], again) == "à corriger" and r.status_of("t-x-01", rows()[0], again) == "non revue"
    assert "page 40 fausse" in (tmp_path / "c.md").read_text(encoding="utf-8")
