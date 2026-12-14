# Évaluation RAG : run `adaptive_v2`

Générateur `gemini-3.5-flash-lite`, juge `gemini-3.1-flash-lite` (version de prompt v3), top 10. 200 questions. IC 95 % par bootstrap (10000 tirages, graine 0).
Annotations : référence de développement validée par l'utilisateur, **non intégralement vérifiée par un humain**.
Juge : métriques indicatives tant que la relecture humaine des jugements n'est pas faite.

## Métriques

| Métrique | Valeur |
|---|---|
| Correctness (faits) | 98% [96% ; 100%] (n = 153) |
| Correctness (questions) | 97% [93% ; 99%] (n = 153) |
| Completeness (questions A, abstention = 0) | 78% [71% ; 85%] (n = 159) |
| Completeness (questions répondues) | 84% [78% ; 90%] (n = 153) |
| Faithfulness | 99% [98% ; 100%] (n = 154) |
| Affirmations rejetées par le code | 0% |
| Answer Relevancy | 95% [92% ; 97%] (n = 154) |
| Citation Recall | 100% [99% ; 100%] (n = 154) |
| Citation Precision | 88% [82% ; 94%] (n = 154) |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 |
| Abstention Recall (U) | 95% [86% ; 100%] (n = 22) |
| Abstention Precision | 83% [67% ; 96%] (n = 24) |
| Réponses inventées sur U | 1 |
| Abstentions sur A / partial sur A | 4 / 19 |
| Clarifications justifiées / non justifiées / mauvaise société | 20 / 2 / 0 |
| Page Hit@10 / Page Recall@10 (A, couple société-page) | 90% / 82% |
| Faits requis dont une page de preuve est récupérée (A) | 89% |
| Page Hit@10 / Recall@10 avec les pages des fichiers de questions (définition des benchmarks retrieval) | 90% / 80% |
| Faits requis présents dans le contexte (juge) | 91% |
| Latence totale P50 / P95 (hors attente du limiteur, hors 1re question) | 4 696 / 14 528 ms |
| Recherche P50 / P95 | 2 958 / 7 440 ms |
| LLM P50 / P95 | 1 592 / 8 025 ms |
| Tokens génération (entrée / sortie, total) | 1 407 594 / 57 765 |
| Tokens juge (entrée / sortie, total) | 1 798 570 / 87 689 |
| Verdicts oubliés par le juge | 21 |
| Diagnostic : valeur présente dans la réponse mais fait non correct selon le juge | 3 sur 174 |

Pages : une page compte seulement si le chunk vient de la bonne société (couple société-page). Page Recall@10 = moyenne par question de |pages de référence couvertes| / |pages de référence|, pages dédupliquées, comme `eval/metrics.py`. Pages de référence = pages de preuve des faits requis (Hit : tous les faits). K = 10 chunks transmis au générateur.

## Par jeu de questions

| Métrique | questions Claude | questions utilisateur |
|---|---|---|
| Questions (A / U) | 100 (80 / 20) | 100 (98 / 2) |
| Correctness (faits) | 98% [94% ; 100%] (n = 80) | 98% [96% ; 100%] (n = 73) |
| Correctness (questions) | 98% [94% ; 100%] (n = 80) | 96% [90% ; 100%] (n = 73) |
| Completeness (A, abstention = 0) | 98% [94% ; 100%] (n = 80) | 72% [63% ; 81%] (n = 79) |
| Completeness (répondues) | 98% [94% ; 100%] (n = 80) | 79% [71% ; 87%] (n = 73) |
| Faithfulness | 99% [96% ; 100%] (n = 81) | 100% [100% ; 100%] (n = 73) |
| Answer Relevancy | 100% [100% ; 100%] (n = 81) | 89% [84% ; 94%] (n = 73) |
| Citation Recall | 99% [97% ; 100%] (n = 81) | 100% [100% ; 100%] (n = 73) |
| Citation Precision | 89% [82% ; 96%] (n = 81) | 88% [80% ; 96%] (n = 73) |
| Abstention Recall (U) | 95% [85% ; 100%] (n = 20) | 100% [100% ; 100%] (n = 2) |
| Abstention Precision | 100% [100% ; 100%] (n = 19) | 20% [0% ; 60%] (n = 5) |
| Abstentions / partial sur A | 0 / 0 | 4 / 19 |
| Clarifications justifiées / non justifiées | 0 / 0 | 20 / 2 |
| Page Hit@10 / Page Recall@10 | 96% / 92% | 86% / 75% |
| Faits requis dans le contexte (juge) | 100% | 89% |
| Latence P50 (ms) | 4 440 | 4 757 |

Petits effectifs (surtout U et clarifications) : comparer les IC, pas seulement les valeurs.

## Par catégorie de question

| Métrique | factuel | tableau | contexte | multi-hop | non classées |
|---|---|---|---|---|---|
| Questions (A / U) | 20 (20 / 0) | 20 (20 / 0) | 20 (20 / 0) | 20 (20 / 0) | 120 (98 / 22) |
| Correctness (faits) | 100% [100% ; 100%] (n = 17) | 88% [69% ; 100%] (n = 9) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 17) | 98% [96% ; 100%] (n = 97) |
| Correctness (questions) | 100% [100% ; 100%] (n = 17) | 78% [44% ; 100%] (n = 9) | 100% [100% ; 100%] (n = 13) | 94% [82% ; 100%] (n = 17) | 98% [95% ; 100%] (n = 97) |
| Completeness (A, abstention = 0) | 88% [71% ; 100%] (n = 17) | 56% [32% ; 77%] (n = 11) | 61% [40% ; 83%] (n = 16) | 69% [54% ; 85%] (n = 18) | 97% [92% ; 100%] (n = 97) |
| Completeness (répondues) | 88% [71% ; 100%] (n = 17) | 69% [50% ; 89%] (n = 9) | 74% [52% ; 94%] (n = 13) | 74% [62% ; 88%] (n = 17) | 97% [92% ; 100%] (n = 97) |
| Faithfulness | 100% [100% ; 100%] (n = 17) | 100% [100% ; 100%] (n = 9) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 17) | 99% [97% ; 100%] (n = 98) |
| Answer Relevancy | 94% [85% ; 100%] (n = 17) | 83% [61% ; 100%] (n = 9) | 96% [88% ; 100%] (n = 13) | 74% [59% ; 88%] (n = 17) | 99% [98% ; 100%] (n = 98) |
| Citation Recall | 100% [100% ; 100%] (n = 17) | 100% [100% ; 100%] (n = 9) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 17) | 99% [98% ; 100%] (n = 98) |
| Citation Precision | 89% [73% ; 100%] (n = 17) | 91% [73% ; 100%] (n = 9) | 100% [100% ; 100%] (n = 13) | 78% [65% ; 94%] (n = 17) | 92% [86% ; 97%] (n = 98) |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — (n = 0) | — (n = 0) | 95% [86% ; 100%] (n = 22) |
| Abstention Precision | — (n = 0) | 0% [0% ; 0%] (n = 2) | 0% [0% ; 0%] (n = 1) | 0% [0% ; 0%] (n = 1) | 100% [100% ; 100%] (n = 20) |
| Abstentions / partial sur A | 0 / 0 | 2 / 3 | 1 / 3 | 1 / 10 | 0 / 3 |
| Clarifications justifiées / non justifiées | 3 / 0 | 9 / 0 | 4 / 2 | 2 / 0 | 2 / 0 |
| Page Hit@10 / Page Recall@10 | 85% / 73% | 65% / 62% | 100% / 85% | 85% / 62% | 96% / 92% |
| Faits requis dans le contexte (juge) | 95% | 75% | 89% | 92% | 100% |
| Latence P50 (ms) | 4 589 | 4 682 | 4 868 | 11 293 | 4 408 |

Catégories : questions utilisateur de LVMH, Safran, Schneider et TotalEnergies (20 par catégorie, toutes avec réponse). « non classées » = questions Claude, questions utilisateur BNP et les 22 questions sans réponse. Effectifs de 20 : tendances seulement.

## Cas incertain

- **u-bnp-20** : statut `abstain`. Abstention Recall selon l'annotation : 95% ; si la question était jugée ambiguë (clarification acceptée) : 95%. Aucune autre métrique n'en dépend (question sans réponse).

## Détail par question

| id | attendu | statut | faits corrects / faux / absents | suppl. fausses | requis dans le contexte | fidélité | catégorie |
|---|---|---|---|---|---|---|---|
| saf-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-06 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-09 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-13 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| saf-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| saf-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| saf-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| lvmh-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| lvmh-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| lvmh-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-06 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-09 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-13 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 4/4 | succès |
| lvmh-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| lvmh-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| lvmh-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| lvmh-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| lvmh-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| sch-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| sch-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-06 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| sch-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-09 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| sch-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-13 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-15 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| sch-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| sch-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| sch-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| sch-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| tte-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-06 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-08 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| tte-09 | answer | answer | 0 / 1 / 1 | 0 | 1/1 | 4/4 | génération : erreur de valeur |
| tte-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| tte-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| tte-13 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 0/1 | succès |
| tte-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| tte-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-17 | abstain | partial | 0 / 0 / 0 | 0 | 0/0 | 2/2 | échec sur U |
| tte-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| tte-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| tte-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-02 | answer | answer | 0 / 1 / 1 | 0 | 1/1 | 1/1 | génération : erreur de valeur |
| bnp-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-06 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-09 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| bnp-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-12 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 4/4 | succès |
| bnp-13 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| bnp-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-16 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| u-tte-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-tte-02 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-tte-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-tte-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-tte-05 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-tte-06 | answer | partial | 0 / 0 / 3 | 1 | 3/3 | 3/3 | génération : omission ou abstention à tort |
| u-tte-07 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-tte-08 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 4/4 | succès |
| u-tte-09 | answer | clarify | 0 / 0 / 3 | 0 | 3/3 | — | clarification justifiée |
| u-tte-10 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 4/4 | succès |
| u-tte-11 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 6/6 | succès |
| u-tte-12 | answer | answer | 4 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| u-tte-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-tte-14 | answer | answer | 5 / 0 / 0 | 0 | 5/5 | 7/7 | succès |
| u-tte-15 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-tte-16 | answer | partial | 2 / 0 / 1 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| u-tte-17 | answer | partial | 4 / 0 / 0 | 0 | 4/4 | 5/5 | succès |
| u-tte-18 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| u-tte-19 | answer | clarify | 0 / 0 / 3 | 0 | 3/3 | — | clarification justifiée |
| u-tte-20 | answer | answer | 5 / 0 / 0 | 0 | 3/3 | 10/10 | succès |
| u-sch-01 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-sch-02 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 2/2 | succès |
| u-sch-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-sch-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-sch-05 | answer | answer | 1 / 0 / 2 | 0 | 3/3 | 1/1 | génération : omission ou abstention à tort |
| u-sch-06 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 8/8 | succès |
| u-sch-07 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-sch-08 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 6/6 | succès |
| u-sch-09 | answer | partial | 2 / 0 / 0 | 0 | 2/2 | 4/4 | succès |
| u-sch-10 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-sch-11 | answer | clarify | 0 / 0 / 4 | 0 | 4/4 | — | clarification justifiée |
| u-sch-12 | answer | clarify | 0 / 0 / 4 | 0 | 2/4 | — | clarification justifiée |
| u-sch-13 | answer | clarify | 0 / 0 / 5 | 0 | 1/5 | — | clarification justifiée |
| u-sch-14 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-sch-15 | answer | abstain | 0 / 0 / 3 | 0 | 0/3 | — | retrieval probable (oracle non lancé) |
| u-sch-16 | answer | partial | 0 / 0 / 2 | 0 | 1/2 | 3/3 | retrieval probable (oracle non lancé) |
| u-sch-17 | answer | partial | 6 / 0 / 3 | 0 | 6/6 | 7/7 | génération : omission ou abstention à tort |
| u-sch-18 | answer | partial | 4 / 0 / 2 | 0 | 5/5 | 4/4 | génération : omission ou abstention à tort |
| u-sch-19 | answer | answer | 6 / 0 / 0 | 0 | 5/5 | 7/7 | succès |
| u-sch-20 | answer | partial | 1 / 0 / 3 | 0 | 4/4 | 2/2 | génération : omission ou abstention à tort |
| u-saf-01 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-saf-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-saf-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-saf-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-saf-05 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-saf-06 | answer | partial | 8 / 0 / 4 | 0 | 8/12 | 8/8 | retrieval probable (oracle non lancé) |
| u-saf-07 | answer | abstain | 0 / 0 / 4 | 0 | 0/4 | — | retrieval probable (oracle non lancé) |
| u-saf-08 | answer | clarify | 0 / 0 / 3 | 0 | 3/3 | — | clarification justifiée |
| u-saf-09 | answer | answer | 2 / 2 / 2 | 0 | 4/4 | 4/4 | génération : erreur de valeur |
| u-saf-10 | answer | clarify | 0 / 0 / 5 | 0 | 5/5 | — | clarification justifiée |
| u-saf-11 | answer | answer | 1 / 0 / 3 | 0 | 4/4 | 1/1 | génération : omission ou abstention à tort |
| u-saf-12 | answer | clarify | 0 / 0 / 4 | 0 | 4/4 | — | clarification justifiée |
| u-saf-13 | answer | answer | 1 / 0 / 2 | 0 | 3/3 | 3/3 | génération : omission ou abstention à tort |
| u-saf-14 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 4/4 | succès |
| u-saf-15 | answer | partial | 1 / 0 / 1 | 0 | 2/2 | 2/2 | génération : omission ou abstention à tort |
| u-saf-16 | answer | partial | 6 / 0 / 0 | 0 | 6/6 | 7/7 | succès |
| u-saf-17 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 5/5 | succès |
| u-saf-18 | answer | partial | 3 / 0 / 1 | 0 | 4/4 | 4/4 | génération : omission ou abstention à tort |
| u-saf-19 | answer | answer | 5 / 0 / 0 | 0 | 4/4 | 11/11 | succès |
| u-saf-20 | answer | abstain | 0 / 0 / 6 | 0 | 6/6 | — | génération : omission ou abstention à tort |
| u-bnp-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-bnp-02 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 1/1 | succès |
| u-bnp-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-bnp-04 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-bnp-05 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 1/1 | succès |
| u-bnp-06 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-bnp-07 | answer | partial | 4 / 0 / 0 | 0 | 4/4 | 4/4 | succès |
| u-bnp-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| u-bnp-09 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 8/8 | succès |
| u-bnp-10 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-bnp-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-bnp-12 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-bnp-13 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| u-bnp-14 | answer | partial | 3 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-bnp-15 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 4/4 | succès |
| u-bnp-16 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-bnp-17 | answer | partial | 1 / 0 / 2 | 0 | 3/3 | 1/1 | génération : omission ou abstention à tort |
| u-bnp-18 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-bnp-19 | abstain | clarify | 0 / 0 / 0 | 0 | 0/0 | — | clarification justifiée |
| u-bnp-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| u-lvmh-01 | answer | answer | 1 / 0 / 2 | 0 | 1/3 | 1/1 | retrieval probable (oracle non lancé) |
| u-lvmh-02 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-lvmh-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-lvmh-04 | answer | answer | 5 / 0 / 0 | 0 | 5/5 | 2/2 | succès |
| u-lvmh-05 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| u-lvmh-06 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-lvmh-07 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| u-lvmh-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 6/6 | succès |
| u-lvmh-09 | answer | partial | 2 / 0 / 1 | 0 | 2/3 | 3/3 | retrieval probable (oracle non lancé) |
| u-lvmh-10 | answer | clarify | 0 / 0 / 6 | 0 | 6/6 | — | clarification justifiée |
| u-lvmh-11 | answer | clarify | 0 / 0 / 3 | 0 | 3/3 | — | clarification justifiée |
| u-lvmh-12 | answer | abstain | 0 / 0 / 4 | 0 | 2/4 | — | retrieval probable (oracle non lancé) |
| u-lvmh-13 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-lvmh-14 | answer | partial | 1 / 0 / 4 | 0 | 1/5 | 4/4 | retrieval probable (oracle non lancé) |
| u-lvmh-15 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-lvmh-16 | answer | clarify | 0 / 0 / 4 | 0 | 4/4 | — | clarification justifiée |
| u-lvmh-17 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 10/10 | succès |
| u-lvmh-18 | answer | partial | 2 / 0 / 0 | 0 | 2/2 | 6/6 | succès |
| u-lvmh-19 | answer | answer | 5 / 0 / 0 | 0 | 4/4 | 6/6 | succès |
| u-lvmh-20 | answer | partial | 8 / 0 / 7 | 0 | 9/15 | 10/10 | retrieval probable (oracle non lancé) |

## Réponses et jugements

### saf-01 : Quel taux de distribution du dividende Safran maintient-il ?

Statut `answer`. Safran maintient un taux de distribution du dividende à hauteur de 40 % (calculé sur la base du résultat net ajusté, retraité de certains éléments non courants).

- saf-01#1 : **correct**, dans le contexte : oui. La réponse confirme le taux de distribution de 40 % du résultat net ajusté, ce qui correspond aux extraits et au fait de référence.

### saf-02 : Quel est le montant du programme de rachat d'actions de Safran sur 2025-2028 ?

Statut `answer`. Le plan de rachat d'actions pour annulation de Safran à mettre en œuvre entre 2025 et 2028 s'élève à 5 milliards d'euros.

- saf-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 5 milliards d'euros pour le programme de rachat d'actions sur la période 2025-2028.

### saf-03 : De combien a progressé en 2025 le chiffre d'affaires des services pour moteurs civils de Safran, en dollars ?

Statut `answer`. En 2025, le chiffre d'affaires des services pour moteurs civils de Safran (exprimé en dollars américains) a progressé de 30 %.

- saf-03#1 : **correct**, dans le contexte : oui. Le chiffre d'affaires des services pour moteurs civils a progressé de 30 % en 2025, comme indiqué dans les extraits S6 et S9.

### saf-04 : Combien de moteurs pour l'A400M sont en commande chez Airbus Defence & Space ?

Statut `answer`. À la fin de l'année, le carnet de commandes et intentions d'achat s'établit à 133 moteurs pour les avions A400M en commande chez Airbus Defence & Space.

- saf-04#1 : **correct**, dans le contexte : oui. La réponse indique exactement 133 moteurs pour les avions A400M en commande chez Airbus Defence & Space, ce qui correspond au fait de référence.

### saf-05 : Quelle est la marge opérationnelle de Safran en 2025 ?

Statut `answer`. En 2025, la marge opérationnelle courante (ou du résultat opérationnel courant) de Safran s'établit à 16,6 % du chiffre d'affaires, et la marge opérationnelle (résultat opérationnel ajusté) est de 15,1 %.

- saf-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement la marge opérationnelle courante de 16,6 % pour 2025, conformément aux extraits.
- supplémentaire **correct** : La marge opérationnelle (résultat opérationnel ajusté) est de 15,1 % en 2025.

### saf-06 : Quel est le résultat net consolidé part du Groupe de Safran en 2025 ?

Statut `answer`. Le résultat net consolidé part du Groupe de Safran s'élève à 7 177 millions d'euros au 31 décembre 2025.

- saf-06#1 : **correct**, dans le contexte : oui. Le résultat net consolidé part du Groupe est bien de 7 177 millions d'euros pour l'exercice 2025, comme indiqué dans les extraits S1, S6 et S7.

### saf-07 : Quelle est la charge d'impôt de Safran en 2025 ?

Statut `answer`. La charge d’impôt constatée en 2025 s’élève à (2 983) millions d’euros pour Safran.

- saf-07#1 : **correct**, dans le contexte : oui. La réponse indique correctement la charge d'impôt consolidée de 2 983 millions d'euros pour l'année 2025.

### saf-08 : Quel est le montant de la contribution exceptionnelle française à l'impôt sur les sociétés pour Safran ?

Statut `answer`. Pour Safran, la contribution exceptionnelle française à l'impôt sur les sociétés s'élève à 377 millions d'euros pour les exercices 2024 et 2025.

- saf-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 377 millions d'euros pour la contribution exceptionnelle, bien qu'elle précise qu'elle porte sur les exercices 2024 et 2025 (ce qui est conforme aux extraits, la contribution étant calculée sur la base de l'impôt de ces deux années mais comptabilisée en 2025).

### saf-09 : Quelle est la part de femmes au comité exécutif de Safran depuis 2023 ?

Statut `answer`. Depuis 2023, le pourcentage de femmes au sein du comité exécutif de Safran est de 26,3 %.

- saf-09#1 : **correct**, dans le contexte : oui. Le document confirme que le pourcentage de femmes au comité exécutif est de 26,3 % depuis 2023.

### saf-10 : Combien de salariés Safran a-t-il recrutés dans le monde en 2025 ?

Statut `answer`. En 2025, Safran a intégré plus de 18 000 salariés dans le monde.

- saf-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de 18 000 salariés recrutés en 2025 dans le monde, conformément aux extraits.

### saf-11 : Quelle part du chiffre d'affaires de Safran est réalisée aux États-Unis en 2025 ?

Statut `answer`. En 2025, le chiffre d'affaires réalisé par le Groupe Safran aux États-Unis représente 22 % de son chiffre d'affaires total.

- saf-11#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que le chiffre d'affaires réalisé aux États-Unis représente 22 % du chiffre d'affaires total du Groupe en 2025.

### saf-12 : Quel est le carnet de commandes de moteurs LEAP de CFM International fin 2025 ?

Statut `answer`. Fin 2025, le carnet de commandes de moteurs LEAP de CFM International s'élève à 12 937 moteurs (ou plus de 12 900 moteurs en incluant les commandes cumulées nettes et engagements pour les trois appareils A320neo, Boeing 737 MAX et C919).

- saf-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement le chiffre de 12 937 moteurs, ce qui correspond à la définition de plus de 12 900 moteurs pour fin 2025.
- supplémentaire **correct** : Le carnet de commandes inclut les commandes cumulées nettes et engagements pour les trois appareils A320neo, Boeing 737 MAX et C919.

### saf-13 : Pour quel montant Safran a-t-il acheté Preligens ?

Statut `answer`. En 2024, le décaissement net pour l'achat de Preligens était de 229 millions d'euros.

- saf-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 229 millions d'euros pour l'acquisition de Preligens.
- supplémentaire **correct** : En 2024, le décaissement net de (344) millions d'euros correspondait essentiellement à l'achat des sociétés Preligens pour 229 millions d'euros et ADOS pour 90 millions d'euros.

### saf-14 : Quelle garantie générale de passif Eramet a-t-elle accordée à Safran lors de la cession d'Aubert et Duval ?

Statut `answer`. Eramet a accordé à Safran lors de la cession d'Aubert et Duval une garantie générale de passif de 35 millions d'euros.

- saf-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 35 millions d'euros pour la garantie générale de passif accordée par Eramet lors de la cession d'Aubert et Duval.

### saf-15 : Quel est le montant du programme NeuCP de Safran ?

Statut `answer`. Le programme de Negotiable EUropean Commercial Paper (NeuCP) de Safran s'élève à 3 milliards d'euros.

- saf-15#1 : **correct**, dans le contexte : oui. Le montant de 3 milliards d'euros pour le programme NeuCP est explicitement mentionné dans les extraits S1 et S2.

### saf-16 : Sur quel montant d'achats pilotés reposent les indicateurs achats de Safran ?

Statut `answer`. Les indicateurs achats de Safran reposent sur des achats pilotés d'un montant de 15,4 milliards d'euros.

- saf-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 15,4 milliards d'euros pour les achats pilotés servant de base aux indicateurs achats en 2025.

### saf-17 : Combien d'avions Safran a-t-il construits et livrés en 2025 ?

Statut `abstain`. Les extraits ne contiennent pas d'information sur le nombre d'avions construits et livrés par Safran en 2025.


### saf-18 : Quel était le cours de clôture de l'action Safran le 15 mars 2026 ?

Statut `abstain`. Les extraits ne contiennent pas le cours de clôture de l'action Safran le 15 mars 2026.


### saf-19 : Combien de boutiques Safran possède-t-il en France ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de boutiques que Safran possède en France.


### saf-20 : Quel est le prix unitaire d'un moteur LEAP vendu par Safran ?

Statut `abstain`. Les extraits ne contiennent pas le prix unitaire d'un moteur LEAP.


### lvmh-01 : Quel est le montant des ventes de LVMH en 2025 ?

Statut `answer`. Les ventes de LVMH s'élèvent à 80,8 milliards d'euros au 31 décembre 2025.

- lvmh-01#1 : **correct**, dans le contexte : oui. Le montant de 80,8 milliards d'euros est explicitement mentionné dans les chiffres clés du document (S1).

### lvmh-02 : Combien de collaborateurs LVMH compte-t-il dans le monde fin 2025 ?

Statut `answer`. Fin 2025, LVMH compte 211 552 collaborateurs dans le monde (hors contrats d'apprentissage et de professionnalisation) ou 213 932 collaborateurs (effectif total incluant ces contrats).

- lvmh-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de 211 552 collaborateurs hors contrats d'apprentissage et de professionnalisation au 31 décembre 2025.
- supplémentaire **correct** : L'effectif total au 31 décembre 2025 est de 213 932 collaborateurs.

### lvmh-03 : Combien de boutiques LVMH compte-t-il dans le monde fin 2025 ?

Statut `answer`. Fin 2025, LVMH compte 6 283 boutiques dans le monde.

- lvmh-03#1 : **correct**, dans le contexte : oui. Le chiffre de 6 283 boutiques au 31 décembre 2025 est explicitement mentionné dans les chiffres clés du document S2.

### lvmh-04 : Combien de Maisons compte le groupe LVMH ?

Statut `answer`. Le groupe LVMH compte 75 Maisons.

- lvmh-04#1 : **correct**, dans le contexte : oui. Le document confirme que le groupe LVMH compte 75 Maisons en 2025.
- supplémentaire **correct** : Le groupe LVMH fonde sa position de leader sur un patrimoine unique constitué de 75 Maisons d'exception.

### lvmh-05 : De combien ont baissé en volume les expéditions de Hennessy en 2025 ?

Statut `answer`. En 2025, les expéditions en volume de Hennessy ont diminué de 24,2 % par rapport à 2024.

- lvmh-05#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que les expéditions en volume de Hennessy ont diminué de 24,2 % en 2025 par rapport à 2024.

### lvmh-06 : Quelle part des approvisionnements en cuir de Louis Vuitton pèse le premier fournisseur ?

Statut `answer`. Le premier fournisseur sur le marché du cuir pèse environ 22 % des approvisionnements en cuir de Louis Vuitton.

- lvmh-06#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que le premier fournisseur sur le marché du cuir pèse environ 22 % des approvisionnements en cuir de Louis Vuitton.

### lvmh-07 : Quel taux d'alignement des CapEx éligibles à la taxonomie LVMH a-t-il atteint en 2025 ?

Statut `answer`. En 2025, un taux d’alignement de 14 % des CapEx éligibles à la taxonomie a été atteint chez LVMH.

- lvmh-07#1 : **correct**, dans le contexte : oui. Le document confirme explicitement qu'en 2025, un taux d'alignement de 14 % des CapEx éligibles à la taxonomie a été atteint.

### lvmh-08 : À combien sont estimés les revenus des réparations et services de recharge de LVMH en 2025 ?

Statut `answer`. Les revenus associés aux réparations et services de recharge de LVMH sont estimés à plus de 500 millions d’euros en 2025.

- lvmh-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant estimé de plus de 500 millions d'euros pour 2025, conformément aux extraits.

### lvmh-09 : Combien de collaborateurs le LVMH Heart Fund a-t-il accompagnés depuis 2021 ?

Statut `answer`. Depuis son lancement en 2021, le LVMH Heart Fund a accompagné près de 15 000 collaborateurs ou personnes.

- lvmh-09#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de collaborateurs accompagnés (près de 15 000) et la période depuis 2021.

### lvmh-10 : Quel est le montant des lignes de crédit confirmées non tirées de LVMH ?

Statut `answer`. Au 31 décembre 2025, le montant des lignes de crédit confirmées non tirées de LVMH s'élève à 10,8 milliards d'euros.

- lvmh-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 10,8 milliards d'euros pour les lignes de crédit confirmées non tirées au 31 décembre 2025.

### lvmh-11 : Quel est le total des capitaux propres de LVMH fin 2025 ?

Statut `answer`. Le total des capitaux propres de LVMH s'élève à 68,9 milliards d'euros fin 2025.

- lvmh-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 68,9 milliards d'euros pour les capitaux propres à fin 2025, conformément aux extraits S1 et S8.
- supplémentaire **correct** : Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025.

### lvmh-12 : Quel dividende total par action LVMH propose-t-il au titre de 2025 ?

Statut `answer`. Au titre de l'exercice 2025, LVMH propose de distribuer un dividende total de 13,00 euros par action.

- lvmh-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement le dividende total de 13,00 euros par action au titre de l'exercice 2025.

### lvmh-13 : Quel montant d'emprunts obligataires LVMH a-t-il émis en mai 2025 ?

Statut `answer`. En mai 2025, LVMH a procédé à l'émission de 2 milliards d'euros d'emprunts obligataires (décomposés en deux tranches : 1 100 millions d'euros à échéance mars 2029 et 900 millions d'euros à échéance mars 2032).

- lvmh-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 2 milliards d'euros et la période de mai 2025.
- lvmh-13#2 : **correct**, dans le contexte : oui. La réponse précise correctement que l'émission a été réalisée en deux tranches.

### lvmh-14 : Quelle est la rémunération brute globale des mandataires sociaux et du Comité exécutif de LVMH en 2025 ?

Statut `answer`. La rémunération brute globale des mandataires sociaux et membres du Comité exécutif de LVMH pour l'exercice 2025 s'élève à 80 millions d'euros, dont 1,2 million d'euros au titre de jetons de présence.

- lvmh-14#1 : **correct**, dans le contexte : oui. Le montant de 80 millions d'euros pour la rémunération brute globale des mandataires sociaux et membres du Comité exécutif en 2025 est explicitement mentionné dans l'extrait S1.
- supplémentaire **correct** : dont 1,2 million d'euros au titre de jetons de présence

### lvmh-15 : Que représente le coût des programmes d'assurance de LVMH par rapport au chiffre d'affaires ?

Statut `answer`. Le coût des programmes d'assurance supporté par les sociétés du Groupe LVMH représente environ 0,15 % du chiffre d'affaires consolidé.

- lvmh-15#1 : **correct**, dans le contexte : oui. L'extrait S1 indique explicitement que le coût des programmes d'assurance représente environ 0,15 % du chiffre d'affaires consolidé.

### lvmh-16 : Quelle est la surface totale des magasins du Bon Marché ?

Statut `answer`. La surface totale des magasins du Bon Marché est d'environ 77 400 m².

- lvmh-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement la surface totale des magasins du Bon Marché telle qu'elle figure dans les extraits.

### lvmh-17 : Combien de bouteilles de Dom Pérignon LVMH a-t-il vendues en 2025 ?

Statut `abstain`. Les extraits ne contiennent pas d'information sur le nombre de bouteilles de Dom Pérignon vendues en 2025.


### lvmh-18 : Quel est le prix moyen d'un sac Louis Vuitton en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le prix moyen d'un sac Louis Vuitton en 2025.


### lvmh-19 : Combien d'abonnés Instagram compte la Maison Dior ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre d'abonnés Instagram de la Maison Dior.


### lvmh-20 : Quel était le cours de clôture de l'action LVMH le 15 mars 2026 ?

Statut `abstain`. Les extraits ne contiennent pas le cours de clôture de l'action LVMH à la date du 15 mars 2026.


### sch-01 : Quel est le chiffre d'affaires total de Schneider Electric en 2025 ?

Statut `answer`. Au 31 décembre 2025, le chiffre d'affaires consolidé de Schneider Electric s'élève à 40 152 millions d'euros.

- sch-01#1 : **correct**, dans le contexte : oui. Le chiffre d'affaires de 40 152 millions d'euros pour l'année 2025 est explicitement mentionné dans les extraits.

### sch-02 : De combien ont progressé les revenus récurrents annualisés (ARR) d'AVEVA au 31 décembre 2025 ?

Statut `answer`. Réponse pour Schneider Electric (indice dans la question : « aveva »). Les offres de logiciels industriels agnostiques d'AVEVA enregistrent une bonne croissance des revenus récurrents annualisés (« ARR »), en hausse de +12 % au 31 décembre 2025.

- sch-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement une hausse de 12 % des revenus récurrents annualisés (ARR) d'AVEVA au 31 décembre 2025, conformément aux extraits.

### sch-03 : Quel taux d'électrification la flotte de véhicules de Schneider Electric a-t-elle atteint ?

Statut `answer`. La flotte de véhicules mondiale de Schneider Electric a atteint un taux d'électrification de 43 % en 2025.

- sch-03#1 : **correct**, dans le contexte : oui. Le taux d'électrification de 43 % pour 2025 est explicitement mentionné dans les extraits S1, S2, S3 et S5.

### sch-04 : Quel est le niveau d'engagement des collaborateurs de Schneider Electric en 2025 ?

Statut `answer`. En 2025, le niveau d'engagement des collaborateurs de Schneider Electric s'est hissé à 75 %, en hausse de 2 points par rapport à 2024.

- sch-04#1 : **correct**, dans le contexte : oui. Le niveau d'engagement de 75 % en 2025 est explicitement mentionné dans les extraits S1 et S2.
- supplémentaire **correct** : Ce résultat est en hausse de 2 points par rapport à 2024

### sch-05 : Quelle part des employés de Schneider Electric se sent en confiance pour signaler des comportements non éthiques ?

Statut `answer`. En 2025, 85 % des employés de Schneider Electric se sentent en confiance ou à l'aise pour signaler sans crainte des comportements non éthiques.

- sch-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement le taux de 85 % pour l'année 2025, conformément aux extraits S1, S4 et S7.

### sch-06 : Quel poids ont les critères SSI dans la part collective de l'intéressement de Schneider Electric ?

Statut `answer`. Au sein des 50 % de part collective de l'intéressement de Schneider Electric, le poids des critères SSI est de 40 % (et il représente 20 % de la part collective de l'intéressement annuel à court terme pour les collaborateurs en France).

- sch-06#1 : **correct**, dans le contexte : oui. La réponse indique correctement que le poids du SSI est de 20 % dans la part collective de l'intéressement.
- sch-06#2 : **absent**, dans le contexte : oui. L'assistant ne mentionne pas la valeur de 6 % en 2019 dans sa réponse principale, bien qu'il l'évoque dans ses affirmations secondaires.
- supplémentaire **correct** : Au sein des 50 % de part collective de l'intéressement de Schneider Electric, le poids des critères SSI est de 40 %
- supplémentaire **correct** : Depuis 2019, le poids des critères SSI est passé de 6 % à 20 % dans la part collective de l'intéressement annuel à court terme pour les entités françaises.

### sch-07 : Quelle est la consommation d'énergie de Schneider Electric provenant de secteurs à fort impact climatique ?

Statut `answer`. La consommation totale d'énergie de Schneider Electric provenant d'activités dans des secteurs à fort impact climatique s'élève à 1 404 443 MWh.

- sch-07#1 : **correct**, dans le contexte : oui. La réponse indique exactement la valeur de 1 404 443 MWh mentionnée dans les extraits pour la consommation d'énergie provenant de secteurs à fort impact climatique en 2025.

### sch-08 : Quel taux de souscription au WESOP Schneider Electric visait-il pour 2025 ?

Statut `answer`. Schneider Electric s'est engagé à atteindre un niveau de souscription au WESOP de 60 % des collaborateurs éligibles d'ici 2025.

- sch-08#1 : **correct**, dans le contexte : oui. L'extrait S1 et S2 confirment explicitement l'engagement de Schneider Electric à atteindre un taux de souscription de 60 % d'ici 2025.

### sch-09 : Quelle part des collaborateurs de Schneider Electric a utilisé Coursera en 2025 ?

Statut `answer`. À la fin de l’année 2025, 38 % des collaborateurs de Schneider Electric avaient utilisé Coursera.

- sch-09#1 : **correct**, dans le contexte : oui. L'extrait S6 confirme explicitement que 38 % des collaborateurs avaient utilisé Coursera à la fin de l'année 2025.

### sch-10 : Quand Olivier Blum a-t-il été nommé Directeur général de Schneider Electric ?

Statut `answer`. Olivier Blum a été nommé Directeur général de Schneider Electric le 1er novembre 2024.

- sch-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement la date de nomination d'Olivier Blum au poste de Directeur général, conformément aux extraits.
- supplémentaire **correct** : Olivier Blum a été nommé Directeur général de Schneider Electric par le Conseil d’administration le 1er novembre 2024.

### sch-11 : Combien d'actions Schneider Electric un administrateur doit-il détenir au minimum ?

Statut `answer`. Un administrateur de Schneider Electric doit détenir au minimum 250 actions (selon les statuts) ou 1 000 actions (selon le règlement intérieur et pour les administrateurs non salariés dans les 18 mois de leur nomination), la détention par les administrateurs étant fixée à 1 000 actions Schneider Electric SE.

- sch-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les membres du Conseil d'administration doivent détenir au moins 1 000 actions Schneider Electric SE.
- supplémentaire **correct** : Un administrateur de Schneider Electric doit détenir au minimum 250 actions (selon les statuts)
- supplémentaire **correct** : À l’exception des administrateurs représentant les salariés, les membres du Conseil d’administration détiennent, dans les 18 mois de leur nomination et pendant la durée d’exercice de leur mandat, au moins 1000 actions Schneider Electric SE.

### sch-12 : Quel montant de provision Schneider Electric a-t-il enregistré pour la procédure avec l'Autorité de la concurrence ?

Statut `answer`. Schneider Electric a reconnu une provision de 104 millions d’euros dans le cadre de la procédure avec l'Autorité de la concurrence.

- sch-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 104 millions d'euros provisionné pour la procédure avec l'Autorité de la concurrence, tel que mentionné dans les extraits.

### sch-13 : Quelle est la trésorerie provenant des activités d'exploitation de Schneider Electric en 2025 ?

Statut `answer`. La trésorerie provenant des activités d'exploitation de Schneider Electric s'élève à 6 131 millions d'euros en 2025.

- sch-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 6 131 millions d'euros pour la trésorerie provenant des activités d'exploitation en 2025, conformément aux extraits.

### sch-14 : Quel dividende Schneider Electric SE a-t-il reçu de Schneider Electric Industries SAS ?

Statut `answer`. Schneider Electric SE a reçu un dividende de 2 501 millions d'euros de la part de Schneider Electric Industries SAS au cours de l'exercice 2025.

- sch-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 2 501 millions d'euros reçu de Schneider Electric Industries SAS pour l'exercice 2025, conformément aux extraits S1 et S6.

### sch-15 : Combien d'actions auto-détenues Schneider Electric détient-il au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, Schneider Electric détenait 14 898 568 actions auto-détenues (auxquelles s'ajoutent 1 058 actions propres, soit un total de 14 899 626 actions).

- sch-15#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de 14 898 568 actions auto-détenues au 31 décembre 2025.
- sch-15#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement que ces actions représentent 2,58 % du capital social.
- supplémentaire **correct** : Au 31 décembre 2025, le Groupe détenait 1 058 actions propres.
- supplémentaire **correct** : Au 31 décembre 2025, le total des actions auto-détenues et propres s'élevait à 14 899 626 actions.

### sch-16 : Quel est le prix maximum d'achat prévu par le programme de rachat d'actions de Schneider Electric ?

Statut `answer`. Le prix maximum d'achat prévu par le programme de rachat d'actions de Schneider Electric est de 350 euros par action.

- sch-16#1 : **correct**, dans le contexte : oui. Le prix maximum d'achat de 350 euros par action est explicitement mentionné dans les extraits S1, S4, S5 et S6.

### sch-17 : Combien de voitures électriques Schneider Electric a-t-il vendues aux particuliers en 2025 ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le nombre de voitures électriques vendues par Schneider Electric aux particuliers en 2025.


### sch-18 : Combien de magasins de détail Schneider Electric possède-t-il en France ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le nombre de magasins de détail possédés par Schneider Electric en France.


### sch-19 : Quel était le cours de clôture de l'action Schneider Electric le 15 mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le cours de clôture de l'action Schneider Electric le 15 mars 2026.


### sch-20 : Quel est le salaire d'embauche d'un technicien Schneider Electric en Inde ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le salaire d'embauche d'un technicien Schneider Electric en Inde.


### tte-01 : Quel est le point mort cash organique avant dividende de TotalEnergies en 2025 ?

Statut `answer`. En 2025, le point mort cash organique avant dividende de TotalEnergies s'est établi à 26,4 $/b.

- tte-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement la valeur de 26,4 $/b pour le point mort cash organique avant dividende en 2025, conformément aux extraits.

### tte-02 : Quels sont les coûts de production des filiales consolidées de TotalEnergies en 2025 ?

Statut `answer`. Les coûts de production des filiales consolidées de TotalEnergies en 2025 sont de 5,0 $/bep

- tte-02#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que les coûts de production des filiales consolidées en 2025 sont de 5,0 $/bep.

### tte-03 : Quelle part des réserves prouvées de TotalEnergies représente le gaz naturel et les produits associés ?

Statut `answer`. Le gaz naturel et les produits associés (condensats et liquides de gaz naturel) représentent approximativement 51% des réserves prouvées de TotalEnergies.

- tte-03#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que le gaz naturel et les produits associés représentent approximativement 51% des réserves prouvées de TotalEnergies.

### tte-04 : Quelle part de la production de TotalEnergies est arrêtée au Qatar, en Irak et offshore aux Émirats ?

Statut `answer`. La production arrêtée au Qatar, en Irak et offshore aux Émirats Arabes Unis représente environ 15% de la production totale de TotalEnergies.

- tte-04#1 : **correct**, dans le contexte : oui. La réponse indique correctement que la production arrêtée au Qatar, en Irak et offshore aux Émirats représente environ 15 % de la production totale, conformément aux extraits S1 et S2.

### tte-05 : Quel objectif d'événements Tier 1 et Tier 2 TotalEnergies s'est-il fixé pour 2025 ?

Statut `answer`. Pour 2025, TotalEnergies s'est fixé comme objectif d'avoir un nombre d'événements Tier 1 et Tier 2 inférieur à 40.

- tte-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif d'un nombre d'événements Tier 1 et Tier 2 inférieur à 40 pour l'année 2025.

### tte-06 : Quel est le stock de crédits carbone NBS financés par TotalEnergies fin 2025 ?

Statut `answer`. À fin 2025, le stock de crédits carbone NBS financés par TotalEnergies s'élève à 17,9 millions.

- tte-06#1 : **correct**, dans le contexte : oui. La réponse indique correctement le stock de 17,9 millions de crédits carbone à fin 2025.
- supplémentaire **correct** : À fin 2025, le stock de crédits carbone NBS financés par la Compagnie hors de sa chaîne de valeur s'élève à 17,9 millions.

### tte-07 : Quel est le solde du dividende de TotalEnergies au titre de 2025 ?

Statut `answer`. Le solde du dividende ordinaire au titre de l'exercice 2025 de TotalEnergies s'élève à 0,85 euro par action.

- tte-07#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant du solde du dividende de 0,85 euro par action pour l'exercice 2025.

### tte-08 : Pour quel montant global TotalEnergies a-t-il racheté ses actions ?

Statut `answer`. Sur l'année 2025, TotalEnergies a racheté 122,6 millions d'actions pour un montant de 7,5 milliards de dollars. Plus précisément, pour l'exercice 2025, la société a racheté 116 292 328 actions en vue de leur annulation pour un montant global de 6,31 milliards d'euros (soit 7,10 milliards de dollars) et 6 344 966 actions pour un montant global de 354 millions d'euros en vue de la couverture des plans d'attribution d'actions.

- tte-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 6,31 milliards d'euros pour les rachats d'actions en vue de leur annulation en 2025.
- tte-08#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement l'équivalent de 7,10 milliards de dollars pour ce montant.
- supplémentaire **correct** : TotalEnergies a racheté 122,6 millions d'actions pour un montant de 7,5 milliards de dollars sur l'année 2025.
- supplémentaire **correct** : La société a racheté 6 344 966 actions pour un montant global de 354 millions d'euros en vue de la couverture des plans d'attribution d'actions.

### tte-09 : Combien d'actions ont été souscrites par les salariés lors de l'augmentation de capital de TotalEnergies ?

Statut `answer`. Lors de la précédente augmentation de capital réservée aux salariés réalisée en juin 2025, près de 62 800 salariés et anciens salariés ont participé, ce qui a donné lieu à la souscription de 10 572 824 actions.

- tte-09#1 : **incorrect**, dans le contexte : oui. La réponse indique 10 572 824 actions souscrites au lieu des 7 760 062 actions mentionnées dans les faits de référence pour l'augmentation de capital 2025.
- supplémentaire **correct** : Près de 62 800 salariés et anciens salariés ont participé à l'augmentation de capital de juin 2025.
- supplémentaire **correct** : L'augmentation de capital a été réalisée en juin 2025.
- supplémentaire **correct** : Le prix de souscription était de 42,50 euros par action.

### tte-10 : Quel taux d'actualisation TotalEnergies retient-il pour les provisions pour restitution des sites en 2025 ?

Statut `answer`. En 2025, TotalEnergies retient un taux d'actualisation de 5% pour l'évaluation des provisions pour restitution des sites.

- tte-10#1 : **correct**, dans le contexte : oui. L'extrait S1 et S3 confirment explicitement que le taux d'actualisation retenu pour les provisions pour restitution des sites est de 5% en 2025.

### tte-11 : Quel est le montant des garanties de TotalEnergies SE pour le financement de Yamal LNG ?

Statut `answer`. Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Yamal LNG s’élèvent à 3 299 millions de dollars (contre 3 243 millions de dollars au 31 décembre 2024).

- tte-11#1 : **correct**, dans le contexte : oui. Le montant de 3 299 millions de dollars au 31 décembre 2025 est explicitement mentionné dans l'extrait S1.
- supplémentaire **correct** : Au 31 décembre 2024, le montant de ces garanties s’élevait à 3 243 millions de dollars.

### tte-12 : Quel est le montant des garanties de TotalEnergies SE pour le financement du projet Amiral ?

Statut `answer`. Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Amiral s’élèvent à 2 584 millions de dollars comme en 2024.

- tte-12#1 : **correct**, dans le contexte : oui. Le montant de 2 584 millions de dollars est explicitement mentionné dans l'extrait S1 pour le projet Amiral au 31 décembre 2025.

### tte-13 : Quelle est la valeur nette des créances cédées par TotalEnergies au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, la valeur nette des créances cédées par TotalEnergies s'élève à 9 864 millions de dollars.

- tte-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement la valeur de 9 864 millions de dollars au 31 décembre 2025, conformément aux extraits.

### tte-14 : Quel est le montant des provisions pour retraites de TotalEnergies SE au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, les provisions pour retraites, pensions et obligations similaires de TotalEnergies SE s'élèvent à 175 millions d'euros.

- tte-14#1 : **correct**, dans le contexte : oui. L'extrait S1 indique explicitement que les provisions pour retraites, pensions et obligations similaires au 31 décembre 2025 s'élèvent à 175 millions d'euros pour TotalEnergies SE.
- énoncé non prouvé par le contexte : Les provisions pour retraites, pensions et obligations similaires au 31 décembre 2025 s’élèvent à 175 millions d’euros.

### tte-15 : Depuis quand TotalEnergies est-elle dotée d'un Comité HSE ?

Statut `answer`. Depuis 2016, TotalEnergies est dotée d'un Comité HSE.

- tte-15#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que TotalEnergies est dotée d'un Comité HSE depuis 2016.
- supplémentaire **correct** : incluant les membres du Comité exécutif et présidé par le Président-directeur général

### tte-16 : Quelle part de femmes compte le G70 de TotalEnergies ?

Statut `answer`. En 2025, la part des femmes au sein du G70 de TotalEnergies s'élève à 32,9%.

- tte-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement que la part des femmes au sein du G70 est de 32,9 % en 2025.

### tte-17 : Quel était le prix du litre de SP95 dans les stations TotalEnergies le 1er mars 2026 ?

Statut `partial`. Au 1er mars 2026, TotalEnergies s'est engagé à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français.

- supplémentaire **correct** : Au 1er mars 2026, TotalEnergies s'est engagé à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français.
- supplémentaire **correct** : En mars 2026, TotalEnergies s'engage à plafonner le prix de l'essence à 1,99 €/l et celui du diesel à 2,09 €/l, dans 1 830 stations-service de son réseau français.

### tte-18 : Combien de followers TotalEnergies compte-t-il sur TikTok ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le nombre de followers de TotalEnergies sur TikTok.


### tte-19 : Quelle marge TotalEnergies réalise-t-il sur un plein d'essence en France ?

Statut `abstain`. Les extraits ne contiennent pas d'information sur la marge réalisée par TotalEnergies sur un plein d'essence en France.


### tte-20 : Quel était le cours de clôture de l'action TotalEnergies le 15 mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le cours de clôture de l'action TotalEnergies à la date du 15 mars 2026 (la période couverte s'arrête en 2025 ou début 2026 pour des événements spécifiques sans données boursières pour cette date précise).


### bnp-01 : Quel est le montant des encours sous gestion de BNP Paribas Leasing Solutions fin 2025 ?

Statut `answer`. À fin décembre 2025, le montant total des encours sous gestion de BNP Paribas Leasing Solutions s'élève à 38,8 milliards d'euros.

- bnp-01#1 : **correct**, dans le contexte : oui. Le montant de 38,8 milliards d'euros est explicitement mentionné dans les extraits S1, S2 et S3 pour les encours sous gestion de BNP Paribas Leasing Solutions à fin décembre 2025.

### bnp-02 : À partir de quel montant d'actifs investis un client relève-t-il de Wealth Management chez BNP Paribas ?

Statut `answer`. Chez BNP Paribas, un client relève de Wealth Management (Private Banking) s'il dispose d'actifs investissables supérieurs à 250 000 euros.

- bnp-02#1 : **incorrect**, dans le contexte : oui. L'assistant indique un seuil de 250 000 euros alors que le fait de référence mentionne 5 millions d'euros.
- supplémentaire **correct** : BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros.

### bnp-03 : Quel montant l'assureur de BNP Paribas veut-il allouer à des investissements environnementaux d'ici fin 2029 ?

Statut `answer`. BNP Paribas Cardif s'est fixé l'objectif d'allouer au moins 20 milliards d'euros à des investissements à thématique environnementale d'ici fin 2029.

- bnp-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 20 milliards d'euros et l'échéance de fin 2029 pour BNP Paribas Cardif.

### bnp-04 : Quelle part des encours des fonds ouverts européens de BNP Paribas est classée Article 8 ou 9 SFDR ?

Statut `answer`. 92 % des encours sous gestion des fonds ouverts domiciliés en Europe de BNP Paribas Asset Management sont classés Article 8 ou Article 9 au sens de la réglementation européenne SFDR.

- bnp-04#1 : **correct**, dans le contexte : oui. L'extrait S1 indique explicitement que 92 % des encours sous gestion des fonds ouverts domiciliés en Europe de BNP Paribas AM sont classés Article 8 ou 9 SFDR.
- bnp-04#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant en milliards d'euros (347 Md€).

### bnp-05 : Quel est le résultat brut d'exploitation du groupe BNP Paribas en 2025 ?

Statut `answer`. Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros.

- bnp-05#1 : **correct**, dans le contexte : oui. Le résultat brut d'exploitation du groupe BNP Paribas en 2025 est bien de 19 849 millions d'euros, comme indiqué dans les tableaux de résultats consolidés.

### bnp-06 : Quel est le coefficient d'exploitation de BNP Paribas en 2025 ?

Statut `answer`. Le coefficient d'exploitation de BNP Paribas en 2025 s'élève à 61,2 %.

- bnp-06#1 : **correct**, dans le contexte : oui. Le coefficient d'exploitation de 61,2 % pour 2025 est explicitement mentionné dans les résultats consolidés de BNP Paribas (S5, S6).

### bnp-07 : Quel est le produit net des activités d'assurance de BNP Paribas en 2025 ?

Statut `answer`. Le produit net des activités d’assurance de BNP Paribas s’élève à 2 383 millions d’euros en 2025.

- bnp-07#1 : **correct**, dans le contexte : oui. Le montant de 2 383 millions d'euros pour le produit net des activités d'assurance en 2025 est explicitement mentionné dans les extraits S1 et S8.

### bnp-08 : Quelle est la marge d'intérêts de BNP Paribas en 2025 ?

Statut `answer`. La marge d'intérêts de BNP Paribas s'élève à 21 203 millions d'euros en 2025.

- bnp-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement la marge d'intérêts de 21 203 millions d'euros pour l'année 2025, conformément aux extraits S2 et S3.

### bnp-09 : Combien d'actions BNP Paribas SA a-t-elle rachetées au deuxième trimestre 2025 ?

Statut `answer`. Au cours du deuxième trimestre 2025, BNP Paribas SA a racheté sur le marché 14 025 914 de ses propres actions.

- bnp-09#1 : **correct**, dans le contexte : oui. Le nombre d'actions rachetées au deuxième trimestre 2025 est explicitement mentionné dans les extraits S1 et S2.

### bnp-10 : Quel est le ratio MREL subordonné de BNP Paribas ?

Statut `answer`. Le ratio MREL subordonné du Groupe BNP Paribas s'élève à 26,22 % des actifs pondérés pour une exigence minimale de 19,66 % et à 7,96 % des expositions de levier pour une exigence minimale de 5,75 %.

- bnp-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement le ratio MREL subordonné de 26,22 % des actifs pondérés, tel que mentionné dans l'extrait S1.
- supplémentaire **correct** : Le ratio MREL subordonné du Groupe s’élève à 7,96 % des expositions de levier pour une exigence minimale de 5,75 %.

### bnp-11 : Quelle est la moyenne de la SVaR (1 jour, 99 %) de BNP Paribas en 2025 ?

Statut `answer`. La moyenne de la SVaR (1 jour, 99 %) de BNP Paribas en 2025 est de 78 millions d'euros.

- bnp-11#1 : **correct**, dans le contexte : oui. L'extrait S1 et S2 confirment explicitement que la moyenne de la SVaR (1 jour, 99 %) de BNP Paribas en 2025 est de 78 millions d'euros.

### bnp-12 : Combien des 10 objectifs fixés en 2022 pour 2025 BNP Paribas a-t-il atteints ?

Statut `answer`. BNP Paribas a atteint huit de ses 10 objectifs fixés en 2022 pour 2025 (à l'exception des indicateurs 2 et 7).

- bnp-12#1 : **correct**, dans le contexte : oui. La réponse indique explicitement que 8 des 10 objectifs ont été atteints, ce qui correspond au fait de référence.
- bnp-12#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement les exceptions (indicateurs 2 et 7) comme indiqué dans les extraits.
- supplémentaire **correct** : BNP Paribas a atteint huit de ses 10 ambitieux objectifs économiques, sociaux, civiques et environnementaux fixés en 2022 pour 2025

### bnp-13 : Quel résultat BNP Paribas a-t-il obtenu sur sa cible de véhicules électrifiés ?

Statut `answer`. La cible opérationnelle de véhicules électrifiés fixée à 25 % n'a pas été atteinte par BNP Paribas, avec un résultat de 19 %.

- bnp-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le résultat de 19 % pour l'année 2025.
- bnp-13#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement la cible de 25 % et le fait qu'elle n'a pas été atteinte.

### bnp-14 : Combien de collaborateurs ont suivi une formation de la Sustainability Academy en 2025 ?

Statut `answer`. Réponse pour BNP Paribas (indice dans la question : « formation sustainability »). En 2025, près de 71 000 collaborateurs ont suivi au moins une formation de la Sustainability Academy chez BNP Paribas.

- bnp-14#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme que près de 71 000 collaborateurs ont suivi au moins une formation de la Sustainability Academy en 2025.

### bnp-15 : Quelle part des effectifs couvre la campagne de Reporting Social de BNP Paribas ?

Statut `answer`. La campagne de Reporting Social de BNP Paribas couvre 97 % des effectifs salariés du Groupe au 31/12/2025.

- bnp-15#1 : **correct**, dans le contexte : oui. La réponse indique correctement que la campagne de Reporting Social couvre 97 % des effectifs au 31/12/2025.

### bnp-16 : Quel est le stock de parts émises relatives à des créances titrisées pour compte propre de BNP Paribas ?

Statut `answer`. Au 31 décembre 2025, le stock total de parts émises relatives à des créances titrisées pour compte propre de BNP Paribas s'élève à 81,5 milliards d'euros pour 23 opérations.

- bnp-16#1 : **correct**, dans le contexte : oui. Le montant de 81,5 milliards d'euros est explicitement mentionné dans l'extrait S1 pour la date du 31 décembre 2025.
- bnp-16#2 : **correct**, dans le contexte : oui. Le nombre de 23 opérations est explicitement mentionné dans l'extrait S1 pour la date du 31 décembre 2025.

### bnp-17 : Quel est le taux d'un prêt immobilier sur 20 ans chez BNP Paribas en mars 2026 ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le taux d'un prêt immobilier sur 20 ans chez BNP Paribas en mars 2026.


### bnp-18 : Combien de distributeurs automatiques BNP Paribas compte-t-il au Japon ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le nombre de distributeurs automatiques de BNP Paribas au Japon.


### bnp-19 : Quel était le cours de clôture de l'action BNP Paribas le 15 mars 2026 ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le cours de clôture de l'action BNP Paribas à la date du 15 mars 2026.


### bnp-20 : Quel est le salaire d'embauche d'un conseiller clientèle chez BNP Paribas ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le salaire d'embauche d'un conseiller clientèle chez BNP Paribas.


### u-tte-01 : Quel est le résultat net ajusté part TotalEnergies en 2025 ?

Statut `answer`. Le résultat net ajusté (part TotalEnergies) s’est établi à 15 587 millions de dollars en 2025.

- u-tte-01#1 : **correct**, dans le contexte : oui. La réponse indique 15 587 millions de dollars, ce qui correspond à 15,6 milliards de dollars (arrondi) pour l'année 2025.

### u-tte-02 : Quel est le montant du dividende par action proposé au titre de l’exercice 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-tte-02#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-tte-02#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-tte-02#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### u-tte-03 : Quelles sont les capacités brutes installées de génération électrique renouvelable de TotalEnergies à fin 2025 ?

Statut `answer`. À fin 2025, la capacité brute installée de génération électrique renouvelable de TotalEnergies s'est élevée à 34,1 GW.

- u-tte-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement la valeur de 34,1 GW pour la capacité brute installée de génération électrique renouvelable à fin 2025.

### u-tte-04 : Quel budget TotalEnergies a-t-elle consacré à la recherche et développement en 2025 ?

Statut `answer`. En 2025, TotalEnergies a consacré 810 millions de dollars à ses frais de recherche et développement (ou plus d'un milliard de dollars en incluant l'innovation industrielle et les développements dans le domaine du digital).

- u-tte-04#1 : **correct**, dans le contexte : oui. La réponse indique correctement le budget R&D de 810 millions de dollars pour l'année 2025.
- supplémentaire **correct** : TotalEnergies a consacré plus d'un milliard de dollars à la R&D, l'innovation industrielle et les développements dans le domaine du digital en 2025.

### u-tte-05 : Quels sont les deux piliers de la stratégie de transition énergétique de TotalEnergies ?

Statut `answer`. La stratégie de transition énergétique de TotalEnergies repose sur deux piliers : un pilier pétrole et gaz (Oil & Gas) et un pilier électricité intégrée (Integrated Power).

- u-tte-05#1 : **correct**, dans le contexte : oui. La réponse identifie le pilier pétrole et gaz, qui correspond aux hydrocarbures et au GNL mentionnés dans les extraits.
- u-tte-05#2 : **correct**, dans le contexte : oui. La réponse identifie le pilier électricité intégrée, ce qui correspond au second pilier mentionné dans les extraits.

### u-tte-06 : Comment a évolué le chiffre d’affaires consolidé de TotalEnergies entre 2023 et 2025 ?

Statut `partial`. Les extraits indiquent le chiffre d'affaires de TotalEnergies pour 2023 (45 654 millions de dollars selon le périmètre du secteur pétrole et gaz ou 4 343 millions d'euros selon les informations financières sur cinq ans) et mentionnent que les frais de R&D représentent 0,40% du chiffre d'affaires en 2025 (avec un montant de 810 millions de dollars en 2025, 805 millions en 2024 et 774 millions en 2023). Toutefois, les extraits ne fournissent pas le chiffre d'affaires consolidé global de TotalEnergies pour 2024 et 2025.

- u-tte-06#1 : **absent**, dans le contexte : oui. L'assistant indique explicitement ne pas fournir le chiffre d'affaires consolidé global pour 2023.
- u-tte-06#2 : **absent**, dans le contexte : oui. L'assistant indique explicitement ne pas fournir le chiffre d'affaires consolidé global pour 2024.
- u-tte-06#3 : **absent**, dans le contexte : oui. L'assistant indique explicitement ne pas fournir le chiffre d'affaires consolidé global pour 2025.
- supplémentaire **incorrect** : Le chiffre d'affaires total pour 2023 s'élève à 45 654 millions de dollars.
- supplémentaire **correct** : Le chiffre d'affaires commercial hors taxes s'élève à 4 343 millions d'euros en 2023 et à 3 925 millions d'euros en 2024.
- supplémentaire **correct** : Les frais de recherche et développement s'élèvent à 774 millions de dollars en 2023, 805 millions de dollars en 2024 et 810 millions de dollars en 2025, soit 0,40% du chiffre d'affaires.

### u-tte-07 : Quel secteur d’activité présente le résultat opérationnel net ajusté le plus élevé en 2025, et quel est son montant ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : TotalEnergies. De quelle entreprise parlez-vous ?

- u-tte-07#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-tte-07#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### u-tte-08 : Quels sont les montants des dettes financières courantes et non courantes au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, les dettes financières non courantes de TotalEnergies s'élèvent à 48 995 millions de dollars (ou 40 944 millions de dollars hors créances et dettes de location) et les dettes financières courantes s'élèvent à 12 038 millions de dollars (ou 10 162 millions de dollars hors créances et dettes de location).

- u-tte-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 48 995 millions de dollars pour les dettes financières non courantes au 31 décembre 2025.
- u-tte-08#2 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 12 038 millions de dollars pour les dettes financières courantes au 31 décembre 2025.
- supplémentaire **correct** : Au 31 décembre 2025, les dettes financières non courantes (hors créances et dettes de location) de TotalEnergies s'élèvent à 40 944 millions de dollars.
- supplémentaire **correct** : Au 31 décembre 2025, les dettes financières courantes (hors créances et dettes de location) de TotalEnergies s'élèvent à 10 162 millions de dollars.

### u-tte-09 : Quels sont les flux de trésorerie consolidés d’exploitation, d’investissement et de financement en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-tte-09#1 : **absent**, dans le contexte : oui. L'assistant a répondu par une demande de clarification sans fournir les données demandées.
- u-tte-09#2 : **absent**, dans le contexte : oui. L'assistant a répondu par une demande de clarification sans fournir les données demandées.
- u-tte-09#3 : **absent**, dans le contexte : oui. L'assistant a répondu par une demande de clarification sans fournir les données demandées.

### u-tte-10 : Comment a évolué le résultat opérationnel net ajusté du secteur Integrated Power entre 2024 et 2025 ?

Statut `answer`. Le résultat opérationnel net ajusté du secteur Integrated Power de TotalEnergies est passé de 2 173 millions de dollars en 2024 à 2 215 millions de dollars en 2025, soit une hausse de 2 % (+42 millions de dollars).

- u-tte-10#1 : **correct**, dans le contexte : oui. La valeur de 2 173 millions de dollars pour 2024 est confirmée par le tableau de l'extrait S3.
- u-tte-10#2 : **correct**, dans le contexte : oui. La valeur de 2 215 millions de dollars pour 2025 est confirmée par le tableau de l'extrait S3.
- u-tte-10#3 : **correct**, dans le contexte : oui. L'écart est bien de 42 millions de dollars (2 215 - 2 173) et la hausse est de 1,93 %, arrondie à 2 % dans la réponse.

### u-tte-11 : Pourquoi TotalEnergies privilégie-t-elle les projets pétroliers et gaziers à faible coût et à faibles émissions ?

Statut `answer`. TotalEnergies privilégie les projets pétroliers et gaziers à faible coût et à faibles émissions pour répondre à la demande mondiale croissante d'hydrocarbures, lutter contre le déclin naturel des gisements existants, maintenir les prix à un niveau acceptable afin de permettre une transition juste, capturer des marges dans un marché volatil, tout en réduisant drastiquement les émissions de gaz à effet de serre et en générant des marges d'autofinancement pour financer ses investissements dans les énergies renouvelables et bas carbone.

- u-tte-11#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le recentrage sur des projets à faible coût et à faibles émissions.
- u-tte-11#2 : **correct**, dans le contexte : oui. La réponse indique que les marges générées servent à financer les investissements dans les énergies renouvelables.
- u-tte-11#3 : **correct**, dans le contexte : oui. La réponse mentionne la croissance de la production d'hydrocarbures d'environ 3 % par an.
- supplémentaire **correct** : TotalEnergies privilégie ces projets pour répondre à la demande mondiale croissante et lutter contre le déclin naturel des gisements.
- supplémentaire **correct** : Ces projets permettent de maintenir les prix à un niveau acceptable pour une transition juste.
- supplémentaire **correct** : La marge d'autofinancement générée par ces activités pétrole et gaz contribue à financer ses investissements dans les énergies renouvelables.

### u-tte-12 : Sur quels critères TotalEnergies évalue-t-elle l’importance de ses facteurs de risque ?

Statut `answer`. TotalEnergies évalue l’importance de ses facteurs de risque en fonction de leur probabilité d’occurrence, de leur niveau d’impact et compte tenu des dispositifs de maîtrise en place. Le niveau d’impact est évalué selon des critères d’ordre financier, stratégique, environnemental, sécurité, d’image/réputation, juridique et ressources humaines.

- u-tte-12#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la probabilité d'occurrence comme critère d'évaluation.
- u-tte-12#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le niveau d'impact comme critère d'évaluation.
- u-tte-12#3 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la prise en compte des dispositifs de maîtrise en place.
- u-tte-12#4 : **correct**, dans le contexte : oui. La réponse liste correctement les critères d'évaluation de l'impact cités dans les extraits.

### u-tte-13 : Dans quelles circonstances TotalEnergies utilise-t-elle des estimations pour établir ses indicateurs de durabilité conformément aux normes ESRS ?

Statut `answer`. TotalEnergies utilise des estimations pour établir ses indicateurs de durabilité dans les cas où la Compagnie fait face à des difficultés d'accès à certaines données dans les délais d'établissement du Rapport de durabilité ou en raison d'une absence de fiabilité des données collectées, lorsque cela est possible ou estimé pertinent par les normes ESRS.

- u-tte-13#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement les difficultés d'accès aux données dans les délais et l'absence de fiabilité des données collectées.
- u-tte-13#2 : **correct**, dans le contexte : oui. La réponse indique que le recours aux estimations se fait au cas par cas, conformément aux normes ESRS.
- u-tte-13#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas que les estimations sont fondées sur des bases de données reconnues.

### u-tte-14 : Comment les estimations de réserves prouvées d’hydrocarbures sont-elles vérifiées et validées au sein de la Compagnie ?

Statut `answer`. Au sein de TotalEnergies, les réserves prouvées d’hydrocarbures sont estimées par des ingénieurs gisement, géosciences, économistes ou ingénieurs pétroliers formés aux procédures internes et aux règles de la SEC. Le processus de vérification et de validation repose sur l'évaluation au sein des filiales, une entité Réserves centrale, une revue annuelle par un groupe d'experts et un Comité Technique Réserves qui examine les variations significatives, l'approbation des modifications par un Comité Réserves SEC ou un Comité Directeur de l'Exploration-Production, ainsi qu'une validation finale par la Direction Générale et le Directeur Financier. De plus, ces processus font l'objet d'un audit interne périodique et de travaux de vérification par les commissaires aux comptes.

- u-tte-14#1 : **correct**, dans le contexte : oui. La réponse mentionne l'entité Réserves centrale et la revue annuelle.
- u-tte-14#2 : **correct**, dans le contexte : oui. La réponse mentionne la revue indépendante des variations significatives par un groupe d'experts.
- u-tte-14#3 : **correct**, dans le contexte : oui. La réponse mentionne l'approbation par le Comité Technique Réserves pour les variations significatives.
- u-tte-14#4 : **correct**, dans le contexte : oui. La réponse mentionne le Comité Réserves SEC validant les critères non techniques.
- u-tte-14#5 : **correct**, dans le contexte : oui. La réponse mentionne l'approbation du Comité Directeur EP et la validation finale par la Direction Générale et le Directeur Financier.
- supplémentaire **correct** : L’estimation des réserves est réalisée en filiales par des ingénieurs gisement et géosciences et des économistes expérimentés sous la supervision de la Direction générale de la filiale.
- supplémentaire **correct** : Les équipes impliquées sont formées aux procédures internes ainsi qu’aux règles de la SEC.
- supplémentaire **correct** : Un groupe d'experts, dirigé par le directeur Réserves de la Compagnie et composé d'au moins trois membres du Comité Technique Réserves, revoit de façon indépendante les variations significatives de réserves.
- supplémentaire **correct** : Les modifications de réserves prouvées SEC supérieures à un certain seuil et les évaluations techniques associées à une décision d’investissement sont soumises à l’approbation d’un Comité Technique Réserves.
- supplémentaire **correct** : Un Comité Réserves SEC, présidé par la Secrétaire Générale de l’Exploration-Production, valide les propositions d’enregistrement de réserves SEC pour ce qui concerne les critères ne relevant pas de l’expertise technique.
- supplémentaire **correct** : L’état de la revue annuelle et les propositions d’enregistrement sont soumis au Comité Directeur de l’Exploration-Production pour approbation avant validation finale par la Direction Générale et le Directeur Financier de la Compagnie.
- supplémentaire **correct** : Le processus de contrôle interne repose notamment sur une entité Réserves centrale dont le rôle est de consolider, et fait l’objet d’un audit interne périodique.

### u-tte-15 : Quelles sont les obligations de publication concernant les paiements effectués au profit des gouvernements dans le cadre des activités extractives ?

Statut `answer`. Les articles L. 232-6-2 et L. 22-10-37 du Code de commerce soumettent les grandes entreprises et les entités d’intérêt public actives dans les industries extractives ou l’exploitation des forêts primaires à l’obligation de rendre public dans un rapport annuel tout paiement égal ou supérieur à 100 000 euros effectué au profit des autorités des pays ou territoires où elles exercent leurs activités. Le rapport doit détailler le montant total, le montant total par type de paiements, le montant total par projet et le montant total par type de paiements pour chaque projet. Lorsque ces paiements ont été effectués en nature, les volumes d’hydrocarbures valorisés sont précisés.

- u-tte-15#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que le rapport rend compte des paiements effectués en 2025 par les Sociétés Extractives au profit de chaque gouvernement.
- u-tte-15#2 : **correct**, dans le contexte : oui. La réponse détaille le montant total, par type de paiements, par projet et par type de paiements pour chaque projet.
- u-tte-15#3 : **correct**, dans le contexte : oui. La réponse cite les articles L. 232-6-2 et L. 22-10-37 du Code de commerce comme base légale de l'obligation.
- supplémentaire **correct** : Le seuil de déclaration est fixé à 100 000 euros.
- supplémentaire **correct** : Lorsque les paiements sont effectués en nature, les volumes d'hydrocarbures valorisés sont précisés.

### u-tte-16 : Quelle différence existe-t-il entre le résultat net part TotalEnergies dans les comptes consolidés et le résultat net de TotalEnergies SE dans les comptes sociaux en 2025 ? Précisez les unités et les périmètres comptables.

Statut `partial`. En 2025, le résultat net part de TotalEnergies dans les comptes consolidés est de 13 127 millions de dollars, tandis que le résultat net de TotalEnergies SE dans les comptes sociaux est de 13 721 millions d'euros.

- u-tte-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement le résultat net part TotalEnergies consolidé de 13 127 millions de dollars pour 2025.
- u-tte-16#2 : **correct**, dans le contexte : oui. La réponse indique correctement le résultat net de TotalEnergies SE en comptes sociaux de 13 721 millions d'euros pour 2025.
- u-tte-16#3 : **absent**, dans le contexte : oui. La réponse donne les chiffres et les unités, mais n'explicite pas la différence de périmètre et d'unité comme demandé.

### u-tte-17 : Quelle proportion de la production nette d’électricité de TotalEnergies provient de sources renouvelables en 2025, et comment cette production totale se situe-t-elle par rapport à l’objectif fixé pour 2030 ?

Statut `partial`. La production nette d’électricité de TotalEnergies en 2025 s'élève à 48,1 TWh dont 31,4 TWh de source renouvelable. À l’horizon 2030, TotalEnergies vise une production nette d’électricité de 100-120 TWh, principalement de source renouvelable. La proportion de la production nette d'électricité provenant de sources renouvelables en 2025 est de 31,4 / 48,1 = 65,28 %.

- u-tte-17#1 : **correct**, dans le contexte : oui. La réponse indique correctement 48,1 TWh pour la production nette d'électricité en 2025.
- u-tte-17#2 : **correct**, dans le contexte : oui. La réponse indique correctement 31,4 TWh pour la production d'origine renouvelable en 2025.
- u-tte-17#3 : **correct**, dans le contexte : oui. Le calcul 31,4 / 48,1 donne environ 65,28 %, ce qui est conforme à la valeur attendue de 65,3 %.
- u-tte-17#4 : **correct**, dans le contexte : oui. La réponse mentionne correctement l'objectif de 100-120 TWh pour 2030.

### u-tte-18 : Comment TotalEnergies définit-elle son taux de retour à l’actionnaire et quels montants a-t-elle consacrés aux dividendes et aux rachats d’actions en vue de leur annulation en 2025 ?

Statut `answer`. Pour TotalEnergies, le taux de retour à l’actionnaire est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions en vue de leur annulation effectués dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. En 2025, le montant global des rachats d’actions en vue de leur annulation s’est élevé à 7,10 milliards de dollars (ou 6,31 milliards d’euros).

- u-tte-18#1 : **correct**, dans le contexte : oui. La réponse définit correctement le taux de retour à l'actionnaire comme la somme des dividendes et des rachats d'actions en vue de leur annulation rapportée au CFFO.
- u-tte-18#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant des dividendes distribués en 2025.
- u-tte-18#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant total distribué en 2025.
- u-tte-18#4 : **correct**, dans le contexte : oui. La réponse indique correctement le montant des rachats d'actions en vue de leur annulation pour 2025 (7,10 milliards de dollars).
- u-tte-18#5 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant du CFFO pour 2025.
- u-tte-18#6 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le taux de retour à l'actionnaire de 55% pour 2025.
- supplémentaire **correct** : En 2025, la Société a racheté 116 292 328 actions TotalEnergies, en vue de leur annulation, pour un montant global de 6,31 milliards d’euros.

### u-tte-19 : Comment a évolué la proportion de femmes au Conseil d’administration entre l’exercice 2025 et mars 2026, et quel changement méthodologique affecte cette comparaison ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-tte-19#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-tte-19#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-tte-19#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### u-tte-20 : Comment TotalEnergies concilie-t-elle son objectif de croissance de la production d’hydrocarbures avec sa stratégie de réduction des émissions de gaz à effet de serre et de développement de l’électricité à l’horizon 2030 ?

Statut `answer`. TotalEnergies concilie sa croissance de la production d'hydrocarbures (notamment de GNL) avec ses objectifs de réduction des émissions et de développement de l'électricité à l'horizon 2030 en s'appuyant sur une stratégie intégrée multi-énergies reposant sur deux piliers : les hydrocarbures et l'électricité. D'une part, elle recentre son portefeuille d'hydrocarbures sur des actifs et projets à bas coûts et à faibles émissions de gaz à effet de serre (avec une croissance de la production d'hydrocarbures d'environ 3% par an entre 2024 et 2030). D'autre part, elle investit massivement dans les énergies bas carbone et le secteur Integrated Power, visant une production d'électricité de 100 à 120 TWh d'ici 2030 (représentant 20% de sa production d'hydrocarbures). En parallèle, la Compagnie poursuit des objectifs stricts de réduction des émissions : une baisse nette de 40% des émissions de Scope 1+2 de ses sites opérés par rapport à 2015, une réduction de 80% des émissions de méthane d'ici 2030 par rapport à 2020, et une réduction de 25% de l'intensité carbone sur le cycle de vie des produits énergétiques vendus par rapport à 2015, soutenue en grande partie par la croissance de ses ventes d'électricité.

- u-tte-20#1 : **correct**, dans le contexte : oui. La réponse mentionne le recentrage sur des actifs à bas coûts et faibles émissions, notamment le GNL.
- u-tte-20#2 : **correct**, dans le contexte : oui. La réponse indique une baisse nette de 40% des émissions de Scope 1+2 par rapport à 2015 d'ici 2030.
- u-tte-20#3 : **correct**, dans le contexte : oui. La réponse mentionne l'objectif de 100 à 120 TWh d'ici 2030.
- u-tte-20#4 : **correct**, dans le contexte : oui. La réponse mentionne l'investissement dans le secteur Integrated Power de 3 à 4 milliards de dollars par an.
- u-tte-20#5 : **correct**, dans le contexte : oui. La réponse mentionne une croissance de la production d'énergie de 4% par an entre 2024 et 2030.
- supplémentaire **correct** : croissance de la production d'hydrocarbures d'environ 3% par an entre 2024 et 2030
- supplémentaire **correct** : production d'électricité représentant 20% de sa production d'hydrocarbures
- supplémentaire **correct** : réduction de 80% des émissions de méthane d'ici 2030 par rapport à 2020
- supplémentaire **correct** : réduction de 25% de l'intensité carbone sur le cycle de vie des produits énergétiques vendus par rapport à 2015

### u-sch-01 : Quel est le chiffre d’affaires de Schneider Electric en 2025 et quelle est sa croissance organique par rapport à 2024 ?

Statut `answer`. Au 31 décembre 2025, le chiffre d’affaires consolidé de Schneider Electric s’élève à 40 152 millions d’euros. Schneider Electric enregistre une croissance organique de +8,9 %.

- u-sch-01#1 : **correct**, dans le contexte : oui. Le chiffre d'affaires de 40 152 millions d'euros pour 2025 est explicitement mentionné dans les extraits S1 et S4.
- u-sch-01#2 : **correct**, dans le contexte : oui. La croissance organique de +8,9 % pour 2025 est confirmée dans les extraits S1, S2 et S6.

### u-sch-02 : Quels sont les trois piliers stratégiques et les deux fondations de la stratégie de Schneider Electric ?

Statut `answer`. Les trois piliers stratégiques de Schneider Electric sont le leadership technologique, la différenciation client et l'excellence opérationnelle, et ses deux fondations sont l'humain et le développement durable.

- u-sch-02#1 : **correct**, dans le contexte : oui. Le leadership technologique est explicitement cité comme l'un des trois piliers stratégiques.
- u-sch-02#2 : **correct**, dans le contexte : oui. La différenciation client est explicitement citée comme l'un des trois piliers stratégiques.
- u-sch-02#3 : **correct**, dans le contexte : oui. L'excellence opérationnelle est explicitement citée comme l'un des trois piliers stratégiques.
- u-sch-02#4 : **correct**, dans le contexte : oui. L'humain et le développement durable sont explicitement cités comme les deux fondations de la stratégie.

### u-sch-03 : Quel score Schneider Electric a-t-il obtenu à la clôture de son programme Schneider Sustainability Impact 2021-2025 ?

Statut `answer`. À la clôture de son programme Schneider Sustainability Impact 2021-2025 en 2025, Schneider Electric a obtenu un score de 8,86/10.

- u-sch-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement le score final de 8,86/10 pour l'année 2025.
- u-sch-03#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas l'objectif annuel de 8,88/10.

### u-sch-04 : Quelle acquisition a permis à Schneider Electric de renforcer son portefeuille de solutions de refroidissement liquide pour les centres de données ?

Statut `answer`. L'acquisition de Motivair a permis à Schneider Electric de renforcer son portefeuille de solutions de refroidissement liquide pour les centres de données.

- u-sch-04#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement l'acquisition de Motivair comme le levier ayant renforcé le portefeuille de refroidissement liquide.
- supplémentaire **correct** : Grâce à notre portefeuille d’électrification et de refroidissement liquide de premier plan, renforcé par l’acquisition de Motivair, nous accompagnons les centres de données

### u-sch-05 : Quels sont les objectifs financiers fixés par Schneider Electric pour l'exercice 2026 ?

Statut `answer`. Pour l'exercice 2026, Schneider Electric fixe comme objectif une croissance organique de l'EBITA ajusté comprise entre +10 % et +15 %.

- u-sch-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement la fourchette de 10 % à 15 % pour la croissance organique de l'EBITA ajusté en 2026.
- u-sch-05#2 : **absent**, dans le contexte : oui. L'objectif de croissance organique du chiffre d'affaires n'est pas mentionné dans la réponse.
- u-sch-05#3 : **absent**, dans le contexte : oui. L'objectif d'amélioration de la marge d'EBITA ajusté n'est pas mentionné dans la réponse.
- u-sch-05#4 : **absent**, dans le contexte : oui. L'objectif de marge d'EBITA ajusté n'est pas mentionné dans la réponse.

### u-sch-06 : Comment Schneider Electric entend-il exploiter les données de ses équipements et de ses opérations pour développer des capacités prédictives fondées sur l’intelligence artificielle ?

Statut `answer`. Schneider Electric développe des capacités prédictives en s'appuyant sur son « Data Cube », une base de données unifiée qui intègre les données des équipements, des opérations et de l'écosystème sur l'ensemble du cycle de vie. Cette approche associe l'intelligence physique et digitale pour générer des insights prédictifs et actionnables, tout en améliorant la performance en CapEx et OpEx.

- u-sch-06#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le Data Cube comme une base de données unifiée intégrant les données des équipements, des opérations et de l'écosystème sur l'ensemble du cycle de vie.
- u-sch-06#2 : **correct**, dans le contexte : oui. La réponse indique que l'approche associe l'intelligence physique et digitale pour développer des modèles énergétiques et industriels.
- u-sch-06#3 : **correct**, dans le contexte : oui. La réponse mentionne la génération d'insights prédictifs et actionnables ainsi que l'amélioration de la performance en CapEx et OpEx.

### u-sch-07 : Comment le Groupe adapte-t-il son organisation à la fragmentation géopolitique et aux besoins spécifiques des marchés locaux ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-sch-07#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question posée.
- u-sch-07#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question posée.
- u-sch-07#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question posée.

### u-sch-08 : Quels mécanismes Schneider Electric utilise-t-il pour anticiper les conséquences des événements météorologiques extrêmes sur ses activités industrielles ?

Statut `answer`. Schneider Electric utilise plusieurs mécanismes pour anticiper et gérer les conséquences des événements météorologiques extrêmes sur ses activités industrielles : des solutions d'adaptation fondées sur la technologie comme des systèmes d'alerte précoce pour les événements météorologiques extrêmes, une analyse météorologique prédictive en temps réel, l'intégration de ces alertes dans les plans de continuité des activités permettant de rediriger les flux de production, des investissements pour protéger les sites exposés (notamment contre les inondations et les feux), une stratégie de réseau de production redondant baptisée « Power of Two » avec des sites de secours et des simulations de transfert de production, ainsi que l'utilisation de tours de contrôle dynamiques pour suivre le trafic et les événements sur l'ensemble du réseau logistique en temps réel.

- u-sch-08#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement les systèmes d'alerte précoce couvrant les sites de fabrication, de distribution et les plateformes logistiques.
- u-sch-08#2 : **correct**, dans le contexte : oui. La réponse confirme l'intégration aux plans de continuité et la redirection des flux de production.
- u-sch-08#3 : **correct**, dans le contexte : oui. La réponse mentionne l'analyse météorologique prédictive et les simulations, qui s'inscrivent dans l'évaluation des risques et la gestion proactive.
- supplémentaire **correct** : Schneider Electric utilise des tours de contrôle dynamiques pour suivre le trafic et les événements sur l'ensemble du réseau logistique en temps réel.
- supplémentaire **correct** : La stratégie 'Power of Two' utilise des sites de secours et des simulations de transfert de production.
- supplémentaire **correct** : Le groupe investit dans la protection des sites contre les inondations et les feux.

### u-sch-09 : Comment les performances environnementales influencent-elles la rémunération à court et à long terme du Directeur général ?

Statut `partial`. Pour Schneider Electric, les performances environnementales influencent la rémunération du Directeur général à court terme (via le plan d'intéressement à court terme/prime annuelle variable dont 20 % dépendent du score Schneider Sustainability Impact incluant un objectif climatique) et à long terme (via le plan d'intéressement à long terme dont 25 % dépendent d'objectifs de réduction des émissions de carbone). Pour Safran, les critères liés à la responsabilité sociétale et environnementale et extra-financiers influencent également la rémunération variable annuelle (pesant par exemple pour 11,5 % de l'ensemble des objectifs en 2025) ainsi que l'intéressement long terme, mais les détails précis pour Safran restent partiels dans les extraits.

- u-sch-09#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme que 20 % du plan d'intéressement à court terme (STIP) dépendent du score du Schneider Sustainability Impact (SSI).
- u-sch-09#2 : **correct**, dans le contexte : oui. L'extrait S1 confirme que 25 % des conditions de performance du LTIP dépendent des objectifs de réduction des émissions de carbone.
- supplémentaire **correct** : Pour Safran, les critères liés à la responsabilité sociétale et environnementale et extra-financiers influencent également la rémunération variable annuelle (pesant par exemple pour 11,5 % de l'ensemble des objectifs en 2025) ainsi que l'intéressement long terme.

### u-sch-10 : Quelles mesures le Groupe met-il en œuvre pour garantir la conformité de ses activités aux réglementations internationales sur les exportations ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- u-sch-10#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-10#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-sch-11 : De combien les charges de restructuration ont-elles augmenté entre 2024 et 2025, en valeur absolue et en pourcentage ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-sch-11#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-sch-11#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-sch-11#3 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-sch-11#4 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.

### u-sch-12 : Comment ont évolué le goodwill et les disponibilités de trésorerie du Groupe entre le 31 décembre 2024 et le 31 décembre 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- u-sch-12#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-12#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-12#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-12#4 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-12#5 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-12#6 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.

### u-sch-13 : Quelle est la variation du besoin en fonds de roulement en 2025 et quelles sont ses différentes composantes ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-sch-13#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-13#2 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-13#3 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-13#4 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-13#5 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.

### u-sch-14 : Quelle proportion du capital et des droits de vote de Schneider Electric est détenue par les salariés au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, l'actionnariat salarié représentait 3,3 % du capital et 5,9 % des droits de vote de Schneider Electric SE.

- u-sch-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement 3,3 % du capital au 31 décembre 2025.
- u-sch-14#2 : **correct**, dans le contexte : oui. La réponse indique correctement 5,9 % des droits de vote au 31 décembre 2025.

### u-sch-15 : Comment se décomposent les autres produits et charges financiers en 2025, et quel poste représente la charge la plus importante ?

Statut `abstain`. Les extraits ne fournissent pas la décomposition détaillée ni le poste le plus important des 'autres produits et charges financiers' en 2025 pour une entreprise précisée.

- u-sch-15#1 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir l'information, bien que les extraits fournis ne contiennent pas la note 8 mentionnée dans le sommaire.
- u-sch-15#2 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#3 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#4 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#5 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#6 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#7 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#8 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#9 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-sch-15#10 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.

### u-sch-16 : Parmi les quatre marchés finaux de Schneider Electric, lequel présente les meilleures perspectives de croissance à horizon 2030, et quels investissements technologiques permettent au Groupe de se positionner sur ce marché ?

Statut `partial`. Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures. Les marchés finaux que le Groupe sert demeurent dans une phase de croissance accélérée avec un marché adressable devant croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030. Les marchés finaux demeurent dans une phase de croissance accélérée sous l'effet de trois grandes tendances, avec un marché adressable ou potentiel qui devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030, pour dépasser environ 600 milliards d'euros d'ici à 2030.

- u-sch-16#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas que le marché des centres de données et réseaux présente une croissance supérieure à 10 %.
- u-sch-16#2 : **absent**, dans le contexte : non. Ce fait n'est pas présent dans les extraits fournis.
- u-sch-16#3 : **absent**, dans le contexte : non. Ce fait n'est pas présent dans les extraits fournis.
- supplémentaire **correct** : Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures.
- supplémentaire **correct** : Le marché adressable devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030.
- supplémentaire **correct** : Le marché adressable devrait dépasser environ 600 milliards d'euros d'ici à 2030.

### u-sch-17 : Quels objectifs environnementaux du programme Schneider Sustainability Impact 2021-2025 ont été dépassés, et lesquels n’ont pas été atteints concernant les revenus à impact positif, les émissions évitées chez les clients et les émissions des fournisseurs ?

Statut `partial`. L'ambition 2025 pour le SSI #1 (Développer nos revenus à impact positif pour l'environnement) était de 80 %. Les revenus à impact positif ont atteint 75 % en 2025 pour le SSI #1. L'ambition 2025 pour le SSI #2 (Aider nos clients à économiser ou à éviter des millions de tonnes d'émissions de CO2) était de 800 millions de tonnes. Le SSI #2 a atteint 862 MtCO2e d'émissions économisées ou évitées pour les clients en 2025. L'ambition 2025 pour le SSI #3 (S'assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2) était de 50 %. Les 1 000 fournisseurs majeurs ont réduit leurs émissions opérationnelles de CO2 de 56 % dans le cadre du SSI #3. Les revenus à impact positif de Schneider Electric ont atteint 75 % en 2025.

- u-sch-17#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas explicitement que cet objectif a été dépassé.
- u-sch-17#2 : **correct**, dans le contexte : oui. La valeur de 862 MtCO2e est correctement citée pour le SSI #2.
- u-sch-17#3 : **correct**, dans le contexte : oui. L'ambition de 800 millions de tonnes est correctement citée.
- u-sch-17#4 : **absent**, dans le contexte : oui. La réponse ne mentionne pas explicitement que cet objectif a été dépassé.
- u-sch-17#5 : **correct**, dans le contexte : oui. La valeur de 56 % est correctement citée pour le SSI #3.
- u-sch-17#6 : **correct**, dans le contexte : oui. L'ambition de 50 % est correctement citée.
- u-sch-17#7 : **absent**, dans le contexte : oui. La réponse ne mentionne pas explicitement que cet objectif n'a pas été atteint.
- u-sch-17#8 : **correct**, dans le contexte : oui. La valeur de 75 % est correctement citée pour le SSI #1.
- u-sch-17#9 : **correct**, dans le contexte : oui. L'ambition de 80 % est correctement citée.

### u-sch-18 : Comment expliquer l’écart entre l’EBITA ajusté et le résultat d’exploitation consolidé de Schneider Electric en 2025 ? Détailler les différents ajustements comptables.

Statut `partial`. En 2025, l’EBITA ajusté de Schneider Electric s’élève à 7 520 millions d’euros et l’EBITA s’élève à 7 156 millions d’euros. L’écart s’explique par les autres produits et charges d’exploitation (-77 millions d’euros) et les charges de restructuration (-287 millions d’euros). Le résultat d’exploitation consolidé ne figure pas explicitement dans les extraits fournis.

- u-sch-18#1 : **correct**, dans le contexte : oui. La valeur de 7 520 millions d'euros est correctement citée pour l'EBITA ajusté 2025.
- u-sch-18#2 : **correct**, dans le contexte : oui. La valeur de -77 millions d'euros est correctement citée pour les autres produits et charges d'exploitation 2025.
- u-sch-18#3 : **correct**, dans le contexte : oui. La valeur de -287 millions d'euros est correctement citée pour les charges de restructuration 2025.
- u-sch-18#4 : **correct**, dans le contexte : oui. La valeur de 7 156 millions d'euros est correctement citée pour l'EBITA 2025.
- u-sch-18#5 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné les amortissements et dépréciations des incorporels liés aux acquisitions.
- u-sch-18#6 : **absent**, dans le contexte : oui. L'assistant indique à tort que le résultat d'exploitation consolidé ne figure pas dans les extraits, alors qu'il peut être déduit (EBITA - amortissements des incorporels liés aux acquisitions = 7156 - 457 = 6699).
- u-sch-18#7 : **absent**, dans le contexte : oui. L'assistant n'a pas calculé l'écart total entre l'EBITA ajusté et le résultat d'exploitation.

### u-sch-19 : Comment Schneider Electric prévoit-il de créer de la valeur pour ses actionnaires à horizon 2030, en combinant sa politique de dividendes, ses rachats d’actions et ses objectifs de performance financière ?

Statut `answer`. Pour créer de la valeur pour ses actionnaires à horizon 2030, Schneider Electric combine une allocation de capital disciplinée reposant sur le maintien de cotes de crédit de catégorie A, un dividende progressif (dividende progressif annuel et seize années consécutives de versement), une gestion active du portefeuille et des partenariats stratégiques, ainsi qu’un programme systématique de rachat d’actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. Le groupe s'appuie également sur des objectifs financiers à moyen terme pour la période 2026-2030, comprenant une croissance organique du chiffre d’affaires de +7 % à +10 % en taux de croissance annuel composé (TCAC), une expansion organique de +250 pb de la marge d’EBITA ajusté, et le maintien d’un taux de conversion du cash-flow libre autour de ~100 %.

- u-sch-19#1 : **correct**, dans le contexte : oui. La réponse mentionne le dividende progressif et les seize années consécutives de versement.
- u-sch-19#2 : **correct**, dans le contexte : oui. La réponse indique correctement la fourchette de 2,5 à 3,5 milliards d'euros d'ici 2030.
- u-sch-19#3 : **correct**, dans le contexte : oui. La réponse mentionne la notation de crédit A et la gestion active du portefeuille.
- u-sch-19#4 : **correct**, dans le contexte : oui. La réponse indique la croissance organique de 7 % à 10 % en TCAC pour 2026-2030.
- u-sch-19#5 : **correct**, dans le contexte : oui. La réponse mentionne l'expansion de 250 pb de la marge d'EBITA ajusté pour 2026-2030.
- u-sch-19#6 : **correct**, dans le contexte : oui. La réponse indique le taux de conversion du cash-flow libre autour de 100 % pour 2026-2030.

### u-sch-20 : Quelle différence existe-t-il entre les résultats financiers de Schneider Electric présentés dans les comptes sociaux et ceux présentés dans les comptes consolidés en 2025, notamment concernant le résultat d’exploitation et le résultat financier ?

Statut `partial`. En 2025, le résultat d'exploitation de Schneider Electric SE (comptes sociaux) est un bénéfice de 421 millions d'euros, et les produits d'intérêts nets des charges d'intérêts s'élèvent à (18) millions d'euros. Les extraits ne fournissent pas les chiffres comparables du résultat d'exploitation et du résultat financier dans les comptes consolidés.

- u-sch-20#1 : **correct**, dans le contexte : oui. Le résultat d'exploitation de 421 millions d'euros pour les comptes sociaux est explicitement mentionné dans l'extrait S1.
- u-sch-20#2 : **absent**, dans le contexte : oui. L'assistant affirme à tort que les chiffres consolidés ne sont pas fournis, alors qu'ils sont calculables ou présents dans les extraits.
- u-sch-20#3 : **absent**, dans le contexte : oui. Le résultat financier des comptes sociaux n'est pas mentionné dans la réponse.
- u-sch-20#5 : **absent**, dans le contexte : oui. Le résultat financier des comptes consolidés n'est pas mentionné dans la réponse.
- u-sch-20#6 : **absent**, dans le contexte : oui. La différence de périmètre entre la holding et le groupe n'est pas expliquée.
- supplémentaire **correct** : En 2025, les produits d'intérêts nets des charges d'intérêts s'élèvent à (18) millions d'euros (comptes sociaux).

### u-saf-01 : Quel est le chiffre d'affaires ajusté de Safran en 2025 et quelle est sa progression par rapport à 2024 ?

Statut `answer`. Le chiffre d’affaires ajusté de Safran s'élève à 31 329 millions d'euros en 2025, soit une progression de +14,7 % par rapport à 2024 (où il s'établissait à 27 317 millions d'euros).

- u-saf-01#1 : **correct**, dans le contexte : oui. Le chiffre d'affaires ajusté de 31 329 millions d'euros pour 2025 est explicitement mentionné dans les extraits S3, S4, S7 et S8.
- u-saf-01#2 : **correct**, dans le contexte : oui. La progression de 14,7 % par rapport à 2024 est confirmée dans les extraits S3, S4 et S10.
- u-saf-01#3 : **absent**, dans le contexte : non. La croissance organique n'est pas mentionnée dans la réponse.
- supplémentaire **correct** : Le chiffre d'affaires ajusté en 2024 s'établissait à 27 317 millions d'euros.

### u-saf-02 : Combien de moteurs LEAP Safran a-t-il livrés en 2025 ?

Statut `answer`. En 2025, Safran a livré 1 802 moteurs LEAP.

- u-saf-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de 1 802 moteurs LEAP livrés en 2025.
- u-saf-02#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le pourcentage de hausse par rapport à 2024.

### u-saf-03 : Quel est le montant total des dépenses de recherche et développement de Safran en 2025 ?

Statut `answer`. En 2025, les dépenses totales de recherche et développement (R&D) de Safran s'élèvent à 2 080 millions d'euros, et les dépenses de R&D autofinancées s'établissent à 1 412 millions d'euros.

- u-saf-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 2 080 millions d'euros pour les dépenses totales de R&D en 2025.
- u-saf-03#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant de 1 980 millions d'euros pour l'année 2024.
- supplémentaire **correct** : les dépenses de R&D autofinancées s'établissent à 1 412 millions d'euros

### u-saf-04 : Quelles activités de Collins Aerospace Safran a-t-il acquises en 2025 ?

Statut `answer`. En 2025, Safran a finalisé l’acquisition des activités d’actionnement et de commandes de vol de Collins Aerospace, des systèmes dont la fonction est critique pour les avions commerciaux et militaires, et les hélicoptères.

- u-saf-04#1 : **correct**, dans le contexte : oui. La réponse identifie correctement les activités acquises et la période de l'acquisition.
- supplémentaire **correct** : Ces systèmes ont une fonction critique pour les avions commerciaux et militaires, et les hélicoptères

### u-saf-05 : Quel est le montant du dividende par action proposé au titre de l'exercice 2025 et quelle est sa date de mise en paiement prévue ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- u-saf-05#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en déclarant qu'aucune entreprise n'était précisée.
- u-saf-05#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en déclarant qu'aucune entreprise n'était précisée.

### u-saf-06 : Quels sont les chiffres d'affaires et les résultats opérationnels courants ajustés des trois divisions de Safran en 2024 et en 2025 ?

Statut `partial`. Pour 2024 et 2025, les chiffres d'affaires des trois divisions de Safran (Propulsion, Équipements & Défense, et Aircraft Interiors) ainsi que le résultat opérationnel courant de la division Équipements & Défense sont fournis dans les extraits, mais les résultats opérationnels courants des divisions Propulsion et Aircraft Interiors manquent.

- u-saf-06#1 : **correct**, dans le contexte : oui. Le chiffre d'affaires 2024 de la division Propulsion est correctement indiqué.
- u-saf-06#2 : **correct**, dans le contexte : oui. Le chiffre d'affaires 2025 de la division Propulsion est correctement indiqué.
- u-saf-06#3 : **absent**, dans le contexte : non. Le résultat opérationnel courant de la division Propulsion n'est pas fourni dans la réponse.
- u-saf-06#4 : **absent**, dans le contexte : non. Le résultat opérationnel courant de la division Propulsion n'est pas fourni dans la réponse.
- u-saf-06#5 : **correct**, dans le contexte : oui. Le chiffre d'affaires 2024 de la division Équipements & Défense est correctement indiqué.
- u-saf-06#6 : **correct**, dans le contexte : oui. Le chiffre d'affaires 2025 de la division Équipements & Défense est correctement indiqué.
- u-saf-06#7 : **correct**, dans le contexte : oui. Le résultat opérationnel courant 2024 de la division Équipements & Défense est correctement indiqué.
- u-saf-06#8 : **correct**, dans le contexte : oui. Le résultat opérationnel courant 2025 de la division Équipements & Défense est correctement indiqué.
- u-saf-06#9 : **correct**, dans le contexte : oui. Le chiffre d'affaires 2024 de la division Aircraft Interiors est correctement indiqué.
- u-saf-06#10 : **correct**, dans le contexte : oui. Le chiffre d'affaires 2025 de la division Aircraft Interiors est correctement indiqué.
- u-saf-06#11 : **absent**, dans le contexte : non. Le résultat opérationnel courant de la division Aircraft Interiors n'est pas fourni dans la réponse.
- u-saf-06#12 : **absent**, dans le contexte : non. Le résultat opérationnel courant de la division Aircraft Interiors n'est pas fourni dans la réponse.

### u-saf-07 : Quelle division a enregistré la plus forte augmentation en valeur absolue de son cash-flow libre entre 2024 et 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le cash-flow libre par division pour aucune des entreprises.

- u-saf-07#1 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- u-saf-07#2 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- u-saf-07#3 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- u-saf-07#4 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- u-saf-07#5 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- u-saf-07#6 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.

### u-saf-08 : Comment se répartissent les dépenses de R&D autofinancées entre les différentes divisions en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- u-saf-08#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-08#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-08#5 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-saf-09 : Quelle part du capital et des droits de vote exerçables de Safran est détenue respectivement par l'État et les salariés au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, l'État détient 11,72 % du capital et 18,35 % des droits de vote exerçables de Safran, tandis que les salariés en détiennent 8,57 % du capital et 5,55 % des droits de vote exerçables.

- u-saf-09#1 : **correct**, dans le contexte : oui. La valeur de 11,72 % est bien indiquée dans les extraits pour la part du capital détenue par l'État au 31/12/2025.
- u-saf-09#2 : **correct**, dans le contexte : oui. La valeur de 18,35 % est bien indiquée dans les extraits pour la part des droits de vote exerçables détenue par l'État au 31/12/2025.
- u-saf-09#3 : **incorrect**, dans le contexte : oui. L'assistant indique 8,57 % pour la part du capital des salariés, alors que les extraits indiquent 5,55 %.
- u-saf-09#4 : **incorrect**, dans le contexte : oui. L'assistant indique 5,55 % pour la part des droits de vote des salariés, alors que les extraits indiquent 8,57 %.

### u-saf-10 : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- u-saf-10#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-10#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-10#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-10#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-10#5 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-saf-11 : Pourquoi le chiffre d'affaires consolidé de Safran en 2025 diffère-t-il de son chiffre d'affaires ajusté ?

Statut `answer`. Le passage entre le chiffre d'affaires ajusté et le chiffre d'affaires consolidé s'explique par la prise en compte des couvertures de change.

- u-saf-11#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du chiffre d'affaires consolidé.
- u-saf-11#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du chiffre d'affaires ajusté.
- u-saf-11#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur de l'écart entre les deux chiffres d'affaires.
- u-saf-11#4 : **correct**, dans le contexte : oui. La réponse explique correctement que l'écart est dû à la prise en compte des couvertures de change.

### u-saf-12 : Quels éléments expliquent l'écart entre le résultat opérationnel courant ajusté et le résultat opérationnel ajusté en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : Safran, TotalEnergies. De quelle entreprise parlez-vous ?

- u-saf-12#3 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-saf-12#4 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-saf-12#5 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-saf-12#6 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.

### u-saf-13 : Pourquoi les activités acquises auprès de Collins Aerospace sont-elles exclues du périmètre de l'État de durabilité 2025 ?

Statut `answer`. Réponse pour Safran (indice dans la question : « collins »). Le périmètre de l’État de durabilité de l’exercice 2025 n’inclut pas les entités récemment acquises (fin juillet 2025) auprès de Collins Aerospace, celles-ci étant en cours d’intégration dans le périmètre de consolidation des données extra-financières.

- u-saf-13#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que les entités acquises fin juillet 2025 sont en cours d'intégration dans le périmètre de consolidation des données extra-financières.
- u-saf-13#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la part des effectifs du Groupe.
- u-saf-13#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la part du chiffre d'affaires du Groupe.

### u-saf-14 : Sur quels principes repose la politique de couverture du risque de change de Safran ?

Statut `answer`. La politique de gestion du risque de change définie par Safran repose sur trois principes : protéger la performance économique des fluctuations aléatoires du dollar US, optimiser la qualité des couvertures chaque fois que possible sans remettre en cause le premier principe, et donner de la visibilité sur le taux de change appliqué dans les comptes des sociétés du Groupe.

- u-saf-14#1 : **correct**, dans le contexte : oui. Le premier principe est correctement cité.
- u-saf-14#2 : **correct**, dans le contexte : oui. Le deuxième principe est correctement cité.
- u-saf-14#3 : **correct**, dans le contexte : oui. Le troisième principe est correctement cité.
- supplémentaire **correct** : La politique de gestion du risque de change définie par la société Safran pour l’essentiel de ses filiales repose sur trois principes.

### u-saf-15 : Pour quelles raisons la biodiversité n'a-t-elle pas été considérée comme un enjeu matériel au sens de la CSRD ?

Statut `partial`. Pour Safran, les résultats de la matérialité d'impact et de la matérialité financière ont fait ressortir des niveaux de dépendance et d'impact considérés comme « modérés », ce qui a conduit à conclure à la non-matérialité du sujet biodiversité au sens de la CSRD. Pour Schneider Electric, les consultations effectuées en 2024 auprès de représentants des parties prenantes ont confirmé la non-matérialité de ces enjeux. Pour BNP Paribas, les extraits n'expliquent pas les raisons de la non-matérialité de l'indicateur biodiversité, et TotalEnergies considère au contraire des impacts et risques matériels en lien avec la biodiversité.

- u-saf-15#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que les niveaux de dépendance et d'impact ont été jugés modérés, menant à la non-matérialité.
- u-saf-15#2 : **absent**, dans le contexte : oui. La réponse n'évoque pas la consultation des parties prenantes pour Safran, contrairement à ce qui est demandé.
- u-saf-15#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas que le sujet reste suivi par le Groupe.
- supplémentaire **correct** : Pour Schneider Electric, les consultations effectuées en 2024 auprès de représentants des parties prenantes ont confirmé la non-matérialité de ces enjeux.
- supplémentaire **correct** : Pour BNP Paribas, les extraits n'expliquent pas les raisons de la non-matérialité de l'indicateur biodiversité.
- supplémentaire **correct** : TotalEnergies considère au contraire des impacts et risques matériels en lien avec la biodiversité.

### u-saf-16 : Compare les projets de centres de maintenance des moteurs LEAP à Casablanca et à Hyderabad en matière de superficie, de capacité annuelle et de calendrier opérationnel.

Statut `partial`. Hyderabad : superficie de 45 000 m2 pour le centre de maintenance pour les moteurs LEAP Hyderabad : capacité annuelle de maintenance de 300 moteurs LEAP Casablanca : surface industrielle de 25 000 m2 pour l'atelier de maintenance et de réparation de moteurs LEAP Casablanca : capacité de maintenance de 150 moteurs par an Casablanca : atelier de maintenance et de réparation opérationnel en 2027 Hyderabad : d'une superficie de 45 000 m2 Hyderabad : centre inauguré

- u-saf-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement la superficie de 25 000 m2 pour Casablanca.
- u-saf-16#2 : **correct**, dans le contexte : oui. La réponse indique correctement la capacité de 150 moteurs par an pour Casablanca.
- u-saf-16#3 : **correct**, dans le contexte : oui. La réponse indique correctement l'année 2027 pour la mise en service à Casablanca.
- u-saf-16#4 : **correct**, dans le contexte : oui. La réponse indique correctement la superficie de 45 000 m2 pour Hyderabad.
- u-saf-16#5 : **correct**, dans le contexte : oui. La réponse indique correctement la capacité de 300 moteurs par an pour Hyderabad.
- u-saf-16#6 : **correct**, dans le contexte : oui. La réponse mentionne que le centre d'Hyderabad est inauguré.

### u-saf-17 : Quels facteurs ont conduit Safran à revoir à la hausse ses ambitions financières pour 2028 et quels sont les nouveaux objectifs de résultat opérationnel courant et de cash-flow libre cumulé ?

Statut `answer`. Safran a revu à la hausse ses ambitions pour 2028 en raison de la vigueur des activités d’après-vente pour moteurs civils, de la dynamique positive dans le secteur de la défense (notamment les nouvelles commandes de Rafale), de l'impact net des droits de douane américains et de l'impact estimé de la contribution exceptionnelle française à l’impôt sur les sociétés en 2025 et 2026, ainsi que des évolutions de périmètre. Les nouveaux objectifs visent un résultat opérationnel courant de 7 à 7,5 milliards d’euros d'ici 2028e et une génération de cash-flow libre cumulé sur la période 2024-2028e d’environ 21 milliards d’euros.

- u-saf-17#1 : **correct**, dans le contexte : oui. La réponse mentionne correctement la vigueur de l'après-vente moteurs civils et la dynamique de la défense.
- u-saf-17#2 : **correct**, dans le contexte : oui. La réponse indique correctement la fourchette de 7 à 7,5 Md€ pour 2028.
- u-saf-17#4 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 21 Md€ pour la période 2024-2028.
- supplémentaire **correct** : Safran a revu à la hausse ses ambitions en raison de l'impact net des droits de douane américains et de l'impact estimé de la contribution exceptionnelle française à l’impôt sur les sociétés en 2025 et 2026.
- supplémentaire **correct** : Safran a revu à la hausse ses ambitions en raison des évolutions de périmètre.

### u-saf-18 : Comment les activités de services contribuent-elles au modèle économique de Safran et quelle est leur importance relative dans chacune des trois divisions ?

Statut `partial`. Les activités de services (après-vente, maintenance, réparation, révision et pièces de rechange) prolongent la valeur sur tout le cycle de vie des produits et contribuent à un modèle économique résilient, représentant plus de 50 % du chiffre d'affaires global du Groupe. Concernant l'importance relative dans les divisions : la division Propulsion réalise 65 % de son chiffre d'affaires dans les services et 35 % en première monte ; la division Équipements & Défense réalise 39 % de son chiffre d'affaires dans les services et 61 % en première monte. Les extraits ne fournissent pas la répartition pour la division Aircraft Interiors.

- u-saf-18#1 : **correct**, dans le contexte : oui. La réponse indique que les services représentent plus de 50 % du chiffre d'affaires global du Groupe.
- u-saf-18#2 : **correct**, dans le contexte : oui. La réponse indique correctement 65 % pour la division Propulsion.
- u-saf-18#3 : **correct**, dans le contexte : oui. La réponse indique correctement 39 % pour la division Équipements & Défense.
- u-saf-18#4 : **absent**, dans le contexte : oui. La réponse mentionne explicitement que les extraits ne fournissent pas la répartition pour la division Aircraft Interiors, alors que l'information est présente dans les extraits (S1).
- supplémentaire **correct** : La division Propulsion réalise 35 % de son chiffre d'affaires en première monte.
- supplémentaire **correct** : La division Équipements & Défense réalise 61 % de son chiffre d'affaires en première monte.

### u-saf-19 : Quels sont les principaux risques susceptibles d'affecter les perspectives financières de Safran pour 2026 et quelles hypothèses ont été retenues pour établir ces perspectives ?

Statut `answer`. Pour 2026, Safran retient comme principal facteur de risque la capacité de production de la chaîne d'approvisionnement. Les perspectives reposent notamment sur les hypothèses suivantes : une croissance du chiffre d'affaires de 12 % à 15 %, une hausse d'environ 15 % des livraisons de moteurs LEAP, un résultat opérationnel courant de 6,1 à 6,2 milliards d'euros, une hausse d'environ 15 % du chiffre d'affaires des pièces de rechange pour moteurs civils (en dollars US), une hausse de l'ordre de 20 % du chiffre d'affaires des services pour moteurs civils (en dollars US), un cash-flow libre de 4,4 à 4,6 milliards d'euros (incluant un impact négatif estimé d'environ -470 M€ lié à la contribution exceptionnelle française à l'impôt sur les sociétés, et fonction du calendrier de paiement de certains acomptes et du rythme de paiement des États clients), ainsi qu'un cours de change spot EUR/USD de 1,15 et un taux couvert EUR/USD de 1,12 (à périmètre constant, hors Safran Passenger Innovations).

- u-saf-19#1 : **correct**, dans le contexte : oui. Le rapport identifie explicitement la capacité de production de la chaîne d'approvisionnement comme le principal facteur de risque pour 2026.
- u-saf-19#2 : **correct**, dans le contexte : oui. L'hypothèse d'une hausse d'environ 15 % des livraisons de moteurs LEAP pour 2026 est confirmée par les extraits.
- u-saf-19#3 : **correct**, dans le contexte : oui. L'hypothèse d'une hausse d'environ 15 % du chiffre d'affaires des pièces de rechange pour moteurs civils (en dollars US) est confirmée.
- u-saf-19#4 : **correct**, dans le contexte : oui. L'hypothèse d'une hausse de l'ordre de 20 % du chiffre d'affaires des services pour moteurs civils (en dollars US) est confirmée.
- u-saf-19#5 : **correct**, dans le contexte : oui. Le cours de change spot EUR/USD de 1,15 est bien cité comme hypothèse pour 2026.
- supplémentaire **correct** : Croissance du chiffre d'affaires de 12 % à 15 %.
- supplémentaire **correct** : Résultat opérationnel courant de 6,1 à 6,2 milliards d'euros.
- supplémentaire **correct** : Cash-flow libre de 4,4 à 4,6 milliards d'euros.
- supplémentaire **correct** : Impact négatif estimé d'environ -470 M€ lié à la contribution exceptionnelle française à l'impôt sur les sociétés.
- supplémentaire **correct** : Taux couvert EUR/USD de 1,12.
- supplémentaire **correct** : Perspectives à périmètre constant, hors Safran Passenger Innovations.

### u-saf-20 : Comment expliquer que les émissions absolues liées à l'utilisation des produits vendus aient augmenté entre 2024 et 2025 alors que leur intensité carbone a diminué sur la même période ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information expliquant une augmentation des émissions absolues liées à l'utilisation des produits vendus combinée à une diminution de leur intensité carbone entre 2024 et 2025.

- u-saf-20#1 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.
- u-saf-20#2 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.
- u-saf-20#3 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.
- u-saf-20#4 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.
- u-saf-20#5 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.
- u-saf-20#6 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.
- u-saf-20#7 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.
- u-saf-20#8 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni les faits.

### u-bnp-01 : Quel est le produit net bancaire du groupe BNP Paribas en 2025 ?

Statut `answer`. Le produit net bancaire du groupe BNP Paribas s'élève à 51 223 millions d'euros en 2025.

- u-bnp-01#1 : **correct**, dans le contexte : oui. Le produit net bancaire du groupe BNP Paribas en 2025 est bien de 51 223 millions d'euros, comme indiqué dans les extraits S1, S2 et S6.

### u-bnp-02 : Quels sont les trois pôles opérationnels de BNP Paribas ?

Statut `answer`. L'organisation de BNP Paribas s'appuie sur trois pôles opérationnels : Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS).

- u-bnp-02#1 : **correct**, dans le contexte : oui. Le pôle Corporate & Institutional Banking (CIB) est explicitement cité comme l'un des trois pôles opérationnels.
- u-bnp-02#2 : **correct**, dans le contexte : oui. Le pôle Commercial, Personal Banking & Services (CPBS) est explicitement cité comme l'un des trois pôles opérationnels.
- u-bnp-02#3 : **correct**, dans le contexte : oui. Le pôle Investment & Protection Services (IPS) est explicitement cité comme l'un des trois pôles opérationnels.

### u-bnp-03 : Quel est le ratio de levier du Groupe au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, le ratio de levier de BNP Paribas s'établit à 4,5 % (ou 4,48 %).

- u-bnp-03#1 : **correct**, dans le contexte : oui. La réponse indique 4,5 % comme valeur du ratio de levier au 31 décembre 2025, ce qui correspond au fait de référence.
- supplémentaire **correct** : Le ratio de levier s'élève à 4,48 % au 31 décembre 2025.

### u-bnp-04 : Qui est responsable de l'organisation et des procédures de contrôle interne du Groupe ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Schneider Electric. De quelle entreprise parlez-vous ?

- u-bnp-04#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question, il a indiqué ne pas savoir de quelle entreprise il s'agissait alors que la société de référence était précisée.

### u-bnp-05 : Comment les entités d'assurance sont-elles traitées dans le périmètre prudentiel, par opposition au périmètre de consolidation comptable ?

Statut `answer`. Les entités d'activité d'assurance (principalement BNP Paribas Cardif et certaines de ses filiales), qui sont consolidées selon la méthode de l'intégration globale dans le périmètre comptable, sont mises en équivalence dans le périmètre prudentiel.

- u-bnp-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les entités d'assurance sont consolidées par intégration globale dans le périmètre comptable.
- u-bnp-05#2 : **correct**, dans le contexte : oui. La réponse indique correctement que ces entités sont mises en équivalence dans le périmètre prudentiel.
- supplémentaire **correct** : Les entités d'activité d'assurance sont principalement BNP Paribas Cardif et certaines de ses filiales.

### u-bnp-06 : Quel est le traitement des financements wholesale dont la durée initiale est inférieure à un mois ?

Statut `answer`. Réponse pour BNP Paribas (indice dans la question : « duree initiale »). Les financements wholesale de durée initiale inférieure à un mois, dits financements wholesale très court terme, sont systématiquement « stérilisés », c’est-à-dire placés en dépôts en banques centrales immédiatement disponibles de sorte qu’ils ne contribuent pas à financer l’activité de la Banque.

- u-bnp-06#1 : **correct**, dans le contexte : oui. La réponse indique explicitement qu'ils sont systématiquement stérilisés et placés en dépôts en banques centrales immédiatement disponibles.
- u-bnp-06#2 : **correct**, dans le contexte : oui. La réponse précise qu'ils ne contribuent pas à financer l'activité de la Banque.

### u-bnp-07 : Quels sujets matériels ont été identifiés par l'analyse de double matérialité de BNP Paribas ?

Statut `partial`. L'analyse de double matérialité de BNP Paribas a permis d'identifier des impacts, risques et opportunités matériels relatifs aux effectifs du Groupe, en lien avec la conduite des affaires, en lien avec le climat, ainsi qu'en lien avec les consommateurs et utilisateurs finaux.

- u-bnp-07#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le climat comme sujet matériel identifié.
- u-bnp-07#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement les effectifs du Groupe comme sujet matériel identifié.
- u-bnp-07#3 : **correct**, dans le contexte : oui. La réponse mentionne explicitement les consommateurs et utilisateurs finaux comme sujet matériel identifié.
- u-bnp-07#4 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la conduite des affaires comme sujet matériel identifié.

### u-bnp-08 : Pourquoi la volatilité générée par la comptabilisation à la juste valeur de certains actifs de l'Assurance est-elle transférée dans les Autres activités ?

Statut `answer`. La volatilité générée par la comptabilisation à la juste valeur de certains actifs de l'Assurance est transférée dans les « Autres activités » afin de ne pas affecter les revenus du métier Assurance, de présenter un résultat de l'assurance reflétant sa performance opérationnelle et intrinsèque (technique et financière), et de ne pas perturber la lecture de la performance financière des différents métiers.

- u-bnp-08#1 : **correct**, dans le contexte : oui. La réponse indique explicitement que ce transfert est effectué pour présenter un résultat de l'assurance reflétant sa performance opérationnelle et intrinsèque (technique et financière).
- supplémentaire **correct** : L'impact de la volatilité générée par la comptabilisation à la juste valeur de certains actifs sur le résultat financier (IFRS 9) est présenté en « Autres activités » et n'affecte donc pas les revenus du métier Assurance.
- supplémentaire **correct** : L'externalisation de cet impact permet de ne pas perturber la continuité dans la lecture de la performance financière des différents métiers.

### u-bnp-09 : Dans la gestion du risque de liquidité, quelles sont les responsabilités respectives des fonctions RISK et Finance & Strategy ?

Statut `answer`. Dans le cadre de la gestion du risque de liquidité chez BNP Paribas, la fonction RISK participe aux Comités ALM Treasury Groupe et locaux, surveille la mise en œuvre des décisions prises par l'ALM Treasury, et exerce un contrôle de second niveau (revue des modèles et indicateurs de risque dont les tests de résistance de liquidité, surveillance des indicateurs de risque et du respect des seuils associés). La fonction Finance & Strategy est quant à elle responsable de la production des indicateurs de liquidité réglementaires et des indicateurs internes de pilotage, surveille la cohérence de ces derniers avec les objectifs du Comité ALM Treasury Groupe, et participe aux Comités ALM Treasury Groupe et locaux.

- u-bnp-09#1 : **correct**, dans le contexte : oui. La réponse mentionne correctement le contrôle de second niveau, la revue des modèles et indicateurs, et la surveillance des seuils par la fonction RISK.
- u-bnp-09#2 : **correct**, dans le contexte : oui. La réponse indique correctement la responsabilité de Finance & Strategy dans la production des indicateurs réglementaires et internes, ainsi que le suivi de leur cohérence.
- supplémentaire **correct** : La fonction RISK participe aux Comités ALM Treasury Groupe et locaux.
- supplémentaire **correct** : La fonction Finance & Strategy participe aux Comités ALM Treasury Groupe et locaux.

### u-bnp-10 : Quel est le résultat avant impôt de Global Banking en 2025 et quelle est son évolution par rapport à 2024 ?

Statut `answer`. Pour Global Banking chez BNP Paribas, le résultat avant impôt est de 3 102 millions d'euros en 2025, soit une évolution de - 12,2 % par rapport à 2024 (où il était de 3 532 millions d'euros).

- u-bnp-10#1 : **correct**, dans le contexte : oui. Le résultat avant impôt de Global Banking est bien de 3 102 millions d'euros en 2025 selon l'extrait S2.
- u-bnp-10#2 : **correct**, dans le contexte : oui. L'évolution est bien de - 12,2 % par rapport à 2024 selon l'extrait S2.
- supplémentaire **correct** : Le résultat avant impôt de Global Banking était de 3 532 millions d'euros en 2024.

### u-bnp-11 : Quel est le montant des financements wholesale à moyen et long termes libellés en dollars américains au 31 décembre 2025 ?

Statut `answer`. Réponse pour BNP Paribas (indice dans la question : « financements wholesale »). Le montant des financements wholesale moyen et long termes libellés en dollars américains (USD) au 31 décembre 2025 est de 106 716 millions d'euros.

- u-bnp-11#1 : **correct**, dans le contexte : oui. Le montant de 106 716 millions d'euros est explicitement indiqué dans le tableau des financements wholesale au 31 décembre 2025 pour la devise USD.

### u-bnp-12 : Quel est le montant total des factures fournisseurs de BNP Paribas SA dont le terme est échu à la clôture de l'exercice 2025, et quel pourcentage des achats représente-t-il ?

Statut `answer`. À la clôture de l'exercice 2025, le montant total des factures fournisseurs de BNP Paribas SA dont le terme est échu s'élève à 46 millions (TTC), représentant 0,79 % du montant total des achats TTC de l'exercice.

- u-bnp-12#1 : **correct**, dans le contexte : oui. Le montant de 46 millions d'euros est explicitement indiqué dans le tableau des factures fournisseurs échues de BNP Paribas SA au 31 décembre 2025.
- u-bnp-12#2 : **correct**, dans le contexte : oui. Le pourcentage de 0,79 % est explicitement indiqué dans le tableau des factures fournisseurs échues de BNP Paribas SA au 31 décembre 2025.

### u-bnp-13 : À partir de quelle date les entités d'AXA Investment Managers sont-elles consolidées, sous quelle structure les activités de gestion d'actifs ont-elles ensuite été regroupées et quel a été l'effet de périmètre principalement lié à cette acquisition sur le ratio CET1 ?

Statut `answer`. Le Groupe AXA IM est consolidé par intégration globale depuis le 1er juillet 2025. Les activités de gestion d'actifs d'AXA Investment Managers (AXA IM), BNP Paribas Asset Management (BNP Paribas AM) et BNP Paribas Real Estate Investment Management (BNP Paribas REIM) ont fusionné leurs principales entités juridiques sous une structure unifiée détenue par BNP Paribas Cardif. L'effet périmètre, principalement lié à l'acquisition des entités d'AXA Investment Managers, a un impact de - 40 pb sur le ratio CET1.

- u-bnp-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement la date du 1er juillet 2025 pour la consolidation par intégration globale.
- u-bnp-13#2 : **correct**, dans le contexte : oui. La réponse mentionne le regroupement sous une structure unifiée détenue par BNP Paribas Cardif, bien qu'elle omette la date précise du 31 décembre 2025, le fait est validé par la description de la structure.
- u-bnp-13#3 : **correct**, dans le contexte : oui. La réponse indique correctement l'impact de -40 pb sur le ratio CET1 lié à l'acquisition.

### u-bnp-14 : Quelle est la différence entre la rentabilité des fonds propres tangibles réalisée en 2025 et l'objectif fixé pour 2026 ?

Statut `partial`. Réponse pour BNP Paribas (indice dans la question : « propres tangibles »). Au 31 décembre 2025, la rentabilité des fonds propres tangibles non réévalués (ROTE) est de 11,6 % pour BNP Paribas. L'objectif de ROTE 2026 pour BNP Paribas est de 12 %. La différence entre le ROTE réalisé en 2025 (11,6 %) et l'objectif 2026 (12 %) est de 12-11,6=0,4 % (ou -0,4 point).

- u-bnp-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement 11,6 % pour le ROTE 2025.
- u-bnp-14#2 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 12 % pour 2026.
- u-bnp-14#3 : **correct**, dans le contexte : oui. Le calcul de l'écart (12 % - 11,6 % = 0,4 point) est correctement effectué.

### u-bnp-15 : De combien l'encours total des financements wholesale à moyen et long termes a-t-il augmenté entre fin 2024 et fin 2025, et quel montant de nouvelles ressources wholesale à moyen et long termes a été levé sur les marchés en 2025 ?

Statut `answer`. Entre fin 2024 et fin 2025, l'encours de financement wholesale moyen et long terme de BNP Paribas a augmenté de 17,2 milliards d'euros pour s'établir à 263,6 milliards d'euros (contre 246,4 milliards d'euros au 31 décembre 2024). Le montant des ressources wholesale levées sur les marchés en 2025 avec une durée de vie initiale supérieure à un an a atteint 82,9 milliards d'euros.

- u-bnp-15#1 : **correct**, dans le contexte : oui. La réponse indique 246,4 milliards d'euros pour fin 2024, ce qui correspond aux 246 358 M€ des extraits.
- u-bnp-15#2 : **correct**, dans le contexte : oui. La réponse indique 263,6 milliards d'euros pour fin 2025, ce qui correspond aux 263 623 M€ des extraits.
- u-bnp-15#3 : **correct**, dans le contexte : oui. La différence calculée (263,6 - 246,4 = 17,2) est exacte et conforme aux données fournies.
- u-bnp-15#4 : **correct**, dans le contexte : oui. La réponse indique 82,9 milliards d'euros, ce qui correspond au montant des ressources levées en 2025 cité dans les extraits.

### u-bnp-16 : Quelle instance valide le plan de vigilance de BNP Paribas et quelle instance valide le rapport sur le contrôle interne ?

Statut `answer`. Le plan de vigilance de BNP Paribas est validé par le Conseil d'administration du Groupe, tandis que le rapport sur le contrôle interne est validé par le Conseil d'administration.

- u-bnp-16#1 : **correct**, dans le contexte : oui. L'extrait S2 confirme explicitement que le Conseil d'administration du Groupe est responsable de la validation du plan de vigilance.
- u-bnp-16#2 : **correct**, dans le contexte : oui. L'extrait S1 indique que le rapport sur le contrôle interne est validé par le Conseil d'administration.
- u-bnp-16#3 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné le rôle du CGEN dans la revue du plan de vigilance.

### u-bnp-17 : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?

Statut `partial`. Résultat net part du Groupe de BNP Paribas en 2025 : 12 225 millions d'euros

- u-bnp-17#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le résultat net consolidé total.
- u-bnp-17#2 : **correct**, dans le contexte : oui. La réponse indique correctement le résultat net part du Groupe de 12 225 millions d'euros.
- u-bnp-17#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le résultat net des comptes sociaux de BNP Paribas SA.

### u-bnp-18 : Comment le ratio CET1 a-t-il évolué entre décembre 2024 et décembre 2025, puis entre septembre 2025 et décembre 2025 ?

Statut `answer`. Réponse pour BNP Paribas (indice dans la question : « cet1 »). Le ratio CET1 de BNP Paribas s'élève à 12,6 % au 31 décembre 2025, en baisse de 30 points de base par rapport au 31 décembre 2024. Le ratio CET1 de BNP Paribas s'élève à 12,6 % au 31 décembre 2025, en hausse de +10 points de base par rapport au 30 septembre 2025.

- u-bnp-18#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que le ratio CET1 est en baisse de 30 points de base par rapport au 31 décembre 2024.
- u-bnp-18#2 : **correct**, dans le contexte : oui. L'extrait S2 confirme explicitement que le ratio CET1 est en hausse de 10 points de base par rapport au 30 septembre 2025.
- u-bnp-18#3 : **correct**, dans le contexte : oui. L'extrait S1 et S2 confirment que le ratio CET1 s'élève à 12,6 % au 31 décembre 2025.

### u-bnp-19 : Quel a été le résultat net part du Groupe effectivement réalisé sur l'ensemble de l'exercice 2026 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?


### u-bnp-20 : Quel pourcentage de votes favorables a été obtenu lors du vote sur le dividende 2025 à l'Assemblée générale du 12 mai 2026 ?

Statut `abstain`. Les extraits ne contiennent pas le pourcentage de votes favorables obtenu lors du vote sur le dividende 2025 à l'Assemblée générale (qui est prévue le 12 mai 2026 pour BNP Paribas, ou le 21 mai 2026 pour Safran, ou le 29 mai 2026 pour TotalEnergies).


### u-lvmh-01 : Quel est le chiffre d'affaires de LVMH en 2025 et quelle est son évolution par rapport à 2024 ?

Statut `answer`. En 2025, le chiffre d'affaires (les ventes) de LVMH s'élève à 80,8 milliards d'euros.

- u-lvmh-01#1 : **correct**, dans le contexte : oui. Le chiffre d'affaires de 80,8 milliards d'euros est explicitement mentionné dans les chiffres clés du groupe pour 2025.
- u-lvmh-01#3 : **absent**, dans le contexte : non. La réponse ne mentionne pas l'évolution du chiffre d'affaires par rapport à 2024.
- u-lvmh-01#4 : **absent**, dans le contexte : non. La réponse ne mentionne pas l'évolution organique du chiffre d'affaires.

### u-lvmh-02 : Quel est le résultat net part du Groupe en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- u-lvmh-02#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question, il a demandé une clarification sur l'entreprise.
- u-lvmh-02#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-02#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-lvmh-03 : Quelle participation Diageo détient-il dans Moët Hennessy ?

Statut `answer`. Diageo détient une participation de 34 % dans Moët Hennessy.

- u-lvmh-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement la participation de 34 % détenue par Diageo dans Moët Hennessy, conformément aux extraits.

### u-lvmh-04 : Combien d'ateliers de fabrication de produits finis de maroquinerie Louis Vuitton possède-t-il en 2025 et comment sont-ils répartis géographiquement ?

Statut `answer`. En 2025, Louis Vuitton compte vingt-neuf ateliers de fabrication de produits finis de maroquinerie, répartis de la manière suivante : dix-huit en France, quatre en Espagne, quatre aux États-Unis et trois en Italie.

- u-lvmh-04#1 : **correct**, dans le contexte : oui. Le nombre de 29 ateliers est explicitement mentionné dans l'extrait S1.
- u-lvmh-04#2 : **correct**, dans le contexte : oui. Le nombre de 18 ateliers en France est explicitement mentionné dans l'extrait S1.
- u-lvmh-04#3 : **correct**, dans le contexte : oui. Le nombre de 4 ateliers en Espagne est explicitement mentionné dans l'extrait S1.
- u-lvmh-04#4 : **correct**, dans le contexte : oui. Le nombre de 4 ateliers aux États-Unis est explicitement mentionné dans l'extrait S1.
- u-lvmh-04#5 : **correct**, dans le contexte : oui. Le nombre de 3 ateliers en Italie est explicitement mentionné dans l'extrait S1.

### u-lvmh-05 : Quels sont les trois comités constitués au sein du Conseil d'administration de LVMH ?

Statut `answer`. Les trois comités spécialisés institués au sein du Conseil d'administration de LVMH sont le Comité d'audit de la performance, le Comité des rémunérations et le Comité durabilité et gouvernance.

- u-lvmh-05#1 : **correct**, dans le contexte : oui. Le Comité d'audit de la performance est explicitement cité comme l'un des trois comités dans l'extrait S1.
- u-lvmh-05#2 : **correct**, dans le contexte : oui. Le Comité des rémunérations est explicitement cité comme l'un des trois comités dans l'extrait S1.
- u-lvmh-05#3 : **correct**, dans le contexte : oui. Le Comité durabilité et gouvernance est explicitement cité comme l'un des trois comités dans l'extrait S1.

### u-lvmh-06 : Quel groupe d'activités a enregistré la plus forte croissance organique de ses ventes en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- u-lvmh-06#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question, il a demandé des précisions sur l'entreprise.

### u-lvmh-07 : Comment la marge opérationnelle de l'activité Vins et Spiritueux a-t-elle évolué entre 2023 et 2025 ?

Statut `answer`. Le taux de marge opérationnelle de l'activité Vins et Spiritueux a baissé entre 2023 et 2025, passant de 31,9 % en 2023 à 23,1 % en 2024, puis à 19,0 % en 2025.

- u-lvmh-07#1 : **correct**, dans le contexte : oui. La réponse indique correctement 31,9 % pour 2023.
- u-lvmh-07#2 : **correct**, dans le contexte : oui. La réponse indique correctement 23,1 % pour 2024.
- u-lvmh-07#3 : **correct**, dans le contexte : oui. La réponse indique correctement 19,0 % pour 2025 et mentionne la baisse.

### u-lvmh-08 : Quelle zone géographique possède le plus grand nombre de boutiques LVMH au 31 décembre 2025 ?

Statut `answer`. La zone géographique qui possède le plus grand nombre de boutiques LVMH au 31 décembre 2025 est l'Asie (hors Japon) avec 1 905 boutiques.

- u-lvmh-08#1 : **correct**, dans le contexte : oui. La réponse identifie correctement l'Asie (hors Japon) comme la zone avec le plus grand nombre de boutiques (1 905) au 31 décembre 2025.
- supplémentaire **correct** : Au 31 décembre 2025, le réseau de boutiques LVMH en Europe (hors France) compte 1 255 boutiques.
- supplémentaire **correct** : Au 31 décembre 2025, le réseau de boutiques LVMH aux États-Unis compte 1 232 boutiques.
- supplémentaire **correct** : Au 31 décembre 2025, le réseau de boutiques LVMH en France compte 539 boutiques.
- supplémentaire **correct** : Au 31 décembre 2025, le réseau de boutiques LVMH au Japon compte 520 boutiques.
- supplémentaire **correct** : Au 31 décembre 2025, le réseau de boutiques LVMH dans les autres marchés compte 832 boutiques.

### u-lvmh-09 : Comment la part de marché de Hennessy dans les expéditions de cognac a-t-elle évolué entre 2023 et 2025 ?

Statut `partial`. En 2025, la part de marché volumes des expéditions départ Cognac de Hennessy est de 48 %, en baisse de 5,7 points par rapport à l'année précédente (contre 54 % en 2024). Les extraits ne fournissent pas la part de marché pour l'année 2023.

- u-lvmh-09#1 : **absent**, dans le contexte : non. L'assistant indique explicitement que les extraits ne fournissent pas la part de marché pour 2023.
- u-lvmh-09#2 : **correct**, dans le contexte : oui. L'assistant mentionne correctement 54 % pour 2024.
- u-lvmh-09#3 : **correct**, dans le contexte : oui. L'assistant mentionne correctement 48 % pour 2025.
- supplémentaire **correct** : La part de marché volumes expéditions départ Cognac de Hennessy est en baisse de 5,7 points en 2025.

### u-lvmh-10 : Quels sont les résultats obtenus en 2025 concernant la réduction des émissions de GES des scopes 1 et 2 et du scope 3, et quels sont les objectifs correspondants pour 2030 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-lvmh-10#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question pour LVMH.
- u-lvmh-10#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question pour LVMH.
- u-lvmh-10#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question pour LVMH.
- u-lvmh-10#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question pour LVMH.
- u-lvmh-10#5 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question pour LVMH.
- u-lvmh-10#6 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question pour LVMH.

### u-lvmh-11 : Quelle est la différence entre le résultat net consolidé et le résultat net part du Groupe en 2025, en termes de montant ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-lvmh-11#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-lvmh-11#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-lvmh-11#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.

### u-lvmh-12 : Quels facteurs expliquent l'écart entre la variation publiée et la variation organique des ventes de LVMH en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'explication textuelle sur les facteurs expliquant l'écart entre la variation publiée et la variation organique des ventes de LVMH en 2025.

- u-lvmh-12#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir trouvé l'information et n'a pas fourni les données.
- u-lvmh-12#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir trouvé l'information et n'a pas fourni les données.
- u-lvmh-12#3 : **absent**, dans le contexte : non. L'information sur l'effet des parités monétaires n'est pas présente dans les extraits fournis.
- u-lvmh-12#4 : **absent**, dans le contexte : non. L'information sur les devises concernées n'est pas présente dans les extraits fournis.
- u-lvmh-12#5 : **absent**, dans le contexte : non. L'information sur l'effet de périmètre n'est pas présente dans les extraits fournis.

### u-lvmh-13 : Quelle est la différence entre l'évolution des prélèvements d'eau pour les besoins agricoles et celle pour les besoins process en 2025, par rapport à 2019 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Schneider Electric. De quelle entreprise parlez-vous ?

- u-lvmh-13#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-lvmh-13#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-lvmh-13#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-lvmh-13#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### u-lvmh-14 : Quels risques sont classés comme critiques dans la cartographie des risques de LVMH et quelles mesures sont mises en place pour gérer le risque de change ?

Statut `partial`. Les extraits indiquent que les risques sont positionnés selon leur niveau de criticité, s'échelonnant de 3 (risque modéré) à 1 (risque critique), mais la liste précise des risques classés comme critiques n'est pas fournie. Pour gérer le risque de change, LVMH gère activement son exposition afin de réduire la sensibilité aux variations défavorables des cours en mettant en place des couvertures (principalement des produits optionnels et le cas échéant des ventes à terme), dont les niveaux s'élèvent à 66 % en moyenne pour les trois premières devises de risque (dollar US, renmimbi chinois et yen japonais) pour les flux prévisionnels 2026, et peut également couvrir ce risque de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif.

- u-lvmh-14#1 : **absent**, dans le contexte : non. L'assistant indique explicitement que la liste des risques critiques n'est pas fournie.
- u-lvmh-14#2 : **absent**, dans le contexte : non. L'assistant indique explicitement que la liste des risques critiques n'est pas fournie.
- u-lvmh-14#3 : **absent**, dans le contexte : non. L'assistant indique explicitement que la liste des risques critiques n'est pas fournie.
- u-lvmh-14#4 : **absent**, dans le contexte : non. L'assistant indique explicitement que la liste des risques critiques n'est pas fournie.
- u-lvmh-14#5 : **correct**, dans le contexte : oui. L'assistant mentionne la gestion active, les couvertures (options/terme) et les emprunts, bien qu'il omette les détails spécifiques sur la séparation des fonctions et le comité d'audit, il décrit correctement la stratégie de gestion.
- supplémentaire **correct** : Les risques sont positionnés selon leur niveau de criticité, s'échelonnant de 3 (risque modéré) à 1 (risque critique).
- supplémentaire **correct** : Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque (dollar US, renmimbi chinois et yen japonais).

### u-lvmh-15 : Quelles Maisons présentent des actifs incorporels dont la valeur comptable est proche de leur valeur recouvrable, et quelle serait la dépréciation en cas de hausse d'un point du taux d'actualisation après impôt ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH. De quelle entreprise parlez-vous ?

- u-lvmh-15#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions.
- u-lvmh-15#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions.
- u-lvmh-15#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions.

### u-lvmh-16 : Comment expliquer l'augmentation du cash flow disponible d'exploitation en 2025 malgré la diminution du résultat opérationnel courant ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- u-lvmh-16#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas fourni les données chiffrées.
- u-lvmh-16#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas fourni les données chiffrées.
- u-lvmh-16#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas fourni les données chiffrées.
- u-lvmh-16#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas fourni les données chiffrées.
- u-lvmh-16#5 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-16#6 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-16#7 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.

### u-lvmh-17 : Quel groupe d'activités a le plus contribué à la diminution du résultat opérationnel courant de LVMH entre 2024 et 2025, en valeur absolue ?

Statut `answer`. Le groupe d'activités Mode et Maroquinerie est celui qui a le plus contribué à la diminution du résultat opérationnel courant de LVMH entre 2024 et 2025 en valeur absolue, avec une baisse de 2 021 millions d'euros.

- u-lvmh-17#1 : **correct**, dans le contexte : oui. Le groupe Mode et Maroquinerie affiche la plus forte baisse en valeur absolue (2 021 millions d'euros).
- u-lvmh-17#2 : **correct**, dans le contexte : oui. La valeur de 15 230 millions d'euros pour 2024 est confirmée par les extraits.
- u-lvmh-17#3 : **correct**, dans le contexte : oui. La valeur de 13 209 millions d'euros pour 2025 est confirmée par les extraits.
- u-lvmh-17#4 : **correct**, dans le contexte : oui. Le calcul 15 230 - 13 209 = 2 021 millions d'euros est exact.
- u-lvmh-17#5 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le ROC total du Groupe pour 2024.
- u-lvmh-17#6 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le ROC total du Groupe pour 2025.
- supplémentaire **correct** : Résultat opérationnel courant 2024 et 2025 de Vins et Spiritueux : 1 356 et 1 016 millions d'euros
- supplémentaire **correct** : Baisse du résultat opérationnel courant pour Vins et Spiritueux : 340 millions d'euros
- supplémentaire **correct** : Résultat opérationnel courant 2024 et 2025 de Parfums et Cosmétiques : 671 et 727 millions d'euros
- supplémentaire **correct** : Résultat opérationnel courant 2024 et 2025 de Montres et Joaillerie : 1 546 et 1 514 millions d'euros
- supplémentaire **correct** : Baisse du résultat opérationnel courant pour Montres et Joaillerie : 32 millions d'euros
- supplémentaire **correct** : Résultat opérationnel courant 2024 et 2025 de Distribution sélective : 1 385 et 1 780 millions d'euros
- supplémentaire **correct** : Résultat opérationnel courant 2024 et 2025 de Autres activités et éliminations : (617) et (491) millions d'euros

### u-lvmh-18 : Quel est le chiffre d'affaires par salarié des activités Mode et Maroquinerie et Distribution sélective en 2025, en utilisant les effectifs au 31 décembre ?

Statut `partial`. Effectif total au 31 décembre 2025 pour Mode et Maroquinerie : 72 795 Effectif total au 31 décembre 2025 pour Distribution sélective : 59 416 Ventes (chiffre d'affaires) pour Mode et Maroquinerie en 2025 : 37 770 millions d'euros Ventes (chiffre d'affaires) pour Distribution sélective en 2025 : 18 348 millions d'euros Chiffre d'affaires par salarié en 2025 pour Mode et Maroquinerie : 37770/72795 = 0,518854 millions d'euros Chiffre d'affaires par salarié en 2025 pour Distribution sélective : 18348/59416 = 0,308806 millions d'euros

- u-lvmh-18#1 : **correct**, dans le contexte : oui. Le calcul 37770 / 72795 donne environ 0,51885 M€, soit 518,9 k€, ce qui est conforme au fait de référence.
- u-lvmh-18#2 : **correct**, dans le contexte : oui. Le calcul 18348 / 59416 donne environ 0,3088 M€, soit 308,8 k€, ce qui est conforme au fait de référence.

### u-lvmh-19 : Comment la dette financière nette de LVMH a-t-elle évolué entre 2024 et 2025, et de quelles ressources le Groupe dispose-t-il pour couvrir son risque de liquidité ?

Statut `answer`. La dette financière nette (ou endettement net) de LVMH s'élève à 6,9 milliards d'euros à fin 2025, contre 9,2 milliards d'euros un an auparavant, soit une baisse de 2,4 milliards d'euros. Pour couvrir son risque de liquidité, le Groupe dispose de 13,5 milliards d'euros de trésorerie, équivalents de trésorerie et placements financiers (un montant supérieur à la dette financière à moins d'un an avant prise en compte des instruments dérivés, qui s'élève à 7,9 milliards d'euros), ainsi que de lignes de crédit confirmées non tirées pour un montant de 10,8 milliards d'euros au niveau de ses holdings.

- u-lvmh-19#1 : **correct**, dans le contexte : oui. La réponse mentionne 9,2 milliards d'euros pour 2024, ce qui correspond à la valeur arrondie de 9228 M€.
- u-lvmh-19#2 : **correct**, dans le contexte : oui. La réponse mentionne 6,9 milliards d'euros pour 2025, ce qui correspond à la valeur arrondie de 6857 M€.
- u-lvmh-19#3 : **correct**, dans le contexte : oui. La réponse indique une baisse de 2,4 milliards d'euros, cohérente avec le calcul (9,2 - 6,9 = 2,3, arrondi à 2,4).
- u-lvmh-19#6 : **correct**, dans le contexte : oui. La réponse indique 13,5 milliards d'euros de trésorerie et équivalents.
- u-lvmh-19#7 : **correct**, dans le contexte : oui. La réponse indique 10,8 milliards d'euros de lignes de crédit confirmées non tirées.
- supplémentaire **correct** : La dette financière à moins d'un an avant prise en compte des instruments dérivés s'élève à 7,9 milliards d'euros.

### u-lvmh-20 : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?

Statut `partial`. Ventes de l'activité Vins et Spiritueux en 2025 : 5 358 millions d'euros Ventes de l'activité Vins et Spiritueux en 2024 : 5 862 millions d'euros Ventes de l'activité Vins et Spiritueux en 2023 : 6 602 millions d'euros Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2025 : 19,0 % Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2024 : 23,1 % Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2023 : 31,9 % Part de marché de LVMH du total des expéditions de champagne : 22,1 % en 2025, contre 22,6 % en 2024 Part de marché des marques de champagne (expéditions en volume) en 2025 : 22,1 % Part de marché des marques de champagne (expéditions en volume) en 2024 : 22,6 %

- u-lvmh-20#1 : **correct**, dans le contexte : oui. La valeur de 6 602 M€ pour 2023 est correctement indiquée.
- u-lvmh-20#2 : **correct**, dans le contexte : oui. La valeur de 5 862 M€ pour 2024 est correctement indiquée.
- u-lvmh-20#3 : **correct**, dans le contexte : oui. La valeur de 5 358 M€ pour 2025 est correctement indiquée.
- u-lvmh-20#4 : **correct**, dans le contexte : oui. Le taux de marge de 31,9 % pour 2023 est correctement indiqué.
- u-lvmh-20#5 : **correct**, dans le contexte : oui. Le taux de marge de 23,1 % pour 2024 est correctement indiqué.
- u-lvmh-20#6 : **correct**, dans le contexte : oui. Le taux de marge de 19,0 % pour 2025 est correctement indiqué.
- u-lvmh-20#7 : **absent**, dans le contexte : oui. La valeur de 22,9 % pour 2023 n'est pas mentionnée dans la réponse.
- u-lvmh-20#8 : **correct**, dans le contexte : oui. La valeur de 22,6 % pour 2024 est correctement indiquée.
- u-lvmh-20#9 : **correct**, dans le contexte : oui. La valeur de 22,1 % pour 2025 est correctement indiquée.
- u-lvmh-20#10 : **absent**, dans le contexte : non. L'information n'est pas présente dans la réponse.
- u-lvmh-20#11 : **absent**, dans le contexte : non. L'information n'est pas présente dans la réponse.
- u-lvmh-20#12 : **absent**, dans le contexte : non. L'information n'est pas présente dans la réponse.
- u-lvmh-20#13 : **absent**, dans le contexte : non. La réponse ne mentionne pas les difficultés anticipées pour 2026.
- u-lvmh-20#14 : **absent**, dans le contexte : non. La réponse ne mentionne pas les difficultés anticipées pour 2026.
- u-lvmh-20#15 : **absent**, dans le contexte : non. La réponse ne mentionne pas les difficultés anticipées pour 2026.

