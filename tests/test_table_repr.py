"""Tests des representations des tableaux (src/table_repr.py) et de l'essai de reranking, sans reseau ni modele."""

from eval import qt_retrieval as qt
from eval import table_rerank as trr
from src import table_repr as tr

# Tableau a deux niveaux d'en-tete : « Equipements » couvre deux colonnes (cellule repetee plus bas).
MULTI = "\n".join([
    "|Col1|Col2|Col3|Équipements|Col5|",
    "|---|---|---|---|---|",
    "||**Propulsion**|**Propulsion**|**et défense**|**et défense**|",
    "|_(en millions d’euros)_|**2024**|**2025**|**2024**|**2025**|",
    "|Recherche et développement|||||",
    "|R&D autofinancée|(644)|(676)|(511)|(569)|",
    "|_% du chiffre d’affaires_|_4,7 %_|_4,3 %_|_4,8 %_|_4,6 %_|",
])

FLOW = "\n".join([
    "|Exercice (en millions de dollars)|Col2|2025|2024|",
    "|---|---|---|---|",
    "|**Flux d’exploitation**||||",
    "|Résultat net||13 357|16 031|",
    "|Amortissements|(note 5.3)|13 847|13 107|",
    "|||||",
    "|Autres, nets||422|535|",
])


def test_values_and_years():
    for v in ["(1 980)", "- 37 %", "+ 4,9 %", "4,20(2)", "0", "61,2 %", "(15,8 %)"]:
        assert tr.is_value(v), v
    for v in ["2025", "2024(1)", "n.s.", "31.12.2025", "Variation", "", "N/A"]:
        assert not tr.is_value(v), v
    assert tr.clean("**(1 455)**") == "(1 455)" and tr.clean("_4,7 %_") == "4,7 %" and tr.clean("Col3") == ""
    assert tr.clean("Données<br>consolidées") == "Données consolidées"


def test_multilevel_header_is_flattened_with_merged_cells():
    t = tr.parse(MULTI)
    assert t["issue"] is None and t["h"] == 3 and t["head"] == [0, 1, 2, 3]
    assert t["labels"] == ["(en millions d’euros)", "Propulsion 2024", "Propulsion 2025",
                           "Équipements et défense 2024", "Équipements et défense 2025"]


def test_doubtful_headers_fall_back():
    cut = "|Col1|Rétrospective|Étapes|et années|cibles|\n|---|---|---|---|---|\n|Scope 3|1|2|3|4|"
    assert tr.parse(cut)["issue"] == "en-tête coupé sur plusieurs colonnes"
    data_head = "|XIVe siècle|1365|Le Clos|\n|---|---|---|\n|XVe siècle|1593|Yquem|"
    assert tr.parse(data_head)["issue"] == "en-tête qui ressemble à une donnée"
    assert tr.parse("|a|b|\n|c|d|")["issue"] == "pas de ligne de séparation"


def test_b_restores_header_for_a_split_table_and_cleans_artefacts():
    t = tr.parse(FLOW)
    lines, restored = tr.b_block(t, 4, 6)  # le chunk commence a « Amortissements »
    assert restored == 2
    assert lines == ["|Exercice (en millions de dollars)||2025|2024|", "|---|---|---|---|",
                     "|Amortissements|(note 5.3)|13 847|13 107|", "|Autres, nets||422|535|"]  # ligne vide retiree


def test_c_states_relations_and_keeps_every_value():
    t = tr.parse(FLOW)
    out, why = tr.c_block(t, 456, 3, 6)
    assert why is None
    assert out == ["[Tableau, page 456] Exercice (en millions de dollars)",
                   "Flux d’exploitation > Résultat net : 2025 = 13 357 ; 2024 = 16 031",
                   "Flux d’exploitation > Amortissements (note 5.3) : 2025 = 13 847 ; 2024 = 13 107",
                   "Flux d’exploitation > Autres, nets : 2025 = 422 ; 2024 = 535"]
    out, _ = tr.c_block(tr.parse(MULTI), 73, 5, 6)
    assert out[1] == ("Recherche et développement > R&D autofinancée : Propulsion 2024 = (644) ; Propulsion 2025 = (676) ; "
                      "Équipements et défense 2024 = (511) ; Équipements et défense 2025 = (569)")


def test_c_falls_back_on_ambiguous_rows():
    merged = "|En millions|2025|2024|\n|---|---|---|\n|PNB<br>Frais|51 223<br>(31 374)|48 831<br>(30 193)|"
    assert tr.c_block(tr.parse(merged), 1, 2, 2) == (None, "plusieurs valeurs dans une cellule")
    in_label = "|En millions|2024|Variation|\n|---|---|---|\n|Marge<br>21 203|19 524|+ 8,6 %|"
    assert tr.c_block(tr.parse(in_label), 1, 2, 2) == (None, "valeur dans l'intitulé de ligne")
    no_label = "|Ventes|2025|Col3|\n|---|---|---|\n|Vins|5 358|- 9 %|"
    assert tr.c_block(tr.parse(no_label), 1, 2, 2) == (None, "colonne de valeurs sans intitulé")
    assert tr.c_block(tr.parse(FLOW), 1, 0, 1) == (None, "en-tête seul")


def test_segments_pick_the_right_table_when_headers_repeat():
    t1 = tr.parse("|(en M€)|2025|2024|\n|---|---|---|\n|Autres|(53)|(107)|\n|**TOTAL A**|**(77)**|**(87)**|")
    t2 = tr.parse("|(en M€)|2025|2024|\n|---|---|---|\n|Change|(47)|3|\n|**TOTAL B**|**(198)**|**(148)**|")
    lines = ["texte avant", "|**TOTAL A**|**(77)**|**(87)**|", "|(en M€)|2025|2024|", "|---|---|---|",
             "|Change|(47)|3|", "|ligne|inconnue|"]
    assert tr.segments(lines, [t1, t2]) == [("texte", "texte avant"), ("tableau", 0, 3, 3), ("tableau", 1, 0, 2),
                                            ("brut", "|ligne|inconnue|")]


def test_represent_keeps_text_and_traces_blocks():
    chunk = {"id": "X-1", "text": "Comptes consolidés\n|Amortissements|(note 5.3)|13 847|13 107|\n|||||\n|Autres, nets||422|535|\n"
                                  "Note 9"}
    r = tr.represent(chunk, [(456, 0, FLOW)])
    assert r["blocks"] == [{"table": [456, 0], "lines": [4, 6], "restored": 2, "C": "ok"}]
    assert r["status"] == {"B": "transformé", "C": "transformé"}
    assert r["B"].startswith("Comptes consolidés\n|Exercice (en millions de dollars)||2025|2024|") and r["B"].endswith("Note 9")
    assert "Flux d’exploitation > Amortissements (note 5.3) : 2025 = 13 847" in r["C"] and r["C"].endswith("Note 9")
    alone = tr.represent({"id": "X-2", "text": "|a|b|\n|---|---|"}, [])
    assert alone["B"] == alone["C"] == "|a|b|\n|---|---|" and alone["status"]["B"] == "repli"
    assert tr.represent({"id": "X-3", "text": "sans tableau"}, [])["status"]["C"] == "sans tableau reconnu"
    assert tr.ctx_text("Contexte.", "B") == "Contexte.\n\nB" and tr.ctx_text("", "B") == "B"


def test_reranking_scores_only_changed_chunks_in_a_separate_cache(tmp_path):
    seen = {"A": [], "B": []}
    scorer = lambda name: (lambda q, texts: seen[name].extend(texts) or [float(len(t)) for t in texts])
    ra = qt.Reranker(path=tmp_path / "a.jsonl", scorer=scorer("A"), seed=False)
    rb = qt.Reranker(path=tmp_path / "b.jsonl", scorer=scorer("B"), seed=False)
    hits = [{"id": "t", "company": "C", "pages": [1], "text": "tab"}, {"id": "x", "company": "C", "pages": [1], "text": "texte"}]
    reps = {"t": {"B": "tableau avec en-têtes", "C": "c", "blocks": [], "status": {}}}
    text = lambda h: trr.text_of("B", h, reps, {"t": "ctx"})
    order = trr.ranked("q", hits, ra, rb, text)
    assert [h["id"] for h in order] == ["t", "x"] and order[0]["text"] == "tab"  # texte original garde
    assert seen["B"] == ["tableau avec en-têtes"] and sorted(seen["A"]) == ["tab", "texte"]
    assert (tmp_path / "b.jsonl").exists() and "texte" not in (tmp_path / "b.jsonl").read_text(encoding="utf-8")
    assert trr.text_of("D", hits[0], reps, {"t": "ctx"}) == "ctx\n\ntableau avec en-têtes"
    assert trr.text_of("D", hits[1], reps, {}) == "texte"


def test_label_cut_over_two_rows_is_joined_not_a_section():
    md = "\n".join(["|(en M€)|2024|2025|", "|---|---|---|", "|R&D|||", "|Dépenses capitalisées|110|105|", "|Amortissements|||",
                    "|et dépréciations R&D|(123)|(123)|", "|Impact résultat opérationnel|(583)|(624)|"])
    out, why = tr.c_block(tr.parse(md), 73, 3, 6)
    assert why is None and out[1:] == ["R&D > Dépenses capitalisées : 2024 = 110 ; 2025 = 105",
                                       "R&D > Amortissements et dépréciations R&D : 2024 = (123) ; 2025 = (123)",
                                       "R&D > Impact résultat opérationnel : 2024 = (583) ; 2025 = (624)"]
    out, why = tr.c_block(tr.parse(md), 73, 3, 4)  # le morceau s'arrete sur l'intitule coupe : il reste visible
    assert why is None and out[-1] == "R&D > Amortissements"
