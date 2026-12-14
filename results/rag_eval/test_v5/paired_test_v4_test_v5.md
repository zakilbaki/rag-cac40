# Comparaison appariée `test_v4` / `test_v5` (100 questions)

Écart test_v5 − test_v4 et IC 95 % par bootstrap apparié sur les questions (10 000 tirages). Juge v3 dans les deux runs ; métriques indicatives, pas de validation humaine. Oracle non relancé.
Générations de `test_v5` reprises d'un run à contexte et configuration identiques : 0.

## Toutes les questions (100)

| Métrique | test_v4 | test_v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 94% (n = 58) | 92% (n = 63) | -2 pts [-6 ; +1] |
| Correctness (questions) | 90% (n = 59) | 85% (n = 66) | -5 pts [-12 ; +2] |
| Completeness (A, abstention = 0) | 65% (n = 72) | 70% (n = 72) | +5 pts [+0 ; +10] |
| Faithfulness | 100% (n = 61) | 98% (n = 68) | -2 pts [-6 ; +0] |
| Citation Recall | 99% (n = 61) | 99% (n = 68) | +0 pts [-2 ; +3] |
| Citation Precision | 90% (n = 61) | 91% (n = 68) | +0 pts [-10 ; +10] |
| Abstention Recall (U) | 90% (n = 20) | 90% (n = 20) | +0 pts [+0 ; +0] |
| Abstention Precision | 69% (n = 26) | 75% (n = 24) | +6 pts [-5 ; +18] |

## Jeu : jeu de test indépendant (100)

| Métrique | test_v4 | test_v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 94% (n = 58) | 92% (n = 63) | -2 pts [-6 ; +1] |
| Correctness (questions) | 90% (n = 59) | 85% (n = 66) | -5 pts [-12 ; +2] |
| Completeness (A, abstention = 0) | 65% (n = 72) | 70% (n = 72) | +5 pts [+0 ; +10] |
| Faithfulness | 100% (n = 61) | 98% (n = 68) | -2 pts [-6 ; +0] |
| Citation Recall | 99% (n = 61) | 99% (n = 68) | +0 pts [-2 ; +3] |
| Citation Precision | 90% (n = 61) | 91% (n = 68) | +0 pts [-10 ; +10] |
| Abstention Recall (U) | 90% (n = 20) | 90% (n = 20) | +0 pts [+0 ; +0] |
| Abstention Precision | 69% (n = 26) | 75% (n = 24) | +6 pts [-5 ; +18] |

## Catégorie : factuel (21)

| Métrique | test_v4 | test_v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 97% (n = 16) | 94% (n = 18) | -3 pts [-19 ; +8] |
| Correctness (questions) | 94% (n = 16) | 94% (n = 18) | +1 pts [-16 ; +18] |
| Completeness (A, abstention = 0) | 87% (n = 18) | 90% (n = 18) | +3 pts [+0 ; +12] |
| Faithfulness | 100% (n = 16) | 94% (n = 18) | -6 pts [-18 ; +0] |
| Citation Recall | 96% (n = 16) | 97% (n = 18) | +1 pts [-9 ; +12] |
| Citation Precision | 91% (n = 16) | 81% (n = 18) | -10 pts [-38 ; +20] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | — (n = 0) | — (n = 0) | — |

## Catégorie : tableau (21)

| Métrique | test_v4 | test_v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 85% (n = 12) | 85% (n = 13) | -1 pts [-7 ; +4] |
| Correctness (questions) | 77% (n = 13) | 62% (n = 16) | -14 pts [-34 ; +0] |
| Completeness (A, abstention = 0) | 47% (n = 19) | 54% (n = 19) | +7 pts [-2 ; +19] |
| Faithfulness | 100% (n = 13) | 97% (n = 16) | -3 pts [-8 ; +0] |
| Citation Recall | 97% (n = 13) | 98% (n = 16) | +1 pts [-6 ; +10] |
| Citation Precision | 87% (n = 13) | 93% (n = 16) | +6 pts [-15 ; +29] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 4) | 0% (n = 3) | +0 pts [+0 ; +0] |

## Catégorie : contexte (23)

| Métrique | test_v4 | test_v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 17) | 100% (n = 19) | +0 pts [+0 ; +0] |
| Correctness (questions) | 100% (n = 17) | 100% (n = 19) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 81% (n = 20) | 83% (n = 20) | +2 pts [-9 ; +14] |
| Faithfulness | 100% (n = 17) | 100% (n = 19) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 17) | 100% (n = 19) | +0 pts [+0 ; +0] |
| Citation Precision | 93% (n = 17) | 97% (n = 19) | +4 pts [-0 ; +13] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 2) | 0% (n = 1) | +0 pts [+0 ; +0] |

## Catégorie : multi-hop (15)

| Métrique | test_v4 | test_v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 94% (n = 13) | 90% (n = 13) | -4 pts [-16 ; +2] |
| Correctness (questions) | 85% (n = 13) | 77% (n = 13) | -8 pts [-25 ; +0] |
| Completeness (A, abstention = 0) | 57% (n = 15) | 63% (n = 15) | +6 pts [+0 ; +15] |
| Faithfulness | 100% (n = 13) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 13) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Citation Precision | 88% (n = 13) | 86% (n = 13) | -1 pts [-24 ; +23] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 2) | 0% (n = 2) | +0 pts [+0 ; +0] |

## Catégorie : non classées (20)

| Métrique | test_v4 | test_v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | — (n = 0) | — (n = 0) | — |
| Correctness (questions) | — (n = 0) | — (n = 0) | — |
| Completeness (A, abstention = 0) | — (n = 0) | — (n = 0) | — |
| Faithfulness | 100% (n = 2) | 100% (n = 2) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 2) | 100% (n = 2) | +0 pts [+0 ; +0] |
| Citation Precision | 100% (n = 2) | 100% (n = 2) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | 90% (n = 20) | 90% (n = 20) | +0 pts [+0 ; +0] |
| Abstention Precision | 100% (n = 18) | 100% (n = 18) | +0 pts [+0 ; +0] |

## Statuts

| | test_v4 | test_v5 |
|---|---|---|
| attendu answer, statut abstain | 8 | 6 |
| attendu answer, statut answer | 46 | 54 |
| attendu answer, statut clarify | 13 | 8 |
| attendu answer, statut partial | 13 | 12 |
| attendu abstain, statut abstain | 18 | 18 |
| attendu abstain, statut partial | 2 | 2 |
| clarifications justifiées | 8 | 8 |
| clarifications injustifiées | 5 | 0 |

### Questions sans réponse (U) auxquelles un run répond

- t-bnp-17 : test_v4 partial → test_v5 partial ; réponse : « En 2025, le score NPS des banques commerciales de BNP Paribas est en hausse pour un tiers d'entre elles et pour la moitié d'entre elles auprès des clients mass-affluent. En banque privée, le NPS se ma »
- t-tte-17 : test_v4 partial → test_v5 partial ; réponse : « En juillet 2024, Air France-KLM et TotalEnergies ont confirmé leur accord pour la fourniture d'un volume de carburant d'aviation durable allant jusqu'à 1,5 Mt, sur 10 ans, jusqu'à 2035. Les extraits n »

### Clarifications qui changent

- t-lvmh-14 : clarify → partial (clarification non attendue)
- t-saf-14 : clarify → answer (clarification non attendue)
- t-sch-13 : clarify → answer (clarification non attendue)
- t-sch-14 : clarify → answer (clarification non attendue)
- t-tte-14 : clarify → answer (clarification non attendue)

## Questions qui progressent (9)

- t-bnp-12 (multi-hop) : partial, correcte, 2/3 requis → partial, correcte, 3/3 requis
- t-lvmh-03 (factuel) : answer, non correcte, 2/2 requis → answer, correcte, 2/2 requis
- t-lvmh-08 (contexte) : abstain, non correcte, 0/2 requis → answer, correcte, 2/2 requis
- t-sch-04 (tableau) : abstain, non correcte, 0/3 requis → partial, non correcte, 2/3 requis
- t-sch-11 (multi-hop) : partial, correcte, 2/4 requis → partial, correcte, 4/4 requis
- t-sch-13 (factuel) : clarify, non correcte, 0/1 requis → answer, correcte, 1/1 requis
- t-sch-14 (contexte) : clarify, non correcte, 0/2 requis → answer, correcte, 1/2 requis
- t-tte-05 (tableau) : partial, correcte, 2/5 requis → partial, correcte, 3/5 requis
- t-tte-14 (tableau) : clarify, non correcte, 0/2 requis → answer, correcte, 2/2 requis

## Questions qui reculent (3)

- t-lvmh-10 (multi-hop) : partial, correcte, 1/3 requis → answer, non correcte, 1/3 requis
- t-saf-05 (tableau) : partial, correcte, 1/4 requis → abstain, non correcte, 0/4 requis
- t-sch-08 (contexte) : answer, correcte, 3/3 requis → answer, correcte, 1/3 requis

## Latence et tokens (génération)

| Mesure | test_v4 moyenne (médiane) | test_v5 moyenne (médiane) | écart moyen [IC 95 %] |
|---|---|---|---|
| Tokens d'entrée | 5595 (5581) | 7728 (5735) | +2132 [+1591 ; +2684] |
| Tokens de sortie | 243 (238) | 327 (245) | +84 [+53 ; +119] |
| Latence LLM (ms) | 2302 (1610) | 4911 (3837) | +2609 [+1768 ; +3499] |
| Latence retrieval (ms) | 3000 (2857) | 4193 (3021) | +1193 [+831 ; +1555] |
| Latence retrieval + LLM (ms) | 5302 (4423) | 9104 (7499) | +3802 [+2743 ; +4916] |

Latences mesurées à des moments différents ; la latence LLM inclut les nouveaux essais après une erreur 429 ou 503 : préférer la médiane.
