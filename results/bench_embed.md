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
  - nDCG@K : gain binaire, un chunk gagne s'il apporte une page pertinente nouvelle.
- **Bootstrap** : apparié, 10 000 tirages, graine 0.

## Résultats principaux

| Config | Hit@10 | Recall@10 | MRR@20 | nDCG@10 | Latence P50 (ms) | Poids (Mo) |
|---|---|---|---|---|---|---|
| **bm25 raw** | **0.889** | 0.728 | **0.628** | **0.578** | 0.6 | 0 |
| bm25 ctx | **0.889** | **0.742** | 0.576 | 0.554 | 0.7 | 0 |
| e5-small raw | 0.736 | 0.545 | 0.458 | 0.411 | 7.1 | 493 |
| e5-small ctx | 0.694 | 0.538 | 0.437 | 0.385 | 7.1 | 493 |
| e5-base raw | 0.764 | 0.611 | 0.553 | 0.504 | 11.8 | 1 135 |
| e5-base ctx | 0.750 | 0.597 | 0.504 | 0.469 | 11.8 | 1 135 |
| e5-large raw | 0.681 | 0.549 | 0.483 | 0.442 | 27.9 | 2 262 |
| e5-large ctx | 0.778 | 0.603 | 0.518 | 0.467 | 27.9 | 2 262 |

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

1. **BM25 reste devant.** Aucun modèle E5 n'égale BM25 en Hit@10 ou en Recall@10, et l'écart est significatif pour les six configurations denses. BM25 est aussi 12 à 45 fois plus rapide et ne demande aucun modèle.
2. **L'hypothèse « e5-small est trop petit » n'est confirmée qu'en partie.**
   - e5-base fait mieux que e5-small sur le classement, avec un MRR à +0,095 et un nDCG@10 à +0,093, deux gains significatifs. En revanche, son gain en Hit@10 ne l'est pas.
   - e5-large ne fait pas mieux que e5-base, et même moins bien sans contexte.
   - La qualité ne suit donc pas la taille du modèle. Le plafond vient d'ailleurs.
3. **L'hypothèse du vocabulaire financier est compatible avec les données, mais n'est pas démontrée.**
   - Les 5 questions trouvées par BM25 et ratées par les trois E5 (sans contexte) portent toutes sur un chiffre financier de Safran : marge opérationnelle, résultat net, charge d'impôt, contribution exceptionnelle, chiffre d'affaires ajusté.
   - Avec un critère plus strict, « l'extrait exact est dans le top 10 », les modèles denses tombent à 0,56–0,63, contre 0,91 pour BM25.
4. **Les deux méthodes se complètent peu.**
   - Selon le modèle, dense ne trouve seul que 1 ou 2 questions que BM25 rate, alors que BM25 en trouve seul 10 à 16 que dense rate.
   - En réunissant les deux listes, le Hit@10 passe de 0,889 à 0,903–0,917 au mieux.
   - Ce faible gain possible explique pourquoi RRF ne bat pas BM25 à l'étape 4.
5. **Le contexte agit différemment selon la méthode.**
   - **BM25** : le Hit@10 ne change pas (aucune question gagnée ni perdue), mais le MRR baisse de 0,053, ce qui est significatif. Le premier bon chunk recule dans 21 questions et avance dans 3. Dans les exemples regardés, le contexte ajoute des termes génériques qui font remonter de mauvais chunks : un glossaire Safran qui contient « résultat net part du Groupe » passe premier pour une question LVMH, et une note sur les intérêts minoritaires passe devant les chiffres clés.
   - **Recherche dense** : le contexte aide seulement e5-large (+0,097 en Hit@10, significatif). Il est neutre ou légèrement négatif pour small et base.
   - **Écart avec l'étape 4** : sur les 5 rapports, le contexte aidait BM25 (Recall@20 de 0,888 à 0,927). Explication probable, non testée ici : avec 5 sociétés et sans filtre, le contexte aide surtout à trouver la bonne société. Avec 2 sociétés, cet avantage pèse moins que le bruit qu'il ajoute.

## Meilleur compromis

- **Pour la pipeline : BM25**, avec ou sans contexte. C'est le plus efficace, le plus rapide et le plus léger.
- **Si on garde une partie dense : e5-base raw.** C'est le meilleur dense en MRR et nDCG. Comparé à e5-large, il est 2,4 fois plus rapide par requête (11,8 contre 27,9 ms), son encodage est 3,7 fois plus rapide, et ses poids sont 2 fois plus légers.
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
4. Pour un hybride, tester un RRF pondéré qui favorise BM25, ou le dense seulement en rattrapage. Le gain maximal mesuré est d'environ +1,4 à +2,8 points de Hit@10.
