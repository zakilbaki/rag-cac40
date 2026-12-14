# Évaluation RAG : run `test_v4`

Générateur `gemini-3.5-flash-lite`, juge `gemini-3.1-flash-lite` (version de prompt v3), top 10. 100 questions. IC 95 % par bootstrap (10000 tirages, graine 0).
Annotations : référence de développement validée par l'utilisateur, **non intégralement vérifiée par un humain**.
Juge : métriques indicatives tant que la relecture humaine des jugements n'est pas faite.

## Métriques

| Métrique | Valeur |
|---|---|
| Correctness (faits) | 94% [88% ; 99%] (n = 59) |
| Correctness (questions) | 90% [81% ; 97%] (n = 59) |
| Completeness (questions A, abstention = 0) | 65% [56% ; 74%] (n = 72) |
| Completeness (questions répondues) | 78% [70% ; 86%] (n = 59) |
| Faithfulness | 100% [100% ; 100%] (n = 61) |
| Affirmations rejetées par le code | 1% |
| Answer Relevancy | 90% [84% ; 95%] (n = 61) |
| Citation Recall | 99% [97% ; 100%] (n = 61) |
| Citation Precision | 90% [82% ; 98%] (n = 61) |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 |
| Abstention Recall (U) | 90% [75% ; 100%] (n = 20) |
| Abstention Precision | 69% [50% ; 85%] (n = 26) |
| Réponses inventées sur U | 2 |
| Abstentions sur A / partial sur A | 8 / 13 |
| Clarifications justifiées / non justifiées / mauvaise société | 8 / 5 / 0 |
| Page Hit@10 / Page Recall@10 (A, couple société-page) | 91% / 75% |
| Faits requis dont une page de preuve est récupérée (A) | 88% |
| Page Hit@10 / Recall@10 avec les pages des fichiers de questions (définition des benchmarks retrieval) | — / — |
| Faits requis présents dans le contexte (juge) | 88% |
| Latence totale P50 / P95 (hors attente du limiteur, hors 1re question) | 4 358 / 8 131 ms |
| Recherche P50 / P95 | 2 856 / 3 167 ms |
| LLM P50 / P95 | 1 514 / 5 440 ms |
| Tokens génération (entrée / sortie, total) | 559 540 / 24 317 |
| Tokens juge (entrée / sortie, total) | 769 734 / 42 381 |
| Verdicts oubliés par le juge | 7 |
| Diagnostic : valeur présente dans la réponse mais fait non correct selon le juge | 1 sur 60 |

Pages : une page compte seulement si le chunk vient de la bonne société (couple société-page). Page Recall@10 = moyenne par question de |pages de référence couvertes| / |pages de référence|, pages dédupliquées, comme `eval/metrics.py`. Pages de référence = pages de preuve des faits requis (Hit : tous les faits). K = 10 chunks transmis au générateur.

## Par jeu de questions

| Métrique | jeu de test indépendant |
|---|---|
| Questions (A / U) | 100 (80 / 20) |
| Correctness (faits) | 94% [88% ; 99%] (n = 59) |
| Correctness (questions) | 90% [81% ; 97%] (n = 59) |
| Completeness (A, abstention = 0) | 65% [56% ; 74%] (n = 72) |
| Completeness (répondues) | 78% [70% ; 86%] (n = 59) |
| Faithfulness | 100% [100% ; 100%] (n = 61) |
| Answer Relevancy | 90% [84% ; 95%] (n = 61) |
| Citation Recall | 99% [97% ; 100%] (n = 61) |
| Citation Precision | 90% [82% ; 98%] (n = 61) |
| Abstention Recall (U) | 90% [75% ; 100%] (n = 20) |
| Abstention Precision | 69% [50% ; 85%] (n = 26) |
| Abstentions / partial sur A | 8 / 13 |
| Clarifications justifiées / non justifiées | 8 / 5 |
| Page Hit@10 / Page Recall@10 | 91% / 75% |
| Faits requis dans le contexte (juge) | 88% |
| Latence P50 (ms) | 4 363 |

Petits effectifs (surtout U et clarifications) : comparer les IC, pas seulement les valeurs.

## Par catégorie de question

| Métrique | factuel | tableau | contexte | multi-hop | non classées |
|---|---|---|---|---|---|
| Questions (A / U) | 21 (21 / 0) | 21 (21 / 0) | 23 (23 / 0) | 15 (15 / 0) | 20 (0 / 20) |
| Correctness (faits) | 97% [90% ; 100%] (n = 16) | 85% [61% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 17) | 94% [86% ; 100%] (n = 13) | — (n = 0) |
| Correctness (questions) | 94% [81% ; 100%] (n = 16) | 77% [54% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 17) | 85% [62% ; 100%] (n = 13) | — (n = 0) |
| Completeness (A, abstention = 0) | 87% [70% ; 100%] (n = 18) | 47% [28% ; 67%] (n = 19) | 81% [65% ; 94%] (n = 20) | 57% [41% ; 73%] (n = 15) | — (n = 0) |
| Completeness (répondues) | 96% [88% ; 100%] (n = 16) | 64% [44% ; 85%] (n = 13) | 91% [81% ; 100%] (n = 17) | 67% [55% ; 80%] (n = 13) | — (n = 0) |
| Faithfulness | 100% [100% ; 100%] (n = 16) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 17) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 2) |
| Answer Relevancy | 97% [91% ; 100%] (n = 16) | 77% [58% ; 92%] (n = 13) | 100% [100% ; 100%] (n = 17) | 81% [69% ; 92%] (n = 13) | 100% [100% ; 100%] (n = 2) |
| Citation Recall | 96% [87% ; 100%] (n = 16) | 97% [89% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 17) | 100% [100% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 2) |
| Citation Precision | 91% [74% ; 100%] (n = 16) | 87% [68% ; 100%] (n = 13) | 93% [84% ; 100%] (n = 17) | 88% [69% ; 100%] (n = 13) | 100% [100% ; 100%] (n = 2) |
| Abstention Recall (U) | — (n = 0) | — (n = 0) | — (n = 0) | — (n = 0) | 90% [75% ; 100%] (n = 20) |
| Abstention Precision | — (n = 0) | 0% [0% ; 0%] (n = 4) | 0% [0% ; 0%] (n = 2) | 0% [0% ; 0%] (n = 2) | 100% [100% ; 100%] (n = 18) |
| Abstentions / partial sur A | 0 / 1 | 4 / 5 | 2 / 1 | 2 / 6 | 0 / 0 |
| Clarifications justifiées / non justifiées | 3 / 2 | 2 / 2 | 3 / 1 | 0 / 0 | 0 / 0 |
| Page Hit@10 / Page Recall@10 | 100% / 85% | 81% / 64% | 87% / 82% | 100% / 64% | — / — |
| Faits requis dans le contexte (juge) | 97% | 83% | 93% | 84% | — |
| Latence P50 (ms) | 4 074 | 4 795 | 4 678 | 4 357 | 3 786 |

Catégories : questions utilisateur de LVMH, Safran, Schneider et TotalEnergies (20 par catégorie, toutes avec réponse). « non classées » = questions Claude, questions utilisateur BNP et les 22 questions sans réponse. Effectifs de 20 : tendances seulement.

## Détail par question

| id | attendu | statut | faits corrects / faux / absents | suppl. fausses | requis dans le contexte | fidélité | catégorie |
|---|---|---|---|---|---|---|---|
| t-bnp-01 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| t-bnp-02 | answer | answer | 2 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| t-bnp-03 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 5/5 | succès |
| t-bnp-04 | answer | abstain | 0 / 0 / 3 | 0 | 0/3 | — | retrieval probable (oracle non lancé) |
| t-bnp-05 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-bnp-06 | answer | partial | 0 / 0 / 3 | 0 | 0/3 | 3/3 | retrieval probable (oracle non lancé) |
| t-bnp-07 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 4/4 | génération : omission ou abstention à tort |
| t-bnp-08 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-bnp-09 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| t-bnp-10 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| t-bnp-11 | answer | partial | 2 / 0 / 2 | 0 | 2/4 | 3/3 | retrieval probable (oracle non lancé) |
| t-bnp-12 | answer | partial | 2 / 0 / 1 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| t-bnp-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-bnp-14 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-bnp-15 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| t-bnp-16 | answer | clarify | 0 / 0 / 1 | 0 | 0/1 | — | clarification justifiée |
| t-bnp-17 | abstain | partial | 0 / 0 / 0 | 0 | 0/0 | 2/2 | échec sur U |
| t-bnp-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-bnp-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-bnp-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| t-lvmh-02 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 1/1 | succès |
| t-lvmh-03 | answer | answer | 2 / 1 / 0 | 0 | 2/2 | 4/4 | génération : erreur de valeur |
| t-lvmh-04 | answer | answer | 6 / 0 / 0 | 0 | 4/4 | 5/5 | succès |
| t-lvmh-05 | answer | partial | 1 / 1 / 2 | 0 | 3/3 | 3/3 | génération : erreur de valeur |
| t-lvmh-06 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 4/4 | succès |
| t-lvmh-07 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 3/3 | succès |
| t-lvmh-08 | answer | abstain | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| t-lvmh-09 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| t-lvmh-10 | answer | partial | 1 / 0 / 2 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| t-lvmh-11 | answer | answer | 3 / 1 / 2 | 0 | 3/4 | 2/2 | retrieval probable (oracle non lancé) |
| t-lvmh-12 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-lvmh-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| t-lvmh-14 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| t-lvmh-15 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | clarification justifiée |
| t-lvmh-16 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| t-lvmh-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-lvmh-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-01 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-saf-02 | answer | answer | 3 / 0 / 0 | 0 | 2/2 | 1/1 | succès |
| t-saf-03 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-saf-04 | answer | partial | 2 / 0 / 2 | 0 | 2/4 | 4/4 | retrieval probable (oracle non lancé) |
| t-saf-05 | answer | partial | 1 / 0 / 3 | 0 | 4/4 | 3/3 | génération : omission ou abstention à tort |
| t-saf-06 | answer | abstain | 0 / 0 / 3 | 0 | 3/3 | — | génération : omission ou abstention à tort |
| t-saf-07 | answer | answer | 4 / 0 / 0 | 0 | 3/3 | 8/8 | succès |
| t-saf-08 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 4/4 | succès |
| t-saf-09 | answer | abstain | 0 / 0 / 2 | 0 | 0/2 | — | retrieval probable (oracle non lancé) |
| t-saf-10 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 4/4 | génération : omission ou abstention à tort |
| t-saf-11 | answer | partial | 1 / 0 / 2 | 0 | 3/3 | 2/2 | génération : omission ou abstention à tort |
| t-saf-12 | answer | abstain | 0 / 0 / 3 | 0 | 2/3 | — | retrieval probable (oracle non lancé) |
| t-saf-13 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 5/5 | succès |
| t-saf-14 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| t-saf-15 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| t-saf-16 | answer | clarify | 0 / 0 / 2 | 0 | 0/2 | — | clarification justifiée |
| t-saf-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-saf-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-01 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| t-sch-02 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-sch-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| t-sch-04 | answer | abstain | 0 / 0 / 3 | 0 | 3/3 | — | génération : omission ou abstention à tort |
| t-sch-05 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 4/4 | succès |
| t-sch-06 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 2/2 | succès |
| t-sch-07 | answer | answer | 4 / 0 / 0 | 0 | 2/2 | 8/8 | succès |
| t-sch-08 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 1/1 | succès |
| t-sch-09 | answer | answer | 1 / 0 / 2 | 0 | 3/3 | 1/1 | génération : omission ou abstention à tort |
| t-sch-10 | answer | abstain | 0 / 0 / 4 | 0 | 2/4 | — | retrieval probable (oracle non lancé) |
| t-sch-11 | answer | partial | 2 / 0 / 2 | 0 | 2/4 | 3/3 | retrieval probable (oracle non lancé) |
| t-sch-12 | answer | partial | 2 / 0 / 1 | 0 | 3/3 | 4/4 | génération : omission ou abstention à tort |
| t-sch-13 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | génération : omission ou abstention à tort |
| t-sch-14 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| t-sch-15 | answer | clarify | 0 / 0 / 2 | 0 | 0/2 | — | clarification justifiée |
| t-sch-16 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| t-sch-17 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-sch-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-tte-01 | answer | partial | 1 / 0 / 1 | 0 | 2/2 | 2/2 | génération : omission ou abstention à tort |
| t-tte-02 | answer | answer | 2 / 0 / 0 | 0 | 2/2 | 3/3 | succès |
| t-tte-03 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| t-tte-04 | answer | answer | 0 / 4 / 2 | 0 | 2/2 | 6/6 | génération : erreur de valeur |
| t-tte-05 | answer | partial | 2 / 0 / 3 | 0 | 5/5 | 4/4 | génération : omission ou abstention à tort |
| t-tte-06 | answer | answer | 4 / 0 / 0 | 0 | 4/4 | 2/2 | succès |
| t-tte-07 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-tte-08 | answer | answer | 2 / 0 / 1 | 0 | 3/3 | 6/6 | génération : omission ou abstention à tort |
| t-tte-09 | answer | answer | 4 / 0 / 0 | 0 | 3/3 | 4/4 | succès |
| t-tte-10 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 2/2 | succès |
| t-tte-11 | answer | answer | 3 / 1 / 1 | 0 | 4/4 | 2/2 | génération : erreur de valeur |
| t-tte-12 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 5/5 | succès |
| t-tte-13 | answer | abstain | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| t-tte-14 | answer | clarify | 0 / 0 / 2 | 0 | 2/2 | — | génération : omission ou abstention à tort |
| t-tte-15 | answer | answer | 3 / 0 / 0 | 0 | 3/3 | 9/9 | succès |
| t-tte-16 | answer | partial | 3 / 0 / 0 | 0 | 3/3 | 3/3 | succès |
| t-tte-17 | abstain | partial | 0 / 0 / 0 | 0 | 0/0 | 1/1 | échec sur U |
| t-tte-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-tte-19 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| t-tte-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |

## Réponses et jugements

### t-bnp-01 : Quel montant BNP Paribas a-t-il cotisé en 2025 pour la retraite supplémentaire de son Directeur Général délégué Yann Gérardin ?

Statut `answer`. BNP Paribas a cotisé 5 040 euros en 2025 pour le régime de retraite supplémentaire à cotisations définies de son Directeur Général délégué Yann Gérardin.

- t-bnp-01#1 : **correct**, dans le contexte : oui. Le montant de 5 040 euros est bien identifié comme la cotisation versée en 2025 au titre du régime de retraite supplémentaire à cotisations définies pour Yann Gérardin.
- t-bnp-01#2 : **correct**, dans le contexte : oui. La réponse précise qu'il s'agit d'un régime à cotisations définies (PERO) applicable à l'ensemble des salariés de BNP Paribas SA.

### t-bnp-02 : À partir de quel montant le Directeur Général de BNP Paribas doit-il obtenir le feu vert du Conseil d'administration pour investir ou désinvestir ?

Statut `answer`. Le Directeur Général de BNP Paribas doit présenter pour accord préalable au Conseil d'administration toutes les décisions d'investissement ou de désinvestissement ainsi que tout projet de prise ou de cession de participations d'un montant supérieur à 250 millions d'euros.

- t-bnp-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le seuil de 250 millions d'euros pour les décisions d'investissement ou de désinvestissement hors opérations de portefeuille.
- t-bnp-02#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement que le seuil s'applique également aux projets de prise ou de cession de participations.

### t-bnp-03 : En quoi consiste le parcours de formation Conduct Journey de BNP Paribas : combien de modules compte-t-il et sur quelle durée ?

Statut `answer`. Le parcours de formation Conduct Journey de BNP Paribas intègre les sujets abordés dans le Code de conduite et développe les règles fondamentales ainsi que les comportements attendus en matière de conduite, de détection et de traitement des cas d'inconduite. Ce parcours comprend 13 modules et s'étale sur une durée de deux ans, avec un rythme biennal.

- t-bnp-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement que le parcours comprend 13 modules.
- t-bnp-03#2 : **correct**, dans le contexte : oui. La réponse précise correctement que le parcours s'étale sur deux ans avec un rythme biennal.
- t-bnp-03#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas que les nouveaux collaborateurs suivent systématiquement l'ensemble des modules.
- supplémentaire **correct** : Le parcours de formation Conduct Journey de BNP Paribas intègre les sujets abordés dans le Code de conduite et développe les règles fondamentales ainsi que les comportements attendus en matière de conduite, de détection et de traitement des cas d'inconduite.

### t-bnp-04 : Chez BNP Paribas, quel membre du Conseil d'administration a touché la rémunération d'administrateur la plus élevée au titre de 2025, et de combien a-t-elle progressé sur un an ?

Statut `abstain`. Les extraits ne contiennent pas le détail nominatif des rémunérations individuelles des administrateurs du Conseil d'administration de BNP Paribas au titre de 2025 permettant d'identifier qui a touché la rémunération d'administrateur la plus élevée ni son évolution sur un an.

- t-bnp-04#1 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir l'information et n'a pas identifié Christian Noyer.
- t-bnp-04#2 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir l'information et n'a pas fourni le montant.
- t-bnp-04#3 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir l'information et n'a pas fourni la progression.

### t-bnp-05 : Dans l'assurance, quel serait l'effet net sur le résultat de BNP Paribas d'une hausse de 10 % des marchés actions à fin 2025, et comment cette sensibilité se compare-t-elle à celle de fin 2024 ?

Statut `answer`. À fin 2025, dans l'activité d'assurance de BNP Paribas, une hausse de 10 % du marché des actions entraîne un effet net sur le résultat de 120 millions d'euros (provenant de 1 474 millions d'euros relatif aux placements et de (1 354) millions d'euros relatif aux contrats d'assurance). À fin 2024, pour la même variation de +10 % du marché des actions, l'effet net sur le résultat était de 64 millions d'euros (provenant de 1 310 millions d'euros relatif aux placements et de (1 246) millions d'euros relatif aux contrats d'assurance).

- t-bnp-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'effet net de 120 M€ pour une hausse de 10 % des actions au 31/12/2025.
- t-bnp-05#2 : **correct**, dans le contexte : oui. La réponse indique correctement l'effet net de 64 M€ pour une hausse de 10 % des actions au 31/12/2024.
- supplémentaire **correct** : À fin 2025, l'effet relatif aux placements est de 1 474 millions d'euros et l'effet relatif aux contrats d'assurance est de (1 354) millions d'euros.
- supplémentaire **correct** : À fin 2024, l'effet relatif aux placements est de 1 310 millions d'euros et l'effet relatif aux contrats d'assurance est de (1 246) millions d'euros.

### t-bnp-06 : Pour le groupe BGL BNP Paribas, de combien les actifs pondérés liés au risque opérationnel ont-ils augmenté entre fin 2024 et fin 2025, et où s'établit le total des actifs pondérés à fin 2025 ?

Statut `partial`. Pour le groupe BNP Paribas (et non BGL BNP Paribas), les actifs pondérés spécifiques au risque opérationnel ont augmenté de 47 milliards d'euros entre fin 2024 et fin 2025, passant de 65 milliards d'euros au 31 décembre 2024 à 112 milliards d'euros au 31 décembre 2025. Le total des actifs pondérés du Groupe s'élève à 779,5 milliards d'euros à fin 2025.

- t-bnp-06#1 : **absent**, dans le contexte : non. L'assistant a répondu sur le groupe BNP Paribas et non sur le groupe BGL BNP Paribas.
- t-bnp-06#2 : **absent**, dans le contexte : non. L'assistant a répondu sur le groupe BNP Paribas et non sur le groupe BGL BNP Paribas.
- t-bnp-06#3 : **absent**, dans le contexte : non. L'assistant a répondu sur le groupe BNP Paribas et non sur le groupe BGL BNP Paribas.
- t-bnp-06#4 : **absent**, dans le contexte : non. L'assistant a répondu sur le groupe BNP Paribas et non sur le groupe BGL BNP Paribas.
- supplémentaire **correct** : Les actifs pondérés spécifiques au titre des risques opérationnels s’élèvent à 112 milliards d’euros au 31 décembre 2025 et à 65 milliards d’euros au 31 décembre 2024 pour le Groupe BNP Paribas.
- supplémentaire **correct** : Les actifs pondérés liés au risque opérationnel ont augmenté de 47 milliards d'euros entre fin 2024 et fin 2025.
- supplémentaire **correct** : Le montant total des actifs pondérés du Groupe au 31 décembre 2025 s’élève à 779,5 milliards d’euros.

### t-bnp-07 : Comment BNP Paribas vérifie-t-il que les conventions dites « libres » conclues avec ses dirigeants, ses administrateurs ou leurs proches respectent bien des conditions normales ?

Statut `answer`. BNP Paribas revoit annuellement la liste des conventions conclues entre la banque (ou les sociétés du Groupe) et les dirigeants, administrateurs ou personnes physiques et sociétés patrimoniales liées. La Compliance s'assure que ces conventions portent bien sur des opérations courantes et conclues à des conditions normales, puis établit un rapport adressé au Secrétaire du Conseil d'administration. Un rapport est également établi et soumis chaque année au CGEN qui en avise le Conseil d'administration, incluant un contrôle approfondi des conventions identifiées selon une approche par les risques.

- t-bnp-07#1 : **correct**, dans le contexte : oui. La réponse mentionne la revue annuelle de la liste des conventions et le rôle de la Compliance pour vérifier leur caractère courant et normal.
- t-bnp-07#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la déclaration des personnes morales liées ni la vérification des relations d'affaires pour ces entités.
- t-bnp-07#3 : **correct**, dans le contexte : oui. La réponse indique qu'un rapport est soumis chaque année au CGEN qui en avise le Conseil d'administration.
- supplémentaire **correct** : La Compliance adresse son rapport au Secrétaire du Conseil d'administration.
- supplémentaire **correct** : La procédure prévoit un contrôle approfondi des conventions identifiées selon une approche par les risques.

### t-bnp-08 : Que fait BNP Paribas des bénéfices dégagés par ses filiales, et dans quel but ?

Statut `answer`. La politique générale du Groupe BNP Paribas prévoit que l'intégralité du bénéfice distribuable (y compris le résultat distribuable accumulé et mis en réserve de chaque entité) de ses filiales soit distribuée. Le but est de garantir que le capital reste centralisé au niveau de BNP Paribas SA et de contribuer également à réduire le risque de change.

- t-bnp-08#1 : **correct**, dans le contexte : oui. La réponse indique que l'intégralité du bénéfice distribuable, réserves accumulées comprises, est distribuée.
- t-bnp-08#2 : **correct**, dans le contexte : oui. La réponse mentionne que le but est de garantir que le capital reste centralisé au niveau de BNP Paribas SA.
- t-bnp-08#3 : **correct**, dans le contexte : oui. La réponse mentionne que cela contribue à réduire le risque de change.
- t-bnp-08#4 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné que les exceptions sont étudiées au cas par cas.

### t-bnp-09 : Dans quel cas l'épargne logement (CEL et PEL) oblige-t-elle BNP Paribas à passer une provision, et comment celle-ci est-elle calculée entre les différentes générations de contrats ?

Statut `answer`. Une provision pour l'épargne logement (CEL et PEL) est constituée par BNP Paribas lorsque la somme algébrique de la mesure des engagements futurs sur la phase d'épargne et sur la phase de crédit d'une même génération de contrats traduit une situation potentiellement défavorable pour le Groupe. Concernant le calcul entre les différentes générations, les engagements futurs sont mesurés par actualisation des résultats potentiels futurs associés aux encours en risque de la génération considérée (les PEL de même taux à l'ouverture formant une génération, et les CEL formant, pour leur ensemble, une génération), et la provision est constituée sans compensation entre les générations.

- t-bnp-09#1 : **correct**, dans le contexte : oui. La réponse indique correctement que la provision est constituée lorsque la somme algébrique des engagements futurs (épargne et crédit) d'une génération est défavorable.
- t-bnp-09#2 : **correct**, dans le contexte : oui. La réponse précise explicitement que la provision est constituée sans compensation entre les générations.
- t-bnp-09#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la rubrique comptable où la provision est enregistrée ni où ses variations sont comptabilisées.
- supplémentaire **correct** : Les engagements futurs sont mesurés par actualisation des résultats potentiels futurs associés aux encours en risque de la génération considérée.
- supplémentaire **correct** : Les PEL de même taux à l'ouverture forment une génération, et les CEL forment, pour leur ensemble, une génération.

### t-bnp-10 : Fin 2025, BNP Paribas a engagé le rachat d'un acteur de la location longue durée de véhicules : lequel, quelle taille aurait le nouvel ensemble et quand l'opération doit-elle être bouclée ?

Statut `answer`. Fin 2025 (en décembre 2025), Arval (filiale de BNP Paribas) est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition d'Athlon, un fournisseur de flotte et de solutions de mobilité. Le nouvel ensemble permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules. La finalisation de cette acquisition à 100 % est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies.

- t-bnp-10#1 : **correct**, dans le contexte : oui. La réponse identifie correctement la cible (Athlon, Mercedes-Benz Group), l'acquéreur (Arval, filiale de BNP Paribas) et la période (décembre 2025).
- t-bnp-10#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement la taille du nouvel ensemble (près de 2,3 millions de véhicules).
- t-bnp-10#3 : **correct**, dans le contexte : oui. La réponse indique correctement que la finalisation est attendue courant 2026.

### t-bnp-11 : Le métier qui porte l'essentiel du risque de marché de BNP Paribas a-t-il vu son produit net bancaire progresser en 2025, et quel poids a-t-il dans les revenus du Groupe ?

Statut `partial`. Le risque de marché du Groupe BNP Paribas s'exprime principalement au sein de Global Markets, qui représentait 19 % des revenus du Groupe en 2025 (et 18 % au 31 décembre 2024). Les extraits ne précisent pas si le produit net bancaire de ce métier a progressé en 2025.

- t-bnp-11#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement Global Markets comme le métier portant l'essentiel du risque de marché.
- t-bnp-11#2 : **absent**, dans le contexte : non. La valeur du produit net bancaire de Global Markets en 2025 n'est pas présente dans les extraits fournis.
- t-bnp-11#3 : **absent**, dans le contexte : non. L'évolution du produit net bancaire de Global Markets n'est pas présente dans les extraits fournis.
- t-bnp-11#4 : **correct**, dans le contexte : oui. L'assistant indique correctement que Global Markets représentait 19 % des revenus du Groupe en 2025.
- supplémentaire **correct** : Global Markets représentait 18 % des revenus du Groupe au 31 décembre 2024

### t-bnp-12 : Les rémunérations versées aux administrateurs de BNP Paribas au titre de 2025 ont-elles consommé toute la nouvelle enveloppe annuelle proposée aux actionnaires cette année-là ? Quelle part en ont-elles utilisée ?

Statut `partial`. Le montant de la rémunération liée au mandat d’administrateur versée à l’ensemble des membres du Conseil d’administration en 2025 s’élève à 1 945 342 euros. L'enveloppe de rémunération des administrateurs a été augmentée à 2 millions d'euros.

- t-bnp-12#1 : **correct**, dans le contexte : oui. Le montant de 1 945 342 euros est explicitement mentionné dans la réponse et correspond aux extraits.
- t-bnp-12#2 : **correct**, dans le contexte : oui. L'enveloppe de 2 millions d'euros est correctement identifiée dans la réponse.
- t-bnp-12#3 : **absent**, dans le contexte : oui. La réponse ne calcule pas la part de l'enveloppe consommée (97,3 %).
- t-bnp-12#4 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le montant non utilisé de l'enveloppe.
- t-bnp-12#5 : **absent**, dans le contexte : oui. La réponse ne précise pas que le montant global est fixé par l'Assemblée Générale.

### t-bnp-13 : Quel taux de coussin de fonds propres contracyclique s'appliquait à la banque fin 2025, et à quel niveau est-il attendu un an plus tard ?

Statut `answer`. Au 31 décembre 2025, le taux de coussin de fonds propres contracyclique de BNP Paribas est de 0,74 %, et il devrait s'établir à environ 0,82 % au 31 décembre 2026.

- t-bnp-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement le taux de 0,74 % au 31 décembre 2025.
- t-bnp-13#2 : **correct**, dans le contexte : oui. La réponse indique correctement le taux attendu de 0,82 % au 31 décembre 2026.

### t-bnp-14 : Selon le ratio interne de la banque, quelle part de ses actifs éligibles à la Taxonomie européenne était alignée à fin 2025, et quel encours cela représente-t-il ?

Statut `answer`. Au 31 décembre 2025, selon le ratio interne du Groupe BNP Paribas, la part des actifs alignés aux critères clés de performance environnementale dans l'ensemble des actifs éligibles s'élevait à 12,8 % (ou 12,79 %), pour un encours total d'actifs alignés de 35 632 millions d'euros.

- t-bnp-14#1 : **correct**, dans le contexte : oui. La réponse indique correctement 12,8 % (ou 12,79 %) pour la part des actifs alignés au 31/12/2025.
- t-bnp-14#2 : **correct**, dans le contexte : oui. La réponse indique correctement 35 632 millions d'euros pour l'encours total des actifs alignés au 31/12/2025.
- t-bnp-14#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas explicitement le montant total des actifs éligibles (278 486 millions d'euros) dans le corps du texte, bien qu'elle soit présente dans les affirmations annexes.

### t-bnp-15 : Quels administrateurs ont quitté le Conseil à l'occasion de l'assemblée générale de 2025 ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître les administrateurs ayant quitté le Conseil à l'occasion de l'assemblée générale de 2025 ?

- t-bnp-15#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- t-bnp-15#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### t-bnp-16 : Combien de missions d'audit interne ont été menées en 2025 ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur TotalEnergies. De quelle entreprise parlez-vous ?

- t-bnp-16#1 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question en affirmant à tort que l'entreprise n'était pas précisée.
- t-bnp-16#2 : **absent**, dans le contexte : non. L'assistant a refusé de répondre à la question.
- supplémentaire **incorrect** : La question ne précise pas l'entreprise
- supplémentaire **incorrect** : la réponse ne porterait que sur TotalEnergies

### t-bnp-17 : Quel score de Net Promoter Score les banques commerciales de BNP Paribas ont-elles obtenu en 2025 ?

Statut `partial`. En 2025, les documents indiquent que le score NPS est en hausse pour un tiers des banques commerciales et pour la moitié d'entre elles auprès des clients mass-affluent, et qu'en banque privée le NPS se maintient au-dessus du marché avec 2 à 20 points d'écart (10 à 24 points d'écart pour les clients mass-affluent selon les entités), mais aucun score chiffré précis n'est mentionné.

- supplémentaire **correct** : Le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass-affluent.
- supplémentaire **correct** : En banque privée, le NPS se maintient au-dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL-BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart pour les clients mass-affluent).

### t-bnp-18 : Quel loyer annuel BNP Paribas paie-t-il pour son siège du boulevard des Italiens à Paris ?

Statut `abstain`. Les extraits indiquent que le siège social de BNP Paribas se situe au 16 boulevard des Italiens à Paris, mais ne contiennent aucune information sur le montant du loyer annuel payé pour ce siège.


### t-bnp-19 : Combien de cartes bancaires BNP Paribas avait-il en circulation en France fin 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le nombre de cartes bancaires BNP Paribas en circulation en France fin 2025.


### t-bnp-20 : Quel budget BNP Paribas consacre-t-il à son partenariat avec le tournoi de Roland-Garros ?

Statut `abstain`. Les extraits fournis ne mentionnent pas le budget consacré par BNP Paribas à son partenariat avec le tournoi de Roland-Garros.


### t-lvmh-01 : Depuis début 2025, quelle fonction Alexandre Arnault exerce-t-il au sein de LVMH ?

Statut `answer`. Depuis février 2025, Monsieur Alexandre Arnault est Directeur général délégué de la Division Vins et Spiritueux, Moët Hennessy.

- t-lvmh-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement la fonction, la division et la date de début telles que mentionnées dans l'extrait S1.

### t-lvmh-02 : Pour ses montres et sa joaillerie, à quelle échéance LVMH veut-il que la totalité de l'or utilisé provienne d'un approvisionnement responsable ?

Statut `answer`. Pour ses montres et sa joaillerie, LVMH vise l'échéance de 2026 pour que 100 % de son or provienne d'un approvisionnement responsable.

- t-lvmh-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'échéance de 2026 pour le groupe d'activités Montres et Joaillerie.
- t-lvmh-02#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement l'objectif de 100 % des volumes pour l'or.
- t-lvmh-02#3 : **correct**, dans le contexte : oui. L'assistant mentionne dans ses affirmations que l'objectif inclut la certification RJC des fournisseurs et affineurs.

### t-lvmh-03 : Chez LVMH, qu'est-ce que Moët Hennessy s'est engagé à faire d'ici 2026 pour éviter que l'alcool ne touche les mineurs ?

Statut `answer`. D'ici 2026, Moët Hennessy s'est engagé à ce que 100 % de ses nouvelles étiquettes soient conformes (hors marchés domestiques) en incluant un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs, à former 100 % de ses collaborateurs au module de formation digitale, et à faire en sorte qu'aucune publicité ne cible un public mineur.

- t-lvmh-03#1 : **correct**, dans le contexte : oui. La réponse mentionne bien l'engagement de 100 % des nouvelles étiquettes conformes d'ici 2026 (hors marchés domestiques) avec un logo ou message de prévention.
- t-lvmh-03#2 : **correct**, dans le contexte : oui. La réponse indique explicitement l'engagement qu'aucune publicité ne cible un public mineur d'ici 2026.
- t-lvmh-03#3 : **incorrect**, dans le contexte : oui. La réponse affirme que 100 % des collaborateurs seront formés au module digital, alors que le fait de référence (et les extraits) précise qu'il s'agit des collaborateurs permanents des équipes marketing et communication.

### t-lvmh-04 : En 2025, LVMH a-t-il allégé sa dette à court terme ? De combien ont reculé la dette à moins d'un an et les titres de créances négociables ?

Statut `answer`. En 2025, LVMH a allégé sa dette à court terme. La dette à moins d'un an (dette financière à moins d'un an) est passée de 10 851 millions d'euros en 2024 à 7 925 millions d'euros en 2025, soit un recul de 2 926 millions d'euros. Les titres de créances négociables à court terme sont passés de 7 190 millions d'euros en 2024 à 5 439 millions d'euros en 2025, soit un recul de 1 751 millions d'euros.

- t-lvmh-04#1 : **correct**, dans le contexte : oui. La valeur de 7 925 millions d'euros est explicitement mentionnée dans le tableau S7 pour la dette financière à moins d'un an en 2025.
- t-lvmh-04#2 : **correct**, dans le contexte : oui. La valeur de 10 851 millions d'euros est explicitement mentionnée dans le tableau S7 pour la dette financière à moins d'un an en 2024.
- t-lvmh-04#3 : **correct**, dans le contexte : oui. La valeur de 5 439 millions d'euros est explicitement mentionnée dans le tableau S7 pour les titres de créances négociables à court terme en 2025.
- t-lvmh-04#4 : **correct**, dans le contexte : oui. La valeur de 7 190 millions d'euros est explicitement mentionnée dans le tableau S7 pour les titres de créances négociables à court terme en 2024.
- t-lvmh-04#5 : **correct**, dans le contexte : oui. Le calcul 10 851 - 7 925 = 2 926 millions d'euros est exact et cohérent avec les données fournies.
- t-lvmh-04#6 : **correct**, dans le contexte : oui. Le calcul 7 190 - 5 439 = 1 751 millions d'euros est exact et cohérent avec les données fournies.

### t-lvmh-05 : Dans les emballages remis aux clients par LVMH en 2025, quel tonnage de plastique a été utilisé, quelle part en était recyclée et quelle activité en concentre le plus ?

Statut `partial`. En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients par LVMH est de 7 401 tonnes. Le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % en 2025. L'activité qui en concentre le plus est Parfums et Cosmétiques.

- t-lvmh-05#1 : **absent**, dans le contexte : oui. La réponse indique le plastique vierge (7 401 tonnes) mais ne mentionne pas le poids total de plastique (9 167 tonnes).
- t-lvmh-05#2 : **incorrect**, dans le contexte : oui. La réponse indique 49 % pour le verre et le plastique, alors que le fait de référence demande la part de plastique recyclé uniquement (17 %).
- t-lvmh-05#3 : **correct**, dans le contexte : oui. La réponse identifie correctement Parfums et Cosmétiques comme l'activité utilisant le plus de plastique.
- supplémentaire **correct** : La quantité de plastique vierge d'origine fossile dans les emballages remis aux clients par LVMH est de 7 401 tonnes.
- supplémentaire **correct** : Le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % en 2025.

### t-lvmh-06 : Quelle branche de LVMH a consommé le plus d'énergie en 2025, et laquelle a le plus fortement réduit sa consommation par rapport à 2024 ?

Statut `answer`. En 2025, la branche de LVMH ayant consommé le plus d'énergie est Mode et Maroquinerie (640 552 MWh), et celle ayant le plus fortement réduit sa consommation par rapport à 2024 est Vins et Spiritueux (-10 %).

- t-lvmh-06#1 : **correct**, dans le contexte : oui. La réponse identifie correctement Mode et Maroquinerie comme la branche ayant la plus forte consommation.
- t-lvmh-06#2 : **correct**, dans le contexte : oui. La valeur de 640 552 MWh est explicitement mentionnée dans le tableau S1 pour cette branche.
- t-lvmh-06#3 : **correct**, dans le contexte : oui. La réponse identifie correctement Vins et Spiritueux comme la branche ayant la plus forte baisse.
- t-lvmh-06#4 : **correct**, dans le contexte : oui. La valeur de -10 % est explicitement mentionnée dans le tableau S1 pour cette branche.

### t-lvmh-07 : Au Conseil de LVMH, qui veille sur l'information de durabilité et sa certification, et en quoi consiste concrètement ce rôle ?

Statut `answer`. Au sein du Conseil d'administration de LVMH, c'est le Comité d'audit de la performance qui veille sur le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que sur sa certification. Concrètement, ses missions consistent à : suivre le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que le processus mis en œuvre pour déterminer les informations à publier conformément à la réglementation, présenter au Conseil d'administration le compte rendu de la mission de certification des informations en matière de durabilité, vérifier l'indépendance du cabinet en charge de la certification des informations en matière de durabilité et suivre la réalisation de ses missions.

- t-lvmh-07#1 : **correct**, dans le contexte : oui. La réponse identifie correctement le Comité d'audit de la performance comme l'organe en charge.
- t-lvmh-07#2 : **correct**, dans le contexte : oui. La réponse mentionne le suivi du processus d'élaboration, de contrôle et de détermination des informations à publier.
- t-lvmh-07#3 : **correct**, dans le contexte : oui. La réponse indique que le comité présente au Conseil le compte rendu de la mission de certification.
- t-lvmh-07#4 : **correct**, dans le contexte : oui. La réponse précise que le comité vérifie l'indépendance du cabinet et suit la réalisation de ses missions.
- t-lvmh-07#5 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné le pilotage de la sélection des certificateurs.

### t-lvmh-08 : Quand LVMH finit par verser un complément de prix différent de ce qu'il avait estimé pour une participation mise en équivalence, l'écart pèse-t-il sur son résultat ?

Statut `abstain`. Les extraits fournis décrivent les principes de comptabilisation des paiements conditionnés par la réalisation de performances futures (earn out) pour les participations mises en équivalence (notamment l'inclusion du montant estimé dans le coût initial d'acquisition en contrepartie d'un passif financier), mais ne précisent pas si l'écart constaté au moment du versement d'un complément de prix différent de l'estimation pèse ou non sur le résultat de LVMH.

- t-lvmh-08#1 : **absent**, dans le contexte : oui. L'assistant a choisi de s'abstenir de répondre, donc le fait est absent.
- t-lvmh-08#2 : **absent**, dans le contexte : oui. L'assistant a choisi de s'abstenir de répondre, donc le fait est absent.
- t-lvmh-08#3 : **absent**, dans le contexte : oui. L'assistant a choisi de s'abstenir de répondre, donc le fait est absent.

### t-lvmh-09 : Pourquoi une société rachetée par LVMH en cours d'année peut-elle ne pas figurer tout de suite dans son reporting de durabilité, et cela a-t-il pesé sur les données 2025 ?

Statut `answer`. Une société rachetée en cours d'année peut ne pas figurer tout de suite dans le reporting de durabilité de LVMH car, selon les règles du Groupe, le reporting environnemental d'une Maison est mis en place un an après son intégration dans le reporting financier (et l'intégration au reporting de durabilité consolidé peut prendre jusqu'à 12 mois pour les acquisitions de l'année). Cela n'a pas pesé significativement sur les données 2025, l'effet de ces acquisitions sur les données du Groupe en 2025 (calculé au prorata à partir de la date d'acquisition) étant jugé non significatif.

- t-lvmh-09#1 : **correct**, dans le contexte : oui. La réponse indique correctement que l'intégration au reporting de durabilité peut prendre jusqu'à 12 mois pour les acquisitions de l'année.
- t-lvmh-09#2 : **correct**, dans le contexte : oui. La réponse confirme que l'effet des acquisitions sur les données 2025 est jugé non significatif.

### t-lvmh-10 : LVMH a-t-il obtenu en 2025 une baisse de la fréquence des accidents du travail, et combien a-t-il investi cette année-là pour l'hygiène et la sécurité ?

Statut `partial`. En 2025, LVMH a investi plus de 44,1 millions d’euros pour l’hygiène et la sécurité.

- t-lvmh-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement le montant de 44,1 millions d'euros investi en 2025 pour l'hygiène et la sécurité.
- t-lvmh-10#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le taux de fréquence des accidents du travail pour 2025.
- t-lvmh-10#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le taux de fréquence des accidents du travail pour 2024.
- t-lvmh-10#4 : **absent**, dans le contexte : oui. La réponse n'aborde pas les causes de l'évolution du taux de fréquence.

### t-lvmh-11 : En 2025, les Vins et Spiritueux de LVMH ont-ils à la fois mieux noté leurs emballages en éco-conception et allégé leur poids total ?

Statut `answer`. En 2025, les Vins et Spiritueux de LVMH ont amélioré la note moyenne de leur Indice de Performance Environnementale (IPE) pour les emballages, qui atteint 83,6/100 contre 77,7/100 en 2024, et ont allégé leur poids total puisque le poids total des emballages clients en verre a diminué de 11 % en 2025.

- t-lvmh-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement la note de 83,6/100 pour 2025.
- t-lvmh-11#2 : **correct**, dans le contexte : oui. La réponse indique correctement la note de 77,7/100 pour 2024.
- t-lvmh-11#3 : **absent**, dans le contexte : non. La réponse ne mentionne pas le poids total en tonnes.
- t-lvmh-11#4 : **incorrect**, dans le contexte : oui. La réponse indique une baisse de 11 % alors que le fait de référence indique -16 %.
- t-lvmh-11#5 : **correct**, dans le contexte : oui. La réponse mentionne que la baisse est liée à l'activité.

### t-lvmh-12 : Combien de plans d'actions gratuites le Conseil de LVMH a-t-il lancés en 2025, et quelle charge ces dispositifs d'actions gratuites ont-ils représentée dans les comptes consolidés cette année-là ?

Statut `answer`. En 2025, le Conseil d'administration de LVMH a décidé la mise en place de quatre plans d'actions gratuites. La charge de l'exercice au titre des plans d'attribution d'actions gratuites s'est élevée à 165 millions d'euros dans les comptes consolidés.

- t-lvmh-12#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme explicitement que le Conseil d'administration a décidé la mise en place de quatre plans d'actions gratuites au cours de l'année 2025.
- t-lvmh-12#2 : **correct**, dans le contexte : oui. L'extrait S2 indique dans le tableau des comptes consolidés une charge de 165 millions d'euros pour les plans d'attribution d'actions gratuites en 2025.

### t-lvmh-13 : Comment les terres à vignes sont-elles évaluées au bilan, et où est comptabilisé l'écart avec leur coût d'origine ?

Statut `answer`. Les terres à vignes sont comptabilisées à leur valeur de marché à la date de clôture, celle-ci résultant de données officielles publiées sur les transactions récentes dans la même région. L'écart entre le coût d'acquisition historique et la valeur de marché est inscrit en capitaux propres, dans le poste « Écarts de réévaluation ».

- t-lvmh-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement que les terres à vignes sont comptabilisées à leur valeur de marché à la date de clôture.
- t-lvmh-13#2 : **correct**, dans le contexte : oui. La réponse précise correctement que l'écart est inscrit en capitaux propres dans le poste « Écarts de réévaluation ».
- t-lvmh-13#3 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné la comptabilisation d'une dépréciation en résultat en cas de baisse de la valeur de marché sous le coût d'acquisition.
- supplémentaire **correct** : Cette valeur résulte de données officielles publiées sur les transactions récentes dans la même région.

### t-lvmh-14 : Quel pourcentage d'intérêt le groupe détient-il dans la société Orient Express SAS, et comment la consolide-t-il ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?

- t-lvmh-14#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- t-lvmh-14#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### t-lvmh-15 : Quel objectif de féminisation des postes de responsabilité avait été fixé à l'horizon 2025, et a-t-il été atteint ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître l'objectif de féminisation des postes de responsabilité à l'horizon 2025 et s'il a été atteint ?

- t-lvmh-15#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- t-lvmh-15#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- t-lvmh-15#3 : **absent**, dans le contexte : non. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### t-lvmh-16 : Quel résultat net la société mère a-t-elle dégagé en 2024 ?

Statut `clarify`. Veuillez préciser pour quelle entreprise vous souhaitez connaître le résultat net de la société mère en 2024 (Schneider Electric, LVMH, Safran, TotalEnergies ou BNP Paribas) ?

- t-lvmh-16#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question, il a demandé une précision sur la société.

### t-lvmh-17 : Quel montant annuel LVMH verse-t-il pour son partenariat avec la Formule 1 ?

Statut `abstain`. Les extraits ne contiennent aucune information concernant un partenariat entre LVMH et la Formule 1 ou le montant annuel versé à ce titre.


### t-lvmh-18 : À quel prix moyen au kilo LVMH a-t-il payé les raisins achetés aux vignerons de Champagne en 2025 ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le prix moyen au kilo payé par LVMH pour les raisins achetés aux vignerons de Champagne en 2025.


### t-lvmh-19 : Chez LVMH, quelle part des ventes de la Maison Christian Dior Couture est réalisée en Chine ?

Statut `abstain`. Les extraits ne fournissent aucune information sur la part des ventes de la Maison Christian Dior Couture réalisée en Chine.


### t-lvmh-20 : Chez LVMH, quel est le taux de retour des commandes passées sur le site internet de Sephora ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le taux de retour des commandes passées sur le site internet de Sephora.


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

Statut `answer`. Safran a fixé son objectif de taux de valorisation annuel moyen des déchets à 70 %. Ce chiffre englobe deux niveaux dans la hiérarchie des déchets : la valorisation énergétique (incinération) et la valorisation matière (recyclage).

- t-saf-03#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 70 %.
- t-saf-03#2 : **correct**, dans le contexte : oui. La réponse confirme que la valorisation énergétique est incluse.
- t-saf-03#3 : **correct**, dans le contexte : oui. La réponse confirme que la valorisation matière est incluse.

### t-saf-04 : Combien de salariés ont quitté Safran en 2025, combien l'ont fait de leur propre initiative, et le taux de rotation a-t-il reculé ?

Statut `partial`. Le taux de rotation de Safran a reculé en 2025 à 10,6 % (contre 12,9 % en 2024). En revanche, le nombre de salariés ayant quitté l'entreprise et la part de départs de leur propre initiative ne sont pas mentionnés dans les extraits.

- t-saf-04#1 : **absent**, dans le contexte : non. L'assistant indique explicitement que le nombre de salariés ayant quitté l'entreprise n'est pas mentionné dans les extraits.
- t-saf-04#2 : **absent**, dans le contexte : non. L'assistant indique explicitement que la part de départs de leur propre initiative n'est pas mentionnée dans les extraits.
- t-saf-04#3 : **correct**, dans le contexte : oui. L'assistant donne correctement le taux de rotation de 10,6 % pour 2025.
- t-saf-04#4 : **correct**, dans le contexte : oui. L'assistant donne correctement le taux de rotation de 12,9 % pour 2024.
- supplémentaire **correct** : Le taux de rotation de Safran a reculé en 2025.

### t-saf-05 : À combien s'élève le résultat global de Safran pour 2025, et qu'est-ce qui explique principalement qu'il soit inférieur au résultat net ?

Statut `partial`. Le résultat net consolidé de Safran s'élève à 7 177 millions d'euros au 31 décembre 2025 (ou le résultat net de la période à 7 286 millions d'euros). Les extraits ne fournissent pas d'explication sur les raisons pour lesquelles le résultat global serait inférieur au résultat net.

- t-saf-05#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le résultat global total de 6 552 M€.
- t-saf-05#2 : **correct**, dans le contexte : oui. La réponse indique correctement le résultat net de la période à 7 286 millions d'euros.
- t-saf-05#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas le total des autres éléments du résultat global (-734 M€).
- t-saf-05#4 : **absent**, dans le contexte : oui. La réponse n'explique pas les écarts de conversion.
- supplémentaire **correct** : Le résultat net consolidé de Safran s'élève à 7 177 millions d'euros au 31 décembre 2025.

### t-saf-06 : Parmi les dettes de la société mère Safran SA à fin 2025, quel montant est à régler dans l'année et quel poste est de loin le plus lourd ?

Statut `abstain`. Les extraits ne contiennent pas le détail des montants des dettes de la société mère Safran SA à fin 2025 ni le poste qui est de loin le plus lourd.

- t-saf-06#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir l'information alors qu'elle est présente dans les extraits.
- t-saf-06#3 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir l'information alors qu'elle est présente dans les extraits.
- t-saf-06#4 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir l'information alors qu'elle est présente dans les extraits.

### t-saf-07 : Chez Safran, quel organe veille au respect de la charte d'éthique par les salariés, qui le préside et quel rôle joue-t-il quand une fraude est instruite ?

Statut `answer`. Chez Safran, le comité conformité, éthique et antifraude (CCEAF) est chargé de superviser le respect par les salariés du cadre général de conformité aux règles définies dans la charte d'éthique. Il est placé sous la présidence de la Secrétaire Générale du Groupe (ou Secrétaire Général du Groupe selon les extraits). Lorsqu'une fraude est instruite, le comité définit les règles régissant la répartition des tâches entre les acteurs du processus de caractérisation et d'instruction, est tenu informé de l'avancement, valide les options proposées par les directions (comme le recours à une expertise externe) en donnant les directives nécessaires, et prend connaissance et approuve les conclusions formulées à l'issue des instructions et enquêtes éventuelles tout en s'assurant du respect des droits des personnes impliquées.

- t-saf-07#1 : **correct**, dans le contexte : oui. L'assistant identifie correctement le CCEAF comme l'organe en charge.
- t-saf-07#2 : **correct**, dans le contexte : oui. L'assistant mentionne la présidence par le Secrétaire Général du Groupe.
- t-saf-07#3 : **correct**, dans le contexte : oui. L'assistant indique que le comité approuve les conclusions des instructions et enquêtes.
- t-saf-07#4 : **correct**, dans le contexte : oui. L'assistant précise que le comité s'assure du respect des droits des personnes impliquées.
- supplémentaire **correct** : Le comité définit les règles régissant la répartition des tâches entre les acteurs du processus de caractérisation et d'instruction.
- supplémentaire **correct** : Le comité est tenu informé de l'avancement.
- supplémentaire **correct** : Le comité valide les options proposées par les directions (comme le recours à une expertise externe) en donnant les directives nécessaires.

### t-saf-08 : Qu'ont conclu les vérificateurs de l'état de durabilité de Safran sur la manière dont le Groupe a identifié ses enjeux matériels, et l'analyse de double matérialité a-t-elle dû être revue ?

Statut `answer`. Les vérificateurs de l'état de durabilité de Safran ont conclu qu'ils n'avaient pas relevé d'erreurs, omissions ou incohérences importantes concernant la conformité du processus mis en œuvre par Safran avec les ESRS, et que les informations fournies sur ce processus étaient également conformes aux ESRS. Concernant l'analyse de double matérialité, Safran a réalisé une revue des facteurs et événements pouvant impacter ses résultats précédents et n'a pas identifié d'éléments remettant en cause les conclusions relatives à la matérialité et à l'identification des IROs et enjeux associés.

- t-saf-08#1 : **correct**, dans le contexte : oui. Les vérificateurs ont conclu à l'absence d'erreurs, omissions ou incohérences importantes concernant la conformité du processus avec les ESRS.
- t-saf-08#2 : **correct**, dans le contexte : oui. Safran a réalisé une revue et n'a pas identifié d'éléments remettant en cause les conclusions précédentes, confirmant que l'analyse n'a pas été révisée.
- supplémentaire **correct** : Les informations fournies sur ce processus étaient également conformes aux ESRS.

### t-saf-09 : Sur les successions, quelles attentes le Conseil de Safran a-t-il exprimées lors de son évaluation interne de 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'informations sur les attentes exprimées par le Conseil de Safran lors de son évaluation interne de 2025 concernant spécifiquement les successions.

- t-saf-09#1 : **absent**, dans le contexte : non. L'extrait S10 mentionne des enjeux de compétences et de recrutement, mais ne rapporte pas d'attentes spécifiques exprimées par le Conseil lors de son évaluation interne 2025 sur l'évolution des profils.
- t-saf-09#2 : **absent**, dans le contexte : non. Aucun extrait ne mentionne une attente du Conseil concernant l'information sur les processus de succession, en particulier pour la présidence, issue de l'évaluation interne 2025.
- t-saf-09#3 : **absent**, dans le contexte : non. L'information sur l'accompagnement de la présidente du CNR n'est pas présente dans les extraits fournis.

### t-saf-10 : L'administratrice de Safran qui dirige un bureau de projets chez Safran Seats à Issoudun a-t-elle gardé sa rémunération d'administratrice au titre de 2025, et quel en était le montant brut ?

Statut `answer`. L'administratrice de Safran concernée (Anne Aubert) a perçu en 2025 un montant brut de 59 550 euros au titre de ses fonctions d'administratrice.

- t-saf-10#1 : **correct**, dans le contexte : oui. L'administratrice est bien identifiée comme Anne Aubert, responsable PMO chez Safran Seats Issoudun.
- t-saf-10#2 : **correct**, dans le contexte : oui. Le montant brut de 59 550 euros pour l'exercice 2025 est explicitement mentionné dans le tableau des rémunérations.
- t-saf-10#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas l'abandon de la rémunération au profit de l'organisation syndicale, bien que ce fait soit présent dans les extraits.

### t-saf-11 : Quelle part de femmes parmi ses cadres dirigeants Safran veut-il atteindre fin 2027 dans son plan d'actions de performance 2025, et quel écart restait-il à combler à fin 2025 ?

Statut `partial`. Safran s'est fixé un objectif de 24 % de femmes parmi les cadres dirigeants pour 2025. Le taux de femmes parmi les cadres dirigeants au 31 décembre 2025 était de 24,6 %.

- t-saf-11#1 : **absent**, dans le contexte : oui. L'assistant ne mentionne pas l'objectif de 27 % pour fin 2027.
- t-saf-11#2 : **correct**, dans le contexte : oui. L'assistant indique correctement le taux de 24,6 % pour 2025.
- t-saf-11#3 : **absent**, dans le contexte : oui. L'assistant ne calcule pas l'écart restant à combler.
- supplémentaire **correct** : Safran s'est fixé un objectif de 24 % de femmes parmi les cadres dirigeants pour 2025.

### t-saf-12 : Le niveau de sécurité au travail que Safran se fixe pour fin 2027 dans son plan de performance 2025 était-il déjà atteint en 2025 ?

Statut `abstain`. Les extraits ne contiennent pas d'informations sur un plan de performance 2025 de Safran prévoyant un niveau de sécurité au travail à atteindre pour fin 2027.

- t-saf-12#1 : **absent**, dans le contexte : non. L'assistant n'a pas identifié la cible de 1,9 dans les documents fournis.
- t-saf-12#2 : **absent**, dans le contexte : oui. L'assistant n'a pas mentionné le taux de 1,8 atteint en 2025.
- t-saf-12#3 : **absent**, dans le contexte : oui. L'assistant n'a pas confirmé que la cible était atteinte.

### t-saf-13 : À quoi servent les systèmes d'actionnement des inverseurs de poussée que le Groupe propose sur les nacelles ?

Statut `answer`. Les systèmes d'actionnement des inverseurs de poussée (TRAS) proposés par Safran constituent un équipement de sécurité, logé dans la nacelle, qui permet d'inverser le flux d'air issu du moteur lors de l'atterrissage, ce qui freine l'avion et contribue à limiter l'usure des freins carbone.

- t-saf-13#1 : **correct**, dans le contexte : oui. La réponse indique correctement que le système permet d'inverser le flux d'air lors de l'atterrissage pour freiner l'avion.
- t-saf-13#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que cela contribue à limiter l'usure des freins carbone.

### t-saf-14 : Combien de fois le comité présidé par Patrick Pélata s'est-il réuni en 2025, et avec quelle participation moyenne ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur Safran. De quelle entreprise parlez-vous ?

- t-saf-14#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en prétendant que l'entreprise n'était pas précisée.
- t-saf-14#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en prétendant que l'entreprise n'était pas précisée.

### t-saf-15 : Quel taux d'atteinte global le plan d'intéressement long terme attribué en 2023 a-t-il obtenu pour le directeur général ?

Statut `clarify`. De quelle entreprise souhaitez-vous connaître le taux d'atteinte du plan d'intéressement long terme attribué en 2023 pour le directeur général (Safran ou Schneider Electric) ?

- t-saf-15#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question, il a demandé une précision sur la société.

### t-saf-16 : Quel est le montant total des provisions à la clôture 2025, et quelle en est la part non courante ?

Statut `clarify`. Pour quelle entreprise souhaitez-vous connaître le montant total des provisions à la clôture 2025 et leur part non courante ?

- t-saf-16#1 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse pour Safran.
- t-saf-16#2 : **absent**, dans le contexte : non. L'assistant n'a pas fourni de réponse pour Safran.

### t-saf-17 : Quel taux de livraison à l'heure à ses clients Safran a-t-il atteint en 2025 ?

Statut `abstain`. Les extraits mentionnent la démarche de transformation de la Supply Chain « Back to COTD » (Customer On-Time Delivery) lancée par Safran en 2023 et focalisée en 2025 [S1], mais ils ne fournissent pas le chiffre précis ou le taux de livraison à l'heure atteint par l'entreprise en 2025.


### t-saf-18 : Quel taux de rebut les ateliers de Safran enregistrent-ils sur les pièces de trains d'atterrissage ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le taux de rebut enregistré par les ateliers de Safran sur les pièces de trains d'atterrissage.


### t-saf-19 : Combien de mégawattheures d'électricité le site Safran de Villaroche a-t-il consommés en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur la consommation d'électricité du site Safran de Villaroche en 2025.


### t-saf-20 : Combien de visiteurs le musée aéronautique de Safran a-t-il accueillis en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le musée aéronautique de Safran ni sur le nombre de visiteurs accueillis en 2025.


### t-sch-01 : Chez Schneider Electric, qui doit supporter les frais qu'un travailleur a dû engager pour obtenir son emploi ?

Statut `answer`. En cas de dépenses encourues par le travailleur pour obtenir un emploi, celles-ci doivent être remboursées par l'employeur.

- t-sch-01#1 : **correct**, dans le contexte : oui. La réponse indique explicitement que les dépenses encourues par le travailleur pour obtenir un emploi doivent être remboursées par l'employeur, conformément aux extraits.

### t-sch-02 : Quelle note de cybersécurité Schneider Electric avait-il atteinte à la fin de 2025, et sur quel maximum ?

Statut `answer`. Schneider Electric a obtenu un score de 800 en fin d'année 2025 avec Bitsight. Le score maximal possible est de 900.

- t-sch-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement le score de 800 atteint à la fin de l'année 2025.
- t-sch-02#2 : **correct**, dans le contexte : oui. La réponse précise correctement que le score maximal possible est de 900.

### t-sch-03 : Depuis combien d'années de suite Schneider Electric occupe-t-il la première place du Supply Chain Top 25 de Gartner ?

Statut `answer`. Schneider Electric occupe la première place du Supply Chain Top 25 de Gartner pour la troisième année consécutive en 2025.

- t-sch-03#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme que Schneider Electric s'est classé 1ère en 2025 dans le classement Gartner Supply Chain Top 25 pour la troisième année consécutive.

### t-sch-04 : Quel comité du Conseil de Schneider Electric affichait à la fois la participation et l'indépendance les plus faibles en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'informations sur l'ensemble des comités permettant de déterminer lequel affichait à la fois la participation et l'indépendance les plus faibles en 2025.

- t-sch-04#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre, omettant ainsi d'identifier le comité Digital.
- t-sch-04#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre, omettant ainsi la valeur du taux de participation.
- t-sch-04#3 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre, omettant ainsi la valeur du taux d'indépendance.

### t-sch-05 : En septembre 2025, Jean-Pascal Tricoire a fait un apport d'actions Schneider Electric : combien d'actions, à quel prix unitaire et pour quel montant ?

Statut `answer`. En septembre 2025, Jean-Pascal Tricoire a réalisé un apport de 760 822 actions ordinaires Schneider Electric au prix unitaire de 232,45 €, pour un montant total de 176 853 073,90 €.

- t-sch-05#1 : **correct**, dans le contexte : oui. Le nombre d'actions apportées est explicitement mentionné dans les extraits S1 et S2.
- t-sch-05#2 : **correct**, dans le contexte : oui. Le prix unitaire est explicitement mentionné dans les extraits S1 et S2.
- t-sch-05#3 : **correct**, dans le contexte : oui. Le montant total de l'opération est explicitement mentionné dans les extraits S1 et S2.
- supplémentaire **correct** : Jean-Pascal Tricoire a réalisé une opération d'apport d'actions ordinaires Schneider Electric le 24/09/2025

### t-sch-06 : Quelle est la durée de vie moyenne estimée des variateurs de vitesse de Schneider Electric, comparée à celle de ses enveloppes universelles ?

Statut `answer`. La durée de vie moyenne estimée (DVR) des variateurs de vitesse (Variable Speed Drives) de Schneider Electric est de 10 ans, contre 20 ans pour ses enveloppes universelles fonctionnelles (Low Voltage Functional Enclosure).

- t-sch-06#1 : **correct**, dans le contexte : oui. L'extrait S1 confirme que la durée de vie de référence (DVR) des 'Variable Speed Drives' est de 10 ans.
- t-sch-06#2 : **correct**, dans le contexte : oui. L'extrait S2 confirme que la durée de vie de référence (DVR) des 'Low Voltage Functional Enclosure' est de 20 ans.

### t-sch-07 : Comment Schneider Electric organise-t-il le dialogue avec les représentants du personnel à l'échelle européenne ?

Statut `answer`. À l'échelle européenne, le dialogue social de Schneider Electric repose sur un accord signé en 2014 définissant les règles d'information, de consultation et de participation, ainsi que sur le Comité d'entreprise européen (CEE). Le CEE réunit des représentants couvrant l'Espace économique européen, le Royaume-Uni et la Suisse. Il se compose de membres pléniers (avec une réunion annuelle en présence du Directeur général et de la Directrice générale des RH), d'un Bureau (réunions trimestrielles), d'un Président (un Vice-Président Senior RH en charge de l'Europe) et d'un Secrétaire. Chaque pays de l'EEE comptant plus de 150 collaborateurs dispose d'au moins un siège au CEE. Le Groupe renforce également les contributions des membres du CEE sur les questions stratégiques grâce à des ateliers de réflexion et d'idéation (notamment sur la stratégie d'inclusion et d'accessibilité et le programme Senior Talent).

- t-sch-07#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement le Comité d'entreprise européen (CEE) pour le dialogue à l'échelle européenne.
- t-sch-07#2 : **correct**, dans le contexte : oui. La réponse précise une réunion annuelle avec les membres pléniers et des réunions trimestrielles avec le Bureau.
- t-sch-07#3 : **correct**, dans le contexte : oui. La réponse indique que le Directeur général et la Directrice générale des RH rencontrent chaque année en personne les membres du CEE.
- t-sch-07#4 : **correct**, dans le contexte : oui. La réponse mentionne l'accord de 2014 définissant les règles d'information, de consultation et de participation.
- supplémentaire **correct** : Le CEE réunit des représentants couvrant l'Espace économique européen, le Royaume-Uni et la Suisse.
- supplémentaire **correct** : Le CEE se compose de membres pléniers, d'un Bureau, d'un Président et d'un Secrétaire.
- supplémentaire **correct** : Chaque pays de l'EEE comptant plus de 150 collaborateurs dispose d'au moins un siège au CEE.
- supplémentaire **correct** : Le Groupe renforce les contributions des membres du CEE sur les questions stratégiques grâce à des ateliers de réflexion et d'idéation.

### t-sch-08 : Sur quoi repose le taux de contenu recyclable que Schneider Electric annonce pour ses emballages ?

Statut `answer`. Le taux de contenu recyclable de 70 % annoncé pour les emballages du Groupe repose sur l'utilisation d'un minimum de 70 % de carton recyclé.

- t-sch-08#1 : **correct**, dans le contexte : oui. La réponse mentionne l'engagement sur le carton recyclé des emballages, ce qui correspond à l'engagement SSI #5 cité dans les extraits.
- t-sch-08#2 : **correct**, dans le contexte : oui. La réponse confirme que le taux repose sur l'utilisation de carton recyclé, validant la transition du carton vierge au carton recyclé.
- t-sch-08#3 : **correct**, dans le contexte : oui. La réponse indique explicitement que le taux de 70 % repose sur l'utilisation d'un minimum de 70 % de carton recyclé.

### t-sch-09 : L'augmentation de capital réservée aux salariés de certaines filiales étrangères de Schneider vient-elle s'ajouter au plafond prévu pour le plan d'épargne d'entreprise ?

Statut `answer`. Non, l'augmentation de capital réservée aux salariés de certaines filiales étrangères ne s'ajoute pas au plafond prévu pour le plan d'épargne d'entreprise (PEE), puisqu'elle s'impute sur celui-ci.

- t-sch-09#1 : **correct**, dans le contexte : oui. La réponse confirme explicitement que l'augmentation de capital s'impute sur le plafond du PEE et ne s'y ajoute pas.
- t-sch-09#2 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du plafond propre à la catégorie étrangère (1 %).
- t-sch-09#3 : **absent**, dans le contexte : oui. La réponse ne mentionne pas la valeur du plafond de la 19e résolution (2 %).
- supplémentaire **correct** : L'augmentation de capital réservée aux salariés de sociétés étrangères s'impute sur le plafond fixé pour les augmentations de capital réservées aux salariés adhérents du plan d'épargne entreprise.

### t-sch-10 : Si les émissions des scopes 1 et 2 de Schneider Electric restaient en 2028 à leur niveau de 2025, le critère carbone correspondant du plan d'actions de performance 2026 du Directeur général serait-il acquis, et quelle baisse faudrait-il pour l'obtenir en totalité ?

Statut `abstain`. Les extraits ne fournissent pas le niveau des émissions des scopes 1 et 2 de Schneider Electric en 2025.

- t-sch-10#1 : **absent**, dans le contexte : non. Les extraits fournis ne mentionnent pas la valeur absolue des émissions des scopes 1 et 2 pour l'année 2025.
- t-sch-10#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas utilisé cette information présente dans l'extrait S3.
- t-sch-10#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et n'a donc pas utilisé cette information présente dans l'extrait S3.
- t-sch-10#4 : **absent**, dans le contexte : non. Le calcul est impossible car la valeur des émissions 2025 est absente des extraits.
- t-sch-10#5 : **absent**, dans le contexte : non. Le calcul est impossible car la valeur des émissions 2025 est absente des extraits.

### t-sch-11 : Quelles conditions un site de Schneider Electric doit-il remplir pour être labellisé « Du déchet vers la Ressource », et le Groupe a-t-il atteint en 2025 le nombre de sites visé ?

Statut `partial`. Pour obtenir le statut « Du déchet vers la Ressource », les sites de Schneider Electric doivent répondre à des normes très élevées en matière de circularité et de performance de valorisation des déchets. En 2025, le Groupe a atteint 176 sites labélisés, ce qui n'a pas atteint l'objectif visé de 200 sites.

- t-sch-11#1 : **absent**, dans le contexte : non. Les extraits ne mentionnent pas le critère de 99 % de déchets non dangereux valorisés pour le label.
- t-sch-11#2 : **absent**, dans le contexte : non. Les extraits ne mentionnent pas le critère de 10 % de valorisation énergétique pour le label.
- t-sch-11#3 : **absent**, dans le contexte : non. Les extraits ne mentionnent pas le critère de traitement des déchets dangereux pour le label.
- t-sch-11#4 : **correct**, dans le contexte : oui. L'assistant indique correctement l'objectif de 200 sites.
- t-sch-11#5 : **correct**, dans le contexte : oui. L'assistant indique correctement le nombre de 176 sites atteints en 2025.
- supplémentaire **correct** : Les sites labellisés « Du déchet vers la Ressource » répondent à des normes très élevées en matière de circularité et de performance de valorisation des déchets.

### t-sch-12 : Qui a pris la relève de Xiaoyun Ma comme administratrice représentant les salariés actionnaires de Schneider Electric, combien d'actions du Groupe détient cette personne et jusqu'à quand court son mandat ?

Statut `partial`. Xiaohong (Laura) Ding a pris la relève de Xiaoyun Ma en tant qu'administratrice représentant les salariés actionnaires de Schneider Electric, avec un mandat dont l'échéance est fixée à 2029 (première nomination en 2025). Les extraits ne précisent pas le nombre d'actions qu'elle détient.

- t-sch-12#1 : **correct**, dans le contexte : oui. La réponse identifie correctement Laura Ding comme la remplaçante de Xiaoyun Ma.
- t-sch-12#2 : **absent**, dans le contexte : oui. L'assistant indique à tort que les extraits ne précisent pas le nombre d'actions, alors que l'extrait S2 mentionne 190 actions.
- t-sch-12#3 : **correct**, dans le contexte : oui. La réponse indique correctement le début du mandat en 2025 et son échéance en 2029.

### t-sch-13 : Dans le groupe dont la ligne d'alerte interne s'appelle « Trust Line », sous quel délai faut-il signaler un incident ou quasi-incident lié à la sécurité d'un produit ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur Schneider Electric. De quelle entreprise parlez-vous ?

- t-sch-13#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en prétextant que l'entreprise n'était pas précisée, alors qu'elle était explicitement mentionnée dans la consigne.

### t-sch-14 : Qu'a appris le projet pilote de traçabilité mené au titre du « programme d'Excellence sociale » sur la possibilité de cartographier les fournisseurs au-delà du premier rang ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur Schneider Electric. De quelle entreprise parlez-vous ?

- t-sch-14#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- t-sch-14#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- t-sch-14#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### t-sch-15 : Quelles améliorations les administrateurs ont-ils recommandées à l'issue de l'évaluation 2025 du Conseil ?

Statut `clarify`. De quelle entreprise souhaitez-vous connaître les recommandations issues de l'évaluation 2025 du Conseil d'administration (LVMH, Safran ou TotalEnergies) ?

- t-sch-15#1 : **absent**, dans le contexte : non. L'assistant n'a pas fourni d'informations sur Schneider Electric car il a demandé une clarification.
- t-sch-15#2 : **absent**, dans le contexte : non. L'assistant n'a pas fourni d'informations sur Schneider Electric car il a demandé une clarification.

### t-sch-16 : Dans un scénario de réchauffement inférieur à 2 °C, quels sont les principaux risques de transition identifiés ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur Schneider Electric. De quelle entreprise parlez-vous ?

- t-sch-16#1 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question en invoquant une absence de précision sur l'entreprise, alors que celle-ci était fournie dans la consigne.
- t-sch-16#2 : **absent**, dans le contexte : oui. L'assistant a refusé de répondre à la question.

### t-sch-17 : Combien coûte en moyenne à Schneider Electric un audit sur site chez un fournisseur ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le coût moyen d'un audit sur site chez un fournisseur pour Schneider Electric.


### t-sch-18 : En combien de jours en moyenne un disjoncteur Schneider Electric est-il livré à un client en Europe ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre de jours en moyenne nécessaires pour livrer un disjoncteur Schneider Electric à un client en Europe.


### t-sch-19 : Quel tarif annuel moyen Schneider Electric applique-t-il à un contrat de maintenance EcoCare ?

Statut `abstain`. Les extraits ne contiennent aucune information sur le tarif annuel moyen appliqué à un contrat de maintenance EcoCare par Schneider Electric.


### t-sch-20 : Quel est le taux de panne des onduleurs APC de Schneider Electric au cours de leur première année ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le taux de panne des onduleurs APC de Schneider Electric au cours de leur première année.


### t-tte-01 : Quel plafond annuel de rémunération des administrateurs TotalEnergies applique-t-elle depuis la révision de 2025, et quel était le précédent ?

Statut `partial`. Le plafond annuel de rémunération des administrateurs de TotalEnergies a été révisé en 2025 à 2,15 millions d’euros (soit 2 150 000 euros), mais les extraits ne précisent pas quel était le précédent plafond.

- t-tte-01#1 : **correct**, dans le contexte : oui. La réponse indique correctement le plafond de 2,15 millions d'euros révisé en 2025.
- t-tte-01#2 : **absent**, dans le contexte : oui. La réponse affirme explicitement que les extraits ne précisent pas le précédent plafond, alors qu'il est mentionné dans l'extrait S4.

### t-tte-02 : Dans combien de pays TotalEnergies est-elle présente, et avec combien de collaborateurs environ ?

Statut `answer`. TotalEnergies est présente dans environ 120 pays et compte plus de 100 000 collaborateurs (ou 101 513 collaborateurs en 2025).

- t-tte-02#1 : **correct**, dans le contexte : oui. La réponse indique correctement une présence dans environ 120 pays.
- t-tte-02#2 : **correct**, dans le contexte : oui. La réponse mentionne plus de 100 000 collaborateurs et précise le chiffre exact de 101 513 pour 2025.

### t-tte-03 : Dans quelle section de son rapport de durabilité TotalEnergies traite-t-elle des pratiques de paiement ?

Statut `answer`. TotalEnergies traite des pratiques de paiement dans la section 5.2.4.4 « Pratiques en matière de paiement (G1-6) » de son rapport de durabilité.

- t-tte-03#1 : **correct**, dans le contexte : oui. L'extrait S2 confirme explicitement que la section 5.2.4.4 est intitulée « Pratiques en matière de paiement (G1-6) ».

### t-tte-04 : Comment les provisions de TotalEnergies pour la remise en état des sites ont-elles évolué entre fin 2024 et fin 2025 ?

Statut `answer`. Les provisions pour restitution des sites de TotalEnergies sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024, puis à 17 322 millions de dollars au 31 décembre 2025. Pour l'exercice 2025, les provisions pour restitution de sites ont enregistré des dotations de 589 millions de dollars et des reprises de (612) millions de dollars.

- t-tte-04#1 : **incorrect**, dans le contexte : oui. La réponse indique 17 322 millions de dollars au 31 décembre 2025, alors que le fait de référence est 9 262 millions de dollars.
- t-tte-04#2 : **incorrect**, dans le contexte : oui. La réponse indique 19 872 millions de dollars au 31 décembre 2024, alors que le fait de référence est 11 359 millions de dollars.
- t-tte-04#3 : **incorrect**, dans le contexte : oui. La réponse implique une baisse de 2 550 millions de dollars (19 872 - 17 322), alors que le fait de référence est 2 097 millions de dollars.
- t-tte-04#4 : **incorrect**, dans le contexte : oui. La réponse implique une baisse en pourcentage d'environ 12,8 %, alors que le fait de référence est 18,5 %.
- supplémentaire **correct** : Les provisions pour restitution des sites sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024.
- supplémentaire **correct** : Pour l'exercice 2025, les provisions pour restitution de sites ont enregistré des dotations de 589 millions de dollars.
- supplémentaire **correct** : Pour l'exercice 2025, les provisions pour restitution de sites ont enregistré des reprises de (612) millions de dollars.

### t-tte-05 : Le coût de la dette nette de TotalEnergies s'est alourdi en 2025 : quel est le montant de l'impact, et quel poste d'instruments financiers explique la plus grande part de la dégradation ?

Statut `partial`. Le coût de l'endettement financier net de TotalEnergies s'est élevé à (2 067) millions de dollars en 2025 contre (1 230) millions de dollars en 2024, soit une dégradation de l'impact sur le coût de la dette nette de (837) millions de dollars.

- t-tte-05#1 : **correct**, dans le contexte : oui. La réponse indique correctement le coût de l'endettement financier net de 2 067 millions de dollars pour 2025.
- t-tte-05#2 : **correct**, dans le contexte : oui. La réponse indique correctement le coût de l'endettement financier net de 1 230 millions de dollars pour 2024.
- t-tte-05#3 : **absent**, dans le contexte : oui. L'assistant n'a pas identifié le poste des prêts et créances comme étant celui expliquant la plus grande part de la dégradation.
- t-tte-05#4 : **absent**, dans le contexte : oui. La valeur des prêts et créances en 2025 n'est pas mentionnée.
- t-tte-05#5 : **absent**, dans le contexte : oui. La valeur des prêts et créances en 2024 n'est pas mentionnée.
- t-tte-05#6 : **absent**, dans le contexte : oui. Le calcul du recul des produits sur prêts et créances n'est pas effectué.
- supplémentaire **correct** : soit une dégradation de l'impact sur le coût de la dette nette de (837) millions de dollars

### t-tte-06 : Dans la mesure du bien-être des salariés de TotalEnergies en 2025, quel critère arrive en dernière position, et comment le score global se situe-t-il par rapport au repère externe ?

Statut `answer`. En 2025, le critère arrivant en dernière position de l'index Care est le critère « Pas de pression excessive au travail » avec un score de 68%. Le score global Care de TotalEnergies (83,4%) est largement supérieur au benchmark Ipsos qui s’établit à 70%.

- t-tte-06#1 : **correct**, dans le contexte : oui. Le document S8 confirme que le critère « Pas de pression excessive au travail » est le plus faible avec 68%.
- t-tte-06#2 : **correct**, dans le contexte : oui. Le score de 68% pour ce critère est explicitement mentionné dans le tableau du document S8.
- t-tte-06#3 : **correct**, dans le contexte : oui. Le score Care global de 83,4% est confirmé par les documents S1, S3 et S8.
- t-tte-06#4 : **correct**, dans le contexte : oui. Le benchmark Ipsos est bien indiqué à 70% dans les documents S1 et S3.

### t-tte-07 : Pourquoi TotalEnergies ne figure-t-elle pas dans les indices de référence alignés sur l'Accord de Paris ?

Statut `answer`. TotalEnergies est exclue des indices de référence « Accord de Paris » en raison des critères d'exclusion de l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818, car l'entreprise tire plus de 10 % de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides.

- t-tte-07#1 : **correct**, dans le contexte : oui. La réponse confirme explicitement l'exclusion de TotalEnergies des indices de référence Accord de Paris.
- t-tte-07#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement le seuil de 10 % du chiffre d'affaires.
- t-tte-07#3 : **correct**, dans le contexte : oui. La réponse liste correctement les activités visées : prospection, extraction, distribution ou raffinage de combustibles liquides.
- supplémentaire **correct** : TotalEnergies est exclue des indices de référence « Accord de Paris » en raison des critères d'exclusion de l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818.

### t-tte-08 : Comment TotalEnergies recueille-t-elle les préoccupations des communautés locales et cerne-t-elle leurs besoins pour bâtir ses actions de développement ?

Statut `answer`. TotalEnergies recueille les préoccupations des communautés locales et cerne leurs besoins en instaurant un dialogue structuré et le plus en amont possible, géré par ses filiales et des réseaux de contacts dédiés (agents de liaison, médiateurs). Elle organise des réunions de consultation et des présentations, consulte les peuples autochtones et met en place des mécanismes de réclamation accessibles.

- t-tte-08#1 : **absent**, dans le contexte : oui. La réponse ne mentionne pas explicitement les consultations lors des études d'impact environnemental et sociétal.
- t-tte-08#2 : **correct**, dans le contexte : oui. La réponse mentionne le dialogue structuré et les réunions de consultation avec les communautés locales.
- t-tte-08#3 : **correct**, dans le contexte : oui. La réponse indique que TotalEnergies cerne les besoins pour définir des plans d'action de développement.
- t-tte-08#4 : **absent**, dans le contexte : non. L'outil SRM+ n'est pas mentionné dans la réponse.

### t-tte-09 : Comment les commissaires aux comptes de TotalEnergies ont-ils vérifié que le changement climatique et la transition énergétique sont pris en compte dans les comptes 2025 ?

Statut `answer`. Pour vérifier la prise en compte du changement climatique et de la transition énergétique, les commissaires aux comptes de TotalEnergies ont intégré au sein de l'équipe d'audit des membres ayant une compétence particulière en la matière. Leurs travaux ont notamment consisté à comprendre les processus de la Compagnie liés à l'intégration de ces enjeux dans le PLT et les décisions d'investissement, à s'enquérir de la prise en compte de la stratégie de transition et des objectifs de réduction des émissions dans le PLT 2025 ainsi que dans les décisions d'investissement et de désinvestissement auprès de la direction financière et de la direction Strategy & Sustainability, et à tester le processus relatif à l'intégration de ces enjeux.

- t-tte-09#1 : **correct**, dans le contexte : oui. La réponse mentionne l'incidence du changement climatique et de la transition énergétique comme un point clé de l'audit des comptes consolidés 2025.
- t-tte-09#2 : **correct**, dans le contexte : oui. La réponse indique explicitement l'intégration de membres ayant une compétence particulière en la matière au sein de l'équipe d'audit.
- t-tte-09#3 : **correct**, dans le contexte : oui. La réponse confirme que les commissaires aux comptes se sont enquis de la prise en compte de la stratégie de transition dans le PLT 2025.
- t-tte-09#4 : **correct**, dans le contexte : oui. La réponse mentionne que les travaux ont porté sur les décisions d'investissement et de désinvestissement.

### t-tte-10 : Le budget annuel d'investissements nets que TotalEnergies vise désormais pour 2026-2030 marque-t-il une baisse par rapport à ce qu'elle a investi en 2025 ?

Statut `answer`. Oui, le budget annuel d'investissements nets visé par TotalEnergies pour 2026-2030 (14-16 milliards de dollars par an) marque une baisse par rapport aux investissements réalisés en 2025 (17,1 milliards de dollars).

- t-tte-10#1 : **correct**, dans le contexte : oui. La réponse indique correctement la fourchette de 14-16 milliards de dollars par an pour la période 2026-2030.
- t-tte-10#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement le montant de 17,1 milliards de dollars investi en 2025.
- t-tte-10#3 : **correct**, dans le contexte : oui. La réponse confirme explicitement que l'objectif 2026-2030 marque une baisse par rapport à 2025.
- t-tte-10#4 : **absent**, dans le contexte : oui. La réponse ne détaille pas le calcul de l'écart avec le haut de la fourchette.
- t-tte-10#5 : **absent**, dans le contexte : oui. La réponse ne détaille pas le calcul de l'écart avec le bas de la fourchette.

### t-tte-11 : Sur quelle trajectoire de prix du pétrole TotalEnergies teste-t-elle la valeur de ses actifs amont, et quelles dépréciations a-t-elle enregistrées sur son résultat net en 2025 ?

Statut `answer`. Pour tester la valeur de ses actifs amont, TotalEnergies retient une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît linéairement pour atteindre 50 $2025/b en 2040, puis décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. En 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies.

- t-tte-11#1 : **correct**, dans le contexte : oui. La réponse indique correctement le prix de 70 $2025/b jusqu'en 2030.
- t-tte-11#2 : **correct**, dans le contexte : oui. La réponse indique correctement le prix de 50 $2025/b en 2040.
- t-tte-11#3 : **correct**, dans le contexte : oui. La réponse indique correctement le prix de 25,7 $2025/b en 2050 selon le scénario NZE.
- t-tte-11#4 : **incorrect**, dans le contexte : oui. La réponse indique 200 millions de dollars alors que le fait de référence est de 1156 millions de dollars.

### t-tte-12 : Sur le méthane, TotalEnergies va-t-elle plus loin que le Global Methane Pledge, et où en était-elle à fin 2025 ?

Statut `answer`. Le Global Methane Pledge vise une réduction de 30% des émissions de méthane tous secteurs confondus en 2030 par rapport à 2020. TotalEnergies vise une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025, soit une réduction de 65%. En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07%. En 2025, un Methane Tracking Center (MTC), situé à Pau, a été créé pour centraliser et consolider les données issues des différents moyens de détection.

- t-tte-12#1 : **correct**, dans le contexte : oui. La réponse indique correctement l'objectif de 30% de réduction du Global Methane Pledge pour 2030 par rapport à 2020.
- t-tte-12#2 : **correct**, dans le contexte : oui. La réponse mentionne correctement l'objectif de 80% de réduction des émissions opérées de méthane de TotalEnergies pour 2030 par rapport à 2020.
- t-tte-12#3 : **correct**, dans le contexte : oui. La réponse indique correctement la réduction de 65% des émissions de méthane des actifs opérés entre 2020 et 2025.
- supplémentaire **correct** : Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025.
- supplémentaire **correct** : En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07%.
- supplémentaire **correct** : En 2025, un Methane Tracking Center (MTC), situé à Pau, a été créé pour centraliser et consolider les données issues des différents moyens de détection.

### t-tte-13 : Chez la compagnie pétrolière, à quel prix moyen le baril issu des filiales consolidées en Europe a-t-il été vendu en 2025, et en 2024 ?

Statut `abstain`. Les extraits ne contiennent pas le prix moyen de vente du baril par zone géographique (Europe) pour 2025 et 2024, mais uniquement un prix moyen global pour les filiales consolidées.

- t-tte-13#1 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre à la question et n'a pas fourni les données demandées.
- t-tte-13#2 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas pouvoir répondre à la question et n'a pas fourni les données demandées.

### t-tte-14 : Au titre du gisement de Barnett, quel montant total a été versé aux autorités américaines en 2025, et quelle part correspond à des redevances ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur TotalEnergies. De quelle entreprise parlez-vous ?

- t-tte-14#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- t-tte-14#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### t-tte-15 : Comment l'entreprise prévient-elle le risque d'accident industriel majeur sur ses sites ?

Statut `answer`. Pour prévenir la survenance d'un accident industriel majeur, TotalEnergies applique une politique dès la conception et durant toute la vie des installations décrite dans le cadre de référence One MAESTRO, qui prévoit des analyses de risques sur la base de scénarios d'accidents (probabilité et gravité) évalués au niveau de chaque site opéré, une hiérarchisation via une matrice déterminant des actions techniques et organisationnelles (prévention et atténuation), des mises à jour a minima tous les cinq ans ou lors de modifications, des standards techniques pour la conception et la construction, une sélection et un suivi des entreprises qualifiées, ainsi que des formations et des plans et procédures d'intervention en gestion de crise.

- t-tte-15#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement que la politique s'applique dès la conception et durant toute la vie des installations.
- t-tte-15#2 : **correct**, dans le contexte : oui. La réponse indique que des analyses de risques sont effectuées au niveau de chaque site opéré sur la base de scénarios d'accidents évaluant probabilité et gravité.
- t-tte-15#3 : **correct**, dans le contexte : oui. La réponse précise que les analyses sont mises à jour a minima tous les cinq ans ou lors de modifications.
- supplémentaire **correct** : La politique est décrite dans le cadre de référence One MAESTRO.
- supplémentaire **correct** : Une matrice de hiérarchisation permet de déterminer des actions techniques et organisationnelles (prévention et atténuation).
- supplémentaire **correct** : Des standards techniques sont utilisés pour la conception et la construction.
- supplémentaire **correct** : La sélection et le suivi des entreprises qualifiées sont effectués.
- supplémentaire **correct** : Des formations et des plans et procédures d'intervention en gestion de crise sont prévus.

### t-tte-16 : Que risque l'entreprise si elle s'adapte trop lentement au rythme de la transition énergétique ?

Statut `partial`. Pour TotalEnergies, une capacité d'adaptation insuffisante au rythme de déploiement de la transition énergétique pourrait affecter ses perspectives, sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale. Pour Schneider Electric, les réglementations en matière de climat affectent en premier lieu les entreprises qui ralentissent le rythme de leur transition, tout en créant des opportunités pour celles engagées dans la transition vers une économie bas carbone.

- t-tte-16#1 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la dégradation de la rentabilité et la perte de chiffre d'affaires comme risques pour TotalEnergies.
- t-tte-16#2 : **correct**, dans le contexte : oui. La réponse mentionne explicitement la perte de droit à opérer comme risque pour TotalEnergies.
- t-tte-16#3 : **correct**, dans le contexte : oui. La réponse mentionne explicitement les difficultés accrues de financement et l'atteinte à la valeur actionnariale pour TotalEnergies.
- supplémentaire **correct** : Pour Schneider Electric, les réglementations en matière de climat affectent en premier lieu les entreprises qui ralentissent le rythme de leur transition, tout en créant des opportunités pour celles engagées dans la transition vers une économie bas carbone.

### t-tte-17 : Quel volume de carburant d'aviation durable TotalEnergies a-t-elle effectivement livré au groupe Air France-KLM en 2025 ?

Statut `partial`. En juillet 2024, Air France-KLM et TotalEnergies ont confirmé leur accord pour la fourniture d'un volume de carburant d'aviation durable allant jusqu'à 1,5 Mt, sur 10 ans, jusqu'à 2035. Cependant, les extraits ne précisent pas le volume effectivement livré en 2025.

- supplémentaire **correct** : En juillet 2024, Air France-KLM et TotalEnergies ont confirmé leur accord pour la fourniture d'un volume de carburant d'aviation durable allant jusqu'à 1,5 Mt, sur 10 ans, jusqu'à 2035.

### t-tte-18 : Quel budget TotalEnergies consacre-t-elle à son équipe cycliste professionnelle ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le budget que TotalEnergies consacre à son équipe cycliste professionnelle.


### t-tte-19 : Combien d'utilisateurs actifs l'application mobile des stations-service TotalEnergies comptait-elle en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le nombre d'utilisateurs actifs de l'application mobile des stations-service TotalEnergies en 2025.


### t-tte-20 : Quel montant TotalEnergies a-t-elle dépensé en publicité en France en 2025 ?

Statut `abstain`. Les extraits fournis ne mentionnent pas le montant dépensé par TotalEnergies en publicité en France en 2025.


