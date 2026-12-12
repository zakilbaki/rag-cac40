# Étape 3 : recherche finale (178 questions originales + reformulations)

Index `cac40_bgem3` : BM25 + BGE-M3 (top 100 chacun) → RRF (k 60) → bge-reranker-v2-m3 sur le top 20. Filtre : sociétés détectées dans le texte de la requête (jamais les annotations). Métriques page, top 20 final.

## Niveaux (originale / moyenne des reformulations)

| Config | Hit@1 | Hit@10 | Recall@10 | MRR@20 | nDCG@10 | Mauvaise société@10 |
|---|---|---|---|---|---|---|
| rrf | 0.551 / 0.401 | 0.876 / 0.736 | 0.754 / 0.624 | 0.649 / 0.509 | 0.608 / 0.483 | 0.115 / 0.125 |
| rrf+filtre | 0.551 / 0.399 | 0.871 / 0.738 | 0.747 / 0.625 | 0.647 / 0.509 | 0.605 / 0.484 | 0.096 / 0.104 |
| rrf+rerank | 0.607 / 0.485 | 0.893 / 0.779 | 0.782 / 0.672 | 0.703 / 0.584 | 0.670 / 0.560 | 0.099 / 0.108 |
| rrf+filtre+rerank | 0.607 / 0.483 | 0.893 / 0.770 | 0.777 / 0.664 | 0.701 / 0.579 | 0.667 / 0.554 | 0.088 / 0.100 |

## Hit@10 par formulation

| Config | orig | syn | syntax | concept |
|---|---|---|---|---|
| rrf | 0.876 | 0.770 | 0.871 | 0.567 |
| rrf+filtre | 0.871 | 0.775 | 0.865 | 0.573 |
| rrf+rerank | 0.893 | 0.803 | 0.882 | 0.652 |
| rrf+filtre+rerank | 0.893 | 0.798 | 0.865 | 0.646 |

## Écart filtre (sans rerank), IC 95 % (bootstrap groupé par question)

| Requêtes | Δhit@1 | Δhit@10 | Δrecall@10 | Δmrr@20 | Δndcg@10 |
|---|---|---|---|---|---|
| originales | +0.000 [+0.000, +0.000] | -0.006 [-0.017, +0.000] | -0.007 [-0.022, +0.005] | -0.002 [-0.005, +0.001] | -0.004 [-0.009, +0.001] |
| reformulations | -0.002 [-0.009, +0.004] | +0.002 [-0.009, +0.015] | +0.001 [-0.012, +0.014] | -0.000 [-0.005, +0.004] | +0.001 [-0.004, +0.007] |

## Écart filtre (avec rerank), IC 95 % (bootstrap groupé par question)

| Requêtes | Δhit@1 | Δhit@10 | Δrecall@10 | Δmrr@20 | Δndcg@10 |
|---|---|---|---|---|---|
| originales | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | -0.004 [-0.012, +0.000] | -0.002 [-0.006, -0.000] | -0.004 [-0.009, -0.001] |
| reformulations | -0.002 [-0.009, +0.006] | -0.009 [-0.022, +0.004] | -0.008 [-0.019, +0.002] | -0.005 [-0.013, +0.001] | -0.006 [-0.013, +0.000] |

## Écart rerank (sans filtre), IC 95 % (bootstrap groupé par question)

| Requêtes | Δhit@1 | Δhit@10 | Δrecall@10 | Δmrr@20 | Δndcg@10 |
|---|---|---|---|---|---|
| originales | +0.056 [-0.006, +0.118] | +0.017 [-0.017, +0.051] | +0.027 [-0.009, +0.063] | +0.054 [+0.011, +0.097] | +0.062 [+0.030, +0.095] |
| reformulations | +0.084 [+0.037, +0.133] | +0.043 [+0.019, +0.069] | +0.048 [+0.023, +0.074] | +0.075 [+0.041, +0.109] | +0.077 [+0.052, +0.102] |

## Écart rerank (avec filtre), IC 95 % (bootstrap groupé par question)

| Requêtes | Δhit@1 | Δhit@10 | Δrecall@10 | Δmrr@20 | Δndcg@10 |
|---|---|---|---|---|---|
| originales | +0.056 [-0.006, +0.118] | +0.022 [-0.017, +0.062] | +0.030 [-0.007, +0.067] | +0.053 [+0.010, +0.097] | +0.062 [+0.029, +0.096] |
| reformulations | +0.084 [+0.039, +0.129] | +0.032 [+0.009, +0.054] | +0.039 [+0.016, +0.062] | +0.070 [+0.038, +0.102] | +0.070 [+0.047, +0.093] |

## Détection des sociétés (mesurée avec les annotations, jamais utilisées pour filtrer)

| Requêtes | n | aucune société | exacte | mauvaise | plusieurs dont la bonne |
|---|---|---|---|---|---|
| orig | 178 | 51 | 127 | 0 | 0 |
| syn | 178 | 51 | 127 | 0 | 0 |
| syntax | 178 | 51 | 127 | 0 | 0 |
| concept | 178 | 49 | 129 | 0 | 0 |

## Hit@10 / MRR@20 selon la détection (toutes requêtes)

| Groupe | n | rrf | rrf+filtre | rrf+rerank | rrf+filtre+rerank |
|---|---|---|---|---|---|
| societe detectee | 510 | 0.786 / 0.569 | 0.786 / 0.568 | 0.839 / 0.655 | 0.829 / 0.648 |
| aucune societe | 202 | 0.733 / 0.481 | 0.733 / 0.481 | 0.728 / 0.511 | 0.728 / 0.511 |

## Non-régression : Elasticsearch vs étude de reranking (Python, cosinus exact), originales / reform.

| Config | Source | Hit@1 | Hit@10 | Recall@10 | MRR@20 |
|---|---|---|---|---|---|
| rrf | avant (Python, cosinus exact) | 0.567 / 0.401 | 0.871 / 0.736 | 0.751 / 0.624 | 0.661 / 0.509 |
| rrf | ES | 0.551 / 0.401 | 0.876 / 0.736 | 0.754 / 0.624 | 0.649 / 0.509 |
| rrf+rerank | avant (Python, cosinus exact) | 0.607 / 0.485 | 0.893 / 0.779 | 0.782 / 0.673 | 0.703 / 0.583 |
| rrf+rerank | ES | 0.607 / 0.485 | 0.893 / 0.779 | 0.782 / 0.672 | 0.703 / 0.584 |
