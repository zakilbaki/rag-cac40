# Résultats étape 4 : évaluation du retrieval

178 questions avec pages de référence (80 écrites par Claude, 98 par l'utilisateur).
Les questions sans réponse dans les rapports sont exclues ici (elles servent à l'étape 5).
Pas de filtre par société. Un chunk compte s'il vient de la bonne société et touche une page de référence.
Recall@k = part des questions avec au moins un chunk pertinent dans le top k. MRR sur le top 20.

| Config | Recall@10 | Recall@20 | MRR | Latence médiane (ms) |
|---|---|---|---|---|
| bm25 · raw | 0.831 | 0.888 | 0.593 | 4 |
| dense · raw | 0.657 | 0.730 | 0.429 | 26 |
| rrf · raw | 0.826 | 0.893 | 0.586 | 43 |
| bm25 · ctx | 0.860 | 0.927 | 0.589 | 4 |
| dense · ctx | 0.624 | 0.753 | 0.438 | 28 |
| rrf · ctx | 0.826 | 0.921 | 0.560 | 39 |

## Par jeu de questions

| Config | Recall@10 Claude (80 q) | Recall@10 utilisateur (98 q) |
|---|---|---|
| bm25 · raw | 0.912 | 0.765 |
| dense · raw | 0.750 | 0.582 |
| rrf · raw | 0.912 | 0.755 |
| bm25 · ctx | 0.938 | 0.796 |
| dense · ctx | 0.675 | 0.582 |
| rrf · ctx | 0.912 | 0.755 |
