# Évaluation RAG : run `full_v3`

Générateur `gemini-3.5-flash-lite`, juge `gemini-3.1-flash-lite` (version de prompt v3), top 10. 200 questions. IC 95 % par bootstrap (10000 tirages, graine 0).
Annotations : référence de développement validée par l'utilisateur, **non intégralement vérifiée par un humain**.
Juge : métriques indicatives tant que la relecture humaine des jugements n'est pas faite.

## Métriques

| Métrique | Valeur |
|---|---|
| Correctness (faits) | 95% [91% ; 99%] (n = 138) |
| Correctness (questions) | 94% [90% ; 98%] (n = 138) |
| Completeness (questions A, abstention = 0) | 68% [59% ; 78%] (n = 157) |
| Completeness (questions répondues) | 83% [75% ; 91%] (n = 138) |
| Faithfulness | 99% [99% ; 100%] (n = 138) |
| Affirmations rejetées par le code | 1% |
| Answer Relevancy | 96% [93% ; 98%] (n = 138) |
| Citation Recall | 99% [97% ; 100%] (n = 138) |
| Citation Precision | 86% [79% ; 93%] (n = 138) |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 22) |
| Abstention Precision | 65% [47% ; 79%] (n = 34) |
| Réponses inventées sur U | 0 |
| Abstentions sur A / partial sur A | 12 / 14 |
| Clarifications justifiées / non justifiées / mauvaise société | 21 / 7 / 0 |
| Page Hit@10 / Page Recall@10 (A, couple société-page) | 89% / 80% |
| Faits requis dont une page de preuve est récupérée (A) | 87% |
| Page Hit@10 / Recall@10 avec les pages des fichiers de questions (définition des benchmarks retrieval) | 89% / 78% |
| Faits requis présents dans le contexte (juge) | 86% |
| Latence totale P50 / P95 (hors attente du limiteur, hors 1re question) | 3 440 / 4 500 ms |
| Recherche P50 / P95 | 2 429 / 2 646 ms |
| LLM P50 / P95 | 985 / 1 970 ms |
| Tokens génération (entrée / sortie, total) | 1 087 333 / 45 413 |
| Tokens juge (entrée / sortie, total) | 1 705 015 / 77 916 |
| Verdicts oubliés par le juge | 17 |
| Diagnostic : valeur présente dans la réponse mais fait non correct selon le juge | 9 sur 150 |

Pages : une page compte seulement si le chunk vient de la bonne société (couple société-page). Page Recall@10 = moyenne par question de |pages de référence couvertes| / |pages de référence|, pages dédupliquées, comme `eval/metrics.py`. Pages de référence = pages de preuve des faits requis (Hit : tous les faits). K = 10 chunks transmis au générateur.

## Par jeu de questions

| Métrique | questions Claude | questions utilisateur |
|---|---|---|
| Questions (A / U) | 100 (80 / 20) | 100 (98 / 2) |
| Correctness (faits) | 96% [91% ; 100%] (n = 77) | 95% [88% ; 100%] (n = 61) |
| Correctness (questions) | 97% [94% ; 100%] (n = 77) | 90% [82% ; 97%] (n = 61) |
| Completeness (A, abstention = 0) | 95% [90% ; 99%] (n = 79) | 59% [48% ; 71%] (n = 78) |
| Completeness (répondues) | 97% [94% ; 100%] (n = 77) | 78% [66% ; 88%] (n = 61) |
| Faithfulness | 100% [99% ; 100%] (n = 77) | 99% [98% ; 100%] (n = 61) |
| Answer Relevancy | 100% [100% ; 100%] (n = 77) | 91% [86% ; 96%] (n = 61) |
| Citation Recall | 99% [97% ; 100%] (n = 77) | 99% [97% ; 100%] (n = 61) |
| Citation Precision | 89% [80% ; 96%] (n = 77) | 85% [76% ; 95%] (n = 61) |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 20) | 100% [100% ; 100%] (n = 2) |
| Abstention Precision | 95% [86% ; 100%] (n = 21) | 15% [0% ; 38%] (n = 13) |
| Abstentions / partial sur A | 1 / 0 | 11 / 14 |
| Clarifications justifiées / non justifiées | 1 / 1 | 20 / 6 |
| Page Hit@10 / Page Recall@10 | 95% / 90% | 84% / 71% |
| Faits requis dans le contexte (juge) | 98% | 82% |
| Latence P50 (ms) | 3 359 | 3 657 |

Petits effectifs (surtout U et clarifications) : comparer les IC, pas seulement les valeurs.

## Par catégorie de question

| Métrique | factuel | tableau | contexte | multi-hop | non classées |
|---|---|---|---|---|---|
| Questions (A / U) | 20 (20 / 0) | 20 (20 / 0) | 20 (20 / 0) | 20 (20 / 0) | 120 (98 / 22) |
| Correctness (faits) | 100% [100% ; 100%] (n = 14) | 90% [71% ; 100%] (n = 7) | 100% [100% ; 100%] (n = 12) | 90% [75% ; 100%] (n = 15) | 97% [93% ; 100%] (n = 90) |
| Correctness (questions) | 100% [100% ; 100%] (n = 14) | 86% [57% ; 100%] (n = 7) | 92% [75% ; 100%] (n = 12) | 73% [53% ; 93%] (n = 15) | 98% [94% ; 100%] (n = 90) |
| Completeness (A, abstention = 0) | 76% [52% ; 95%] (n = 17) | 40% [15% ; 77%] (n = 11) | 52% [31% ; 76%] (n = 15) | 59% [40% ; 80%] (n = 18) | 89% [81% ; 96%] (n = 96) |
| Completeness (répondues) | 93% [77% ; 100%] (n = 14) | 85% [67% ; 100%] (n = 7) | 64% [41% ; 87%] (n = 12) | 70% [51% ; 90%] (n = 15) | 96% [91% ; 100%] (n = 90) |
| Faithfulness | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 7) | 97% [92% ; 100%] (n = 12) | 99% [97% ; 100%] (n = 15) | 100% [99% ; 100%] (n = 90) |
| Answer Relevancy | 96% [89% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 7) | 92% [79% ; 100%] (n = 12) | 77% [63% ; 90%] (n = 15) | 99% [98% ; 100%] (n = 90) |
| Citation Recall | 100% [100% ; 100%] (n = 14) | 100% [100% ; 100%] (n = 7) | 97% [88% ; 100%] (n = 12) | 98% [95% ; 100%] (n = 15) | 99% [97% ; 100%] (n = 90) |
| Citation Precision | 79% [58% ; 100%] (n = 14) | 74% [49% ; 100%] (n = 7) | 100% [100% ; 100%] (n = 12) | 81% [67% ; 98%] (n = 15) | 91% [84% ; 97%] (n = 90) |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — (n = 0) | — (n = 0) | 100% [100% ; 100%] (n = 22) |
| Abstention Precision | 0% [0% ; 0%] (n = 3) | 0% [0% ; 0%] (n = 4) | 0% [0% ; 0%] (n = 1) | 0% [0% ; 0%] (n = 3) | 96% [87% ; 100%] (n = 23) |
| Abstentions / partial sur A | 3 / 0 | 4 / 2 | 1 / 2 | 3 / 9 | 1 / 1 |
| Clarifications justifiées / non justifiées | 3 / 0 | 9 / 0 | 5 / 2 | 2 / 0 | 2 / 5 |
| Page Hit@10 / Page Recall@10 | 90% / 74% | 50% / 48% | 100% / 88% | 85% / 58% | 95% / 90% |
| Faits requis dans le contexte (juge) | 92% | 47% | 96% | 92% | 97% |
| Latence P50 (ms) | 3 323 | 3 695 | 3 758 | 4 098 | 3 366 |

Catégories : questions utilisateur de LVMH, Safran, Schneider et TotalEnergies (20 par catégorie, toutes avec réponse). « non classées » = questions Claude, questions utilisateur BNP et les 22 questions sans réponse. Effectifs de 20 : tendances seulement.

## Cas incertain

- **u-bnp-20** : statut `abstain`. Abstention Recall selon l'annotation : 100% ; si la question était jugée ambiguë (clarification acceptée) : 100%. Aucune autre métrique n'en dépend (question sans réponse).

## Détail par question

| id | attendu | statut | faits corrects / faux / absents | suppl. fausses | requis dans le contexte | fidélité | catégorie |
|---|---|---|---|---|---|---|---|
| saf-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-06 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-09 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| saf-13 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| saf-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| saf-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| saf-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| saf-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| lvmh-01 | answer | abstain | 0 / 0 / 1 | 0 | 0/1 | — | retrieval : aucune preuve récupérée |
| lvmh-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| lvmh-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-06 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-09 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| lvmh-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-13 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| lvmh-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| lvmh-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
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
| sch-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/3 | succès |
| sch-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| sch-13 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| sch-15 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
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
| tte-09 | answer | answer | 0 / 1 / 1 | 1 | 1/1 | 3/3 | génération : erreur de valeur |
| tte-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| tte-12 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| tte-13 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-14 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| tte-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| tte-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| tte-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| tte-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| tte-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-02 | answer | answer | 0 / 1 / 1 | 0 | 1/1 | 1/1 | génération : erreur de valeur |
| bnp-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-06 | answer | clarify | 0 / 0 / 1 | 0 | 0/1 | — | retrieval : aucune preuve récupérée |
| bnp-07 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-09 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-10 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| bnp-11 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-12 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| bnp-13 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| bnp-14 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| bnp-15 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-16 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| bnp-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| bnp-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| u-tte-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-tte-02 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-tte-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-tte-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 3/3 | succès |
| u-tte-05 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 1/1 | succès |
| u-tte-06 | answer | abstain | 0 / 0 / 3 | 0 | 0/3 | — | échec aussi avec l'oracle : génération ou annotation à revoir |
| u-tte-07 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-tte-08 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-tte-09 | answer | clarify | 0 / 0 / 3 | 0 | 1/3 | — | clarification justifiée |
| u-tte-10 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-tte-11 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 4/4 | succès |
| u-tte-12 | answer | answer | 4 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| u-tte-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/3 | succès |
| u-tte-14 | answer | answer | 4 / 0 / 1 | 0 | 5/5 | 7/7 | génération : omission ou abstention à tort |
| u-tte-15 | answer | answer | 2 / 0 / 1 | 0 | 2/2 | 1/1 | génération : omission ou abstention à tort |
| u-tte-16 | answer | abstain | 0 / 0 / 3 | 0 | 3/3 | — | génération : omission ou abstention à tort |
| u-tte-17 | answer | partial | 3 / 0 / 1 | 0 | 4/4 | 4/4 | génération : omission ou abstention à tort |
| u-tte-18 | answer | partial | 2 / 0 / 1 | 0 | 3/3 | 3/3 | génération : omission ou abstention à tort |
| u-tte-19 | answer | clarify | 0 / 0 / 3 | 0 | 3/3 | — | clarification justifiée |
| u-tte-20 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 7/7 | succès |
| u-sch-01 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| u-sch-02 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 2/2 | succès |
| u-sch-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-sch-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-sch-05 | answer | answer | 1 / 0 / 2 | 0 | 3/3 | 1/1 | génération : omission ou abstention à tort |
| u-sch-06 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 5/5 | succès |
| u-sch-07 | answer | partial | 2 / 0 / 0 | 0 | 2/2 | 4/4 | succès |
| u-sch-08 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 4/4 | génération : omission ou abstention à tort |
| u-sch-09 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-sch-10 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-sch-11 | answer | clarify | 0 / 0 / 4 | 0 | 4/4 | — | clarification justifiée |
| u-sch-12 | answer | clarify | 0 / 0 / 4 | 0 | 0/4 | — | clarification justifiée |
| u-sch-13 | answer | clarify | 0 / 0 / 5 | 0 | 1/5 | — | clarification justifiée |
| u-sch-14 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-sch-15 | answer | clarify | 0 / 0 / 3 | 0 | 0/3 | — | clarification justifiée |
| u-sch-16 | answer | partial | 0 / 0 / 2 | 0 | 1/2 | 4/4 | retrieval : preuve partielle |
| u-sch-17 | answer | partial | 6 / 0 / 0 | 0 | 6/6 | 6/6 | succès |
| u-sch-18 | answer | partial | 4 / 0 / 1 | 0 | 5/5 | 4/4 | génération : omission ou abstention à tort |
| u-sch-19 | answer | answer | 6 / 0 / 0 | 0 | 5/5 | 6/6 | succès |
| u-sch-20 | answer | abstain | 0 / 0 / 4 | 0 | 1/4 | — | contexte oracle incomplet : non attribuable |
| u-saf-01 | answer | abstain | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-saf-02 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-saf-03 | answer | abstain | 0 / 0 / 1 | 0 | 1/1 | — | génération : omission ou abstention à tort |
| u-saf-04 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-saf-05 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-saf-06 | answer | abstain | 0 / 0 / 12 | 0 | 4/12 | — | retrieval : preuve partielle |
| u-saf-07 | answer | abstain | 0 / 0 / 4 | 0 | 0/4 | — | retrieval : aucune preuve récupérée |
| u-saf-08 | answer | abstain | 0 / 0 / 3 | 0 | 0/3 | — | retrieval : aucune preuve récupérée |
| u-saf-09 | answer | answer | 2 / 2 / 2 | 0 | 4/4 | 4/4 | génération : erreur de valeur |
| u-saf-10 | answer | partial | 5 / 0 / 0 | 0 | 5/5 | 7/7 | succès |
| u-saf-11 | answer | answer | 1 / 0 / 3 | 0 | 4/4 | 1/1 | génération : omission ou abstention à tort |
| u-saf-12 | answer | clarify | 0 / 0 / 4 | 0 | 4/4 | — | clarification justifiée |
| u-saf-13 | answer | answer | 2 / 0 / 2 | 0 | 3/3 | 4/4 | génération : omission ou abstention à tort |
| u-saf-14 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| u-saf-15 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| u-saf-16 | answer | partial | 5 / 1 / 1 | 0 | 6/6 | 5/5 | génération : erreur de valeur |
| u-saf-17 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 4/4 | succès |
| u-saf-18 | answer | partial | 2 / 0 / 2 | 0 | 3/4 | 3/3 | échec aussi avec l'oracle : génération ou annotation à revoir |
| u-saf-19 | answer | answer | 5 / 0 / 0 | 0 | 4/4 | 5/5 | succès |
| u-saf-20 | answer | abstain | 0 / 0 / 6 | 0 | 6/6 | — | génération : omission ou abstention à tort |
| u-bnp-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-bnp-02 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 1/1 | succès |
| u-bnp-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-bnp-04 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-bnp-05 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-bnp-06 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 1/1 | succès |
| u-bnp-07 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 4/4 | succès |
| u-bnp-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-bnp-09 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 4/4 | succès |
| u-bnp-10 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-bnp-11 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | génération : omission ou abstention à tort |
| u-bnp-12 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-bnp-13 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 4/4 | succès |
| u-bnp-14 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-bnp-15 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 3/3 | succès |
| u-bnp-16 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| u-bnp-17 | answer | partial | 1 / 0 / 2 | 0 | 1/3 | 3/3 | échec aussi avec l'oracle : génération ou annotation à revoir |
| u-bnp-18 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-bnp-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| u-bnp-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| u-lvmh-01 | answer | abstain | 0 / 0 / 3 | 0 | 0/3 | — | retrieval : aucune preuve récupérée |
| u-lvmh-02 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-lvmh-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| u-lvmh-04 | answer | answer | 5 / 0 / 0 | 0 | 5/5 | 2/2 | succès |
| u-lvmh-05 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 1/1 | succès |
| u-lvmh-06 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| u-lvmh-07 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| u-lvmh-08 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 6/6 | succès |
| u-lvmh-09 | answer | partial | 2 / 0 / 1 | 0 | 2/3 | 3/3 | retrieval : preuve partielle |
| u-lvmh-10 | answer | clarify | 0 / 0 / 6 | 0 | 0/6 | — | clarification justifiée |
| u-lvmh-11 | answer | clarify | 0 / 0 / 3 | 0 | 3/3 | — | clarification justifiée |
| u-lvmh-12 | answer | abstain | 0 / 0 / 4 | 0 | 2/4 | — | retrieval : preuve partielle |
| u-lvmh-13 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-lvmh-14 | answer | partial | 0 / 0 / 5 | 0 | 5/5 | 3/3 | génération : omission ou abstention à tort |
| u-lvmh-15 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| u-lvmh-16 | answer | clarify | 0 / 0 / 4 | 0 | 2/4 | — | clarification justifiée |
| u-lvmh-17 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 6/6 | succès |
| u-lvmh-18 | answer | partial | 0 / 0 / 2 | 0 | 2/2 | 4/4 | génération : omission ou abstention à tort |
| u-lvmh-19 | answer | answer | 5 / 0 / 0 | 0 | 4/4 | 5/6 | succès |
| u-lvmh-20 | answer | partial | 4 / 5 / 11 | 0 | 15/15 | 5/5 | génération : erreur de valeur |

## Oracle (chunks de référence)

| id | rôle | contexte complet (chiffres) | contexte complet (juge) | statut oracle | réussite oracle |
|---|---|---|---|---|---|
| lvmh-01 | échec | oui | oui | answer | oui |
| tte-09 | échec | oui | oui | partial | non |
| bnp-02 | échec | oui | oui | answer | oui |
| bnp-06 | échec | oui | oui | answer | oui |
| u-tte-06 | échec | oui | oui | answer | non |
| u-tte-14 | échec | oui | oui | answer | oui |
| u-tte-15 | échec | oui | oui | answer | non |
| u-tte-16 | échec | oui | oui | partial | non |
| u-tte-17 | échec | oui | oui | partial | non |
| u-tte-18 | échec | non ['u-tte-18#2', 'u-tte-18#4'] | oui | partial | non |
| u-sch-05 | échec | oui | oui | answer | oui |
| u-sch-08 | échec | oui | oui | answer | non |
| u-sch-16 | échec | oui | oui | answer | oui |
| u-sch-18 | échec | oui | oui | answer | oui |
| u-sch-20 | échec | non ['u-sch-20#3'] | oui | partial | non |
| u-saf-01 | échec | oui | oui | answer | oui |
| u-saf-03 | échec | oui | oui | answer | oui |
| u-saf-06 | échec | oui | oui | answer | oui |
| u-saf-07 | échec | oui | oui | answer | oui |
| u-saf-08 | échec | oui | oui | answer | oui |
| u-saf-09 | échec | oui | oui | answer | oui |
| u-saf-11 | échec | oui | oui | answer | oui |
| u-saf-13 | échec | oui | oui | answer | non |
| u-saf-16 | échec | oui | oui | partial | non |
| u-saf-18 | échec | oui | oui | partial | non |
| u-saf-20 | échec | oui | oui | abstain | non |
| u-bnp-10 | échec | oui | oui | clarify | non |
| u-bnp-11 | échec | oui | oui | answer | oui |
| u-bnp-14 | échec | oui | oui | answer | oui |
| u-bnp-17 | échec | oui | oui | partial | non |
| u-bnp-18 | échec | oui | oui | answer | oui |
| u-lvmh-01 | échec | oui | oui | answer | oui |
| u-lvmh-09 | échec | oui | oui | partial | oui |
| u-lvmh-12 | échec | oui | oui | answer | oui |
| u-lvmh-13 | échec | oui | oui | answer | oui |
| u-lvmh-14 | échec | oui | oui | answer | oui |
| u-lvmh-15 | échec | oui | oui | answer | oui |
| u-lvmh-18 | échec | oui | oui | answer | non |
| u-lvmh-20 | échec | non ['u-lvmh-20#4', 'u-lvmh-20#5', 'u-lvmh-20#6', 'u-lvmh-20#7'] | non | partial | non |
| bnp-16 | témoin | oui | oui | answer | oui |
| lvmh-15 | témoin | oui | oui | answer | oui |
| saf-02 | témoin | oui | oui | answer | oui |
| sch-09 | témoin | oui | oui | answer | oui |
| u-tte-03 | témoin | oui | oui | answer | non |
| u-bnp-05 | témoin | oui | oui | clarify | non |
| lvmh-14 | témoin | oui | oui | answer | oui |
| saf-11 | témoin | oui | oui | answer | oui |
| u-sch-01 | témoin | oui | oui | answer | oui |
| tte-13 | témoin | oui | oui | answer | oui |
| u-bnp-09 | témoin | oui | oui | answer | oui |
| lvmh-08 | témoin | oui | oui | answer | oui |
| u-saf-10 | témoin | oui | oui | answer | non |
| sch-05 | témoin | oui | oui | answer | oui |
| tte-11 | témoin | oui | oui | answer | oui |

## Réponses et jugements

### saf-01 : Quel taux de distribution du dividende Safran maintient-il ?

Statut `answer`. Safran maintient un taux de distribution du dividende à hauteur de 40 %.

- saf-01#1 : **correct**, dans le contexte : oui. La réponse confirme le maintien du taux de distribution à 40 %.

### saf-02 : Quel est le montant du programme de rachat d'actions de Safran sur 2025-2028 ?

Statut `answer`. Le plan de rachat d'actions pour annulation de Safran à mettre en œuvre entre 2025 et 2028 est d'un montant de 5 milliards d'euros.

- saf-02#1 : **correct**, dans le contexte : oui. Le montant de 5 milliards d'euros sur la période 2025-2028 est explicitement mentionné dans les extraits S1 et S2.

### saf-03 : De combien a progressé en 2025 le chiffre d'affaires des services pour moteurs civils de Safran, en dollars ?

Statut `answer`. En 2025, le chiffre d'affaires des services pour moteurs civils de Safran (en dollars américains) est en hausse de 30 %.

- saf-03#1 : **correct**, dans le contexte : oui. L'extrait S5 et S8 confirment explicitement que le chiffre d'affaires des services pour moteurs civils en dollars américains est en hausse de 30 % en 2025.

### saf-04 : Combien de moteurs pour l'A400M sont en commande chez Airbus Defence & Space ?

Statut `answer`. À la fin de l'année, le carnet de commandes et intentions d’achat s’établit à 133 moteurs pour les avions A400M en commande chez Airbus Defence & Space.

- saf-04#1 : **correct**, dans le contexte : oui. La réponse indique exactement le chiffre de 133 moteurs pour l'A400M en commande chez Airbus Defence & Space, tel que mentionné dans l'extrait S2.

### saf-05 : Quelle est la marge opérationnelle de Safran en 2025 ?

Statut `answer`. La marge opérationnelle de Safran en 2025 s'élève à 16,6 % du chiffre d'affaires, en hausse de 1,5 point.

- saf-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement la marge opérationnelle de 16,6 % pour l'année 2025, conformément aux extraits.
- supplémentaire **correct** : La marge opérationnelle est en hausse de 1,5 point en 2025 par rapport à 2024

### saf-06 : Quel est le résultat net consolidé part du Groupe de Safran en 2025 ?

Statut `answer`. Le résultat net consolidé part du Groupe de Safran s'élève à 7 177 millions d'euros au 31 décembre 2025.

- saf-06#1 : **correct**, dans le contexte : oui. Le résultat net consolidé part du Groupe est explicitement indiqué comme étant de 7 177 millions d'euros au 31 décembre 2025 dans les extraits S1 et S10.

### saf-07 : Quelle est la charge d'impôt de Safran en 2025 ?

Statut `answer`. La charge d’impôt constatée par Safran en 2025 s’élève à (2 983) millions d’euros.

- saf-07#1 : **correct**, dans le contexte : oui. La réponse indique correctement la charge d'impôt consolidée de 2 983 millions d'euros pour l'année 2025, conformément à l'extrait S1.

### saf-08 : Quel est le montant de la contribution exceptionnelle française à l'impôt sur les sociétés pour Safran ?

Statut `answer`. La contribution exceptionnelle française à l'impôt sur les sociétés pour Safran s'élève à 377 millions d'euros pour les exercices 2024 et 2025.

- saf-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 377 millions d'euros pour la contribution exceptionnelle, bien qu'elle précise qu'elle porte sur les exercices 2024 et 2025 (ce qui est conforme aux extraits, la contribution étant calculée sur la base de l'impôt de ces deux années).
- supplémentaire **correct** : La contribution exceptionnelle française à l'impôt sur les sociétés porte sur les exercices 2024 et 2025.

### saf-09 : Quelle est la part de femmes au comité exécutif de Safran depuis 2023 ?

Statut `answer`. Depuis 2023, la part de femmes au sein du comité exécutif de Safran est de 26,3 %.

- saf-09#1 : **correct**, dans le contexte : oui. La réponse indique correctement le taux de 26,3 % pour la période depuis 2023, conformément aux extraits.
- supplémentaire **correct** : Le pourcentage de femmes au sein du comité exécutif a augmenté de manière constante, passant de 6 % au 31 décembre 2018 à 16,7 % au 31 décembre 2022 et à 26,3 % depuis 2023.

### saf-10 : Combien de salariés Safran a-t-il recrutés dans le monde en 2025 ?

Statut `answer`. En 2025, Safran a recruté plus de 18 000 salariés dans le monde.

- saf-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement que Safran a recruté plus de 18 000 salariés dans le monde en 2025, conformément aux extraits S1, S3 et S4.

### saf-11 : Quelle part du chiffre d'affaires de Safran est réalisée aux États-Unis en 2025 ?

Statut `answer`. En 2025, le chiffre d’affaires réalisé par Safran aux États-Unis représente 22 % du chiffre d’affaires total du Groupe.

- saf-11#1 : **correct**, dans le contexte : oui. L'extrait S1 indique explicitement que le chiffre d'affaires réalisé par le Groupe aux États-Unis représente 22 % du chiffre d'affaires total du Groupe en 2025.

### saf-12 : Quel est le carnet de commandes de moteurs LEAP de CFM International fin 2025 ?

Statut `answer`. Fin 2025, le carnet de commandes de CFM International pour les moteurs LEAP s'élève à plus de 12 900 moteurs (ou précisément 12 937 moteurs en incluant les commandes cumulées nettes et engagements pour les trois appareils A320neo, Boeing 737 MAX et C919).

- saf-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement le carnet de commandes de 12 937 moteurs, ce qui est bien supérieur à 12 900, pour la période fin 2025.
- supplémentaire **correct** : Le carnet de commandes inclut les commandes cumulées nettes et engagements pour les trois appareils A320neo, Boeing 737 MAX et C919.

### saf-13 : Pour quel montant Safran a-t-il acheté Preligens ?

Statut `answer`. En 2024, Safran a acheté Preligens pour un montant de 229 millions d'euros.

- saf-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 229 millions d'euros pour l'acquisition de Preligens en 2024.

### saf-14 : Quelle garantie générale de passif Eramet a-t-elle accordée à Safran lors de la cession d'Aubert et Duval ?

Statut `answer`. Lors de la cession d'Aubert et Duval, Eramet a accordé à Safran une garantie générale de passif de 35 millions d'euros.

- saf-14#1 : **correct**, dans le contexte : oui. La réponse mentionne correctement le montant de 35 millions d'euros pour la garantie générale de passif accordée par Eramet lors de la cession d'Aubert et Duval.

### saf-15 : Quel est le montant du programme NeuCP de Safran ?

Statut `answer`. Le programme de Negotiable EUropean Commercial Paper (NeuCP) de Safran s'élève à 3 milliards d'euros.

- saf-15#1 : **correct**, dans le contexte : oui. Le document confirme que le programme NeuCP de Safran s'élève à 3 milliards d'euros.

### saf-16 : Sur quel montant d'achats pilotés reposent les indicateurs achats de Safran ?

Statut `answer`. Les indicateurs achats de Safran reposent sur des achats pilotés s'élevant à 15,4 milliards d'euros.

- saf-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 15,4 milliards d'euros pour les achats pilotés, tel que mentionné dans l'extrait S1.

### saf-17 : Combien d'avions Safran a-t-il construits et livrés en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le nombre d'avions construits et livrés par Safran en 2025 (Safran est un équipementier et motoriste, et non un constructeur d'avions complets).


### saf-18 : Quel était le cours de clôture de l'action Safran le 15 mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas le cours de clôture de l'action Safran le 15 mars 2026 (les graphiques et données s'arrêtent au 13 mars 2026 ou au 28 février 2026).


### saf-19 : Combien de boutiques Safran possède-t-il en France ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de boutiques que Safran possède en France.


### saf-20 : Quel est le prix unitaire d'un moteur LEAP vendu par Safran ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le prix unitaire d'un moteur LEAP vendu par Safran.


### lvmh-01 : Quel est le montant des ventes de LVMH en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas le montant total des ventes de LVMH en 2025 (seulement des données partielles comme les ventes de DFS ou d'une activité spécifique).

- lvmh-01#1 : **absent**, dans le contexte : non. Le montant total des ventes du groupe LVMH pour 2025 n'est pas présent dans les extraits fournis.

### lvmh-02 : Combien de collaborateurs LVMH compte-t-il dans le monde fin 2025 ?

Statut `answer`. Au 31 décembre 2025, LVMH compte 211 552 collaborateurs dans le monde (hors contrats d'apprentissage et de professionnalisation), et 213 932 collaborateurs au total en incluant ces contrats.

- lvmh-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de 211 552 collaborateurs au 31 décembre 2025 hors contrats d'apprentissage et de professionnalisation.
- supplémentaire **correct** : L'effectif total au 31 décembre 2025 est de 213 932 collaborateurs.

### lvmh-03 : Combien de boutiques LVMH compte-t-il dans le monde fin 2025 ?

Statut `answer`. Fin 2025, le groupe LVMH compte 6 283 boutiques dans le monde.

- lvmh-03#1 : **correct**, dans le contexte : oui. Le chiffre de 6 283 boutiques au 31 décembre 2025 est explicitement mentionné dans les chiffres clés du document S2.

### lvmh-04 : Combien de Maisons compte le groupe LVMH ?

Statut `answer`. Le groupe LVMH compte 75 Maisons.

- lvmh-04#1 : **correct**, dans le contexte : oui. Le document confirme que le groupe LVMH compte 75 Maisons au 31 décembre 2025.
- supplémentaire **correct** : Le groupe LVMH compte 75 Maisons au 31 décembre 2025.

### lvmh-05 : De combien ont baissé en volume les expéditions de Hennessy en 2025 ?

Statut `answer`. En 2025, les expéditions en volume de Hennessy diminuent de 24,2 % par rapport à 2024.

- lvmh-05#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que les expéditions en volume de Hennessy ont diminué de 24,2 % en 2025 par rapport à 2024.

### lvmh-06 : Quelle part des approvisionnements en cuir de Louis Vuitton pèse le premier fournisseur ?

Statut `answer`. Le premier fournisseur sur le marché du cuir pèse environ 22 % des approvisionnements en cuir de Louis Vuitton.

- lvmh-06#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que le premier fournisseur sur le marché du cuir pèse environ 22 % des approvisionnements en cuir de Louis Vuitton.

### lvmh-07 : Quel taux d'alignement des CapEx éligibles à la taxonomie LVMH a-t-il atteint en 2025 ?

Statut `answer`. En 2025, un taux d'alignement de 14 % des CapEx éligibles à la taxonomie a été atteint pour LVMH.

- lvmh-07#1 : **correct**, dans le contexte : oui. Le document confirme explicitement qu'en 2025, un taux d'alignement de 14 % des CapEx éligibles à la taxonomie a été atteint.

### lvmh-08 : À combien sont estimés les revenus des réparations et services de recharge de LVMH en 2025 ?

Statut `answer`. En 2025, les revenus associés aux réparations et services de recharge de LVMH sont estimés à plus de 500 millions d'euros.

- lvmh-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de plus de 500 millions d'euros pour l'année 2025, conformément aux extraits S1, S2 et S3.

### lvmh-09 : Combien de collaborateurs le LVMH Heart Fund a-t-il accompagnés depuis 2021 ?

Statut `answer`. Depuis son lancement en 2021, le LVMH Heart Fund a accompagné près de 15 000 collaborateurs.

- lvmh-09#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de collaborateurs accompagnés (près de 15 000) et la période (depuis 2021).
- supplémentaire **correct** : à travers un soutien psychologique, social et/ou financier

### lvmh-10 : Quel est le montant des lignes de crédit confirmées non tirées de LVMH ?

Statut `answer`. Au 31 décembre 2025, le montant des lignes de crédit confirmées non tirées de LVMH s'élève à 10,8 milliards d'euros.

- lvmh-10#1 : **correct**, dans le contexte : oui. Le montant de 10,8 milliards d'euros au 31 décembre 2025 est explicitement mentionné dans les extraits S1, S2 et S3.

### lvmh-11 : Quel est le total des capitaux propres de LVMH fin 2025 ?

Statut `answer`. Le total des capitaux propres de LVMH s'élève à 68,9 milliards d'euros à fin décembre 2025.

- lvmh-11#1 : **correct**, dans le contexte : oui. Le document S1 confirme explicitement que le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025.

### lvmh-12 : Quel dividende total par action LVMH propose-t-il au titre de 2025 ?

Statut `answer`. LVMH propose de distribuer un dividende total de 13,00 euros par action au titre de l'exercice 2025.

- lvmh-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement le dividende total de 13,00 euros par action pour l'exercice 2025, conformément aux extraits.

### lvmh-13 : Quel montant d'emprunts obligataires LVMH a-t-il émis en mai 2025 ?

Statut `answer`. En mai 2025, LVMH a émis 2 milliards d’euros d’emprunts obligataires décomposés en deux tranches : l'une de 1 100 millions d’euros à maturité mars 2029 et l'autre de 900 millions d’euros à maturité mars 2032.

- lvmh-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 2 milliards d'euros émis en mai 2025.
- lvmh-13#2 : **correct**, dans le contexte : oui. La réponse précise correctement que l'émission est composée de deux tranches.
- supplémentaire **correct** : L'une de 1 100 millions d’euros à maturité mars 2029 et l'autre de 900 millions d’euros à maturité mars 2032.

### lvmh-14 : Quelle est la rémunération brute globale des mandataires sociaux et du Comité exécutif de LVMH en 2025 ?

Statut `answer`. Pour l'exercice 2025, la rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société s'élève à 80 millions d'euros, dont 1,2 million d'euros au titre de jetons de présence.

- lvmh-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 80 millions d'euros pour l'exercice 2025, tel que mentionné dans l'extrait S1.
- supplémentaire **correct** : Sur ce montant, 1,2 million d'euros sont au titre de jetons de présence.

### lvmh-15 : Que représente le coût des programmes d'assurance de LVMH par rapport au chiffre d'affaires ?

Statut `answer`. Le coût des programmes d'assurance supporté par les sociétés du groupe LVMH représente environ 0,15 % du chiffre d'affaires consolidé.

- lvmh-15#1 : **correct**, dans le contexte : oui. La réponse indique correctement le pourcentage de 0,15 % du chiffre d'affaires consolidé, tel que mentionné dans l'extrait S1.

### lvmh-16 : Quelle est la surface totale des magasins du Bon Marché ?

Statut `answer`. La surface totale des magasins du Bon Marché est d'environ 77 400 m².

- lvmh-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement la surface totale des magasins du Bon Marché telle que mentionnée dans les extraits.
- supplémentaire **correct** : Le Bon Marché est propriétaire de ses magasins

### lvmh-17 : Combien de bouteilles de Dom Pérignon LVMH a-t-il vendues en 2025 ?

Statut `abstain`. Les extraits fournis mentionnent que Dom Pérignon fait partie des marques de Vins et Spiritueux de LVMH, mais ils ne contiennent aucune information sur le nombre de bouteilles de Dom Pérignon vendues en 2025.


### lvmh-18 : Quel est le prix moyen d'un sac Louis Vuitton en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le prix moyen d'un sac Louis Vuitton en 2025.


### lvmh-19 : Combien d'abonnés Instagram compte la Maison Dior ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre d'abonnés Instagram de la Maison Dior.


### lvmh-20 : Quel était le cours de clôture de l'action LVMH le 15 mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le cours de clôture de l'action LVMH à la date du 15 mars 2026.


### sch-01 : Quel est le chiffre d'affaires total de Schneider Electric en 2025 ?

Statut `answer`. Au 31 décembre 2025, le chiffre d’affaires consolidé de Schneider Electric s’élève à 40 152 millions d’euros.

- sch-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement le chiffre d'affaires de 40 152 millions d'euros pour l'année 2025.

### sch-02 : De combien ont progressé les revenus récurrents annualisés (ARR) d'AVEVA au 31 décembre 2025 ?

Statut `answer`. Les revenus récurrents annualisés (ARR) d'AVEVA ont progressé de +12 % au 31 décembre 2025.

- sch-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement la progression de 12 % des revenus récurrents annualisés (ARR) d'AVEVA au 31 décembre 2025, conformément aux extraits.

### sch-03 : Quel taux d'électrification la flotte de véhicules de Schneider Electric a-t-elle atteint ?

Statut `answer`. La flotte de véhicules mondiale de Schneider Electric a atteint un taux d'électrification de 43 % en 2025.

- sch-03#1 : **correct**, dans le contexte : oui. Le taux d'électrification de 43 % pour 2025 est explicitement mentionné dans les extraits S1, S2, S3 et S5.

### sch-04 : Quel est le niveau d'engagement des collaborateurs de Schneider Electric en 2025 ?

Statut `answer`. En 2025, le niveau d'engagement des collaborateurs de Schneider Electric s'est hissé à 75 %, un résultat en hausse de 2 points par rapport à 2024.

- sch-04#1 : **correct**, dans le contexte : oui. La réponse indique correctement le niveau d'engagement de 75 % pour l'année 2025.
- supplémentaire **correct** : Ce résultat est en hausse de 2 points par rapport à 2024

### sch-05 : Quelle part des employés de Schneider Electric se sent en confiance pour signaler des comportements non éthiques ?

Statut `answer`. En 2025, 85 % des employés de Schneider Electric se sentent en confiance ou à l'aise pour signaler sans crainte des comportements non éthiques.

- sch-05#1 : **correct**, dans le contexte : oui. Le rapport confirme que 85 % des employés se sentent en confiance pour signaler des comportements non éthiques en 2025.
- supplémentaire **correct** : En 2025, 85 % des employés de Schneider Electric se sentent en confiance ou à l'aise pour signaler sans crainte des comportements non éthiques.

### sch-06 : Quel poids ont les critères SSI dans la part collective de l'intéressement de Schneider Electric ?

Statut `answer`. Au sein de la part collective de l'intéressement (ou de l'intéressement annuel à court terme), le poids des critères SSI est de 20 % (ou de 40 % au sein des 50 % de part collective de l'intéressement selon les modalités spécifiques indiquées).

- sch-06#1 : **correct**, dans le contexte : oui. La réponse indique correctement que le poids des critères SSI est de 20 % dans la part collective de l'intéressement.
- sch-06#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur de 6 % en 2019, bien que cette information soit présente dans les extraits.
- supplémentaire **correct** : Au sein des 50 % de part collective de l'intéressement, 40 % est lié au SSI.

### sch-07 : Quelle est la consommation d'énergie de Schneider Electric provenant de secteurs à fort impact climatique ?

Statut `answer`. La consommation totale d'énergie de Schneider Electric provenant d'activités dans des secteurs à fort impact climatique s'élève à 1 404 443 MWh.

- sch-07#1 : **correct**, dans le contexte : oui. La valeur de 1 404 443 MWh est explicitement mentionnée dans le document source S1 pour l'année 2025.

### sch-08 : Quel taux de souscription au WESOP Schneider Electric visait-il pour 2025 ?

Statut `answer`. Pour 2025, Schneider Electric s'engageait à atteindre un niveau de souscription au WESOP de 60 % des collaborateurs éligibles.

- sch-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 60 % de souscription au WESOP pour 2025 tel que mentionné dans les extraits.

### sch-09 : Quelle part des collaborateurs de Schneider Electric a utilisé Coursera en 2025 ?

Statut `answer`. À la fin de l'année 2025, 38 % des collaborateurs de Schneider Electric avaient utilisé Coursera.

- sch-09#1 : **correct**, dans le contexte : oui. L'extrait S5 confirme explicitement que 38 % des collaborateurs avaient utilisé Coursera à la fin de l'année 2025.

### sch-10 : Quand Olivier Blum a-t-il été nommé Directeur général de Schneider Electric ?

Statut `answer`. Olivier Blum a été nommé Directeur général de Schneider Electric le 1er novembre 2024.

- sch-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement la date de nomination d'Olivier Blum au poste de Directeur général, conformément aux extraits.

### sch-11 : Combien d'actions Schneider Electric un administrateur doit-il détenir au minimum ?

Statut `answer`. Chacun des administrateurs de Schneider Electric est tenu de détenir au moins 250 actions Schneider Electric pendant la durée de son mandat selon les statuts, et chaque membre du Conseil détient 1 000 actions (ou au moins 1 000 actions Schneider Electric SE dans les 18 mois suivant sa nomination, à l'exception des administrateurs représentant les salariés).

- sch-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les membres du Conseil doivent détenir 1 000 actions Schneider Electric.
- supplémentaire **correct** : Chacun des administrateurs de Schneider Electric est tenu de détenir au moins 250 actions Schneider Electric pendant la durée de son mandat selon les statuts.
- supplémentaire **correct** : chaque membre du Conseil détient 1 000 actions (ou au moins 1 000 actions Schneider Electric SE dans les 18 mois suivant sa nomination, à l'exception des administrateurs représentant les salariés).
- énoncé non prouvé par le contexte : En outre, conformément à l’article 6 du règlement intérieur du Conseil, chaque membre du Conseil détient 1 000 actions Schneider Electric.

### sch-12 : Quel montant de provision Schneider Electric a-t-il enregistré pour la procédure avec l'Autorité de la concurrence ?

Statut `answer`. Schneider Electric a enregistré une provision de 104 millions d'euros dans le cadre de la procédure en cours avec l'Autorité de la concurrence.

- sch-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 104 millions d'euros provisionné pour la procédure avec l'Autorité de la concurrence, tel que mentionné dans les extraits.
- supplémentaire **correct** : Schneider Electric a reconnu une provision de 104 millions d'euros au 31 décembre 2024 dans le cadre de la procédure en cours avec l'Autorité de la concurrence, provision qui reste inchangée au 31 décembre 2025.

### sch-13 : Quelle est la trésorerie provenant des activités d'exploitation de Schneider Electric en 2025 ?

Statut `answer`. La trésorerie provenant des activités d'exploitation de Schneider Electric s'élève à 6 131 millions d'euros en 2025.

- sch-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 6 131 millions d'euros pour la trésorerie provenant des activités d'exploitation en 2025, conformément aux extraits.

### sch-14 : Quel dividende Schneider Electric SE a-t-il reçu de Schneider Electric Industries SAS ?

Statut `answer`. Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros.

- sch-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 2 501 millions d'euros reçu de Schneider Electric Industries SAS en 2025.

### sch-15 : Combien d'actions auto-détenues Schneider Electric détient-il au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, Schneider Electric détenait 14 898 568 actions auto-détenues, soit 2,58 % du capital.

- sch-15#1 : **correct**, dans le contexte : oui. Le nombre d'actions auto-détenues est explicitement mentionné dans les extraits S2 et S8 comme étant 14 898 568 au 31 décembre 2025.
- sch-15#2 : **correct**, dans le contexte : oui. Le pourcentage de 2,58 % du capital est explicitement associé aux 14 898 568 actions auto-détenues dans les extraits S2 et S8.
- supplémentaire **correct** : Les 14 898 568 actions auto-détenues sont intégralement affectées à la couverture des plans de rémunération à long terme en faveur des salariés ou mandataires sociaux.

### sch-16 : Quel est le prix maximum d'achat prévu par le programme de rachat d'actions de Schneider Electric ?

Statut `answer`. Le prix maximum d'achat prévu par le programme de rachat d'actions de Schneider Electric est de 350 euros par action.

- sch-16#1 : **correct**, dans le contexte : oui. Le prix maximum d'achat de 350 euros par action est explicitement mentionné dans les extraits S1, S4, S5 et S6.

### sch-17 : Combien de voitures électriques Schneider Electric a-t-il vendues aux particuliers en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de voitures électriques vendues par Schneider Electric aux particuliers en 2025.


### sch-18 : Combien de magasins de détail Schneider Electric possède-t-il en France ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de magasins de détail que Schneider Electric possède en France.


### sch-19 : Quel était le cours de clôture de l'action Schneider Electric le 15 mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas l'information sur le cours de clôture de l'action Schneider Electric le 15 mars 2026.


### sch-20 : Quel est le salaire d'embauche d'un technicien Schneider Electric en Inde ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le salaire d'embauche d'un technicien Schneider Electric en Inde.


### tte-01 : Quel est le point mort cash organique avant dividende de TotalEnergies en 2025 ?

Statut `answer`. Le point mort cash organique avant dividende de TotalEnergies s'est établi à 26,4 $/b en 2025.

- tte-01#1 : **correct**, dans le contexte : oui. La valeur de 26,4 $/b pour le point mort cash organique avant dividende en 2025 est explicitement mentionnée dans les extraits S1, S3, S6 et S7.

### tte-02 : Quels sont les coûts de production des filiales consolidées de TotalEnergies en 2025 ?

Statut `answer`. En 2025, les coûts de production des filiales consolidées de TotalEnergies s'élèvent à 5,0 $/bep.

- tte-02#1 : **correct**, dans le contexte : oui. Le document S3 confirme explicitement que les coûts de production des filiales consolidées en 2025 sont de 5,0 $/bep.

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

Statut `answer`. À fin 2025, le stock de crédits carbone NBS financés par TotalEnergies s'élève à 17,9 millions (ou 17 900 000 crédits certifiés en stock).

- tte-06#1 : **correct**, dans le contexte : oui. La réponse indique correctement le stock de 17,9 millions de crédits carbone NBS à fin 2025, conformément aux extraits.
- supplémentaire **correct** : 17 900 000 crédits certifiés en stock

### tte-07 : Quel est le solde du dividende de TotalEnergies au titre de 2025 ?

Statut `answer`. Le solde du dividende ordinaire de TotalEnergies au titre de l'exercice 2025 s'élève à 0,85 euro par action.

- tte-07#1 : **correct**, dans le contexte : oui. Le solde du dividende au titre de l'exercice 2025 est bien de 0,85 euro par action, comme indiqué dans les extraits S1, S2, S3 et S4.

### tte-08 : Pour quel montant global TotalEnergies a-t-il racheté ses actions ?

Statut `answer`. Sur l'année 2025, TotalEnergies a racheté 122,6 millions d'actions pour un montant de 7,5 milliards de dollars. En détail, sur ce total, la société a racheté 116 292 328 actions en vue de leur annulation pour un montant de 7,10 milliards de dollars (soit 6,31 milliards d'euros) et 6 344 966 actions en vue de la couverture des plans d'attribution d'actions pour un montant de 354 millions d'euros.

- tte-08#1 : **correct**, dans le contexte : oui. La réponse indique bien le montant de 6,31 milliards d'euros pour les rachats d'actions en vue de leur annulation en 2025.
- tte-08#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement le montant de 7,10 milliards de dollars pour les rachats en vue de leur annulation.
- supplémentaire **correct** : TotalEnergies a racheté 122,6 millions d'actions pour un montant de 7,5 milliards de dollars sur l'année 2025.
- supplémentaire **correct** : TotalEnergies a racheté 6 344 966 actions pour un montant de 354 millions d'euros en vue de la couverture des plans d'attribution d'actions.

### tte-09 : Combien d'actions ont été souscrites par les salariés lors de l'augmentation de capital de TotalEnergies ?

Statut `answer`. Lors de l'augmentation de capital réservée aux salariés réalisée en juin 2025, 10 572 824 actions ont été souscrites par les salariés.

- tte-09#1 : **incorrect**, dans le contexte : oui. La réponse indique 10 572 824 actions alors que le fait de référence et les extraits (S1) indiquent 7 760 062 actions pour l'augmentation de capital 2025.
- supplémentaire **incorrect** : Lors de l'augmentation de capital réservée aux salariés réalisée en juin 2025, 10 572 824 actions ont été souscrites par les salariés.
- supplémentaire **correct** : Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital.

### tte-10 : Quel taux d'actualisation TotalEnergies retient-il pour les provisions pour restitution des sites en 2025 ?

Statut `answer`. Le taux d'actualisation retenu par TotalEnergies dans le cadre de l'évaluation des provisions pour restitutions des sites s'élève à 5% en 2025.

- tte-10#1 : **correct**, dans le contexte : oui. Le taux d'actualisation de 5 % pour 2025 est explicitement mentionné dans les extraits S1, S2 et S3.

### tte-11 : Quel est le montant des garanties de TotalEnergies SE pour le financement de Yamal LNG ?

Statut `answer`. Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Yamal LNG s’élèvent à 3 299 millions de dollars (contre 3 243 millions de dollars au 31 décembre 2024).

- tte-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 3 299 millions de dollars au 31 décembre 2025 pour les garanties de Yamal LNG, conformément aux extraits.
- supplémentaire **correct** : Au 31 décembre 2024, le montant de ces garanties s’élevait à 3 243 millions de dollars.

### tte-12 : Quel est le montant des garanties de TotalEnergies SE pour le financement du projet Amiral ?

Statut `answer`. Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Amiral s’élèvent à 2 584 millions de dollars comme en 2024.

- tte-12#1 : **correct**, dans le contexte : oui. Le montant de 2 584 millions de dollars au 31 décembre 2025 est explicitement mentionné dans l'extrait S1.
- supplémentaire **correct** : Le montant des garanties était le même en 2024.

### tte-13 : Quelle est la valeur nette des créances cédées par TotalEnergies au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, la valeur nette des créances cédées par TotalEnergies s'élève à 9 864 millions de dollars.

- tte-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement la valeur nette des créances cédées au 31 décembre 2025 telle que mentionnée dans les extraits S1 et S2.

### tte-14 : Quel est le montant des provisions pour retraites de TotalEnergies SE au 31 décembre 2025 ?

Statut `answer`. Les provisions pour retraites, pensions et obligations similaires de TotalEnergies SE au 31 décembre 2025 s'élèvent à 175 millions d'euros.

- tte-14#1 : **correct**, dans le contexte : oui. L'extrait S1 indique explicitement que les provisions pour retraites, pensions et obligations similaires de TotalEnergies SE au 31 décembre 2025 s'élèvent à 175 millions d'euros.

### tte-15 : Depuis quand TotalEnergies est-elle dotée d'un Comité HSE ?

Statut `answer`. TotalEnergies est dotée d'un Comité HSE depuis 2016.

- tte-15#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que TotalEnergies est dotée d'un Comité HSE depuis 2016.
- supplémentaire **correct** : incluant les membres du Comité exécutif et présidé par le Président-directeur général

### tte-16 : Quelle part de femmes compte le G70 de TotalEnergies ?

Statut `answer`. En 2025, la part de femmes au sein du G70 de TotalEnergies s'élève à 32,9%.

- tte-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement que la part de femmes au sein du G70 est de 32,9% en 2025, conformément aux extraits S1, S2, S4 et S6.

### tte-17 : Quel était le prix du litre de SP95 dans les stations TotalEnergies le 1er mars 2026 ?

Statut `abstain`. Les extraits ne contiennent pas l'information sur le prix précis du litre de SP95 le 1er mars 2026, mais mentionnent seulement un plafonnement de l'essence à 1,99 €/l en mars 2026.


### tte-18 : Combien de followers TotalEnergies compte-t-il sur TikTok ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le nombre de followers de TotalEnergies sur TikTok.


### tte-19 : Quelle marge TotalEnergies réalise-t-il sur un plein d'essence en France ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur la marge réalisée par TotalEnergies sur un plein d'essence en France.


### tte-20 : Quel était le cours de clôture de l'action TotalEnergies le 15 mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le cours de clôture de l'action TotalEnergies à la date du 15 mars 2026.


### bnp-01 : Quel est le montant des encours sous gestion de BNP Paribas Leasing Solutions fin 2025 ?

Statut `answer`. Le montant total des encours sous gestion de BNP Paribas Leasing Solutions à fin décembre 2025 s'élève à 38,8 milliards d'euros.

- bnp-01#1 : **correct**, dans le contexte : oui. Le montant de 38,8 milliards d'euros est explicitement mentionné dans les extraits S1, S2 et S3 pour les encours sous gestion de BNP Paribas Leasing Solutions à fin décembre 2025.

### bnp-02 : À partir de quel montant d'actifs investis un client relève-t-il de Wealth Management chez BNP Paribas ?

Statut `answer`. Chez BNP Paribas, un client relève de Wealth Management Private Banking s'il dispose d'actifs investissables supérieurs à 250 000 euros.

- bnp-02#1 : **incorrect**, dans le contexte : oui. L'assistant indique un seuil de 250 000 euros alors que le fait de référence précise 5 millions d'euros.
- supplémentaire **correct** : BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros.

### bnp-03 : Quel montant l'assureur de BNP Paribas veut-il allouer à des investissements environnementaux d'ici fin 2029 ?

Statut `answer`. BNP Paribas Cardif, l'assureur de BNP Paribas, s'est fixé l'objectif d'allouer au moins 20 milliards d’euros à des investissements à thématique environnementale d'ici fin 2029.

- bnp-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 20 milliards d'euros et l'échéance de fin 2029 pour BNP Paribas Cardif.

### bnp-04 : Quelle part des encours des fonds ouverts européens de BNP Paribas est classée Article 8 ou 9 SFDR ?

Statut `answer`. 92 % des encours sous gestion des fonds ouverts domiciliés en Europe de BNP Paribas Asset Management sont classés Article 8 ou Article 9 selon la règlementation SFDR.

- bnp-04#1 : **correct**, dans le contexte : oui. La réponse indique correctement le pourcentage de 92 % des encours des fonds ouverts européens classés Article 8 ou 9 SFDR à fin 2025.
- bnp-04#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant en milliards d'euros (347 Md€) associé à ces encours.

### bnp-05 : Quel est le résultat brut d'exploitation du groupe BNP Paribas en 2025 ?

Statut `answer`. Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros.

- bnp-05#1 : **correct**, dans le contexte : oui. Le résultat brut d'exploitation de 19 849 millions d'euros pour 2025 est explicitement mentionné dans les tableaux de résultats consolidés des extraits S1, S3 et S5.

### bnp-06 : Quel est le coefficient d'exploitation de BNP Paribas en 2025 ?

Statut `clarify`. Le coefficient d'exploitation de BNP Paribas en 2025 varie selon les pôles et métiers présentés dans les documents (par exemple Corporate and Institutional Banking, Global Markets, Commercial Personal Banking & Services, etc.). Pour quel pôle ou métier souhaitez-vous connaître le coefficient d'exploitation ?

- bnp-06#1 : **absent**, dans le contexte : non. L'assistant n'a pas fourni la valeur du coefficient d'exploitation du groupe BNP Paribas, se contentant de demander des précisions sur les pôles.

### bnp-07 : Quel est le produit net des activités d'assurance de BNP Paribas en 2025 ?

Statut `answer`. Le produit net des activités d'assurance de BNP Paribas s'élève à 2 383 millions d'euros en 2025.

- bnp-07#1 : **correct**, dans le contexte : oui. Le montant de 2 383 millions d'euros pour le produit net des activités d'assurance en 2025 est explicitement mentionné dans les extraits S1 et S2.

### bnp-08 : Quelle est la marge d'intérêts de BNP Paribas en 2025 ?

Statut `answer`. La marge d'intérêts de BNP Paribas s'élève à 21 203 millions d'euros en 2025.

- bnp-08#1 : **correct**, dans le contexte : oui. La réponse indique correctement la marge d'intérêts de 21 203 millions d'euros pour l'année 2025, conformément aux extraits S2 et S3.

### bnp-09 : Combien d'actions BNP Paribas SA a-t-elle rachetées au deuxième trimestre 2025 ?

Statut `answer`. Au cours du deuxième trimestre 2025, BNP Paribas SA a racheté sur le marché 14 025 914 de ses propres actions.

- bnp-09#1 : **correct**, dans le contexte : oui. L'extrait S1 et S2 confirment explicitement le rachat de 14 025 914 actions au deuxième trimestre 2025.

### bnp-10 : Quel est le ratio MREL subordonné de BNP Paribas ?

Statut `answer`. Le ratio MREL subordonné du Groupe BNP Paribas s'élève à 26,22 % des actifs pondérés et à 7,96 % des expositions de levier.

- bnp-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement le ratio MREL subordonné de 26,22 % des actifs pondérés au 31/12/2025.
- supplémentaire **correct** : Le ratio MREL subordonné du Groupe s'élève à 7,96 % des expositions de levier.

### bnp-11 : Quelle est la moyenne de la SVaR (1 jour, 99 %) de BNP Paribas en 2025 ?

Statut `answer`. En 2025, la moyenne de la SVaR (1 jour, 99 %) de BNP Paribas est de 78 millions d'euros.

- bnp-11#1 : **correct**, dans le contexte : oui. L'extrait S1 et S2 confirment explicitement que la moyenne de la SVaR (1 jour, 99 %) en 2025 est de 78 millions d'euros.

### bnp-12 : Combien des 10 objectifs fixés en 2022 pour 2025 BNP Paribas a-t-il atteints ?

Statut `answer`. BNP Paribas a atteint huit de ses 10 objectifs économiques, sociaux, civiques et environnementaux fixés en 2022 pour 2025 (à l'exception des indicateurs 2 et 7).

- bnp-12#1 : **correct**, dans le contexte : oui. La réponse indique explicitement que BNP Paribas a atteint huit de ses 10 objectifs fixés en 2022 pour 2025.
- bnp-12#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement les exceptions concernant les indicateurs 2 et 7.

### bnp-13 : Quel résultat BNP Paribas a-t-il obtenu sur sa cible de véhicules électrifiés ?

Statut `answer`. La cible opérationnelle de BNP Paribas exprimée en pourcentage de véhicules électrifiés à 25 % n’a pas été atteinte, avec un résultat de 19 %.

- bnp-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le résultat de 19 % pour l'année 2025.
- bnp-13#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement la cible de 25 % et le fait qu'elle n'a pas été atteinte.

### bnp-14 : Combien de collaborateurs ont suivi une formation de la Sustainability Academy en 2025 ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître le nombre de collaborateurs ayant suivi une formation de la Sustainability Academy en 2025 ?

- bnp-14#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise, alors que celle-ci était fournie dans la consigne.

### bnp-15 : Quelle part des effectifs couvre la campagne de Reporting Social de BNP Paribas ?

Statut `answer`. La campagne de Reporting Social de BNP Paribas couvre 97 % des effectifs salariés du Groupe au 31/12/2025.

- bnp-15#1 : **correct**, dans le contexte : oui. Les extraits S1, S2, S3, S4 et S5 confirment explicitement que la campagne de Reporting Social couvre 97 % des effectifs salariés du Groupe au 31/12/2025.

### bnp-16 : Quel est le stock de parts émises relatives à des créances titrisées pour compte propre de BNP Paribas ?

Statut `answer`. Au 31 décembre 2025, le stock total de parts émises relatives à des créances titrisées pour compte propre de BNP Paribas s'élève à 81,5 milliards d'euros.

- bnp-16#1 : **correct**, dans le contexte : oui. Le montant de 81,5 milliards d'euros est explicitement mentionné dans l'extrait S1 pour le 31 décembre 2025.
- bnp-16#2 : **correct**, dans le contexte : oui. Le nombre de 23 opérations est explicitement mentionné dans l'extrait S1 pour le 31 décembre 2025.

### bnp-17 : Quel est le taux d'un prêt immobilier sur 20 ans chez BNP Paribas en mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le taux d'un prêt immobilier sur 20 ans chez BNP Paribas en mars 2026.


### bnp-18 : Combien de distributeurs automatiques BNP Paribas compte-t-il au Japon ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le nombre de distributeurs automatiques que BNP Paribas possède au Japon.


### bnp-19 : Quel était le cours de clôture de l'action BNP Paribas le 15 mars 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le cours de clôture de l'action BNP Paribas à la date du 15 mars 2026.


### bnp-20 : Quel est le salaire d'embauche d'un conseiller clientèle chez BNP Paribas ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le salaire d'embauche d'un conseiller clientèle chez BNP Paribas.


### u-tte-01 : Quel est le résultat net ajusté part TotalEnergies en 2025 ?

Statut `answer`. Le résultat net ajusté (part TotalEnergies) s’est établi à 15 587 millions de dollars en 2025.

- u-tte-01#1 : **correct**, dans le contexte : oui. La réponse indique 15 587 millions de dollars, ce qui correspond à 15,6 milliards de dollars (arrondi) mentionné dans les extraits.

### u-tte-02 : Quel est le montant du dividende par action proposé au titre de l’exercice 2025 ?

Statut `clarify`. De quelle entreprise souhaitez-vous connaître le montant du dividende par action proposé au titre de l'exercice 2025 ?

- u-tte-02#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-tte-02#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-tte-02#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-tte-03 : Quelles sont les capacités brutes installées de génération électrique renouvelable de TotalEnergies à fin 2025 ?

Statut `answer`. La capacité brute installée de génération électrique renouvelable de TotalEnergies s'est élevée à 34,1 GW (ou 34 GW selon les sections) fin 2025.

- u-tte-03#1 : **correct**, dans le contexte : oui. La réponse indique bien la valeur de 34,1 GW pour la capacité brute installée de génération électrique renouvelable à fin 2025.
- supplémentaire **correct** : La capacité brute installée de génération électrique renouvelable s'est élevée à 34 GW fin 2025.

### u-tte-04 : Quel budget TotalEnergies a-t-elle consacré à la recherche et développement en 2025 ?

Statut `answer`. En 2025, TotalEnergies a consacré 810 millions de dollars en frais de recherche et développement (comptabilisés en charges d'exploitation, hors amortissements) ou plus d'un milliard de dollars en incluant l'innovation industrielle et le digital, avec 72% de ce budget R&D alloué aux énergies bas carbone et à la baisse de l'empreinte environnementale.

- u-tte-04#1 : **correct**, dans le contexte : oui. Le rapport confirme explicitement un budget R&D de 810 millions de dollars pour l'année 2025.
- supplémentaire **correct** : TotalEnergies a consacré plus d'un milliard de dollars à la R&D, l'innovation industrielle et les développements dans le domaine du digital en 2025.
- supplémentaire **correct** : 72% de ce budget R&D a été alloué aux énergies bas carbone et à la baisse de l'empreinte environnementale.

### u-tte-05 : Quels sont les deux piliers de la stratégie de transition énergétique de TotalEnergies ?

Statut `answer`. La stratégie de transition de TotalEnergies repose sur deux piliers : un pilier pétrole et gaz (Oil & Gas) et un pilier électricité intégrée.

- u-tte-05#1 : **correct**, dans le contexte : oui. L'assistant identifie le pilier pétrole et gaz, qui correspond aux hydrocarbures mentionnés dans les extraits.
- u-tte-05#2 : **correct**, dans le contexte : oui. L'assistant identifie correctement le pilier électricité intégrée.

### u-tte-06 : Comment a évolué le chiffre d’affaires consolidé de TotalEnergies entre 2023 et 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas le chiffre d'affaires consolidé global de TotalEnergies pour les années 2023 à 2025 (seulement des chiffres d'affaires partiels par zone géographique pour 2023 dans le tableau S10, ou des chiffres d'affaires commerciaux hors taxes pour des entités spécifiques).

- u-tte-06#1 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas trouver l'information et n'a pas fourni le chiffre d'affaires consolidé.
- u-tte-06#2 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas trouver l'information et n'a pas fourni le chiffre d'affaires consolidé.
- u-tte-06#3 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas trouver l'information et n'a pas fourni le chiffre d'affaires consolidé.

### u-tte-07 : Quel secteur d’activité présente le résultat opérationnel net ajusté le plus élevé en 2025, et quel est son montant ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur TotalEnergies. De quelle entreprise parlez-vous ?

- u-tte-07#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en invoquant une absence de précision sur l'entreprise.
- u-tte-07#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en invoquant une absence de précision sur l'entreprise.

### u-tte-08 : Quels sont les montants des dettes financières courantes et non courantes au 31 décembre 2025 ?

Statut `clarify`. Veuillez préciser pour quelle entreprise vous souhaitez connaître les montants des dettes financières courantes et non courantes au 31 décembre 2025 (par exemple TotalEnergies).

- u-tte-08#1 : **absent**, dans le contexte : oui. L'assistant n'a pas fourni de réponse, il a demandé une précision sur l'entreprise.
- u-tte-08#2 : **absent**, dans le contexte : oui. L'assistant n'a pas fourni de réponse, il a demandé une précision sur l'entreprise.

### u-tte-09 : Quels sont les flux de trésorerie consolidés d’exploitation, d’investissement et de financement en 2025 ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître les flux de trésorerie consolidés d’exploitation, d’investissement et de financement en 2025 ?

- u-tte-09#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-tte-09#2 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-tte-09#3 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.

### u-tte-10 : Comment a évolué le résultat opérationnel net ajusté du secteur Integrated Power entre 2024 et 2025 ?

Statut `answer`. Le résultat opérationnel net ajusté du secteur Integrated Power est passé de 2 173 millions de dollars en 2024 à 2 215 millions de dollars en 2025 (ou 2,22 G$), soit une hausse de 2% sur un an.

- u-tte-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement 2 173 millions de dollars pour 2024.
- u-tte-10#2 : **correct**, dans le contexte : oui. La réponse indique correctement 2 215 millions de dollars pour 2025.
- u-tte-10#3 : **correct**, dans le contexte : oui. La réponse mentionne une hausse, ce qui est cohérent avec le passage de 2 173 à 2 215 M$.
- supplémentaire **correct** : Le résultat opérationnel net ajusté du secteur Integrated Power s'établit à 2,22 G$ (+2% sur un an) en 2025.

### u-tte-11 : Pourquoi TotalEnergies privilégie-t-elle les projets pétroliers et gaziers à faible coût et à faibles émissions ?

Statut `answer`. TotalEnergies privilégie les projets pétroliers et gaziers à faible coût et à faibles émissions pour répondre à la croissance de la demande mondiale et lutter contre le déclin naturel des gisements, maintenir les prix à un niveau acceptable afin de favoriser une transition juste, tout en garantissant une politique attractive de retour à l'actionnaire, en capturant des marges additionnelles et en générant des marges d'autofinancement pour financer ses investissements dans les énergies renouvelables et les activités bas carbone.

- u-tte-11#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le recentrage sur des projets à faible coût et à faibles émissions.
- u-tte-11#2 : **correct**, dans le contexte : oui. La réponse indique que ces activités génèrent des marges pour financer les investissements dans les renouvelables et garantir un retour à l'actionnaire.
- u-tte-11#3 : **correct**, dans le contexte : oui. L'affirmation 1 de la réponse confirme la croissance de 3% par an sur les cinq prochaines années.
- supplémentaire **correct** : TotalEnergies prévoit d’augmenter sa production d’hydrocarbures d’environ 3% par an sur les cinq prochaines années pour répondre à la demande mondiale en croissance.
- supplémentaire **correct** : Les projets à bas coût et à faibles émissions permettent de faire face au déclin naturel des gisements de pétrole et de gaz.
- supplémentaire **correct** : De nouveaux projets pétroliers sont jugés nécessaires pour maintenir les prix à un niveau acceptable de façon à créer les conditions d’une transition juste laissant le temps aux populations d’adapter leur usage des énergies.
- supplémentaire **correct** : Cette stratégie garantit une politique attractive de retour à l’actionnaire et permet de générer des flux pour financer les investissements dans les énergies renouvelables.

### u-tte-12 : Sur quels critères TotalEnergies évalue-t-elle l’importance de ses facteurs de risque ?

Statut `answer`. TotalEnergies évalue l'importance de ses facteurs de risque en fonction de leur probabilité d'occurrence, de leur niveau d'impact et en tenant compte des dispositifs de maîtrise en place. Le niveau d'impact est évalué selon différents critères : financier, stratégique, environnemental, sécurité, d'image/réputation, juridique et ressources humaines.

- u-tte-12#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la probabilité d'occurrence comme critère d'évaluation.
- u-tte-12#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le niveau d'impact comme critère d'évaluation.
- u-tte-12#3 : **correct**, dans le contexte : oui. La réponse mentionne la prise en compte des dispositifs de maîtrise en place.
- u-tte-12#4 : **correct**, dans le contexte : oui. La réponse liste correctement les critères d'évaluation de l'impact cités dans le document.

### u-tte-13 : Dans quelles circonstances TotalEnergies utilise-t-elle des estimations pour établir ses indicateurs de durabilité conformément aux normes ESRS ?

Statut `answer`. TotalEnergies utilise des estimations pour la publication des indicateurs de durabilité au cas par cas, sur certaines informations, en raison de difficultés d’accès à certaines données dans les délais d’établissement du Rapport de durabilité ou de l’absence de fiabilité des données collectées.

- u-tte-13#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement les difficultés d'accès aux données dans les délais et l'absence de fiabilité comme causes du recours aux estimations.
- u-tte-13#2 : **correct**, dans le contexte : oui. La réponse indique que le recours aux estimations se fait au cas par cas.
- u-tte-13#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas que les estimations sont fondées sur des bases de données reconnues.
- énoncé non prouvé par le contexte : Ces estimations sont demandées par les normes ESRS.

### u-tte-14 : Comment les estimations de réserves prouvées d’hydrocarbures sont-elles vérifiées et validées au sein de la Compagnie ?

Statut `answer`. Au sein de TotalEnergies, les réserves prouvées d’hydrocarbures sont estimées par des ingénieurs gisement, géosciences, économistes et ingénieurs pétroliers formés aux procédures internes et aux règles de la SEC. Ce processus d’évaluation et de contrôle interne repose sur un groupe d'experts et un Comité Technique Réserves qui reviennent de façon indépendante les variations significatives, sur un Comité Réserves SEC qui valide les propositions d'enregistrement, sur une approbation par le Comité Directeur de l'Exploration-Production et la Direction Générale, ainsi que sur des audits internes périodiques.

- u-tte-14#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas explicitement la revue annuelle menée par l'entité Réserves centrale.
- u-tte-14#2 : **correct**, dans le contexte : oui. La réponse indique qu'un groupe d'experts revoit de façon indépendante les variations significatives.
- u-tte-14#3 : **correct**, dans le contexte : oui. La réponse mentionne l'approbation par le Comité Technique Réserves pour les modifications supérieures à un seuil.
- u-tte-14#4 : **correct**, dans le contexte : oui. La réponse indique que le Comité Réserves SEC valide les propositions d'enregistrement pour les critères ne relevant pas de l'expertise technique.
- u-tte-14#5 : **correct**, dans le contexte : oui. La réponse mentionne l'approbation par le Comité Directeur de l'Exploration-Production et la validation finale par la Direction Générale.
- supplémentaire **correct** : L'estimation des réserves est réalisée en filiales par des ingénieurs gisement et géosciences et des économistes expérimentés sous la supervision de la Direction générale de la filiale.
- supplémentaire **correct** : Les équipes impliquées et les ingénieurs pétroliers de la Compagnie sont formés aux procédures internes et aux règles de la SEC.
- supplémentaire **correct** : Un groupe d'experts, dirigé par le directeur Réserves de la Compagnie et composé d'au moins trois membres du Comité Technique Réserves, revoit de façon indépendante les variations significatives de réserves et vérifie que les estimations reposent sur des méthodes et procédures adéquates.
- supplémentaire **correct** : Les modifications de réserves prouvées SEC supérieures à un certain seuil et les évaluations techniques associées à une décision d'investissement sont soumises à l'approbation d'un Comité Technique Réserves.
- supplémentaire **correct** : Un Comité Réserves SEC, présidé par la Secrétaire Générale de l’Exploration-Production, valide les propositions d’enregistrement de réserves SEC pour les critères ne relevant pas de l'expertise technique.
- supplémentaire **correct** : L'état de la revue annuelle et les propositions de révisions ou d'additions sont soumis au Comité Directeur de l'Exploration-Production pour approbation avant validation finale par la Direction Générale et le Directeur Financier.
- supplémentaire **correct** : Le processus d'évaluation des réserves et de contrôle fait l'objet d'un audit interne périodique.

### u-tte-15 : Quelles sont les obligations de publication concernant les paiements effectués au profit des gouvernements dans le cadre des activités extractives ?

Statut `answer`. Les articles L. 232-6-2 et L. 22-10-37 du Code de commerce soumettent les grandes entreprises et les entités d'intérêt public actives dans les industries extractives ou l'exploitation des forêts primaires à l'obligation de rendre public dans un rapport annuel tout paiement égal ou supérieur à 100 000 euros effectué au profit des autorités des pays ou territoires où elles exercent leurs activités.

- u-tte-15#1 : **correct**, dans le contexte : oui. La réponse mentionne l'obligation de rendre public dans un rapport annuel les paiements effectués au profit des autorités.
- u-tte-15#2 : **absent**, dans le contexte : oui. La réponse ne détaille pas les exigences de reporting par montant total, type de paiement ou par projet.
- u-tte-15#3 : **correct**, dans le contexte : oui. La réponse cite explicitement les articles L. 232-6-2 et L. 22-10-37 du Code de commerce.
- supplémentaire **correct** : Les articles L. 232-6-2 et L. 22-10-37 du Code de commerce soumettent les grandes entreprises et les entités d'intérêt public actives dans les industries extractives ou l'exploitation des forêts primaires à l'obligation de rendre public dans un rapport annuel tout paiement égal ou supérieur à 100 000 euros effectué au profit des autorités des pays ou territoires où elles exercent leurs activités.

### u-tte-16 : Quelle différence existe-t-il entre le résultat net part TotalEnergies dans les comptes consolidés et le résultat net de TotalEnergies SE dans les comptes sociaux en 2025 ? Précisez les unités et les périmètres comptables.

Statut `abstain`. Les extraits ne fournissent pas le résultat net de TotalEnergies SE dans les comptes sociaux en 2025 (cette information est absente des extraits).

- u-tte-16#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni le chiffre du résultat net consolidé.
- u-tte-16#2 : **absent**, dans le contexte : oui. L'assistant a affirmé que cette information était absente des extraits, alors qu'elle figure dans l'extrait S5.
- u-tte-16#3 : **absent**, dans le contexte : oui. L'assistant n'a pas fourni d'explication sur les différences de périmètre et d'unité.

### u-tte-17 : Quelle proportion de la production nette d’électricité de TotalEnergies provient de sources renouvelables en 2025, et comment cette production totale se situe-t-elle par rapport à l’objectif fixé pour 2030 ?

Statut `partial`. En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh, dont 31,4 TWh à partir de source renouvelable. L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh, principalement de source renouvelable.

- u-tte-17#1 : **correct**, dans le contexte : oui. La réponse indique correctement 48,1 TWh pour la production nette d'électricité en 2025.
- u-tte-17#2 : **correct**, dans le contexte : oui. La réponse indique correctement 31,4 TWh pour la production renouvelable en 2025.
- u-tte-17#3 : **absent**, dans le contexte : oui. La réponse ne calcule pas la part en pourcentage de la production renouvelable par rapport à la production totale.
- u-tte-17#4 : **correct**, dans le contexte : oui. La réponse mentionne correctement l'objectif de 100-120 TWh pour 2030.

### u-tte-18 : Comment TotalEnergies définit-elle son taux de retour à l’actionnaire et quels montants a-t-elle consacrés aux dividendes et aux rachats d’actions en vue de leur annulation en 2025 ?

Statut `partial`. Le taux de retour à l’actionnaire de TotalEnergies est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions en vue de leur annulation effectués dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. En 2025, la société a réalisé un programme de rachats d’actions en vue de leur annulation de 7,5 milliards de dollars (ou 7,10 milliards de dollars pour 116 292 328 actions rachetées à cette fin). Les extraits ne précisent pas le montant total exact consacré aux dividendes en 2025.

- u-tte-18#1 : **correct**, dans le contexte : oui. La réponse définit correctement le taux de retour à l'actionnaire en utilisant les dividendes, les rachats d'actions et le CFFO.
- u-tte-18#2 : **absent**, dans le contexte : oui. La réponse indique explicitement que les extraits ne précisent pas le montant total des dividendes en 2025.
- u-tte-18#3 : **absent**, dans le contexte : oui. Le montant total distribué n'est pas mentionné dans la réponse.
- u-tte-18#4 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 7,10 milliards de dollars pour les rachats d'actions en vue de leur annulation.
- u-tte-18#5 : **absent**, dans le contexte : oui. Le montant du CFFO n'est pas mentionné dans la réponse.
- u-tte-18#6 : **absent**, dans le contexte : oui. Le taux de retour à l'actionnaire de 55 % n'est pas mentionné dans la réponse.
- supplémentaire **correct** : En 2025, la société a réalisé un programme de rachats d’actions en vue de leur annulation de 7,5 milliards de dollars.

### u-tte-19 : Comment a évolué la proportion de femmes au Conseil d’administration entre l’exercice 2025 et mars 2026, et quel changement méthodologique affecte cette comparaison ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître l'évolution de la proportion de femmes au Conseil d'administration ?

- u-tte-19#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-tte-19#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-tte-19#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-tte-20 : Comment TotalEnergies concilie-t-elle son objectif de croissance de la production d’hydrocarbures avec sa stratégie de réduction des émissions de gaz à effet de serre et de développement de l’électricité à l’horizon 2030 ?

Statut `answer`. TotalEnergies concilie sa croissance de production d'hydrocarbures (visant une augmentation d'environ 3% par an jusqu'en 2030, principalement dans le GNL) avec ses objectifs climatiques grâce à une stratégie intégrée multi-énergies reposant sur deux piliers : les hydrocarbures à bas coûts et à faibles émissions d'une part, et l'électricité d'autre part. La Compagnie met en œuvre un recentrage de son portefeuille sur des actifs à point mort bas, réduit drastiquement les émissions de ses sites opérés (visant une baisse nette de 40% des scopes 1 et 2 en 2030 par rapport à 2015, et de 80% pour le méthane par rapport à 2020), et développe massivement l'électricité (avec un objectif de production de 100-120 TWh en 2030 et une part de l'électricité passant de près de 10% de sa production d'hydrocarbures en 2025 à 20% en 2030). Ces actions permettent à TotalEnergies de viser une réduction de 25% de l'intensité carbone sur le cycle de vie de ses produits énergétiques vendus d'ici 2030 par rapport à 2015.

- u-tte-20#1 : **correct**, dans le contexte : oui. La réponse mentionne la croissance de la production d'hydrocarbures (3% par an) axée sur le GNL et des actifs à bas coûts.
- u-tte-20#2 : **correct**, dans le contexte : oui. L'objectif de -40% des émissions Scope 1+2 en 2030 par rapport à 2015 est explicitement cité.
- u-tte-20#3 : **correct**, dans le contexte : oui. La fourchette de 100 à 120 TWh pour 2030 est correctement indiquée.
- u-tte-20#4 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant des investissements bas carbone par an.
- u-tte-20#5 : **absent**, dans le contexte : oui. La réponse ne mentionne pas l'objectif de croissance globale de la production d'énergie de 4% par an.
- supplémentaire **correct** : TotalEnergies vise une réduction de 80% pour le méthane par rapport à 2020.
- supplémentaire **correct** : La part de l'électricité passe de près de 10% de sa production d'hydrocarbures en 2025 à 20% en 2030.
- supplémentaire **correct** : TotalEnergies vise une réduction de 25% de l'intensité carbone sur le cycle de vie de ses produits énergétiques vendus d'ici 2030 par rapport à 2015.

### u-sch-01 : Quel est le chiffre d’affaires de Schneider Electric en 2025 et quelle est sa croissance organique par rapport à 2024 ?

Statut `answer`. En 2025, le chiffre d'affaires consolidé de Schneider Electric s'élève à 40 152 millions d'euros (soit environ 40,2 milliards d'euros), en croissance organique de +8,9 % par rapport à 2024.

- u-sch-01#1 : **correct**, dans le contexte : oui. Le chiffre d'affaires de 40 152 M€ est explicitement mentionné dans les extraits S1, S4 et S9 pour l'année 2025.
- u-sch-01#2 : **correct**, dans le contexte : oui. La croissance organique de +8,9 % est confirmée dans les extraits S1, S2, S5 et S7 pour l'année 2025.

### u-sch-02 : Quels sont les trois piliers stratégiques et les deux fondations de la stratégie de Schneider Electric ?

Statut `answer`. La stratégie de Schneider Electric repose sur trois piliers stratégiques (le leadership technologique, la différenciation client et l'excellence opérationnelle) et deux fondations (l'humain et le développement durable).

- u-sch-02#1 : **correct**, dans le contexte : oui. Le leadership technologique est bien identifié comme l'un des trois piliers stratégiques.
- u-sch-02#2 : **correct**, dans le contexte : oui. La différenciation client est bien identifiée comme l'un des trois piliers stratégiques.
- u-sch-02#3 : **correct**, dans le contexte : oui. L'excellence opérationnelle est bien identifiée comme l'un des trois piliers stratégiques.
- u-sch-02#4 : **correct**, dans le contexte : oui. L'humain et le développement durable sont bien identifiés comme les deux fondations de la stratégie.

### u-sch-03 : Quel score Schneider Electric a-t-il obtenu à la clôture de son programme Schneider Sustainability Impact 2021-2025 ?

Statut `answer`. À la clôture de son programme Schneider Sustainability Impact 2021-2025 en 2025, Schneider Electric a obtenu un score de 8,86/10.

- u-sch-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement le score final de 8,86/10 pour l'année 2025.

### u-sch-04 : Quelle acquisition a permis à Schneider Electric de renforcer son portefeuille de solutions de refroidissement liquide pour les centres de données ?

Statut `answer`. L'acquisition de Motivair a permis à Schneider Electric de renforcer son portefeuille de solutions de refroidissement liquide pour les centres de données.

- u-sch-04#1 : **correct**, dans le contexte : oui. L'acquisition de Motivair est explicitement mentionnée dans les extraits comme ayant renforcé le portefeuille de refroidissement liquide de Schneider Electric.

### u-sch-05 : Quels sont les objectifs financiers fixés par Schneider Electric pour l'exercice 2026 ?

Statut `answer`. Pour l'exercice 2026, Schneider Electric fixe comme objectif financier une croissance organique de l'EBITA ajusté comprise entre +10 % et +15 %.

- u-sch-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement la fourchette de 10 % à 15 % pour la croissance organique de l'EBITA ajusté en 2026.
- u-sch-05#2 : **absent**, dans le contexte : oui. L'objectif de croissance organique du chiffre d'affaires n'est pas mentionné dans la réponse.
- u-sch-05#3 : **absent**, dans le contexte : oui. L'objectif d'amélioration organique de la marge d'EBITA ajusté n'est pas mentionné dans la réponse.
- u-sch-05#4 : **absent**, dans le contexte : oui. L'objectif de marge d'EBITA ajusté n'est pas mentionné dans la réponse.

### u-sch-06 : Comment Schneider Electric entend-il exploiter les données de ses équipements et de ses opérations pour développer des capacités prédictives fondées sur l’intelligence artificielle ?

Statut `answer`. Pour développer des capacités prédictives fondées sur l’intelligence artificielle, Schneider Electric s’appuie sur son Data Cube, une base de données unifiée qui intègre les données des équipements, des opérations et de l’écosystème sur l’ensemble du cycle de vie, de la conception à la maintenance. Cette approche associe l'intelligence physique et digitale pour générer des insights prédictifs et actionnables, tout en améliorant la performance en CapEx et en OpEx.

- u-sch-06#1 : **correct**, dans le contexte : oui. La réponse mentionne le Data Cube comme une base de données unifiée intégrant les données des équipements, des opérations et de l'écosystème sur l'ensemble du cycle de vie.
- u-sch-06#2 : **correct**, dans le contexte : oui. La réponse indique que l'approche associe l'intelligence physique et digitale pour développer des modèles énergétiques et industriels.
- u-sch-06#3 : **correct**, dans le contexte : oui. La réponse mentionne la génération d'insights prédictifs et actionnables ainsi que l'amélioration de la performance en CapEx et OpEx.

### u-sch-07 : Comment le Groupe adapte-t-il son organisation à la fragmentation géopolitique et aux besoins spécifiques des marchés locaux ?

Statut `partial`. Pour Schneider Electric, le Groupe s'organise autour d'un modèle multi-local et multi-pôle (Amérique du Nord, Europe, Inde, Chine) pour rééquilibrer ses activités, dupliquer la R&D, les usines et les fournisseurs, et s'appuyer sur des équipes et des dirigeants locaux. Pour Safran, face aux tensions géopolitiques, le Groupe déploie une politique de double source pour certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués. Aucune information n'est fournie pour les autres entreprises.

- u-sch-07#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement l'organisation multi-pôle (Amérique du Nord, Europe, Inde, Chine) pour s'adapter à la fragmentation.
- u-sch-07#2 : **correct**, dans le contexte : oui. La réponse mentionne le modèle multi-local pour répondre aux besoins des clients et la duplication des ressources pour la résilience.
- u-sch-07#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la simplification de l'organisation ou la rapidité de décision.
- supplémentaire **correct** : Pour Safran, face aux tensions géopolitiques, le Groupe déploie une politique de double source pour certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués.

### u-sch-08 : Quels mécanismes Schneider Electric utilise-t-il pour anticiper les conséquences des événements météorologiques extrêmes sur ses activités industrielles ?

Statut `answer`. Pour anticiper les conséquences des événements météorologiques extrêmes, Schneider Electric utilise des solutions d'adaptation technologiques, notamment des systèmes d'alerte précoce et une analyse météorologique prédictive en temps réel intégrés aux plans de continuité des activités. Le groupe s'appuie également sur une stratégie de réseau de production redondant ("Power of Two") avec des sites de secours, ainsi que sur des tours de contrôle dynamiques pour suivre le trafic et les événements logistiques en temps réel.

- u-sch-08#1 : **correct**, dans le contexte : oui. L'assistant mentionne les systèmes d'alerte précoce pour les événements météorologiques extrêmes.
- u-sch-08#2 : **correct**, dans le contexte : oui. L'assistant précise que ces systèmes sont intégrés aux plans de continuité des activités.
- u-sch-08#3 : **absent**, dans le contexte : oui. L'assistant ne mentionne pas l'analyse de scénarios ni les évaluations prospectives de vulnérabilité climatique.
- supplémentaire **correct** : Schneider Electric utilise une analyse météorologique prédictive en temps réel.
- supplémentaire **correct** : Schneider Electric s'appuie sur une stratégie de réseau de production redondant (Power of Two).
- supplémentaire **correct** : Schneider Electric utilise des tours de contrôle dynamiques pour suivre le trafic et les événements logistiques.

### u-sch-09 : Comment les performances environnementales influencent-elles la rémunération à court et à long terme du Directeur général ?

Statut `clarify`. De quelle entreprise souhaitez-vous connaître l'influence des performances environnementales sur la rémunération du Directeur général : Schneider Electric ou Safran ?

- u-sch-09#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une clarification.
- u-sch-09#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une clarification.

### u-sch-10 : Quelles mesures le Groupe met-il en œuvre pour garantir la conformité de ses activités aux réglementations internationales sur les exportations ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître les mesures mises en œuvre pour garantir la conformité aux réglementations internationales sur les exportations ?

- u-sch-10#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-10#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-sch-11 : De combien les charges de restructuration ont-elles augmenté entre 2024 et 2025, en valeur absolue et en pourcentage ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur Schneider Electric. De quelle entreprise parlez-vous ?

- u-sch-11#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-11#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-11#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-11#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-sch-12 : Comment ont évolué le goodwill et les disponibilités de trésorerie du Groupe entre le 31 décembre 2024 et le 31 décembre 2025 ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître l'évolution du goodwill et des disponibilités de trésorerie entre le 31 décembre 2024 et le 31 décembre 2025 ?

- u-sch-12#1 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur Schneider Electric.
- u-sch-12#2 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur Schneider Electric.
- u-sch-12#3 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur Schneider Electric.
- u-sch-12#4 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur Schneider Electric.
- u-sch-12#5 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur Schneider Electric.
- u-sch-12#6 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur Schneider Electric.

### u-sch-13 : Quelle est la variation du besoin en fonds de roulement en 2025 et quelles sont ses différentes composantes ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître la variation du besoin en fonds de roulement en 2025 (Schneider Electric, LVMH, Safran ou TotalEnergies) ?

- u-sch-13#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-13#2 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-13#3 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-13#4 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-sch-13#5 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.

### u-sch-14 : Quelle proportion du capital et des droits de vote de Schneider Electric est détenue par les salariés au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, l'actionnariat salarié représentait 3,3 % du capital de Schneider Electric SE et 5,9 % des droits de vote.

- u-sch-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement 3,3 % du capital au 31 décembre 2025.
- u-sch-14#2 : **correct**, dans le contexte : oui. La réponse indique correctement 5,9 % des droits de vote au 31 décembre 2025.

### u-sch-15 : Comment se décomposent les autres produits et charges financiers en 2025, et quel poste représente la charge la plus importante ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?

- u-sch-15#1 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#2 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#3 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#4 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#5 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#6 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#7 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#8 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#9 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- u-sch-15#10 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.

### u-sch-16 : Parmi les quatre marchés finaux de Schneider Electric, lequel présente les meilleures perspectives de croissance à horizon 2030, et quels investissements technologiques permettent au Groupe de se positionner sur ce marché ?

Statut `partial`. Les extraits indiquent que Schneider Electric opère sur quatre marchés finaux (Centres de données et Réseaux, Bâtiments, Industries, Infrastructures) et que l'ensemble de son marché adressable devrait croître à un taux annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030, pour dépasser environ 600 milliards d'euros d'ici à 2030. Cependant, les extraits ne précisent pas quel marché individuel présente spécifiquement les meilleures perspectives de croissance parmi les quatre.

- u-sch-16#1 : **absent**, dans le contexte : oui. L'assistant indique explicitement que les extraits ne précisent pas quel marché présente les meilleures perspectives de croissance.
- u-sch-16#2 : **absent**, dans le contexte : non. Cette information ne figure pas dans les extraits fournis.
- u-sch-16#3 : **absent**, dans le contexte : non. Cette information ne figure pas dans les extraits fournis.
- supplémentaire **correct** : Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures.
- supplémentaire **correct** : Le marché adressable de Schneider Electric devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030, pour dépasser environ 600 milliards d'euros d'ici à 2030.

### u-sch-17 : Quels objectifs environnementaux du programme Schneider Sustainability Impact 2021-2025 ont été dépassés, et lesquels n’ont pas été atteints concernant les revenus à impact positif, les émissions évitées chez les clients et les émissions des fournisseurs ?

Statut `partial`. Concernant le programme Schneider Sustainability Impact 2021-2025, l'objectif d'émissions évitées chez les clients (SSI #2, avec 862 MtCO2e) et l'objectif des émissions des fournisseurs (SSI #3, avec une réduction de 56 % pour 1 000 fournisseurs majeurs) ont été dépassés par rapport à l'ambition de 2025. En revanche, l'objectif des revenus à impact positif pour l'environnement (SSI #1) n'a pas atteint l'ambition de 2025, s'établissant à 75 %.

- u-sch-17#1 : **correct**, dans le contexte : oui. La réponse indique explicitement que l'objectif a été dépassé.
- u-sch-17#2 : **correct**, dans le contexte : oui. La valeur de 862 MtCO2e est correctement citée.
- u-sch-17#4 : **correct**, dans le contexte : oui. La réponse indique explicitement que l'objectif a été dépassé.
- u-sch-17#5 : **correct**, dans le contexte : oui. La valeur de 56 % est correctement citée.
- u-sch-17#7 : **correct**, dans le contexte : oui. La réponse indique que l'objectif n'a pas été atteint.
- u-sch-17#8 : **correct**, dans le contexte : oui. La valeur de 75 % est correctement citée.

### u-sch-18 : Comment expliquer l’écart entre l’EBITA ajusté et le résultat d’exploitation consolidé de Schneider Electric en 2025 ? Détailler les différents ajustements comptables.

Statut `partial`. En 2025, l'EBITA ajusté de Schneider Electric s'élève à 7 520 millions d'euros. Les ajustements comptables détaillés pour passer de l'EBITA ajusté au résultat d'exploitation ne sont que partiellement fournis : les autres produits et charges d'exploitation s'élèvent à -77 millions d'euros, les charges de restructuration à -287 millions d'euros, et l'amortissement et la dépréciation des actifs incorporels liés aux acquisitions à -457 millions d'euros. Le résultat d'exploitation consolidé final n'est pas fourni dans les extraits.

- u-sch-18#1 : **correct**, dans le contexte : oui. La valeur de 7 520 millions d'euros pour l'EBITA ajusté en 2025 est correctement citée.
- u-sch-18#2 : **correct**, dans le contexte : oui. La valeur de -77 millions d'euros pour les autres produits et charges d'exploitation en 2025 est correctement citée.
- u-sch-18#3 : **correct**, dans le contexte : oui. La valeur de -287 millions d'euros pour les charges de restructuration en 2025 est correctement citée.
- u-sch-18#4 : **absent**, dans le contexte : oui. L'EBITA n'est pas mentionné dans la réponse.
- u-sch-18#5 : **correct**, dans le contexte : oui. La valeur de -457 millions d'euros pour les amortissements et dépréciations des incorporels liés aux acquisitions en 2025 est correctement citée.
- u-sch-18#6 : **absent**, dans le contexte : oui. Le résultat d'exploitation n'est pas fourni dans la réponse.
- u-sch-18#7 : **absent**, dans le contexte : oui. L'écart total n'est pas calculé dans la réponse.

### u-sch-19 : Comment Schneider Electric prévoit-il de créer de la valeur pour ses actionnaires à horizon 2030, en combinant sa politique de dividendes, ses rachats d’actions et ses objectifs de performance financière ?

Statut `answer`. Maintien d'une solide notation de crédit de catégorie A. Maintien de l'attention portée au dividende progressif avec seize années consécutives de dividendes progressifs. Mise en œuvre d'un programme systématique de rachat d'actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. Croissance organique du chiffre d'affaires entre +7 % et +10 % en taux de croissance annuel composé (TCAC) pour 2026-2030. Expansion organique de +250 pb de la marge d'EBITA ajusté à moyen terme pour 2026-2030. Maintien d'un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030.

- u-sch-19#1 : **correct**, dans le contexte : oui. La réponse mentionne le maintien de l'attention portée au dividende progressif avec seize années consécutives.
- u-sch-19#2 : **correct**, dans le contexte : oui. La réponse indique correctement la fourchette de 2,5 à 3,5 milliards d'euros d'ici 2030.
- u-sch-19#3 : **correct**, dans le contexte : oui. La réponse mentionne le maintien d'une solide notation de crédit de catégorie A.
- u-sch-19#4 : **correct**, dans le contexte : oui. La réponse indique une croissance organique du chiffre d'affaires entre 7 % et 10 % en TCAC pour 2026-2030.
- u-sch-19#5 : **correct**, dans le contexte : oui. La réponse mentionne une expansion organique de 250 pb de la marge d'EBITA ajusté pour 2026-2030.
- u-sch-19#6 : **correct**, dans le contexte : oui. La réponse indique un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030.

### u-sch-20 : Quelle différence existe-t-il entre les résultats financiers de Schneider Electric présentés dans les comptes sociaux et ceux présentés dans les comptes consolidés en 2025, notamment concernant le résultat d’exploitation et le résultat financier ?

Statut `abstain`. Les extraits fournis contiennent les informations sur les comptes sociaux de Schneider Electric (notamment le résultat d'exploitation de 421 millions d'euros en 2025), mais ne fournissent pas les chiffres correspondants du résultat d'exploitation ni du résultat financier issus des comptes consolidés pour la même période.

- u-sch-20#1 : **correct**, dans le contexte : oui. L'assistant confirme le résultat d'exploitation de 421 millions d'euros pour les comptes sociaux.
- u-sch-20#2 : **absent**, dans le contexte : non. L'assistant indique explicitement ne pas avoir trouvé le chiffre pour les comptes consolidés.
- u-sch-20#3 : **absent**, dans le contexte : non. L'assistant ne mentionne pas le résultat financier des comptes sociaux.
- u-sch-20#5 : **absent**, dans le contexte : non. L'assistant ne mentionne pas le résultat financier des comptes consolidés.
- u-sch-20#6 : **absent**, dans le contexte : non. L'assistant n'aborde pas la différence de périmètre entre la holding et le groupe.

### u-saf-01 : Quel est le chiffre d'affaires ajusté de Safran en 2025 et quelle est sa progression par rapport à 2024 ?

Statut `abstain`. Les extraits fournis ne contiennent pas le chiffre d'affaires ajusté de Safran en 2025 ni sa progression par rapport à 2024 (seul le chiffre d'affaires consolidé est mentionné).

- u-saf-01#1 : **absent**, dans le contexte : oui. L'assistant a déclaré à tort que l'information n'était pas présente dans les extraits alors qu'elle y figure explicitement.
- u-saf-01#2 : **absent**, dans le contexte : oui. L'assistant a déclaré à tort que l'information n'était pas présente dans les extraits alors qu'elle y figure explicitement.
- u-saf-01#3 : **absent**, dans le contexte : non. Cette information ne figure pas dans les extraits fournis.
- supplémentaire **incorrect** : Les extraits fournis ne contiennent pas le chiffre d'affaires ajusté de Safran en 2025 ni sa progression par rapport à 2024

### u-saf-02 : Combien de moteurs LEAP Safran a-t-il livrés en 2025 ?

Statut `answer`. En 2025, Safran a livré 1 802 moteurs LEAP.

- u-saf-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de 1 802 moteurs LEAP livrés en 2025, conformément aux extraits.
- u-saf-02#2 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné la hausse de 28 % par rapport à 2024 dans sa réponse.

### u-saf-03 : Quel est le montant total des dépenses de recherche et développement de Safran en 2025 ?

Statut `abstain`. aucune affirmation vérifiée dans les extraits cités : réponse non retenue

- u-saf-03#1 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni la réponse.
- u-saf-03#2 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas fourni la réponse.

### u-saf-04 : Quelles activités de Collins Aerospace Safran a-t-il acquises en 2025 ?

Statut `answer`. En 2025, Safran a finalisé l’acquisition des activités d’actionnement et de commandes de vol de Collins Aerospace.

- u-saf-04#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement l'acquisition des activités d'actionnement et de commandes de vol de Collins Aerospace en 2025.
- u-saf-04#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le nombre de collaborateurs acquis.

### u-saf-05 : Quel est le montant du dividende par action proposé au titre de l'exercice 2025 et quelle est sa date de mise en paiement prévue ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître le montant du dividende par action au titre de l'exercice 2025 et sa date de mise en paiement (BNP Paribas, Schneider Electric ou Safran) ?

- u-saf-05#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une clarification.
- u-saf-05#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une clarification.

### u-saf-06 : Quels sont les chiffres d'affaires et les résultats opérationnels courants ajustés des trois divisions de Safran en 2024 et en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas le détail du chiffre d'affaires et du résultat opérationnel courant ajusté pour chacune des trois divisions de Safran en 2024 et 2025.

- u-saf-06#1 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.
- u-saf-06#2 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.
- u-saf-06#3 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.
- u-saf-06#4 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.
- u-saf-06#5 : **absent**, dans le contexte : oui. L'information est présente dans l'extrait S2 mais l'assistant a déclaré qu'elle n'était pas fournie.
- u-saf-06#6 : **absent**, dans le contexte : oui. L'information est présente dans l'extrait S2 mais l'assistant a déclaré qu'elle n'était pas fournie.
- u-saf-06#7 : **absent**, dans le contexte : oui. L'information est présente dans l'extrait S2 mais l'assistant a déclaré qu'elle n'était pas fournie.
- u-saf-06#8 : **absent**, dans le contexte : oui. L'information est présente dans l'extrait S2 mais l'assistant a déclaré qu'elle n'était pas fournie.
- u-saf-06#9 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.
- u-saf-06#10 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.
- u-saf-06#11 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.
- u-saf-06#12 : **absent**, dans le contexte : non. L'assistant a déclaré à tort que les informations n'étaient pas présentes alors qu'elles sont absentes de sa réponse.

### u-saf-07 : Quelle division a enregistré la plus forte augmentation en valeur absolue de son cash-flow libre entre 2024 et 2025 ?

Statut `abstain`. Les extraits ne contiennent pas d'informations sur le cash-flow libre par division pour identifier celle qui a enregistré la plus forte augmentation en valeur absolue entre 2024 et 2025.

- u-saf-07#1 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations nécessaires et n'a pas identifié la division.
- u-saf-07#2 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations nécessaires.
- u-saf-07#3 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations nécessaires.
- u-saf-07#4 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations nécessaires.
- u-saf-07#5 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations nécessaires.
- u-saf-07#6 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations nécessaires.

### u-saf-08 : Comment se répartissent les dépenses de R&D autofinancées entre les différentes divisions en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur la répartition des dépenses de R&D autofinancées entre les différentes divisions pour l'année 2025.

- u-saf-08#1 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-saf-08#3 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.
- u-saf-08#5 : **absent**, dans le contexte : non. L'information n'est pas présente dans les extraits fournis.

### u-saf-09 : Quelle part du capital et des droits de vote exerçables de Safran est détenue respectivement par l'État et les salariés au 31 décembre 2025 ?

Statut `answer`. Au 31 décembre 2025, la part du capital de Safran détenue par l'État est de 11,72 % et celle détenue par les salariés est de 8,57 %. La part des droits de vote exerçables détenue par l'État est de 18,35 % et celle détenue par les salariés est de 5,55 %.

- u-saf-09#1 : **correct**, dans le contexte : oui. La valeur de 11,72 % pour la part de l'État dans le capital au 31/12/2025 est confirmée par les extraits.
- u-saf-09#2 : **correct**, dans le contexte : oui. La valeur de 18,35 % pour la part de l'État dans les droits de vote au 31/12/2025 est confirmée par les extraits.
- u-saf-09#3 : **incorrect**, dans le contexte : oui. L'assistant indique 8,57 % pour la part des salariés dans le capital, alors que les extraits indiquent 5,55 %.
- u-saf-09#4 : **incorrect**, dans le contexte : oui. L'assistant indique 5,55 % pour la part des salariés dans les droits de vote, alors que les extraits indiquent 8,57 %.

### u-saf-10 : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?

Statut `partial`. Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018 (référence) Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024 Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025 Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025 Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025 Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025

- u-saf-10#1 : **correct**, dans le contexte : oui. La valeur de 119 352 341 tCO2eq pour 2018 est présente dans le tableau S8.
- u-saf-10#2 : **correct**, dans le contexte : oui. La valeur de 67 552 741 tCO2eq pour 2024 est présente dans le tableau S8.
- u-saf-10#3 : **correct**, dans le contexte : oui. La valeur de 77 219 205 tCO2eq pour 2025 est présente dans le tableau S8.
- u-saf-10#4 : **correct**, dans le contexte : oui. La variation de -35,3 % entre 2018 et 2025 est présente dans le tableau S8.
- u-saf-10#5 : **correct**, dans le contexte : oui. La variation de 14,3 % entre 2024 et 2025 est présente dans le tableau S8.
- supplémentaire **correct** : Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024
- supplémentaire **correct** : Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025

### u-saf-11 : Pourquoi le chiffre d'affaires consolidé de Safran en 2025 diffère-t-il de son chiffre d'affaires ajusté ?

Statut `answer`. Le passage entre le chiffre d'affaires ajusté et le chiffre d'affaires consolidé de Safran s'explique par la prise en compte des couvertures de change.

- u-saf-11#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du chiffre d'affaires consolidé.
- u-saf-11#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du chiffre d'affaires ajusté.
- u-saf-11#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur de l'écart entre les deux chiffres d'affaires.
- u-saf-11#4 : **correct**, dans le contexte : oui. La réponse explique correctement que la différence provient de la prise en compte des couvertures de change.

### u-saf-12 : Quels éléments expliquent l'écart entre le résultat opérationnel courant ajusté et le résultat opérationnel ajusté en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur Safran. De quelle entreprise parlez-vous ?

- u-saf-12#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-12#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-12#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-12#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-12#5 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-12#6 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-12#7 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-saf-12#8 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-saf-13 : Pourquoi les activités acquises auprès de Collins Aerospace sont-elles exclues du périmètre de l'État de durabilité 2025 ?

Statut `answer`. Les activités acquises auprès de Collins Aerospace sont exclues du périmètre de l'État de durabilité 2025 car elles sont en cours d'intégration dans le périmètre de consolidation des données extra-financières, et leur intégration interviendra à compter du prochain exercice après la mise en place des processus et systèmes nécessaires pour garantir la qualité et la fiabilité des données.

- u-saf-13#1 : **correct**, dans le contexte : oui. La réponse confirme que les activités acquises fin juillet 2025 sont en cours d'intégration dans le périmètre de reporting extra-financier.
- u-saf-13#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la part des effectifs du Groupe.
- u-saf-13#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la part du chiffre d'affaires du Groupe.
- u-saf-13#4 : **absent**, dans le contexte : oui. La réponse ne mentionne pas les procédés faiblement émissifs.
- u-saf-13#5 : **correct**, dans le contexte : oui. La réponse indique que l'intégration interviendra à compter du prochain exercice.

### u-saf-14 : Sur quels principes repose la politique de couverture du risque de change de Safran ?

Statut `answer`. La politique de gestion du risque de change définie par Safran repose sur trois principes : protéger la performance économique des fluctuations aléatoires du dollar US, optimiser la qualité des couvertures chaque fois que possible sans remettre en cause le premier principe, et donner de la visibilité sur le taux de change appliqué dans les comptes des sociétés du Groupe.

- u-saf-14#1 : **correct**, dans le contexte : oui. Le premier principe est explicitement cité dans la réponse.
- u-saf-14#2 : **correct**, dans le contexte : oui. Le deuxième principe est explicitement cité dans la réponse.
- u-saf-14#3 : **correct**, dans le contexte : oui. Le troisième principe est explicitement cité dans la réponse.

### u-saf-15 : Pour quelles raisons la biodiversité n'a-t-elle pas été considérée comme un enjeu matériel au sens de la CSRD ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous savoir pourquoi la biodiversité n'a pas été considérée comme un enjeu matériel ?

- u-saf-15#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-saf-15#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-saf-15#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.

### u-saf-16 : Compare les projets de centres de maintenance des moteurs LEAP à Casablanca et à Hyderabad en matière de superficie, de capacité annuelle et de calendrier opérationnel.

Statut `partial`. À Casablanca, le projet de maintenance et de réparation des moteurs LEAP disposera d'une surface industrielle de 25 000 m2, d'une capacité de maintenance de 150 moteurs par an et sera opérationnel en 2027. À Hyderabad, le centre de maintenance, réparation et révision pour les moteurs LEAP a une superficie de 45 000 m2 et une capacité annuelle de maintenance de 300 moteurs LEAP (le calendrier opérationnel n'est pas précisé pour Hyderabad).

- u-saf-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement 25 000 m2 pour Casablanca.
- u-saf-16#2 : **correct**, dans le contexte : oui. La réponse indique correctement 150 moteurs par an pour Casablanca.
- u-saf-16#3 : **correct**, dans le contexte : oui. La réponse indique correctement 2027 comme année opérationnelle pour Casablanca.
- u-saf-16#4 : **correct**, dans le contexte : oui. La réponse indique correctement 45 000 m2 pour Hyderabad.
- u-saf-16#5 : **correct**, dans le contexte : oui. La réponse indique correctement 300 moteurs par an pour Hyderabad.
- u-saf-16#6 : **incorrect**, dans le contexte : oui. L'assistant affirme que le calendrier opérationnel n'est pas précisé pour Hyderabad alors que les extraits indiquent qu'il a été inauguré en 2025.

### u-saf-17 : Quels facteurs ont conduit Safran à revoir à la hausse ses ambitions financières pour 2028 et quels sont les nouveaux objectifs de résultat opérationnel courant et de cash-flow libre cumulé ?

Statut `answer`. Safran a revu à la hausse ses ambitions pour 2028 en raison de la vigueur des activités d'après-vente pour moteurs civils, de la dynamique positive dans la défense (notamment les nouvelles commandes de Rafale), tout en tenant compte de l'impact net des droits de douane américains et de la contribution exceptionnelle française à l'impôt sur les sociétés (ainsi que des évolutions de périmètre). Les nouveaux objectifs visent un résultat opérationnel courant de 7 à 7,5 milliards d'euros d'ici 2028e et une génération de cash-flow libre cumulé sur la période 2024-2028e d'environ 21 milliards d'euros.

- u-saf-17#1 : **correct**, dans le contexte : oui. La réponse mentionne correctement la vigueur de l'après-vente moteurs civils et la dynamique de la défense.
- u-saf-17#2 : **correct**, dans le contexte : oui. La réponse indique correctement la fourchette de 7 à 7,5 milliards d'euros pour 2028.
- u-saf-17#4 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 21 milliards d'euros pour la période 2024-2028.
- supplémentaire **correct** : L'impact net des droits de douane américains et la contribution exceptionnelle française à l'impôt sur les sociétés sont pris en compte dans la révision des ambitions.
- supplémentaire **correct** : Les évolutions de périmètre sont prises en compte dans la révision des ambitions.

### u-saf-18 : Comment les activités de services contribuent-elles au modèle économique de Safran et quelle est leur importance relative dans chacune des trois divisions ?

Statut `partial`. Les activités de services de Safran s'appuient sur un après-vente solide, une base installée et des services qui prolongent la valeur sur tout le cycle de vie. Concernant l'importance relative dans les divisions, les extraits indiquent que pour la division Propulsion, les services représentent 65 % et la première monte 35 %. Pour la division Équipements & Défense, les services représentent 39 % et la première monte 61 %. En revanche, l'importance relative des services n'est pas précisée pour la troisième division (Aircraft Interiors).

- u-saf-18#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la part globale des services dans le Groupe.
- u-saf-18#2 : **correct**, dans le contexte : oui. La réponse indique correctement 65 % pour la division Propulsion.
- u-saf-18#3 : **correct**, dans le contexte : oui. La réponse indique correctement 39 % pour la division Équipements & Défense.
- u-saf-18#4 : **absent**, dans le contexte : non. La réponse indique explicitement que l'information n'est pas précisée pour la division Aircraft Interiors.

### u-saf-19 : Quels sont les principaux risques susceptibles d'affecter les perspectives financières de Safran pour 2026 et quelles hypothèses ont été retenues pour établir ces perspectives ?

Statut `answer`. Pour 2026, le principal facteur de risque identifié susceptible d'affecter les perspectives financières de Safran est la capacité de production de la chaîne d'approvisionnement. Les perspectives reposent notamment sur les hypothèses suivantes (à périmètre constant, hors Safran Passenger Innovations) : une hausse d'environ 15 % des livraisons de moteurs LEAP, une hausse d'environ 15 % du chiffre d'affaires des pièces de rechange pour moteurs civils (en dollars US), une hausse d'environ 20 % du chiffre d'affaires des services pour moteurs civils (en dollars US), ainsi qu'un cours de change spot EUR/USD de 1,15 et un taux couvert EUR/USD de 1,12.

- u-saf-19#1 : **correct**, dans le contexte : oui. Le document identifie explicitement la capacité de production de la chaîne d'approvisionnement comme le principal facteur de risque pour 2026.
- u-saf-19#2 : **correct**, dans le contexte : oui. L'hypothèse d'une hausse d'environ 15 % des livraisons de moteurs LEAP est confirmée par les extraits.
- u-saf-19#3 : **correct**, dans le contexte : oui. L'hypothèse d'une hausse d'environ 15 % du chiffre d'affaires des pièces de rechange pour moteurs civils est confirmée.
- u-saf-19#4 : **correct**, dans le contexte : oui. L'hypothèse d'une hausse d'environ 20 % du chiffre d'affaires des services pour moteurs civils est confirmée.
- u-saf-19#5 : **correct**, dans le contexte : oui. Le cours de change spot EUR/USD de 1,15 est bien mentionné comme hypothèse pour 2026.
- supplémentaire **correct** : Taux couvert EUR/USD de 1,12.
- supplémentaire **correct** : Périmètre constant hors Safran Passenger Innovations.

### u-saf-20 : Comment expliquer que les émissions absolues liées à l'utilisation des produits vendus aient augmenté entre 2024 et 2025 alors que leur intensité carbone a diminué sur la même période ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'explication sur la raison pour laquelle les émissions absolues liées à l'utilisation des produits vendus auraient augmenté entre 2024 et 2025 malgré une diminution de leur intensité carbone.

- u-saf-20#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune donnée chiffrée.
- u-saf-20#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune donnée chiffrée.
- u-saf-20#3 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune donnée chiffrée.
- u-saf-20#4 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune donnée chiffrée.
- u-saf-20#5 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune donnée chiffrée.
- u-saf-20#6 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune donnée chiffrée.
- u-saf-20#7 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune explication.
- u-saf-20#8 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a fourni aucune explication.

### u-bnp-01 : Quel est le produit net bancaire du groupe BNP Paribas en 2025 ?

Statut `answer`. Le produit net bancaire du groupe BNP Paribas en 2025 est de 51 223 millions d’euros.

- u-bnp-01#1 : **correct**, dans le contexte : oui. Le produit net bancaire du groupe BNP Paribas en 2025 est bien de 51 223 millions d'euros, comme indiqué dans les extraits S3, S4 et S7.

### u-bnp-02 : Quels sont les trois pôles opérationnels de BNP Paribas ?

Statut `answer`. Les trois pôles opérationnels de BNP Paribas sont Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS).

- u-bnp-02#1 : **correct**, dans le contexte : oui. Le pôle Corporate & Institutional Banking (CIB) est explicitement cité comme l'un des trois pôles opérationnels.
- u-bnp-02#2 : **correct**, dans le contexte : oui. Le pôle Commercial, Personal Banking & Services (CPBS) est explicitement cité comme l'un des trois pôles opérationnels.
- u-bnp-02#3 : **correct**, dans le contexte : oui. Le pôle Investment & Protection Services (IPS) est explicitement cité comme l'un des trois pôles opérationnels.

### u-bnp-03 : Quel est le ratio de levier du Groupe au 31 décembre 2025 ?

Statut `answer`. Pour BNP Paribas, le ratio de levier s'établit à 4,5 % (ou 4,48 %) au 31 décembre 2025.

- u-bnp-03#1 : **correct**, dans le contexte : oui. Le rapport indique explicitement 4,5 % au 31 décembre 2025 dans plusieurs sections (S1, S9).
- supplémentaire **correct** : Le ratio de levier s'élève à 4,48 % au 31 décembre 2025 pour BNP Paribas.

### u-bnp-04 : Qui est responsable de l'organisation et des procédures de contrôle interne du Groupe ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous savoir qui est responsable de l'organisation et des procédures de contrôle interne ?

- u-bnp-04#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question, il a demandé une précision sur l'entreprise.

### u-bnp-05 : Comment les entités d'assurance sont-elles traitées dans le périmètre prudentiel, par opposition au périmètre de consolidation comptable ?

Statut `answer`. Dans le périmètre prudentiel de BNP Paribas, les entités d’activité d’assurance (principalement BNP Paribas Cardif et certaines de ses filiales) sont mises en équivalence, alors qu'elles sont consolidées selon la méthode de l’intégration globale dans le périmètre de consolidation comptable.

- u-bnp-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les entités d'assurance sont consolidées par intégration globale dans le périmètre comptable.
- u-bnp-05#2 : **correct**, dans le contexte : oui. La réponse indique correctement que ces entités sont mises en équivalence dans le périmètre prudentiel.

### u-bnp-06 : Quel est le traitement des financements wholesale dont la durée initiale est inférieure à un mois ?

Statut `answer`. Les financements wholesale dont la durée initiale est inférieure à un mois (dits financements wholesale très court terme) sont systématiquement « stérilisés », c’est-à-dire placés en dépôts en banques centrales immédiatement disponibles de sorte qu’ils ne contribuent pas à financer l’activité de la Banque.

- u-bnp-06#1 : **correct**, dans le contexte : oui. La réponse indique qu'ils sont systématiquement stérilisés et placés en dépôts en banques centrales immédiatement disponibles.
- u-bnp-06#2 : **correct**, dans le contexte : oui. La réponse précise qu'ils ne contribuent pas à financer l'activité de la Banque.
- supplémentaire **correct** : Les financements wholesale dont la durée initiale est inférieure à un mois sont dits financements wholesale très court terme.

### u-bnp-07 : Quels sujets matériels ont été identifiés par l'analyse de double matérialité de BNP Paribas ?

Statut `answer`. L'analyse de double matérialité de BNP Paribas a permis d'identifier des impacts, risques et opportunités matériels relatifs aux effectifs du Groupe, en lien avec la conduite des affaires, en lien avec le climat, ainsi qu'en lien avec les consommateurs et utilisateurs finaux.

- u-bnp-07#1 : **correct**, dans le contexte : oui. L'assistant mentionne explicitement le climat comme sujet matériel identifié.
- u-bnp-07#2 : **correct**, dans le contexte : oui. L'assistant mentionne explicitement les effectifs du Groupe comme sujet matériel identifié.
- u-bnp-07#3 : **correct**, dans le contexte : oui. L'assistant mentionne explicitement les consommateurs et utilisateurs finaux comme sujet matériel identifié.
- u-bnp-07#4 : **correct**, dans le contexte : oui. L'assistant mentionne explicitement la conduite des affaires comme sujet matériel identifié.

### u-bnp-08 : Pourquoi la volatilité générée par la comptabilisation à la juste valeur de certains actifs de l'Assurance est-elle transférée dans les Autres activités ?

Statut `answer`. La volatilité générée par la comptabilisation à la juste valeur de certains actifs de l'Assurance est transférée dans les « Autres activités » afin de ne pas perturber la continuité dans la lecture de la performance financière des différents métiers et de présenter un résultat de l'assurance reflétant la performance opérationnelle et intrinsèque (technique et financière).

- u-bnp-08#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que ce transfert permet de présenter un résultat de l'assurance reflétant la performance opérationnelle et intrinsèque (technique et financière).
- supplémentaire **correct** : La volatilité est transférée dans les Autres activités afin de ne pas perturber la continuité dans la lecture de la performance financière des différents métiers.

### u-bnp-09 : Dans la gestion du risque de liquidité, quelles sont les responsabilités respectives des fonctions RISK et Finance & Strategy ?

Statut `answer`. Dans le cadre de la gestion du risque de liquidité chez BNP Paribas, la fonction RISK participe aux Comités ALM Treasury Groupe et locaux, surveille la mise en œuvre par l'ALM Treasury des décisions de ces comités, et exerce un contrôle de deuxième niveau en revoyant les modèles et indicateurs de risque (dont les tests de résistance de liquidité) tout en surveillant les indicateurs de risque et le respect des seuils. La fonction Finance & Strategy est responsable de la production des indicateurs de liquidité réglementaires et des indicateurs internes de pilotage, surveille la cohérence de ces indicateurs internes avec les objectifs du Comité ALM Treasury Groupe, et participe aux Comités ALM Treasury Groupe et locaux.

- u-bnp-09#1 : **correct**, dans le contexte : oui. La réponse mentionne correctement le contrôle de second niveau, la revue des modèles et indicateurs, et le suivi des seuils par la fonction RISK.
- u-bnp-09#2 : **correct**, dans le contexte : oui. La réponse identifie correctement la responsabilité de Finance & Strategy dans la production des indicateurs et le suivi de leur cohérence.
- supplémentaire **correct** : La fonction RISK participe aux Comités ALM Treasury Groupe et locaux.
- supplémentaire **correct** : La fonction Finance & Strategy participe aux Comités ALM Treasury Groupe et locaux.

### u-bnp-10 : Quel est le résultat avant impôt de Global Banking en 2025 et quelle est son évolution par rapport à 2024 ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur BNP Paribas. De quelle entreprise parlez-vous ?

- u-bnp-10#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en demandant des précisions sur l'entreprise, alors que celle-ci était explicitement mentionnée dans le contexte.
- u-bnp-10#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en demandant des précisions sur l'entreprise, alors que celle-ci était explicitement mentionnée dans le contexte.

### u-bnp-11 : Quel est le montant des financements wholesale à moyen et long termes libellés en dollars américains au 31 décembre 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur BNP Paribas. De quelle entreprise parlez-vous ?

- u-bnp-11#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en prétendant que la société n'était pas précisée, alors qu'elle était explicitement mentionnée dans la consigne.

### u-bnp-12 : Quel est le montant total des factures fournisseurs de BNP Paribas SA dont le terme est échu à la clôture de l'exercice 2025, et quel pourcentage des achats représente-t-il ?

Statut `answer`. À la clôture de l'exercice 2025, le montant total des factures fournisseurs de BNP Paribas SA dont le terme est échu (pour 1 jour et plus) est de 46 millions d'euros TTC, ce qui représente 0,79 % du montant total des achats TTC de l'exercice.

- u-bnp-12#1 : **correct**, dans le contexte : oui. Le montant de 46 millions d'euros est explicitement indiqué dans le tableau des factures fournisseurs échues de BNP Paribas SA au 31 décembre 2025.
- u-bnp-12#2 : **correct**, dans le contexte : oui. Le pourcentage de 0,79 % est explicitement indiqué dans le tableau des factures fournisseurs échues de BNP Paribas SA au 31 décembre 2025.

### u-bnp-13 : À partir de quelle date les entités d'AXA Investment Managers sont-elles consolidées, sous quelle structure les activités de gestion d'actifs ont-elles ensuite été regroupées et quel a été l'effet de périmètre principalement lié à cette acquisition sur le ratio CET1 ?

Statut `answer`. Les entités d'AXA Investment Managers sont consolidées par intégration globale depuis le 1er juillet 2025. Leurs activités ont été regroupées avec celles de BNP Paribas AM et de BNP Paribas REIM au sein d'une structure unifiée détenue par BNP Paribas Cardif (et opérant sous la marque BNP Paribas Asset Management). L'effet de périmètre principalement lié à cette acquisition sur le ratio CET1 est de - 40 pb.

- u-bnp-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement la date de consolidation au 1er juillet 2025.
- u-bnp-13#2 : **correct**, dans le contexte : oui. La réponse mentionne le regroupement sous une structure détenue par BNP Paribas Cardif, effectif au 31 décembre 2025.
- u-bnp-13#3 : **correct**, dans le contexte : oui. La réponse indique correctement l'impact de -40 pb sur le ratio CET1.
- supplémentaire **correct** : Les activités opèrent sous la marque BNP Paribas Asset Management.

### u-bnp-14 : Quelle est la différence entre la rentabilité des fonds propres tangibles réalisée en 2025 et l'objectif fixé pour 2026 ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur BNP Paribas. De quelle entreprise parlez-vous ?

- u-bnp-14#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-bnp-14#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- u-bnp-14#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### u-bnp-15 : De combien l'encours total des financements wholesale à moyen et long termes a-t-il augmenté entre fin 2024 et fin 2025, et quel montant de nouvelles ressources wholesale à moyen et long termes a été levé sur les marchés en 2025 ?

Statut `answer`. Entre fin 2024 et fin 2025, l'encours de financement wholesale moyen et long terme de BNP Paribas a augmenté de 17,2 milliards d'euros (passant de 246,4 milliards d'euros au 31 décembre 2024 à 263,6 milliards d'euros au 31 décembre 2025). Le montant des ressources wholesale levées par le Groupe sur les marchés au cours de l'année 2025 dont la durée de vie initiale est supérieure à un an a atteint 82,9 milliards d'euros.

- u-bnp-15#1 : **correct**, dans le contexte : oui. La réponse indique correctement 246,4 milliards d'euros pour fin 2024.
- u-bnp-15#2 : **correct**, dans le contexte : oui. La réponse indique correctement 263,6 milliards d'euros pour fin 2025.
- u-bnp-15#3 : **correct**, dans le contexte : oui. Le calcul 263,6 - 246,4 = 17,2 milliards d'euros est exact.
- u-bnp-15#4 : **correct**, dans le contexte : oui. La réponse mentionne correctement 82,9 milliards d'euros pour les ressources levées en 2025.

### u-bnp-16 : Quelle instance valide le plan de vigilance de BNP Paribas et quelle instance valide le rapport sur le contrôle interne ?

Statut `answer`. Le Conseil d’administration du Groupe est responsable de la validation du plan de vigilance de BNP Paribas, tandis que le rapport sur le contrôle interne est validé par le Conseil d’administration.

- u-bnp-16#1 : **correct**, dans le contexte : oui. L'extrait S2 confirme explicitement que le Conseil d'administration du Groupe est responsable de la validation du plan de vigilance.
- u-bnp-16#2 : **correct**, dans le contexte : oui. L'extrait S1 indique que le rapport sur le contrôle interne est validé par le Conseil d'administration.
- u-bnp-16#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le rôle du CGEN dans la revue du plan de vigilance.

### u-bnp-17 : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?

Statut `partial`. Pour BNP Paribas en 2025, le résultat net part du Groupe est de 12 225 millions d'euros. Le résultat net consolidé total et le résultat net des comptes sociaux de BNP Paribas SA ne sont pas fournis dans les extraits.

- u-bnp-17#1 : **absent**, dans le contexte : non. Le résultat net consolidé total n'est pas mentionné dans la réponse.
- u-bnp-17#2 : **correct**, dans le contexte : oui. La réponse indique correctement le résultat net part du Groupe de 12 225 millions d'euros.
- u-bnp-17#3 : **absent**, dans le contexte : non. Le résultat net des comptes sociaux n'est pas mentionné dans la réponse.

### u-bnp-18 : Comment le ratio CET1 a-t-il évolué entre décembre 2024 et décembre 2025, puis entre septembre 2025 et décembre 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur BNP Paribas. De quelle entreprise parlez-vous ?

- u-bnp-18#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-bnp-18#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-bnp-18#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-bnp-19 : Quel a été le résultat net part du Groupe effectivement réalisé sur l'ensemble de l'exercice 2026 ?

Statut `abstain`. Les extraits fournis contiennent des informations sur l'exercice 2025 mais ne fournissent aucune donnée concernant le résultat net part du Groupe effectivement réalisé pour l'exercice 2026.


### u-bnp-20 : Quel pourcentage de votes favorables a été obtenu lors du vote sur le dividende 2025 à l'Assemblée générale du 12 mai 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le pourcentage de votes favorables obtenu lors du vote sur le dividende 2025 à l'Assemblée générale (ils mentionnent seulement que l'Assemblée générale du 12 mai 2026 doit se prononcer sur le dividende pour BNP Paribas).


### u-lvmh-01 : Quel est le chiffre d'affaires de LVMH en 2025 et quelle est son évolution par rapport à 2024 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le chiffre d'affaires de LVMH en 2025 ni sur son évolution par rapport à 2024.

- u-lvmh-01#1 : **absent**, dans le contexte : non. Le chiffre d'affaires consolidé de LVMH pour 2025 n'est pas présent dans les extraits fournis.
- u-lvmh-01#2 : **absent**, dans le contexte : non. Le chiffre d'affaires consolidé de LVMH pour 2024 n'est pas présent dans les extraits fournis.
- u-lvmh-01#3 : **absent**, dans le contexte : non. La variation publiée du chiffre d'affaires n'est pas présente dans les extraits fournis.
- u-lvmh-01#4 : **absent**, dans le contexte : non. La variation organique du chiffre d'affaires n'est pas présente dans les extraits fournis.

### u-lvmh-02 : Quel est le résultat net part du Groupe en 2025 ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître le résultat net part du Groupe en 2025 (BNP Paribas, Schneider Electric, Safran ou LVMH) ?

- u-lvmh-02#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question, il a demandé une précision sur l'entreprise.
- u-lvmh-02#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-02#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-lvmh-03 : Quelle participation Diageo détient-il dans Moët Hennessy ?

Statut `answer`. Diageo détient une participation de 34 % dans Moët Hennessy.

- u-lvmh-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement la participation de 34 % de Diageo dans Moët Hennessy, confirmée par les extraits.

### u-lvmh-04 : Combien d'ateliers de fabrication de produits finis de maroquinerie Louis Vuitton possède-t-il en 2025 et comment sont-ils répartis géographiquement ?

Statut `answer`. En 2025, Louis Vuitton compte vingt-neuf ateliers de fabrication de produits finis de maroquinerie, répartis entre dix-huit en France, quatre en Espagne, quatre aux États-Unis et trois en Italie.

- u-lvmh-04#1 : **correct**, dans le contexte : oui. L'extrait S1 indique explicitement que Louis Vuitton compte vingt-neuf ateliers de fabrication de produits finis de maroquinerie en 2025.
- u-lvmh-04#2 : **correct**, dans le contexte : oui. L'extrait S1 précise que dix-huit de ces ateliers sont situés en France.
- u-lvmh-04#3 : **correct**, dans le contexte : oui. L'extrait S1 précise que quatre de ces ateliers sont situés en Espagne.
- u-lvmh-04#4 : **correct**, dans le contexte : oui. L'extrait S1 précise que quatre de ces ateliers sont situés aux États-Unis.
- u-lvmh-04#5 : **correct**, dans le contexte : oui. L'extrait S1 précise que trois de ces ateliers sont situés en Italie.

### u-lvmh-05 : Quels sont les trois comités constitués au sein du Conseil d'administration de LVMH ?

Statut `answer`. Les trois comités spécialisés institués au sein du Conseil d'administration de LVMH sont le Comité d'audit de la performance, le Comité des rémunérations et le Comité durabilité et gouvernance.

- u-lvmh-05#1 : **correct**, dans le contexte : oui. Le Comité d'audit de la performance est explicitement cité dans l'extrait S1.
- u-lvmh-05#2 : **correct**, dans le contexte : oui. Le Comité des rémunérations est explicitement cité dans l'extrait S1.
- u-lvmh-05#3 : **correct**, dans le contexte : oui. Le Comité durabilité et gouvernance est explicitement cité dans l'extrait S1.

### u-lvmh-06 : Quel groupe d'activités a enregistré la plus forte croissance organique de ses ventes en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise dont vous souhaitez connaître le groupe d'activités ayant enregistré la plus forte croissance organique des ventes en 2025 (plusieurs entreprises sont couvertes par les documents : Safran, LVMH, Schneider Electric). Veuillez préciser l'entreprise concernée.

- u-lvmh-06#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en demandant des précisions, donc le fait est absent.

### u-lvmh-07 : Comment la marge opérationnelle de l'activité Vins et Spiritueux a-t-elle évolué entre 2023 et 2025 ?

Statut `answer`. Entre 2023 et 2025, le taux de marge opérationnelle de l'activité Vins et Spiritueux de LVMH est passé de 31,9 % en 2023 à 23,1 % en 2024, puis à 19,0 % en 2025.

- u-lvmh-07#1 : **correct**, dans le contexte : oui. La réponse indique correctement 31,9 % pour 2023.
- u-lvmh-07#2 : **correct**, dans le contexte : oui. La réponse indique correctement 23,1 % pour 2024.
- u-lvmh-07#3 : **correct**, dans le contexte : oui. La réponse indique correctement 19,0 % pour 2025.

### u-lvmh-08 : Quelle zone géographique possède le plus grand nombre de boutiques LVMH au 31 décembre 2025 ?

Statut `answer`. La zone géographique possédant le plus grand nombre de boutiques LVMH au 31 décembre 2025 est l'Asie (hors Japon) avec 1 905 boutiques.

- u-lvmh-08#1 : **correct**, dans le contexte : oui. La réponse identifie correctement l'Asie (hors Japon) comme la zone avec le plus grand nombre de boutiques (1 905) au 31 décembre 2025.
- supplémentaire **correct** : Au 31 décembre 2025, le nombre de boutiques LVMH en Europe (hors France) est de 1 255.
- supplémentaire **correct** : Au 31 décembre 2025, le nombre de boutiques LVMH aux États-Unis est de 1 232.
- supplémentaire **correct** : Au 31 décembre 2025, le nombre de boutiques LVMH en France est de 539.
- supplémentaire **correct** : Au 31 décembre 2025, le nombre de boutiques LVMH au Japon est de 520.
- supplémentaire **correct** : Au 31 décembre 2025, le nombre de boutiques LVMH dans les autres marchés est de 832.

### u-lvmh-09 : Comment la part de marché de Hennessy dans les expéditions de cognac a-t-elle évolué entre 2023 et 2025 ?

Statut `partial`. La part de marché en volume des expéditions au départ de Cognac de Hennessy s'établit à 48 % en 2025, après avoir baissé de 5,7 points en 2025, et était de 54 % en 2024. Les extraits ne fournissent pas la part de marché pour l'année 2023.

- u-lvmh-09#1 : **absent**, dans le contexte : non. L'assistant indique explicitement que les extraits ne fournissent pas la part de marché pour 2023, alors que cette information n'est pas présente dans les extraits fournis.
- u-lvmh-09#2 : **correct**, dans le contexte : oui. L'assistant indique correctement une part de marché de 54 % pour 2024.
- u-lvmh-09#3 : **correct**, dans le contexte : oui. L'assistant indique correctement une part de marché de 48 % pour 2025.
- supplémentaire **correct** : La part de marché volumes expéditions départ Cognac de Hennessy est en baisse de 5,7 points en 2025

### u-lvmh-10 : Quels sont les résultats obtenus en 2025 concernant la réduction des émissions de GES des scopes 1 et 2 et du scope 3, et quels sont les objectifs correspondants pour 2030 ?

Statut `clarify`. La question ne précise pas l'entreprise dont vous souhaitez connaître les résultats et les objectifs (Schneider Electric ou TotalEnergies).

- u-lvmh-10#1 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur LVMH.
- u-lvmh-10#2 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur LVMH.
- u-lvmh-10#3 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur LVMH.
- u-lvmh-10#4 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur LVMH.
- u-lvmh-10#5 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur LVMH.
- u-lvmh-10#6 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse sur LVMH.

### u-lvmh-11 : Quelle est la différence entre le résultat net consolidé et le résultat net part du Groupe en 2025, en termes de montant ?

Statut `clarify`. De quelle entreprise souhaitez-vous connaître la différence entre le résultat net consolidé et le résultat net part du Groupe en 2025 ?

- u-lvmh-11#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-lvmh-11#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- u-lvmh-11#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.

### u-lvmh-12 : Quels facteurs expliquent l'écart entre la variation publiée et la variation organique des ventes de LVMH en 2025 ?

Statut `abstain`. Les extraits fournis présentent les variations publiées et organiques des ventes de LVMH pour 2025, mais n'expliquent pas les facteurs justifiant l'écart entre ces deux variations.

- u-lvmh-12#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre à la question.
- u-lvmh-12#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre à la question.
- u-lvmh-12#3 : **absent**, dans le contexte : non. L'information sur l'effet des parités monétaires n'est pas présente dans les extraits fournis.
- u-lvmh-12#4 : **absent**, dans le contexte : non. L'information sur les devises concernées n'est pas présente dans les extraits fournis.
- u-lvmh-12#5 : **absent**, dans le contexte : non. L'information sur l'effet de périmètre n'est pas présente dans les extraits fournis.

### u-lvmh-13 : Quelle est la différence entre l'évolution des prélèvements d'eau pour les besoins agricoles et celle pour les besoins process en 2025, par rapport à 2019 ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?

- u-lvmh-13#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en demandant de préciser l'entreprise.
- u-lvmh-13#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en demandant de préciser l'entreprise.
- u-lvmh-13#3 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en demandant de préciser l'entreprise.
- u-lvmh-13#4 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en demandant de préciser l'entreprise.

### u-lvmh-14 : Quels risques sont classés comme critiques dans la cartographie des risques de LVMH et quelles mesures sont mises en place pour gérer le risque de change ?

Statut `partial`. L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif.

- u-lvmh-14#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas les risques critiques listés dans la cartographie.
- u-lvmh-14#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas les risques critiques listés dans la cartographie.
- u-lvmh-14#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas les risques critiques listés dans la cartographie.
- u-lvmh-14#4 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le risque de change comme étant classé critique dans la cartographie.
- u-lvmh-14#5 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la stratégie centralisée, la séparation des fonctions ou les comités de gouvernance pour la gestion du change.
- supplémentaire **correct** : L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme.
- supplémentaire **correct** : Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais.
- supplémentaire **correct** : Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif.

### u-lvmh-15 : Quelles Maisons présentent des actifs incorporels dont la valeur comptable est proche de leur valeur recouvrable, et quelle serait la dépréciation en cas de hausse d'un point du taux d'actualisation après impôt ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?

- u-lvmh-15#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-lvmh-15#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.
- u-lvmh-15#3 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.

### u-lvmh-16 : Comment expliquer l'augmentation du cash flow disponible d'exploitation en 2025 malgré la diminution du résultat opérationnel courant ?

Statut `clarify`. De quelle entreprise souhaitez-vous connaître l'explication de l'augmentation du cash flow disponible d'exploitation en 2025 ?

- u-lvmh-16#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-16#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-16#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-16#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-lvmh-16#5 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-lvmh-16#6 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.
- u-lvmh-16#7 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question.

### u-lvmh-17 : Quel groupe d'activités a le plus contribué à la diminution du résultat opérationnel courant de LVMH entre 2024 et 2025, en valeur absolue ?

Statut `answer`. Le groupe d'activités Mode et Maroquinerie est celui qui a le plus contribué à la diminution du résultat opérationnel courant de LVMH entre 2024 et 2025, en valeur absolue, avec une baisse de 2 021 millions d'euros.

- u-lvmh-17#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement Mode et Maroquinerie comme le groupe ayant le plus contribué à la baisse du ROC.
- u-lvmh-17#2 : **correct**, dans le contexte : oui. La valeur de 15 230 M€ pour 2024 est correctement citée.
- u-lvmh-17#3 : **correct**, dans le contexte : oui. La valeur de 13 209 M€ pour 2025 est correctement citée.
- u-lvmh-17#4 : **correct**, dans le contexte : oui. Le calcul de la baisse (15 230 - 13 209 = 2 021 M€) est exact.
- supplémentaire **correct** : Le résultat opérationnel courant de Vins et Spiritueux est de 1 356 millions d'euros en 2024 et 1 016 millions d'euros en 2025.
- supplémentaire **correct** : La diminution du résultat opérationnel courant pour Vins et Spiritueux est de 340 millions d'euros.
- supplémentaire **correct** : Le résultat opérationnel courant de Montres et Joaillerie est de 1 546 millions d'euros en 2024 et 1 514 millions d'euros en 2025.
- supplémentaire **correct** : La diminution du résultat opérationnel courant pour Montres et Joaillerie est de 32 millions d'euros.

### u-lvmh-18 : Quel est le chiffre d'affaires par salarié des activités Mode et Maroquinerie et Distribution sélective en 2025, en utilisant les effectifs au 31 décembre ?

Statut `partial`. Le chiffre d'affaires 2025 de l'activité Mode et Maroquinerie est de 37 770 millions d'euros. L'effectif au 31 décembre 2025 de l'activité Mode et Maroquinerie est de 72 795 salariés. Le chiffre d'affaires 2025 de l'activité Distribution sélective est de 18 348 millions d'euros. L'effectif au 31 décembre 2025 de l'activité Distribution sélective est de 59 416 salariés.

- u-lvmh-18#1 : **absent**, dans le contexte : oui. L'assistant fournit les données brutes (CA et effectifs) mais ne calcule pas le chiffre d'affaires par salarié demandé.
- u-lvmh-18#2 : **absent**, dans le contexte : oui. L'assistant fournit les données brutes (CA et effectifs) mais ne calcule pas le chiffre d'affaires par salarié demandé.
- supplémentaire **correct** : Le chiffre d'affaires 2025 de l'activité Mode et Maroquinerie est de 37 770 millions d'euros.
- supplémentaire **correct** : L'effectif au 31 décembre 2025 de l'activité Mode et Maroquinerie est de 72 795 salariés.
- supplémentaire **correct** : Le chiffre d'affaires 2025 de l'activité Distribution sélective est de 18 348 millions d'euros.
- supplémentaire **correct** : L'effectif au 31 décembre 2025 de l'activité Distribution sélective est de 59 416 salariés.

### u-lvmh-19 : Comment la dette financière nette de LVMH a-t-elle évolué entre 2024 et 2025, et de quelles ressources le Groupe dispose-t-il pour couvrir son risque de liquidité ?

Statut `answer`. La dette financière nette de LVMH s'élève à 6,9 milliards d'euros à fin 2025 contre 9,2 milliards un an auparavant, soit une diminution de 2,4 milliards d'euros. Pour couvrir son risque de liquidité, le Groupe dispose de 13,5 milliards d'euros de trésorerie et équivalents et placements financiers (dont le montant de dette financière à moins d'un an avant prise en compte des instruments dérivés, soit 7,9 milliards d'euros, est inférieur) ainsi que de lignes de crédit confirmées non tirées pour un montant de 10,8 milliards d'euros au niveau de ses holdings. Il bénéficie également d'un accès à une base d'investisseurs diversifiée, de financements à long terme et de bonnes relations bancaires.

- u-lvmh-19#1 : **correct**, dans le contexte : oui. La réponse indique 9,2 milliards d'euros pour 2024, ce qui correspond à la valeur arrondie de 9228 M€.
- u-lvmh-19#2 : **correct**, dans le contexte : oui. La réponse indique 6,9 milliards d'euros pour 2025, ce qui correspond à la valeur arrondie de 6857 M€.
- u-lvmh-19#3 : **correct**, dans le contexte : oui. La réponse mentionne une diminution de 2,4 milliards d'euros, cohérente avec le calcul (6,857 - 9,228 = -2,371).
- u-lvmh-19#4 : **absent**, dans le contexte : oui. Le ratio dette nette / capitaux propres pour 2024 n'est pas mentionné dans la réponse.
- u-lvmh-19#5 : **absent**, dans le contexte : oui. Le ratio dette nette / capitaux propres pour 2025 n'est pas mentionné dans la réponse.
- u-lvmh-19#6 : **correct**, dans le contexte : oui. La réponse indique 13,5 milliards d'euros pour la trésorerie et équivalents.
- u-lvmh-19#7 : **correct**, dans le contexte : oui. La réponse indique 10,8 milliards d'euros pour les lignes de crédit confirmées non tirées.
- supplémentaire **correct** : Le montant de dette financière à moins d'un an avant prise en compte des instruments dérivés est de 7,9 milliards d'euros.
- énoncé non prouvé par le contexte : À fin décembre 2025, la dette financière nette s'élève à 6,9 milliards d'euros contre 13,3 % du total des capitaux propres, contre 13,3 % à fin 2024.

### u-lvmh-20 : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?

Statut `partial`. Entre 2023 et 2025, les ventes des Vins et Spiritueux sont passées de 6 602 millions d’euros à 5 358 millions d’euros. Le taux de marge opérationnelle est passé de 31,9 % en 2023 à 19,0 % en 2025. La part de marché en volume de LVMH pour le champagne (source CIVC) est passée de 36,8 % en 2023 à 41,9 % en 2025 pour la France, et de 49,0 % en 2023 à 48,1 % en 2025 pour l'export (pour un total de 48,7 % en 2023 et 47,9 % en 2025). Les extraits ne fournissent pas d'informations sur les difficultés anticipées pour 2026.

- u-lvmh-20#1 : **correct**, dans le contexte : oui. La valeur de 6 602 millions d'euros pour 2023 est correctement citée.
- u-lvmh-20#2 : **absent**, dans le contexte : oui. La valeur pour 2024 n'est pas mentionnée dans la réponse.
- u-lvmh-20#3 : **correct**, dans le contexte : oui. La valeur de 5 358 millions d'euros pour 2025 est correctement citée.
- u-lvmh-20#4 : **correct**, dans le contexte : oui. Le taux de 31,9 % pour 2023 est correctement cité.
- u-lvmh-20#5 : **absent**, dans le contexte : oui. Le taux pour 2024 n'est pas mentionné dans la réponse.
- u-lvmh-20#6 : **correct**, dans le contexte : oui. Le taux de 19,0 % pour 2025 est correctement cité.
- u-lvmh-20#7 : **incorrect**, dans le contexte : oui. La réponse attribue à tort des parts de marché du champagne à LVMH (36,8 %) qui ne correspondent pas aux faits de référence (22,9 %).
- u-lvmh-20#8 : **incorrect**, dans le contexte : oui. La réponse ne mentionne pas la valeur correcte de 22,6 % pour 2024.
- u-lvmh-20#9 : **incorrect**, dans le contexte : oui. La réponse attribue à tort une part de marché de 41,9 % pour 2025, alors que le fait de référence est 22,1 %.
- u-lvmh-20#10 : **incorrect**, dans le contexte : oui. La réponse présente la part de marché de Hennessy comme étant celle du champagne.
- u-lvmh-20#11 : **absent**, dans le contexte : oui. La valeur pour 2024 n'est pas mentionnée.
- u-lvmh-20#12 : **incorrect**, dans le contexte : oui. La réponse présente la part de marché de Hennessy comme étant celle du champagne.
- u-lvmh-20#13 : **absent**, dans le contexte : oui. La réponse indique explicitement qu'elle ne fournit pas d'informations sur les difficultés 2026.
- u-lvmh-20#14 : **absent**, dans le contexte : oui. La réponse indique explicitement qu'elle ne fournit pas d'informations sur les difficultés 2026.
- u-lvmh-20#15 : **absent**, dans le contexte : oui. La réponse indique explicitement qu'elle ne fournit pas d'informations sur les difficultés 2026.

