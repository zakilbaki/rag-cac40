# Génération avec BASE, Q0 et Q2 (40 questions tableau et multi-hop)

Même générateur, même prompt, juge v3. Q0 = BASE + représentation C pour le reranker ; Q2 = Q0 + 2 candidats de `cac40_tables` (configuration retenue). Une question au contexte identique à BASE reprend la génération et le jugement de BASE. Écarts appariés, IC 95 % par bootstrap (10 000 tirages).

- Contexte identique à BASE (mêmes 10 chunks, même ordre) : Q0 6 / 40 ; Q2 2 / 40 ; Q2_v2 0 / 40.
- Bruit de génération (ctx_ab, même contexte regénéré, 40 autres questions) : voir `results/rag_eval/ctx_ab/report.md`, ligne A2 − A.

- Q2_v2 = contexte Q2, prompt v2 (`RAG_PROMPT=v2`) et contrôle numérique v2 (`NUMERIC_CHECK=v2`) ; Q2_v2 − Q2 mesure l'intervention sur la génération, à contexte identique.

## Les 40 questions (40)

| Métrique | BASE | Q0 | Q2 | Q2_v2 | Q0 − BASE | Q2 − BASE | Q2 − Q0 | Q2_v2 − Q2 |
|---|---|---|---|---|---|---|---|---|
| Correctness (faits) | 90% | 94% | 96% | 97% | +4 pts [-6 ; +17] | +6 pts [-3 ; +19] | +2 pts [-2 ; +8] | +0 pts [-3 ; +4] |
| Correctness (questions) | 77% | 79% | 79% | 88% | +2 pts [-10 ; +14] | +2 pts [-16 ; +19] | +0 pts [-12 ; +12] | +9 pts [+0 ; +22] |
| Completeness (A, abstention = 0) | 53% | 58% | 58% | 66% | +5 pts [-10 ; +19] | +5 pts [-10 ; +19] | +0 pts [+0 ; +0] | +8 pts [+1 ; +16] |
| Faithfulness | 99% | 98% | 99% | 100% | -2 pts [-6 ; +2] | -0 pts [-3 ; +2] | +1 pts [+0 ; +5] | +1 pts [+0 ; +3] |
| Citation Recall | 99% | 100% | 99% | 100% | +1 pts [+0 ; +3] | -0 pts [-1 ; +0] | -1 pts [-4 ; +0] | +1 pts [+0 ; +4] |
| Citation Precision | 78% | 77% | 79% | 86% | -1 pts [-16 ; +11] | +0 pts [-18 ; +18] | +1 pts [-11 ; +13] | +7 pts [-8 ; +21] |

Statuts : BASE abstain 7, answer 11, clarify 11, partial 11 ; Q0 abstain 3, answer 11, clarify 13, partial 13 ; Q2 abstain 3, answer 12, clarify 13, partial 12 ; Q2_v2 abstain 2, answer 13, clarify 13, partial 12

## tableau (20)

| Métrique | BASE | Q0 | Q2 | Q2_v2 | Q0 − BASE | Q2 − BASE | Q2 − Q0 | Q2_v2 − Q2 |
|---|---|---|---|---|---|---|---|---|
| Correctness (faits) | 90% | 86% | 90% | 88% | -4 pts [-24 ; +7] | +0 pts [-11 ; +10] | +4 pts [+0 ; +20] | -2 pts [-15 ; +5] |
| Correctness (questions) | 86% | 75% | 75% | 78% | -11 pts [-38 ; +6] | -11 pts [-38 ; +6] | +0 pts [+0 ; +0] | +3 pts [+0 ; +13] |
| Completeness (A, abstention = 0) | 40% | 50% | 50% | 69% | +10 pts [-21 ; +33] | +10 pts [-21 ; +33] | +0 pts [+0 ; +0] | +19 pts [+3 ; +39] |
| Faithfulness | 100% | 97% | 97% | 100% | -3 pts [-10 ; +0] | -3 pts [-10 ; +0] | +0 pts [+0 ; +0] | +3 pts [+0 ; +10] |
| Citation Recall | 100% | 100% | 100% | 100% | +0 pts [+0 ; +0] | +0 pts [+0 ; +0] | +0 pts [+0 ; +0] | +0 pts [+0 ; +0] |
| Citation Precision | 74% | 61% | 77% | 91% | -13 pts [-50 ; +18] | +3 pts [-44 ; +48] | +17 pts [+0 ; +43] | +14 pts [-24 ; +43] |

Statuts : BASE abstain 4, answer 5, clarify 9, partial 2 ; Q0 abstain 1, answer 5, clarify 11, partial 3 ; Q2 abstain 1, answer 5, clarify 11, partial 3 ; Q2_v2 answer 6, clarify 11, partial 3

## multi-hop (20)

| Métrique | BASE | Q0 | Q2 | Q2_v2 | Q0 − BASE | Q2 − BASE | Q2 − Q0 | Q2_v2 − Q2 |
|---|---|---|---|---|---|---|---|---|
| Correctness (faits) | 90% | 97% | 98% | 100% | +7 pts [-6 ; +23] | +9 pts [-4 ; +24] | +2 pts [-4 ; +8] | +2 pts [+0 ; +5] |
| Correctness (questions) | 73% | 81% | 81% | 94% | +8 pts [-2 ; +24] | +8 pts [-14 ; +31] | +0 pts [-18 ; +18] | +12 pts [+0 ; +29] |
| Completeness (A, abstention = 0) | 59% | 61% | 61% | 65% | +2 pts [-15 ; +17] | +2 pts [-15 ; +17] | +0 pts [+0 ; +0] | +4 pts [-3 ; +12] |
| Faithfulness | 99% | 98% | 100% | 100% | -1 pts [-6 ; +3] | +1 pts [+0 ; +4] | +2 pts [+0 ; +7] | +0 pts [+0 ; +0] |
| Citation Recall | 98% | 100% | 98% | 100% | +2 pts [+0 ; +5] | -0 pts [-1 ; +0] | -2 pts [-5 ; +0] | +2 pts [+0 ; +5] |
| Citation Precision | 81% | 84% | 79% | 83% | +4 pts [-2 ; +13] | -1 pts [-16 ; +11] | -5 pts [-20 ; +3] | +3 pts [-11 ; +19] |

Statuts : BASE abstain 3, answer 6, clarify 2, partial 9 ; Q0 abstain 2, answer 6, clarify 2, partial 10 ; Q2 abstain 2, answer 7, clarify 2, partial 9 ; Q2_v2 abstain 2, answer 7, clarify 2, partial 9

## Questions qui changent (correcte = toutes les affirmations justes et faits requis présents)

### Q0 contre BASE

- u-tte-06 (tableau) : abstain, non correcte, 0/3 requis → partial, non correcte, 0/3 requis
- u-tte-16 (multi-hop) : abstain, non correcte, 0/3 requis → partial, correcte, 3/3 requis
- u-sch-17 (multi-hop) : partial, correcte, 6/6 requis → partial, correcte, 4/6 requis
- u-sch-18 (multi-hop) : partial, correcte, 4/5 requis → abstain, non correcte, 0/5 requis
- u-sch-20 (multi-hop) : abstain, non correcte, 0/4 requis → partial, correcte, 1/4 requis
- u-saf-06 (tableau) : abstain, non correcte, 0/12 requis → partial, correcte, 6/12 requis
- u-saf-08 (tableau) : abstain, non correcte, 0/3 requis → clarify, non correcte, 0/3 requis
- u-saf-10 (tableau) : partial, correcte, 5/5 requis → clarify, non correcte, 0/5 requis
- u-lvmh-09 (tableau) : partial, correcte, 2/3 requis → partial, correcte, 1/3 requis
- u-lvmh-20 (multi-hop) : partial, non correcte, 4/15 requis → partial, correcte, 8/15 requis

### Q2 contre BASE

- u-tte-06 (tableau) : abstain, non correcte, 0/3 requis → partial, non correcte, 0/3 requis
- u-tte-16 (multi-hop) : abstain, non correcte, 0/3 requis → partial, correcte, 3/3 requis
- u-tte-18 (multi-hop) : partial, correcte, 2/3 requis → answer, correcte, 2/3 requis
- u-sch-17 (multi-hop) : partial, correcte, 6/6 requis → partial, non correcte, 4/6 requis
- u-sch-18 (multi-hop) : partial, correcte, 4/5 requis → abstain, non correcte, 0/5 requis
- u-sch-20 (multi-hop) : abstain, non correcte, 0/4 requis → partial, correcte, 1/4 requis
- u-saf-06 (tableau) : abstain, non correcte, 0/12 requis → partial, correcte, 6/12 requis
- u-saf-08 (tableau) : abstain, non correcte, 0/3 requis → clarify, non correcte, 0/3 requis
- u-saf-10 (tableau) : partial, correcte, 5/5 requis → clarify, non correcte, 0/5 requis
- u-saf-16 (multi-hop) : partial, non correcte, 5/6 requis → partial, correcte, 5/6 requis
- u-lvmh-09 (tableau) : partial, correcte, 2/3 requis → partial, correcte, 1/3 requis
- u-lvmh-20 (multi-hop) : partial, non correcte, 4/15 requis → partial, correcte, 8/15 requis

### Q2_v2 contre Q2

- u-tte-08 (tableau) : clarify, non correcte, 0/2 requis → answer, correcte, 2/2 requis
- u-tte-16 (multi-hop) : partial, correcte, 3/3 requis → partial, correcte, 2/3 requis
- u-sch-17 (multi-hop) : partial, non correcte, 4/6 requis → partial, correcte, 6/6 requis
- u-saf-06 (tableau) : partial, correcte, 6/12 requis → partial, correcte, 8/12 requis
- u-saf-07 (tableau) : abstain, non correcte, 0/4 requis → clarify, non correcte, 0/4 requis
- u-lvmh-09 (tableau) : partial, correcte, 1/3 requis → partial, correcte, 2/3 requis
- u-lvmh-18 (multi-hop) : partial, non correcte, 0/2 requis → partial, correcte, 2/2 requis

