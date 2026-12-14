# Table Retriever sur fragments et expansion Parent-Child (178 questions, retrieval seul)

A = BASE ; Q0 = BASE + C ; Q2 ancien = Q0 + 2 candidats de `cac40_tables` ; Q2 fragments = Q0 + 2 fragments de `cac40_table_fragments` (RRF interne BM25 + BGE-M3, dédoublonnage par chunk_id et par provenance, un fragment par tableau) ; Q2 + parent = expansion Parent-Child des fragments du top 10 ; Q2 + référence = candidats suivants du classement, même nombre de tokens que l'expansion. Métriques sur le texte de preuve (fragment original, plus le contexte ajouté). Écarts appariés, IC 95 % par bootstrap (10000 tirages). Q2 a été choisi sur ces 178 questions : écarts optimistes. Jeu de test indépendant non touché.

- Fragments injectés par recherche de société : moyenne 2.00 ; fragments écartés parce que déjà couverts par un chunk général (10 premiers du Table Retriever) : 309.
- Expansion : 73 questions sur 178 ; tokens ajoutés par question concernée : médiane 374, max 1182.
- Latence (médiane par question) : général + ancien index 39 ms ; fragments 18 ms ; expansion 0 ms. Le reranker lit toujours 20 paires par société : coût inchangé.
- Paires reclassées nouvelles : A 0, C 0, fragments 356.

## Global (178 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | valeurs trouvées | tableaux pertinents (moy.) | tokens ajoutés (moy.) |
|---|---|---|---|---|---|---|---|---|
| A (BASE) | 80% | 87% | 79% | 85% | 69% | 223 / 284 | 0.34 | 0 |
| Q0 | 81% | 88% | 82% | 87% | 71% | 233 / 284 | 0.39 | 0 |
| Q2 ancien | 82% | 89% | 81% | 88% | 72% | 231 / 284 | 0.40 | 0 |
| Q2 fragments | 80% | 87% | 84% | 85% | 71% | 239 / 284 | 0.42 | 0 |
| Q2 + parent | 80% | 87% | 85% | 85% | 71% | 240 / 284 | 0.42 | 172 |
| Q2 + référence | 82% | 89% | 87% | 87% | 71% | 247 / 284 | 0.44 | 237 |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| Q0 − A (BASE) | +2 [-0 ; +4] | +2 [+0 ; +4] | +4 [-0 ; +8] | +2 [-1 ; +4] | +2 [+0 ; +4] |
| Q2 ancien − Q0 | +1 [-0 ; +3] | +1 [-1 ; +3] | -1 [-6 ; +3] | +1 [-1 ; +3] | +1 [-0 ; +1] |
| Q2 fragments − Q0 | -1 [-3 ; +1] | -1 [-4 ; +1] | +2 [-3 ; +7] | -1 [-4 ; +2] | -0 [-1 ; +1] |
| Q2 fragments − Q2 ancien | -2 [-5 ; -1] | -2 [-4 ; -0] | +3 [+1 ; +5] | -2 [-4 ; -1] | -1 [-2 ; +1] |
| Q2 + parent − Q2 fragments | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +1] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − Q2 + référence | -2 [-4 ; -0] | -1 [-3 ; +0] | -2 [-7 ; +1] | -2 [-4 ; +0] | -0 [-0 ; +0] |
| Q2 + parent − A (BASE) | +1 [-2 ; +4] | +1 [-2 ; +4] | +6 [-0 ; +12] | +1 [-3 ; +4] | +2 [+0 ; +4] |

## non classées (98 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | valeurs trouvées | tableaux pertinents (moy.) | tokens ajoutés (moy.) |
|---|---|---|---|---|---|---|---|---|
| A (BASE) | 90% | 94% | 94% | 94% | 84% | 93 / 99 | 0.33 | 0 |
| Q0 | 91% | 95% | 97% | 95% | 84% | 96 / 99 | 0.37 | 0 |
| Q2 ancien | 91% | 95% | 95% | 95% | 84% | 94 / 99 | 0.37 | 0 |
| Q2 fragments | 91% | 95% | 97% | 95% | 83% | 96 / 99 | 0.40 | 0 |
| Q2 + parent | 91% | 95% | 97% | 95% | 83% | 96 / 99 | 0.40 | 175 |
| Q2 + référence | 91% | 95% | 97% | 95% | 83% | 96 / 99 | 0.40 | 246 |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| Q0 − A (BASE) | +1 [+0 ; +3] | +1 [+0 ; +3] | +3 [+0 ; +8] | +1 [+0 ; +3] | +1 [-1 ; +2] |
| Q2 ancien − Q0 | +1 [+0 ; +2] | +0 [+0 ; +0] | -2 [-6 ; +0] | +0 [+0 ; +0] | -0 [-0 ; +0] |
| Q2 fragments − Q0 | +1 [+0 ; +2] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | -1 [-2 ; +0] |
| Q2 fragments − Q2 ancien | +0 [+0 ; +0] | +0 [+0 ; +0] | +2 [+0 ; +6] | +0 [+0 ; +0] | -1 [-2 ; +0] |
| Q2 + parent − Q2 fragments | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − Q2 + référence | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − A (BASE) | +2 [+0 ; +4] | +1 [+0 ; +3] | +3 [+0 ; +8] | +1 [+0 ; +3] | -0 [-2 ; +1] |

## factuel (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | valeurs trouvées | tableaux pertinents (moy.) | tokens ajoutés (moy.) |
|---|---|---|---|---|---|---|---|---|
| A (BASE) | 74% | 88% | 88% | 85% | 51% | 23 / 26 | 0.10 | 0 |
| Q0 | 76% | 88% | 88% | 85% | 51% | 23 / 26 | 0.15 | 0 |
| Q2 ancien | 73% | 82% | 88% | 80% | 50% | 23 / 26 | 0.15 | 0 |
| Q2 fragments | 68% | 78% | 88% | 75% | 52% | 23 / 26 | 0.15 | 0 |
| Q2 + parent | 68% | 78% | 88% | 75% | 52% | 23 / 26 | 0.15 | 148 |
| Q2 + référence | 73% | 82% | 88% | 80% | 53% | 23 / 26 | 0.15 | 196 |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| Q0 − A (BASE) | +2 [+0 ; +5] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | -1 [-2 ; +1] |
| Q2 ancien − Q0 | -3 [-8 ; +0] | -5 [-15 ; +0] | +0 [+0 ; +0] | -5 [-15 ; +0] | -1 [-3 ; +0] |
| Q2 fragments − Q0 | -7 [-20 ; +0] | -10 [-25 ; +0] | +0 [+0 ; +0] | -10 [-25 ; +0] | +2 [-3 ; +10] |
| Q2 fragments − Q2 ancien | -5 [-15 ; +0] | -5 [-15 ; +0] | +0 [+0 ; +0] | -5 [-15 ; +0] | +3 [-2 ; +10] |
| Q2 + parent − Q2 fragments | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − Q2 + référence | -5 [-15 ; +0] | -5 [-15 ; +0] | +0 [+0 ; +0] | -5 [-15 ; +0] | -0 [-1 ; +0] |
| Q2 + parent − A (BASE) | -6 [-18 ; +3] | -10 [-25 ; +0] | +0 [+0 ; +0] | -10 [-25 ; +0] | +1 [-4 ; +9] |

## tableau (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | valeurs trouvées | tableaux pertinents (moy.) | tokens ajoutés (moy.) |
|---|---|---|---|---|---|---|---|---|
| A (BASE) | 48% | 48% | 48% | 45% | 25% | 33 / 69 | 0.35 | 0 |
| Q0 | 55% | 55% | 61% | 55% | 33% | 42 / 69 | 0.50 | 0 |
| Q2 ancien | 62% | 65% | 58% | 65% | 38% | 40 / 69 | 0.60 | 0 |
| Q2 fragments | 49% | 52% | 61% | 50% | 33% | 42 / 69 | 0.45 | 0 |
| Q2 + parent | 49% | 52% | 62% | 50% | 33% | 43 / 69 | 0.45 | 201 |
| Q2 + référence | 57% | 60% | 72% | 60% | 34% | 50 / 69 | 0.65 | 286 |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| Q0 − A (BASE) | +8 [+0 ; +20] | +8 [+0 ; +20] | +13 [+0 ; +25] | +10 [+0 ; +25] | +8 [+0 ; +18] |
| Q2 ancien − Q0 | +7 [+0 ; +18] | +10 [+0 ; +25] | -3 [-21 ; +12] | +10 [+0 ; +25] | +5 [-0 ; +13] |
| Q2 fragments − Q0 | -6 [-18 ; +3] | -3 [-18 ; +12] | +0 [-20 ; +17] | -5 [-20 ; +10] | +1 [-2 ; +4] |
| Q2 fragments − Q2 ancien | -12 [-28 ; +0] | -12 [-28 ; +0] | +3 [+0 ; +6] | -15 [-30 ; +0] | -5 [-11 ; -1] |
| Q2 + parent − Q2 fragments | +0 [+0 ; +0] | +0 [+0 ; +0] | +1 [+0 ; +5] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − Q2 + référence | -7 [-20 ; +0] | -7 [-20 ; +0] | -10 [-29 ; +3] | -10 [-25 ; +0] | -0 [-1 ; +0] |
| Q2 + parent − A (BASE) | +2 [-13 ; +17] | +5 [-10 ; +20] | +14 [-12 ; +34] | +5 [-10 ; +20] | +9 [+1 ; +19] |

## contexte (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | valeurs trouvées | tableaux pertinents (moy.) | tokens ajoutés (moy.) |
|---|---|---|---|---|---|---|---|---|
| A (BASE) | 88% | 100% | 85% | 100% | 73% | 17 / 20 | 0.40 | 0 |
| Q0 | 85% | 100% | 85% | 100% | 74% | 17 / 20 | 0.40 | 0 |
| Q2 ancien | 85% | 100% | 85% | 100% | 74% | 17 / 20 | 0.40 | 0 |
| Q2 fragments | 85% | 100% | 85% | 100% | 74% | 17 / 20 | 0.40 | 0 |
| Q2 + parent | 85% | 100% | 85% | 100% | 74% | 17 / 20 | 0.40 | 110 |
| Q2 + référence | 85% | 100% | 85% | 100% | 74% | 17 / 20 | 0.40 | 136 |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| Q0 − A (BASE) | -3 [-8 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +1 [-0 ; +3] |
| Q2 ancien − Q0 | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 fragments − Q0 | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 fragments − Q2 ancien | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | -0 [-0 ; +0] |
| Q2 + parent − Q2 fragments | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − Q2 + référence | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − A (BASE) | -3 [-8 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +1 [-0 ; +3] |

## multi-hop (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | valeurs trouvées | tableaux pertinents (moy.) | tokens ajoutés (moy.) |
|---|---|---|---|---|---|---|---|---|
| A (BASE) | 58% | 76% | 81% | 65% | 56% | 57 / 70 | 0.55 | 0 |
| Q0 | 61% | 78% | 79% | 65% | 64% | 55 / 70 | 0.65 | 0 |
| Q2 ancien | 66% | 80% | 81% | 70% | 64% | 57 / 70 | 0.65 | 0 |
| Q2 fragments | 63% | 80% | 87% | 70% | 65% | 61 / 70 | 0.75 | 0 |
| Q2 + parent | 63% | 80% | 87% | 70% | 65% | 61 / 70 | 0.75 | 213 |
| Q2 + référence | 66% | 80% | 87% | 70% | 65% | 61 / 70 | 0.80 | 292 |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| Q0 − A (BASE) | +3 [-7 ; +13] | +2 [-4 ; +9] | -3 [-10 ; +0] | +0 [-15 ; +15] | +8 [-0 ; +20] |
| Q2 ancien − Q0 | +4 [-1 ; +12] | +3 [+0 ; +8] | +3 [+0 ; +10] | +5 [+0 ; +15] | -0 [-0 ; +0] |
| Q2 fragments − Q0 | +1 [-3 ; +7] | +3 [+0 ; +8] | +9 [+1 ; +18] | +5 [+0 ; +15] | +1 [-1 ; +3] |
| Q2 fragments − Q2 ancien | -3 [-8 ; +0] | +0 [+0 ; +0] | +6 [+0 ; +13] | +0 [+0 ; +0] | +1 [-1 ; +3] |
| Q2 + parent − Q2 fragments | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − Q2 + référence | -3 [-8 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] |
| Q2 + parent − A (BASE) | +5 [-8 ; +19] | +5 [-4 ; +17] | +6 [+0 ; +13] | +5 [-10 ; +20] | +9 [-0 ; +21] |

## Questions qui bougent (contexte complet)

- Q2 fragments contre Q0 : gagné 2 (u-sch-20, u-lvmh-06) ; perdu 4 (u-tte-04, u-tte-10, u-saf-10, u-lvmh-05).
- Q2 fragments contre Q2 ancien : gagné 0 (—) ; perdu 4 (u-tte-04, u-tte-10, u-sch-11, u-saf-10).
- Q2 + parent contre Q2 fragments : gagné 0 (—) ; perdu 0 (—).
- Q2 + parent contre Q2 + référence : gagné 0 (—) ; perdu 3 (u-tte-04, u-tte-10, u-saf-10).
