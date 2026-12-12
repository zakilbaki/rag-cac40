# Étape 3 : recherche finale (RRF + reranker + filtre par société)

Code : `src/search.py` (`retrieve`), `src/companies.py`. Évaluation : `eval/pipeline_eval.py`.
Tables complètes : [`pipeline_step3/tables.md`](pipeline_step3/tables.md). Latence : `pipeline_step3/latency.json`.

## Pipeline

1. **Détection** : on cherche les sociétés citées dans la question avec un dictionnaire d'alias. Sans LLM, en moins d'1 ms.
   - « Total » seul n'est pas un alias : ce mot est trop fréquent dans les questions financières (« le total des capitaux propres »).
2. **Recherche** : BM25 + kNN BGE-M3 sur `cac40_bgem3`, top 100 chacun.
   - Le filtre par société s'applique dans les deux recherches. Pour le kNN, il s'applique pendant la recherche HNSW, pas après.
3. **Fusion** : RRF, avec k = 60.
4. **Reranking** : bge-reranker-v2-m3 reclasse le top 20.
   - Désactivable : `RERANK_ENABLED` ou `--no-rerank`.
   - Profondeur réglable : `RERANK_DEPTH`, 20 par défaut.
5. **Plusieurs sociétés citées** : les étapes 2 à 4 tournent une fois par société, puis les listes sont entrelacées (A1, B1, A2, B2…). Aucune société ne peut occuper seule le haut du classement.
6. **Aucune société citée** : pas de filtre.

## Résultats (178 questions originales / 534 reformulations, Elasticsearch)

| Config | Hit@1 | Hit@10 | Recall@10 | MRR@20 | Mauvaise société@10 | Latence P50 / P95 |
|---|---|---|---|---|---|---|
| rrf | 0.551 / 0.401 | 0.876 / 0.736 | 0.754 / 0.624 | 0.649 / 0.509 | 0.115 / 0.125 | 55 / 66 ms |
| rrf + filtre | 0.551 / 0.399 | 0.871 / 0.738 | 0.747 / 0.625 | 0.647 / 0.509 | 0.096 / 0.104 | 49 / 53 ms |
| rrf + rerank | 0.607 / 0.485 | 0.893 / 0.779 | 0.782 / 0.672 | 0.703 / 0.584 | 0.099 / 0.108 | 2.9 / 3.1 s |
| rrf + filtre + rerank | 0.607 / 0.483 | 0.893 / 0.770 | 0.777 / 0.664 | 0.701 / 0.579 | 0.088 / 0.100 | 2.9 / 3.2 s |

La latence est mesurée de bout en bout, en direct, une requête à la fois, sur 40 questions originales, après une passe de chauffe. Le reranking représente 2,8 s, l'encodage de la question 30 à 50 ms, et Elasticsearch environ 22 ms.

## Constats

1. **Pas de régression.** Sur Elasticsearch, la pipeline reproduit l'étude de reranking faite en Python.
   - **rrf + rerank** : mêmes valeurs à 0.001 près (Hit@10 0.893 / 0.779, MRR 0.703 / 0.584).
   - **rrf seul** : Hit@10 0.876 contre 0.871, et Hit@1 0.551 contre 0.567. C'est l'effet de la recherche approximative (HNSW) sur le rang 1. Le reranker efface l'écart.
2. **Le reranker apporte le même gain qu'avant.**
   - Reformulations : Hit@1 +0.08, Hit@10 +0.04, MRR +0.07. L'IC exclut 0.
   - Originales : MRR +0.05 et nDCG +0.06 (IC excluant 0). Le Hit@10 ne change pas significativement.
3. **Le filtre n'apporte aucun gain mesurable sur ce jeu.** Les écarts vont de −0.009 à +0.002, avec des IC qui contiennent 0. Avec le reranker, il perd 9 requêtes en Hit@10 et en gagne 4. Il y a deux raisons :
   - **Quand la société est citée, la recherche la trouve déjà sans filtre.** Les chunks d'autres sociétés restent rarement dans le top 10 de ces questions.
   - **Le filtre ne peut rien pour les 29 % de questions sans société citée.** C'est par exemple le cas de « Quel est le dividende par action proposé au titre de 2025 ? ». C'est là que se trouvent la plupart des erreurs de société (Hit@10 0.73 contre 0.84).
4. **Ce que le filtre change vraiment** : moins de chunks d'une autre société dans le top 10 (de 9.9 % à 8.8 % avec le reranker), donc moins de bruit pour le LLM. Il garantit aussi l'équilibre des sociétés dans les comparaisons. Le jeu de développement n'a aucune question de comparaison, donc ce cas n'est vérifié que par les tests unitaires et un essai manuel.
5. **Détection** : aucune erreur sur 712 requêtes. 127 questions originales sur 178 nomment leur société, et 51 n'en nomment aucune. Les reformulations gardent presque toujours la société.

## Limites

- **Jeu de données** : jeu de développement, sans question de comparaison ni question sur plusieurs sociétés.
- **Recherche approximative** : le kNN filtré reste approximatif (HNSW).
- **Latence** : mesurée sur Mac (MPS, float16).
- **Coût du reranker** : il représente 97 % de la latence.
