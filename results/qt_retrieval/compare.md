# Avec et sans reranker : RRF seule, décomposition, Query Rewriting, Multi-Query (retrieval seul)

Index `cac40_bgem3`, BM25 et kNN BGE-M3 top 100, RRF (k = 60), 20 candidats reclassés par bge-reranker-v2-m3, top 10. Sans reranker : les 10 premiers de la fusion. Écarts appariés en points, IC 95 % par bootstrap (10000 tirages). Le reranker reste dans la pipeline principale ; générateur, juge et jeu de test inchangés.

## 1. RRF seule contre BASE (178 questions avec réponse)

Contrôle : top 10 de RRF = 10 premiers candidats de BASE pour 178 / 178 questions.

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Page Hit@10 | Hit@1 | Mauvaise société@10 (sans société citée) |
|---|---|---|---|---|---|---|---|---|
| BASE | 80% | 87% | 79% | 85% | 69% | 89% | 60% | 31% |
| RRF | 76% | 85% | 81% | 82% | 64% | 87% | 54% | 34% |

### Écart RRF − BASE par groupe

| Groupe | n | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|---|
| global : toutes | 178 | -3 [-7 ; +1] | -2 [-6 ; +1] | +2 [-3 ; +8] | -3 [-7 ; +1] | -5 [-10 ; -1] |
| catégorie : non classées | 98 | -3 [-7 ; +1] | -1 [-5 ; +2] | +1 [-2 ; +5] | -1 [-5 ; +2] | -6 [-12 ; -1] |
| catégorie : factuel | 20 | -15 [-30 ; -3] | -15 [-30 ; +0] | -4 [-10 ; +0] | -15 [-30 ; +0] | -19 [-31 ; -8] |
| catégorie : tableau | 20 | +5 [-10 ; +20] | +5 [-10 ; +20] | +17 [+1 ; +39] | +5 [-10 ; +20] | +5 [-5 ; +16] |
| catégorie : contexte | 20 | -8 [-20 ; +0] | -7 [-18 ; +0] | -5 [-20 ; +13] | -10 [-25 ; +0] | -15 [-30 ; -3] |
| catégorie : multi-hop | 20 | +5 [-3 ; +15] | +4 [-4 ; +12] | -7 [-16 ; +0] | +0 [-15 ; +15] | +14 [-1 ; +30] |
| jeu : questions Claude | 80 | -3 [-8 ; +1] | -1 [-5 ; +3] | +0 [-4 ; +4] | -1 [-5 ; +3] | -7 [-14 ; +0] |
| jeu : questions utilisateur | 98 | -3 [-9 ; +3] | -3 [-8 ; +3] | +3 [-4 ; +12] | -4 [-10 ; +2] | -4 [-10 ; +2] |
| société dans la question : oui | 127 | -3 [-7 ; +1] | -2 [-6 ; +1] | -2 [-6 ; +2] | -2 [-6 ; +2] | -7 [-13 ; -2] |
| société dans la question : non | 51 | -3 [-11 ; +5] | -1 [-9 ; +7] | +9 [-2 ; +24] | -4 [-14 ; +6] | -0 [-7 ; +7] |
| statut baseline full_v3 : réussite | 118 | -6 [-9 ; -2] | -4 [-8 ; -1] | -2 [-5 ; +0] | -4 [-8 ; -1] | -8 [-13 ; -2] |
| statut baseline full_v3 : échec retrieval | 9 | +22 [+0 ; +56] | +22 [+0 ; +56] | +13 [+0 ; +47] | +22 [+0 ; +56] | +8 [+0 ; +19] |
| statut baseline full_v3 : échec génération (valeur) | 5 | -7 [-20 ; +0] | -8 [-24 ; +0] | +0 [+0 ; +0] | -20 [-60 ; +0] | +2 [+0 ; +5] |
| statut baseline full_v3 : clarification justifiée | 21 | -9 [-25 ; +8] | -6 [-24 ; +10] | +15 [-9 ; +41] | -10 [-29 ; +10] | -0 [-14 ; +13] |
| statut baseline full_v3 : autre échec | 4 | +12 [+0 ; +38] | +12 [+0 ; +38] | -21 [-50 ; +17] | +0 [+0 ; +0] | -3 [-17 ; +8] |
| statut baseline full_v3 : échec génération (omission) | 21 | +3 [+0 ; +9] | +3 [+0 ; +8] | +3 [+0 ; +8] | +5 [+0 ; +14] | -4 [-17 ; +10] |

Questions qui changent : contexte complet gagné 4 (bnp-06, u-tte-16, u-saf-08, u-lvmh-10), perdu 9 (saf-05, sch-05, u-tte-01, u-tte-04, u-tte-09, u-sch-09, u-lvmh-05, u-lvmh-11, u-lvmh-20).

Latence (Mac MPS) : reranker seul, 20 paires, P50 / P95 2.2 / 2.4 s (`latency_rerank.json`, 30 questions) ; RRF seule : encodage + ES + fusion, médiane 53 ms. Aucun token LLM dans les deux cas.

## 2. Transformations avec et sans reranker (40 questions tableau et multi-hop)

Avec reranker : BASE, DEC-global, DEC-quota, QR-ajout, QR-remplace, MQ. Sans reranker (-nr) : les mêmes recherches, top 10 dans l'ordre de la RRF (pour DEC-quota : entrelacement des RRF des sous-questions). QR-ajout : question + requête réécrite (4 listes) ; QR-remplace : requête réécrite seule ; MQ : question + 3 formulations (8 listes). Requêtes : `qt_transforms_40.jsonl` (QR, MQ) et `dec_transforms.jsonl`.

### Transformations et coût

| Technique | appels | replis | requêtes gardées | écartées (nombre / société) | tokens entrée / sortie (moyenne) | latence LLM médiane | appels > 10 s |
|---|---|---|---|---|---|---|---|
| DEC | 40 | 8 | {1: 8, 2: 21, 3: 9, 4: 2} | 0 / 0 | 262 / 69 | 0.7 s | 2 |
| QR | 40 | 0 | {1: 40} | 0 / 0 | 236 / 22 | 0.5 s | 2 |
| MQ | 40 | 0 | {3: 40} | 0 / 0 | 217 / 119 | 0.9 s | 3 |

Les appels > 10 s attendent le limiteur de débit local (15 requêtes par minute, appels en rafale) : la médiane est la valeur à retenir. Latence estimée par question (hors replis) = LLM (médiane) + recherche locale (encodages + ES + fusion, médiane mesurée sans reranker) + reranker (2.4 s en P50 pour 20 paires, `targeted40_latency.json`).

| Config | LLM | recherche locale | reranker | total estimé |
|---|---|---|---|---|
| BASE | 0.0 s | 0.05 s | 2.4 s | 2.5 s |
| DEC-global | 0.7 s | 0.15 s | 2.4 s | 3.2 s |
| DEC-quota | 0.7 s | 0.10 s | 2.4 s | 3.2 s |
| QR-ajout | 0.5 s | 0.10 s | 2.4 s | 3.0 s |
| QR-remplace | 0.5 s | 0.05 s | 2.4 s | 3.0 s |
| MQ | 0.9 s | 0.20 s | 2.4 s | 3.5 s |
| RRF | 0.0 s | 0.05 s | 0.0 s | 0.1 s |
| DEC-global-nr | 0.7 s | 0.15 s | 0.0 s | 0.8 s |
| DEC-quota-nr | 0.7 s | 0.10 s | 0.0 s | 0.8 s |
| QR-ajout-nr | 0.5 s | 0.10 s | 0.0 s | 0.6 s |
| QR-remplace-nr | 0.5 s | 0.05 s | 0.0 s | 0.5 s |
| MQ-nr | 0.9 s | 0.20 s | 0.0 s | 1.1 s |

### Résultats : global (40 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| BASE | 53% | 62% | 65% | 55% | 40% | 66% |
| DEC-global | 54% | 63% | 64% | 55% | 41% | 69% |
| DEC-quota | 52% | 59% | 68% | 50% | 52% | 61% |
| QR-ajout | 59% | 66% | 68% | 57% | 43% | 72% |
| QR-remplace | 55% | 61% | 75% | 48% | 42% | 71% |
| MQ | 51% | 58% | 71% | 48% | 38% | 67% |
| RRF | 58% | 66% | 70% | 57% | 50% | 66% |
| DEC-global-nr | 62% | 71% | 77% | 65% | 47% | 69% |
| DEC-quota-nr | 55% | 63% | 74% | 52% | 43% | 61% |
| QR-ajout-nr | 55% | 62% | 75% | 55% | 48% | 72% |
| QR-remplace-nr | 53% | 55% | 73% | 48% | 40% | 71% |
| MQ-nr | 54% | 63% | 63% | 55% | 48% | 67% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| RRF − BASE | +5 [-4 ; +15] | +4 [-5 ; +14] | +5 [-5 ; +17] | +2 [-8 ; +12] | +9 [+0 ; +19] |
| DEC-global − BASE | +1 [-4 ; +8] | +1 [-4 ; +7] | -1 [-2 ; +0] | +0 [-7 ; +7] | +1 [-0 ; +2] |
| DEC-quota − BASE | -1 [-6 ; +4] | -3 [-10 ; +2] | +3 [-4 ; +11] | -5 [-15 ; +5] | +11 [+3 ; +20] |
| QR-ajout − BASE | +6 [+1 ; +12] | +4 [+0 ; +11] | +3 [-4 ; +11] | +2 [+0 ; +8] | +3 [+0 ; +6] |
| QR-remplace − BASE | +2 [-6 ; +11] | -1 [-12 ; +10] | +10 [-1 ; +21] | -8 [-18 ; +3] | +1 [-6 ; +8] |
| MQ − BASE | -2 [-8 ; +3] | -3 [-11 ; +4] | +6 [+0 ; +14] | -8 [-17 ; +0] | -2 [-5 ; +0] |
| DEC-global-nr − RRF | +4 [-2 ; +12] | +5 [-2 ; +13] | +7 [-1 ; +16] | +8 [+0 ; +17] | -2 [-9 ; +4] |
| DEC-quota-nr − RRF | -3 [-12 ; +6] | -3 [-11 ; +5] | +4 [-5 ; +13] | -5 [-15 ; +5] | -7 [-16 ; +2] |
| QR-ajout-nr − RRF | -3 [-12 ; +7] | -4 [-15 ; +6] | +5 [-5 ; +16] | -2 [-15 ; +10] | -2 [-10 ; +5] |
| QR-remplace-nr − RRF | -5 [-17 ; +7] | -11 [-25 ; +3] | +3 [-10 ; +15] | -10 [-25 ; +5] | -10 [-22 ; +2] |
| MQ-nr − RRF | -4 [-11 ; +3] | -3 [-11 ; +3] | -6 [-17 ; +3] | -2 [-12 ; +8] | -2 [-10 ; +6] |
| DEC-global − DEC-global-nr | -8 [-16 ; -1] | -8 [-16 ; -2] | -13 [-26 ; -1] | -10 [-20 ; -2] | -6 [-15 ; +2] |
| DEC-quota − DEC-quota-nr | -4 [-11 ; +3] | -4 [-12 ; +2] | -6 [-14 ; +1] | -3 [-12 ; +5] | +9 [+1 ; +18] |
| QR-ajout − QR-ajout-nr | +3 [-7 ; +13] | +4 [-6 ; +15] | -7 [-18 ; +3] | +2 [-10 ; +15] | -5 [-19 ; +9] |
| QR-remplace − QR-remplace-nr | +2 [-9 ; +13] | +6 [-7 ; +18] | +2 [-5 ; +9] | +0 [-15 ; +13] | +2 [-13 ; +16] |
| MQ − MQ-nr | -3 [-10 ; +2] | -5 [-12 ; +0] | +8 [-1 ; +19] | -8 [-17 ; +0] | -9 [-20 ; +1] |

### Résultats : tableau (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| BASE | 48% | 48% | 48% | 45% | 25% | 65% |
| DEC-global | 52% | 52% | 48% | 50% | 26% | 70% |
| DEC-quota | 48% | 48% | 59% | 45% | 35% | 60% |
| QR-ajout | 52% | 52% | 58% | 50% | 26% | 70% |
| QR-remplace | 48% | 48% | 70% | 45% | 27% | 70% |
| MQ | 42% | 42% | 62% | 40% | 24% | 60% |
| RRF | 52% | 52% | 65% | 50% | 30% | 65% |
| DEC-global-nr | 62% | 62% | 77% | 60% | 31% | 70% |
| DEC-quota-nr | 52% | 52% | 70% | 50% | 30% | 60% |
| QR-ajout-nr | 50% | 50% | 74% | 50% | 34% | 70% |
| QR-remplace-nr | 50% | 50% | 71% | 50% | 33% | 70% |
| MQ-nr | 50% | 50% | 52% | 50% | 29% | 60% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| RRF − BASE | +5 [-10 ; +20] | +5 [-10 ; +20] | +17 [+1 ; +39] | +5 [-10 ; +20] | +5 [-5 ; +16] |
| DEC-global − BASE | +5 [+0 ; +15] | +5 [+0 ; +15] | +0 [+0 ; +0] | +5 [+0 ; +15] | +2 [-0 ; +5] |
| DEC-quota − BASE | +0 [+0 ; +0] | +0 [+0 ; +0] | +12 [+0 ; +25] | +0 [+0 ; +0] | +10 [+0 ; +23] |
| QR-ajout − BASE | +5 [+0 ; +15] | +5 [+0 ; +15] | +10 [+0 ; +25] | +5 [+0 ; +15] | +1 [-0 ; +3] |
| QR-remplace − BASE | +0 [-15 ; +15] | +0 [-15 ; +15] | +22 [+4 ; +37] | +0 [-15 ; +15] | +3 [-1 ; +7] |
| MQ − BASE | -5 [-15 ; +0] | -5 [-15 ; +0] | +14 [+3 ; +30] | -5 [-15 ; +0] | -1 [-2 ; +0] |
| DEC-global-nr − RRF | +10 [+0 ; +25] | +10 [+0 ; +25] | +12 [+0 ; +23] | +10 [+0 ; +25] | +2 [-1 ; +4] |
| DEC-quota-nr − RRF | +0 [-15 ; +15] | +0 [-15 ; +15] | +4 [-14 ; +21] | +0 [-15 ; +15] | +0 [-2 ; +3] |
| QR-ajout-nr − RRF | -3 [-20 ; +15] | -3 [-20 ; +15] | +9 [-11 ; +27] | +0 [-20 ; +20] | +4 [-1 ; +10] |
| QR-remplace-nr − RRF | -3 [-25 ; +20] | -3 [-25 ; +20] | +6 [-15 ; +25] | +0 [-25 ; +25] | +3 [-7 ; +15] |
| MQ-nr − RRF | -3 [-15 ; +7] | -3 [-15 ; +7] | -13 [-31 ; +0] | +0 [-15 ; +15] | -0 [-12 ; +12] |
| DEC-global − DEC-global-nr | -10 [-25 ; +0] | -10 [-25 ; +0] | -29 [-48 ; -11] | -10 [-25 ; +0] | -5 [-16 ; +5] |
| DEC-quota − DEC-quota-nr | -5 [-15 ; +0] | -5 [-15 ; +0] | -10 [-25 ; +4] | -5 [-15 ; +0] | +5 [-4 ; +17] |
| QR-ajout − QR-ajout-nr | +3 [-15 ; +20] | +3 [-15 ; +20] | -16 [-33 ; +2] | +0 [-20 ; +20] | -8 [-22 ; +4] |
| QR-remplace − QR-remplace-nr | -3 [-22 ; +18] | -3 [-22 ; +18] | -1 [-13 ; +8] | -5 [-25 ; +15] | -6 [-24 ; +12] |
| MQ − MQ-nr | -8 [-20 ; +0] | -8 [-20 ; +0] | +10 [-6 ; +31] | -10 [-25 ; +0] | -6 [-23 ; +12] |

### Résultats : multi-hop (20 questions)

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 | Pool Recall@20 |
|---|---|---|---|---|---|---|
| BASE | 58% | 76% | 81% | 65% | 56% | 67% |
| DEC-global | 56% | 73% | 80% | 60% | 56% | 67% |
| DEC-quota | 56% | 70% | 76% | 55% | 68% | 63% |
| QR-ajout | 65% | 80% | 77% | 65% | 60% | 74% |
| QR-remplace | 63% | 74% | 80% | 50% | 56% | 72% |
| MQ | 60% | 74% | 80% | 55% | 53% | 74% |
| RRF | 64% | 80% | 74% | 65% | 69% | 67% |
| DEC-global-nr | 62% | 79% | 77% | 70% | 63% | 67% |
| DEC-quota-nr | 58% | 73% | 79% | 55% | 55% | 63% |
| QR-ajout-nr | 61% | 74% | 76% | 60% | 61% | 74% |
| QR-remplace-nr | 56% | 60% | 74% | 45% | 47% | 72% |
| MQ-nr | 59% | 76% | 74% | 60% | 66% | 74% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| RRF − BASE | +5 [-3 ; +15] | +4 [-4 ; +12] | -7 [-16 ; +0] | +0 [-15 ; +15] | +14 [-1 ; +30] |
| DEC-global − BASE | -3 [-8 ; +0] | -3 [-8 ; +0] | -1 [-5 ; +0] | -5 [-15 ; +0] | -0 [-1 ; +0] |
| DEC-quota − BASE | -2 [-12 ; +7] | -6 [-20 ; +5] | -6 [-13 ; +0] | -10 [-30 ; +10] | +12 [+0 ; +25] |
| QR-ajout − BASE | +7 [+0 ; +14] | +4 [+0 ; +11] | -4 [-11 ; +0] | +0 [+0 ; +0] | +4 [+0 ; +11] |
| QR-remplace − BASE | +5 [-5 ; +13] | -2 [-20 ; +15] | -1 [-13 ; +8] | -15 [-30 ; +0] | +0 [-14 ; +12] |
| MQ − BASE | +2 [-4 ; +9] | -2 [-13 ; +9] | -1 [-5 ; +0] | -10 [-25 ; +0] | -3 [-9 ; +1] |
| DEC-global-nr − RRF | -2 [-8 ; +4] | -1 [-7 ; +6] | +3 [-8 ; +15] | +5 [+0 ; +15] | -6 [-19 ; +6] |
| DEC-quota-nr − RRF | -6 [-16 ; +3] | -7 [-14 ; +0] | +4 [-3 ; +14] | -10 [-25 ; +0] | -14 [-33 ; +4] |
| QR-ajout-nr − RRF | -3 [-10 ; +4] | -6 [-18 ; +4] | +1 [-4 ; +9] | -5 [-20 ; +10] | -8 [-22 ; +4] |
| QR-remplace-nr − RRF | -7 [-17 ; +1] | -20 [-36 ; -5] | +0 [-14 ; +13] | -20 [-40 ; -5] | -23 [-43 ; -4] |
| MQ-nr − RRF | -5 [-15 ; +4] | -3 [-13 ; +4] | +0 [-12 ; +11] | -5 [-20 ; +10] | -3 [-14 ; +6] |
| DEC-global − DEC-global-nr | -6 [-15 ; +1] | -6 [-13 ; +0] | +3 [-5 ; +10] | -10 [-25 ; +0] | -8 [-22 ; +4] |
| DEC-quota − DEC-quota-nr | -2 [-12 ; +7] | -3 [-15 ; +5] | -3 [-8 ; +0] | +0 [-15 ; +15] | +13 [-0 ; +27] |
| QR-ajout − QR-ajout-nr | +4 [-5 ; +14] | +5 [-5 ; +19] | +1 [-6 ; +12] | +5 [-10 ; +20] | -1 [-25 ; +23] |
| QR-remplace − QR-remplace-nr | +6 [-3 ; +16] | +14 [+1 ; +28] | +6 [-2 ; +17] | +5 [-10 ; +20] | +9 [-13 ; +32] |
| MQ − MQ-nr | +1 [-4 ; +8] | -2 [-8 ; +3] | +6 [+0 ; +14] | -5 [-15 ; +0] | -13 [-25 ; -3] |

### DEC-route (exploratoire, défini après lecture des résultats)

DEC-global sans reranker quand la décomposition donne au moins 2 sous-questions (32 questions), BASE sinon (8 questions). L'appel de décomposition est fait pour toutes les questions : latence estimée 0.8 s si décomposée, 3.1 s sinon.

| Config | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| BASE | 53% | 62% | 65% | 55% | 40% |
| DEC-route | 59% | 68% | 75% | 62% | 47% |

| Écart (pts) [IC 95 %] | Page Recall@10 | Fact Page Recall@10 | Value Recall@10 | Contexte complet@10 | MRR@10 |
|---|---|---|---|---|---|
| DEC-route − BASE (global) | +6 [-1 ; +14] | +7 [+1 ; +14] | +10 [-1 ; +23] | +7 [+0 ; +17] | +7 [-0 ; +15] |
| DEC-route − BASE (tableau) | +10 [+0 ; +25] | +10 [+0 ; +25] | +25 [+7 ; +43] | +10 [+0 ; +25] | +7 [+1 ; +16] |
| DEC-route − BASE (multi-hop) | +1 [-3 ; +8] | +3 [+0 ; +8] | -4 [-11 ; +0] | +5 [+0 ; +15] | +7 [-4 ; +22] |

### Questions qui changent (40 questions)

- RRF contre BASE : contexte complet gagné 3 (u-tte-16, u-saf-08, u-lvmh-10), perdu 2 (u-tte-09, u-lvmh-20).
- DEC-global contre BASE : contexte complet gagné 1 (u-sch-11), perdu 1 (u-lvmh-19).
- DEC-quota contre BASE : contexte complet gagné 1 (u-tte-16), perdu 3 (u-sch-18, u-lvmh-19, u-lvmh-20).
- QR-ajout contre BASE : contexte complet gagné 1 (u-sch-11), perdu 0 (—).
- QR-remplace contre BASE : contexte complet gagné 1 (u-tte-06), perdu 4 (u-sch-19, u-saf-07, u-saf-18, u-saf-19).
- MQ contre BASE : contexte complet gagné 0 (—), perdu 3 (u-tte-09, u-saf-19, u-lvmh-20).
- DEC-global-nr contre RRF : contexte complet gagné 3 (u-tte-09, u-sch-11, u-lvmh-20), perdu 0 (—).
- DEC-quota-nr contre RRF : contexte complet gagné 1 (u-tte-09), perdu 3 (u-tte-20, u-lvmh-10, u-lvmh-19).
- QR-ajout-nr contre RRF : contexte complet gagné 3 (u-tte-09, u-tte-10, u-lvmh-20), perdu 4 (u-saf-07, u-saf-18, u-lvmh-10, u-lvmh-19).
- QR-remplace-nr contre RRF : contexte complet gagné 3 (u-tte-09, u-tte-10, u-sch-11), perdu 7 (u-sch-19, u-saf-06, u-saf-07, u-saf-18, u-saf-19, u-lvmh-10, u-lvmh-16).
- MQ-nr contre RRF : contexte complet gagné 2 (u-tte-10, u-lvmh-20), perdu 3 (u-tte-16, u-saf-08, u-saf-19).
- DEC-route contre BASE : contexte complet gagné 3 (u-tte-16, u-sch-11, u-lvmh-10), perdu 0 (—).

## 3. Recommandation

1. **Pipeline principale : garder BASE (RRF + reranker).** Sur les 178 questions, retirer le reranker fait perdre 5 pts de MRR (IC excluant 0) et 6 pts de Hit@1, et 15 pts de Page Recall en factuel ; il ne gagne qu'en tableau et multi-hop, sans écart significatif hors Value Recall en tableau.
2. **À confirmer en priorité : QR-ajout avec reranker.** Seul gain régulier avec le reranker : Page Recall@10 +6 pts (IC [+1 ; +12]), multi-hop +7, tableau +5, aucun contexte complet perdu, pour un appel court (environ 240 tokens d'entrée, 22 de sortie, 0,5 s). La requête réécrite sert à amener de meilleurs candidats dans les 20 reclassés (Pool Recall@20 66 → 72 %) : sans reranker, elle ne fait pas mieux que RRF. Elle remplit les deux premières conditions de la règle de passage ; la troisième (bruit du LLM) reste à mesurer. Suite : 178 questions (138 appels) et une seconde génération sur ces 40 questions.
3. **Piste exploratoire : la décomposition comme aiguillage (DEC-route).** DEC-global sans reranker est la meilleure configuration brute sur ces 40 questions ; utilisée seulement quand la question se décompose, avec BASE sinon, elle gagne environ 7 pts de Contexte complet (section 2, DEC-route). Ce choix est fait après coup sur les mêmes questions, et retirer le reranker nuit aux questions factuelles et de contexte : à tester sur les 178 questions (138 appels) avant toute conclusion, en surveillant les questions simples décomposées.
4. **À écarter pour l'instant :** MQ (Contexte complet −8 pts avec reranker, rien de mieux sans), QR-remplace (4 contextes complets perdus), DEC-quota (première preuve plus haute, mais faits perdus en multi-hop) et le contexte enrichi pour le reranker (non concluant, `targeted40.md`).
5. Hors Query Transformations : le reranker est le goulot sur les tableaux. Combiner son score avec le rang de la RRF, plutôt que de le remplacer, serait un essai local gratuit à faire avant de toucher à la pipeline.

## 4. Limites

- 40 questions pour les transformations (20 par catégorie) : seuls des écarts d'environ 10 points sont lisibles ; les choix faits ici restent à confirmer sur d'autres questions.
- Une seule génération par transformation : le bruit du LLM n'est pas mesuré.
- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).
- Retrieval seul : l'effet sur les réponses n'est pas mesuré (générateur et juge inchangés, aucun appel au juge).
- Latences mesurées sur Mac (MPS) ; le reranker serait bien plus rapide sur un GPU serveur.
