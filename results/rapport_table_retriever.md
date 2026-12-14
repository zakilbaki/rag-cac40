# Rapport : Table Retriever sur fragments et Parent-Child Retrieval (178 questions)

Retrieval seul. Aucun appel API LLM, générateur et juge inchangés, pipeline principale inchangée (référence),
`cac40_bgem3` et `cac40_tables` préservés, jeu de test indépendant non touché. Évaluation de la génération non lancée.
Détails : `results/table_fragment_repr.md`, `results/table_repr/parent_child.md`.

## 1. Corrections des pièces de recherche (`src/table_fragment_repr.py`, version `frag-v2`)

- Coupe entre cellules avec association gardée : chaque morceau reprend l'intitulé de la ligne
  (« intitulé : colonne = valeur ; … ») ; pour B, les cellules deviennent « colonne = valeur » avec l'en-tête.
- Valeur trop longue : coupée entre « atomes » protégés (nombres avec espaces, signe, parenthèses, unité),
  intitulé et colonne répétés.
- Longueurs comptées avec les tokenizers réels de BGE-M3 et du reranker (identiques sur ce corpus).
- Cas signalés : 141 lignes longues sans en-tête utilisable (association colonne perdue), 28 valeurs longues
  coupées, 2 en-têtes trop longs, 2 fragments avec un nombre absent des pièces.
- Preuve : fragment original jamais modifié. Replis de C vers B gardés : C 2 475 fragments (41 %), B 3 493.
- **8 176 pièces**, médiane 335 tokens ; 128 pièces entre 400 et 479 tokens (préfixe long), toutes ≤ 512.

## 2. Index `cac40_table_fragments` (`src/table_fragment_index.py`)

8 176 pièces, BGE-M3 (même configuration que `cac40_bgem3`), cache par contenu (modèle, révision, version,
texte). Métadonnées : piece_id, chunk_id, table_id, group_id, fragment_index, row_start, row_end, page_numbers,
company, document_id, representation_type. Les autres index sont inchangés.

## 3. et 4. Table Retriever et Parent-Child (`src/table_retriever.py`)

BM25 + kNN sur les pièces, RRF interne, dédoublonnage par chunk_id, puis par provenance (fragment écarté si
toutes ses lignes sont déjà dans un chunk général rattaché au même tableau : 309 cas parmi les 10 premiers),
un fragment par tableau ou groupe, 2 fragments injectés parmi les 20 candidats. Expansion : tableau entier si le
groupe fait au plus 600 tokens, sinon en-tête et fragments voisins dans 600 tokens ; lignes déjà présentes
retirées ; pages gardées.

## 5. Résultats (178 questions)

| Config | Page Recall | Value Recall | Contexte complet | MRR | Tableau : contexte complet | Factuel : contexte complet | Tokens ajoutés |
|---|---|---|---|---|---|---|---|
| A (BASE) | 80 % | 79 % | 85 % | 69 % | 45 % | 85 % | 0 |
| Q0 (BASE + C) | 81 % | 82 % | 87 % | 71 % | 55 % | 85 % | 0 |
| Q2 ancien index | 82 % | 81 % | **88 %** | **72 %** | **65 %** | 80 % | 0 |
| Q2 fragments | 80 % | 84 % | 85 % | 71 % | 50 % | 75 % | 0 |
| Q2 fragments + parent | 80 % | 85 % | 85 % | 71 % | 50 % | 75 % | 172 |
| Q2 fragments + référence | 82 % | **87 %** | 87 % | 71 % | 60 % | 80 % | 237 |

- **Nouveau chunking + index spécialisé (Q2 fragments − Q2 ancien)** : Contexte complet −2 [−4 ; −1], Page Recall
  −2 [−5 ; −1], Value Recall +3 [+1 ; +5]. Les fragments ramènent plus de valeurs, mais moins de pages de preuve.
  Cause visible : moins de preuves parmi les 20 candidats en tableau (Pool Recall@20 67 % contre 72 % avec
  l'ancien index).
- **Expansion parent (Q2 + parent − Q2 fragments)** : +0 partout, une valeur de plus. Elle touche 73 questions
  (médiane 374 tokens ajoutés) mais ajoute surtout des lignes de pages déjà retrouvées.
- **Contre une référence à budget comparable** : l'expansion fait moins bien (Contexte complet −2 [−4 ; +0]).
  La référence ajoute en moyenne un peu plus de tokens (237 contre 172), car elle ajoute des chunks entiers.
- **Latence** : +18 ms côté Elasticsearch pour les fragments ; expansion < 1 ms ; le reranker lit toujours
  20 paires par société.

## Conclusion

1. **Le nouveau Table Retriever ne bat pas l'ancien.** Q2 avec l'ancien index `cac40_tables` reste la meilleure
   configuration (Contexte complet 88 %, tableau 65 %).
2. **L'expansion Parent-Child n'apporte rien sur les métriques de retrieval.** Elle reste peut-être utile pour la
   génération (lignes complètes), mais cela n'est pas encore mesuré.
3. Les fragments isolés du texte autour perdent des indices utiles à la recherche (titres, phrases qui annoncent le
   tableau) que les chunks actuels gardent.

Tous les réglages ont été choisis sur ces 178 questions, donc les écarts sont optimistes.
