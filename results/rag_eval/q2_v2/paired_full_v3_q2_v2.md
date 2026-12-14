# Comparaison appariée `full_v3` / `q2_v2` (200 questions)

Écart q2_v2 − full_v3 et IC 95 % par bootstrap apparié sur les questions (10 000 tirages). Juge v3 dans les deux runs ; métriques indicatives, pas de validation humaine. Oracle non relancé.
Générations de `q2_v2` reprises d'un run à contexte et configuration identiques : 40.

## Toutes les questions (200)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 95% (n = 135) | 98% (n = 140) | +3 pts [-0 ; +7] |
| Correctness (questions) | 94% (n = 138) | 96% (n = 141) | +2 pts [-1 ; +6] |
| Completeness (A, abstention = 0) | 68% (n = 157) | 75% (n = 155) | +6 pts [-0 ; +13] |
| Faithfulness | 99% (n = 138) | 99% (n = 142) | -1 pts [-3 ; +1] |
| Citation Recall | 99% (n = 138) | 100% (n = 142) | +1 pts [-1 ; +2] |
| Citation Precision | 86% (n = 138) | 90% (n = 142) | +3 pts [-3 ; +11] |
| Abstention Recall (U) | 100% (n = 22) | 95% (n = 22) | -5 pts [-15 ; +0] |
| Abstention Precision | 65% (n = 34) | 77% (n = 26) | +12 pts [-2 ; +28] |

## Jeu : questions Claude (100)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 96% (n = 77) | 98% (n = 77) | +1 pts [-0 ; +4] |
| Correctness (questions) | 97% (n = 77) | 97% (n = 77) | +0 pts [-0 ; +0] |
| Completeness (A, abstention = 0) | 95% (n = 79) | 95% (n = 79) | +0 pts [-4 ; +4] |
| Faithfulness | 100% (n = 77) | 99% (n = 78) | -1 pts [-4 ; +1] |
| Citation Recall | 99% (n = 77) | 99% (n = 78) | +0 pts [-3 ; +3] |
| Citation Precision | 89% (n = 77) | 90% (n = 78) | +1 pts [-6 ; +10] |
| Abstention Recall (U) | 100% (n = 20) | 95% (n = 20) | -5 pts [-17 ; +0] |
| Abstention Precision | 95% (n = 21) | 95% (n = 20) | -0 pts [-1 ; +0] |

## Jeu : questions utilisateur (100)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 95% (n = 58) | 98% (n = 63) | +3 pts [-1 ; +10] |
| Correctness (questions) | 90% (n = 61) | 95% (n = 64) | +5 pts [-1 ; +12] |
| Completeness (A, abstention = 0) | 59% (n = 78) | 68% (n = 76) | +8 pts [-1 ; +17] |
| Faithfulness | 99% (n = 61) | 99% (n = 64) | -0 pts [-3 ; +2] |
| Citation Recall | 99% (n = 61) | 100% (n = 64) | +1 pts [+0 ; +3] |
| Citation Precision | 85% (n = 61) | 90% (n = 64) | +4 pts [-4 ; +14] |
| Abstention Recall (U) | 100% (n = 2) | 100% (n = 2) | +0 pts [+0 ; +0] |
| Abstention Precision | 15% (n = 13) | 17% (n = 6) | +1 pts [-23 ; +32] |

## Catégorie : factuel (20)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 14) | 100% (n = 16) | +0 pts [+0 ; +0] |
| Correctness (questions) | 100% (n = 14) | 100% (n = 16) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 76% (n = 17) | 85% (n = 17) | +9 pts [+0 ; +26] |
| Faithfulness | 100% (n = 14) | 100% (n = 16) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 14) | 100% (n = 16) | +0 pts [+0 ; +0] |
| Citation Precision | 79% (n = 14) | 88% (n = 16) | +10 pts [-3 ; +21] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 3) | 0% (n = 1) | +0 pts [+0 ; +0] |

## Catégorie : tableau (20)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 90% (n = 7) | 88% (n = 9) | -2 pts [-18 ; +11] |
| Correctness (questions) | 86% (n = 7) | 78% (n = 9) | -8 pts [-33 ; +10] |
| Completeness (A, abstention = 0) | 40% (n = 11) | 69% (n = 9) | +28 pts [-5 ; +54] |
| Faithfulness | 100% (n = 7) | 100% (n = 9) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 7) | 100% (n = 9) | +0 pts [+0 ; +0] |
| Citation Precision | 74% (n = 7) | 91% (n = 9) | +17 pts [-28 ; +48] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 4) | — (n = 0) | — |

## Catégorie : contexte (20)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 11) | 100% (n = 11) | +0 pts [+0 ; +0] |
| Correctness (questions) | 92% (n = 12) | 100% (n = 11) | +8 pts [+0 ; +27] |
| Completeness (A, abstention = 0) | 52% (n = 15) | 57% (n = 15) | +5 pts [-7 ; +14] |
| Faithfulness | 97% (n = 12) | 100% (n = 11) | +3 pts [+0 ; +9] |
| Citation Recall | 97% (n = 12) | 100% (n = 11) | +3 pts [+0 ; +12] |
| Citation Precision | 100% (n = 12) | 100% (n = 11) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 1) | 0% (n = 1) | +0 pts [+0 ; +0] |

## Catégorie : multi-hop (20)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 90% (n = 13) | 100% (n = 15) | +10 pts [+0 ; +25] |
| Correctness (questions) | 73% (n = 15) | 94% (n = 16) | +20 pts [+1 ; +43] |
| Completeness (A, abstention = 0) | 59% (n = 18) | 65% (n = 18) | +6 pts [-10 ; +19] |
| Faithfulness | 99% (n = 15) | 100% (n = 16) | +1 pts [+0 ; +4] |
| Citation Recall | 98% (n = 15) | 100% (n = 16) | +2 pts [+0 ; +5] |
| Citation Precision | 81% (n = 15) | 83% (n = 16) | +2 pts [-9 ; +11] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 3) | 0% (n = 2) | +0 pts [+0 ; +0] |

## Catégorie : non classées (120)

| Métrique | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 97% (n = 90) | 98% (n = 89) | +1 pts [-0 ; +3] |
| Correctness (questions) | 98% (n = 90) | 98% (n = 89) | -0 pts [-0 ; +0] |
| Completeness (A, abstention = 0) | 89% (n = 96) | 87% (n = 96) | -2 pts [-6 ; +2] |
| Faithfulness | 100% (n = 90) | 98% (n = 90) | -1 pts [-5 ; +1] |
| Citation Recall | 99% (n = 90) | 99% (n = 90) | +0 pts [-3 ; +2] |
| Citation Precision | 91% (n = 90) | 92% (n = 90) | +2 pts [-5 ; +8] |
| Abstention Recall (U) | 100% (n = 22) | 95% (n = 22) | -5 pts [-15 ; +0] |
| Abstention Precision | 96% (n = 23) | 91% (n = 22) | -5 pts [-15 ; +0] |

## Statuts

| | full_v3 | q2_v2 |
|---|---|---|
| attendu answer, statut abstain | 12 | 6 |
| attendu answer, statut answer | 124 | 125 |
| attendu answer, statut clarify | 28 | 31 |
| attendu answer, statut partial | 14 | 16 |
| attendu abstain, statut abstain | 22 | 20 |
| attendu abstain, statut clarify | 0 | 1 |
| attendu abstain, statut partial | 0 | 1 |
| clarifications justifiées | 21 | 24 |
| clarifications injustifiées | 7 | 8 |

### Questions sans réponse (U) auxquelles un run répond

- tte-17 : full_v3 abstain → q2_v2 partial ; réponse : « En mars 2026, TotalEnergies s'est engagée à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français. Le document ne précise pas spécifiquement le prix du SP95. »

### Clarifications qui changent

- sch-02 : answer → clarify (clarification non attendue)
- bnp-06 : clarify → answer (clarification non attendue)
- u-tte-08 : clarify → answer (clarification justifiée)
- u-sch-07 : partial → clarify (clarification justifiée)
- u-saf-07 : abstain → clarify (clarification justifiée)
- u-saf-08 : abstain → clarify (clarification justifiée)
- u-saf-10 : partial → clarify (clarification justifiée)
- u-saf-13 : answer → clarify (clarification non attendue)
- u-saf-15 : clarify → partial (clarification justifiée)
- u-bnp-06 : answer → clarify (clarification non attendue)
- u-bnp-10 : clarify → abstain (clarification non attendue)
- u-bnp-19 : abstain → clarify (clarification justifiée)

## Questions qui progressent (15)

- bnp-06 (non classées) : clarify, non correcte, 0/1 requis → answer, correcte, 1/1 requis
- u-tte-08 (tableau) : clarify, non correcte, 0/2 requis → answer, correcte, 2/2 requis
- u-tte-14 (contexte) : answer, correcte, 4/5 requis → answer, correcte, 5/5 requis
- u-tte-15 (contexte) : answer, correcte, 1/2 requis → answer, correcte, 2/2 requis
- u-tte-16 (multi-hop) : abstain, non correcte, 0/3 requis → partial, correcte, 2/3 requis
- u-sch-08 (contexte) : answer, correcte, 2/3 requis → answer, correcte, 3/3 requis
- u-sch-20 (multi-hop) : abstain, non correcte, 0/4 requis → partial, correcte, 1/4 requis
- u-saf-01 (factuel) : abstain, non correcte, 0/2 requis → answer, correcte, 2/2 requis
- u-saf-03 (factuel) : abstain, non correcte, 0/1 requis → answer, correcte, 1/1 requis
- u-saf-06 (tableau) : abstain, non correcte, 0/12 requis → partial, correcte, 8/12 requis
- u-saf-15 (contexte) : clarify, non correcte, 0/2 requis → partial, correcte, 1/2 requis
- u-saf-16 (multi-hop) : partial, non correcte, 5/6 requis → partial, correcte, 5/6 requis
- u-lvmh-14 (contexte) : partial, non correcte, 0/5 requis → partial, correcte, 1/5 requis
- u-lvmh-18 (multi-hop) : partial, non correcte, 0/2 requis → partial, correcte, 2/2 requis
- u-lvmh-20 (multi-hop) : partial, non correcte, 4/15 requis → partial, correcte, 8/15 requis

## Questions qui reculent (6)

- sch-02 (non classées) : answer, correcte, 1/1 requis → clarify, non correcte, 0/1 requis
- u-sch-07 (contexte) : partial, correcte, 2/2 requis → clarify, non correcte, 0/2 requis
- u-sch-18 (multi-hop) : partial, correcte, 4/5 requis → abstain, non correcte, 0/5 requis
- u-saf-10 (tableau) : partial, correcte, 5/5 requis → clarify, non correcte, 0/5 requis
- u-saf-13 (contexte) : answer, correcte, 1/3 requis → clarify, non correcte, 0/3 requis
- u-bnp-06 (non classées) : answer, correcte, 2/2 requis → clarify, non correcte, 0/2 requis

## Latence et tokens (génération)

| Mesure | full_v3 moyenne (médiane) | q2_v2 moyenne (médiane) | écart moyen [IC 95 %] |
|---|---|---|---|
| Tokens d'entrée | 5437 (5440) | 5700 (5686) | +263 [+248 ; +278] |
| Tokens de sortie | 227 (178) | 233 (168) | +6 [-11 ; +24] |
| Latence LLM (ms) | 1609 (1182) | 2718 (1416) | +1109 [+664 ; +1591] |
| Latence retrieval (ms) | 2593 (2429) | 3210 (2940) | +617 [+360 ; +858] |
| Latence retrieval + LLM (ms) | 4202 (3650) | 5928 (4665) | +1726 [+1278 ; +2223] |

Latences mesurées à des moments différents ; la latence LLM inclut les nouveaux essais après une erreur 429 ou 503 : préférer la médiane.
