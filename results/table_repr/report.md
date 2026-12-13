# Représentations des tableaux pour le reranking (40 questions tableau et multi-hop)

40 questions avec réponse (20 tableau, 20 multi-hop). Mêmes 20 candidats que BASE (premiers de la RRF, index `cac40_bgem3`), même reranker (bge-reranker-v2-m3, 512 tokens), top 10. Seuls les chunks avec tableau changent de texte ; un chunk dont le texte ne change pas garde le score de A. Métriques sur le chunk original (celui que lit le générateur). Écarts appariés en points, IC 95 % par bootstrap (10000 tirages). Avec 20 questions par catégorie, seuls des écarts d'environ 10 points sont lisibles.

- A : chunk original (BASE). B : en-têtes du tableau d'origine remises en tête de chaque bloc, intitulés artificiels `ColN` effacés, lignes et colonnes vides retirées. C : chaque ligne devient « intitulé : colonne = valeur ; ... » (en-têtes multiniveaux aplatis, rubrique en préfixe) ; repli sur le bloc original si la structure est douteuse. D : contexte enrichi existant, ligne vide, B. RRF : ordre de la fusion, sans reranker.
- Code : `src/table_repr.py` (version `tab-v2`), essai : `eval/table_rerank.py`. Caches de scores séparés : `.cache/qt/rerank_v2m3_tab{B,C,D}_tab-v2.jsonl`.
- Contrôle : A recalculée depuis les candidats = BASE en cache pour 40 / 40 questions.

## 1. Transformations

### Candidats des 40 questions (264 chunks avec tableau distincts)

| 40 questions | chunks avec tableau | B transformé | B partiel | B repli | C transformé | C partiel | C repli | aucun tableau reconnu |
|---|---|---|---|---|---|---|---|---|
| chunks | 264 | 262 (99%) | 0 (0%) | 0 (0%) | 144 (55%) | 23 (9%) | 95 (36%) | 2 (1%) |

Blocs de tableau : 326 ; tableau d'origine retrouvé : 326 ; en-têtes remises (B) : 75 (23%) ; C transformé : 199. Raisons du repli de C : en-tête qui ressemble à une donnée 55 ; plusieurs valeurs dans une cellule 19 ; en-tête seul 15 ; en-tête coupé sur plusieurs colonnes 15 ; colonne de valeurs sans intitulé 9 ; en-têtes manquants 7 ; valeur dans l'intitulé de ligne 5 ; contrôle des cellules 2.

### Tout le corpus (6313 chunks avec tableau)

| corpus | chunks avec tableau | B transformé | B partiel | B repli | C transformé | C partiel | C repli | aucun tableau reconnu |
|---|---|---|---|---|---|---|---|---|
| chunks | 6313 | 6076 (96%) | 1 (0%) | 2 (0%) | 2411 (38%) | 289 (5%) | 3379 (54%) | 234 (4%) |

Blocs de tableau : 7013 ; tableau d'origine retrouvé : 7010 ; en-têtes remises (B) : 3424 (49%) ; C transformé : 3049. Raisons du repli de C : en-tête qui ressemble à une donnée 1629 ; plusieurs valeurs dans une cellule 786 ; en-têtes manquants 441 ; en-tête coupé sur plusieurs colonnes 320 ; valeur dans l'intitulé de ligne 282 ; en-tête seul 278 ; colonne de valeurs sans intitulé 136 ; nombre de cellules irrégulier 49 ; contrôle des cellules 34 ; contrôle des nombres 6 ; tableau d'origine introuvable 3.

Temps de transformation : 1.7 s pour tout le corpus, médiane 0.22 ms par chunk (Python pur, sans modèle).

### Longueur des paires (tokenizer du reranker)

| Représentation | paires | tokens par paire (médiane) | paires > 512 (toutes) | paires > 512 (chunks avec tableau) | tokens coupés (médiane / max) | paires de preuve tronquées |
|---|---|---|---|---|---|---|
| A | 800 | 426 | 0 (0%) | 0 / 344 (0%) | 0 / 0 | 0 / 103 |
| B | 800 | 429 | 24 (3%) | 24 / 344 (7%) | 25 / 404 | 6 / 103 |
| C | 800 | 429 | 37 (5%) | 37 / 344 (11%) | 60 / 329 | 10 / 103 |
| D | 800 | 441 | 63 (8%) | 63 / 344 (18%) | 38 / 464 | 14 / 103 |

## 2. Résultats

### Global (40 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| A | 53% | 62% | 65% | 55% | 40% |
| RRF | 58% | 66% | 70% | 57% | 50% |
| B | 53% | 62% | 69% | 55% | 40% |
| C | 58% | 66% | 70% | 60% | 48% |
| D | 57% | 66% | 68% | 60% | 44% |

Top 10 identique à A (mêmes chunks ; même ordre) : RRF 0 ; 0 ; B 24 ; 15 ; C 13 ; 6 ; D 13 ; 2 (sur 40 questions).

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| RRF − A | +5 [-4 ; +15] | +4 [-5 ; +14] | +5 [-5 ; +17] | +2 [-8 ; +12] | +9 [+0 ; +19] |
| B − A | +0 [-7 ; +7] | +0 [-7 ; +7] | +4 [+0 ; +11] | +0 [-7 ; +7] | +0 [-1 ; +1] |
| C − A | +5 [-1 ; +13] | +5 [-1 ; +12] | +5 [-2 ; +13] | +5 [-5 ; +15] | +8 [+2 ; +16] |
| D − A | +4 [-0 ; +10] | +4 [+0 ; +10] | +4 [-1 ; +10] | +5 [+0 ; +12] | +4 [-1 ; +9] |
| C − B | +5 [-1 ; +13] | +5 [-1 ; +12] | +1 [-7 ; +8] | +5 [-5 ; +15] | +8 [+2 ; +16] |
| D − B | +4 [-0 ; +10] | +4 [+0 ; +11] | -1 [-2 ; +0] | +5 [+0 ; +12] | +3 [-2 ; +9] |
| B − RRF | -5 [-13 ; +1] | -4 [-11 ; +1] | -1 [-8 ; +6] | -2 [-12 ; +5] | -9 [-19 ; -1] |
| C − RRF | +0 [-8 ; +8] | +0 [-7 ; +8] | +0 [-13 ; +10] | +3 [-5 ; +10] | -1 [-12 ; +8] |
| D − RRF | -1 [-10 ; +7] | -0 [-8 ; +7] | -1 [-9 ; +5] | +3 [-5 ; +12] | -6 [-15 ; +2] |

### tableau (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| A | 48% | 48% | 48% | 45% | 25% |
| RRF | 52% | 52% | 65% | 50% | 30% |
| B | 48% | 48% | 57% | 45% | 25% |
| C | 55% | 55% | 61% | 55% | 33% |
| D | 52% | 52% | 57% | 50% | 24% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| RRF − A | +5 [-10 ; +20] | +5 [-10 ; +20] | +17 [+1 ; +39] | +5 [-10 ; +20] | +5 [-5 ; +16] |
| B − A | +0 [-15 ; +15] | +0 [-15 ; +15] | +9 [+0 ; +21] | +0 [-15 ; +15] | +1 [-1 ; +3] |
| C − A | +8 [+0 ; +20] | +8 [+0 ; +20] | +13 [+0 ; +25] | +10 [+0 ; +25] | +8 [+0 ; +18] |
| D − A | +5 [+0 ; +15] | +5 [+0 ; +15] | +9 [+0 ; +21] | +5 [+0 ; +15] | -1 [-7 ; +4] |

### multi-hop (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| A | 58% | 76% | 81% | 65% | 56% |
| RRF | 64% | 80% | 74% | 65% | 69% |
| B | 58% | 76% | 81% | 65% | 55% |
| C | 61% | 78% | 79% | 65% | 64% |
| D | 61% | 79% | 80% | 70% | 64% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| RRF − A | +5 [-3 ; +15] | +4 [-4 ; +12] | -7 [-16 ; +0] | +0 [-15 ; +15] | +14 [-1 ; +30] |
| B − A | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | -0 [-1 ; +0] |
| C − A | +3 [-7 ; +13] | +2 [-4 ; +9] | -3 [-10 ; +0] | +0 [-15 ; +15] | +8 [-0 ; +20] |
| D − A | +3 [-1 ; +9] | +3 [+0 ; +8] | -1 [-5 ; +0] | +5 [+0 ; +15] | +8 [+1 ; +17] |

### Rang des chunks de preuve parmi les 20 candidats (chunk sur une page requise)

| Config | preuves tabulaires : rang médian | dans le top 10 | preuves textuelles : rang médian | dans le top 10 |
|---|---|---|---|---|
| A | 8.0 | 30 / 49 | 6.0 | 39 / 54 |
| RRF | 7.0 | 32 / 49 | 7.5 | 37 / 54 |
| B | 9.0 | 28 / 49 | 6.0 | 39 / 54 |
| C | 9.0 | 31 / 49 | 6.0 | 38 / 54 |
| D | 8.0 | 30 / 49 | 6.0 | 38 / 54 |

### Questions améliorées et dégradées

- RRF contre A : contexte complet gagné 3 (u-tte-16, u-saf-08, u-lvmh-10), perdu 2 (u-tte-09, u-lvmh-20) ; Page Recall en hausse 6 (u-tte-16, u-sch-20, u-saf-08, u-saf-20, u-lvmh-10, u-lvmh-17), en baisse 3 (u-tte-09, u-saf-19, u-lvmh-20) ; valeurs trouvées en hausse 4 (u-sch-12, u-sch-15, u-saf-08, u-lvmh-10), en baisse 4 (u-tte-09, u-sch-19, u-sch-20, u-saf-18).
- B contre A : contexte complet gagné 1 (u-saf-08), perdu 1 (u-tte-09) ; Page Recall en hausse 1 (u-saf-08), en baisse 1 (u-tte-09) ; valeurs trouvées en hausse 2 (u-saf-08, u-lvmh-10), en baisse 0 (—).
- C contre A : contexte complet gagné 3 (u-tte-10, u-tte-16, u-saf-08), perdu 1 (u-lvmh-20) ; Page Recall en hausse 5 (u-tte-10, u-tte-16, u-sch-20, u-saf-08, u-lvmh-17), en baisse 2 (u-lvmh-18, u-lvmh-20) ; valeurs trouvées en hausse 3 (u-sch-12, u-saf-06, u-saf-08), en baisse 1 (u-lvmh-18).
- D contre A : contexte complet gagné 2 (u-tte-16, u-saf-08), perdu 0 (—) ; Page Recall en hausse 3 (u-tte-16, u-saf-08, u-saf-20), en baisse 1 (u-saf-19) ; valeurs trouvées en hausse 2 (u-saf-08, u-lvmh-10), en baisse 1 (u-sch-20).

Détail des 26 questions dont un score change (Page Recall · valeurs trouvées · contexte complet · rang réciproque de la première preuve) :

| Question | Catégorie | A | RRF | B | C | D |
|---|---|---|---|---|---|---|
| u-tte-09 | tableau | 100% · 1/3 · oui · 0.11 | 0% · 0/3 · non · 0.00 | 0% · 1/3 · non · 0.00 | 100% · 1/3 · oui · 0.50 | 100% · 1/3 · oui · 0.20 |
| u-tte-10 | tableau | 50% · 2/2 · non · 0.14 | 50% · 2/2 · non · 0.50 | 50% · 2/2 · non · 0.14 | 100% · 2/2 · oui · 0.12 | 50% · 2/2 · non · 0.11 |
| u-tte-16 | multi-hop | 50% · 2/2 · non · 0.33 | 100% · 2/2 · oui · 0.17 | 50% · 2/2 · non · 0.25 | 100% · 2/2 · oui · 0.20 | 100% · 2/2 · oui · 0.25 |
| u-tte-18 | multi-hop | 75% · 0/2 · non · 0.50 | 75% · 0/2 · non · 1.00 | 75% · 0/2 · non · 0.50 | 75% · 0/2 · non · 0.50 | 75% · 0/2 · non · 0.50 |
| u-tte-20 | multi-hop | 100% · 2/2 · oui · 0.50 | 100% · 2/2 · oui · 1.00 | 100% · 2/2 · oui · 0.50 | 100% · 2/2 · oui · 0.50 | 100% · 2/2 · oui · 0.50 |
| u-sch-12 | tableau | 0% · 0/4 · non · 0.00 | 0% · 2/4 · non · 0.00 | 0% · 0/4 · non · 0.00 | 0% · 2/4 · non · 0.00 | 0% · 0/4 · non · 0.00 |
| u-sch-15 | tableau | 100% · 0/2 · oui · 1.00 | 100% · 2/2 · oui · 1.00 | 100% · 0/2 · oui · 1.00 | 100% · 0/2 · oui · 1.00 | 100% · 0/2 · oui · 1.00 |
| u-sch-18 | multi-hop | 50% · 4/5 · oui · 0.14 | 50% · 4/5 · oui · 1.00 | 50% · 4/5 · oui · 0.14 | 50% · 4/5 · oui · 1.00 | 50% · 4/5 · oui · 0.50 |
| u-sch-19 | multi-hop | 50% · 4/4 · oui · 1.00 | 50% · 3/4 · oui · 1.00 | 50% · 4/4 · oui · 1.00 | 50% · 4/4 · oui · 1.00 | 50% · 4/4 · oui · 1.00 |
| u-sch-20 | multi-hop | 0% · 2/4 · non · 0.00 | 50% · 0/4 · non · 0.11 | 0% · 2/4 · non · 0.00 | 50% · 2/4 · non · 0.14 | 0% · 1/4 · non · 0.00 |
| u-saf-06 | tableau | 100% · 5/12 · oui · 0.17 | 100% · 5/12 · oui · 0.17 | 100% · 5/12 · oui · 0.17 | 100% · 9/12 · oui · 1.00 | 100% · 5/12 · oui · 0.11 |
| u-saf-07 | tableau | 100% · 0/3 · oui · 0.12 | 100% · 0/3 · oui · 0.14 | 100% · 0/3 · oui · 0.11 | 100% · 0/3 · oui · 0.12 | 100% · 0/3 · oui · 0.11 |
| u-saf-08 | tableau | 0% · 0/3 · non · 0.00 | 100% · 3/3 · oui · 0.17 | 100% · 3/3 · oui · 0.14 | 100% · 3/3 · oui · 0.33 | 100% · 3/3 · oui · 0.14 |
| u-saf-09 | tableau | 100% · 4/4 · oui · 0.25 | 100% · 4/4 · oui · 0.33 | 100% · 4/4 · oui · 0.25 | 100% · 4/4 · oui · 0.33 | 100% · 4/4 · oui · 0.25 |
| u-saf-10 | tableau | 100% · 5/5 · oui · 0.14 | 100% · 5/5 · oui · 1.00 | 100% · 5/5 · oui · 0.25 | 100% · 5/5 · oui · 0.11 | 100% · 5/5 · oui · 0.33 |
| u-saf-16 | multi-hop | 100% · 5/5 · oui · 0.50 | 100% · 5/5 · oui · 0.50 | 100% · 5/5 · oui · 0.50 | 100% · 5/5 · oui · 0.50 | 100% · 5/5 · oui · 1.00 |
| u-saf-18 | multi-hop | 33% · 3/4 · oui · 0.33 | 33% · 1/4 · oui · 0.10 | 33% · 3/4 · oui · 0.33 | 33% · 3/4 · oui · 0.33 | 33% · 3/4 · oui · 0.33 |
| u-saf-19 | multi-hop | 43% · 3/3 · oui · 1.00 | 21% · 3/3 · oui · 1.00 | 43% · 3/3 · oui · 1.00 | 43% · 3/3 · oui · 1.00 | 36% · 3/3 · oui · 1.00 |
| u-saf-20 | multi-hop | 29% · 0/4 · non · 1.00 | 43% · 0/4 · non · 0.50 | 29% · 0/4 · non · 1.00 | 29% · 0/4 · non · 1.00 | 43% · 0/4 · non · 1.00 |
| u-lvmh-08 | tableau | 100% · 1/1 · oui · 1.00 | 100% · 1/1 · oui · 0.50 | 100% · 1/1 · oui · 1.00 | 100% · 1/1 · oui · 1.00 | 100% · 1/1 · oui · 0.50 |
| u-lvmh-10 | tableau | 0% · 0/6 · non · 0.00 | 100% · 6/6 · oui · 0.14 | 0% · 3/6 · non · 0.00 | 0% · 0/6 · non · 0.00 | 0% · 3/6 · non · 0.00 |
| u-lvmh-16 | multi-hop | 67% · 2/2 · oui · 0.17 | 67% · 2/2 · oui · 1.00 | 67% · 2/2 · oui · 0.17 | 67% · 2/2 · oui · 0.25 | 67% · 2/2 · oui · 0.17 |
| u-lvmh-17 | multi-hop | 50% · 3/3 · oui · 1.00 | 100% · 3/3 · oui · 1.00 | 50% · 3/3 · oui · 1.00 | 100% · 3/3 · oui · 1.00 | 50% · 3/3 · oui · 1.00 |
| u-lvmh-18 | multi-hop | 100% · 2/2 · oui · 0.33 | 100% · 2/2 · oui · 0.50 | 100% · 2/2 · oui · 0.33 | 50% · 0/2 · oui · 1.00 | 100% · 2/2 · oui · 1.00 |
| u-lvmh-19 | multi-hop | 100% · 2/4 · oui · 0.33 | 100% · 2/4 · oui · 1.00 | 100% · 2/4 · oui · 0.33 | 100% · 2/4 · oui · 0.33 | 100% · 2/4 · oui · 0.50 |
| u-lvmh-20 | multi-hop | 67% · 11/12 · oui · 1.00 | 33% · 11/12 · non · 1.00 | 67% · 11/12 · oui · 1.00 | 33% · 11/12 · non · 1.00 | 67% · 11/12 · oui · 1.00 |

### Latence (Mac MPS, fp16, après chauffe ; reranker seul, 20 paires, en direct)

| Représentation | reranker P50 | reranker P95 | transformation (médiane par question) |
|---|---|---|---|
| RRF | 0 s | 0 s | 0 ms |
| A | 2.68 s | 2.82 s | 0 ms |
| B | 2.84 s | 3.21 s | 1.9 ms |
| C | 2.90 s | 3.22 s | 1.9 ms |
| D | 3.13 s | 3.23 s | 1.9 ms |

## 3. Exemples avant/après

Rangs et scores de chaque configuration pour le chunk ; texte exact de chaque représentation. D = contexte ci-dessous, ligne vide, puis B.

### `Safran-2025-00244` — question `u-saf-08` (tableau)

Question : Comment se répartissent les dépenses de R&D autofinancées entre les différentes divisions en 2025 ?

Blocs : [{"table": [73, 0], "lines": [9, 17], "restored": 4, "C": "ok"}] ; état B / C : transformé / transformé.

| Config | rang après reranking (sur 20) | score | tokens de la paire |
|---|---|---|---|
| A | 14 | 0.1750 | 380 |
| RRF | 6 | — | — |
| B | 7 | 0.4247 | 537 |
| C | 3 | 0.9483 | 764 |
| D | 7 | 0.6258 | 601 |

**A (chunk original)**

````text
|Recherche et développement|||||||||||
|R&D autofinancée|(644)|(676)|(511)|(569)|(193)|(167)|N/A|N/A|(1 348)|(1 412)|
|_% du chiffre d’affaires_|_4,7 %_|_4,3 %_|_4,8 %_|_4,6 %_|_6,4 %_|_5,0 %_|_N/A_|_N/A_|_4,9 %_|_4,5 %_|
|Crédit d’impôt recherche (CIR)|74|70|99|101|5|6|N/A|N/A|178|177|
|R&D autofinancée après CIR|(570)|(606)|(412)|(468)|(188)|(161)|N/A|N/A|(1 170)|(1 235)|
|Dépenses capitalisées|110|105|121|154|94|85|N/A|N/A|325|344|
|Amortissements|||||||||||
|et dépréciations R&D|(123)|(123)|(112)|(116)|(48)|(50)|N/A|N/A|(283)|(289)|
|Impact résultat opérationnel|(583)|(624)|(403)|(430)|(142)|(126)|N/A|N/A|(1 128)|(1 180)|
````

**B**

````text
||||Équipements||Aircraft||Holding||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Propulsion**|**Propulsion**|**et défense**|**et défense**|**Interiors**|**Interiors**|**et autres**|**et autres**|**Total**|**Total**|
|_(en millions d’euros)_|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|
|Recherche et développement|||||||||||
|R&D autofinancée|(644)|(676)|(511)|(569)|(193)|(167)|N/A|N/A|(1 348)|(1 412)|
|_% du chiffre d’affaires_|_4,7 %_|_4,3 %_|_4,8 %_|_4,6 %_|_6,4 %_|_5,0 %_|_N/A_|_N/A_|_4,9 %_|_4,5 %_|
|Crédit d’impôt recherche (CIR)|74|70|99|101|5|6|N/A|N/A|178|177|
|R&D autofinancée après CIR|(570)|(606)|(412)|(468)|(188)|(161)|N/A|N/A|(1 170)|(1 235)|
|Dépenses capitalisées|110|105|121|154|94|85|N/A|N/A|325|344|
|Amortissements|||||||||||
|et dépréciations R&D|(123)|(123)|(112)|(116)|(48)|(50)|N/A|N/A|(283)|(289)|
|Impact résultat opérationnel|(583)|(624)|(403)|(430)|(142)|(126)|N/A|N/A|(1 128)|(1 180)|
````

**C**

````text
[Tableau, page 73] (en millions d’euros)
Recherche et développement
Recherche et développement > R&D autofinancée : Propulsion 2024 = (644) ; Propulsion 2025 = (676) ; Équipements et défense 2024 = (511) ; Équipements et défense 2025 = (569) ; Aircraft Interiors 2024 = (193) ; Aircraft Interiors 2025 = (167) ; Holding et autres 2024 = N/A ; Holding et autres 2025 = N/A ; Total 2024 = (1 348) ; Total 2025 = (1 412)
Recherche et développement > % du chiffre d’affaires : Propulsion 2024 = 4,7 % ; Propulsion 2025 = 4,3 % ; Équipements et défense 2024 = 4,8 % ; Équipements et défense 2025 = 4,6 % ; Aircraft Interiors 2024 = 6,4 % ; Aircraft Interiors 2025 = 5,0 % ; Holding et autres 2024 = N/A ; Holding et autres 2025 = N/A ; Total 2024 = 4,9 % ; Total 2025 = 4,5 %
Recherche et développement > Crédit d’impôt recherche (CIR) : Propulsion 2024 = 74 ; Propulsion 2025 = 70 ; Équipements et défense 2024 = 99 ; Équipements et défense 2025 = 101 ; Aircraft Interiors 2024 = 5 ; Aircraft Interiors 2025 = 6 ; Holding et autres 2024 = N/A ; Holding et autres 2025 = N/A ; Total 2024 = 178 ; Total 2025 = 177
Recherche et développement > R&D autofinancée après CIR : Propulsion 2024 = (570) ; Propulsion 2025 = (606) ; Équipements et défense 2024 = (412) ; Équipements et défense 2025 = (468) ; Aircraft Interiors 2024 = (188) ; Aircraft Interiors 2025 = (161) ; Holding et autres 2024 = N/A ; Holding et autres 2025 = N/A ; Total 2024 = (1 170) ; Total 2025 = (1 235)
Recherche et développement > Dépenses capitalisées : Propulsion 2024 = 110 ; Propulsion 2025 = 105 ; Équipements et défense 2024 = 121 ; Équipements et défense 2025 = 154 ; Aircraft Interiors 2024 = 94 ; Aircraft Interiors 2025 = 85 ; Holding et autres 2024 = N/A ; Holding et autres 2025 = N/A ; Total 2024 = 325 ; Total 2025 = 344
Recherche et développement > Amortissements et dépréciations R&D : Propulsion 2024 = (123) ; Propulsion 2025 = (123) ; Équipements et défense 2024 = (112) ; Équipements et défense 2025 = (116) ; Aircraft Interiors 2024 = (48) ; Aircraft Interiors 2025 = (50) ; Holding et autres 2024 = N/A ; Holding et autres 2025 = N/A ; Total 2024 = (283) ; Total 2025 = (289)
Recherche et développement > Impact résultat opérationnel : Propulsion 2024 = (583) ; Propulsion 2025 = (624) ; Équipements et défense 2024 = (403) ; Équipements et défense 2025 = (430) ; Aircraft Interiors 2024 = (142) ; Aircraft Interiors 2025 = (126) ; Holding et autres 2024 = N/A ; Holding et autres 2025 = N/A ; Total 2024 = (1 128) ; Total 2025 = (1 180)
````

**D : contexte ajouté devant B**

````text
Chapitre « Présentation générale du Groupe » : volet Recherche et développement du tableau des chiffres clés en données ajustées par activité, consacré aux dépenses autofinancées, au crédit d’impôt recherche, à la capitalisation et à l’impact sur le résultat opérationnel.
````

### `TotalEnergies-2025-02320` — question `u-tte-09` (tableau)

Question : Quels sont les flux de trésorerie consolidés d’exploitation, d’investissement et de financement en 2025 ?

Blocs : [{"table": [455, 1], "lines": [21, 22], "restored": 2, "C": "colonne de valeurs sans intitulé"}, {"table": [456, 0], "lines": [0, 10], "restored": 0, "C": "ok"}] ; état B / C : transformé / partiel.

| Config | rang après reranking (sur 20) | score | tokens de la paire |
|---|---|---|---|
| A | 9 | 0.9399 | 426 |
| RRF | 12 | — | — |
| B | 11 | 0.9214 | 447 |
| C | 2 | 0.9970 | 483 |
| D | 5 | 0.9795 | 491 |

**A (chunk original)**

````text
|**Total passifs courants**||**92 563**|**87 960**|**88 785**|
|**Total passif et capitaux propres**||**291 055**|**285 487**|**283 654**|
Comptes consolidés
Tableau de ﬂux de trésorerie consolidé
8
8.5 Tableau de ﬂux de trésorerie consolidé
TotalEnergies
456
TotalEnergies — Document d’enregistrement universel 2025
|Exercice (en millions de dollars)|Col2|2025|2024|2023|
|---|---|---|---|---|
|**Flux de trésorerie d’exploitation**|||||
|Résultat net de l’ensemble consolidé||13 357|16 031|21 510|
|Amortissements et pertes de valeur des immobilisations corporelles et incorporelles|(note 5.3)|13 847|13 107|13 818|
|Provisions et impôts différés|(note 5.5)|924|190|813|
|(Plus) Moins-value sur cessions d’actifs||(1 568)|(1 497)|(3 452)|
|Dividendes moins quote-part des résultats des sociétés mises en équivalence||(923)|124|649|
|Diminution (augmentation) du besoin en fonds de roulement|(note 5.5)|1 284|2 364|6 091|
|Autres, nets||422|535|1 250|
|**Flux de trésorerie d’exploitation**||**27 343**|**30 854**|**40 679**|
````

**B**

````text
|Capitaux propres|||||
|---|---|---|---|---|
|**Total passifs courants**||**92 563**|**87 960**|**88 785**|
|**Total passif et capitaux propres**||**291 055**|**285 487**|**283 654**|
Comptes consolidés
Tableau de ﬂux de trésorerie consolidé
8
8.5 Tableau de ﬂux de trésorerie consolidé
TotalEnergies
456
TotalEnergies — Document d’enregistrement universel 2025
|Exercice (en millions de dollars)||2025|2024|2023|
|---|---|---|---|---|
|**Flux de trésorerie d’exploitation**|||||
|Résultat net de l’ensemble consolidé||13 357|16 031|21 510|
|Amortissements et pertes de valeur des immobilisations corporelles et incorporelles|(note 5.3)|13 847|13 107|13 818|
|Provisions et impôts différés|(note 5.5)|924|190|813|
|(Plus) Moins-value sur cessions d’actifs||(1 568)|(1 497)|(3 452)|
|Dividendes moins quote-part des résultats des sociétés mises en équivalence||(923)|124|649|
|Diminution (augmentation) du besoin en fonds de roulement|(note 5.5)|1 284|2 364|6 091|
|Autres, nets||422|535|1 250|
|**Flux de trésorerie d’exploitation**||**27 343**|**30 854**|**40 679**|
````

**C**

````text
|**Total passifs courants**||**92 563**|**87 960**|**88 785**|
|**Total passif et capitaux propres**||**291 055**|**285 487**|**283 654**|
Comptes consolidés
Tableau de ﬂux de trésorerie consolidé
8
8.5 Tableau de ﬂux de trésorerie consolidé
TotalEnergies
456
TotalEnergies — Document d’enregistrement universel 2025
[Tableau, page 456] Exercice (en millions de dollars)
Flux de trésorerie d’exploitation
Flux de trésorerie d’exploitation > Résultat net de l’ensemble consolidé : 2025 = 13 357 ; 2024 = 16 031 ; 2023 = 21 510
Flux de trésorerie d’exploitation > Amortissements et pertes de valeur des immobilisations corporelles et incorporelles (note 5.3) : 2025 = 13 847 ; 2024 = 13 107 ; 2023 = 13 818
Flux de trésorerie d’exploitation > Provisions et impôts différés (note 5.5) : 2025 = 924 ; 2024 = 190 ; 2023 = 813
Flux de trésorerie d’exploitation > (Plus) Moins-value sur cessions d’actifs : 2025 = (1 568) ; 2024 = (1 497) ; 2023 = (3 452)
Flux de trésorerie d’exploitation > Dividendes moins quote-part des résultats des sociétés mises en équivalence : 2025 = (923) ; 2024 = 124 ; 2023 = 649
Flux de trésorerie d’exploitation > Diminution (augmentation) du besoin en fonds de roulement (note 5.5) : 2025 = 1 284 ; 2024 = 2 364 ; 2023 = 6 091
Flux de trésorerie d’exploitation > Autres, nets : 2025 = 422 ; 2024 = 535 ; 2023 = 1 250
Flux de trésorerie d’exploitation : 2025 = 27 343 ; 2024 = 30 854 ; 2023 = 40 679
````

**D : contexte ajouté devant B**

````text
Comptes consolidés, Bilan consolidé et tableau de flux de trésorerie consolidé : fin du tableau du passif et présentation chiffrée des flux de trésorerie d’exploitation.
````

### `Safran-2025-00240` — question `u-saf-06` (tableau)

Question : Quels sont les chiffres d'affaires et les résultats opérationnels courants ajustés des trois divisions de Safran en 2024 et en 2025 ?

Blocs : [{"table": [72, 0], "lines": [0, 9], "restored": 0, "C": "ok"}] ; état B / C : transformé / transformé.

| Config | rang après reranking (sur 20) | score | tokens de la paire |
|---|---|---|---|
| A | 6 | 0.9948 | 439 |
| RRF | 10 | — | — |
| B | 6 | 0.9948 | 439 |
| C | 1 | 0.9995 | 415 |
| D | 9 | 0.9914 | 497 |

**A (chunk original)**

````text
d’imposition apparent de 32,3  %, incluant notamment la
contribution exceptionnelle française à l’impôt sur les
sociétés portant sur les exercices 2024 et 2025 s’élevant à
377 millions d’euros).
70
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d’euros)|2024|2025|
|---|---|---|
|**Résultat opérationnel courant ajusté**|**4 119**|**5 197**|
|_% du chiffre d’affaires_|_15,1 %_|_16,6 %_|
|**Total des éléments non récurrents**|**6**|**(479)**|
|Plus-value (moins-values) de cession d’activités|83|(17)|
|Reprise (charge) de dépréciation|(1)|(423)|
|Autres éléments non opérationnels inhabituels et significatifs|(76)|(39)|
|**RÉSULTAT OPÉRATIONNEL AJUSTÉ**|**4 125**|**4 718**|
|_% du chiffre d’affaires_|_15,1 %_|_15,1 %_|
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.5.3
Résultats en données ajustées par activité
SYNTHÈSE DES CHIFFRES CLÉS EN DONNÉES AJUSTÉES PAR ACTIVITÉ
(1)
Le cash-flow libre correspond à la capacité d’autofinancement minorée de la variation du besoin en fonds de roulement et des investissements incorporels
et corporels.
(2)
````

**B**

````text
d’imposition apparent de 32,3  %, incluant notamment la
contribution exceptionnelle française à l’impôt sur les
sociétés portant sur les exercices 2024 et 2025 s’élevant à
377 millions d’euros).
70
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d’euros)|2024|2025|
|---|---|---|
|**Résultat opérationnel courant ajusté**|**4 119**|**5 197**|
|_% du chiffre d’affaires_|_15,1 %_|_16,6 %_|
|**Total des éléments non récurrents**|**6**|**(479)**|
|Plus-value (moins-values) de cession d’activités|83|(17)|
|Reprise (charge) de dépréciation|(1)|(423)|
|Autres éléments non opérationnels inhabituels et significatifs|(76)|(39)|
|**RÉSULTAT OPÉRATIONNEL AJUSTÉ**|**4 125**|**4 718**|
|_% du chiffre d’affaires_|_15,1 %_|_15,1 %_|
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.5.3
Résultats en données ajustées par activité
SYNTHÈSE DES CHIFFRES CLÉS EN DONNÉES AJUSTÉES PAR ACTIVITÉ
(1)
Le cash-flow libre correspond à la capacité d’autofinancement minorée de la variation du besoin en fonds de roulement et des investissements incorporels
et corporels.
(2)
````

**C**

````text
d’imposition apparent de 32,3  %, incluant notamment la
contribution exceptionnelle française à l’impôt sur les
sociétés portant sur les exercices 2024 et 2025 s’élevant à
377 millions d’euros).
70
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
[Tableau, page 72] (en millions d’euros)
Résultat opérationnel courant ajusté : 2024 = 4 119 ; 2025 = 5 197
% du chiffre d’affaires : 2024 = 15,1 % ; 2025 = 16,6 %
Total des éléments non récurrents : 2024 = 6 ; 2025 = (479)
Plus-value (moins-values) de cession d’activités : 2024 = 83 ; 2025 = (17)
Reprise (charge) de dépréciation : 2024 = (1) ; 2025 = (423)
Autres éléments non opérationnels inhabituels et significatifs : 2024 = (76) ; 2025 = (39)
RÉSULTAT OPÉRATIONNEL AJUSTÉ : 2024 = 4 125 ; 2025 = 4 718
% du chiffre d’affaires : 2024 = 15,1 % ; 2025 = 15,1 %
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.5.3
Résultats en données ajustées par activité
SYNTHÈSE DES CHIFFRES CLÉS EN DONNÉES AJUSTÉES PAR ACTIVITÉ
(1)
Le cash-flow libre correspond à la capacité d’autofinancement minorée de la variation du besoin en fonds de roulement et des investissements incorporels
et corporels.
(2)
````

**D : contexte ajouté devant B**

````text
Chapitre « Présentation générale du Groupe » : tableau de passage du résultat opérationnel courant ajusté au résultat opérationnel ajusté, détaillant les éléments non récurrents, puis introduction de la synthèse des chiffres clés par activité.
````

### `LVMH-2025-00006` — question `u-lvmh-18` (multi-hop)

Question : Quel est le chiffre d'affaires par salarié des activités Mode et Maroquinerie et Distribution sélective en 2025, en utilisant les effectifs au 31 décembre ?

Blocs : [{"table": [4, 0], "lines": [0, 8], "restored": 0, "C": "colonne de valeurs sans intitulé"}] ; état B / C : transformé / repli.

| Config | rang après reranking (sur 20) | score | tokens de la paire |
|---|---|---|---|
| A | 8 | 0.9772 | 394 |
| RRF | 16 | — | — |
| B | 8 | 0.9801 | 392 |
| C | 11 | 0.9772 | 394 |
| D | 7 | 0.9772 | 430 |

**A (chunk original)**

````text
Réseau de boutiques par zone géographique
(en nombre, au 31 décembre 2025)
1 255
Europe (a)
6 283
6 307
6 097
1 905
Asie (b)
1 232
États-Unis
539
France
520
Japon
832
Autres marchés
2023
2024
2025
(a) Hors France. (b) Hors Japon.
2
Document d’enregistrement universel 2025
|Variation des ventes par groupe d‘activités<br>(en millions d‘euros et en pourcentage)|2025|2024|Variation 2025‑2024<br>Publiée Organique (a)|Col5|2023|
|---|---|---|---|---|---|
|Vins et Spiritueux|5 358|5 862|- 9 %|- 5 %|6 602|
|Mode et Maroquinerie|37 770|41 060|- 8 %|- 5 %|42 169|
|Parfums et Cosmétiques|8 174|8 418|- 3 %|0 %|8 271|
|Montres et Joaillerie|10 486|10 577|- 1 %|3 %|10 902|
|Distribution sélective|18 348|18 262|0 %|4 %|17 885|
|Autres activités et éliminations|671|504|-|-|324|
|**Total**|**80 807**|**84 683**|**- 5 %**|**- 1 %**|**86 153**|
````

**B**

````text
Réseau de boutiques par zone géographique
(en nombre, au 31 décembre 2025)
1 255
Europe (a)
6 283
6 307
6 097
1 905
Asie (b)
1 232
États-Unis
539
France
520
Japon
832
Autres marchés
2023
2024
2025
(a) Hors France. (b) Hors Japon.
2
Document d’enregistrement universel 2025
|Variation des ventes par groupe d‘activités<br>(en millions d‘euros et en pourcentage)|2025|2024|Variation 2025‑2024<br>Publiée Organique (a)||2023|
|---|---|---|---|---|---|
|Vins et Spiritueux|5 358|5 862|- 9 %|- 5 %|6 602|
|Mode et Maroquinerie|37 770|41 060|- 8 %|- 5 %|42 169|
|Parfums et Cosmétiques|8 174|8 418|- 3 %|0 %|8 271|
|Montres et Joaillerie|10 486|10 577|- 1 %|3 %|10 902|
|Distribution sélective|18 348|18 262|0 %|4 %|17 885|
|Autres activités et éliminations|671|504|-|-|324|
|**Total**|**80 807**|**84 683**|**- 5 %**|**- 1 %**|**86 153**|
````

**C**

````text
Réseau de boutiques par zone géographique
(en nombre, au 31 décembre 2025)
1 255
Europe (a)
6 283
6 307
6 097
1 905
Asie (b)
1 232
États-Unis
539
France
520
Japon
832
Autres marchés
2023
2024
2025
(a) Hors France. (b) Hors Japon.
2
Document d’enregistrement universel 2025
|Variation des ventes par groupe d‘activités<br>(en millions d‘euros et en pourcentage)|2025|2024|Variation 2025‑2024<br>Publiée Organique (a)|Col5|2023|
|---|---|---|---|---|---|
|Vins et Spiritueux|5 358|5 862|- 9 %|- 5 %|6 602|
|Mode et Maroquinerie|37 770|41 060|- 8 %|- 5 %|42 169|
|Parfums et Cosmétiques|8 174|8 418|- 3 %|0 %|8 271|
|Montres et Joaillerie|10 486|10 577|- 1 %|3 %|10 902|
|Distribution sélective|18 348|18 262|0 %|4 %|17 885|
|Autres activités et éliminations|671|504|-|-|324|
|**Total**|**80 807**|**84 683**|**- 5 %**|**- 1 %**|**86 153**|
````

**D : contexte ajouté devant B**

````text
Rubrique Chiffres clés, comprenant des données sur le réseau de boutiques par zone géographique et un tableau de variation des ventes par groupe d’activités.
````

### `LVMH-2025-00218` — question `u-lvmh-10` (tableau)

Question : Quels sont les résultats obtenus en 2025 concernant la réduction des émissions de GES des scopes 1 et 2 et du scope 3, et quels sont les objectifs correspondants pour 2030 ?

Blocs : [{"table": [63, 0], "lines": [0, 4], "restored": 0, "C": "plusieurs valeurs dans une cellule"}] ; état B / C : transformé / repli.

| Config | rang après reranking (sur 20) | score | tokens de la paire |
|---|---|---|---|
| A | 19 | 0.9846 | 267 |
| RRF | 7 | — | — |
| B | 19 | 0.9843 | 265 |
| C | 19 | 0.9846 | 267 |
| D | 16 | 0.9883 | 294 |

**A (chunk original)**

````text
|Col1|2025|2024 (c)|Objectif (année)|
|---|---|---|---|
|Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)|
|Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(baseline_ 2023)<br>Part des énergies renouvelables et bas carbone(b)|- 4,3 %<br>- 15,8 %<br>75 %|- 13,3 %<br>- 4,0 %<br>70 %|- 27 % (2030)<br>- 23 % (2030)<br>100 % (2026)|
|Part des boutiques éclairées entièrement en LED|91 %|87 %|100 % (2026)|
````

**B**

````text
||2025|2024 (c)|Objectif (année)|
|---|---|---|---|
|Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)|
|Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(baseline_ 2023)<br>Part des énergies renouvelables et bas carbone(b)|- 4,3 %<br>- 15,8 %<br>75 %|- 13,3 %<br>- 4,0 %<br>70 %|- 27 % (2030)<br>- 23 % (2030)<br>100 % (2026)|
|Part des boutiques éclairées entièrement en LED|91 %|87 %|100 % (2026)|
````

**C**

````text
|Col1|2025|2024 (c)|Objectif (année)|
|---|---|---|---|
|Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)|
|Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(baseline_ 2023)<br>Part des énergies renouvelables et bas carbone(b)|- 4,3 %<br>- 15,8 %<br>75 %|- 13,3 %<br>- 4,0 %<br>70 %|- 27 % (2030)<br>- 23 % (2030)<br>100 % (2026)|
|Part des boutiques éclairées entièrement en LED|91 %|87 %|100 % (2026)|
````

**D : contexte ajouté devant B**

````text
Tableau de synthèse des résultats LIFE 360 Climat, comparant les indicateurs de décarbonation et d’énergie aux objectifs.
````

## 4. Lecture et suite

- **B (en-têtes restaurées) ne change presque rien pour les preuves** : le top 10 change pour 16 questions sur 40, mais Page Recall et Contexte complet ne changent que pour deux d'entre elles (MRR +0) : gain sur u-saf-08 (en-tête à deux niveaux remise devant la fin d'un tableau coupé), perte sur u-tte-09. Le reranker lit déjà la plupart des tableaux avec leur en-tête : 23 % des blocs des candidats seulement en manquaient.
- **C (texte structuré) est la seule représentation qui progresse sur toutes les métriques**, avec le reranker : global Page Recall +5, Contexte complet +5, MRR +8 [+2 ; +16] ; en tableau Page Recall +8, Value Recall +13, Contexte complet +10, MRR +8, toutes avec une borne basse de l'IC à 0. 3 contextes complets gagnés (u-tte-10, u-tte-16, u-saf-08), 1 perdu (u-lvmh-20) ; multi-hop neutre. C rejoint ainsi la RRF sans reranker sur ces 40 questions (C − RRF ≈ 0) tout en gardant le reranker, qui reste utile sur les questions factuelles (`compare.md` : RRF seule −15 pts de Page Recall en factuel).
- **D (contexte + B)** gagne un peu en Contexte complet (+5 [+0 ; +12], aucun perdu) et en MRR multi-hop, mais rien en tableau sur le MRR : le contexte aide le reranker à trouver le sujet, pas la ligne du tableau. Comme dans `targeted40.md`, non concluant.
- **Le gain de C est concentré** : le rang médian des preuves tabulaires ne bouge pas (8 → 9 ; dans le top 10 : 30 → 31 sur 49) ; C remonte fortement quelques tableaux bien structurés (u-saf-06 : 6 → 1, u-tte-09 : 9 → 2, u-saf-08 : 14 → 3) et en fait reculer d'autres, restés en repli (u-lvmh-18, exemple 4). 36 % des chunks avec tableau des candidats restent en repli (54 % du corpus) : en-têtes douteux, cellules à valeurs multiples, en-têtes coupés. Mêler tableaux transformés et tableaux en repli crée une concurrence inégale.
- **Coûts** : transformation négligeable (0,2 ms par chunk, 1,8 s pour le corpus) ; reranker +0,22 s en P50 pour C (2,68 → 2,90 s), +0,45 s pour D ; troncature : 11 % des paires tabulaires dépassent 512 tokens avec C (10 paires de preuve sur 103), 18 % avec D, 0 % avec A.

**Verdict.** C est la seule piste prometteuse, mais le gain n'est pas encore convaincant au sens strict : IC à borne basse nulle, 40 questions, et des questions déjà vues pendant la revue des 15 chunks qui a guidé les règles de transformation. Avant toute phase 3, deux contrôles locaux, sans appel ni réindexation : (1) C sur les 178 questions (reranking seul, environ 10 minutes sur le Mac) pour vérifier qu'il ne nuit pas aux questions factuelles et de contexte ; (2) réduire les replis de C (en-têtes douteux) puis refaire la mesure.

**Phase 3, proposition non implémentée** (à lancer seulement si le contrôle sur 178 questions confirme C) :

- Index général `cac40_bgem3` inchangé (BM25 + kNN BGE-M3, chunks originaux).
- Index spécialisé `cac40_tables` : un document par chunk avec tableau, champ de recherche = représentation C (B en cas de repli), embedding BGE-M3 de ce champ ; champs de traçabilité : identifiant du chunk original, tableau d'origine (société, page, indice, lignes), version de la transformation. Les 14 036 embeddings existants ne sont pas recalculés : seuls les quelque 6 300 chunks avec tableau sont encodés dans le nouvel index.
- Recherche : quatre listes (BM25 et kNN sur chaque index), fusion RRF pondérée score = Σ w_liste / (60 + rang), poids de l'index tableaux réglé sur le jeu de développement seulement ; dédoublonnage par chunk original.
- Reranker : lit la représentation C pour un document de `cac40_tables`, le chunk original sinon.
- Générateur et citations : toujours le chunk original (texte, pages), jamais la représentation C.
- Mesures de passage : Page Recall@10 et Contexte complet@10 en tableau et multi-hop, aucune perte en factuel, latence ; jeu de test indépendant non touché.

## 5. Limites

- 40 questions, 20 par catégorie : seuls des écarts d'environ 10 points sont lisibles ; les exemples ont été choisis après lecture des résultats.
- Les représentations ne changent que le texte lu par le reranker : candidats, embeddings et index sont ceux de BASE. Un index spécialisé changerait aussi les candidats (phase 3, non faite).
- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).
- Retrieval seul : l'effet sur les réponses n'est pas mesuré (générateur et juge inchangés, aucun appel).
