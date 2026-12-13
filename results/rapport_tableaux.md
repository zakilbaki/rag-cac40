# Rapport : retrieval des tableaux (décembre 2026)

Synthèse du travail sur les tableaux, de la revue manuelle jusqu'à la préparation du Table Retriever. Retrieval
seul : aucun appel API, générateur et juge inchangés, pipeline principale inchangée, jeu de test indépendant
non touché. Les chiffres viennent des rapports détaillés cités dans chaque section.

## 1. Point de départ

Les questions tableau sont les plus faibles de la pipeline (BASE : BM25 + kNN BGE-M3, RRF, reranker
bge-reranker-v2-m3 sur 20 candidats, top 10) : **Contexte complet@10 de 45 %** contre 85 % en global.

La revue de 15 chunks tabulaires (`results/revue_chunks_tabulaires.md`) a montré cinq défauts :

- en-tête perdu quand un grand tableau est coupé en plusieurs chunks ;
- tableau mélangé à du texte dans un même chunk ;
- contexte qui décrit le sujet sans la structure du tableau ;
- artefacts d'extraction (cellules répétées, colonnes `ColN`, lignes vides) ;
- tableau qui contient la preuve mal classé par le reranker.

## 2. Représentations des tableaux pour le reranker (40 questions)

Code : `src/table_repr.py` (version `tab-v2`), `eval/table_rerank.py`. Rapport : `results/table_repr/report.md`.

Mêmes 20 candidats, même reranker, top 10 ; seul le texte lu par le reranker change pour les chunks avec tableau.

| Représentation | Idée |
|---|---|
| A | chunk original (BASE) |
| B | en-têtes du tableau d'origine remises, `ColN` et lignes vides retirés |
| C | une ligne par rangée : « intitulé : colonne = valeur ; … » ; repli sur l'original si la structure est douteuse |
| D | contexte enrichi + B |

Contexte complet@10 sur les 40 questions tableau et multi-hop : A 55 %, B 55 %, **C 60 %**, D 60 %, RRF sans
reranker 57 %. Sur les seules questions tableau, C − A : Page Recall +8, Contexte complet +10, MRR +8 (bornes basses
des IC à 0).

- B ne change presque rien : seuls 23 % des blocs avaient perdu leur en-tête.
- D aide un peu à trouver le sujet, pas la bonne ligne du tableau.
- C est la seule représentation qui gagne partout. Coûts : 0,2 ms par chunk pour la transformation, +0,22 s de
  reranker en P50, 11 % des paires tabulaires tronquées à 512 tokens ; 36 % des chunks retombent sur l'original.

## 3. Contrôle de C sur les 178 questions

Code : `eval/table_rerank_all.py`. Rapport : `results/table_repr/all178.md`.

| Écart C − A (pts) [IC 95 %] | Page Recall | Contexte complet | MRR |
|---|---|---|---|
| Global (178) | +2 [−0 ; +4] | +2 [−1 ; +4] | +2 [+0 ; +4] |
| Hors 40 (138, non vues pendant la mise au point) | +1 [−1 ; +2] | +1 [+0 ; +2] | +0 |
| Factuel | +2 | +0 | −1 |
| Contexte | −3 | +0 | +1 |
| Tableau | +8 | +10 | +8 |

**C n'abîme rien ailleurs.** Gain réel mais petit en global, net sur les tableaux : 4 contextes complets gagnés,
1 perdu. C fait mieux que la RRF sans reranker (Page Recall +5, MRR +7, IC au-dessus de 0).

## 4. Index spécialisé `cac40_tables` et RRF pondérée (essai de la phase 3)

Code : `src/table_index.py`, `eval/table_index_eval.py`. Rapport : `results/table_repr/phase3.md`.

Nouvel index de 6 313 documents (un par chunk avec tableau, texte de recherche = C, ou B en repli, vecteurs BGE-M3
de ce texte). Index existants et leurs embeddings inchangés. Quatre listes (BM25 et kNN sur chaque index), RRF
pondérée avec un poids W pour l'index tableaux, reranker comme en C. W = 0 redonne exactement BASE + C (178 / 178).

| Contexte complet@10 | A | W = 0 | W = 0,25 | W = 0,5 | W = 1 |
|---|---|---|---|---|---|
| Tableau | 45 % | 55 % | 65 % | **70 %** | 70 % |
| Multi-hop | 65 % | 65 % | 70 % | 70 % | 60 % |
| Factuel | 85 % | 85 % | 80 % | **75 %** | 45 % |
| Global (178) | 85 % | 87 % | 87 % | 85 % | 71 % |

- L'index tableaux est très efficace sur les questions tableau : +25 points à W = 0,5.
- Il nuit aux autres : ses candidats prennent les places des pages de texte. Factuel −10 points à W = 0,5, chute
  générale dès W = 1.
- **Aucun poids fixe ne fait mieux que C seul en global.** Les poids sont choisis sur ces 178 questions, donc
  ces chiffres sont optimistes.
- Coût : environ 20 ms de plus côté Elasticsearch par question.

## 5. Parent Store et chunker tabulaire

Code : `src/table_store.py`. Bilan : `results/table_store.md`. Données : `data/tables/` (hors git).

On repart des 2 420 tableaux extraits, pas des chunks, pour ne pas garder les défauts du chunking actuel.

| Élément | Valeur |
|---|---|
| Tableaux parents | 2 420 (position retrouvée dans le PDF pour tous) |
| Titre, unité, période trouvés | 1 236, 1 211, 1 499 |
| Nouveaux chunks tabulaires | 5 968 (1 307 tableaux en un seul chunk) |
| Tokens par chunk | médiane 360, P90 404, max 8 806 |
| Au-dessus de 400 tokens | 606, dont 601 formés d'une seule ligne trop longue (signalés) |
| Groupes multipages associés | 70 (181 tableaux) |
| Structures ambiguës | 575 (gardées et signalées) |
| Futurs embeddings | 5 968 |

- Un chunk ne contient jamais de texte hors tableau ni deux tableaux. L'en-tête est répété dans chaque fragment,
  sans chevauchement. Sur 35 283 lignes non vides, aucune n'est perdue.
- Traçabilité : `chunk_id`, `table_id`, `fragment_index`, `total_fragments`, `row_start`, `row_end`,
  `page_numbers`, `company`, `document_id`.
- Accès direct, sans recherche vectorielle : `Store.parent(table_id)`, `Store.fragments(table_id)`,
  `Store.group(table_id)`, `Store.parent_of(chunk_id)`.
- Limites : le titre est la ligne au-dessus du tableau, parfois un titre de rubrique ; 133 tableaux ont un
  en-tête de plus de 200 tokens, souvent du texte pivoté mal lu par PyMuPDF.

## 6. Conclusions

1. **C est un gain sûr** : il améliore les tableaux sans rien abîmer ailleurs. C'est le meilleur candidat
   pour le texte lu par le reranker.
2. **Un index tableaux à poids fixe ne suffit pas** : il gagne en tableau ce qu'il perd en factuel.
3. **Il faut limiter la place des tableaux** : un quota de 3 à 5 places parmi les 20 candidats, ou un routage
   selon la question.
4. **Le Parent Store est prêt** : 5 968 fragments propres, à indexer une fois la représentation choisie.

## 7. Prochaines étapes proposées

1. Tester un quota pour l'index tableaux (3 à 5 places parmi les 20 candidats), sans nouvel embedding.
2. Choisir la représentation des fragments du Parent Store : Markdown, B ou C.
3. Encoder les 5 968 fragments, créer l'index des fragments, puis mesurer contre BASE + C.
4. Confirmer sur le jeu de test indépendant, une seule fois, à la fin.

## Commits

| Étape | Commit |
|---|---|
| Revue des 15 chunks | `e3d1676` |
| Représentations, 40 questions | `80f1011` |
| C sur 178 questions | `ff1fa7c` |
| Index `cac40_tables`, RRF pondérée | `88f3c64` |
| Parent Store et chunker | `013bb39` |
