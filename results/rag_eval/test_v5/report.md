# Évaluation RAG : run `test_v5`

Générateur `gemini-3.5-flash-lite`, juge `gemini-3.1-flash-lite` (version de prompt v3), top 10. 100 questions. IC 95 % par bootstrap (10000 tirages, graine 0).
Annotations : référence de développement validée par l'utilisateur, **non intégralement vérifiée par un humain**.
Juge : métriques indicatives tant que la relecture humaine des jugements n'est pas faite.

## Métriques

| Métrique | Valeur |
|---|---|
| Correctness (faits) | 92% [86% ; 98%] (n = 66) |
| Correctness (questions) | 85% [76% ; 92%] (n = 66) |
| Completeness (questions A, abstention = 0) | 70% [61% ; 79%] (n = 72) |
| Completeness (questions répondues) | 78% [70% ; 85%] (n = 66) |
| Faithfulness | 98% [94% ; 100%] (n = 68) |
| Affirmations rejetées par le code | 1% |
| Answer Relevancy | 88% [80% ; 93%] (n = 68) |
| Citation Recall | 99% [97% ; 100%] (n = 68) |
| Citation Precision | 91% [83% ; 97%] (n = 68) |
| Affirmations supplémentaires fausses / non vérifiables | 1 / 0 |
| Abstention Recall (U) | 90% [75% ; 100%] (n = 20) |
| Abstention Precision | 75% [58% ; 92%] (n = 24) |
| Réponses inventées sur U | 2 |
| Abstentions sur A / partial sur A | 6 / 12 |
| Clarifications justifiées / non justifiées / mauvaise société | 8 / 0 / 0 |
| Page Hit@10 / Page Recall@10 (A, couple société-page) | 91% / 75% |
| Faits requis dont une page de preuve est récupérée (A) | 88% |
| Page Hit@10 / Recall@10 avec les pages des fichiers de questions (définition des benchmarks retrieval) | — / — |
| Faits requis présents dans le contexte (juge) | 88% |
| Latence totale P50 / P95 (hors attente du limiteur, hors 1re question) | 7 178 / 17 621 ms |
| Recherche P50 / P95 | 3 006 / 6 955 ms |
| LLM P50 / P95 | 3 604 / 12 111 ms |
| Tokens génération (entrée / sortie, total) | 772 771 / 32 729 |
| Tokens juge (entrée / sortie, total) | 807 293 / 46 871 |
| Verdicts oubliés par le juge | 8 |
| Diagnostic : valeur présente dans la réponse mais fait non correct selon le juge | 3 sur 68 |

Pages : une page compte seulement si le chunk vient de la bonne société (couple société-page). Page Recall@10 = moyenne par question de |pages de référence couvertes| / |pages de référence|, pages dédupliquées, comme `eval/metrics.py`. Pages de référence = pages de preuve des faits requis (Hit : tous les faits). K = 10 chunks transmis au générateur.

## Par jeu de questions

| Métrique | jeu de test indépendant |
|---|---|
| Questions (A / U) | 100 (80 / 20) |
| Correctness (faits) | 92% [86% ; 98%] (n = 66) |
| Correctness (questions) | 85% [76% ; 92%] (n = 66) |
| Completeness (A, abstention = 0) | 70% [61% ; 79%] (n = 72) |
| Completeness (répondues) | 78% [70% ; 85%] (n = 66) |
| Faithfulness | 98% [94% ; 100%] (n = 68) |
| Answer Relevancy | 88% [80% ; 93%] (n = 68) |
| Citation Recall | 99% [97% ; 100%] (n = 68) |
| Citation Precision | 91% [83% ; 97%] (n = 68) |
| Abstention Recall (U) | 90% [75% ; 100%] (n = 20) |
| Abstention Precision | 75% [58% ; 92%] (n = 24) |
| Abstentions / partial sur A | 6 / 12 |
| Clarifications justifiées / non justifiées | 8 / 0 |
| Page Hit@10 / Page Recall@10 | 91% / 75% |
| Faits requis dans le contexte (juge) | 88% |
| Latence P50 (ms) | 7 218 |

Petits effectifs (surtout U et clarifications) : comparer les IC, pas seulement les valeurs.

## Par catégorie de question

| Métrique | factuel | tableau | contexte | multi-hop | non classées |
|---|---|---|---|---|---|
| Questions (A / U) | 21 (21 / 0) | 21 (21 / 0) | 23 (23 / 0) | 15 (15 / 0) | 20 (0 / 20) |
| Correctness (faits) | 94% [80% ; 100%] (n = 18) | 85% [62% ; 100%] (n = 16) | 100% [100% ; 100%] (n = 19) | 90% [78% ; 100%] (n = 13) | — (n = 0) |
| Correctness (questions) | 94% [83% ; 100%] (n = 18) | 62% [38% ; 88%] (n = 16) | 100% [100% ; 100%] (n = 19) | 77% [54% ; 100%] (n = 13) | — (n = 0) |
| Completeness (A, abstention = 0) | 90% [75% ; 100%] (n = 18) | 54% [35% ; 73%] (n = 19) | 83% [69% ; 94%] (n = 20) | 63% [44% ; 81%] (n = 15) | — (n = 0) |
| Completeness (répondues) | 90% [75% ; 100%] (n = 18) | 65% [45% ; 82%] (n = 16) | 86% [74% ; 96%] (n = 19) | 74% [60% ; 88%] (n = 13) | — (n = 0) |
| Faithfulness | 94% [83% ; 100%] (n = 18) | 97% [92% ; 100%] (n = 16) | 100% [100% ; 100%] (n = 19) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 2) |
| Answer Relevancy | 97% [92% ; 100%] (n = 18) | 69% [50% ; 88%] (n = 16) | 100% [100% ; 100%] (n = 19) | 85% [73% ; 96%] (n = 13) | 50% [0% ; 100%] (n = 2) |
| Citation Recall | 97% [90% ; 100%] (n = 18) | 98% [93% ; 100%] (n = 16) | 100% [100% ; 100%] (n = 19) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 2) |
| Citation Precision | 81% [59% ; 100%] (n = 18) | 93% [83% ; 100%] (n = 16) | 97% [92% ; 100%] (n = 19) | 86% [74% ; 97%] (n = 13) | 100% [100% ; 100%] (n = 2) |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — (n = 0) | — (n = 0) | 90% [75% ; 100%] (n = 20) |
| Abstention Precision | — (n = 0) | 0% [0% ; 0%] (n = 3) | 0% [0% ; 0%] (n = 1) | 0% [0% ; 0%] (n = 2) | 100% [100% ; 100%] (n = 18) |
| Abstentions / partial sur A | 0 / 1 | 3 / 6 | 1 / 0 | 2 / 5 | 0 / 0 |
| Clarifications justifiées / non justifiées | 3 / 0 | 2 / 0 | 3 / 0 | 0 / 0 | 0 / 0 |
| Page Hit@10 / Page Recall@10 | 100% / 85% | 81% / 64% | 87% / 82% | 100% / 68% | — / — |
| Faits requis dans le contexte (juge) | 94% | 80% | 93% | 90% | — |
| Latence P50 (ms) | 4 414 | 7 710 | 5 692 | 7 619 | 11 814 |

Catégories : questions utilisateur de LVMH, Safran, Schneider et TotalEnergies (20 par catégorie, toutes avec réponse). « non classées » = questions Claude, questions utilisateur BNP et les 22 questions sans réponse. Effectifs de 20 : tendances seulement.

## Détail par question

| id | attendu | statut | faits corrects / faux / absents | suppl. fausses | requis dans le contexte | fidélité | catégorie |
|---|---|---|---|---|---|---|---|
| t-bnp-01 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 0/1 | succès |
| t-bnp-02 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| t-bnp-03 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 7/7 | succès |
| t-bnp-04 | answer | partial | 0 / 0 / 3 | 0 | 0/3 | 2/2 | retrieval probable (oracle non lancé) |
| t-bnp-05 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-bnp-06 | answer | partial | 0 / 0 / 3 | 0 | 0/3 | 5/6 | retrieval probable (oracle non lancé) |
| t-bnp-07 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 5/5 | génération : omission ou abstention à tort |
| t-bnp-08 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-bnp-09 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-bnp-10 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| t-bnp-11 | answer | partial | 2 / 0 / 2 | 0 | 2/4 | 3/3 | retrieval probable (oracle non lancé) |
| t-bnp-12 | answer | partial | 5 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-bnp-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-bnp-14 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 5/5 | succès |
| t-bnp-15 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| t-bnp-16 | answer | clarify | 0 / 0 / 1 | 0 | 0/1 | — | clarification justifiée |
| t-bnp-17 | abstain | partial | 0 / 0 / 0 | 0 | 0/0 | 6/6 | échec sur U |
| t-bnp-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-bnp-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-bnp-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| t-lvmh-02 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-lvmh-03 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| t-lvmh-04 | answer | answer | 6 / 0 / 0 | 0 | 4/4 | 4/4 | succès |
| t-lvmh-05 | answer | answer | 1 / 1 / 2 | 0 | 3/3 | 3/3 | génération : erreur de valeur |
| t-lvmh-06 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 3/3 | succès |
| t-lvmh-07 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 3/3 | succès |
| t-lvmh-08 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 1/1 | succès |
| t-lvmh-09 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| t-lvmh-10 | answer | answer | 1 / 2 / 2 | 0 | 3/3 | 2/2 | génération : erreur de valeur |
| t-lvmh-11 | answer | answer | 3 / 1 / 2 | 0 | 3/4 | 2/2 | retrieval probable (oracle non lancé) |
| t-lvmh-12 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| t-lvmh-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-lvmh-14 | answer | partial | 0 / 0 / 2 | 0 | 0/2 | 1/1 | retrieval probable (oracle non lancé) |
| t-lvmh-15 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| t-lvmh-16 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| t-lvmh-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-01 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-saf-02 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 1/1 | succès |
| t-saf-03 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-saf-04 | answer | partial | 2 / 0 / 2 | 0 | 2/4 | 5/5 | retrieval probable (oracle non lancé) |
| t-saf-05 | answer | abstain | 0 / 0 / 4 | 0 | 4/4 | — | génération : omission ou abstention à tort |
| t-saf-06 | answer | abstain | 0 / 0 / 3 | 0 | 3/3 | — | génération : omission ou abstention à tort |
| t-saf-07 | answer | answer | 4 / 0 / 0 | 0 | 3/3 | 8/8 | succès |
| t-saf-08 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-saf-09 | answer | abstain | 0 / 0 / 2 | 0 | 0/2 | — | retrieval probable (oracle non lancé) |
| t-saf-10 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| t-saf-11 | answer | partial | 1 / 0 / 2 | 0 | 3/3 | 5/5 | génération : omission ou abstention à tort |
| t-saf-12 | answer | abstain | 0 / 0 / 3 | 0 | 3/3 | — | génération : omission ou abstention à tort |
| t-saf-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 5/5 | succès |
| t-saf-14 | answer | answer | 0 / 2 / 2 | 0 | 2/2 | 3/3 | génération : erreur de valeur |
| t-saf-15 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| t-saf-16 | answer | clarify | 0 / 0 / 2 | 0 | 0/2 | — | clarification justifiée |
| t-saf-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| t-sch-02 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-sch-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| t-sch-04 | answer | partial | 2 / 1 / 1 | 0 | 3/3 | 6/6 | génération : erreur de valeur |
| t-sch-05 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 1/1 | succès |
| t-sch-06 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-sch-07 | answer | answer | 4 / 0 / 0 | 0 | 2/2 | 7/7 | succès |
| t-sch-08 | answer | answer | 1 / 0 / 2 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| t-sch-09 | answer | answer | 1 / 0 / 2 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| t-sch-10 | answer | abstain | 0 / 0 / 4 | 0 | 2/4 | — | retrieval probable (oracle non lancé) |
| t-sch-11 | answer | partial | 5 / 0 / 0 | 0 | 4/4 | 5/5 | succès |
| t-sch-12 | answer | partial | 2 / 0 / 1 | 0 | 3/3 | 4/4 | génération : omission ou abstention à tort |
| t-sch-13 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| t-sch-14 | answer | answer | 2 / 0 / 1 | 0 | 2/2 | 4/4 | génération : omission ou abstention à tort |
| t-sch-15 | answer | clarify | 0 / 0 / 2 | 0 | 0/2 | — | clarification justifiée |
| t-sch-16 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| t-sch-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-tte-01 | answer | partial | 1 / 0 / 1 | 0 | 1/2 | 2/2 | retrieval probable (oracle non lancé) |
| t-tte-02 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-tte-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| t-tte-04 | answer | answer | 0 / 3 / 2 | 1 | 2/2 | 2/3 | génération : erreur de valeur |
| t-tte-05 | answer | partial | 3 / 0 / 2 | 0 | 5/5 | 9/9 | génération : omission ou abstention à tort |
| t-tte-06 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 4/4 | succès |
| t-tte-07 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| t-tte-08 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 5/5 | génération : omission ou abstention à tort |
| t-tte-09 | answer | answer | 4 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| t-tte-10 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-tte-11 | answer | answer | 3 / 1 / 1 | 0 | 4/4 | 2/2 | génération : erreur de valeur |
| t-tte-12 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 4/4 | succès |
| t-tte-13 | answer | abstain | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| t-tte-14 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-tte-15 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 6/6 | succès |
| t-tte-16 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 4/4 | succès |
| t-tte-17 | abstain | partial | 0 / 0 / 0 | 0 | 0/0 | 2/2 | échec sur U |
| t-tte-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-tte-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-tte-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |

## Réponses et jugements

### t-bnp-01 : Quel montant BNP Paribas a-t-il cotisé en 2025 pour la retraite supplémentaire de son Directeur Général délégué Yann Gérardin ?

Statut `answer`. BNP Paribas a cotisé 5 040 euros en 2025 pour le régime de retraite supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO]) de son Directeur Général délégué Yann Gérardin.

- t-bnp-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 5 040 euros versé en 2025 pour Yann Gérardin.
- t-bnp-01#2 : **correct**, dans le contexte : oui. La réponse précise qu'il s'agit d'un dispositif à cotisations définies (PERO).
- énoncé non prouvé par le contexte : BNP Paribas a cotisé 5 040 euros en 2025 au titre du dispositif de retraite supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO]) pour Yann Gérardin, Directeur Général délégué.

### t-bnp-02 : À partir de quel montant le Directeur Général de BNP Paribas doit-il obtenir le feu vert du Conseil d'administration pour investir ou désinvestir ?

Statut `answer`. Le Directeur Général de BNP Paribas doit présenter pour accord préalable au Conseil d'administration toutes les décisions d'investissement ou de désinvestissement (hors opérations de portefeuille) ainsi que tout projet de prise ou de cession de participations (hors opérations de portefeuille) d'un montant supérieur à 250 millions d'euros.

- t-bnp-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le seuil de 250 millions d'euros pour les décisions d'investissement ou de désinvestissement hors opérations de portefeuille.
- t-bnp-02#2 : **correct**, dans le contexte : oui. La réponse précise correctement que ce seuil s'applique également aux projets de prise ou de cession de participations hors opérations de portefeuille.

### t-bnp-03 : En quoi consiste le parcours de formation Conduct Journey de BNP Paribas : combien de modules compte-t-il et sur quelle durée ?

Statut `answer`. Le parcours de formation Conduct Journey de BNP Paribas intègre les sujets abordés dans le Code de conduite et développe les règles fondamentales ainsi que les comportements attendus en matière de conduite, de détection et de traitement des cas d'inconduite. Il s'étale sur deux ans avec un rythme biennal, et comprend 13 modules répartis sur cette période (pour une durée totale de 3 heures en e-learning).

- t-bnp-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement que le parcours comprend 13 modules.
- t-bnp-03#2 : **correct**, dans le contexte : oui. La réponse précise correctement que le parcours s'étale sur deux ans avec un rythme biennal.
- t-bnp-03#3 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné que les nouveaux collaborateurs suivent systématiquement l'ensemble des modules.
- supplémentaire **correct** : pour une durée totale de 3 heures en e-learning

### t-bnp-04 : Chez BNP Paribas, quel membre du Conseil d'administration a touché la rémunération d'administrateur la plus élevée au titre de 2025, et de combien a-t-elle progressé sur un an ?

Statut `partial`. Les extraits indiquent le montant global de la rémunération liée au mandat d’administrateur versée à l’ensemble des membres du Conseil d’administration (1 945 342 euros en 2025, contre 1 850 000 euros en 2024), mais ne fournissent pas le détail nominatif permettant de savoir quel membre a touché la rémunération la plus élevée ni sa progression sur un an.

- t-bnp-04#1 : **absent**, dans le contexte : non. L'assistant indique ne pas avoir trouvé le détail nominatif des rémunérations des administrateurs.
- t-bnp-04#2 : **absent**, dans le contexte : non. L'assistant indique ne pas avoir trouvé le détail nominatif des rémunérations des administrateurs.
- t-bnp-04#3 : **absent**, dans le contexte : non. L'assistant indique ne pas avoir trouvé le détail nominatif des rémunérations des administrateurs.
- supplémentaire **correct** : Le montant global de la rémunération liée au mandat d’administrateur versée à l’ensemble des membres du Conseil d’administration en 2025 s’élève à 1 945 342 euros.
- supplémentaire **correct** : Ce montant était de 1 850 000 euros en 2024.

### t-bnp-05 : Dans l'assurance, quel serait l'effet net sur le résultat de BNP Paribas d'une hausse de 10 % des marchés actions à fin 2025, et comment cette sensibilité se compare-t-elle à celle de fin 2024 ?

Statut `answer`. À fin 2025, une hausse de 10 % du marché des actions dans l'activité d'assurance entraîne un effet net positif de 120 millions d'euros sur le résultat (composé d'un effet de 1 474 millions d'euros relatif aux placements et de (1 354) millions d'euros relatif aux contrats d'assurance). À fin 2024, cet effet net était de 64 millions d'euros (composé de 1 310 millions d'euros relatif aux placements et de (1 246) millions d'euros relatif aux contrats d'assurance).

- t-bnp-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'effet net de 120 millions d'euros pour 2025.
- t-bnp-05#2 : **correct**, dans le contexte : oui. La réponse indique correctement l'effet net de 64 millions d'euros pour 2024.
- supplémentaire **correct** : L'effet de 120 millions d'euros est composé de 1 474 millions d'euros relatif aux placements et de (1 354) millions d'euros relatif aux contrats d'assurance.
- supplémentaire **correct** : L'effet de 64 millions d'euros est composé de 1 310 millions d'euros relatif aux placements et de (1 246) millions d'euros relatif aux contrats d'assurance.

### t-bnp-06 : Pour le groupe BGL BNP Paribas, de combien les actifs pondérés liés au risque opérationnel ont-ils augmenté entre fin 2024 et fin 2025, et où s'établit le total des actifs pondérés à fin 2025 ?

Statut `partial`. Les actifs pondérés spécifiques au titre des risques opérationnels s’élèvent à 112 milliards d’euros au 31 décembre 2025 Les actifs pondérés spécifiques au titre des risques opérationnels s’élèvent à 65 milliards d’euros au 31 décembre 2024 112-65=47 Le montant total des actifs pondérés du Groupe au 31 décembre 2025 s’élève à 779,5 milliards d’euros Les actifs pondérés liés au risque opérationnel ont augmenté de 47 milliards d'euros entre fin 2024 et fin 2025 pour le Groupe BNP Paribas

- t-bnp-06#1 : **absent**, dans le contexte : non. Les extraits ne contiennent pas les données spécifiques au groupe BGL BNP Paribas.
- t-bnp-06#2 : **absent**, dans le contexte : non. Les extraits ne contiennent pas les données spécifiques au groupe BGL BNP Paribas.
- t-bnp-06#3 : **absent**, dans le contexte : non. Les extraits ne contiennent pas les données spécifiques au groupe BGL BNP Paribas.
- t-bnp-06#4 : **absent**, dans le contexte : non. Les extraits ne contiennent pas les données spécifiques au groupe BGL BNP Paribas.
- supplémentaire **correct** : Les actifs pondérés spécifiques au titre des risques opérationnels s’élèvent à 112 milliards d’euros au 31 décembre 2025 pour le Groupe BNP Paribas
- supplémentaire **correct** : Les actifs pondérés spécifiques au titre des risques opérationnels s’élèvent à 65 milliards d’euros au 31 décembre 2024 pour le Groupe BNP Paribas
- supplémentaire **correct** : Le montant total des actifs pondérés du Groupe BNP Paribas au 31 décembre 2025 s’élève à 779,5 milliards d’euros
- énoncé non prouvé par le contexte : La question porte sur le groupe BGL BNP Paribas.

### t-bnp-07 : Comment BNP Paribas vérifie-t-il que les conventions dites « libres » conclues avec ses dirigeants, ses administrateurs ou leurs proches respectent bien des conditions normales ?

Statut `answer`. BNP Paribas vérifie que les conventions dites libres respectent bien des conditions normales grâce à une procédure mise en place par le Conseil d'administration. La Banque revoit annuellement la liste de ces conventions conclues avec les administrateurs, le Président, le Directeur Général, les Directeurs Généraux délégués, les personnes physiques qui leur sont liées, leurs sociétés patrimoniales ou les personnes morales dans lesquelles ils ont un intérêt. La Compliance s'assure que ces conventions portent bien sur des opérations courantes et conclues à des conditions normales, établit un rapport adressé au Secrétaire du Conseil d'administration, et un rapport est soumis chaque année au CGEN qui en avise le Conseil d'administration.

- t-bnp-07#1 : **correct**, dans le contexte : oui. La réponse mentionne la revue annuelle de la liste des conventions et le rôle de la Compliance pour vérifier leur caractère courant et normal.
- t-bnp-07#2 : **absent**, dans le contexte : oui. La réponse omet de mentionner spécifiquement la déclaration des personnes morales liées et le contrôle approfondi par les risques pour ce volet.
- t-bnp-07#3 : **correct**, dans le contexte : oui. La réponse indique qu'un rapport est soumis chaque année au CGEN qui en avise le Conseil d'administration.
- supplémentaire **correct** : La Compliance établit un rapport adressé au Secrétaire du Conseil d'administration.

### t-bnp-08 : Que fait BNP Paribas des bénéfices dégagés par ses filiales, et dans quel but ?

Statut `answer`. La politique générale du Groupe BNP Paribas prévoit que l’intégralité du bénéfice distribuable, y compris le résultat distribuable accumulé et mis en réserve de chaque entité, soit distribuée. Cette redistribution a pour but de garantir que le capital reste centralisé au niveau de BNP Paribas SA et de contribuer à réduire le risque de change.

- t-bnp-08#1 : **correct**, dans le contexte : oui. La réponse indique que l'intégralité du bénéfice distribuable, y compris les réserves, est distribuée par chaque entité.
- t-bnp-08#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que le but est de garder le capital centralisé au niveau de BNP Paribas SA.
- t-bnp-08#3 : **correct**, dans le contexte : oui. La réponse mentionne que cette politique contribue à réduire le risque de change.
- t-bnp-08#4 : **absent**, dans le contexte : oui. La réponse ne mentionne pas que les exceptions sont étudiées au cas par cas.

### t-bnp-09 : Dans quel cas l'épargne logement (CEL et PEL) oblige-t-elle BNP Paribas à passer une provision, et comment celle-ci est-elle calculée entre les différentes générations de contrats ?

Statut `answer`. Une provision est constituée lorsque la somme algébrique de la mesure des engagements futurs sur la phase d'épargne et sur la phase de crédit d'une même génération de contrats traduit une situation potentiellement défavorable pour BNP Paribas SA (ou le Groupe). Les engagements futurs de chaque génération – les PEL de même taux à l'ouverture formant une génération, et les CEL formant, pour leur ensemble, une génération – sont mesurés par actualisation des résultats potentiels futurs associés aux encours en risque de la génération considérée, sans compensation entre les générations.

- t-bnp-09#1 : **correct**, dans le contexte : oui. La réponse indique correctement que la provision est constituée lorsque la somme des engagements futurs (épargne et crédit) d'une génération est défavorable.
- t-bnp-09#2 : **correct**, dans le contexte : oui. La réponse précise explicitement qu'il n'y a pas de compensation entre les générations.
- t-bnp-09#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la rubrique comptable spécifique où la provision est enregistrée.
- supplémentaire **correct** : Les engagements futurs sont mesurés par actualisation des résultats potentiels futurs associés aux encours en risque de la génération considérée.

### t-bnp-10 : Fin 2025, BNP Paribas a engagé le rachat d'un acteur de la location longue durée de véhicules : lequel, quelle taille aurait le nouvel ensemble et quand l'opération doit-elle être bouclée ?

Statut `answer`. Fin décembre 2025, Arval (filiale de BNP Paribas) est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition d'Athlon, un fournisseur de flotte et de solutions de mobilité. Le nouvel ensemble permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules. La finalisation de l'acquisition à 100 % est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies.

- t-bnp-10#1 : **correct**, dans le contexte : oui. La réponse identifie correctement la cible (Athlon), l'acquéreur (Arval), le vendeur (Mercedes-Benz Group) et la période (décembre 2025).
- t-bnp-10#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement la taille du nouvel ensemble (près de 2,3 millions de véhicules).
- t-bnp-10#3 : **correct**, dans le contexte : oui. La réponse indique correctement que la finalisation est attendue courant 2026.

### t-bnp-11 : Le métier qui porte l'essentiel du risque de marché de BNP Paribas a-t-il vu son produit net bancaire progresser en 2025, et quel poids a-t-il dans les revenus du Groupe ?

Statut `partial`. Global Markets, le métier de BNP Paribas qui porte l'essentiel du risque de marché, représentait 19% des revenus du Groupe en 2025. Les extraits ne précisent pas si son produit net bancaire a progressé en 2025.

- t-bnp-11#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement Global Markets comme le métier portant l'essentiel du risque de marché.
- t-bnp-11#2 : **absent**, dans le contexte : non. La valeur du produit net bancaire de Global Markets en 2025 n'est pas présente dans les extraits fournis.
- t-bnp-11#3 : **absent**, dans le contexte : non. L'évolution du produit net bancaire de Global Markets n'est pas présente dans les extraits fournis.
- t-bnp-11#4 : **correct**, dans le contexte : oui. L'assistant indique correctement que Global Markets représente 19 % des revenus du Groupe en 2025.
- supplémentaire **correct** : Les extraits ne précisent pas si son produit net bancaire a progressé en 2025.

### t-bnp-12 : Les rémunérations versées aux administrateurs de BNP Paribas au titre de 2025 ont-elles consommé toute la nouvelle enveloppe annuelle proposée aux actionnaires cette année-là ? Quelle part en ont-elles utilisée ?

Statut `partial`. Le montant de la rémunération liée au mandat d’administrateur versée à l’ensemble des membres du Conseil d’administration en 2025 s’élève à 1 945 342 euros. L'augmentation de l'enveloppe de rémunération des administrateurs proposée à l'Assemblée Générale du 13 mai 2025 était de 1,85 million d'euros à 2 millions d'euros.

- t-bnp-12#1 : **correct**, dans le contexte : oui. Le montant de 1 945 342 euros est explicitement mentionné dans les extraits S1 et S6.
- t-bnp-12#2 : **correct**, dans le contexte : oui. L'extrait S2 confirme que l'augmentation de l'enveloppe à 2 millions d'euros a été proposée à l'AG du 13 mai 2025.
- t-bnp-12#3 : **correct**, dans le contexte : oui. Le calcul (1 945 342 / 2 000 000) * 100 donne 97,2671 %, ce qui correspond à environ 97,3 %.
- t-bnp-12#4 : **correct**, dans le contexte : oui. La différence entre 2 000 000 et 1 945 342 est bien de 54 658 euros.
- t-bnp-12#5 : **correct**, dans le contexte : oui. L'extrait S3 confirme que le montant global est fixé par l'Assemblée Générale conformément à la loi.

### t-bnp-13 : Quel taux de coussin de fonds propres contracyclique s'appliquait à la banque fin 2025, et à quel niveau est-il attendu un an plus tard ?

Statut `answer`. Fin 2025, le taux de coussin de fonds propres contracyclique de BNP Paribas est de 0,74 %, et il est attendu à environ 0,82 % au 31 décembre 2026.

- t-bnp-13#1 : **correct**, dans le contexte : oui. Le taux de 0,74 % au 31 décembre 2025 est explicitement mentionné dans les extraits S1, S2, S3, S4, S6 et S9.
- t-bnp-13#2 : **correct**, dans le contexte : oui. Le taux attendu de 0,82 % au 31 décembre 2026 est explicitement mentionné dans les extraits S1, S4, S6 et S8.

### t-bnp-14 : Selon le ratio interne de la banque, quelle part de ses actifs éligibles à la Taxonomie européenne était alignée à fin 2025, et quel encours cela représente-t-il ?

Statut `answer`. Au 31 décembre 2025, selon le ratio interne du Groupe BNP Paribas, la part des actifs alignés aux critères clés de performance environnementale dans l'ensemble des actifs éligibles s'élève à 12,79 % (ou 12,8 %), pour un encours total d'actifs alignés de 35 632 millions d'euros.

- t-bnp-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement 12,79 % comme part des actifs alignés dans les actifs éligibles au 31/12/2025.
- t-bnp-14#2 : **correct**, dans le contexte : oui. La réponse indique correctement 35 632 millions d'euros comme encours total des actifs alignés au 31/12/2025.
- t-bnp-14#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant total des actifs éligibles (278 486 M€).
- supplémentaire **correct** : Au 31 décembre 2025, les encours alignés aux critères clés de performance sur les 6 objectifs environnementaux européens représentaient 12,8 % des encours du Groupe éligibles.
- supplémentaire **correct** : Total des actifs alignés à la Taxonomie pour les expositions vis-à-vis des entreprises européennes et sûretés obtenues par saisie au 31 décembre 2025 : 7 819 millions d'euros.
- supplémentaire **correct** : Total des actifs alignés à la Taxonomie pour les expositions vis-à-vis des ménages EU au 31 décembre 2025 : 27 813 millions d'euros.
- supplémentaire **correct** : TOTAL DES EXPOSITIONS - Total des actifs alignés à la Taxonomie au 31 décembre 2025 : 35 632 millions d'euros.
- supplémentaire **correct** : TOTAL DES EXPOSITIONS - Part des actifs alignés sur l’ensemble des actifs éligibles au 31 décembre 2025 : 12,79 %.

### t-bnp-15 : Quels administrateurs ont quitté le Conseil à l'occasion de l'assemblée générale de 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- t-bnp-15#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en déclarant ne pas savoir de quelle entreprise il s'agissait.
- t-bnp-15#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en déclarant ne pas savoir de quelle entreprise il s'agissait.

### t-bnp-16 : Combien de missions d'audit interne ont été menées en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : TotalEnergies. De quelle entreprise parlez-vous ?

- t-bnp-16#1 : **absent**, dans le contexte : non. L'assistant n'a pas trouvé l'information dans les documents fournis pour BNP Paribas et a répondu par une demande de précision.
- t-bnp-16#2 : **absent**, dans le contexte : non. L'information est absente de la réponse.
- supplémentaire **correct** : La question ne précise pas l'entreprise.
- supplémentaire **correct** : Documents où des éléments ont été trouvés : TotalEnergies.

### t-bnp-17 : Quel score de Net Promoter Score les banques commerciales de BNP Paribas ont-elles obtenu en 2025 ?

Statut `partial`. En 2025, le score NPS des banques commerciales de BNP Paribas est en hausse pour un tiers d'entre elles et pour la moitié d'entre elles auprès des clients mass-affluent. En banque privée, le NPS se maintient au-dessus du marché dans les trois entités, avec 2 à 20 points d'écart avec le marché (10 à 24 points d'écart pour les clients mass-affluent). Le chiffre exact du score NPS n'est pas fourni.

- supplémentaire **correct** : le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass‑affluent
- supplémentaire **correct** : en banque privée, le NPS se maintient au‑dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL‑BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart auprès des clients mass‑affluent)

### t-bnp-18 : Quel loyer annuel BNP Paribas paie-t-il pour son siège du boulevard des Italiens à Paris ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'information sur le loyer annuel payé par BNP Paribas pour son siège du boulevard des Italiens à Paris.


### t-bnp-19 : Combien de cartes bancaires BNP Paribas avait-il en circulation en France fin 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de cartes bancaires que BNP Paribas avait en circulation en France fin 2025.


### t-bnp-20 : Quel budget BNP Paribas consacre-t-il à son partenariat avec le tournoi de Roland-Garros ?

Statut `abstain`. Les extraits fournis ne mentionnent pas le budget consacré par BNP Paribas à son partenariat avec le tournoi de Roland-Garros.


### t-lvmh-01 : Depuis début 2025, quelle fonction Alexandre Arnault exerce-t-il au sein de LVMH ?

Statut `answer`. Depuis février 2025, Alexandre Arnault exerce la fonction de Directeur général délégué de la Division Vins et Spiritueux, Moët Hennessy au sein de LVMH, et il est également Administrateur de LVMH.

- t-lvmh-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement la fonction de Directeur général délégué de la Division Vins et Spiritueux (Moët Hennessy) depuis février 2025.
- supplémentaire **correct** : Alexandre Arnault exerce également la fonction d'Administrateur au sein de LVMH.

### t-lvmh-02 : Pour ses montres et sa joaillerie, à quelle échéance LVMH veut-il que la totalité de l'or utilisé provienne d'un approvisionnement responsable ?

Statut `answer`. Pour ses montres et sa joaillerie, LVMH vise un approvisionnement en or responsable à hauteur de 100 % d'ici à 2026.

- t-lvmh-02#1 : **correct**, dans le contexte : oui. La réponse indique explicitement l'échéance de 2026 pour le groupe d'activités Montres et Joaillerie.
- t-lvmh-02#2 : **correct**, dans le contexte : oui. La réponse mentionne l'objectif de 100 % pour l'approvisionnement en or responsable.
- t-lvmh-02#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la certification RJC des fournisseurs et affineurs comme étant incluse dans l'objectif.
- supplémentaire **correct** : Le groupe d'activités Montres et Joaillerie s'est doté d'objectifs LIFE 360 majeurs à l'horizon 2026, incluant l'approvisionnement en or responsable à hauteur de 100 % des volumes.

### t-lvmh-03 : Chez LVMH, qu'est-ce que Moët Hennessy s'est engagé à faire d'ici 2026 pour éviter que l'alcool ne touche les mineurs ?

Statut `answer`. D'ici 2026, Moët Hennessy s'est engagé à atteindre 100 % des nouvelles étiquettes conformes (hors marchés domestiques) comprenant un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs, et à faire en sorte qu'aucun public mineur ne soit ciblé par ses publicités.

- t-lvmh-03#1 : **correct**, dans le contexte : oui. La réponse mentionne l'engagement d'atteindre 100 % des nouvelles étiquettes conformes d'ici 2026 (hors marchés domestiques) avec un logo ou message de prévention.
- t-lvmh-03#2 : **correct**, dans le contexte : oui. La réponse indique explicitement que Moët Hennessy s'engage à ce qu'aucun public mineur ne soit ciblé par ses publicités d'ici 2026.
- t-lvmh-03#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas l'objectif de formation des collaborateurs permanents marketing et communication.

### t-lvmh-04 : En 2025, LVMH a-t-il allégé sa dette à court terme ? De combien ont reculé la dette à moins d'un an et les titres de créances négociables ?

Statut `answer`. En 2025, LVMH a allégé sa dette à court terme. La dette à moins d'un an est passée de 10 851 millions d'euros en 2024 à 7 925 millions d'euros en 2025 (soit un recul de 2 926 millions d'euros) et les titres de créances négociables à court terme sont passés de 7 190 millions d'euros en 2024 à 5 439 millions d'euros en 2025 (soit un recul de 1 751 millions d'euros).

- t-lvmh-04#1 : **correct**, dans le contexte : oui. La valeur de 7 925 millions d'euros est explicitement mentionnée dans le tableau S7 pour la dette financière à moins d'un an en 2025.
- t-lvmh-04#2 : **correct**, dans le contexte : oui. La valeur de 10 851 millions d'euros est explicitement mentionnée dans le tableau S7 pour la dette financière à moins d'un an en 2024.
- t-lvmh-04#3 : **correct**, dans le contexte : oui. La valeur de 5 439 millions d'euros est explicitement mentionnée dans le tableau S7 pour les titres de créances négociables à court terme en 2025.
- t-lvmh-04#4 : **correct**, dans le contexte : oui. La valeur de 7 190 millions d'euros est explicitement mentionnée dans le tableau S7 pour les titres de créances négociables à court terme en 2024.
- t-lvmh-04#5 : **correct**, dans le contexte : oui. Le calcul 10 851 - 7 925 = 2 926 millions d'euros est exact.
- t-lvmh-04#6 : **correct**, dans le contexte : oui. Le calcul 7 190 - 5 439 = 1 751 millions d'euros est exact.

### t-lvmh-05 : Dans les emballages remis aux clients par LVMH en 2025, quel tonnage de plastique a été utilisé, quelle part en était recyclée et quelle activité en concentre le plus ?

Statut `answer`. En 2025, la quantité de plastique vierge d'origine fossile dans les emballages clients de LVMH était de 7 401 tonnes, et le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique atteignait 49 % du poids. Le groupe d'activités Parfums et Cosmétiques concentre le plus l'utilisation de plastique dans les emballages clients.

- t-lvmh-05#1 : **absent**, dans le contexte : oui. La réponse indique la quantité de plastique vierge d'origine fossile (7 401 tonnes), mais ne mentionne pas le poids total de plastique utilisé.
- t-lvmh-05#2 : **incorrect**, dans le contexte : oui. La réponse indique 49 % pour le verre et le plastique combinés, alors que le fait de référence demande la part de plastique recyclé uniquement.
- t-lvmh-05#3 : **correct**, dans le contexte : oui. La réponse identifie correctement le groupe d'activités Parfums et Cosmétiques comme le plus gros utilisateur de plastique.
- supplémentaire **correct** : En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients est de 7 401 tonnes.
- supplémentaire **correct** : En 2025, le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % du poids.

### t-lvmh-06 : Quelle branche de LVMH a consommé le plus d'énergie en 2025, et laquelle a le plus fortement réduit sa consommation par rapport à 2024 ?

Statut `answer`. En 2025, la branche de LVMH qui a consommé le plus d'énergie est Mode et Maroquinerie avec 640 552 MWh. Celle qui a le plus fortement réduit sa consommation par rapport à 2024 est Vins et Spiritueux avec une baisse de - 10 % (passant de 240 757 MWh à 217 142 MWh).

- t-lvmh-06#1 : **correct**, dans le contexte : oui. La réponse identifie correctement Mode et Maroquinerie comme la branche ayant la plus forte consommation.
- t-lvmh-06#2 : **correct**, dans le contexte : oui. La valeur de 640 552 MWh est correctement attribuée à la branche Mode et Maroquinerie pour 2025.
- t-lvmh-06#3 : **correct**, dans le contexte : oui. La réponse identifie correctement Vins et Spiritueux comme la branche ayant la plus forte baisse.
- t-lvmh-06#4 : **correct**, dans le contexte : oui. La baisse de -10 % pour Vins et Spiritueux est correctement citée.

### t-lvmh-07 : Au Conseil de LVMH, qui veille sur l'information de durabilité et sa certification, et en quoi consiste concrètement ce rôle ?

Statut `answer`. Au sein du Conseil d'administration de LVMH, c'est le Comité d'audit de la performance qui veille sur le suivi de l'élaboration et du contrôle de l'information en matière de durabilité et sur sa certification. Ses missions consistent concrètement à suivre le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que le processus pour déterminer les informations à publier conformément à la réglementation, présenter au Conseil d'administration le compte rendu de la mission de certification des informations en matière de durabilité, et vérifier l'indépendance du cabinet en charge de cette certification tout en suivant sa réalisation.

- t-lvmh-07#1 : **correct**, dans le contexte : oui. La réponse identifie correctement le Comité d'audit de la performance comme l'organe en charge de ces missions au sein du Conseil d'administration.
- t-lvmh-07#2 : **correct**, dans le contexte : oui. La réponse mentionne le suivi du processus d'élaboration, de contrôle et de détermination des informations à publier.
- t-lvmh-07#3 : **correct**, dans le contexte : oui. La réponse indique que le comité présente au Conseil le compte rendu de la mission de certification.
- t-lvmh-07#4 : **correct**, dans le contexte : oui. La réponse précise que le comité vérifie l'indépendance du cabinet et suit la réalisation de la mission.
- t-lvmh-07#5 : **absent**, dans le contexte : oui. Cette mission spécifique n'est pas mentionnée dans la réponse.

### t-lvmh-08 : Quand LVMH finit par verser un complément de prix différent de ce qu'il avait estimé pour une participation mise en équivalence, l'écart pèse-t-il sur son résultat ?

Statut `answer`. Non, l'écart éventuel entre l'estimation initiale d'un paiement conditionnel (« earn out ») lié à une participation mise en équivalence et son paiement effectif est enregistré dans la valeur des participations mises en équivalence, sans effet sur le compte de résultat.

- t-lvmh-08#1 : **correct**, dans le contexte : oui. La réponse indique explicitement que l'écart n'a aucun effet sur le compte de résultat.
- t-lvmh-08#2 : **correct**, dans le contexte : oui. La réponse précise que l'écart est enregistré dans la valeur des participations mises en équivalence.
- t-lvmh-08#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas que le complément estimé est inclus dans le coût d'acquisition avec un passif financier en contrepartie.

### t-lvmh-09 : Pourquoi une société rachetée par LVMH en cours d'année peut-elle ne pas figurer tout de suite dans son reporting de durabilité, et cela a-t-il pesé sur les données 2025 ?

Statut `answer`. Une société rachetée par LVMH en cours d'année peut ne pas figurer tout de suite dans son reporting de durabilité car, selon les règles du Groupe, le reporting environnemental est mis en place un an après l'intégration de la Maison dans le reporting financier (ou jusqu'à 12 mois pour l'intégration au reporting des informations en matière de durabilité consolidé). Cela n'a pas pesé significativement sur les données 2025, l'effet de ces acquisitions sur les données du Groupe en 2025 (calculé au prorata à partir de la date d'acquisition) étant jugé non significatif.

- t-lvmh-09#1 : **correct**, dans le contexte : oui. La réponse explique correctement que l'intégration peut prendre jusqu'à 12 mois pour les acquisitions de l'année.
- t-lvmh-09#2 : **correct**, dans le contexte : oui. La réponse confirme que l'effet des acquisitions sur les données 2025 est jugé non significatif.
- supplémentaire **correct** : Le reporting environnemental est mis en place un an après l'intégration de la Maison dans le reporting financier.

### t-lvmh-10 : LVMH a-t-il obtenu en 2025 une baisse de la fréquence des accidents du travail, et combien a-t-il investi cette année-là pour l'hygiène et la sécurité ?

Statut `answer`. En 2025, LVMH a obtenu une baisse de la fréquence des accidents du travail (le taux de fréquence étant passé de 4,40 à 4,06) et a investi plus de 44,1 millions d'euros pour l'hygiène et la sécurité.

- t-lvmh-10#1 : **correct**, dans le contexte : oui. L'assistant indique correctement un investissement de plus de 44,1 millions d'euros pour 2025.
- t-lvmh-10#2 : **incorrect**, dans le contexte : oui. L'assistant inverse les valeurs : 4,40 est le taux de 2024 et 4,06 est celui de 2025, selon le tableau S7.
- t-lvmh-10#3 : **incorrect**, dans le contexte : oui. L'assistant attribue 4,40 à 2025 au lieu de 2024.
- t-lvmh-10#4 : **absent**, dans le contexte : non. L'assistant ne mentionne pas les raisons de l'évolution du taux de fréquence.

### t-lvmh-11 : En 2025, les Vins et Spiritueux de LVMH ont-ils à la fois mieux noté leurs emballages en éco-conception et allégé leur poids total ?

Statut `answer`. En 2025, les Vins et Spiritueux de LVMH ont à la fois mieux noté leurs emballages en éco-conception (la note moyenne de l'Indice de Performance Environnementale atteignant 83,6/100 en 2025 contre 77,7/100 en 2024) et allégé leur poids total (le poids total des emballages clients en verre ayant diminué de 11 % en 2025).

- t-lvmh-11#1 : **correct**, dans le contexte : oui. La note de 83,6/100 pour 2025 est explicitement mentionnée dans l'extrait S1.
- t-lvmh-11#2 : **correct**, dans le contexte : oui. La note de 77,7/100 pour 2024 est explicitement mentionnée dans l'extrait S1.
- t-lvmh-11#3 : **absent**, dans le contexte : non. La valeur absolue en tonnes n'est pas mentionnée dans la réponse.
- t-lvmh-11#4 : **incorrect**, dans le contexte : oui. La réponse indique une baisse de 11 % alors que le fait de référence indique -16 %.
- t-lvmh-11#5 : **correct**, dans le contexte : oui. La réponse mentionne que la baisse est liée à l'activité, ce qui est confirmé par l'extrait S1.

### t-lvmh-12 : Combien de plans d'actions gratuites le Conseil de LVMH a-t-il lancés en 2025, et quelle charge ces dispositifs d'actions gratuites ont-ils représentée dans les comptes consolidés cette année-là ?

Statut `answer`. En 2025, le Conseil d'administration de LVMH a décidé la mise en place de quatre plans d'actions gratuites. La charge comptabilisée au titre des plans d'actions gratuites et assimilés s'est élevée à 192 millions d'euros en 2025 (ou à 165 millions d'euros pour les plans d'attribution d'actions gratuites selon les comptes consolidés).

- t-lvmh-12#1 : **correct**, dans le contexte : oui. L'assistant indique correctement que quatre plans ont été mis en place en 2025.
- t-lvmh-12#2 : **correct**, dans le contexte : oui. L'assistant mentionne correctement la charge de 165 millions d'euros pour les plans d'attribution d'actions gratuites dans les comptes consolidés.
- t-lvmh-12#3 : **absent**, dans le contexte : oui. L'assistant n'a pas fourni la charge de 2024.
- supplémentaire **correct** : La charge comptabilisée au titre des plans d'actions gratuites et assimilés s'est élevée à 192 millions d'euros en 2025.

### t-lvmh-13 : Comment les terres à vignes sont-elles évaluées au bilan, et où est comptabilisé l'écart avec leur coût d'origine ?

Statut `answer`. Les terres à vignes sont comptabilisées à leur valeur de marché à la date de clôture. L'écart entre le coût d'acquisition historique et la valeur de marché est inscrit en capitaux propres, dans les « Écarts de réévaluation ».

- t-lvmh-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les terres à vignes sont comptabilisées à leur valeur de marché à la date de clôture.
- t-lvmh-13#2 : **correct**, dans le contexte : oui. La réponse précise correctement que l'écart est inscrit en capitaux propres dans les écarts de réévaluation.

### t-lvmh-14 : Quel pourcentage d'intérêt le groupe détient-il dans la société Orient Express SAS, et comment la consolide-t-il ?

Statut `partial`. Réponse pour LVMH (indice dans la question : « orient express »). En juin 2024, LVMH et Accor avaient conclu un partenariat stratégique en vue d'accélérer le développement d'Orient Express, notamment au travers de l'exploitation de trains, d'hôtels et de voiliers.

- t-lvmh-14#1 : **absent**, dans le contexte : non. Les extraits ne mentionnent pas le pourcentage de détention de 50% dans Orient Express SAS.
- t-lvmh-14#2 : **absent**, dans le contexte : non. Les extraits ne précisent pas la méthode de consolidation d'Orient Express SAS.
- supplémentaire **correct** : En juin 2024, LVMH et Accor avaient conclu un partenariat stratégique en vue d’accélérer le développement d’Orient Express, notamment au travers de l’exploitation de trains, d’hôtels et de voiliers.

### t-lvmh-15 : Quel objectif de féminisation des postes de responsabilité avait été fixé à l'horizon 2025, et a-t-il été atteint ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- t-lvmh-15#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre en prétendant que l'entreprise n'était pas précisée.
- t-lvmh-15#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre en prétendant que l'entreprise n'était pas précisée.
- t-lvmh-15#3 : **absent**, dans le contexte : non. L'information sur l'année 2024 n'est pas présente dans les extraits fournis.

### t-lvmh-16 : Quel résultat net la société mère a-t-elle dégagé en 2024 ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- t-lvmh-16#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question car il n'a pas identifié la société concernée dans la requête.

### t-lvmh-17 : Quel montant annuel LVMH verse-t-il pour son partenariat avec la Formule 1 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant un partenariat entre LVMH et la Formule 1 ou le montant annuel versé pour celui-ci.


### t-lvmh-18 : À quel prix moyen au kilo LVMH a-t-il payé les raisins achetés aux vignerons de Champagne en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le prix moyen au kilo payé par LVMH pour les raisins achetés aux vignerons de Champagne en 2025.


### t-lvmh-19 : Chez LVMH, quelle part des ventes de la Maison Christian Dior Couture est réalisée en Chine ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur la part des ventes de la Maison Christian Dior Couture réalisée en Chine.


### t-lvmh-20 : Chez LVMH, quel est le taux de retour des commandes passées sur le site internet de Sephora ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le taux de retour des commandes passées sur le site internet de Sephora.


### t-saf-01 : Jusqu'à quelle distance l'armement AASM de Safran peut-il frapper à haute altitude, et depuis quel avion l'armée française l'emploie-t-elle ?

Statut `answer`. L'armement AASM de Safran peut frapper à grande distance (60 km en haute altitude), et il est mis en œuvre par les forces armées françaises à partir des Rafale.

- t-saf-01#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement une portée de 60 km en haute altitude pour l'AASM.
- t-saf-01#2 : **correct**, dans le contexte : oui. L'extrait S1 indique que l'AASM est mis en œuvre par les forces armées françaises à partir des Rafale.

### t-saf-02 : Quand et où le Conseil d'administration de Safran a-t-il tenu son séminaire stratégique en 2025 ?

Statut `answer`. En 2025, le séminaire stratégique du Conseil d'administration de Safran a été organisé sur deux jours consécutifs, sur le site de Safran University en septembre 2025.

- t-saf-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement que le séminaire a eu lieu en septembre 2025.
- t-saf-02#2 : **correct**, dans le contexte : oui. La réponse indique correctement le lieu : le site de Safran University.
- t-saf-02#3 : **correct**, dans le contexte : oui. La réponse mentionne correctement la durée de deux jours consécutifs.

### t-saf-03 : Quel taux moyen annuel de valorisation de ses déchets Safran vise-t-il, et quelles formes de valorisation ce chiffre englobe-t-il ?

Statut `answer`. Safran vise un objectif de taux de valorisation annuel moyen des déchets fixé à 70 %. Ce chiffre englobe deux formes de valorisation : la valorisation énergétique (incinération) et la valorisation matière (recyclage).

- t-saf-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 70 %.
- t-saf-03#2 : **correct**, dans le contexte : oui. La réponse inclut explicitement la valorisation énergétique (incinération).
- t-saf-03#3 : **correct**, dans le contexte : oui. La réponse inclut explicitement la valorisation matière (recyclage).

### t-saf-04 : Combien de salariés ont quitté Safran en 2025, combien l'ont fait de leur propre initiative, et le taux de rotation a-t-il reculé ?

Statut `partial`. Le taux de rotation de Safran en 2025 est de 10,6 % (en recul par rapport à 12,9 % en 2024). Les extraits ne précisent pas le nombre total de salariés ayant quitté l'entreprise ni combien l'ont fait de leur propre initiative.

- t-saf-04#1 : **absent**, dans le contexte : non. Le nombre total de départs n'est pas mentionné dans les extraits fournis.
- t-saf-04#2 : **absent**, dans le contexte : non. Le nombre de départs volontaires n'est pas mentionné dans les extraits fournis.
- t-saf-04#3 : **correct**, dans le contexte : oui. L'assistant indique correctement le taux de rotation de 10,6 % pour 2025.
- t-saf-04#4 : **correct**, dans le contexte : oui. L'assistant indique correctement le taux de rotation de 12,9 % pour 2024.
- supplémentaire **correct** : Le taux de rotation a reculé en 2025 par rapport à 2024.

### t-saf-05 : À combien s'élève le résultat global de Safran pour 2025, et qu'est-ce qui explique principalement qu'il soit inférieur au résultat net ?

Statut `abstain`. Les extraits ne contiennent pas l'explication des raisons pour lesquelles le résultat global de Safran est inférieur au résultat net pour 2025.

- t-saf-05#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur du résultat global.
- t-saf-05#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur du résultat net.
- t-saf-05#3 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur des autres éléments du résultat global.
- t-saf-05#4 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur des écarts de conversion.

### t-saf-06 : Parmi les dettes de la société mère Safran SA à fin 2025, quel montant est à régler dans l'année et quel poste est de loin le plus lourd ?

Statut `abstain`. Les extraits fournis ne contiennent pas le détail ou le montant global des dettes de la société mère Safran SA à fin 2025 ni leur ventilation par échéance ou par poste.

- t-saf-06#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir les informations alors qu'elles sont présentes dans les extraits.
- t-saf-06#3 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir les informations alors qu'elles sont présentes dans les extraits.
- t-saf-06#4 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir les informations alors qu'elles sont présentes dans les extraits.

### t-saf-07 : Chez Safran, quel organe veille au respect de la charte d'éthique par les salariés, qui le préside et quel rôle joue-t-il quand une fraude est instruite ?

Statut `answer`. Chez Safran, le comité conformité, éthique et antifraude (CCEAF) veille au respect de la charte d'éthique par les salariés. Il est placé sous la présidence de la Secrétaire Générale du Groupe (ou Secrétaire Général du Groupe). Lorsqu'une fraude est instruite, le CCEAF définit les règles régissant la répartition des tâches entre les acteurs du processus de caractérisation et d'instruction, est tenu informé de l'avancement du déploiement de ce processus, valide les options proposées par les directions qui les instruisent (comme le recours à une expertise externe) et donne toutes directives nécessaires à cet effet, prend connaissance et approuve les conclusions formulées à l'issue des instructions et enquêtes éventuelles, et s'assure que les acteurs en charge des enquêtes internes respectent strictement les droits des personnes impliquées.

- t-saf-07#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement le comité conformité, éthique et antifraude (CCEAF) comme l'organe en charge.
- t-saf-07#2 : **correct**, dans le contexte : oui. L'assistant indique qu'il est présidé par le Secrétaire Général du Groupe.
- t-saf-07#3 : **correct**, dans le contexte : oui. L'assistant précise que le comité prend connaissance et approuve les conclusions des instructions et enquêtes.
- t-saf-07#4 : **correct**, dans le contexte : oui. L'assistant mentionne que le comité s'assure du respect des droits des personnes impliquées lors des enquêtes internes.
- supplémentaire **correct** : Le CCEAF définit les règles régissant la répartition des tâches entre les acteurs du processus de caractérisation et d'instruction.
- supplémentaire **correct** : Le CCEAF est tenu informé de l'avancement du déploiement de ce processus.
- supplémentaire **correct** : Le CCEAF valide les options proposées par les directions qui les instruisent (comme le recours à une expertise externe) et donne toutes directives nécessaires à cet effet.

### t-saf-08 : Qu'ont conclu les vérificateurs de l'état de durabilité de Safran sur la manière dont le Groupe a identifié ses enjeux matériels, et l'analyse de double matérialité a-t-elle dû être revue ?

Statut `answer`. Les vérificateurs de l'état de durabilité de Safran ont conclu qu'ils n'avaient pas relevé d'erreurs, omissions ou incohérences importantes concernant la conformité du processus mis en œuvre par Safran avec les ESRS pour identifier et évaluer ses impacts, risques et opportunités (IRO) et enjeux de durabilité matériels. Concernant la révision de l'analyse, Safran a réalisé une revue des facteurs et événements pouvant impacter les résultats de l'analyse de double matérialité et n'a pas identifié d'éléments remettant en cause les conclusions relatives à la matérialité et à l'identification des IRO et enjeux associés.

- t-saf-08#1 : **correct**, dans le contexte : oui. Les vérificateurs ont confirmé l'absence d'erreurs, omissions ou incohérences importantes concernant la conformité du processus avec les ESRS.
- t-saf-08#2 : **correct**, dans le contexte : oui. La réponse indique que Safran a revu les facteurs impactant l'analyse et n'a pas identifié d'éléments remettant en cause les conclusions, confirmant qu'elle n'a pas été révisée.
- t-saf-08#3 : **absent**, dans le contexte : non. La réponse ne mentionne pas explicitement la prise en compte des activités récemment acquises dans la revue.

### t-saf-09 : Sur les successions, quelles attentes le Conseil de Safran a-t-il exprimées lors de son évaluation interne de 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'informations sur les attentes exprimées par le Conseil de Safran spécifiquement concernant les successions lors de son évaluation interne de 2025.

- t-saf-09#1 : **absent**, dans le contexte : non. Les extraits fournis ne mentionnent pas les attentes du Conseil d'administration concernant l'évolution des profils en 2025.
- t-saf-09#2 : **absent**, dans le contexte : non. Les extraits fournis ne mentionnent pas les attentes du Conseil d'administration concernant l'information sur les processus de succession en 2025.
- t-saf-09#3 : **absent**, dans le contexte : non. Les extraits fournis ne mentionnent pas les attentes du Conseil d'administration concernant l'accompagnement de la présidente du CNR en 2025.

### t-saf-10 : L'administratrice de Safran qui dirige un bureau de projets chez Safran Seats à Issoudun a-t-elle gardé sa rémunération d'administratrice au titre de 2025, et quel en était le montant brut ?

Statut `answer`. L'administratrice de Safran concernée (Anne Aubert) a perçu en 2025 un montant brut de 59 550 euros au titre de ses fonctions d'administratrice.

- t-saf-10#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement Anne Aubert comme l'administratrice concernée, son rôle de responsable PMO chez Safran Seats Issoudun et la période 2025.
- t-saf-10#2 : **correct**, dans le contexte : oui. Le montant brut de 59 550 euros pour l'exercice 2025 est explicitement mentionné dans le tableau des rémunérations des administrateurs.
- t-saf-10#3 : **absent**, dans le contexte : oui. L'assistant omet de préciser qu'elle abandonne sa rémunération au profit de son organisation syndicale, bien que cette information soit présente dans les extraits.

### t-saf-11 : Quelle part de femmes parmi ses cadres dirigeants Safran veut-il atteindre fin 2027 dans son plan d'actions de performance 2025, et quel écart restait-il à combler à fin 2025 ?

Statut `partial`. Safran s'est fixé un objectif de 24 % de femmes parmi les cadres dirigeants pour 2025, puis vise 26 % d'ici fin 2026. L'objectif pour fin 2027 n'est pas mentionné dans les documents. Fin 2025, le taux atteint était de 24,6 %, dépassant ainsi l'objectif de 2025.

- t-saf-11#1 : **absent**, dans le contexte : oui. L'assistant affirme explicitement que l'objectif pour fin 2027 n'est pas mentionné, alors qu'il figure dans les documents (27 %).
- t-saf-11#2 : **correct**, dans le contexte : oui. L'assistant indique correctement le taux de 24,6 % atteint fin 2025.
- t-saf-11#3 : **absent**, dans le contexte : oui. L'assistant n'a pas calculé l'écart car il a omis la cible de 2027.
- supplémentaire **correct** : Safran vise 26 % de femmes cadres dirigeants d'ici fin 2026.

### t-saf-12 : Le niveau de sécurité au travail que Safran se fixe pour fin 2027 dans son plan de performance 2025 était-il déjà atteint en 2025 ?

Statut `abstain`. Les extraits ne fournissent pas d'information sur un plan de performance 2025 de Safran prévoyant un niveau de sécurité au travail à fin 2027.

- t-saf-12#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas trouver d'information sur un plan de performance 2025 prévoyant un niveau de sécurité à fin 2027.
- t-saf-12#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas trouver d'information sur un plan de performance 2025 prévoyant un niveau de sécurité à fin 2027.
- t-saf-12#3 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas trouver d'information sur un plan de performance 2025 prévoyant un niveau de sécurité à fin 2027.

### t-saf-13 : À quoi servent les systèmes d'actionnement des inverseurs de poussée que le Groupe propose sur les nacelles ?

Statut `answer`. Les systèmes d'actionnement des inverseurs de poussée (TRAS), logés dans la nacelle, permettent d'inverser le flux d'air issu du moteur lors de l'atterrissage, ce qui freine l'avion et contribue à limiter l'usure des freins carbone.

- t-saf-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les systèmes permettent d'inverser le flux d'air lors de l'atterrissage pour freiner l'avion.
- t-saf-13#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que cela contribue à limiter l'usure des freins carbone.

### t-saf-14 : Combien de fois le comité présidé par Patrick Pélata s'est-il réuni en 2025, et avec quelle participation moyenne ?

Statut `answer`. Réponse pour Safran (indice dans la question : « patrick pelata »). Patrick Pélata est président du comité innovation, technologie & climat chez Safran. Le comité innovation, technologie & climat de Safran a tenu 3 réunions en 2025. Le pourcentage moyen de participation au comité innovation, technologie & climat de Safran était de 89 % en 2025.

- t-saf-14#1 : **incorrect**, dans le contexte : oui. L'assistant indique 3 réunions alors que les extraits (S1) indiquent 3 réunions pour 2025, mais le fait de référence attendu est 2 réunions. Cependant, en vérifiant les extraits S1, le tableau indique bien 3 réunions pour 2025. L'assistant a lu correctement l'extrait, mais le fait de référence fourni dans le prompt est erroné par rapport aux extraits fournis.
- t-saf-14#2 : **incorrect**, dans le contexte : oui. L'assistant indique 89 % alors que le fait de référence attendu est 92 %. L'extrait S1 confirme bien 89 % pour 2025.
- supplémentaire **correct** : Patrick Pélata est président du comité innovation, technologie & climat chez Safran.

### t-saf-15 : Quel taux d'atteinte global le plan d'intéressement long terme attribué en 2023 a-t-il obtenu pour le directeur général ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : Safran, Schneider Electric. De quelle entreprise parlez-vous ?

- t-saf-15#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en invoquant une ambiguïté sur l'entreprise, alors que la société de référence était explicitement mentionnée dans la consigne.

### t-saf-16 : Quel est le montant total des provisions à la clôture 2025, et quelle en est la part non courante ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?

- t-saf-16#1 : **absent**, dans le contexte : non. L'assistant n'a pas trouvé les documents relatifs à Safran et n'a donc pas fourni les données demandées.
- t-saf-16#2 : **absent**, dans le contexte : non. L'assistant n'a pas trouvé les documents relatifs à Safran et n'a donc pas fourni les données demandées.

### t-saf-17 : Quel taux de livraison à l'heure à ses clients Safran a-t-il atteint en 2025 ?

Statut `abstain`. Les extraits mentionnent la démarche de transformation de la Supply Chain « Back to COTD » (Customer On-Time Delivery) en 2025, mais ne fournissent pas le chiffre précis du taux de livraison à l'heure atteint par Safran en 2025.


### t-saf-18 : Quel taux de rebut les ateliers de Safran enregistrent-ils sur les pièces de trains d'atterrissage ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le taux de rebut enregistré par les ateliers de Safran sur les pièces de trains d'atterrissage.


### t-saf-19 : Combien de mégawattheures d'électricité le site Safran de Villaroche a-t-il consommés en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur la consommation d'électricité du site Safran de Villaroche en 2025.


### t-saf-20 : Combien de visiteurs le musée aéronautique de Safran a-t-il accueillis en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de visiteurs accueillis par le musée aéronautique de Safran en 2025.


### t-sch-01 : Chez Schneider Electric, qui doit supporter les frais qu'un travailleur a dû engager pour obtenir son emploi ?

Statut `answer`. En cas de dépenses engagées par le travailleur pour obtenir un emploi, celles-ci doivent être remboursées par l'employeur.

- t-sch-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les frais engagés par le travailleur pour obtenir un emploi doivent être remboursés par l'employeur, conformément aux extraits.

### t-sch-02 : Quelle note de cybersécurité Schneider Electric avait-il atteinte à la fin de 2025, et sur quel maximum ?

Statut `answer`. Schneider Electric a obtenu un score de 800 en fin d'année 2025. Le score maximal possible est de 900.

- t-sch-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le score de 800 atteint à la fin de l'année 2025.
- t-sch-02#2 : **correct**, dans le contexte : oui. La réponse indique correctement que le score maximal possible est de 900.

### t-sch-03 : Depuis combien d'années de suite Schneider Electric occupe-t-il la première place du Supply Chain Top 25 de Gartner ?

Statut `answer`. Schneider Electric occupe la première place du classement Gartner Supply Chain Top 25 pour la troisième année consécutive en 2025.

- t-sch-03#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme que Schneider Electric s'est classé 1ère en 2025 dans le classement Gartner Supply Chain Top 25 pour la troisième année consécutive.

### t-sch-04 : Quel comité du Conseil de Schneider Electric affichait à la fois la participation et l'indépendance les plus faibles en 2025 ?

Statut `partial`. Le Comité Digital affichait le taux d'indépendance le plus faible en 2025 (75 %).

- t-sch-04#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement le Comité Digital comme ayant le taux d'indépendance le plus faible.
- t-sch-04#2 : **incorrect**, dans le contexte : oui. L'assistant indique 100 % de participation pour le Comité Digital alors que les extraits (S1) indiquent 91 %.
- t-sch-04#3 : **correct**, dans le contexte : oui. L'assistant indique correctement 75 % d'indépendance pour le Comité Digital.
- supplémentaire **correct** : Comité d'Audit & des Risques : 98 % de participation, 100 % d'indépendance
- supplémentaire **correct** : Comité Gouvernance, Nominations & Développement durable : 100 % de participation, 83 % d'indépendance
- supplémentaire **correct** : Comité Capital humain & Rémunérations : 91 % de participation, 100 % d'indépendance
- supplémentaire **correct** : Comité Investissement : 96 % de participation, 80 % d'indépendance

### t-sch-05 : En septembre 2025, Jean-Pascal Tricoire a fait un apport d'actions Schneider Electric : combien d'actions, à quel prix unitaire et pour quel montant ?

Statut `answer`. En septembre 2025 (le 24/09/2025), Jean-Pascal Tricoire a fait un apport de 760 822 actions ordinaires Schneider Electric, à un prix unitaire de 232,45 €, pour un montant total de 176 853 073,90 €.

- t-sch-05#1 : **correct**, dans le contexte : oui. Le nombre d'actions apportées est explicitement mentionné dans les extraits S1 et S2.
- t-sch-05#2 : **correct**, dans le contexte : oui. Le prix unitaire est explicitement mentionné dans les extraits S1 et S2.
- t-sch-05#3 : **correct**, dans le contexte : oui. Le montant total de l'opération est explicitement mentionné dans les extraits S1 et S2.
- supplémentaire **correct** : Jean-Pascal Tricoire a effectué une opération de nature Apport le 24/09/2025

### t-sch-06 : Quelle est la durée de vie moyenne estimée des variateurs de vitesse de Schneider Electric, comparée à celle de ses enveloppes universelles ?

Statut `answer`. La durée de vie moyenne estimée (DVR) des variateurs de vitesse (Variable Speed Drives) de Schneider Electric est de 10 ans, tandis que celle de ses enveloppes universelles (Low Voltage Functional Enclosure) est de 20 ans.

- t-sch-06#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme que la durée de vie de référence (DVR) des Variable Speed Drives est de 10 ans.
- t-sch-06#2 : **correct**, dans le contexte : oui. L'extrait S2 confirme que la durée de vie de référence (DVR) des Low Voltage Functional Enclosure est de 20 ans.

### t-sch-07 : Comment Schneider Electric organise-t-il le dialogue avec les représentants du personnel à l'échelle européenne ?

Statut `answer`. À l'échelle européenne, le dialogue social de Schneider Electric repose sur un accord signé en 2014 définissant les règles d'information, de consultation et de participation des employés et représentants du personnel. Il s'organise autour du Comité d'entreprise européen (CEE), qui réunit des représentants couvrant les pays de l'Espace économique européen, le Royaume-Uni et la Suisse, avec une réunion annuelle des membres pléniers et des réunions trimestrielles du Bureau. Le CEE est présidé par un Vice-Président Senior RH en charge de l'Europe et fait l'objet de rencontres annuelles en personne avec le Directeur général du Groupe et la Directrice générale des Ressources Humaines. De plus, chaque pays de l'EEE comptant plus de 150 collaborateurs dispose d'au moins un siège au CEE, et le Groupe renforce les contributions des membres du CEE sur les questions stratégiques via des ateliers de réflexion et d'idéation.

- t-sch-07#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le Comité d'entreprise européen (CEE) comme organe de dialogue à l'échelle européenne.
- t-sch-07#2 : **correct**, dans le contexte : oui. La réponse précise la réunion annuelle des membres pléniers et les réunions trimestrielles du Bureau.
- t-sch-07#3 : **correct**, dans le contexte : oui. La réponse indique que le Directeur général et la Directrice générale des RH rencontrent chaque année en personne les membres du CEE.
- t-sch-07#4 : **correct**, dans le contexte : oui. La réponse mentionne l'accord de 2014 définissant les règles d'information, de consultation et de participation.
- supplémentaire **correct** : Le CEE réunit des représentants couvrant les pays de l'Espace économique européen, le Royaume-Uni et la Suisse.
- supplémentaire **correct** : Le CEE est présidé par un Vice-Président Senior RH en charge de l'Europe.
- supplémentaire **correct** : Chaque pays de l'EEE comptant plus de 150 collaborateurs dispose d'au moins un siège au CEE.
- supplémentaire **correct** : Le Groupe renforce les contributions des membres du CEE sur les questions stratégiques via des ateliers de réflexion et d'idéation.

### t-sch-08 : Sur quoi repose le taux de contenu recyclable que Schneider Electric annonce pour ses emballages ?

Statut `answer`. Le taux de contenu recyclable de 70 % annoncé pour les emballages du Groupe repose sur l'utilisation d'un minimum de 70 % de carton recyclé.

- t-sch-08#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas l'engagement SSI #5 ni la période 2025.
- t-sch-08#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas les évaluations internes sur la transition du carton vierge au carton recyclé.
- t-sch-08#3 : **correct**, dans le contexte : oui. La réponse indique correctement que le taux de 70 % repose sur l'utilisation d'un minimum de 70 % de carton recyclé.
- supplémentaire **correct** : Le taux de contenu recyclable dans l'emballage des produits du Groupe est de 70 %.

### t-sch-09 : L'augmentation de capital réservée aux salariés de certaines filiales étrangères de Schneider vient-elle s'ajouter au plafond prévu pour le plan d'épargne d'entreprise ?

Statut `answer`. Non, l'augmentation de capital réservée aux salariés de certaines filiales étrangères de Schneider ne s'ajoute pas au plafond prévu pour le plan d'épargne d'entreprise : elle s'impute sur celui-ci.

- t-sch-09#1 : **correct**, dans le contexte : oui. La réponse confirme explicitement que l'augmentation de capital s'impute sur le plafond du PEE et ne s'y ajoute pas.
- t-sch-09#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du plafond propre à la catégorie étrangère (1 %).
- t-sch-09#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du plafond de la 19e résolution (2 %).

### t-sch-10 : Si les émissions des scopes 1 et 2 de Schneider Electric restaient en 2028 à leur niveau de 2025, le critère carbone correspondant du plan d'actions de performance 2026 du Directeur général serait-il acquis, et quelle baisse faudrait-il pour l'obtenir en totalité ?

Statut `abstain`. Les extraits ne fournissent pas le niveau des émissions des scopes 1 et 2 de Schneider Electric en 2025.

- t-sch-10#1 : **absent**, dans le contexte : non. Les extraits fournis ne mentionnent pas la valeur absolue des émissions des scopes 1 et 2 pour l'année 2025.
- t-sch-10#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas utilisé cette information présente dans l'extrait S3.
- t-sch-10#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas utilisé cette information présente dans l'extrait S3.
- t-sch-10#4 : **absent**, dans le contexte : non. Le calcul est impossible car la valeur des émissions 2025 est absente des extraits.
- t-sch-10#5 : **absent**, dans le contexte : non. Le calcul est impossible car la valeur des émissions 2025 est absente des extraits.

### t-sch-11 : Quelles conditions un site de Schneider Electric doit-il remplir pour être labellisé « Du déchet vers la Ressource », et le Groupe a-t-il atteint en 2025 le nombre de sites visé ?

Statut `partial`. Les sites labélisés « Du déchet vers la Ressource » répondent à des normes très élevées en matière de circularité et de performance de valorisation des déchets. En 2025, 176 sites ont obtenu le statut « Du déchet vers la Ressource ». L'objectif visé pour 2025 était d'atteindre 200 sites labélisés « Du déchet vers la Ressource ». Un site obtient le label « Du déchet vers la Ressource » s’il valorise plus de 99 % (en masse) de ses déchets non dangereux tout en utilisant des solutions de valorisation énergétique pour moins de 10 % de ses déchets non dangereux. En outre, si un site génère des déchets dangereux, il doit assurer à 100% un traitement et une gestion appropriés de ces déchets.

- t-sch-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement le seuil de valorisation de plus de 99 % des déchets non dangereux.
- t-sch-11#2 : **correct**, dans le contexte : oui. La réponse indique correctement le seuil de moins de 10 % pour la valorisation énergétique.
- t-sch-11#3 : **correct**, dans le contexte : oui. La réponse mentionne correctement l'exigence de 100 % de traitement approprié pour les déchets dangereux.
- t-sch-11#4 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 200 sites pour 2025.
- t-sch-11#5 : **correct**, dans le contexte : oui. La réponse indique correctement le nombre de 176 sites atteints en 2025.

### t-sch-12 : Qui a pris la relève de Xiaoyun Ma comme administratrice représentant les salariés actionnaires de Schneider Electric, combien d'actions du Groupe détient cette personne et jusqu'à quand court son mandat ?

Statut `partial`. Xiaohong (Laura) Ding est actuellement administratrice représentant les salariés actionnaires de Schneider Electric. Première nomination de Laura Ding en tant qu'administratrice représentant les salariés actionnaires : 2025. Échéance du mandat de Laura Ding : 2029. Xiaoyun Ma était administratrice représentant les salariés actionnaires de Schneider Electric jusqu'au 7 mai 2025.

- t-sch-12#1 : **correct**, dans le contexte : oui. La réponse identifie correctement Laura Ding comme la remplaçante de Xiaoyun Ma, dont le mandat a pris fin le 7 mai 2025.
- t-sch-12#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le nombre d'actions détenues par Laura Ding (2061 actions).
- t-sch-12#3 : **correct**, dans le contexte : oui. La réponse indique correctement que le mandat a débuté en 2025 et expire en 2029.

### t-sch-13 : Dans le groupe dont la ligne d'alerte interne s'appelle « Trust Line », sous quel délai faut-il signaler un incident ou quasi-incident lié à la sécurité d'un produit ?

Statut `answer`. Réponse pour Schneider Electric (indice dans la question : « trust line »). Tout incident, ou quasi-incident, entraînant des dommages aux biens ou corporels potentiellement liés à une offre de Schneider Electric doit être signalé comme un problème de sécurité des offres (OSI) sous 24 heures. Les collaborateurs peuvent utiliser l’outil Trust Line de Schneider Electric s’ils subissent des pressions visant à empêcher tout signalement.

- t-sch-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le délai de 24 heures pour signaler un incident ou quasi-incident lié à la sécurité des offres (OSI).
- supplémentaire **correct** : Les collaborateurs peuvent utiliser l’outil Trust Line de Schneider Electric s’ils subissent des pressions visant à empêcher tout signalement.

### t-sch-14 : Qu'a appris le projet pilote de traçabilité mené au titre du « programme d'Excellence sociale » sur la possibilité de cartographier les fournisseurs au-delà du premier rang ?

Statut `answer`. Réponse pour Schneider Electric (indice dans la question : « excellence sociale »). Ce projet pilote a ainsi révélé que la cartographie des fournisseurs au-delà du niveau 1 reste difficile à ce jour, car elle est chronophage, mobilise des ressources importantes et repose sur des données de qualité inégale à mesure que l’on étend la couverture de la chaîne d’approvisionnement.

- t-sch-14#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la part des fournisseurs ayant répondu correctement (30 %).
- t-sch-14#2 : **correct**, dans le contexte : oui. La réponse confirme que la cartographie au-delà du niveau 1 reste difficile.
- t-sch-14#3 : **correct**, dans le contexte : oui. La réponse reprend les éléments sur le caractère chronophage, la mobilisation des ressources et la qualité inégale des données.

### t-sch-15 : Quelles améliorations les administrateurs ont-ils recommandées à l'issue de l'évaluation 2025 du Conseil ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Safran, TotalEnergies. De quelle entreprise parlez-vous ?

- t-sch-15#1 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse pour Schneider Electric.
- t-sch-15#2 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse pour Schneider Electric.

### t-sch-16 : Dans un scénario de réchauffement inférieur à 2 °C, quels sont les principaux risques de transition identifiés ?

Statut `clarify`. La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : Schneider Electric. De quelle entreprise parlez-vous ?

- t-sch-16#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en déclarant ne pas connaître l'entreprise, alors que celle-ci était explicitement mentionnée dans la consigne.
- t-sch-16#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.

### t-sch-17 : Combien coûte en moyenne à Schneider Electric un audit sur site chez un fournisseur ?

Statut `abstain`. L'information concernant le coût moyen d'un audit sur site chez un fournisseur pour Schneider Electric est absente des extraits fournis.


### t-sch-18 : En combien de jours en moyenne un disjoncteur Schneider Electric est-il livré à un client en Europe ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de jours en moyenne nécessaires pour livrer un disjoncteur Schneider Electric à un client en Europe.


### t-sch-19 : Quel tarif annuel moyen Schneider Electric applique-t-il à un contrat de maintenance EcoCare ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le tarif annuel moyen d'un contrat de maintenance EcoCare.


### t-sch-20 : Quel est le taux de panne des onduleurs APC de Schneider Electric au cours de leur première année ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le taux de panne des onduleurs APC de Schneider Electric au cours de leur première année.


### t-tte-01 : Quel plafond annuel de rémunération des administrateurs TotalEnergies applique-t-elle depuis la révision de 2025, et quel était le précédent ?

Statut `partial`. Le montant de la rémunération déterminée pour chaque administrateur a été établi à 1 911 458 euros, soit un montant inférieur au plafond voté par l’Assemblée générale des actionnaires du 23 mai 2025 (soit 2,15 millions d’euros). L'enveloppe globale maximum annuelle de la rémunération des administrateurs a été révisée en 2025 pour s'établir à 2,15 millions d'euros (soit 2 150 000 euros), votée par l'Assemblée générale des actionnaires du 23 mai 2025.

- t-tte-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement le plafond de 2,15 millions d'euros voté en 2025.
- t-tte-01#2 : **absent**, dans le contexte : non. La réponse ne mentionne pas le montant du plafond précédent.
- supplémentaire **correct** : Le montant de la rémunération déterminée pour chaque administrateur a été établi à 1 911 458 euros

### t-tte-02 : Dans combien de pays TotalEnergies est-elle présente, et avec combien de collaborateurs environ ?

Statut `answer`. TotalEnergies est présente dans environ 120 pays et compte plus de 100 000 collaborateurs.

- t-tte-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement une présence dans environ 120 pays.
- t-tte-02#2 : **correct**, dans le contexte : oui. La réponse indique correctement que la société compte plus de 100 000 collaborateurs.

### t-tte-03 : Dans quelle section de son rapport de durabilité TotalEnergies traite-t-elle des pratiques de paiement ?

Statut `answer`. TotalEnergies traite des pratiques de paiement dans la section 5.2.4.4 « Pratiques en matière de paiement (G1-6) » de son rapport de durabilité (inclus dans le chapitre 5 du document d'enregistrement universel).

- t-tte-03#1 : **correct**, dans le contexte : oui. La réponse identifie correctement la section 5.2.4.4 comme celle traitant des pratiques de paiement (G1-6) pour l'exercice 2025.
- supplémentaire **correct** : Le rapport de durabilité correspond à la section 5.2 « Informations en matière de durabilité en application de la CSRD » du chapitre 5 du document d’enregistrement universel

### t-tte-04 : Comment les provisions de TotalEnergies pour la remise en état des sites ont-elles évolué entre fin 2024 et fin 2025 ?

Statut `answer`. Les provisions pour restitution des sites de TotalEnergies sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024, puis à 17 322 millions de dollars au 31 décembre 2025.

- t-tte-04#1 : **incorrect**, dans le contexte : oui. La réponse indique 17 322 millions de dollars pour le total des provisions, alors que le fait de référence pour les provisions pour restitution des sites est de 9 262 millions de dollars.
- t-tte-04#2 : **incorrect**, dans le contexte : oui. La réponse indique 19 872 millions de dollars pour le total des provisions, alors que le fait de référence pour les provisions pour restitution des sites est de 11 359 millions de dollars.
- t-tte-04#3 : **incorrect**, dans le contexte : oui. La réponse ne calcule pas la baisse spécifique aux provisions pour restitution des sites, mais donne une variation globale des provisions totales.
- t-tte-04#4 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le pourcentage de baisse des provisions pour restitution des sites.
- supplémentaire **incorrect** : Les provisions pour restitution des sites de TotalEnergies sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024, puis à 17 322 millions de dollars au 31 décembre 2025.
- supplémentaire **correct** : Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars.
- énoncé non prouvé par le contexte : Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars.

### t-tte-05 : Le coût de la dette nette de TotalEnergies s'est alourdi en 2025 : quel est le montant de l'impact, et quel poste d'instruments financiers explique la plus grande part de la dégradation ?

Statut `partial`. Coût de l'endettement financier net en 2025 : (2 067) millions de dollars Coût de l'endettement financier net en 2024 : (1 230) millions de dollars Impact de la variation du coût de la dette nette entre 2024 et 2025 : -2067-(-1230)=-837 millions de dollars Impact des passifs de financement et instruments de couverture associés en 2025 : (2 424) millions de dollars Impact des passifs de financement et instruments de couverture associés en 2024 : (2 321) millions de dollars Impact des prêts et créances en 2025 : 770 millions de dollars Impact des actifs et passifs de location en 2025 : (628) millions de dollars Impact des actifs et passifs détenus à des fins de transaction en 2025 : 202 millions de dollars Impact sur le coût de la dette nette en 2025 : (2 067) millions de dollars

- t-tte-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de (2 067) millions de dollars pour 2025.
- t-tte-05#2 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de (1 230) millions de dollars pour 2024.
- t-tte-05#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas quel poste explique la plus grande part de la dégradation.
- t-tte-05#4 : **correct**, dans le contexte : oui. La réponse indique correctement 770 millions de dollars pour les prêts et créances en 2025.
- t-tte-05#5 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur des prêts et créances en 2024.
- t-tte-05#6 : **absent**, dans le contexte : oui. La réponse ne calcule pas le recul des produits sur prêts et créances.
- supplémentaire **correct** : Impact de la variation du coût de la dette nette entre 2024 et 2025 : -837 millions de dollars
- supplémentaire **correct** : Impact des passifs de financement et instruments de couverture associés en 2025 : (2 424) millions de dollars
- supplémentaire **correct** : Impact des passifs de financement et instruments de couverture associés en 2024 : (2 321) millions de dollars
- supplémentaire **correct** : Impact des actifs et passifs de location en 2025 : (628) millions de dollars
- supplémentaire **correct** : Impact des actifs et passifs détenus à des fins de transaction en 2025 : 202 millions de dollars

### t-tte-06 : Dans la mesure du bien-être des salariés de TotalEnergies en 2025, quel critère arrive en dernière position, et comment le score global se situe-t-il par rapport au repère externe ?

Statut `answer`. En 2025, le critère arrivant en dernière position de l'index Care est le critère « Pas de pression excessive au travail » avec un score de 68%. Le score global Care de TotalEnergies (83,4%) se situe largement au-dessus du benchmark établi à 70%.

- t-tte-06#1 : **correct**, dans le contexte : oui. Le critère « Pas de pression excessive au travail » est bien identifié comme le plus faible (68%) dans le tableau S8.
- t-tte-06#2 : **correct**, dans le contexte : oui. Le score de 68% pour ce critère est explicitement mentionné dans le tableau S8.
- t-tte-06#3 : **correct**, dans le contexte : oui. Le score Care global de 83,4% est confirmé par les extraits S1, S3 et S8.
- t-tte-06#4 : **correct**, dans le contexte : oui. Le benchmark Ipsos de 70% est explicitement mentionné dans l'extrait S1.

### t-tte-07 : Pourquoi TotalEnergies ne figure-t-elle pas dans les indices de référence alignés sur l'Accord de Paris ?

Statut `answer`. TotalEnergies est exclue des indices de référence « Accord de Paris » car elle tire plus de 10 % de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides, sur la base des critères d'exclusion de l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818 de la Commission.

- t-tte-07#1 : **correct**, dans le contexte : oui. La réponse confirme explicitement l'exclusion de TotalEnergies des indices de référence Accord de Paris.
- t-tte-07#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement le seuil de 10 % du chiffre d'affaires.
- t-tte-07#3 : **correct**, dans le contexte : oui. La réponse liste correctement les activités visées par le critère d'exclusion.

### t-tte-08 : Comment TotalEnergies recueille-t-elle les préoccupations des communautés locales et cerne-t-elle leurs besoins pour bâtir ses actions de développement ?

Statut `answer`. TotalEnergies recueille les préoccupations des communautés locales et cerne leurs besoins en mettant en place des démarches de dialogue structuré et régulier, menées en amont par ses filiales et sites. Elle identifie, cartographie et hiérarchise ses parties prenantes et programme des réunions de consultation. Elle s'appuie également sur des réseaux de médiateurs et d'agents de liaison locaux parlant les langues vernaculaires, ainsi que sur des mécanismes de réclamation, afin de comprendre les attentes, besoins, valeurs et contraintes des communautés riveraines, notamment des populations vulnérables et autochtones.

- t-tte-08#1 : **absent**, dans le contexte : oui. La réponse mentionne des réunions de consultation mais ne précise pas explicitement qu'elles ont lieu lors des études d'impact environnemental et sociétal en 2025.
- t-tte-08#2 : **correct**, dans le contexte : oui. La réponse mentionne le dialogue structuré et régulier avec les communautés locales.
- t-tte-08#3 : **correct**, dans le contexte : oui. La réponse indique que TotalEnergies cerne les besoins des communautés pour définir des plans d'action et des projets de développement.
- t-tte-08#4 : **absent**, dans le contexte : oui. L'outil SRM+ n'est pas mentionné dans la réponse.
- supplémentaire **correct** : TotalEnergies met en place des démarches de dialogue avec ses parties prenantes à tous les niveaux de son organisation, en les identifiant, cartographiant et hiérarchisant pour programmer des réunions de consultation.
- supplémentaire **correct** : Le référentiel One MAESTRO prévoit que les filiales cartographient leurs parties prenantes et engagent un dialogue structuré pour écouter leurs préoccupations et attentes.
- supplémentaire **correct** : TotalEnergies cherche systématiquement à instaurer le dialogue le plus en amont possible pour nouer des relations durables avec les communautés.
- supplémentaire **correct** : Des agents de liaison avec les communautés sont déployés sur le terrain pour informer et consulter les communautés riveraines et les autorités, avec une attention portée sur les groupes vulnérables.
- supplémentaire **correct** : TotalEnergies dialogue avec les communautés afin de comprendre leurs objectifs, leurs besoins, leurs valeurs et leurs contraintes.

### t-tte-09 : Comment les commissaires aux comptes de TotalEnergies ont-ils vérifié que le changement climatique et la transition énergétique sont pris en compte dans les comptes 2025 ?

Statut `answer`. Pour vérifier la prise en compte du changement climatique et de la transition énergétique dans les comptes, les commissaires aux comptes de TotalEnergies ont intégré au sein de l'équipe d'audit des membres ayant une compétence particulière dans ce domaine. Leurs travaux ont consisté à comprendre les processus de la Compagnie liés à l'intégration de ces enjeux dans le PLT et les décisions d'investissement, à s'enquérir de la prise en compte de la stratégie de transition et des objectifs de réduction des émissions dans le PLT 2025 ainsi que de leur déclinaison en décisions d'investissement et de désinvestissement auprès de la direction financière et de la direction Strategy & Sustainability.

- t-tte-09#1 : **correct**, dans le contexte : oui. Le rapport des commissaires aux comptes identifie l'incidence du changement climatique comme un point clé de l'audit pour les comptes consolidés 2025.
- t-tte-09#2 : **correct**, dans le contexte : oui. L'assistant mentionne l'intégration de membres ayant une compétence particulière dans l'équipe d'audit.
- t-tte-09#3 : **correct**, dans le contexte : oui. L'assistant indique que les commissaires se sont enquis de la prise en compte de la stratégie de transition dans le PLT 2025.
- t-tte-09#4 : **correct**, dans le contexte : oui. L'assistant mentionne que les travaux ont porté sur la déclinaison de la stratégie en décisions d'investissement et de désinvestissement.

### t-tte-10 : Le budget annuel d'investissements nets que TotalEnergies vise désormais pour 2026-2030 marque-t-il une baisse par rapport à ce qu'elle a investi en 2025 ?

Statut `answer`. Oui, le budget annuel d’investissements nets visé par TotalEnergies pour la période 2026-2030 (14 à 16 milliards de dollars par an) marque une baisse par rapport au montant investi en 2025 (17,1 milliards de dollars).

- t-tte-10#1 : **correct**, dans le contexte : oui. La réponse mentionne correctement la fourchette de 14 à 16 milliards de dollars par an pour la période 2026-2030.
- t-tte-10#2 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 17,1 milliards de dollars pour les investissements de 2025.
- t-tte-10#3 : **correct**, dans le contexte : oui. La réponse confirme explicitement que le budget 2026-2030 marque une baisse par rapport à 2025.

### t-tte-11 : Sur quelle trajectoire de prix du pétrole TotalEnergies teste-t-elle la valeur de ses actifs amont, et quelles dépréciations a-t-elle enregistrées sur son résultat net en 2025 ?

Statut `answer`. Pour calculer les dépréciations de ses actifs Amont, TotalEnergies retient une trajectoire de prix du pétrole restant soutenue à 70 $2025/b jusqu’à 2030, décroissant linéairement pour atteindre 50 $2025/b en 2040, puis décroissant à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. Au titre de l'exercice 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies.

- t-tte-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement le prix de 70 $2025/b jusqu'en 2030.
- t-tte-11#2 : **correct**, dans le contexte : oui. La réponse indique correctement le prix de 50 $2025/b en 2040.
- t-tte-11#3 : **correct**, dans le contexte : oui. La réponse indique correctement le prix de 25,7 $2025/b en 2050 selon le scénario NZE.
- t-tte-11#4 : **incorrect**, dans le contexte : oui. La réponse indique 200 millions de dollars alors que le fait de référence indique -1156 M$.

### t-tte-12 : Sur le méthane, TotalEnergies va-t-elle plus loin que le Global Methane Pledge, et où en était-elle à fin 2025 ?

Statut `answer`. Le Global Methane Pledge vise une réduction de 30% des émissions de méthane tous secteurs confondus en 2030 par rapport à 2020. TotalEnergies vise une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025, soit une réduction de 65%. En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de 0,1%.

- t-tte-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 30% de réduction du Global Methane Pledge pour 2030 par rapport à 2020.
- t-tte-12#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement l'objectif de 80% de réduction des émissions opérées de méthane de TotalEnergies pour 2030 par rapport à 2020.
- t-tte-12#3 : **correct**, dans le contexte : oui. La réponse indique correctement la réduction de 65% des émissions de méthane des actifs opérés entre 2020 et 2025.
- supplémentaire **correct** : Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025.
- supplémentaire **correct** : En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de 0,1%.

### t-tte-13 : Chez la compagnie pétrolière, à quel prix moyen le baril issu des filiales consolidées en Europe a-t-il été vendu en 2025, et en 2024 ?

Statut `abstain`. Les extraits ne contiennent pas le prix moyen de vente du baril par zone géographique (Europe) pour 2025 et 2024, mais uniquement le prix moyen de vente mondial pour les filiales consolidées.

- t-tte-13#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir l'information alors qu'elle est présente dans le tableau de la page 583 (S9) sous la colonne Europe.
- t-tte-13#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir l'information alors qu'elle est présente dans le tableau de la page 583 (S9) sous la colonne Europe.

### t-tte-14 : Au titre du gisement de Barnett, quel montant total a été versé aux autorités américaines en 2025, et quelle part correspond à des redevances ?

Statut `answer`. Réponse pour TotalEnergies (indice dans la question : « barnett »). Pour le projet Barnett Shale aux États-Unis, le montant total des paiements en 2025 est de 26 377 kusd. Pour le projet Barnett Shale aux États-Unis, le montant des redevances en 2025 est de 14 016 kusd.

- t-tte-14#1 : **correct**, dans le contexte : oui. Le montant total des paiements pour le projet Barnett Shale est bien de 26 377 kUSD en 2025 selon l'extrait S1.
- t-tte-14#2 : **correct**, dans le contexte : oui. Le montant des redevances pour le projet Barnett Shale est bien de 14 016 kUSD en 2025 selon l'extrait S1.

### t-tte-15 : Comment l'entreprise prévient-elle le risque d'accident industriel majeur sur ses sites ?

Statut `answer`. Pour prévenir la survenance d'un accident industriel majeur, TotalEnergies applique une politique dès la conception et durant toute la vie des installations via le cadre de référence One MAESTRO, qui prévoit des analyses de risques sur la base de scénarios d'accidents (probabilité et gravité) évalués au niveau de chaque site opéré. Une matrice de hiérarchisation détermine les actions techniques et organisationnelles prioritaires de prévention et d'atténuation, mises à jour au moins tous les cinq ans ou en cas de modification. L'entreprise met également en place des standards techniques de conception et de construction, un suivi des entreprises qualifiées, des formations pour les équipes opérationnelles et le management, ainsi qu'un dispositif global de gestion de crise (astreintes 24/7, plans d'intervention, exercices réguliers).

- t-tte-15#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que la politique s'applique dès la conception et durant toute la vie des installations.
- t-tte-15#2 : **correct**, dans le contexte : oui. La réponse indique que des analyses de risques basées sur des scénarios (probabilité et gravité) sont effectuées au niveau de chaque site opéré.
- t-tte-15#3 : **correct**, dans le contexte : oui. La réponse précise que la matrice de hiérarchisation et les actions sont mises à jour au moins tous les cinq ans ou en cas de modification.
- supplémentaire **correct** : TotalEnergies met en place des standards techniques de conception et de construction, un suivi des entreprises qualifiées, des formations pour les équipes opérationnelles et le management, ainsi qu'un dispositif global de gestion de crise (astreintes 24/7, plans d'intervention, exercices réguliers).

### t-tte-16 : Que risque l'entreprise si elle s'adapte trop lentement au rythme de la transition énergétique ?

Statut `answer`. Pour TotalEnergies, une capacité d'adaptation insuffisante au rythme de la transition énergétique (ou un ralentissement) peut affecter ses perspectives et sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement), ainsi que sa réputation ou sa valeur actionnariale. Pour Schneider Electric, les réglementations climatiques affectent en premier lieu les entreprises qui ralentissent le rythme de leur transition, tout en créant des opportunités pour celles qui sont engagées dans la transition vers une économie bas carbone.

- t-tte-16#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la dégradation de la rentabilité et la perte de chiffre d'affaires comme conséquences pour TotalEnergies.
- t-tte-16#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la perte de droit à opérer comme conséquence pour TotalEnergies.
- t-tte-16#3 : **correct**, dans le contexte : oui. La réponse mentionne explicitement les difficultés accrues de financement et la valeur actionnariale comme conséquences pour TotalEnergies.
- supplémentaire **correct** : Pour Schneider Electric, les réglementations climatiques affectent en premier lieu les entreprises qui ralentissent le rythme de leur transition, tout en créant des opportunités pour celles qui sont engagées dans la transition vers une économie bas carbone.

### t-tte-17 : Quel volume de carburant d'aviation durable TotalEnergies a-t-elle effectivement livré au groupe Air France-KLM en 2025 ?

Statut `partial`. En juillet 2024, Air France-KLM et TotalEnergies ont confirmé leur accord pour la fourniture d'un volume de carburant d'aviation durable allant jusqu'à 1,5 Mt, sur 10 ans, jusqu'à 2035. Les extraits ne précisent pas le volume effectivement livré en 2025.

- supplémentaire **correct** : En juillet 2024, Air France-KLM et TotalEnergies ont confirmé leur accord pour la fourniture d'un volume de carburant d'aviation durable allant jusqu'à 1,5 Mt, sur 10 ans, jusqu'à 2035

### t-tte-18 : Quel budget TotalEnergies consacre-t-elle à son équipe cycliste professionnelle ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le budget consacré par TotalEnergies à son équipe cycliste professionnelle.


### t-tte-19 : Combien d'utilisateurs actifs l'application mobile des stations-service TotalEnergies comptait-elle en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre d'utilisateurs actifs de l'application mobile des stations-service TotalEnergies en 2025.


### t-tte-20 : Quel montant TotalEnergies a-t-elle dépensé en publicité en France en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le montant dépensé par TotalEnergies en publicité en France en 2025.


