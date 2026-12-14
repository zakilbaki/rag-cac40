# Comparaison `full_v3` / `q2_v2`

Configurations différentes : retrieval Q2 (TABLE_RETRIEVER=true), prompt v2 et contrôle numérique v2 dans q2_v2 ; même juge v3. Métriques indicatives : pas de validation humaine.

## Global

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 95% [91% ; 99%] (n = 138) | 98% [96% ; 100%] (n = 141) | +3 pts |
| Correctness (questions) | 94% [90% ; 98%] (n = 138) | 96% [93% ; 99%] (n = 141) | +2 pts |
| Completeness (A, abstention = 0) | 68% [59% ; 78%] (n = 157) | 75% [67% ; 82%] (n = 155) | +6 pts |
| Completeness (répondues) | 83% [75% ; 91%] (n = 138) | 85% [78% ; 91%] (n = 141) | +1 pts |
| Faithfulness | 99% [99% ; 100%] (n = 138) | 99% [97% ; 100%] (n = 142) | -1 pts |
| Answer Relevancy | 96% [93% ; 98%] (n = 138) | 95% [92% ; 98%] (n = 142) | -1 pts |
| Citation Recall | 99% [97% ; 100%] (n = 138) | 100% [99% ; 100%] (n = 142) | +1 pts |
| Citation Precision | 86% [79% ; 93%] (n = 138) | 90% [84% ; 95%] (n = 142) | +3 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 22) | 95% [86% ; 100%] (n = 22) | -5 pts |
| Abstention Precision | 65% [47% ; 79%] (n = 34) | 77% [62% ; 92%] (n = 26) | +12 pts |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 | 1 / 0 | |
| Faits requis dans le contexte (juge) | 86% | 91% | |
| Verdicts oubliés par le juge | 17 | 23 | |
| Valeur présente mais fait non correct (diagnostic) | 9 sur 150 | 3 sur 157 | |
| Tokens juge (entrée / sortie) | 1 705 015 / 77 916 | 1 732 721 / 82 640 | |

## Questions claude

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 96% [91% ; 100%] (n = 77) | 98% [94% ; 100%] (n = 77) | +1 pts |
| Correctness (questions) | 97% [94% ; 100%] (n = 77) | 97% [94% ; 100%] (n = 77) | +0 pts |
| Completeness (A, abstention = 0) | 95% [90% ; 99%] (n = 79) | 95% [90% ; 99%] (n = 79) | +0 pts |
| Completeness (répondues) | 97% [94% ; 100%] (n = 77) | 97% [94% ; 100%] (n = 77) | +0 pts |
| Faithfulness | 100% [99% ; 100%] (n = 77) | 99% [96% ; 100%] (n = 78) | -1 pts |
| Answer Relevancy | 100% [100% ; 100%] (n = 77) | 100% [100% ; 100%] (n = 78) | +0 pts |
| Citation Recall | 99% [97% ; 100%] (n = 77) | 99% [97% ; 100%] (n = 78) | +0 pts |
| Citation Precision | 89% [80% ; 96%] (n = 77) | 90% [82% ; 96%] (n = 78) | +1 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 20) | 95% [85% ; 100%] (n = 20) | -5 pts |
| Abstention Precision | 95% [86% ; 100%] (n = 21) | 95% [85% ; 100%] (n = 20) | -0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 98% | 99% | |
| Verdicts oubliés par le juge | 0 | 0 | |
| Valeur présente mais fait non correct (diagnostic) | 1 sur 80 | 1 sur 80 | |
| Tokens juge (entrée / sortie) | 834 009 / 23 954 | 842 350 / 24 382 | |

## Questions utilisateur

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 95% [88% ; 100%] (n = 61) | 98% [95% ; 100%] (n = 64) | +3 pts |
| Correctness (questions) | 90% [82% ; 97%] (n = 61) | 95% [89% ; 100%] (n = 64) | +5 pts |
| Completeness (A, abstention = 0) | 59% [48% ; 71%] (n = 78) | 68% [59% ; 77%] (n = 76) | +8 pts |
| Completeness (répondues) | 78% [66% ; 88%] (n = 61) | 79% [72% ; 88%] (n = 64) | +2 pts |
| Faithfulness | 99% [98% ; 100%] (n = 61) | 99% [97% ; 100%] (n = 64) | -0 pts |
| Answer Relevancy | 91% [86% ; 96%] (n = 61) | 89% [83% ; 95%] (n = 64) | -2 pts |
| Citation Recall | 99% [97% ; 100%] (n = 61) | 100% [100% ; 100%] (n = 64) | +1 pts |
| Citation Precision | 85% [76% ; 95%] (n = 61) | 90% [82% ; 97%] (n = 64) | +4 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 2) | 100% [100% ; 100%] (n = 2) | +0 pts |
| Abstention Precision | 15% [0% ; 38%] (n = 13) | 17% [0% ; 50%] (n = 6) | +1 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 1 / 0 | |
| Faits requis dans le contexte (juge) | 82% | 89% | |
| Verdicts oubliés par le juge | 17 | 23 | |
| Valeur présente mais fait non correct (diagnostic) | 8 sur 70 | 2 sur 77 | |
| Tokens juge (entrée / sortie) | 871 006 / 53 962 | 890 371 / 58 258 | |

## Catégorie : factuel

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 16) | +0 pts |
| Correctness (questions) | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 16) | +0 pts |
| Completeness (A, abstention = 0) | 76% [52% ; 95%] (n = 17) | 85% [64% ; 100%] (n = 17) | +9 pts |
| Completeness (répondues) | 93% [77% ; 100%] (n = 14) | 93% [79% ; 100%] (n = 16) | +1 pts |
| Faithfulness | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 16) | +0 pts |
| Answer Relevancy | 96% [89% ; 100%] (n = 14) | 97% [91% ; 100%] (n = 16) | +0 pts |
| Citation Recall | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 16) | +0 pts |
| Citation Precision | 79% [58% ; 100%] (n = 14) | 88% [72% ; 100%] (n = 16) | +10 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 3) | 0% [0% ; 0%] (n = 1) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 92% | 92% | |
| Verdicts oubliés par le juge | 1 | 2 | |
| Valeur présente mais fait non correct (diagnostic) | 0 sur 7 | 0 sur 10 | |
| Tokens juge (entrée / sortie) | 183 217 / 6 931 | 194 458 / 7 441 | |

## Catégorie : tableau

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 90% [71% ; 100%] (n = 7) | 88% [69% ; 100%] (n = 9) | -2 pts |
| Correctness (questions) | 86% [57% ; 100%] (n = 7) | 78% [44% ; 100%] (n = 9) | -8 pts |
| Completeness (A, abstention = 0) | 40% [15% ; 77%] (n = 11) | 69% [50% ; 89%] (n = 9) | +28 pts |
| Completeness (répondues) | 85% [67% ; 100%] (n = 7) | 69% [50% ; 89%] (n = 9) | -16 pts |
| Faithfulness | 100% [100% ; 100%] (n = 7) | 100% [100% ; 100%] (n = 9) | +0 pts |
| Answer Relevancy | 100% [100% ; 100%] (n = 7) | 83% [61% ; 100%] (n = 9) | -17 pts |
| Citation Recall | 100% [100% ; 100%] (n = 7) | 100% [100% ; 100%] (n = 9) | +0 pts |
| Citation Precision | 74% [49% ; 100%] (n = 7) | 91% [73% ; 100%] (n = 9) | +17 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 4) | — (n = 0) | — |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 1 / 0 | |
| Faits requis dans le contexte (juge) | 47% | 74% | |
| Verdicts oubliés par le juge | 5 | 12 | |
| Valeur présente mais fait non correct (diagnostic) | 2 sur 17 | 2 sur 22 | |
| Tokens juge (entrée / sortie) | 151 700 / 10 420 | 162 298 / 11 356 | |

## Catégorie : contexte

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 100% [100% ; 100%] (n = 12) | 100% [100% ; 100%] (n = 11) | +0 pts |
| Correctness (questions) | 92% [75% ; 100%] (n = 12) | 100% [100% ; 100%] (n = 11) | +8 pts |
| Completeness (A, abstention = 0) | 52% [31% ; 76%] (n = 15) | 57% [33% ; 81%] (n = 15) | +5 pts |
| Completeness (répondues) | 64% [41% ; 87%] (n = 12) | 76% [53% ; 100%] (n = 11) | +12 pts |
| Faithfulness | 97% [92% ; 100%] (n = 12) | 100% [100% ; 100%] (n = 11) | +3 pts |
| Answer Relevancy | 92% [79% ; 100%] (n = 12) | 95% [86% ; 100%] (n = 11) | +4 pts |
| Citation Recall | 97% [88% ; 100%] (n = 12) | 100% [100% ; 100%] (n = 11) | +3 pts |
| Citation Precision | 100% [100% ; 100%] (n = 12) | 100% [100% ; 100%] (n = 11) | +0 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 1) | 0% [0% ; 0%] (n = 1) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 96% | 89% | |
| Verdicts oubliés par le juge | 0 | 0 | |
| Valeur présente mais fait non correct (diagnostic) | 0 sur 1 | 0 sur 0 | |
| Tokens juge (entrée / sortie) | 168 238 / 11 403 | 163 788 / 11 456 | |

## Catégorie : multi-hop

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 90% [75% ; 100%] (n = 15) | 100% [100% ; 100%] (n = 16) | +10 pts |
| Correctness (questions) | 73% [53% ; 93%] (n = 15) | 94% [81% ; 100%] (n = 16) | +20 pts |
| Completeness (A, abstention = 0) | 59% [40% ; 80%] (n = 18) | 65% [48% ; 83%] (n = 18) | +6 pts |
| Completeness (répondues) | 70% [51% ; 90%] (n = 15) | 75% [62% ; 89%] (n = 16) | +5 pts |
| Faithfulness | 99% [97% ; 100%] (n = 15) | 100% [100% ; 100%] (n = 16) | +1 pts |
| Answer Relevancy | 77% [63% ; 90%] (n = 15) | 75% [59% ; 88%] (n = 16) | -2 pts |
| Citation Recall | 98% [95% ; 100%] (n = 15) | 100% [100% ; 100%] (n = 16) | +2 pts |
| Citation Precision | 81% [67% ; 98%] (n = 15) | 83% [69% ; 98%] (n = 16) | +2 pts |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% [0% ; 0%] (n = 3) | 0% [0% ; 0%] (n = 2) | +0 pts |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 92% | 97% | |
| Verdicts oubliés par le juge | 11 | 9 | |
| Valeur présente mais fait non correct (diagnostic) | 6 sur 38 | 0 sur 38 | |
| Tokens juge (entrée / sortie) | 205 366 / 17 708 | 212 324 / 20 383 | |

## Catégorie : non classées

| Métrique | full_v3 | q2_v2 | écart |
|---|---|---|---|
| Correctness (faits) | 97% [93% ; 100%] (n = 90) | 98% [95% ; 100%] (n = 89) | +1 pts |
| Correctness (questions) | 98% [94% ; 100%] (n = 90) | 98% [94% ; 100%] (n = 89) | -0 pts |
| Completeness (A, abstention = 0) | 89% [81% ; 96%] (n = 96) | 87% [79% ; 94%] (n = 96) | -2 pts |
| Completeness (répondues) | 96% [91% ; 100%] (n = 90) | 96% [91% ; 100%] (n = 89) | -0 pts |
| Faithfulness | 100% [99% ; 100%] (n = 90) | 98% [95% ; 100%] (n = 90) | -1 pts |
| Answer Relevancy | 99% [98% ; 100%] (n = 90) | 99% [98% ; 100%] (n = 90) | +0 pts |
| Citation Recall | 99% [97% ; 100%] (n = 90) | 99% [97% ; 100%] (n = 90) | +0 pts |
| Citation Precision | 91% [84% ; 97%] (n = 90) | 92% [86% ; 97%] (n = 90) | +2 pts |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 22) | 95% [86% ; 100%] (n = 22) | -5 pts |
| Abstention Precision | 96% [87% ; 100%] (n = 23) | 91% [77% ; 100%] (n = 22) | -5 pts |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 | 0 / 0 | |
| Faits requis dans le contexte (juge) | 97% | 97% | |
| Verdicts oubliés par le juge | 0 | 0 | |
| Valeur présente mais fait non correct (diagnostic) | 1 sur 87 | 1 sur 87 | |
| Tokens juge (entrée / sortie) | 996 494 / 31 454 | 999 853 / 32 004 | |

## Questions dont le verdict change (32)

« mieux » / « moins bien » : selon le juge, sur la même réponse ; ce n'est pas une amélioration du RAG.

| id | sens | full_v3 | q2_v2 |
|---|---|---|---|
| sch-02 | moins bien | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (clarify) |
| sch-11 | autre | correcte, 1/1 requis, 0 faux, 1 énoncé(s) non prouvé(s) | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| tte-14 | autre | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 1/1 requis, 0 faux, 1 énoncé(s) non prouvé(s) |
| tte-17 | autre | non répondue (abstain) | non correcte, 0/0 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| bnp-06 | mieux | non répondue (clarify) | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-06 | autre | non répondue (abstain) | non correcte, 0/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-08 | mieux | non répondue (clarify) | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-13 | autre | correcte, 2/2 requis, 0 faux, 1 énoncé(s) non prouvé(s) | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-14 | mieux | correcte, 4/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 5/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-15 | mieux | correcte, 1/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-16 | mieux | non répondue (abstain) | correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-sch-07 | moins bien | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (clarify) |
| u-sch-08 | mieux | correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 3/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-sch-18 | moins bien | correcte, 4/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (abstain) |
| u-sch-20 | mieux | non répondue (abstain) | correcte, 1/4 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-01 | mieux | non répondue (abstain) | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-03 | mieux | non répondue (abstain) | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-06 | mieux | non répondue (abstain) | correcte, 8/12 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-07 | autre | non répondue (abstain) | non répondue (clarify) |
| u-saf-08 | autre | non répondue (abstain) | non répondue (clarify) |
| u-saf-10 | moins bien | correcte, 5/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (clarify) |
| u-saf-13 | moins bien | correcte, 1/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (clarify) |
| u-saf-15 | mieux | non répondue (clarify) | correcte, 1/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-16 | mieux | non correcte, 5/6 requis, 1 faux, 0 énoncé(s) non prouvé(s) | correcte, 5/6 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-bnp-06 | moins bien | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (clarify) |
| u-bnp-10 | autre | non répondue (clarify) | non répondue (abstain) |
| u-bnp-17 | autre | correcte, 1/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 1/3 requis, 0 faux, 2 énoncé(s) non prouvé(s) |
| u-bnp-19 | autre | non répondue (abstain) | non répondue (clarify) |
| u-lvmh-14 | mieux | non correcte, 0/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 1/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-lvmh-18 | mieux | non correcte, 0/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 2/2 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-lvmh-19 | autre | correcte, 4/4 requis, 0 faux, 1 énoncé(s) non prouvé(s) | correcte, 4/4 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-lvmh-20 | mieux | non correcte, 4/15 requis, 5 faux, 0 énoncé(s) non prouvé(s) | correcte, 8/15 requis, 0 faux, 0 énoncé(s) non prouvé(s) |

## Catégories d'échec

| Catégorie | full_v3 | q2_v2 |
|---|---|---|
| contexte oracle incomplet : non attribuable | 1 | 0 |
| génération : erreur de valeur | 5 | 3 |
| génération : omission ou abstention à tort | 21 | 21 |
| retrieval : aucune preuve récupérée | 5 | 0 |
| retrieval : preuve partielle | 4 | 0 |
| retrieval probable (oracle non lancé) | 0 | 9 |
| échec aussi avec l'oracle : génération ou annotation à revoir | 3 | 0 |
