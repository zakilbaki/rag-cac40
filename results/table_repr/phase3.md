# Phase 3 (essai) : index `cac40_tables` + RRF pondérée, 178 questions avec réponse

Listes BM25 et kNN BGE-M3 (top 100) sur `cac40_bgem3` (poids 1) et sur `cac40_tables` (poids W, texte de recherche = C, ou B en repli), RRF pondérée k = 60, dédoublonnage par chunk, 20 premiers reclassés (le reranker lit C pour un chunk avec tableau, comme la config C de la phase 2), top 10. Métriques sur le chunk original. A = BASE. TW = poids W de l'index tableaux ; T0 = config C de la phase 2. Écarts appariés en points, IC 95 % par bootstrap (10000 tirages). Les poids sont choisis sur ces 178 questions : un gain du meilleur W est optimiste ; le jeu de test indépendant n'est pas touché.

- Contrôle : candidats de T0 = candidats de BASE pour 178 / 178 questions.
- Résultats de l'index tableaux lus : 35600 ; chunks avec tableau distincts parmi tous les résultats : 4994.
- Temps Elasticsearch des quatre listes par question : médiane 43 ms (les deux listes de `cac40_bgem3` seules en font environ la moitié).
- Paires reclassées nouvelles : A 1158, C 1289.

## Global (178 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| A | 80% | 87% | 79% | 85% | 69% | 84% |
| T0 | 81% | 88% | 82% | 87% | 71% | 84% |
| T0.25 | 81% | 89% | 82% | 87% | 70% | 85% |
| T0.5 | 79% | 87% | 82% | 85% | 70% | 83% |
| T1 | 66% | 72% | 78% | 71% | 58% | 70% |
| T2 | 38% | 45% | 66% | 43% | 32% | 44% |
| RRF T0.5 (sans reranker) | 67% | 75% | 83% | 74% | 38% | 83% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| T0.25 − A | +2 [-1 ; +5] | +2 [-1 ; +5] | +4 [-3 ; +9] | +2 [-1 ; +6] | +1 [-1 ; +4] |
| T0.5 − A | -0 [-4 ; +4] | +0 [-4 ; +4] | +4 [-4 ; +10] | +1 [-4 ; +5] | +1 [-2 ; +4] |
| T1 − A | -14 [-20 ; -8] | -15 [-21 ; -8] | -0 [-7 ; +7] | -14 [-21 ; -7] | -11 [-16 ; -6] |
| T2 − A | -41 [-49 ; -33] | -42 [-50 ; -34] | -13 [-23 ; -3] | -42 [-50 ; -33] | -37 [-45 ; -30] |
| T0.25 − T0 | +0 [-2 ; +2] | +0 [-2 ; +3] | +0 [-5 ; +4] | +1 [-2 ; +3] | -1 [-2 ; +0] |
| T0.5 − T0 | -2 [-5 ; +1] | -1 [-5 ; +2] | +0 [-6 ; +6] | -1 [-4 ; +2] | -1 [-3 ; +1] |
| T1 − T0 | -16 [-22 ; -10] | -16 [-22 ; -10] | -4 [-10 ; +2] | -16 [-22 ; -10] | -13 [-18 ; -8] |
| T2 − T0 | -43 [-50 ; -35] | -44 [-51 ; -36] | -16 [-25 ; -8] | -43 [-51 ; -35] | -40 [-47 ; -33] |

## Hors 40 (138 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| A | 87% | 94% | 92% | 93% | 77% | 90% |
| T0 | 88% | 95% | 94% | 94% | 78% | 90% |
| T0.25 | 87% | 93% | 93% | 93% | 76% | 89% |
| T0.5 | 83% | 90% | 91% | 90% | 76% | 86% |
| T1 | 66% | 73% | 84% | 72% | 62% | 70% |
| T2 | 34% | 40% | 65% | 40% | 31% | 39% |
| RRF T0.5 (sans reranker) | 69% | 76% | 88% | 76% | 38% | 86% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| T0.25 − A | -1 [-3 ; +2] | -1 [-4 ; +1] | +1 [-1 ; +5] | -1 [-4 ; +1] | -1 [-3 ; +0] |
| T0.5 − A | -4 [-8 ; -1] | -4 [-7 ; +0] | -1 [-5 ; +4] | -4 [-7 ; +0] | -2 [-4 ; +1] |
| T1 − A | -21 [-29 ; -15] | -21 [-28 ; -14] | -8 [-14 ; -2] | -21 [-28 ; -14] | -16 [-21 ; -10] |
| T2 − A | -53 [-61 ; -45] | -54 [-62 ; -45] | -27 [-36 ; -19] | -54 [-62 ; -45] | -47 [-55 ; -39] |

## non classées (98 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| A | 90% | 94% | 94% | 94% | 84% | 92% |
| T0 | 91% | 95% | 97% | 95% | 84% | 92% |
| T0.25 | 89% | 94% | 96% | 94% | 82% | 91% |
| T0.5 | 87% | 92% | 95% | 92% | 82% | 89% |
| T1 | 72% | 78% | 86% | 78% | 69% | 75% |
| T2 | 36% | 42% | 61% | 42% | 30% | 40% |
| RRF T0.5 (sans reranker) | 72% | 79% | 88% | 79% | 40% | 89% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| T0.25 − A | -1 [-4 ; +3] | +0 [-3 ; +3] | +2 [-2 ; +7] | +0 [-3 ; +3] | -1 [-4 ; +1] |
| T0.5 − A | -3 [-7 ; +1] | -2 [-6 ; +2] | +1 [-4 ; +7] | -2 [-6 ; +2] | -2 [-6 ; +1] |
| T1 − A | -18 [-26 ; -10] | -16 [-24 ; -9] | -8 [-16 ; +0] | -16 [-24 ; -9] | -15 [-22 ; -9] |
| T2 − A | -54 [-64 ; -44] | -52 [-62 ; -42] | -33 [-44 ; -22] | -52 [-62 ; -42] | -53 [-63 ; -44] |

## factuel (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| A | 74% | 88% | 88% | 85% | 51% | 81% |
| T0 | 76% | 88% | 88% | 85% | 51% | 81% |
| T0.25 | 73% | 82% | 88% | 80% | 50% | 78% |
| T0.5 | 66% | 78% | 81% | 75% | 49% | 71% |
| T1 | 39% | 48% | 77% | 45% | 32% | 47% |
| T2 | 19% | 22% | 65% | 20% | 18% | 24% |
| RRF T0.5 (sans reranker) | 46% | 55% | 88% | 55% | 19% | 71% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| T0.25 − A | -1 [-7 ; +5] | -5 [-15 ; +0] | +0 [+0 ; +0] | -5 [-15 ; +0] | -1 [-4 ; +0] |
| T0.5 − A | -8 [-22 ; +2] | -10 [-25 ; +0] | -8 [-20 ; +0] | -10 [-25 ; +0] | -2 [-4 ; +0] |
| T1 − A | -35 [-55 ; -17] | -40 [-60 ; -20] | -12 [-25 ; +0] | -40 [-60 ; -20] | -19 [-34 ; -7] |
| T2 − A | -55 [-75 ; -35] | -65 [-85 ; -45] | -23 [-38 ; -8] | -65 [-85 ; -45] | -33 [-51 ; -17] |

## tableau (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| A | 48% | 48% | 48% | 45% | 25% | 65% |
| T0 | 55% | 55% | 61% | 55% | 33% | 65% |
| T0.25 | 62% | 65% | 62% | 65% | 36% | 72% |
| T0.5 | 68% | 70% | 65% | 70% | 36% | 73% |
| T1 | 68% | 70% | 74% | 70% | 36% | 78% |
| T2 | 63% | 65% | 78% | 65% | 29% | 73% |
| RRF T0.5 (sans reranker) | 67% | 70% | 84% | 70% | 37% | 73% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| T0.25 − A | +14 [+2 ; +29] | +18 [+3 ; +35] | +14 [-10 ; +34] | +20 [+5 ; +40] | +11 [+2 ; +22] |
| T0.5 − A | +21 [+5 ; +38] | +22 [+5 ; +40] | +17 [-10 ; +41] | +25 [+5 ; +45] | +12 [+3 ; +22] |
| T1 − A | +21 [+5 ; +38] | +22 [+5 ; +40] | +26 [+8 ; +46] | +25 [+5 ; +45] | +11 [+3 ; +22] |
| T2 − A | +16 [-5 ; +36] | +18 [-5 ; +40] | +30 [+9 ; +52] | +20 [+0 ; +45] | +4 [-15 ; +21] |

## contexte (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| A | 88% | 100% | 85% | 100% | 73% | 88% |
| T0 | 85% | 100% | 85% | 100% | 74% | 88% |
| T0.25 | 87% | 100% | 85% | 100% | 74% | 89% |
| T0.5 | 82% | 95% | 85% | 95% | 74% | 89% |
| T1 | 62% | 75% | 85% | 75% | 57% | 70% |
| T2 | 41% | 50% | 85% | 50% | 44% | 48% |
| RRF T0.5 (sans reranker) | 74% | 85% | 90% | 85% | 42% | 89% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| T0.25 − A | -1 [-7 ; +4] | +0 [+0 ; +0] | +0 [+0 ; +0] | +0 [+0 ; +0] | +1 [-0 ; +3] |
| T0.5 − A | -6 [-19 ; +3] | -5 [-15 ; +0] | +0 [+0 ; +0] | -5 [-15 ; +0] | +1 [-1 ; +4] |
| T1 − A | -25 [-44 ; -8] | -25 [-45 ; -10] | +0 [+0 ; +0] | -25 [-45 ; -10] | -16 [-33 ; -2] |
| T2 − A | -47 [-68 ; -27] | -50 [-70 ; -30] | +0 [+0 ; +0] | -50 [-70 ; -30] | -29 [-52 ; -7] |

## multi-hop (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| A | 58% | 76% | 81% | 65% | 56% | 67% |
| T0 | 61% | 78% | 79% | 65% | 64% | 67% |
| T0.25 | 64% | 80% | 79% | 70% | 64% | 69% |
| T0.5 | 64% | 80% | 80% | 70% | 64% | 69% |
| T1 | 60% | 69% | 70% | 60% | 58% | 62% |
| T2 | 42% | 54% | 56% | 45% | 42% | 47% |
| RRF T0.5 (sans reranker) | 58% | 70% | 73% | 60% | 43% | 69% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| T0.25 − A | +5 [-7 ; +20] | +5 [-4 ; +17] | -3 [-10 ; +0] | +5 [-10 ; +20] | +8 [-1 ; +20] |
| T0.5 − A | +5 [-7 ; +20] | +5 [-4 ; +17] | -1 [-9 ; +4] | +5 [-10 ; +20] | +9 [-0 ; +21] |
| T1 − A | +2 [-10 ; +17] | -7 [-24 ; +11] | -11 [-26 ; -1] | -5 [-25 ; +15] | +2 [-15 ; +19] |
| T2 − A | -16 [-36 ; +5] | -22 [-44 ; +1] | -26 [-48 ; -8] | -20 [-45 ; +5] | -14 [-35 ; +7] |

## Questions qui bougent (contexte complet)

- T0.25 contre A : gagné 7 (bnp-06, u-tte-06, u-tte-10, u-tte-16, u-sch-20, u-saf-08, u-lvmh-06) ; perdu 3 (saf-05, u-lvmh-05, u-lvmh-20).
- T0.5 contre A : gagné 8 (bnp-06, u-tte-06, u-tte-10, u-tte-16, u-sch-11, u-sch-20, u-saf-08, u-lvmh-06) ; perdu 7 (saf-05, sch-05, sch-09, u-tte-04, u-saf-11, u-lvmh-05, u-lvmh-20).
- T1 contre A : gagné 8 (bnp-06, u-tte-06, u-tte-10, u-tte-16, u-sch-11, u-sch-20, u-saf-08, u-lvmh-06) ; perdu 33 (saf-01, saf-07, saf-08, saf-13, lvmh-06, lvmh-10, lvmh-11, lvmh-12, lvmh-13, lvmh-14, sch-01, sch-05, sch-09, sch-10, sch-11, sch-15, tte-09, u-tte-01, u-tte-04, u-tte-05, u-sch-05, u-sch-07, u-sch-08, u-sch-09, u-sch-10, u-saf-01, u-saf-05, u-saf-11, u-saf-18, u-saf-19, u-lvmh-04, u-lvmh-05, u-lvmh-20).
- T2 contre A : gagné 8 (bnp-06, u-tte-06, u-tte-10, u-tte-16, u-sch-11, u-sch-20, u-saf-08, u-lvmh-06) ; perdu 82 (saf-01, saf-07, saf-08, saf-09, saf-10, saf-11, saf-13, saf-16, lvmh-02, lvmh-03, lvmh-04, lvmh-06, lvmh-07, lvmh-09, lvmh-10, lvmh-11, lvmh-12, lvmh-13, lvmh-14, lvmh-15, sch-01, sch-02, sch-03, sch-04, sch-05, sch-06, sch-08, sch-09, sch-10, sch-11, sch-15, tte-04, tte-09, tte-10, tte-13, tte-15, tte-16, bnp-01, bnp-03, bnp-04, bnp-08, bnp-11, bnp-12, bnp-13, bnp-14, u-tte-01, u-tte-03, u-tte-04, u-tte-05, u-tte-11, u-tte-13, u-tte-15, u-tte-20, u-sch-02, u-sch-04, u-sch-05, u-sch-06, u-sch-07, u-sch-08, u-sch-09, u-sch-10, u-sch-14, u-sch-19, u-saf-01, u-saf-02, u-saf-04, u-saf-05, u-saf-11, u-saf-13, u-saf-16, u-saf-18, u-saf-19, u-bnp-03, u-bnp-04, u-bnp-05, u-bnp-09, u-bnp-13, u-bnp-16, u-bnp-18, u-lvmh-04, u-lvmh-05, u-lvmh-20).
