# Représentations de recherche des fragments du Parent Store (sans embedding)

5968 fragments (`data/tables/fragments.jsonl`). Code : `src/table_fragment_repr.py`. Données : `data/tables/fragment_reprs.jsonl` (hors git). md = fragment tel quel ; B = ColN effacés, lignes et colonnes vides retirées ; C = « intitulé : colonne = valeur », repli sur B si la structure est douteuse. Une représentation de plus de 400 tokens est coupée en pièces de recherche (titre et en-tête répétés, coupe entre lignes, puis entre cellules, puis entre mots : aucun nombre coupé) ; la preuve reste le fragment original.

| Représentation | tokens médiane | P90 | max | fragments > 400 | fragments > 512 (reranker) | pièces (= embeddings) | pièces > 400 |
|---|---|---|---|---|---|---|---|
| md | 360 | 404 | 8806 | 606 | 348 | 8247 | 1339 |
| B | 355 | 402 | 8653 | 602 | 333 | 7399 | 80 |
| C | 357 | 518 | 8653 | 1328 | 615 | 8180 | 10 |

C transformé : 2475 fragments (41%) ; repli sur B : 3493 (en-tête qui ressemble à une donnée 1645, plusieurs valeurs dans une cellule 738, en-têtes manquants 450, en-tête coupé sur plusieurs colonnes 266, valeur dans l'intitulé de ligne 233, colonne de valeurs sans intitulé 99, contrôle des cellules 35, nombre de cellules irrégulier 18, contrôle des nombres 6, en-tête seul 3).

Les pièces au-dessus de 400 tokens sont celles dont l'en-tête seul dépasse presque le budget (au moins 40 tokens de données sont gardés par pièce).

## Exemple : fragment trop long

`lvmh_2025-p0212-t0-f2` : C 1021 tokens → 4 pièces (350, 351, 327, 149 tokens).

Première pièce :

````text
LVMH — Annexes (page 212)
[Tableau, page 212] Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire
S1‑5 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = Cibles liées à la gestion des impacts négatifs matériels, à la promotion ; Sections = SOC 1.3 ; Pages = 144
S1‑5 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = des impacts positifs et à la gestion des risques et opportunités matériels
S1‑6 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = Caractéristiques des salariés de l’entreprise ; Sections = SOC 1.2 ; Pages = 142
````
