# Propositions 1 et 2 : rejeu du retrieval sans LLM (jeu de développement)

Généré par `eval/retrieval_proposals.py`. Lecture : `results/analyse_causale_oracle.md`, section 8.

178 questions avec réponse, 374 faits requis. 1er passage de `src.search.retrieve` (v4, et 1er passage de v5). Écarts appariés à la base, bootstrap 10 000 tirages, graine 0. Passage vérifié : chunk de la page de preuve qui contient la valeur (fait chiffré) ; pour un fait textuel, un chunk de sa page de preuve.

| Variante | Reclassés | Transmis | Passage vérifié transmis | Écart | Page de preuve couverte | Écart | Questions avec tous les passages | Caractères transmis |
|---|---|---|---|---|---|---|---|---|
| base | 20 | 10 | 67.6% | +0.0 pts [+0.0 ; +0.0] | 83.4% | +0.0 pts [+0.0 ; +0.0] | 138 | 13 873 (+0%) |
| P1a tableaux garantis | 20 | 10 (2 réservés) | 69.3% | +1.6 pts [-1.9 ; +6.2] | 85.0% | +1.6 pts [-1.3 ; +5.5] | 135 | 13 485 (-3%) |
| P1c 2 places tableaux | 20 | 10 (2 réservés) | 69.3% | +1.6 pts [-1.4 ; +5.9] | 83.4% | +0.0 pts [-1.2 ; +1.4] | 136 | 13 402 (-3%) |
| P1b K = 12 | 20 | 12 | 71.4% | +3.7 pts [+0.0 ; +8.7] | 83.4% | +0.0 pts [+0.0 ; +0.0] | 140 | 16 576 (+19%) |
| P1b K = 15 | 20 | 15 | 73.0% | +5.3 pts [+0.9 ; +10.6] | 85.6% | +2.1 pts [+0.0 ; +5.7] | 142 | 20 677 (+49%) |
| P2 profondeur 30 | 30 | 10 | 69.3% | +1.6 pts [-2.1 ; +5.8] | 83.2% | -0.3 pts [-5.2 ; +4.3] | 141 | 13 874 (+0%) |
| P2 profondeur 40 | 40 | 10 | 69.0% | +1.3 pts [-2.5 ; +5.6] | 82.9% | -0.5 pts [-5.6 ; +4.3] | 141 | 13 845 (-0%) |
| P1a + P2 (40) | 40 | 10 (2 réservés) | 69.3% | +1.6 pts [-2.8 ; +6.2] | 84.8% | +1.3 pts [-4.7 ; +7.3] | 138 | 13 390 (-3%) |
| P1c + P2 (40) | 40 | 10 (2 réservés) | 67.9% | +0.3 pts [-3.8 ; +4.6] | 82.9% | -0.5 pts [-5.7 ; +4.4] | 136 | 13 405 (-3%) |
| P1b (15) + P2 (40) | 40 | 15 | 74.6% | +7.0 pts [+2.5 ; +12.4] | 87.2% | +3.7 pts [+0.9 ; +7.4] | 146 | 20 676 (+49%) |

## Par niveau de question (passage vérifié transmis)

| Niveau | base | P1a tableaux garantis | P1c 2 places tableaux | P1b K = 12 | P1b K = 15 | P2 profondeur 30 | P2 profondeur 40 | P1a + P2 (40) | P1c + P2 (40) | P1b (15) + P2 (40) |
|---|---|---|---|---|---|---|---|---|---|---|
| contexte | 91% | 91% | 91% | 91% | 96% | 89% | 86% | 88% | 86% | 91% |
| factuel | 62% | 57% | 57% | 62% | 62% | 70% | 70% | 65% | 65% | 70% |
| multi-hop | 66% | 63% | 66% | 66% | 66% | 60% | 59% | 59% | 59% | 68% |
| non classées | 91% | 90% | 90% | 91% | 91% | 97% | 97% | 97% | 96% | 97% |
| tableau | 17% | 32% | 29% | 36% | 40% | 19% | 21% | 25% | 21% | 35% |

## Les 32 faits perdus par retrieval ou reranking dans l'analyse causale

Passage vérifié transmis au 1er passage (v5 peut aussi le trouver au 2e passage).

| Variante | Retrieval | Reranking | Total |
|---|---|---|---|
| base | 0 / 15 | 6 / 17 | 6 / 32 |
| P1a tableaux garantis | 0 / 15 | 7 / 17 | 7 / 32 |
| P1c 2 places tableaux | 0 / 15 | 9 / 17 | 9 / 32 |
| P1b K = 12 | 0 / 15 | 9 / 17 | 9 / 32 |
| P1b K = 15 | 0 / 15 | 12 / 17 | 12 / 32 |
| P2 profondeur 30 | 3 / 15 | 6 / 17 | 9 / 32 |
| P2 profondeur 40 | 4 / 15 | 6 / 17 | 10 / 32 |
| P1a + P2 (40) | 4 / 15 | 6 / 17 | 10 / 32 |
| P1c + P2 (40) | 4 / 15 | 6 / 17 | 10 / 32 |
| P1b (15) + P2 (40) | 4 / 15 | 8 / 17 | 12 / 32 |

Latence du reranker (MPS, 19 questions tirées, graine 0, après chauffe) : profondeur 20 : médiane 2.8 s, P95 3.4 s ; profondeur 40 : médiane 5.4 s, P95 6.6 s.
