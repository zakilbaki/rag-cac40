# Comparaison appariée `q2_v2` / `adaptive_v1` (200 questions)

Écart adaptive_v1 − q2_v2 et IC 95 % par bootstrap apparié sur les questions (10 000 tirages). Juge v3 dans les deux runs ; métriques indicatives, pas de validation humaine. Oracle non relancé.
Générations de `adaptive_v1` reprises d'un run à contexte et configuration identiques : 0.

## Toutes les questions (200)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 140) | 98% (n = 152) | +0 pts [+0 ; +0] |
| Correctness (questions) | 96% (n = 141) | 97% (n = 153) | +0 pts [+0 ; +1] |
| Completeness (A, abstention = 0) | 75% (n = 155) | 78% (n = 159) | +4 pts [-1 ; +8] |
| Faithfulness | 99% (n = 142) | 99% (n = 154) | +1 pts [+0 ; +2] |
| Citation Recall | 100% (n = 142) | 100% (n = 154) | +0 pts [+0 ; +0] |
| Citation Precision | 90% (n = 142) | 88% (n = 154) | -2 pts [-6 ; +2] |
| Abstention Recall (U) | 95% (n = 22) | 95% (n = 22) | +0 pts [+0 ; +0] |
| Abstention Precision | 77% (n = 26) | 83% (n = 24) | +6 pts [-9 ; +23] |

## Jeu : questions Claude (100)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 77) | 98% (n = 80) | +0 pts [+0 ; +0] |
| Correctness (questions) | 97% (n = 77) | 98% (n = 80) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 95% (n = 79) | 98% (n = 80) | +3 pts [+0 ; +6] |
| Faithfulness | 99% (n = 78) | 99% (n = 81) | +0 pts [+0 ; +0] |
| Citation Recall | 99% (n = 78) | 99% (n = 81) | +0 pts [+0 ; +0] |
| Citation Precision | 90% (n = 78) | 89% (n = 81) | -1 pts [-3 ; +1] |
| Abstention Recall (U) | 95% (n = 20) | 95% (n = 20) | +0 pts [+0 ; +0] |
| Abstention Precision | 95% (n = 20) | 100% (n = 19) | +5 pts [+0 ; +17] |

## Jeu : questions utilisateur (100)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 63) | 98% (n = 72) | +0 pts [+0 ; +1] |
| Correctness (questions) | 95% (n = 64) | 96% (n = 73) | +1 pts [+0 ; +2] |
| Completeness (A, abstention = 0) | 68% (n = 76) | 72% (n = 79) | +4 pts [-2 ; +10] |
| Faithfulness | 99% (n = 64) | 100% (n = 73) | +1 pts [+0 ; +3] |
| Citation Recall | 100% (n = 64) | 100% (n = 73) | +0 pts [+0 ; +0] |
| Citation Precision | 90% (n = 64) | 88% (n = 73) | -2 pts [-8 ; +3] |
| Abstention Recall (U) | 100% (n = 2) | 100% (n = 2) | +0 pts [+0 ; +0] |
| Abstention Precision | 17% (n = 6) | 20% (n = 5) | +3 pts [-17 ; +33] |

## Catégorie : factuel (20)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 16) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Correctness (questions) | 100% (n = 16) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 85% (n = 17) | 88% (n = 17) | +3 pts [+0 ; +10] |
| Faithfulness | 100% (n = 16) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 16) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Precision | 88% (n = 16) | 89% (n = 17) | +0 pts [+0 ; +1] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 1) | — (n = 0) | — |

## Catégorie : tableau (20)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 88% (n = 9) | 88% (n = 9) | +0 pts [+0 ; +0] |
| Correctness (questions) | 78% (n = 9) | 78% (n = 9) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 69% (n = 9) | 56% (n = 11) | -12 pts [-37 ; +0] |
| Faithfulness | 100% (n = 9) | 100% (n = 9) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 9) | 100% (n = 9) | +0 pts [+0 ; +0] |
| Citation Precision | 91% (n = 9) | 91% (n = 9) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | — (n = 0) | 0% (n = 2) | — |

## Catégorie : contexte (20)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 11) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Correctness (questions) | 100% (n = 11) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 57% (n = 15) | 61% (n = 16) | +4 pts [+0 ; +11] |
| Faithfulness | 100% (n = 11) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 11) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Citation Precision | 100% (n = 11) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 1) | 0% (n = 1) | +0 pts [+0 ; +0] |

## Catégorie : multi-hop (20)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 15) | 100% (n = 16) | +0 pts [+0 ; +0] |
| Correctness (questions) | 94% (n = 16) | 94% (n = 17) | +0 pts [+0 ; +2] |
| Completeness (A, abstention = 0) | 65% (n = 18) | 69% (n = 18) | +4 pts [-7 ; +15] |
| Faithfulness | 100% (n = 16) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 16) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Precision | 83% (n = 16) | 78% (n = 17) | -4 pts [-19 ; +7] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 2) | 0% (n = 1) | +0 pts [+0 ; +0] |

## Catégorie : non classées (120)

| Métrique | q2_v2 | adaptive_v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 89) | 98% (n = 97) | +0 pts [+0 ; +1] |
| Correctness (questions) | 98% (n = 89) | 98% (n = 97) | +0 pts [+0 ; +1] |
| Completeness (A, abstention = 0) | 87% (n = 96) | 97% (n = 97) | +10 pts [+3 ; +17] |
| Faithfulness | 98% (n = 90) | 99% (n = 98) | +1 pts [+0 ; +3] |
| Citation Recall | 99% (n = 90) | 99% (n = 98) | +0 pts [+0 ; +0] |
| Citation Precision | 92% (n = 90) | 92% (n = 98) | -0 pts [-2 ; +1] |
| Abstention Recall (U) | 95% (n = 22) | 95% (n = 22) | +0 pts [+0 ; +0] |
| Abstention Precision | 91% (n = 22) | 100% (n = 20) | +9 pts [+0 ; +23] |

## Statuts

| | q2_v2 | adaptive_v1 |
|---|---|---|
| attendu answer, statut abstain | 6 | 4 |
| attendu answer, statut answer | 125 | 134 |
| attendu answer, statut clarify | 31 | 21 |
| attendu answer, statut partial | 16 | 19 |
| attendu abstain, statut abstain | 20 | 20 |
| attendu abstain, statut answer | 0 | 1 |
| attendu abstain, statut clarify | 1 | 1 |
| attendu abstain, statut partial | 1 | 0 |
| clarifications justifiées | 24 | 20 |
| clarifications injustifiées | 8 | 2 |

### Questions sans réponse (U) auxquelles un run répond

- tte-17 : q2_v2 partial → adaptive_v1 answer ; réponse : « Au 1er mars 2026, TotalEnergies s'est engagé à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français. »

### Clarifications qui changent

- sch-02 : clarify → answer (clarification non attendue)
- bnp-14 : clarify → answer (clarification justifiée)
- u-sch-09 : clarify → partial (clarification justifiée)
- u-sch-15 : clarify → abstain (clarification justifiée)
- u-saf-07 : clarify → abstain (clarification justifiée)
- u-saf-13 : clarify → answer (clarification non attendue)
- u-bnp-06 : clarify → answer (clarification non attendue)
- u-bnp-11 : clarify → answer (clarification non attendue)
- u-bnp-14 : clarify → partial (clarification non attendue)
- u-bnp-18 : clarify → answer (clarification non attendue)

## Questions qui progressent (15)

- lvmh-01 (non classées) : abstain, non correcte, 0/1 requis → answer, correcte, 1/1 requis
- sch-02 (non classées) : clarify, non correcte, 0/1 requis → answer, correcte, 1/1 requis
- bnp-14 (non classées) : clarify, non correcte, 0/1 requis → answer, correcte, 1/1 requis
- u-tte-17 (multi-hop) : partial, correcte, 3/4 requis → partial, correcte, 4/4 requis
- u-sch-09 (contexte) : clarify, non correcte, 0/2 requis → partial, correcte, 2/2 requis
- u-sch-18 (multi-hop) : abstain, non correcte, 0/5 requis → partial, correcte, 3/5 requis
- u-saf-13 (contexte) : clarify, non correcte, 0/3 requis → answer, correcte, 1/3 requis
- u-saf-16 (multi-hop) : partial, correcte, 5/6 requis → partial, correcte, 6/6 requis
- u-saf-18 (multi-hop) : partial, correcte, 2/4 requis → partial, correcte, 3/4 requis
- u-bnp-06 (non classées) : clarify, non correcte, 0/2 requis → answer, correcte, 2/2 requis
- u-bnp-10 (non classées) : abstain, non correcte, 0/2 requis → answer, correcte, 2/2 requis
- u-bnp-11 (non classées) : clarify, non correcte, 0/1 requis → answer, correcte, 1/1 requis
- u-bnp-14 (non classées) : clarify, non correcte, 0/2 requis → partial, correcte, 2/2 requis
- u-bnp-18 (non classées) : clarify, non correcte, 0/2 requis → answer, correcte, 2/2 requis
- u-lvmh-01 (factuel) : abstain, non correcte, 0/3 requis → answer, correcte, 1/3 requis

## Questions qui reculent (1)

- u-sch-17 (multi-hop) : partial, correcte, 6/6 requis → partial, correcte, 3/6 requis

## Latence et tokens (génération)

| Mesure | q2_v2 moyenne (médiane) | adaptive_v1 moyenne (médiane) | écart moyen [IC 95 %] |
|---|---|---|---|
| Tokens d'entrée | 5700 (5686) | 7094 (5814) | +1395 [+1047 ; +1748] |
| Tokens de sortie | 233 (168) | 290 (172) | +56 [+33 ; +82] |
| Latence LLM (ms) | 2718 (1416) | 2913 (1654) | +196 [-18 ; +393] |
| Latence retrieval (ms) | 3210 (2940) | 3872 (2959) | +662 [+339 ; +985] |
| Latence retrieval + LLM (ms) | 5928 (4665) | 6786 (4745) | +858 [+400 ; +1315] |

Latences mesurées à des moments différents ; la latence LLM inclut les nouveaux essais après une erreur 429 ou 503 : préférer la médiane.
