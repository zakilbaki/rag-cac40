# Reranking bge-reranker-v2-m3 sur RRF : toutes les questions

Suite de [`rerank_s40.md`](rerank_s40.md) (échantillon de 40 questions). Pipeline principale et index non modifiés.
Script : `eval/rerank.py --rrf`. Tables complètes : [`rerank_rrf/tables.md`](rerank_rrf/tables.md).

## Protocole

- **Requêtes** : 178 questions originales et 534 reformulations.
- **Candidats** : RRF BM25 + BGE-M3 (k 60), en raw et en ctx. On reclasse le top 20 ou le top 50, puis on garde le top 20.
- **Reranker** : bge-reranker-v2-m3 seul, car base avait été écarté sur l'échantillon. MPS, float16, max 512 tokens. 543 paires tronquées sur 55 200 (1 %).
- **Métriques et IC** : les mêmes que dans l'échantillon (bootstrap groupé par question originale, 10 000 tirages).
- **Latence** : reprise de l'échantillon (mêmes candidats RRF, 40 requêtes, après chauffe).

## Résultats (originales / moyenne des reformulations)

| Config | Hit@1 | Hit@10 | MRR@20 | nDCG@10 | Latence P50 / P95 |
|---|---|---|---|---|---|
| rrf_raw | 0.567 / 0.401 | 0.871 / 0.736 | 0.661 / 0.509 | 0.614 / 0.483 | 34 / 39 ms |
| rrf_raw + v2-m3@20 | 0.607 / 0.485 | 0.893 / 0.779 | 0.703 / 0.583 | 0.670 / 0.560 | 3.0 / 3.2 s |
| rrf_raw + v2-m3@50 | 0.612 / 0.493 | 0.888 / 0.794 | 0.711 / 0.598 | 0.678 / 0.574 | 7.7 / 9.3 s |
| rrf_ctx | 0.511 / 0.390 | 0.882 / 0.736 | 0.630 / 0.505 | 0.607 / 0.480 | 34 / 39 ms |
| rrf_ctx + v2-m3@20 | 0.607 / 0.496 | 0.888 / 0.760 | 0.706 / 0.590 | 0.665 / 0.553 | 4.2 / 4.9 s |
| rrf_ctx + v2-m3@50 | 0.612 / 0.489 | 0.888 / 0.792 | 0.714 / 0.593 | 0.675 / 0.567 | 10.9 / 13.3 s |

## Constats

1. **v2-m3 améliore surtout le classement.** Sur les reformulations, l'IC exclut 0 :
   - Hit@1 de +0.08 à +0.11 ;
   - MRR de +0.07 à +0.09 ;
   - nDCG@10 de +0.07 à +0.09.

   Sur les originales, le nDCG@10 gagne aussi +0.06 (significatif).
2. **Hit@10 bouge peu sur les originales** : de +0.006 à +0.022, non significatif. Le gain de Hit@10 vient des reformulations : +0.04 à +0.06, significatif. Pour les reformulations conceptuelles, il passe de 0.57 à 0.67 (raw@50).
3. **Gains et pertes** : sur les reformulations, Hit@1 gagne environ 80 requêtes et en perd environ 30. Hit@10 au top 50 en gagne environ 52 et en perd environ 22.
4. **Top 50 vs top 20** : petit gain, seulement sur les reformulations (Hit@10 ctx +0.03, nDCG +0.015). Il coûte 2,5 fois plus de temps.
5. **ctx vs raw** : une fois reclassés par v2-m3, ctx et raw sont équivalents. Tous les écarts sont au plus de 0.02, avec des IC qui contiennent 0. Sans reranker, raw est même meilleur en Hit@1 sur les originales (0.567 contre 0.511).
6. **Échantillon vs tout le jeu** : le sens des effets est le même. Les gains sont un peu plus faibles sur le jeu complet, mais plus nets grâce à des IC plus serrés.

Meilleure config (Hit@10 moyen, puis MRR) : **rrf_raw + v2-m3@50**. **rrf_raw + v2-m3@20** fait presque aussi bien pour 3 s au lieu de 7,7 s.

## Limites

- **Données** : jeu de développement. Les reformulations ont été écrites par Claude.
- **Latence** : mesurée sur Mac (MPS) avec 40 requêtes. Sur un GPU serveur, elle serait bien plus faible.
- **Troncature** : le reranker coupe à 512 tokens.
- **Profondeur 100** : non testée.
- **Périmètre** : BM25 seul et BGE-M3 seul n'ont été reclassés que sur l'échantillon.
