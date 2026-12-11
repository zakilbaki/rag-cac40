# Reranking : bge-reranker-base vs bge-reranker-v2-m3 (échantillon de 40 questions)

Étude exploratoire. Pipeline principale et index non modifiés. Script : `eval/rerank.py --sample`.
Tables complètes (IC, gains/pertes, plafond) : [`rerank_s40/tables.md`](rerank_s40/tables.md).

## Protocole

- **Questions** : 40 originales tirées au sort (graine 0), 4 par cellule (société × jeu), plus leurs 3 reformulations (syn, syntax, concept) = 160 requêtes. Les deux rerankers voient exactement ces requêtes.
- **Recherche** : BM25 (Python, k1 1.2, b 0.75), BGE-M3 dense (cosinus exact, embeddings existants), RRF (k 60). Variantes raw et ctx (contexte LLM existant + chunk).
- **Reranking** : cross-encoder (sentence-transformers), MPS, float16, max 512 tokens, lots de 32. Le top d (20 ou 50) est reclassé ; on garde le top 20.
- **Texte vu par le reranker** : le même que l'index (raw, ou contexte + chunk). Tronqué à 512 tokens : 148 paires sur 29 297 pour v2-m3.
- **Métriques** : page, `eval/metrics.py`. IC 95 % : bootstrap groupé par question originale (10 000 tirages).
- **Latence** : recherche + reranking, une requête à la fois, sur les 40 originales, candidats RRF, après un passage de chauffe (MPS compile chaque forme une fois).

## Résultats clés (originales / moyenne des reformulations)

| Config | Hit@1 | Hit@10 | MRR@20 | nDCG@10 | Latence P50 / P95 |
|---|---|---|---|---|---|
| rrf_ctx (sans reranking) | 0.475 / 0.375 | 0.875 / 0.700 | 0.583 / 0.478 | 0.590 / 0.470 | 34 / 39 ms |
| rrf_ctx + base@20 | 0.500 / 0.342 | 0.825 / 0.725 | 0.600 / 0.460 | 0.603 / 0.470 | 909 / 968 ms |
| rrf_ctx + v2-m3@20 | 0.525 / 0.417 | 0.850 / 0.750 | 0.634 / 0.528 | 0.634 / 0.526 | 4.2 / 4.9 s |
| rrf_ctx + v2-m3@50 | 0.500 / 0.417 | 0.900 / 0.783 | 0.632 / 0.534 | 0.649 / 0.539 | 10.9 / 13.3 s |
| rrf_raw + v2-m3@50 | 0.475 / 0.375 | 0.875 / 0.750 | 0.615 / 0.508 | 0.638 / 0.520 | 7.6 / 9.3 s |
| bm25_raw (sans reranking) | 0.300 / 0.233 | 0.775 / 0.567 | 0.479 / 0.353 | 0.504 / 0.348 | 1 / 1 ms |
| bm25_raw + v2-m3@50 | 0.475 / 0.350 | 0.850 / 0.717 | 0.611 / 0.477 | 0.637 / 0.492 | 7.6 / 9.3 s |

## Constats

1. **v2-m3 bat base partout.** MRR +0.01 à +0.16, nDCG +0.01 à +0.15, jamais négatifs. L'IC exclut 0 dans la majorité des cas (pas pour BGE-M3 ctx).
2. **base est souvent nuisible.** Sur BGE-M3 et RRF, il baisse le Hit@1 et le MRR (rrf_raw+base@50 : Hit@1 −0.175 sur les originales). Il n'aide que BM25.
3. **Reranking avec v2-m3 :**
   - **BM25** : gain fort. Hit@10 sur les reformulations +0.15 [+0.06, +0.25] ; concept 0.30 → 0.53. Le reranker répare la faiblesse lexicale.
   - **BGE-M3** : gain faible, sauf en raw@50.
   - **RRF ctx@50** : Hit@10 sur les reformulations +0.083 [+0.008, +0.158]. Sur les originales, +0.025 (non significatif). MRR +0.05 (IC contient 0).
4. **Profondeur 50 vs 20** : petit gain, rarement significatif. Il est utile surtout pour BM25 et le dense seuls. Le plafond RRF passe de 0.95 / 0.81 (top 20) à 1.00 / 0.90 (top 50).
5. **ctx vs raw** : avec base, le contexte aide nettement (Hit@1 originales +0.15 à +0.20). Avec v2-m3, son gain devient faible et non significatif.
6. **Coût** : v2-m3 coûte environ 4 s (top 20) et 11 s (top 50) en P50 par requête sur ce Mac, contre 34 ms pour RRF seul.

Meilleure config de l'échantillon (Hit@10 moyen, puis MRR) : **RRF BM25 + BGE-M3, ctx, v2-m3, top 50**.

## Limites

- **Taille** : 40 questions seulement, donc des IC larges. Un écart de 0.025 sur les originales correspond à une seule question.
- **Données** : jeu de développement. Les reformulations ont été écrites par Claude.
- **Troncature** : le reranker coupe à 512 tokens (texte ctx long).
- **Latence** : mesurée en local (MPS, float16), pas sur un serveur GPU.
- **Profondeur 100** : non testée (calcul trop lourd pour v2-m3).

## Suite possible (non lancée)

Étendre v2-m3 aux 178 questions et leurs reformulations, en se limitant aux candidats RRF (raw et ctx) aux profondeurs 20 et 50. C'est environ 71 000 paires, soit environ 3 h sur ce Mac.
