# Benchmark des embeddings E5 (sous-corpus LVMH + Safran)

Tableaux complets : [`bench_embed/tables.md`](bench_embed/tables.md). Données par question : `bench_embed/runs/*.jsonl` et `bench_embed/summary.json`. Paramètres et versions : `bench_embed/stats/*.json`.

```bash
python -m eval.bench_embed all
```

## Protocole

- **Corpus** : 4 146 chunks (LVMH et Safran), les mêmes pour chaque configuration. Le texte est soit `raw` (chunk seul), soit `ctx` (contexte suivi du chunk), comme dans les index.
- **Questions** : 72 questions avec pages de référence (36 LVMH, 36 Safran ; 32 écrites par Claude, 40 par l'utilisateur).
- **Recherche dense** : cosinus exact calculé avec NumPy, sans HNSW. Le top 20 est compté en chunks, les pages sont dédupliquées, et un chunk de l'autre société ne compte pas.
- **BM25** : recalculé en Python sur ce même sous-corpus (k1 = 1,2, b = 0,75), avec l'analyseur français d'Elasticsearch utilisé en lecture seule. Aucun index n'a été modifié.
- **Modèles** : `intfloat/multilingual-e5-small`, `-base` et `-large`, un par processus, sur MPS (Apple), avec un lot de 64 textes.
- **Vérifications faites** :
  - préfixes `query: ` et `passage: ` ;
  - mean pooling puis `Normalize`, norme comprise entre 0,99999 et 1,00000 ;
  - aucune troncature (512 tokens au maximum ; le plus long texte en fait 483 avec le contexte, la plus longue question 58) ;
  - seuls `model.safetensors`, le tokenizer et la config ont été téléchargés.
- **Métriques** :
  - Hit@K : au moins une page pertinente dans le top K ;
  - Recall@K : part des pages pertinentes retrouvées ;
  - MRR@20 ;
  - nDCG@K (variante dédupliquée par page) : le chunk de rang i a un gain de 1 s'il apporte au moins une page de référence pas encore couverte, sinon 0 ; DCG = somme gain / log2(i + 1) ; IDCG = somme sur i = 1 … min(nombre de pages de référence, K) de 1 / log2(i + 1) ;
  - Extrait@10 : part des **32 questions qui ont un extrait exact** (toutes écrites par Claude ; les 40 de l'utilisateur sont hors dénominateur) dont un chunk de la bonne société, dans le top 10, contient l'extrait (texte normalisé).
  - Définitions et tests : `eval/metrics.py`, `tests/test_metrics.py`.
- **Bootstrap** : apparié, 10 000 tirages, graine 0.
- **Cache des embeddings** : le nom du fichier contient une empreinte (modèle, révision, variante, textes, préfixe, normalisation, longueur max, version de sentence-transformers). Les embeddings du premier passage ont été réutilisés après un contrôle : 8 lignes réencodées par fichier, cosinus = 1,000.
- **Latence BM25** : elle inclut l'analyse linguistique de la requête (appel `_analyze` local, environ 0,2 ms).

## Résultats principaux

| Config | Hit@10 | Recall@10 | MRR@20 | nDCG@10 | Latence P50 (ms) | Poids (Mo) |
|---|---|---|---|---|---|---|
| **bm25 raw** | **0.889** | 0.728 | **0.628** | **0.578** | 0.5 | 0 |
| bm25 ctx | **0.889** | **0.742** | 0.576 | 0.554 | 0.5 | 0 |
| e5-small raw | 0.736 | 0.545 | 0.458 | 0.411 | 6.9 | 493 |
| e5-small ctx | 0.694 | 0.538 | 0.437 | 0.385 | 6.9 | 493 |
| e5-base raw | 0.764 | 0.611 | 0.553 | 0.504 | 11.0 | 1 135 |
| e5-base ctx | 0.750 | 0.597 | 0.504 | 0.469 | 11.0 | 1 135 |
| e5-large raw | 0.681 | 0.549 | 0.483 | 0.442 | 26.8 | 2 262 |
| e5-large ctx | 0.778 | 0.603 | 0.518 | 0.467 | 26.8 | 2 262 |

Comparaisons clés (Δ et IC 95 %) :

| Comparaison | ΔHit@10 | ΔMRR@20 | ΔnDCG@10 |
|---|---|---|---|
| meilleur dense (e5-large ctx) − BM25 ctx | −0.111 [−0.208, −0.028] | −0.058 [−0.135, +0.018] | −0.087 [−0.146, −0.029] |
| e5-base raw − BM25 raw | −0.125 [−0.222, −0.028] | −0.075 [−0.172, +0.022] | −0.074 [−0.152, +0.001] |
| e5-base raw − e5-small raw | +0.028 [−0.069, +0.125] | +0.095 [+0.011, +0.180] | +0.093 [+0.027, +0.159] |
| e5-large raw − e5-small raw | −0.056 [−0.153, +0.042] | +0.025 [−0.063, +0.114] | +0.031 [−0.041, +0.101] |
| e5-large ctx − e5-small ctx | +0.083 [+0.000, +0.181] | +0.081 [−0.006, +0.167] | +0.082 [+0.020, +0.144] |
| e5-large ctx − e5-large raw | +0.097 [+0.014, +0.181] | +0.034 [−0.031, +0.099] | +0.025 [−0.025, +0.072] |
| bm25 ctx − bm25 raw | +0.000 [+0.000, +0.000] | −0.053 [−0.093, −0.018] | −0.024 [−0.051, +0.002] |

## Conclusions

1. **BM25 reste devant.** Aucun modèle E5 n'égale BM25 en Hit@10 ou en Recall@10, et l'écart est significatif pour les six configurations denses. BM25 est aussi 14 à 54 fois plus rapide (analyse de la requête comprise) et ne demande aucun modèle.
2. **L'hypothèse « e5-small est trop petit » n'est confirmée qu'en partie.**
   - e5-base fait mieux que e5-small sur le classement, avec un MRR à +0,095 et un nDCG@10 à +0,093, deux gains significatifs. En revanche, son gain en Hit@10 ne l'est pas.
   - e5-large ne fait pas mieux que e5-base, et même moins bien sans contexte.
   - La qualité ne suit donc pas la taille du modèle. Le plafond vient d'ailleurs.
3. **L'hypothèse du vocabulaire financier est compatible avec les données, mais n'est pas démontrée.**
   - Les 5 questions trouvées par BM25 et ratées par les trois E5 (sans contexte) portent toutes sur un chiffre financier de Safran : marge opérationnelle, résultat net, charge d'impôt, contribution exceptionnelle, chiffre d'affaires ajusté.
   - Avec un critère plus strict, « l'extrait exact est dans le top 10 », les modèles denses tombent à 0,56–0,63, contre 0,91 pour BM25.
4. **Les deux méthodes se complètent peu.**
   - Selon le modèle, dense ne trouve seul que 1 ou 2 questions que BM25 rate, alors que BM25 en trouve seul 10 à 16 que dense rate.
   - **À budget égal (20 chunks)**, l'union « BM25 top 10 + dense top 10 » ne fait pas mieux que BM25 top 20 : ΔHit@20 entre −0,014 et 0,000, ΔRecall@20 entre −0,022 et +0,003, aucun écart significatif.
   - *Correction* : la version précédente annonçait +1,4 à +2,8 points pour l'union. C'était une union de 20 chunks comparée au top 10 de BM25, donc pas à budget égal.
   - Cela explique pourquoi RRF ne bat pas BM25 à l'étape 4.
5. **Le contexte agit différemment selon la méthode.**
   - **BM25** : le Hit@10 ne change pas (aucune question gagnée ni perdue), mais le MRR baisse de 0,053, ce qui est significatif. Le premier bon chunk recule dans 21 questions et avance dans 3. Dans les exemples regardés, le contexte ajoute des termes génériques qui font remonter de mauvais chunks : un glossaire Safran qui contient « résultat net part du Groupe » passe premier pour une question LVMH, et une note sur les intérêts minoritaires passe devant les chiffres clés.
   - **Recherche dense** : le contexte aide seulement e5-large (+0,097 en Hit@10, significatif). Il est neutre ou légèrement négatif pour small et base.
   - **Écart avec l'étape 4** : sur les 5 rapports, le contexte aidait BM25 (Recall@20 de 0,888 à 0,927). L'hypothèse « le contexte aide à trouver la bonne société » est **réfutée** par l'ablation ([`ablation_ctx.md`](ablation_ctx.md)) : le nom de la société seul n'apporte rien, et le contexte ne réduit pas les chunks de la mauvaise société. Le gain vient de quelques questions sur des tableaux, dont aucune n'est chez LVMH ou Safran sans filtre.

## Meilleur compromis

- **Pour la pipeline : BM25**, avec ou sans contexte. C'est le plus efficace, le plus rapide et le plus léger.
- **Si on garde une partie dense : e5-base raw.** C'est le meilleur dense en MRR et nDCG. Comparé à e5-large, il est 2,4 fois plus rapide par requête (11,0 contre 26,8 ms), son encodage est 3,7 fois plus rapide, et ses poids sont 2 fois plus légers.
  - e5-large ctx a un Hit@10 voisin, mais pour 4 fois plus de calcul.
  - Ne pas choisir sur ce seul sous-corpus.

## Limites

- **Peu de questions** : 72 questions, d'où des intervalles larges, d'environ ±0,1 sur le Hit@10. Plusieurs écarts entre modèles E5 ne sont pas significatifs.
- **Annotations incomplètes** : les chiffres phares apparaissent sur beaucoup de pages, mais une seule ou quelques-unes sont annotées. Exemples : le chiffre d'affaires LVMH (lvmh-01, page 320 seulement) et le résultat net LVMH (u-lvmh-02). Cinq questions sont ratées par toutes les méthodes, dont ces deux-là.
- **Biais lexical** : les questions de Claude ont été ancrées par extrait exact, ce qui favorise BM25. Sur les questions de l'utilisateur, l'écart est plus petit (Hit@10 de 0,875 pour BM25 contre 0,850 pour e5-large ctx).
- **Pages larges** : les pages de l'utilisateur (ChatGPT) sont parfois données par groupe de questions (LVMH) ou par plage (Safran 19 et 20).
- **BM25 recalculé** : il est recalculé sur 2 sociétés (IDF du sous-corpus, normes non quantifiées), donc il n'est pas identique à Elasticsearch. Le sous-corpus sous-représente aussi la confusion entre sociétés.
- **Mesures de latence et de mémoire** : elles viennent d'une seule machine (MPS) et ont du bruit (P95 d'e5-base supérieur à celui d'e5-large). Le RSS ne compte pas toute la mémoire GPU : la mémoire MPS est donnée à part dans les tableaux complets.

## Recommandations

1. Garder BM25 comme recherche principale. Ne pas changer de modèle d'embedding dans la pipeline pour l'instant.
2. Les trois E5 restant loin de BM25, proposer `BAAI/bge-m3` (environ 2,2 Go, sans le lancer maintenant). Il produit à la fois des vecteurs denses et des poids lexicaux, ce qui vise directement le point faible observé sur les chiffres et les termes exacts.
3. Valider toute configuration retenue sur les 5 rapports, avec un jeu de questions indépendant. Ce jeu devrait avoir des pages annotées plus complètes (toutes les pages où le chiffre apparaît) et des questions non ancrées par extrait exact.
4. Un hybride BM25 + E5 n'est pas prioritaire : à budget égal, l'union n'apporte rien sur ce sous-corpus.
