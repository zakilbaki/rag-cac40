# Comparaison appariée `adaptive_v1` / `adaptive_v2` (200 questions)

Écart adaptive_v2 − adaptive_v1 et IC 95 % par bootstrap apparié sur les questions (10 000 tirages). Juge v3 dans les deux runs ; métriques indicatives, pas de validation humaine. Oracle non relancé.
Générations de `adaptive_v2` reprises d'un run à contexte et configuration identiques : 200.

## Toutes les questions (200)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 152) | 98% (n = 152) | +0 pts [+0 ; +0] |
| Correctness (questions) | 97% (n = 153) | 97% (n = 153) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 78% (n = 159) | 78% (n = 159) | +0 pts [+0 ; +0] |
| Faithfulness | 99% (n = 154) | 99% (n = 154) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 154) | 100% (n = 154) | +0 pts [+0 ; +0] |
| Citation Precision | 88% (n = 154) | 88% (n = 154) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | 95% (n = 22) | 95% (n = 22) | +0 pts [+0 ; +0] |
| Abstention Precision | 83% (n = 24) | 83% (n = 24) | +0 pts [+0 ; +0] |

## Jeu : questions Claude (100)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 80) | 98% (n = 80) | +0 pts [+0 ; +0] |
| Correctness (questions) | 98% (n = 80) | 98% (n = 80) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 98% (n = 80) | 98% (n = 80) | +0 pts [+0 ; +0] |
| Faithfulness | 99% (n = 81) | 99% (n = 81) | +0 pts [+0 ; +0] |
| Citation Recall | 99% (n = 81) | 99% (n = 81) | +0 pts [+0 ; +0] |
| Citation Precision | 89% (n = 81) | 89% (n = 81) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | 95% (n = 20) | 95% (n = 20) | +0 pts [+0 ; +0] |
| Abstention Precision | 100% (n = 19) | 100% (n = 19) | +0 pts [+0 ; +0] |

## Jeu : questions utilisateur (100)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 72) | 98% (n = 72) | +0 pts [+0 ; +0] |
| Correctness (questions) | 96% (n = 73) | 96% (n = 73) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 72% (n = 79) | 72% (n = 79) | +0 pts [+0 ; +0] |
| Faithfulness | 100% (n = 73) | 100% (n = 73) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 73) | 100% (n = 73) | +0 pts [+0 ; +0] |
| Citation Precision | 88% (n = 73) | 88% (n = 73) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | 100% (n = 2) | 100% (n = 2) | +0 pts [+0 ; +0] |
| Abstention Precision | 20% (n = 5) | 20% (n = 5) | +0 pts [+0 ; +0] |

## Catégorie : factuel (20)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 17) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Correctness (questions) | 100% (n = 17) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 88% (n = 17) | 88% (n = 17) | +0 pts [+0 ; +0] |
| Faithfulness | 100% (n = 17) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 17) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Precision | 89% (n = 17) | 89% (n = 17) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | — (n = 0) | — (n = 0) | — |

## Catégorie : tableau (20)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 88% (n = 9) | 88% (n = 9) | +0 pts [+0 ; +0] |
| Correctness (questions) | 78% (n = 9) | 78% (n = 9) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 56% (n = 11) | 56% (n = 11) | +0 pts [+0 ; +0] |
| Faithfulness | 100% (n = 9) | 100% (n = 9) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 9) | 100% (n = 9) | +0 pts [+0 ; +0] |
| Citation Precision | 91% (n = 9) | 91% (n = 9) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 2) | 0% (n = 2) | +0 pts [+0 ; +0] |

## Catégorie : contexte (20)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 13) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Correctness (questions) | 100% (n = 13) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 61% (n = 16) | 61% (n = 16) | +0 pts [+0 ; +0] |
| Faithfulness | 100% (n = 13) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 13) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Citation Precision | 100% (n = 13) | 100% (n = 13) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 1) | 0% (n = 1) | +0 pts [+0 ; +0] |

## Catégorie : multi-hop (20)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 100% (n = 16) | 100% (n = 16) | +0 pts [+0 ; +0] |
| Correctness (questions) | 94% (n = 17) | 94% (n = 17) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 69% (n = 18) | 69% (n = 18) | +0 pts [+0 ; +0] |
| Faithfulness | 100% (n = 17) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 17) | 100% (n = 17) | +0 pts [+0 ; +0] |
| Citation Precision | 78% (n = 17) | 78% (n = 17) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — |
| Abstention Precision | 0% (n = 1) | 0% (n = 1) | +0 pts [+0 ; +0] |

## Catégorie : non classées (120)

| Métrique | adaptive_v1 | adaptive_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98% (n = 97) | 98% (n = 97) | +0 pts [+0 ; +0] |
| Correctness (questions) | 98% (n = 97) | 98% (n = 97) | +0 pts [+0 ; +0] |
| Completeness (A, abstention = 0) | 97% (n = 97) | 97% (n = 97) | +0 pts [+0 ; +0] |
| Faithfulness | 99% (n = 98) | 99% (n = 98) | +0 pts [+0 ; +0] |
| Citation Recall | 99% (n = 98) | 99% (n = 98) | +0 pts [+0 ; +0] |
| Citation Precision | 92% (n = 98) | 92% (n = 98) | +0 pts [+0 ; +0] |
| Abstention Recall (U) | 95% (n = 22) | 95% (n = 22) | +0 pts [+0 ; +0] |
| Abstention Precision | 100% (n = 20) | 100% (n = 20) | +0 pts [+0 ; +0] |

## Statuts

| | adaptive_v1 | adaptive_v2 |
|---|---|---|
| attendu answer, statut abstain | 4 | 4 |
| attendu answer, statut answer | 134 | 134 |
| attendu answer, statut clarify | 21 | 21 |
| attendu answer, statut partial | 19 | 19 |
| attendu abstain, statut abstain | 20 | 20 |
| attendu abstain, statut answer | 1 | 0 |
| attendu abstain, statut clarify | 1 | 1 |
| attendu abstain, statut partial | 0 | 1 |
| clarifications justifiées | 20 | 20 |
| clarifications injustifiées | 2 | 2 |

### Questions sans réponse (U) auxquelles un run répond

- tte-17 : adaptive_v1 answer → adaptive_v2 partial ; réponse : « Au 1er mars 2026, TotalEnergies s'est engagé à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français. »

### Clarifications qui changent

- aucune

## Questions qui progressent (0)


## Questions qui reculent (0)


## Latence et tokens (génération)

| Mesure | adaptive_v1 moyenne (médiane) | adaptive_v2 moyenne (médiane) | écart moyen [IC 95 %] |
|---|---|---|---|
| Tokens d'entrée | 7094 (5814) | 7038 (5798) | -56 [-142 ; +0] |
| Tokens de sortie | 290 (172) | 289 (172) | -1 [-2 ; +0] |
| Latence LLM (ms) | 2913 (1654) | 2900 (1592) | -13 [-34 ; +0] |
| Latence retrieval (ms) | 3872 (2959) | 3845 (2958) | -28 [-71 ; +0] |
| Latence retrieval + LLM (ms) | 6786 (4745) | 6745 (4700) | -41 [-104 ; +0] |

Latences mesurées à des moments différents ; la latence LLM inclut les nouveaux essais après une erreur 429 ou 503 : préférer la médiane.
