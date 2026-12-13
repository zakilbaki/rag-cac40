# Comparaison `full` / `full_v3`

Mêmes générations et mêmes contextes (cache) ; seuls le prompt du juge et l'annotation u-sch-19 changent. Métriques indicatives : pas de validation humaine.

## Global

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 94% [90% ; 97%] (n = 138) | 95% [91% ; 99%] (n = 138) | +2 pts |
| Correctness (questions) | 91% [86% ; 96%] (n = 138) | 94% [90% ; 98%] (n = 138) | +3 pts |
| Completeness (A, abstention = 0) | 67% [58% ; 76%] (n = 157) | 68% [59% ; 78%] (n = 157) | +1 pts |
| Completeness (répondues) | 82% [75% ; 90%] (n = 138) | 83% [75% ; 91%] (n = 138) | +1 pts |
| Faithfulness | 100% [100% ; 100%] (n = 138) | 99% [99% ; 100%] (n = 138) | -1 pts |
| Answer Relevancy | 95% [92% ; 97%] (n = 138) | 96% [93% ; 98%] (n = 138) | +1 pts |
| Citation Recall | 100% [99% ; 100%] (n = 138) | 99% [97% ; 100%] (n = 138) | -1 pts |
| Citation Precision | 85% [79% ; 92%] (n = 138) | 86% [79% ; 93%] (n = 138) | +1 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 22) | 100% [100% ; 100%] (n = 22) | +0 pts |
| Abstention Precision | 65% [47% ; 79%] (n = 34) | 65% [47% ; 79%] (n = 34) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 | 1 / 0 | |
| Faits requis dans le contexte (juge) | 87% | 86% | |
| Verdicts oubliés par le juge | 22 | 17 | |
| Valeur présente mais fait non correct (diagnostic) | 12 sur 150 | 9 sur 150 | |
| Tokens juge (entrée / sortie) | 1 652 486 / 76 794 | 1 705 015 / 77 916 | |

## Questions claude

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 96% [92% ; 100%] (n = 77) | 96% [91% ; 100%] (n = 77) | +0 pts |
| Correctness (questions) | 96% [91% ; 100%] (n = 77) | 97% [94% ; 100%] (n = 77) | +1 pts |
| Completeness (A, abstention = 0) | 94% [87% ; 99%] (n = 79) | 95% [90% ; 99%] (n = 79) | +1 pts |
| Completeness (répondues) | 96% [91% ; 100%] (n = 77) | 97% [94% ; 100%] (n = 77) | +1 pts |
| Faithfulness | 100% [100% ; 100%] (n = 77) | 100% [99% ; 100%] (n = 77) | -0 pts |
| Answer Relevancy | 100% [100% ; 100%] (n = 77) | 100% [100% ; 100%] (n = 77) | +0 pts |
| Citation Recall | 100% [100% ; 100%] (n = 77) | 99% [97% ; 100%] (n = 77) | -1 pts |
| Citation Precision | 83% [74% ; 92%] (n = 77) | 89% [80% ; 96%] (n = 77) | +5 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 20) | 100% [100% ; 100%] (n = 20) | +0 pts |
| Abstention Precision | 95% [86% ; 100%] (n = 21) | 95% [86% ; 100%] (n = 21) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 1 / 0 | |
| Faits requis dans le contexte (juge) | 98% | 98% | |
| Verdicts oubliés par le juge | 0 | 0 | |
| Valeur présente mais fait non correct (diagnostic) | 3 sur 80 | 1 sur 80 | |
| Tokens juge (entrée / sortie) | 808 946 / 23 618 | 834 009 / 23 954 | |

## Questions utilisateur

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 92% [87% ; 97%] (n = 61) | 95% [88% ; 100%] (n = 61) | +2 pts |
| Correctness (questions) | 85% [75% ; 93%] (n = 61) | 90% [82% ; 97%] (n = 61) | +5 pts |
| Completeness (A, abstention = 0) | 59% [47% ; 70%] (n = 78) | 59% [48% ; 71%] (n = 78) | +1 pts |
| Completeness (répondues) | 77% [67% ; 86%] (n = 61) | 78% [66% ; 88%] (n = 61) | +1 pts |
| Faithfulness | 100% [100% ; 100%] (n = 61) | 99% [98% ; 100%] (n = 61) | -1 pts |
| Answer Relevancy | 89% [83% ; 93%] (n = 61) | 91% [86% ; 96%] (n = 61) | +2 pts |
| Citation Recall | 99% [98% ; 100%] (n = 61) | 99% [97% ; 100%] (n = 61) | -1 pts |
| Citation Precision | 87% [78% ; 95%] (n = 61) | 85% [76% ; 95%] (n = 61) | -1 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 2) | 100% [100% ; 100%] (n = 2) | +0 pts |
| Abstention Precision | 15% [0% ; 38%] (n = 13) | 15% [0% ; 38%] (n = 13) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 84% | 82% | |
| Verdicts oubliés par le juge | 22 | 17 | |
| Valeur présente mais fait non correct (diagnostic) | 9 sur 70 | 8 sur 70 | |
| Tokens juge (entrée / sortie) | 843 540 / 53 176 | 871 006 / 53 962 | |

## Catégorie : factuel

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 14) | +0 pts |
| Correctness (questions) | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 14) | +0 pts |
| Completeness (A, abstention = 0) | 76% [52% ; 95%] (n = 17) | 76% [52% ; 95%] (n = 17) | +0 pts |
| Completeness (répondues) | 93% [77% ; 100%] (n = 14) | 93% [77% ; 100%] (n = 14) | +0 pts |
| Faithfulness | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 14) | +0 pts |
| Answer Relevancy | 96% [89% ; 100%] (n = 14) | 96% [89% ; 100%] (n = 14) | +0 pts |
| Citation Recall | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 14) | +0 pts |
| Citation Precision | 79% [58% ; 100%] (n = 14) | 79% [58% ; 100%] (n = 14) | +0 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 3) | 0% [0% ; 0%] (n = 3) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 92% | 92% | |
| Verdicts oubliés par le juge | 2 | 1 | |
| Valeur présente mais fait non correct (diagnostic) | 0 sur 7 | 0 sur 7 | |
| Tokens juge (entrée / sortie) | 177 471 / 6 833 | 183 217 / 6 931 | |

## Catégorie : tableau

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 90% [71% ; 100%] (n = 7) | 90% [71% ; 100%] (n = 7) | +0 pts |
| Correctness (questions) | 86% [57% ; 100%] (n = 7) | 86% [57% ; 100%] (n = 7) | +0 pts |
| Completeness (A, abstention = 0) | 40% [15% ; 77%] (n = 11) | 40% [15% ; 77%] (n = 11) | +0 pts |
| Completeness (répondues) | 85% [67% ; 100%] (n = 7) | 85% [67% ; 100%] (n = 7) | +0 pts |
| Faithfulness | 100% [100% ; 100%] (n = 7) | 100% [100% ; 100%] (n = 7) | +0 pts |
| Answer Relevancy | 86% [71% ; 100%] (n = 7) | 100% [100% ; 100%] (n = 7) | +14 pts |
| Citation Recall | 100% [100% ; 100%] (n = 7) | 100% [100% ; 100%] (n = 7) | +0 pts |
| Citation Precision | 91% [74% ; 100%] (n = 7) | 74% [49% ; 100%] (n = 7) | -17 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 4) | 0% [0% ; 0%] (n = 4) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 49% | 47% | |
| Verdicts oubliés par le juge | 5 | 5 | |
| Valeur présente mais fait non correct (diagnostic) | 2 sur 17 | 2 sur 17 | |
| Tokens juge (entrée / sortie) | 146 647 / 9 949 | 151 700 / 10 420 | |

## Catégorie : contexte

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 96% [86% ; 100%] (n = 12) | 100% [100% ; 100%] (n = 12) | +4 pts |
| Correctness (questions) | 92% [75% ; 100%] (n = 12) | 92% [75% ; 100%] (n = 12) | +0 pts |
| Completeness (A, abstention = 0) | 50% [28% ; 73%] (n = 15) | 52% [31% ; 76%] (n = 15) | +2 pts |
| Completeness (répondues) | 61% [38% ; 85%] (n = 12) | 64% [41% ; 87%] (n = 12) | +3 pts |
| Faithfulness | 100% [100% ; 100%] (n = 12) | 97% [92% ; 100%] (n = 12) | -3 pts |
| Answer Relevancy | 88% [75% ; 100%] (n = 12) | 92% [79% ; 100%] (n = 12) | +4 pts |
| Citation Recall | 97% [88% ; 100%] (n = 12) | 97% [88% ; 100%] (n = 12) | +0 pts |
| Citation Precision | 100% [100% ; 100%] (n = 12) | 100% [100% ; 100%] (n = 12) | +0 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 1) | 0% [0% ; 0%] (n = 1) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 96% | 96% | |
| Verdicts oubliés par le juge | 1 | 0 | |
| Valeur présente mais fait non correct (diagnostic) | 1 sur 1 | 0 sur 1 | |
| Tokens juge (entrée / sortie) | 162 690 / 10 971 | 168 238 / 11 403 | |

## Catégorie : multi-hop

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 85% [74% ; 96%] (n = 15) | 90% [75% ; 100%] (n = 15) | +5 pts |
| Correctness (questions) | 53% [27% ; 80%] (n = 15) | 73% [53% ; 93%] (n = 15) | +20 pts |
| Completeness (A, abstention = 0) | 58% [41% ; 76%] (n = 18) | 59% [40% ; 80%] (n = 18) | +1 pts |
| Completeness (répondues) | 69% [53% ; 86%] (n = 15) | 70% [51% ; 90%] (n = 15) | +1 pts |
| Faithfulness | 100% [100% ; 100%] (n = 15) | 99% [97% ; 100%] (n = 15) | -1 pts |
| Answer Relevancy | 77% [63% ; 90%] (n = 15) | 77% [63% ; 90%] (n = 15) | +0 pts |
| Citation Recall | 100% [100% ; 100%] (n = 15) | 98% [95% ; 100%] (n = 15) | -2 pts |
| Citation Precision | 83% [66% ; 100%] (n = 15) | 81% [67% ; 98%] (n = 15) | -2 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 3) | 0% [0% ; 0%] (n = 3) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 97% | 92% | |
| Verdicts oubliés par le juge | 14 | 11 | |
| Valeur présente mais fait non correct (diagnostic) | 6 sur 38 | 6 sur 38 | |
| Tokens juge (entrée / sortie) | 199 458 / 17 825 | 205 366 / 17 708 | |

## Catégorie : non classées

| Métrique | full | full_v3 | écart |
|---|---|---|---|
| Correctness (faits) | 97% [94% ; 100%] (n = 90) | 97% [93% ; 100%] (n = 90) | +0 pts |
| Correctness (questions) | 97% [92% ; 100%] (n = 90) | 98% [94% ; 100%] (n = 90) | +1 pts |
| Completeness (A, abstention = 0) | 88% [80% ; 95%] (n = 96) | 89% [81% ; 96%] (n = 96) | +1 pts |
| Completeness (répondues) | 95% [90% ; 99%] (n = 90) | 96% [91% ; 100%] (n = 90) | +1 pts |
| Faithfulness | 100% [100% ; 100%] (n = 90) | 100% [99% ; 100%] (n = 90) | -0 pts |
| Answer Relevancy | 99% [98% ; 100%] (n = 90) | 99% [98% ; 100%] (n = 90) | +0 pts |
| Citation Recall | 100% [100% ; 100%] (n = 90) | 99% [97% ; 100%] (n = 90) | -1 pts |
| Citation Precision | 83% [75% ; 91%] (n = 90) | 91% [84% ; 97%] (n = 90) | +7 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 22) | 100% [100% ; 100%] (n = 22) | +0 pts |
| Abstention Precision | 96% [87% ; 100%] (n = 23) | 96% [87% ; 100%] (n = 23) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 1 / 0 | |
| Faits requis dans le contexte (juge) | 97% | 97% | |
| Verdicts oubliés par le juge | 0 | 0 | |
| Valeur présente mais fait non correct (diagnostic) | 3 sur 87 | 1 sur 87 | |
| Tokens juge (entrée / sortie) | 966 220 / 31 216 | 996 494 / 31 454 | |

## Questions dont le verdict change (10)

« mieux » / « moins bien » : selon le juge, sur la même réponse ; ce n'est pas une amélioration du RAG.

| id | sens | full | full_v3 |
|---|---|---|---|
| sch-11 | autre | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 1/1 requis, 0 faux, 1 énoncé(s) non prouvé(s) |
| tte-08 | mieux | non correcte, 0/1 requis, 1 faux, 0 énoncé(s) non prouvé(s) | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-13 | autre | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 2/2 requis, 0 faux, 1 énoncé(s) non prouvé(s) |
| u-tte-15 | mieux | correcte, 0/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 1/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-18 | mieux | non correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-sch-19 | mieux | non correcte, 2/5 requis, 3 faux, 0 énoncé(s) non prouvé(s) | correcte, 5/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-18 | mieux | non correcte, 2/4 requis, 1 faux, 0 énoncé(s) non prouvé(s) | correcte, 2/4 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-lvmh-14 | autre | non correcte, 0/5 requis, 1 faux, 0 énoncé(s) non prouvé(s) | non correcte, 0/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-lvmh-19 | autre | correcte, 4/4 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 4/4 requis, 0 faux, 1 énoncé(s) non prouvé(s) |
| u-lvmh-20 | moins bien | non correcte, 6/15 requis, 3 faux, 0 énoncé(s) non prouvé(s) | non correcte, 4/15 requis, 5 faux, 0 énoncé(s) non prouvé(s) |

## Accord inter-LLM (échantillon de 30 questions, Gemini vs Claude)

Mesure d'accord entre deux LLM, pas une validation humaine. Les règles v3 viennent de ce même échantillon : l'accord v3 y est optimiste.

| Métrique | full | full_v3 |
|---|---|---|
| Correctness | 90% (93 / 103) | 94% (97 / 103) |
| Faithfulness | 95% (52 / 55) | 94% (50 / 53) |
| Citation Recall | 94% (46 / 49) | 94% (46 / 49) |
| Citation Precision | 90% (62 / 69) | 99% (68 / 69) |
| Correctness, questions répondues | 86% | 92% |

## Catégories d'échec

| Catégorie | full | full_v3 |
|---|---|---|
| contexte oracle incomplet : non attribuable | 1 | 1 |
| génération : erreur de valeur | 8 | 5 |
| génération : omission ou abstention à tort | 21 | 21 |
| retrieval : aucune preuve récupérée | 5 | 5 |
| retrieval : preuve partielle | 4 | 4 |
| échec aussi avec l'oracle : génération ou annotation à revoir | 2 | 3 |
