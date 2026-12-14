# Pièces de recherche des fragments du Parent Store

Version `frag-v2`. 5968 fragments. Représentation C, repli sur B. Longueurs comptées avec les tokenizers réels de BGE-M3 et du reranker (identiques sur ce corpus ; le plus grand des deux est retenu). Code : `src/table_fragment_repr.py` ; données : `data/tables/fragment_pieces.jsonl` (hors git).

- Type : C 2475 (41%), B 3493 ; raisons du repli : en-tête qui ressemble à une donnée 1645, plusieurs valeurs dans une cellule 738, en-têtes manquants 450, en-tête coupé sur plusieurs colonnes 266, valeur dans l'intitulé de ligne 233, colonne de valeurs sans intitulé 99, contrôle des cellules 35, nombre de cellules irrégulier 18, contrôle des nombres 6, en-tête seul 3.
- Représentation : tokens médiane 357, P90 518, max 8653 ; > 400 : 1328 fragments, découpés en pièces.
- Pièces (= futurs embeddings) : **8176** ; médiane 335, max 479 tokens ; > 400 : 128.
- Signalements : ligne longue sans en-tête utilisable : association colonne perdue 141, valeur longue coupée (intitulé et colonne répétés) 28, en-tête trop long : réduit au titre dans les pièces 2, nombres absents des pièces 2.
- Fragments découpés : 1293.

Exemple : `lvmh_2025-p0212-t0-f2`, 1021 tokens → 4 pièces. Deux premières :

````text
LVMH — Annexes (page 212)
[Tableau, page 212] Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire
S1‑5 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = Cibles liées à la gestion des impacts négatifs matériels, à la promotion ; Sections = SOC 1.3 ; Pages = 144
S1‑5 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = des impacts positifs et à la gestion des risques et opportunités matériels
S1‑6 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = Caractéristiques des salariés de l’entreprise ; Sections = SOC 1.2 ; Pages = 142
````

````text
LVMH — Annexes (page 212)
[Tableau, page 212] Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire
S1‑7 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = Caractéristiques des non‑salariés assimilés au personnel de l’entreprise ; Sections = MDP ; Pages = -
S1‑8 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = Couverture des négociations collectives et dialogue social ; Sections = SOC 1.4.4 ; Pages = 150
S1‑9 : Exigences de publication (selon les résultats de l’analyse de la matérialité) ESRS E5 – Utilisation des ressources et économie circulaire approches visant à gérer les risques matériels et à saisir les opportunités matérielles concernant le personnel de l’entreprise, et efficacité de ces actions = Indicateurs de diversité ; Sections = SOC 1.6 ; Pages = 158
````
