# Essai A/B : contexte explicatif transmis au générateur

Échantillon de 40 questions tirées de la baseline `full_v3` (graine 0). Générateur `gemini-3.5-flash-lite`, température 0, top 10 chunks identiques et dans le même ordre ; juge `gemini-3.1-flash-lite` version v3, qui ne voit que les contenus originaux. Le validateur Python ne lit lui aussi que les contenus originaux.

- **A** : générations de la baseline (cache), chunks originaux.
- **B** : mêmes chunks avec leur contexte explicatif (métadonnées / contexte / contenu original séparés) et la règle 8 du prompt système (`src/rag.py`, `CONTEXT_RULES`).
- **A2** : configuration A regénérée pendant l'essai. A2 − A mesure le bruit d'un nouveau tirage, sans aucun changement.

Métriques indicatives (pas de validation humaine). L'échantillon surreprésente les échecs : les écarts ne s'extrapolent pas aux 200 questions.

Conclusion retenue : prometteur mais non concluant. L'option reste expérimentale et désactivée par défaut (`with_context=False`) ; pas d'extension aux 200 questions pour l'instant.

## Échantillon

| Rôle dans la baseline | Catégorie | Questions |
|---|---|---|
| échec | tableau | 6 |
| échec | factuel | 4 |
| échec | multi-hop | 5 |
| échec | contexte | 2 |
| échec | non classées | 3 |
| réussite | tableau | 5 |
| réussite | factuel | 3 |
| réussite | multi-hop | 3 |
| réussite | non classées | 3 |
| sans réponse | non classées | 6 |

## Métriques (comparaison appariée)

Écart et IC 95 % par bootstrap apparié sur les questions (10 000 tirages). n = questions qui entrent dans la métrique pour chaque config. A2 − A = bruit d'un nouveau tirage ; B − A2 compare deux tirages faits au même moment.

| Métrique | A | B | A2 | B − A [IC 95 %] | A2 − A [IC 95 %] | B − A2 [IC 95 %] |
|---|---|---|---|---|---|---|
| Correctness (faits) | 92% (n = 22) | 92% (n = 25) | 91% (n = 20) | -0 pts [-9 ; +7] | -1 pts [-11 ; +6] | +1 pts [-7 ; +8] |
| Correctness (questions) | 86% (n = 22) | 78% (n = 27) | 85% (n = 20) | -9 pts [-25 ; +8] | -1 pts [-16 ; +12] | -7 pts [-21 ; +4] |
| Completeness (A, abstention = 0) | 51% (n = 34) | 62% (n = 32) | 48% (n = 32) | +10 pts [+0 ; +21] | -3 pts [-15 ; +8] | +14 pts [-1 ; +27] |
| Faithfulness | 100% (n = 22) | 100% (n = 28) | 100% (n = 20) | +0 pts [+0 ; +0] | +0 pts [+0 ; +0] | +0 pts [+0 ; +0] |
| Citation Recall | 100% (n = 22) | 100% (n = 28) | 100% (n = 20) | +0 pts [+0 ; +0] | +0 pts [+0 ; +0] | +0 pts [+0 ; +0] |
| Citation Precision | 79% (n = 22) | 86% (n = 28) | 98% (n = 20) | +7 pts [-13 ; +27] | +18 pts [-2 ; +36] | -11 pts [-27 ; +3] |
| Abstention Recall (U) | 100% (n = 6) | 83% (n = 6) | 100% (n = 6) | -17 pts [-50 ; +0] | +0 pts [+0 ; +0] | -17 pts [-50 ; +0] |
| Abstention Precision | 35% (n = 17) | 50% (n = 10) | 35% (n = 17) | +15 pts [-4 ; +38] | +0 pts [-6 ; +7] | +15 pts [-6 ; +40] |

## Completeness à périmètre fixe

La Completeness ci-dessus exclut les clarifications justifiées, qui diffèrent selon la config : les questions comptées ne sont pas les mêmes. Ici, mêmes questions pour A, B et A2.

| Métrique | A | B | A2 | B − A [IC 95 %] | A2 − A [IC 95 %] | B − A2 [IC 95 %] |
|---|---|---|---|---|---|---|
| Completeness, périmètre commun (30 questions évaluables dans toutes les configs) | 56% (n = 30) | 64% (n = 30) | 52% (n = 30) | +8 pts [-3 ; +18] | -4 pts [-15 ; +4] | +12 pts [+1 ; +23] |
| Completeness, toutes les questions avec réponse attendue (clarification = 0) | 51% (n = 34) | 58% (n = 34) | 43% (n = 34) | +6 pts [-2 ; +16] | -8 pts [-21 ; +2] | +15 pts [+3 ; +27] |

## Coût

Moyenne par question ; médiane entre parenthèses. La latence de A a été mesurée lors du run de la baseline, celles de B et A2 pendant l'essai : pour la latence, lire B − A2. La latence LLM inclut les attentes de nouvel essai après une erreur 429 ou 503 : préférer la médiane. Appels de plus de 10 s : B ['u-saf-20'].

| Mesure | A | B | A2 | B − A [IC 95 %] | A2 − A [IC 95 %] | B − A2 [IC 95 %] |
|---|---|---|---|---|---|---|
| Tokens d'entrée (génération) | 5476 (5482) | 6393 (6423) | 5476 (5482) | +916 [+896 ; +934] | +0 [+0 ; +0] | +916 [+896 ; +934] |
| Tokens de sortie (génération) | 253 (174) | 327 (268) | 237 (156) | +74 [+38 ; +113] | -16 [-55 ; +19] | +90 [+46 ; +138] |
| Latence LLM (ms, hors limiteur) | 1112 (989) | 2730 (1181) | 1060 (930) | +1618 [+134 ; +4273] | -52 [-138 ; +34] | +1670 [+178 ; +4335] |

## Statuts et contrôles du code

| Config | answer | partial | abstain | clarify | affirmations rejetées |
|---|---|---|---|---|---|
| A | 16 | 6 | 17 | 1 | 2 |
| B | 19 | 9 | 10 | 2 | 2 |
| A2 | 17 | 3 | 17 | 3 | 2 |

## Bruit

Réponses identiques à A (statut, texte et affirmations), température 0 : B 11 / 40, A2 20 / 40. Un écart B − A n'est attribuable au contexte que s'il dépasse le bruit A2 − A ; une question qui change de la même façon dans A2 n'est pas un effet du contexte.

## Questions dont le verdict change : B vs A (13)

5 mieux, 3 moins bien, 5 autre (« autre » : même correction, autre nombre d'énoncés non prouvés ou autre statut).

| id | sens | A | B | change aussi dans A2 |
|---|---|---|---|---|
| u-saf-08 | autre | non répondue (abstain) | non répondue (clarify) | non |
| u-tte-06 | autre | non répondue (abstain) | non correcte, 0/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non |
| u-lvmh-09 | moins bien | correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non correcte, 1/3 requis, 1 faux, 0 énoncé(s) non prouvé(s) | oui, même sens |
| u-saf-06 | mieux | non répondue (abstain) | correcte, 4/12 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non |
| u-saf-07 | autre | non répondue (abstain) | non répondue (clarify) | non |
| u-saf-03 | mieux | non répondue (abstain) | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non |
| u-sch-05 | moins bien | correcte, 1/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non correcte, 0/3 requis, 1 faux, 0 énoncé(s) non prouvé(s) | non |
| u-tte-16 | mieux | non répondue (abstain) | correcte, 3/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non |
| u-saf-16 | mieux | non correcte, 5/6 requis, 1 faux, 0 énoncé(s) non prouvé(s) | correcte, 6/6 requis, 0 faux, 0 énoncé(s) non prouvé(s) | oui, même sens |
| u-sch-18 | moins bien | correcte, 4/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 3/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | oui, même sens |
| u-sch-08 | mieux | correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 3/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | oui, même sens |
| bnp-06 | autre | non répondue (clarify) | non correcte, 0/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non |
| tte-17 | autre | non répondue (abstain) | non correcte, 0/0 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non |

## Questions dont le verdict change : A2 vs A (6)

2 mieux, 3 moins bien, 1 autre (« autre » : même correction, autre nombre d'énoncés non prouvés ou autre statut).

| id | sens | A | A2 |
|---|---|---|---|
| u-lvmh-09 | moins bien | correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non correcte, 0/3 requis, 2 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-16 | mieux | non correcte, 5/6 requis, 1 faux, 0 énoncé(s) non prouvé(s) | correcte, 6/6 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-20 | autre | non répondue (abstain) | non répondue (clarify) |
| u-sch-18 | moins bien | correcte, 4/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (abstain) |
| u-sch-08 | mieux | correcte, 2/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | correcte, 3/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-10 | moins bien | correcte, 5/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non répondue (clarify) |

## Questions dont le verdict change : B vs A2 (13)

6 mieux, 1 moins bien, 6 autre (« autre » : même correction, autre nombre d'énoncés non prouvés ou autre statut).

| id | sens | A2 | B |
|---|---|---|---|
| u-saf-08 | autre | non répondue (abstain) | non répondue (clarify) |
| u-tte-06 | autre | non répondue (abstain) | non correcte, 0/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-lvmh-09 | mieux | non correcte, 0/3 requis, 2 faux, 0 énoncé(s) non prouvé(s) | non correcte, 1/3 requis, 1 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-06 | mieux | non répondue (abstain) | correcte, 4/12 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-07 | autre | non répondue (abstain) | non répondue (clarify) |
| u-saf-03 | mieux | non répondue (abstain) | correcte, 1/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-sch-05 | moins bien | correcte, 1/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) | non correcte, 0/3 requis, 1 faux, 0 énoncé(s) non prouvé(s) |
| u-tte-16 | mieux | non répondue (abstain) | correcte, 3/3 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-20 | autre | non répondue (clarify) | non répondue (abstain) |
| u-sch-18 | mieux | non répondue (abstain) | correcte, 3/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| bnp-06 | autre | non répondue (clarify) | non correcte, 0/1 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| u-saf-10 | mieux | non répondue (clarify) | correcte, 5/5 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
| tte-17 | autre | non répondue (abstain) | non correcte, 0/0 requis, 0 faux, 0 énoncé(s) non prouvé(s) |
