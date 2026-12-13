# Revue manuelle : chunks tabulaires et contextes enrichis

Fichier généré à partir des données existantes, sans modification du code, sans appel API et sans réindexation. Les contenus sont reproduits tels qu'ils sont stockés, entre blocs de code, sans reformulation.

## Sources et définitions

- Tableau original : `data/extracted/<rapport>.jsonl`, champ `tables[k]` de la page (sortie de `src/extract.py` : PyMuPDF `find_tables(strategy="lines_strict")` puis `to_markdown()`). Une page = son texte hors tableaux, puis ses tableaux.
- Chunk : `data/chunks.jsonl`, champ `text` (sortie de `src/chunk.py` : paragraphes puis tableaux de chaque page ; unité de plus de 400 tokens e5 coupée par lignes ; chunks d'au plus 400 tokens e5, recouvrement de 60 tokens par unités entières). Pour chaque chunk on vérifie qu'il est identique au champ `chunk` de l'index `cac40_bgem3` (celui que lisent le reranker et le générateur).
- Contexte enrichi : `data/contexts.jsonl`, champ `context` (généré par lots via ChatGPT, `src/chatgpt_export.py` et `src/chatgpt_import.py`).
- Rattachement chunk-tableau : le chunk contient au moins une ligne significative du tableau (plus de 12 caractères, hors lignes `|---|`).
- Chunks précédents et suivants : tous les chunks qui contiennent une ligne du même tableau, dans l'ordre de `data/chunks.jsonl` (texte seul).
- Rangs : retrieval actuel (baseline, identique au top 10 transmis dans `results/rag_eval/full_v3`), cache `.cache/qt/runs/BASE.jsonl` : rang dans la fusion RRF (BM25 + kNN BGE-M3, 100 candidats chacun), rang dans le top 10 après reranking des 20 premiers candidats, score de bge-reranker-v2-m3 (caches `.cache/rerank`, `.cache/pipeline`, `.cache/qt`).
- Pertinent : chunk sur une page de référence d'un fait requis de la question, contenant une valeur requise. Non pertinent : chunk hors des pages de référence de la question (définition opérationnelle : les pages de référence peuvent être incomplètes).

## Index des exemples

| # | Catégorie | Société | Pages | Chunk | Question | Rang RRF | Rang après reranking | Score |
|---|---|---|---|---|---|---|---|---|
| 1 | Tableau simple correctement extrait | Safran | [64, 65] | `Safran-2025-00203` | u-saf-03 | 1 | 5 | 0.986 |
| 2 | Tableau simple correctement extrait | TotalEnergies | [425, 426] | `TotalEnergies-2025-02188` | tte-07 | 9 | 9 | 0.996 |
| 3 | Tableau simple correctement extrait ; pertinent mais écarté par le reranker | LVMH | [4, 5] | `LVMH-2025-00008` | u-lvmh-17 | 8 | — | 0.866 |
| 4 | Grand tableau réparti sur plusieurs chunks | Schneider Electric | [35, 36] | `Schneider_Electric-2025-00121` | u-sch-03 | 10 | 3 | 0.999 |
| 5 | Grand tableau réparti sur plusieurs chunks | TotalEnergies | [456] | `TotalEnergies-2025-02321` | u-tte-09 | 36 | — | 0.870 |
| 6 | Grand tableau réparti sur plusieurs chunks ; en-têtes complexes ; pertinent mais écarté par le reranker | Safran | [68] | `Safran-2025-00215` | u-saf-11 | 6 | — | 0.839 |
| 7 | En-têtes complexes | BNP Paribas | [169, 170] | `BNP_Paribas-2025-00698` | bnp-07 | 1 | 2 | 0.999 |
| 8 | En-têtes complexes ; grand tableau réparti sur plusieurs chunks | Safran | [385] | `Safran-2025-01407` | u-saf-10 | 7 | 8 | 0.930 |
| 9 | Tableau multipage | Schneider Electric | [119, 120] | `Schneider_Electric-2025-00381` | — | — | — | — |
| 10 | Tableau multipage | BNP Paribas | [184, 185] | `BNP_Paribas-2025-00754` | u-bnp-08 | absent | — | — |
| 11 | Chunk tabulaire bien classé par le reranker | BNP Paribas | [154] | `BNP_Paribas-2025-00638` | u-bnp-01 | 19 | 3 | 0.998 |
| 12 | Chunk tabulaire bien classé par le reranker ; en-têtes complexes | TotalEnergies | [239, 240] | `TotalEnergies-2025-01181` | tte-01 | 16 | 7 | 0.983 |
| 13 | Chunk tabulaire pertinent mais écarté par le reranker | Schneider Electric | [507, 508] | `Schneider_Electric-2025-02210` | u-sch-15 | 3 | — | 0.523 |
| 14 | Chunk tabulaire pertinent mais écarté par le reranker | Safran | [73] | `Safran-2025-00244` | u-saf-08 | 6 | — | 0.175 |
| 15 | Chunk tabulaire pertinent mais écarté par le reranker | LVMH | [63] | `LVMH-2025-00218` | u-lvmh-10 | 7 | — | 0.985 |

---

## Exemple 1 : Tableau simple correctement extrait

### 1. Identification

- Société : Safran
- Page(s) du chunk : [64, 65] (page de départ : 64)
- Identifiant du chunk : `Safran-2025-00203`
- Rapport extrait : `data/extracted/safran_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 64, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Safran-2025-00203`, `Safran-2025-00204`

````text
|(en millions d’euros)|2024|2025|Variation|
|---|---|---|---|
|**R&D totale**|**(1 980)**|**(2 080)**|**(100)**|
|Part des dépenses vendues aux clients|632|668|36|
|**Dépenses de R&D**|**(1 348)**|**(1 412)**|**(64)**|
|_En % du chiffre d’affaires_|_4,9 %_|_4,5 %_|_(0,4) pt_|
|Crédit d’impôt recherche (CIR)|178|177|(1)|
|**Dépenses de R&D après CIR**|**(1 170)**|**(1 235)**|**(65)**|
|Dépenses capitalisées brutes|325|344|19|
|Amortissements et dépréciations de R&D|(283)|(289)|(6)|
|**Impact résultat opérationnel courant**|**(1 128)**|**(1 179)**|**(51)**|
|_En % du chiffre d’affaires_|_4,1 %_|_3,8 %_|_(0,3) pt_|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
Les dépenses de R&T autofinancées correspondent aux dépenses brutes de recherche et technologie comptabilisées en charges, diminuées des produits
comptabilisés au titre des financements clients et subventions (hors crédit d'impôt recherche).
62
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d’euros)|2024|2025|Variation|
|---|---|---|---|
|**R&D totale**|**(1 980)**|**(2 080)**|**(100)**|
|Part des dépenses vendues aux clients|632|668|36|
|**Dépenses de R&D**|**(1 348)**|**(1 412)**|**(64)**|
|_En % du chiffre d’affaires_|_4,9 %_|_4,5 %_|_(0,4) pt_|
|Crédit d’impôt recherche (CIR)|178|177|(1)|
|**Dépenses de R&D après CIR**|**(1 170)**|**(1 235)**|**(65)**|
|Dépenses capitalisées brutes|325|344|19|
|Amortissements et dépréciations de R&D|(283)|(289)|(6)|
|**Impact résultat opérationnel courant**|**(1 128)**|**(1 179)**|**(51)**|
|_En % du chiffre d’affaires_|_4,1 %_|_3,8 %_|_(0,3) pt_|
Investissements
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
````

### 4. Contexte enrichi exact

````text
Présentation générale du Groupe, Investissements, Recherche et développement. Tableau comparatif des dépenses de R&D, des financements clients, du crédit d’impôt recherche, des dépenses capitalisées et de l’impact sur le résultat opérationnel courant.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 0 avant, 1 après.

#### Chunk suivant du même tableau (n_tokens 393) : `Safran-2025-00204`

Société : Safran ; pages : [64, 65] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|(en millions d’euros)|2024|2025|Variation|
|---|---|---|---|
|**R&D totale**|**(1 980)**|**(2 080)**|**(100)**|
|Part des dépenses vendues aux clients|632|668|36|
|**Dépenses de R&D**|**(1 348)**|**(1 412)**|**(64)**|
|_En % du chiffre d’affaires_|_4,9 %_|_4,5 %_|_(0,4) pt_|
|Crédit d’impôt recherche (CIR)|178|177|(1)|
|**Dépenses de R&D après CIR**|**(1 170)**|**(1 235)**|**(65)**|
|Dépenses capitalisées brutes|325|344|19|
|Amortissements et dépréciations de R&D|(283)|(289)|(6)|
|**Impact résultat opérationnel courant**|**(1 128)**|**(1 179)**|**(51)**|
|_En % du chiffre d’affaires_|_4,1 %_|_3,8 %_|_(0,3) pt_|
Investissements
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
◼six sites ont déployé la solution pour lire les informations de
traçabilité directement sur les pièces et équipements.
Le Groupe a ainsi lancé, par exemple, une initiative autour de la
culture stock mettant en avant le pilotage des flux internes à encours
constant (méthodologie CONWIP – CONstant Work In Process).
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 388
- Chunk, texte complet sans tokens spéciaux : 388 (multilingual-e5-small) ; 388 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 59 (multilingual-e5-small) ; 59 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 447 (multilingual-e5-small) ; 447 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 410 (limite 512)

### 7. Question associée et classement

- Question `u-saf-03` (factuel) : Quel est le montant total des dépenses de recherche et développement de Safran en 2025 ?
- Société de la question : Safran ; société détectée dans la question (filtre) : ['Safran']
- Pages de référence (faits requis) : [64]
- Valeurs requises présentes dans le texte du chunk : ['2080']
- Ce chunk : rang RRF 1 ; rang après reranking 5 ; score du reranker 0.9861

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Safran-2025-00199` | Safran | [63, 64] | False | oui | 2 | 0.9996 |
| 2 | `Safran-2025-00200` | Safran | [64] | False | oui | 3 | 0.9991 |
| 3 | `Safran-2025-01510` | Safran | [407, 408] | True | non | 7 | 0.9948 |
| 4 | `Safran-2025-01366` | Safran | [377] | False | non | 4 | 0.9910 |
| 5 | `Safran-2025-00203` | Safran | [64, 65] | True | oui | 1 | 0.9861 |
| 6 | `Safran-2025-01346` | Safran | [373, 374] | False | non | 5 | 0.9838 |
| 7 | `Safran-2025-01024` | Safran | [280, 281] | False | non | 14 | 0.9798 |
| 8 | `Safran-2025-01501` | Safran | [406] | False | non | 18 | 0.9625 |
| 9 | `Safran-2025-00025` | Safran | [15, 16] | False | non | 9 | 0.9588 |
| 10 | `Safran-2025-01271` | Safran | [357, 358] | False | non | 11 | 0.9552 |

---

## Exemple 2 : Tableau simple correctement extrait

### 1. Identification

- Société : TotalEnergies
- Page(s) du chunk : [425, 426] (page de départ : 425)
- Identifiant du chunk : `TotalEnergies-2025-02188`
- Rapport extrait : `data/extracted/totalenergies_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 425, tableau d'indice 1 (`tables[1]`) ; chunks qui en contiennent des lignes : `TotalEnergies-2025-02187`, `TotalEnergies-2025-02188`

````text
|Col1|Date de détachement Euronext et NYSE|Date de paiement Euronext|Date de paiement NYSE|
|---|---|---|---|
|Premier acompte|30 septembre 2026|2 octobre 2026|21 octobre 2026|
|Deuxième acompte|31 décembre 2026|5 janvier 2027|22 janvier 2027|
|Troisième acompte|31 mars 2027|2 avril 2027|20 avril 2027|
|Solde|30 juin 2027|2 juillet 2027|22 juillet 2027|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|Col1|Date de détachement Euronext et NYSE|Date de paiement Euronext|Date de paiement NYSE|
|---|---|---|---|
|Premier acompte|30 septembre 2026|2 octobre 2026|21 octobre 2026|
|Deuxième acompte|31 décembre 2026|5 janvier 2027|22 janvier 2027|
|Troisième acompte|31 mars 2027|2 avril 2027|20 avril 2027|
|Solde|30 juin 2027|2 juillet 2027|22 juillet 2027|
TotalEnergies et ses actionnaires
Retour à l’actionnaire et dividende
6
Dividendes au titre des cinq derniers exercices(1)
Dividende trimestriel (€/action)
3,81 €
1,0
+~30%
3,22 €
3,40 €
1,00
3,01 €
0,8
2,64 €
0,85
0,85
0,79
0,74
0,66
0,6
0,79
0,85
0,74
0,69
0,66
0,4
0,79
0,85
0,74
0,69
0,66
0,2
0,79
0,85
0,74
0,69
0,66
2021
2022
2023
2024
2021
2020
2022
2023
2025
2025
● Acomptes
● Solde
● Dividende exceptionnel
2024
0,0
(a) Les dividendes non réclamés se prescrivent cinq ans après leur mise en paiement.
(b) Sous réserve de l’approbation de l’Assemblée générale des actionnaires du 29 mai 2026.
Paiement du dividende sur les certiﬁcats représentatifs
d’actions
Par ailleurs, ING Belgique est la banque centralisatrice pour le paiement
de tous les coupons détachés des CR Actions en circulation. Le
paiement des coupons détachés des CR Actions est effectué sans frais,
sous réserve des retenues à la source et impôts éventuels, sur demande
````

### 4. Contexte enrichi exact

````text
TotalEnergies et ses actionnaires, Politique de dividende. Calendrier prévisionnel, graphique historique du dividende trimestriel et introduction aux modalités de paiement des coupons des certificats représentatifs d’actions.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 1 avant, 0 après.

#### Chunk précédent du même tableau (n_tokens 399) : `TotalEnergies-2025-02187`

Société : TotalEnergies ; pages : [425, 426] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Dividende 2025(a)|Premier acompte|Deuxième acompte|Troisième acompte|Solde|
|---|---|---|---|---|
|Montant EUR (action Euronext)|0,85 €|0,85 €|0,85 €|0,85 €|
|Montant USD (action NYSE)||0,987785 $|Fixé le 16 avril 2026|Fixé le 15 juillet 2026|
|Date de fixation|29 avril 2025|23 juillet 2025|29 octobre 2025|10 février 2026|
|Date de détachement Euronext et NYSE|1er octobre 2025|31 décembre 2025|31 mars 2026|30 juin 2026|
|(à partir du deuxième acompte)|||||
|Date de paiement Euronext|3 octobre 2025|5 janvier 2026|2 avril 2026|2 juillet 2026|
|Date de paiement NYSE||23 janvier 2026|23 avril 2026|22 juillet 2026|
|Col1|Date de détachement Euronext et NYSE|Date de paiement Euronext|Date de paiement NYSE|
|---|---|---|---|
|Premier acompte|30 septembre 2026|2 octobre 2026|21 octobre 2026|
|Deuxième acompte|31 décembre 2026|5 janvier 2027|22 janvier 2027|
|Troisième acompte|31 mars 2027|2 avril 2027|20 avril 2027|
|Solde|30 juin 2027|2 juillet 2027|22 juillet 2027|
TotalEnergies et ses actionnaires
Retour à l’actionnaire et dividende
6
Dividendes au titre des cinq derniers exercices(1)
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 395
- Chunk, texte complet sans tokens spéciaux : 395 (multilingual-e5-small) ; 395 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 51 (multilingual-e5-small) ; 51 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 446 (multilingual-e5-small) ; 446 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 416 (limite 512)

### 7. Question associée et classement

- Question `tte-07` (non classées) : Quel est le solde du dividende de TotalEnergies au titre de 2025 ?
- Société de la question : TotalEnergies ; société détectée dans la question (filtre) : ['TotalEnergies']
- Pages de référence (faits requis) : [51, 57, 425]
- Valeurs requises présentes dans le texte du chunk : ['0.85']
- Ce chunk : rang RRF 9 ; rang après reranking 9 ; score du reranker 0.9956

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `TotalEnergies-2025-02511` | TotalEnergies | [495] | True | non | 3 | 0.9999 |
| 2 | `TotalEnergies-2025-00244` | TotalEnergies | [57] | False | oui | 5 | 0.9997 |
| 3 | `TotalEnergies-2025-00208` | TotalEnergies | [51] | False | oui | 12 | 0.9996 |
| 4 | `TotalEnergies-2025-02184` | TotalEnergies | [425] | False | oui | 1 | 0.9993 |
| 5 | `TotalEnergies-2025-02185` | TotalEnergies | [425] | False | oui | 2 | 0.9977 |
| 6 | `TotalEnergies-2025-02192` | TotalEnergies | [426, 427] | True | non | 4 | 0.9972 |
| 7 | `TotalEnergies-2025-03129` | TotalEnergies | [621] | True | non | 10 | 0.9972 |
| 8 | `TotalEnergies-2025-03132` | TotalEnergies | [621, 622] | True | non | 7 | 0.9958 |
| 9 | `TotalEnergies-2025-02188` | TotalEnergies | [425, 426] | True | oui | 9 | 0.9956 |
| 10 | `TotalEnergies-2025-02435` | TotalEnergies | [478] | False | non | 16 | 0.9948 |

---

## Exemple 3 : Tableau simple correctement extrait ; pertinent mais écarté par le reranker

### 1. Identification

- Société : LVMH
- Page(s) du chunk : [4, 5] (page de départ : 4)
- Identifiant du chunk : `LVMH-2025-00008`
- Rapport extrait : `data/extracted/lvmh_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 4, tableau d'indice 1 (`tables[1]`) ; chunks qui en contiennent des lignes : `LVMH-2025-00008`

````text
|Résultat opérationnel courant par groupe d‘activités<br>(en millions d‘euros)|2025|2024|2023|
|---|---|---|---|
|Vins et Spiritueux|1 016|1 356|2 109|
|Mode et Maroquinerie|13 209|15 230|16 836|
|Parfums et Cosmétiques|727|671|713|
|Montres et Joaillerie|1 514|1 546|2 162|
|Distribution sélective|1 780|1 385|1 391|
|Autres activités et éliminations|(491)|(617)|(409)|
|**Total**|**17 755**|**19 571**|**22 802**|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|Résultat opérationnel courant par groupe d‘activités<br>(en millions d‘euros)|2025|2024|2023|
|---|---|---|---|
|Vins et Spiritueux|1 016|1 356|2 109|
|Mode et Maroquinerie|13 209|15 230|16 836|
|Parfums et Cosmétiques|727|671|713|
|Montres et Joaillerie|1 514|1 546|2 162|
|Distribution sélective|1 780|1 385|1 391|
|Autres activités et éliminations|(491)|(617)|(409)|
|**Total**|**17 755**|**19 571**|**22 802**|
﻿
Résultat net
(en millions d’euros)
Résultat net,
part du Groupe
(en millions d’euros)
Résultat net, part du Groupe
par action (avant dilution)
(en euros)
15 174
15 952
30,34
25,13
12 958
21,86
10 878
12 550
11 222
2023
2024
2025
2023
2024
2025
2023
2024
2025
Variation de la trésorerie issue
des opérations d’exploitation
(en millions d’euros)
Investissements
d’exploitation
(en millions d’euros)
Cash flow disponible
d’exploitation (a)
(en millions d’euros)
7 478
18 400 18 924 18 874
10 478
11 333
5 531
8 104
4 567
2023
2024
2025
2023
2024
2025
2023
2024
2025
(a) Voir le Tableau de variation de la trésorerie
consolidée en p. 323 pour la définition du
cash flow disponible d’exploitation.
Dividende par action (a)
(en euros)
````

### 4. Contexte enrichi exact

````text
Rubrique Chiffres clés, présentant le résultat opérationnel courant par groupe d’activités et des indicateurs financiers consolidés.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 0 avant, 0 après.

Aucun autre chunk ne contient de ligne de ces tableaux.

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 400
- Chunk, texte complet sans tokens spéciaux : 400 (multilingual-e5-small) ; 400 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 32 (multilingual-e5-small) ; 32 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 432 (multilingual-e5-small) ; 432 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 440 (limite 512)

### 7. Question associée et classement

- Question `u-lvmh-17` (multi-hop) : Quel groupe d'activités a le plus contribué à la diminution du résultat opérationnel courant de LVMH entre 2024 et 2025, en valeur absolue ?
- Société de la question : LVMH ; société détectée dans la question (filtre) : ['LVMH']
- Pages de référence (faits requis) : [4, 322]
- Valeurs requises présentes dans le texte du chunk : ['15230', '13209', '13209', '15230']
- Ce chunk : rang RRF 8 ; rang après reranking non retenu dans le top 10 ; score du reranker 0.8660

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `LVMH-2025-01308` | LVMH | [322] | False | oui | 1 | 0.9949 |
| 2 | `LVMH-2025-01309` | LVMH | [322] | True | oui | 2 | 0.9890 |
| 3 | `LVMH-2025-01306` | LVMH | [321, 322] | True | oui | 5 | 0.9846 |
| 4 | `LVMH-2025-01353` | LVMH | [334, 335] | False | non | 6 | 0.9688 |
| 5 | `LVMH-2025-01417` | LVMH | [352, 353] | False | non | 4 | 0.9584 |
| 6 | `LVMH-2025-00335` | LVMH | [86, 87] | True | non | 9 | 0.9564 |
| 7 | `LVMH-2025-01316` | LVMH | [324] | False | non | 12 | 0.9402 |
| 8 | `LVMH-2025-01310` | LVMH | [322] | True | oui | 11 | 0.9176 |
| 9 | `LVMH-2025-01305` | LVMH | [321, 322] | True | oui | 16 | 0.9035 |
| 10 | `LVMH-2025-01307` | LVMH | [322] | False | oui | 14 | 0.8874 |

### 8. Chunk textuel non pertinent préféré par le reranker

Premier chunk sans tableau, hors des pages de référence, retenu dans le top 10 : rang RRF 6 ; rang après reranking 4 ; score du reranker 0.9688.

#### Chunk préféré : `LVMH-2025-01353`

Société : LVMH ; pages : [334, 335] ; `has_table` : False ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
d’euros d’emprunts obligataires décomposés en deux tranches,
l’une de 1 100 millions d’euros à maturité mars 2029 et l’autre de
900 millions d’euros à maturité mars 2032.
332
Document d’enregistrement universel 2025
Commentaires sur les résultats et la situation financière DE L’EXERCICE
La société LVMH Moët Hennessy Louis Vuitton
2.2
Résultats de la société mère et perspectives d’avenir
Le résultat financier de l’exercice est de 9 060,3 millions d’euros ;
il était de 9 744,9 millions d’euros en 2024.
Le résultat d’exploitation reflète les charges d’exploitation
non refacturées aux filiales et participations, soit une charge
de 465,4 millions d’euros en 2025 contre 558,8 millions d’euros
en 2024.
Après effet positif de l’impôt sur les sociétés de 390,5 millions
d’euros, intégrant l’effet du résultat d’intégration fiscale, le
résultat net s’élève à 8 984,3 millions d’euros, en diminution par
rapport à celui de l’exercice 2024 qui s’élevait à 9 587,5 millions
d’euros.
Le résultat de gestion des filiales et participations est de
9 424,5 millions d’euros en 2025, contre 10 213,4 millions
d’euros en 2024. Cette évolution provient principalement de la
diminution des produits financiers de filiales et participations
(10 453,9 millions d’euros en 2025 contre 11 866,9 millions
d’euros en 2024) compensée par une diminution des provisions
et dépréciations des titres en portefeuille (994,7 millions d’euros
en 2025 contre 1 653,5 millions d’euros en 2024).
Les produits financiers de filiales et participations sont constitués
de dividendes et assimilés.
````

Contexte enrichi exact (`data/contexts.jsonl`, champ `context`) :

````text
Commentaire de gestion de la rubrique Résultats de la société mère et perspectives d’avenir, portant sur les résultats financier et d’exploitation, le résultat net et les produits de gestion des filiales et participations.
````

Longueurs :

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 399
- Chunk, texte complet sans tokens spéciaux : 399 (multilingual-e5-small) ; 399 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 46 (multilingual-e5-small) ; 46 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 445 (multilingual-e5-small) ; 445 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 439 (limite 512)

---

## Exemple 4 : Grand tableau réparti sur plusieurs chunks

### 1. Identification

- Société : Schneider Electric
- Page(s) du chunk : [35, 36] (page de départ : 35)
- Identifiant du chunk : `Schneider_Electric-2025-00121`
- Rapport extrait : `data/extracted/schneider_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 35, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Schneider_Electric-2025-00114`, `Schneider_Electric-2025-00115`, `Schneider_Electric-2025-00116`, `Schneider_Electric-2025-00117`, `Schneider_Electric-2025-00118`, `Schneider_Electric-2025-00119`, `Schneider_Electric-2025-00120`, `Schneider_Electric-2025-00121`

````text
|Agir avec|Col2|Col3|Col4|Col5|Col6|Col7|détermination pour le climat|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|en investissant et en développant continuellement des solutions<br>innovantes permettant une décarbonation immédiate et durable|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||||conformément à notre engagement Net-Zéro.|
|||||||||||||||||||||||||
|**Utiliser**|**Utiliser**|**Utiliser**|**Utiliser**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|en adoptant un comportement responsable et en utilisant au mieux|
||||||||||||||||||||||||les technologies digitales pour préserver la planète.|
|||||||||||||||||||||||||
|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|en appliquant à nous-mêmes, et à ceux qui nous entourent, des<br>normes sociales, de gouvernance et d’éthique élevées.|
|||||||||||||||||||||||||
|||||||||||||||||||||||||
|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**||||en veillant à ce que chacun de nos collaborateurs soit valorisé et<br>bénéficie d’un environnement de travail inclusif pour se développer|
||||||||||||||||||||||||et donner le meilleur de lui-même.|
|||||||||||||||||||||||||
|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|**générations**|**générations**|**générations**|**générations**|**générations**|**générations**|**générations**|||en favorisant l’apprentissage, la formation et le développement des<br>compétences de chaque génération pour ouvrir la voie aux|
||||||||||||||||||||||||générations suivantes.|
|||||||||||||||||||||||||
|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|en encourageant les initiatives locales et en permettant aux|
||||||||||||||||||||||||individus et aux partenaires de faire du développement durable|
||||||||||||||||||||||||une réalité pour tous.|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|en encourageant les initiatives locales et en permettant aux|
||||||||||||||||||||||||individus et aux partenaires de faire du développement durable|
||||||||||||||||||||||||une réalité pour tous.|
Rapport intégré
Nos résultats en matière de développement
durable (2021-2025)
Il y a 5 ans, Schneider Electric s’est engagé à prendre des mesures concrètes pour co-construire un avenir
meilleur, en accord avec les ODD des Nations Unies, et à mesurer son impact en toute transparence.
Les résultats 2025 du Schneider Sustainability Impact (SSI) démontrent que des changements rapides
et disruptifs sont possibles pour créer un monde plus durable dans des domaines complexes et variés.
En 2025, le SSI 2021-2025 s’est conclu avec un score de 8,86/10. Ce résultat représente la progression moyenne des 11 programmes SSI
````

### 4. Contexte enrichi exact

````text
Rapport intégré : Fin du tableau des engagements à long terme, consacrée aux communautés locales, suivie du commentaire introductif des résultats du Schneider Sustainability Impact.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 7 avant, 0 après.

#### Chunk précédent du même tableau (n_tokens 325) : `Schneider_Electric-2025-00114`

Société : Schneider Electric ; pages : [35] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
garantie par une vérification annuelle par un organisme tiers
indépendant et l’obtention d’une assurance limitée, conformément à
la norme d’assurance ISAE 3000 (révisée) (sauf SSI #+1).
Plus d’informations sur Schneider Sustainability Impact et
Schneider Sustainability Essentials dans le
chapitre 2, pages 79 à 88.
Plus d’informations sur nos contributions en faveur des
Objectifs de développement durable des Nations Unies
page 80.
35
se.com
Schneider Electric
|Agir avec|Col2|Col3|Col4|Col5|Col6|Col7|détermination pour le climat|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|en investissant et en développant continuellement des solutions<br>innovantes permettant une décarbonation immédiate et durable|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||||conformément à notre engagement Net-Zéro.|
|||||||||||||||||||||||||
````

#### Chunk précédent du même tableau (n_tokens 334) : `Schneider_Electric-2025-00115`

Société : Schneider Electric ; pages : [35] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||||||||||||||||||||||||conformément à notre engagement Net-Zéro.|
|||||||||||||||||||||||||
|**Utiliser**|**Utiliser**|**Utiliser**|**Utiliser**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|** efficacement lesressources**|en adoptant un comportement responsable et en utilisant au mieux|
||||||||||||||||||||||||les technologies digitales pour préserver la planète.|
|||||||||||||||||||||||||
````

#### Chunk précédent du même tableau (n_tokens 363) : `Schneider_Electric-2025-00116`

Société : Schneider Electric ; pages : [35] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||||||||||||||||||||||||les technologies digitales pour préserver la planète.|
|||||||||||||||||||||||||
|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|en appliquant à nous-mêmes, et à ceux qui nous entourent, des<br>normes sociales, de gouvernance et d’éthique élevées.|
|||||||||||||||||||||||||
|||||||||||||||||||||||||
````

#### Chunk précédent du même tableau (n_tokens 301) : `Schneider_Electric-2025-00117`

Société : Schneider Electric ; pages : [35] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**Agir dans le respect de**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|**     nos principes deconfiance**|en appliquant à nous-mêmes, et à ceux qui nous entourent, des<br>normes sociales, de gouvernance et d’éthique élevées.|
|||||||||||||||||||||||||
|||||||||||||||||||||||||
````

#### Chunk précédent du même tableau (n_tokens 296) : `Schneider_Electric-2025-00118`

Société : Schneider Electric ; pages : [35] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|||||||||||||||||||||||||
|||||||||||||||||||||||||
|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|**Garantir l’égalité**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**|** des chances**||||en veillant à ce que chacun de nos collaborateurs soit valorisé et<br>bénéficie d’un environnement de travail inclusif pour se développer|
||||||||||||||||||||||||et donner le meilleur de lui-même.|
|||||||||||||||||||||||||
````

#### Chunk précédent du même tableau (n_tokens 263) : `Schneider_Electric-2025-00119`

Société : Schneider Electric ; pages : [35] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||||||||||||||||||||||||et donner le meilleur de lui-même.|
|||||||||||||||||||||||||
|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|**générations**|**générations**|**générations**|**générations**|**générations**|**générations**|**générations**|||en favorisant l’apprentissage, la formation et le développement des<br>compétences de chaque génération pour ouvrir la voie aux|
||||||||||||||||||||||||générations suivantes.|
|||||||||||||||||||||||||
````

#### Chunk précédent du même tableau (n_tokens 388) : `Schneider_Electric-2025-00120`

Société : Schneider Electric ; pages : [35] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|**Mobiliser**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|** toutes les**|**générations**|**générations**|**générations**|**générations**|**générations**|**générations**|**générations**|||en favorisant l’apprentissage, la formation et le développement des<br>compétences de chaque génération pour ouvrir la voie aux|
||||||||||||||||||||||||générations suivantes.|
|||||||||||||||||||||||||
|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|**Soutenir**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|** les communautéslocales**|en encourageant les initiatives locales et en permettant aux|
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 397
- Chunk, texte complet sans tokens spéciaux : 397 (multilingual-e5-small) ; 397 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 35 (multilingual-e5-small) ; 35 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 432 (multilingual-e5-small) ; 432 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 428 (limite 512)

### 7. Question associée et classement

- Question `u-sch-03` (factuel) : Quel score Schneider Electric a-t-il obtenu à la clôture de son programme Schneider Sustainability Impact 2021-2025 ?
- Société de la question : Schneider Electric ; société détectée dans la question (filtre) : ['Schneider Electric']
- Pages de référence (faits requis) : [36]
- Valeurs requises présentes dans le texte du chunk : ['8.86']
- Ce chunk : rang RRF 10 ; rang après reranking 3 ; score du reranker 0.9994

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Schneider_Electric-2025-00122` | Schneider Electric | [36] | False | oui | 3 | 0.9999 |
| 2 | `Schneider_Electric-2025-01972` | Schneider Electric | [456, 457] | False | non | 1 | 0.9999 |
| 3 | `Schneider_Electric-2025-00121` | Schneider Electric | [35, 36] | True | oui | 10 | 0.9994 |
| 4 | `Schneider_Electric-2025-00250` | Schneider Electric | [83, 84] | False | non | 6 | 0.9992 |
| 5 | `Schneider_Electric-2025-00286` | Schneider Electric | [97] | False | non | 5 | 0.9985 |
| 6 | `Schneider_Electric-2025-00287` | Schneider Electric | [97, 98] | False | non | 9 | 0.9981 |
| 7 | `Schneider_Electric-2025-00220` | Schneider Electric | [77] | False | non | 11 | 0.9979 |
| 8 | `Schneider_Electric-2025-00219` | Schneider Electric | [76, 77] | False | non | 8 | 0.9974 |
| 9 | `Schneider_Electric-2025-01739` | Schneider Electric | [403, 404] | False | non | 4 | 0.9973 |
| 10 | `Schneider_Electric-2025-01996` | Schneider Electric | [462] | True | non | 2 | 0.9965 |

---

## Exemple 5 : Grand tableau réparti sur plusieurs chunks

### 1. Identification

- Société : TotalEnergies
- Page(s) du chunk : [456] (page de départ : 456)
- Identifiant du chunk : `TotalEnergies-2025-02321`
- Rapport extrait : `data/extracted/totalenergies_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 456, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `TotalEnergies-2025-02320`, `TotalEnergies-2025-02321`, `TotalEnergies-2025-02322`, `TotalEnergies-2025-02323`

````text
|Exercice (en millions de dollars)|Col2|2025|2024|2023|
|---|---|---|---|---|
|**Flux de trésorerie d’exploitation**|||||
|Résultat net de l’ensemble consolidé||13 357|16 031|21 510|
|Amortissements et pertes de valeur des immobilisations corporelles et incorporelles|(note 5.3)|13 847|13 107|13 818|
|Provisions et impôts différés|(note 5.5)|924|190|813|
|(Plus) Moins-value sur cessions d’actifs||(1 568)|(1 497)|(3 452)|
|Dividendes moins quote-part des résultats des sociétés mises en équivalence||(923)|124|649|
|Diminution (augmentation) du besoin en fonds de roulement|(note 5.5)|1 284|2 364|6 091|
|Autres, nets||422|535|1 250|
|**Flux de trésorerie d’exploitation**||**27 343**|**30 854**|**40 679**|
|**Flux de trésorerie d’investissement**|||||
|Investissements corporels et incorporels|(note 7)|(16 953)|(14 909)|(17 722)|
|Coût d’acquisition de sociétés consolidées, net de la trésorerie acquise||(1 999)|(2 439)|(1 772)|
|Coût d’acquisition de titres||(1 288)|(2 127)|(3 477)|
|Augmentation des prêts non courants||(1 960)|(2 275)|(1 889)|
|**Investissements**||**(22 200)**|**(21 750)**|**(24 860)**|
|Produits de cession d’actifs corporels et incorporels||1 713|727|3 789|
|Produits de cession de titres consolidés, net de la trésorerie cédée||855|2 167|3 561|
|Produits de cession d’autres titres||329|347|490|
|Remboursement de prêts non courants||1 172|1 177|566|
|**Désinvestissements**||**4 069**|**4 418**|**8 406**|
|**Flux de trésorerie d’investissement**||**(18 131)**|**(17 332)**|**(16 454)**|
|**Flux de trésorerie de financement**|||||
|Variation de capital :|||||
|– actionnaires de la société mère||492|521|383|
|– actions propres||(7 714)|(7 995)|(9 167)|
|Dividendes payés :|||||
|– aux actionnaires de la société mère||(8 121)|(7 717)|(7 517)|
|– aux intérêts ne conférant pas le contrôle||(482)|(322)|(311)|
|Émission nette de titres subordonnés à durée indéterminée|(note 9)|(1 139)|(457)|(1 081)|
|Rémunération des titres subordonnés à durée indéterminée|(note 9)|(303)|(314)|(314)|
|Autres opérations avec les intérêts ne conférant pas le contrôle||285|(67)|(126)|
|Émission nette d’emprunts non courants|(note 15)|7 981|7 532|130|
|Variation des dettes financières courantes||(4 153)|(5 142)|(14 289)|
|Variation des actifs et passifs financiers courants|(note 15)|3 220|(464)|2 562|
|**Flux de trésorerie de financement**||**(9 934)**|**(14 425)**|**(29 730)**|
|**Augmentation (diminution) de la trésorerie**||**(722)**|**(903)**|**(5 505)**|
|Incidence des variations de change||1 080|(516)|(258)|
|Trésorerie en début de période||25 844|27 263|33 026|
|**Trésorerie en fin de période**|(note 15)|**26 202**|**25 844**|**27 263**|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|Diminution (augmentation) du besoin en fonds de roulement|(note 5.5)|1 284|2 364|6 091|
|Autres, nets||422|535|1 250|
|**Flux de trésorerie d’exploitation**||**27 343**|**30 854**|**40 679**|
|**Flux de trésorerie d’investissement**|||||
|Investissements corporels et incorporels|(note 7)|(16 953)|(14 909)|(17 722)|
|Coût d’acquisition de sociétés consolidées, net de la trésorerie acquise||(1 999)|(2 439)|(1 772)|
|Coût d’acquisition de titres||(1 288)|(2 127)|(3 477)|
|Augmentation des prêts non courants||(1 960)|(2 275)|(1 889)|
|**Investissements**||**(22 200)**|**(21 750)**|**(24 860)**|
|Produits de cession d’actifs corporels et incorporels||1 713|727|3 789|
|Produits de cession de titres consolidés, net de la trésorerie cédée||855|2 167|3 561|
|Produits de cession d’autres titres||329|347|490|
|Remboursement de prêts non courants||1 172|1 177|566|
|**Désinvestissements**||**4 069**|**4 418**|**8 406**|
````

### 4. Contexte enrichi exact

````text
Comptes consolidés, Tableau de flux de trésorerie consolidé : tableau comparatif des flux d’exploitation et des flux d’investissement, détaillant les investissements, acquisitions, cessions et remboursements de prêts.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 1 avant, 2 après.

#### Chunk précédent du même tableau (n_tokens 397) : `TotalEnergies-2025-02320`

Société : TotalEnergies ; pages : [455, 456] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Total passifs courants**||**92 563**|**87 960**|**88 785**|
|**Total passif et capitaux propres**||**291 055**|**285 487**|**283 654**|
Comptes consolidés
Tableau de ﬂux de trésorerie consolidé
8
8.5 Tableau de ﬂux de trésorerie consolidé
TotalEnergies
456
TotalEnergies — Document d’enregistrement universel 2025
|Exercice (en millions de dollars)|Col2|2025|2024|2023|
|---|---|---|---|---|
|**Flux de trésorerie d’exploitation**|||||
|Résultat net de l’ensemble consolidé||13 357|16 031|21 510|
|Amortissements et pertes de valeur des immobilisations corporelles et incorporelles|(note 5.3)|13 847|13 107|13 818|
|Provisions et impôts différés|(note 5.5)|924|190|813|
|(Plus) Moins-value sur cessions d’actifs||(1 568)|(1 497)|(3 452)|
|Dividendes moins quote-part des résultats des sociétés mises en équivalence||(923)|124|649|
|Diminution (augmentation) du besoin en fonds de roulement|(note 5.5)|1 284|2 364|6 091|
|Autres, nets||422|535|1 250|
|**Flux de trésorerie d’exploitation**||**27 343**|**30 854**|**40 679**|
````

#### Chunk suivant du même tableau (n_tokens 394) : `TotalEnergies-2025-02322`

Société : TotalEnergies ; pages : [456] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Produits de cession d’autres titres||329|347|490|
|Remboursement de prêts non courants||1 172|1 177|566|
|**Désinvestissements**||**4 069**|**4 418**|**8 406**|
|**Flux de trésorerie d’investissement**||**(18 131)**|**(17 332)**|**(16 454)**|
|**Flux de trésorerie de financement**|||||
|Variation de capital :|||||
|– actionnaires de la société mère||492|521|383|
|– actions propres||(7 714)|(7 995)|(9 167)|
|Dividendes payés :|||||
|– aux actionnaires de la société mère||(8 121)|(7 717)|(7 517)|
|– aux intérêts ne conférant pas le contrôle||(482)|(322)|(311)|
|Émission nette de titres subordonnés à durée indéterminée|(note 9)|(1 139)|(457)|(1 081)|
|Rémunération des titres subordonnés à durée indéterminée|(note 9)|(303)|(314)|(314)|
|Autres opérations avec les intérêts ne conférant pas le contrôle||285|(67)|(126)|
|Émission nette d’emprunts non courants|(note 15)|7 981|7 532|130|
|Variation des dettes financières courantes||(4 153)|(5 142)|(14 289)|
````

#### Chunk suivant du même tableau (n_tokens 389) : `TotalEnergies-2025-02323`

Société : TotalEnergies ; pages : [456, 457] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Autres opérations avec les intérêts ne conférant pas le contrôle||285|(67)|(126)|
|Émission nette d’emprunts non courants|(note 15)|7 981|7 532|130|
|Variation des dettes financières courantes||(4 153)|(5 142)|(14 289)|
|Variation des actifs et passifs financiers courants|(note 15)|3 220|(464)|2 562|
|**Flux de trésorerie de financement**||**(9 934)**|**(14 425)**|**(29 730)**|
|**Augmentation (diminution) de la trésorerie**||**(722)**|**(903)**|**(5 505)**|
|Incidence des variations de change||1 080|(516)|(258)|
|Trésorerie en début de période||25 844|27 263|33 026|
|**Trésorerie en fin de période**|(note 15)|**26 202**|**25 844**|**27 263**|
Comptes consolidés
Variation des capitaux propres consolidés
8
8.6 Variation des capitaux propres consolidés
TotalEnergies
(a) Actions propres destinées à la couverture des plans d’actions de performance.
Le détail de la variation des capitaux propres est présenté en note 9.
TotalEnergies — Document d’enregistrement universel 2025 457
|TotalEnergies|Actions émises|Col3|Primes et|Col5|Actions autodétenues|Col7|Capitaux|Intérêts ne|Col10|
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 384
- Chunk, texte complet sans tokens spéciaux : 384 (multilingual-e5-small) ; 384 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 54 (multilingual-e5-small) ; 54 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 438 (multilingual-e5-small) ; 438 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 413 (limite 512)

### 7. Question associée et classement

- Question `u-tte-09` (tableau) : Quels sont les flux de trésorerie consolidés d’exploitation, d’investissement et de financement en 2025 ?
- Société de la question : TotalEnergies ; société détectée dans la question (filtre) : aucune
- Pages de référence (faits requis) : [456]
- Valeurs requises présentes dans le texte du chunk : ['27343']
- Ce chunk : rang RRF 36 ; rang après reranking non reclassé (hors des 20 candidats reclassés) ; score du reranker 0.8703

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Schneider_Electric-2025-02429` | Schneider Electric | [557] | False | non | 1 | 0.9953 |
| 2 | `Schneider_Electric-2025-02430` | Schneider Electric | [557] | False | non | 3 | 0.9860 |
| 3 | `TotalEnergies-2025-00272` | TotalEnergies | [62] | True | non | 15 | 0.9767 |
| 4 | `Schneider_Electric-2025-02428` | Schneider Electric | [557] | False | non | 6 | 0.9694 |
| 5 | `TotalEnergies-2025-00271` | TotalEnergies | [62] | True | non | 17 | 0.9608 |
| 6 | `LVMH-2025-01329` | LVMH | [326] | False | non | 19 | 0.9595 |
| 7 | `Schneider_Electric-2025-02427` | Schneider Electric | [556, 557] | True | non | 10 | 0.9590 |
| 8 | `TotalEnergies-2025-00274` | TotalEnergies | [62] | True | non | 14 | 0.9507 |
| 9 | `TotalEnergies-2025-02320` | TotalEnergies | [455, 456] | True | oui | 12 | 0.9399 |
| 10 | `LVMH-2025-01331` | LVMH | [326] | False | non | 18 | 0.9322 |

### 8. Chunk textuel non pertinent préféré par le reranker

Le chunk tabulaire n'a pas été soumis au reranker (hors des 20 premiers candidats RRF).

Premier chunk sans tableau, hors des pages de référence, retenu dans le top 10 : rang RRF 1 ; rang après reranking 1 ; score du reranker 0.9953.

#### Chunk préféré : `Schneider_Electric-2025-02429`

Société : Schneider Electric ; pages : [557] ; `has_table` : False ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
La trésorerie provenant des activités d’exploitation est en hausse, passant de 5 580 millions d’euros en 2024 à 6 131 millions d’euros en
2025.
Flux de trésorerie affectés aux opérations d’investissement
L’investissement net d’exploitation, qui comprend les coûts de développement capitalisés, constitue un décaissement de 1 496 millions
d’euros en 2025, en hausse de 132 millions d'euros par rapport au décaissement de 1 364 millions d’euros en 2024. Cela représente 3,7 %
du chiffre d’affaires en 2025 (3,6 % en 2024), dont 2,5% liés aux investissements corporels nets et 1,2% liés aux investissements
incorporels (principalement des dépenses de développement capitalisées), alors que le Groupe poursuit l'expansion de ses capacités
industrielles et son effort d'innovation.
Le cash-ﬂow libre (ﬂux de trésorerie générés par les activités d’exploitation diminués de l’investissement net d’exploitation) s’élève à 4 635
millions d’euros en 2025, contre 4 216 millions d’euros en 2024.
Le ratio de conversion en cash (cash-ﬂow libre rapporté au résultat net part du Groupe des activités poursuivies) s’élève à 111 % en 2025,
contre 99 % en 2024.
Les acquisitions et cessions d'actvités, nettes du cash acquis et cédé, représentent une sortie de trésorerie de 1 158 millions d’euros en
2025. En 2024, l’investissement financier net de la trésorerie acquise nette des cessions était un décaissement de 452 millions d’euros.
````

Contexte enrichi exact (`data/contexts.jsonl`, champ `context`) :

````text
Chapitre 5 – Comptes consolidés : Commentaire de gestion sur les flux de trésorerie affectés aux opérations d’investissement, l’investissement net d’exploitation, le cash-flow libre, le ratio de conversion en cash et les acquisitions et cessions d’activités.
````

Longueurs :

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 371
- Chunk, texte complet sans tokens spéciaux : 371 (multilingual-e5-small) ; 371 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 64 (multilingual-e5-small) ; 64 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 435 (multilingual-e5-small) ; 435 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 400 (limite 512)

---

## Exemple 6 : Grand tableau réparti sur plusieurs chunks ; en-têtes complexes ; pertinent mais écarté par le reranker

### 1. Identification

- Société : Safran
- Page(s) du chunk : [68] (page de départ : 68)
- Identifiant du chunk : `Safran-2025-00215`
- Rapport extrait : `data/extracted/safran_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 68, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Safran-2025-00214`, `Safran-2025-00215`, `Safran-2025-00216`, `Safran-2025-00217`, `Safran-2025-00218`, `Safran-2025-00219`, `Safran-2025-00220`

````text
|Col1|Col2|Couverture de change|Regroupements d’entreprises|Col5|
|---|---|---|---|---|
||**Données**<br>**consolidées**|**Revalorisation**<br>** du chiffre**<br>**Différés des**<br>**résultats sur**|**Amortissements**<br>**incorporels fusion**<br>**Effets des autres**<br>** regroupements**|**Données**<br>**ajustées**|
|_(en millions d’euros)_|** 31.12.2025**|**d’affaires(1)**<br>**couvertures(2)**|**Sagem/Snecma(3)**<br>**d’entreprises(4)**|**31.12.2025**|
|**Chiffre d’affaires**|**31 189**|**140**<br>**-**|**-**<br>**-**|**31 329**|
|Autres produits et charges|||||
|opérationnels courants|(26 603)|(19)<br>(15)|16<br>267|(26 354)|
|Quote-part dans le résultat|||||
|net des co-entreprises|201|-<br>-|-<br>21|222|
|**Résultat opérationnel courant**|**4 787**|**121**<br>**(15)**|**16**<br>**288**|**5 197**|
|Autres produits et charges|||||
|opérationnels non courants|(479)|-<br>-|-<br>-|(479)|
|**Résultat opérationnel**|**4 308**|**121**<br>**(15)**|**16**<br>**288**|**4 718**|
|Coût de la dette nette|116|-<br>-|-<br>-|116|
|Résultat financier lié|||||
|au change|5 832|(121)<br>(5 701)|-<br>-|10|
|Autres produits<br>et charges financiers|13|-<br>-|-<br>-|13|
|**Résultat financier**|**5 961**|**(121)**<br>**(5 701)**|**-**<br>**-**|**139**|
|Produit (charge) d’impôts|(2 983)|-<br>1 479|(4)<br>(63)|(1 571)|
|**Résultat net**|**7 286**|**-**<br>**(4 237)**|**12**<br>**225**|**3 286**|
|**Résultat attribuable**<br>**aux intérêts minoritaires**|**(109)**|**-**<br>**(3)**|**-**<br>**-**|**(112)**|
|**RÉSULTAT NET PART**<br>**DU GROUPE**|**7 177**|**-**<br>**(4 240)**|**12**<br>**225**|**3 174**|
````

Page 68, tableau d'indice 1 (`tables[1]`) ; chunks qui en contiennent des lignes : `Safran-2025-00214`, `Safran-2025-00215`, `Safran-2025-00216`, `Safran-2025-00220`

````text
|Col1|Col2|Couverture de change|Regroupements d’entreprises|Col5|
|---|---|---|---|---|
||**Données**<br>**consolidées**|**Revalorisation**<br>** du chiffre**<br>**Différés des**<br>**résultats sur**|**Amortissements**<br>**incorporels fusion**<br>**Effets des autres**<br>** regroupements**|**Données**<br>**ajustées**|
|_(en millions d’euros)_|** 31.12.2025**|**d’affaires(1)**<br>**couvertures(2)**|**Sagem/Snecma(3)**<br>**d’entreprises(4)**|**31.12.2025**|
|**Résultat opérationnel**|**4 308**|**121**<br>**(15)**|**16**<br>**288**|**4 718**|
|Amortissements, provisions et|||||
|dépréciations nettes courantes|1 409|-<br>(15)|16<br>(269)|1 141|
|Amortissements, provisions|||||
|et dépréciations nettes|||||
|non courantes|459|-<br>-|-<br>-|459|
|**EBITDA**|**6 176**|**121**<br>**(30)**|**32**<br>**19**|**6 318**|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
des amortissements/dépréciations des actifs identifiés lors des autres regroupements d’entreprises.
66
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Col2|Couverture de change|Regroupements d’entreprises|Col5|
|---|---|---|---|---|
||**Données**<br>**consolidées**|**Revalorisation**<br>** du chiffre**<br>**Différés des**<br>**résultats sur**|**Amortissements**<br>**incorporels fusion**<br>**Effets des autres**<br>** regroupements**|**Données**<br>**ajustées**|
|_(en millions d’euros)_|** 31.12.2025**|**d’affaires(1)**<br>**couvertures(2)**|**Sagem/Snecma(3)**<br>**d’entreprises(4)**|**31.12.2025**|
|**Chiffre d’affaires**|**31 189**|**140**<br>**-**|**-**<br>**-**|**31 329**|
|Autres produits et charges|||||
|opérationnels courants|(26 603)|(19)<br>(15)|16<br>267|(26 354)|
|Quote-part dans le résultat|||||
|net des co-entreprises|201|-<br>-|-<br>21|222|
````

### 4. Contexte enrichi exact

````text
Chapitre « Présentation générale du Groupe » : début de la table de passage du compte de résultat consolidé au compte de résultat ajusté, avec les colonnes de retraitement et les agrégats de chiffre d’affaires et de produits et charges opérationnels courants.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 1 avant, 5 après.

#### Chunk précédent du même tableau (n_tokens 373) : `Safran-2025-00214`

Société : Safran ; pages : [68] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
Réconciliation de l’EBITDA avec le résultat opérationnel
Le passage du résultat opérationnel à l’EBITDA est le suivant :
(1)
Revalorisation (par devise) du chiffre d’affaires net des achats en devises au cours couvert (ce cours résultant du cours de change effectivement obtenu sur
l’année dans le cadre des stratégies de couvertures, incluant les primes sur options dénouées), par reclassement des impacts des couvertures dénouées
affectées aux flux comptabilisés en résultat.
(2)
Variations de valeur des couvertures afférentes aux flux qui seront comptabilisés en résultat sur des périodes futures pour (5 701) millions d’euros hors impôts, et
effet de la prise en compte des couvertures dans l’évaluation des provisions pour pertes à terminaison pour (15) millions d’euros au 31 décembre 2025.
(3)
Annulation des amortissements/dépréciations des actifs incorporels liés à la revalorisation des programmes aéronautiques issue de l’application de la
norme IFRS 3 à l’opération de fusion Sagem SA/Snecma.
(4)
Annulation des effets de revalorisation des actifs lors de l’acquisition de Zodiac Aerospace pour 175 millions d’euros hors impôts différés et annulation
des amortissements/dépréciations des actifs identifiés lors des autres regroupements d’entreprises.
66
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Col2|Couverture de change|Regroupements d’entreprises|Col5|
|---|---|---|---|---|
````

#### Chunk suivant du même tableau (n_tokens 374) : `Safran-2025-00216`

Société : Safran ; pages : [68] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|opérationnels courants|(26 603)|(19)<br>(15)|16<br>267|(26 354)|
|Quote-part dans le résultat|||||
|net des co-entreprises|201|-<br>-|-<br>21|222|
|**Résultat opérationnel courant**|**4 787**|**121**<br>**(15)**|**16**<br>**288**|**5 197**|
|Autres produits et charges|||||
|opérationnels non courants|(479)|-<br>-|-<br>-|(479)|
|**Résultat opérationnel**|**4 308**|**121**<br>**(15)**|**16**<br>**288**|**4 718**|
|Coût de la dette nette|116|-<br>-|-<br>-|116|
|Résultat financier lié|||||
|au change|5 832|(121)<br>(5 701)|-<br>-|10|
|Autres produits<br>et charges financiers|13|-<br>-|-<br>-|13|
|**Résultat financier**|**5 961**|**(121)**<br>**(5 701)**|**-**<br>**-**|**139**|
|Produit (charge) d’impôts|(2 983)|-<br>1 479|(4)<br>(63)|(1 571)|
````

#### Chunk suivant du même tableau (n_tokens 229) : `Safran-2025-00217`

Société : Safran ; pages : [68] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Résultat financier**|**5 961**|**(121)**<br>**(5 701)**|**-**<br>**-**|**139**|
|Produit (charge) d’impôts|(2 983)|-<br>1 479|(4)<br>(63)|(1 571)|
|**Résultat net**|**7 286**|**-**<br>**(4 237)**|**12**<br>**225**|**3 286**|
|**Résultat attribuable**<br>**aux intérêts minoritaires**|**(109)**|**-**<br>**(3)**|**-**<br>**-**|**(112)**|
|**RÉSULTAT NET PART**<br>**DU GROUPE**|**7 177**|**-**<br>**(4 240)**|**12**<br>**225**|**3 174**|
````

#### Chunk suivant du même tableau (n_tokens 107) : `Safran-2025-00218`

Société : Safran ; pages : [68] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Résultat attribuable**<br>**aux intérêts minoritaires**|**(109)**|**-**<br>**(3)**|**-**<br>**-**|**(112)**|
|**RÉSULTAT NET PART**<br>**DU GROUPE**|**7 177**|**-**<br>**(4 240)**|**12**<br>**225**|**3 174**|
````

#### Chunk suivant du même tableau (n_tokens 53) : `Safran-2025-00219`

Société : Safran ; pages : [68] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**RÉSULTAT NET PART**<br>**DU GROUPE**|**7 177**|**-**<br>**(4 240)**|**12**<br>**225**|**3 174**|
````

#### Chunk suivant du même tableau (n_tokens 393) : `Safran-2025-00220`

Société : Safran ; pages : [68, 69] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Col1|Col2|Couverture de change|Regroupements d’entreprises|Col5|
|---|---|---|---|---|
||**Données**<br>**consolidées**|**Revalorisation**<br>** du chiffre**<br>**Différés des**<br>**résultats sur**|**Amortissements**<br>**incorporels fusion**<br>**Effets des autres**<br>** regroupements**|**Données**<br>**ajustées**|
|_(en millions d’euros)_|** 31.12.2025**|**d’affaires(1)**<br>**couvertures(2)**|**Sagem/Snecma(3)**<br>**d’entreprises(4)**|**31.12.2025**|
|**Résultat opérationnel**|**4 308**|**121**<br>**(15)**|**16**<br>**288**|**4 718**|
|Amortissements, provisions et|||||
|dépréciations nettes courantes|1 409|-<br>(15)|16<br>(269)|1 141|
|Amortissements, provisions|||||
|et dépréciations nettes|||||
|non courantes|459|-<br>-|-<br>-|459|
|**EBITDA**|**6 176**|**121**<br>**(30)**|**32**<br>**19**|**6 318**|
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
1
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 363
- Chunk, texte complet sans tokens spéciaux : 363 (multilingual-e5-small) ; 363 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 65 (multilingual-e5-small) ; 65 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 428 (multilingual-e5-small) ; 428 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 399 (limite 512)

### 7. Question associée et classement

- Question `u-saf-11` (contexte) : Pourquoi le chiffre d'affaires consolidé de Safran en 2025 diffère-t-il de son chiffre d'affaires ajusté ?
- Société de la question : Safran ; société détectée dans la question (filtre) : ['Safran']
- Pages de référence (faits requis) : [68]
- Valeurs requises présentes dans le texte du chunk : ['31189', '31329', '140']
- Ce chunk : rang RRF 6 ; rang après reranking non retenu dans le top 10 ; score du reranker 0.8395

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Safran-2025-00248` | Safran | [74, 75] | True | non | 1 | 0.9806 |
| 2 | `Safran-2025-00741` | Safran | [211] | False | non | 18 | 0.9464 |
| 3 | `Safran-2025-01170` | Safran | [324] | True | non | 11 | 0.9442 |
| 4 | `Safran-2025-00705` | Safran | [201] | True | non | 5 | 0.9419 |
| 5 | `Safran-2025-00007` | Safran | [3, 4, 5] | False | non | 4 | 0.9414 |
| 6 | `Safran-2025-01507` | Safran | [407] | False | non | 3 | 0.9212 |
| 7 | `Safran-2025-00213` | Safran | [67, 68] | False | oui | 10 | 0.9149 |
| 8 | `Safran-2025-00027` | Safran | [16, 17] | False | non | 15 | 0.9088 |
| 9 | `Safran-2025-01499` | Safran | [405, 406] | False | non | 2 | 0.8922 |
| 10 | `Safran-2025-00604` | Safran | [175] | True | non | 17 | 0.8405 |

### 8. Chunk textuel non pertinent préféré par le reranker

Premier chunk sans tableau, hors des pages de référence, retenu dans le top 10 : rang RRF 18 ; rang après reranking 2 ; score du reranker 0.9464.

#### Chunk préféré : `Safran-2025-00741`

Société : Safran ; pages : [211] ; `has_table` : False ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
Depuis leur intégration (5  mois), ces activités ont généré un
chiffre d’affaires contributif de 601  millions d’euros et une
contribution au résultat opérationnel de 32 millions d’euros.
Grâce à cette acquisition, Safran devient un leader mondial des
systèmes d’actionnement et de commandes de vol, se positionnant
de manière optimale pour les programmes aéronautiques de
prochaine génération.
Si ces activités avaient été intégrées au 1er  janvier 2025, leur
contribution au chiffre d’affaires 2025 du Groupe aurait été de
1 388 millions d’euros et leur contribution au résultat opérationnel
2025 de 73 millions d’euros.
Cette activité emploie environ 4 000 personnes réparties sur huit
sites principaux en Europe (Royaume-Uni, Italie et France) et en
Asie, et exerce des activités en Pologne, aux États-Unis et en Inde.
La majorité de ces activités détenues à 100 %, sont consolidées
à compter de la date d’acquisition dans les comptes du Groupe
au sein de l’UGT Safran Electronics & Defense.
Les travaux d’évaluation à la juste valeur des actifs identifiables
et passifs assumés sont en cours de réalisation avec notre
expert. De ce fait, un écart d’acquisition provisoire de
1 029 millions d’euros a été comptabilisé au 31 décembre 2025.
Ces travaux seront finalisés sur le premier semestre 2026, dans
le délai de 12 mois prévu par la norme.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
209
````

Contexte enrichi exact (`data/contexts.jsonl`, champ `context`) :

````text
États financiers, comptes consolidés du Groupe : Commentaire comptable de l'acquisition des activités d'actionnement et de commandes de vol de Collins Aerospace, portant sur leur contribution aux comptes consolidés, leur intégration et l'écart d'acquisition provisoire.
````

Longueurs :

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 336
- Chunk, texte complet sans tokens spéciaux : 336 (multilingual-e5-small) ; 336 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 61 (multilingual-e5-small) ; 61 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 397 (multilingual-e5-small) ; 397 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 372 (limite 512)

---

## Exemple 7 : En-têtes complexes

### 1. Identification

- Société : BNP Paribas
- Page(s) du chunk : [169, 170] (page de départ : 169)
- Identifiant du chunk : `BNP_Paribas-2025-00698`
- Rapport extrait : `data/extracted/bnpparibas_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 169, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `BNP_Paribas-2025-00698`, `BNP_Paribas-2025-00699`

````text
|En millions d’euros Exercice 2025|Exercice 2024|Variation|
|---|---|---|
|Marge d’intérêts<br>21 203|19 524|+ 8,6 %|
|Produits nets de commissions<br>11 705|10 701|+ 9,4 %|
|Gains nets sur instruments financiers évalués en valeur de marché par résultat<br>11 283|11 569|- 2,5 %|
|Gains nets sur instruments financiers à la valeur de marché par capitaux propres<br>261|209|+ 24,9 %|
|Gains nets résultant de la décomptabilisation d’actifs financiers au coût amorti<br>31|55|- 43,6 %|
|Produit net des activités d’assurance<br>2 383|2 396|- 0,5 %|
|Produits et charges des autres activités<br>4 357|4 377|- 0,5 %|
|**PRODUIT NET BANCAIRE**<br>**51** **223**|**48** **831**|**+ 4,9 %**|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
combinaison d’activités du Groupe et en particulier les proportions
relatives de capital alloué aux activités génératrices d’intérêts par
opposition aux activités génératrices de commissions.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
167
|En millions d’euros Exercice 2025|Exercice 2024|Variation|
|---|---|---|
|Marge d’intérêts<br>21 203|19 524|+ 8,6 %|
|Produits nets de commissions<br>11 705|10 701|+ 9,4 %|
|Gains nets sur instruments financiers évalués en valeur de marché par résultat<br>11 283|11 569|- 2,5 %|
|Gains nets sur instruments financiers à la valeur de marché par capitaux propres<br>261|209|+ 24,9 %|
|Gains nets résultant de la décomptabilisation d’actifs financiers au coût amorti<br>31|55|- 43,6 %|
|Produit net des activités d’assurance<br>2 383|2 396|- 0,5 %|
|Produits et charges des autres activités<br>4 357|4 377|- 0,5 %|
|**PRODUIT NET BANCAIRE**<br>**51** **223**|**48** **831**|**+ 4,9 %**|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Compte de résultat
Les plus‑values et moins‑values résultant des flux d’achats et de
ventes et les réévaluations d’instruments financiers, monétaires ou
````

### 4. Contexte enrichi exact

````text
Chapitre « Activités et éléments de l’année 2025 » : Compte de résultat : tableau comparatif de la décomposition du produit net bancaire entre marge d'intérêts, commissions, gains nets sur instruments financiers et produits des activités d'assurance et des autres activités.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 0 avant, 1 après.

#### Chunk suivant du même tableau (n_tokens 395) : `BNP_Paribas-2025-00699`

Société : BNP Paribas ; pages : [169, 170] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|En millions d’euros Exercice 2025|Exercice 2024|Variation|
|---|---|---|
|Marge d’intérêts<br>21 203|19 524|+ 8,6 %|
|Produits nets de commissions<br>11 705|10 701|+ 9,4 %|
|Gains nets sur instruments financiers évalués en valeur de marché par résultat<br>11 283|11 569|- 2,5 %|
|Gains nets sur instruments financiers à la valeur de marché par capitaux propres<br>261|209|+ 24,9 %|
|Gains nets résultant de la décomptabilisation d’actifs financiers au coût amorti<br>31|55|- 43,6 %|
|Produit net des activités d’assurance<br>2 383|2 396|- 0,5 %|
|Produits et charges des autres activités<br>4 357|4 377|- 0,5 %|
|**PRODUIT NET BANCAIRE**<br>**51** **223**|**48** **831**|**+ 4,9 %**|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Compte de résultat
Les plus‑values et moins‑values résultant des flux d’achats et de
ventes et les réévaluations d’instruments financiers, monétaires ou
dérivés, doivent être évaluées dans leur ensemble afin de refléter
correctement le résultat des activités de marché.
Les gains nets sur les instruments financiers évalués en valeur de
marché par résultat ont diminué de - 2,5 % passant de 11 569
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 399
- Chunk, texte complet sans tokens spéciaux : 399 (multilingual-e5-small) ; 399 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 63 (multilingual-e5-small) ; 63 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 462 (multilingual-e5-small) ; 462 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 421 (limite 512)

### 7. Question associée et classement

- Question `bnp-07` (non classées) : Quel est le produit net des activités d'assurance de BNP Paribas en 2025 ?
- Société de la question : BNP Paribas ; société détectée dans la question (filtre) : ['BNP Paribas']
- Pages de référence (faits requis) : [170]
- Valeurs requises présentes dans le texte du chunk : ['2383']
- Ce chunk : rang RRF 1 ; rang après reranking 2 ; score du reranker 0.9990

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `BNP_Paribas-2025-00703` | BNP Paribas | [170] | False | oui | 5 | 0.9993 |
| 2 | `BNP_Paribas-2025-00698` | BNP Paribas | [169, 170] | True | oui | 1 | 0.9990 |
| 3 | `BNP_Paribas-2025-00684` | BNP Paribas | [165, 166] | False | non | 16 | 0.9967 |
| 4 | `BNP_Paribas-2025-00673` | BNP Paribas | [162, 163] | True | non | 6 | 0.9963 |
| 5 | `BNP_Paribas-2025-00639` | BNP Paribas | [154, 155] | True | non | 9 | 0.9928 |
| 6 | `BNP_Paribas-2025-01168` | BNP Paribas | [279, 280] | True | non | 10 | 0.9918 |
| 7 | `BNP_Paribas-2025-01199` | BNP Paribas | [286] | True | non | 7 | 0.9915 |
| 8 | `BNP_Paribas-2025-01198` | BNP Paribas | [285, 286] | True | non | 15 | 0.9903 |
| 9 | `BNP_Paribas-2025-01351` | BNP Paribas | [316, 317] | True | non | 2 | 0.9891 |
| 10 | `BNP_Paribas-2025-00802` | BNP Paribas | [197] | True | non | 18 | 0.9872 |

---

## Exemple 8 : En-têtes complexes ; grand tableau réparti sur plusieurs chunks

### 1. Identification

- Société : Safran
- Page(s) du chunk : [385] (page de départ : 385)
- Identifiant du chunk : `Safran-2025-01407`
- Rapport extrait : `data/extracted/safran_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 385, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Safran-2025-01405`, `Safran-2025-01406`, `Safran-2025-01407`, `Safran-2025-01408`, `Safran-2025-01409`

````text
|Col1|Col2|Rétrospective|Col4|Col5|Col6|Étapes|et années|cibles|
|---|---|---|---|---|---|---|---|---|
||**2018**|||**Variation**|**Variation**||||
||**(référence)**|**2024**|**2025**|**2025/2018**|**2025/2024**|**2025**|**2030**|**2035**|
|**2-1.** Émissions indirectes liées|||||||||
|à la consommation d’électricité<br>– _market-based_ _(tCO2eq)_|350 149|130 831|116 143|- 66,8 %|- 11,2 %||||
|**2-2.** Émissions indirectes liées|||||||||
|à la consommation de vapeur,<br>chaleur ou froid –_market-_<br>_based_ _(tCO2eq)_|8 738|4 101|2 802|- 67,9 %|- 31,7 %||||
|**Émissions brutes du scope 2**<br>**– ****_market-based(3)_ **_(tCO2eq)_|**358 887**|**134 932**|**118 944**|**- 66,9 %**|**- 11,8 %**||||
|**ÉMISSIONS DES SCOPES 1 ET**|**   2**||||||||
|Émissions brutes des scopes 1<br>et 2 –_location-based (tCO2eq)_|602 976|460 336|451 017|- 25,2 %|- 2 %||||
|Émissions brutes des scopes 1<br>et 2 –_market-based (tCO2eq)_|578 677|310 643|290 725|- 49,8 %|- 6,4 %|376 140|287 024||
|**ÉMISSIONS SIGNIFICATIVES**|**  DU SCOPE 3**||||||||
|**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**||||
|**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %||||
|**3.** Activités associées|||||||||
|à l’énergie et aux combustibles|||||||||
|(non incluses dans les|||||||||
|scopes 1 ou 2)|118 591|118 073|121 515|2,5 %|2,9 %||||
|**4.** Fret en amont de l’activité_(4)_|264 700|231 000|225 500|- 14,8 %|- 2,4 %||||
|**5.** Déchets générés|||||||||
|par les opérations|21 000|21 488|18 582|- 11,51 %|- 13,5 %||||
|**6.** Déplacements<br>professionnels|68 450|39 370|42 233|- 38,3 %|7,3 %||34 225||
|**7.** Déplacements|||||||||
|domicile‑travail|118 600|104 810|114 375|- 3, 6 %|9,1 %||59 300||
|**11.** Utilisation des<br>produits vendus(5)|113 800 000|63 400 000|72 600 000|- 36,2 %|14,5 %||||
|**ÉMISSIONS TOTALES**|||||||||
|**Émissions totales –**<br>**_location‑based_**_ (tCO2eq)_|**119 955 317**|**68 013 077**|**77 670 222**|**- 35,3 %**|**14,2 %**||||
|**Émissions totales –**<br>**_market‑based_ **_(tCO2eq)_|**119 931 018**|**67 863 384**|**77 509 930**|**- 35,4 %**|**14,2 %**||||
|**ÉMISSIONS DU SCOPE 3 CATÉGORIE 11**|**ÉMISSIONS DU SCOPE 3 CATÉGORIE 11**||||||||
|**11.** Utilisation des produits<br>vendus(5) – valeur d'intensité<br>_(gCO2eq/siège.km)_|5,92|5,05|4,67|- 21,1 %|- 7,5 %|||3,4|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|**ÉMISSIONS DES SCOPES 1 ET**|**   2**||||||||
|Émissions brutes des scopes 1<br>et 2 –_location-based (tCO2eq)_|602 976|460 336|451 017|- 25,2 %|- 2 %||||
|Émissions brutes des scopes 1<br>et 2 –_market-based (tCO2eq)_|578 677|310 643|290 725|- 49,8 %|- 6,4 %|376 140|287 024||
|**ÉMISSIONS SIGNIFICATIVES**|**  DU SCOPE 3**||||||||
|**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**||||
|**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %||||
|**3.** Activités associées|||||||||
|à l’énergie et aux combustibles|||||||||
|(non incluses dans les|||||||||
|scopes 1 ou 2)|118 591|118 073|121 515|2,5 %|2,9 %||||
````

### 4. Contexte enrichi exact

````text
État de durabilité et plan de vigilance simplifié, Environnement : Extrait du tableau récapitulatif des émissions agrégées des scopes 1 et 2 et des émissions indirectes significatives du scope 3, notamment les achats de biens et services et les activités associées à l’énergie.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 2 avant, 2 après.

#### Chunk précédent du même tableau (n_tokens 370) : `Safran-2025-01405`

Société : Safran ; pages : [385] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
contractuellement de l’électricité groupée avec des instruments, ou des instruments non groupés seuls, tels que les garanties d’origine ou les certificats
d’énergie renouvelable.
(4)
Les émissions 2024 associées au Scope 3 achats de biens et services et au Scope 3 Fret en amont de l'activité ont été recalculées compte tenu de la mise à
jour des facteurs d’émissions proposés par l’ADEME en 2025 et couvrant également l’année 2024.
(5)
Les émissions liées à l’utilisation des produits vendus exprimées en valeur absolue (tCO2eq) ou en valeur d’intensité (gCO2eq/siège.km) prennent en compte
l’incorporation de carburants d’aviation durables (cf. § 5.1.2.1.6 Précisions méthodologiques concernant la mesure des émissions).
*
ND : Non disponible.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
383
|Col1|Col2|Rétrospective|Col4|Col5|Col6|Étapes|et années|cibles|
|---|---|---|---|---|---|---|---|---|
||**2018**|||**Variation**|**Variation**||||
||**(référence)**|**2024**|**2025**|**2025/2018**|**2025/2024**|**2025**|**2030**|**2035**|
|**2-1.** Émissions indirectes liées|||||||||
````

#### Chunk précédent du même tableau (n_tokens 352) : `Safran-2025-01406`

Société : Safran ; pages : [385] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||**(référence)**|**2024**|**2025**|**2025/2018**|**2025/2024**|**2025**|**2030**|**2035**|
|**2-1.** Émissions indirectes liées|||||||||
|à la consommation d’électricité<br>– _market-based_ _(tCO2eq)_|350 149|130 831|116 143|- 66,8 %|- 11,2 %||||
|**2-2.** Émissions indirectes liées|||||||||
|à la consommation de vapeur,<br>chaleur ou froid –_market-_<br>_based_ _(tCO2eq)_|8 738|4 101|2 802|- 67,9 %|- 31,7 %||||
|**Émissions brutes du scope 2**<br>**– ****_market-based(3)_ **_(tCO2eq)_|**358 887**|**134 932**|**118 944**|**- 66,9 %**|**- 11,8 %**||||
|**ÉMISSIONS DES SCOPES 1 ET**|**   2**||||||||
|Émissions brutes des scopes 1<br>et 2 –_location-based (tCO2eq)_|602 976|460 336|451 017|- 25,2 %|- 2 %||||
````

#### Chunk suivant du même tableau (n_tokens 388) : `Safran-2025-01408`

Société : Safran ; pages : [385] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|à l’énergie et aux combustibles|||||||||
|(non incluses dans les|||||||||
|scopes 1 ou 2)|118 591|118 073|121 515|2,5 %|2,9 %||||
|**4.** Fret en amont de l’activité_(4)_|264 700|231 000|225 500|- 14,8 %|- 2,4 %||||
|**5.** Déchets générés|||||||||
|par les opérations|21 000|21 488|18 582|- 11,51 %|- 13,5 %||||
|**6.** Déplacements<br>professionnels|68 450|39 370|42 233|- 38,3 %|7,3 %||34 225||
|**7.** Déplacements|||||||||
|domicile‑travail|118 600|104 810|114 375|- 3, 6 %|9,1 %||59 300||
|**11.** Utilisation des<br>produits vendus(5)|113 800 000|63 400 000|72 600 000|- 36,2 %|14,5 %||||
|**ÉMISSIONS TOTALES**|||||||||
|**Émissions totales –**<br>**_location‑based_**_ (tCO2eq)_|**119 955 317**|**68 013 077**|**77 670 222**|**- 35,3 %**|**14,2 %**||||
````

#### Chunk suivant du même tableau (n_tokens 399) : `Safran-2025-01409`

Société : Safran ; pages : [385, 386] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Émissions totales –**<br>**_location‑based_**_ (tCO2eq)_|**119 955 317**|**68 013 077**|**77 670 222**|**- 35,3 %**|**14,2 %**||||
|**Émissions totales –**<br>**_market‑based_ **_(tCO2eq)_|**119 931 018**|**67 863 384**|**77 509 930**|**- 35,4 %**|**14,2 %**||||
|**ÉMISSIONS DU SCOPE 3 CATÉGORIE 11**|**ÉMISSIONS DU SCOPE 3 CATÉGORIE 11**||||||||
|**11.** Utilisation des produits<br>vendus(5) – valeur d'intensité<br>_(gCO2eq/siège.km)_|5,92|5,05|4,67|- 21,1 %|- 7,5 %|||3,4|
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Environnement
À noter :
◼Concernant les émissions du scope 3 Fret en amont de l'activité :
◼Les émissions des scopes  1 et  2 des entités non consolidées
[ESRS 1 §84 §95] ESRS 2 §13]
financièrement par le Groupe mais sous contrôle opérationnel
présentes dans le périmètre de reporting sont intégrées dans le
tableau ci-dessus et non publiées séparément car elles sont
considérées comme non significatives (environ 4 % des émissions
totales liées aux scopes 1 et 2 market-based en 2025).
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 373
- Chunk, texte complet sans tokens spéciaux : 373 (multilingual-e5-small) ; 373 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 72 (multilingual-e5-small) ; 72 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 445 (multilingual-e5-small) ; 445 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 403 (limite 512)

### 7. Question associée et classement

- Question `u-saf-10` (tableau) : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Société de la question : Safran ; société détectée dans la question (filtre) : aucune
- Pages de référence (faits requis) : [385]
- Valeurs requises présentes dans le texte du chunk : ['119352341', '67552741', '77219205', '35.3', '14.3']
- Ce chunk : rang RRF 7 ; rang après reranking 8 ; score du reranker 0.9296

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Safran-2025-01411` | Safran | [386] | False | non | 2 | 0.9908 |
| 2 | `Safran-2025-01412` | Safran | [386] | False | non | 4 | 0.9901 |
| 3 | `Safran-2025-01410` | Safran | [386] | False | non | 9 | 0.9850 |
| 4 | `BNP_Paribas-2025-03213` | BNP Paribas | [752] | False | non | 8 | 0.9729 |
| 5 | `Schneider_Electric-2025-01533` | Schneider Electric | [346] | True | non | 11 | 0.9552 |
| 6 | `Safran-2025-01414` | Safran | [386, 387] | True | non | 12 | 0.9437 |
| 7 | `Safran-2025-01405` | Safran | [385] | True | oui | 6 | 0.9379 |
| 8 | `Safran-2025-01407` | Safran | [385] | True | oui | 7 | 0.9296 |
| 9 | `TotalEnergies-2025-00122` | TotalEnergies | [33, 34] | False | non | 14 | 0.9191 |
| 10 | `LVMH-2025-00250` | LVMH | [72, 73] | True | non | 5 | 0.8607 |

---

## Exemple 9 : Tableau multipage

### 1. Identification

- Société : Schneider Electric
- Page(s) du chunk : [119, 120] (page de départ : 119)
- Identifiant du chunk : `Schneider_Electric-2025-00381`
- Rapport extrait : `data/extracted/schneider_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 119, tableau d'indice 1 (`tables[1]`) ; chunks qui en contiennent des lignes : `Schneider_Electric-2025-00374`, `Schneider_Electric-2025-00375`, `Schneider_Electric-2025-00377`, `Schneider_Electric-2025-00378`, `Schneider_Electric-2025-00379`, `Schneider_Electric-2025-00380`, `Schneider_Electric-2025-00381`

````text
|Social|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Enjeu de durabilité**|**Type d’IRO**|**Localisation**|**Localisation**|**Description**|
|**Conditions de travail**|**Impact négatif**<br>**(Potentiel)**|**SE**||**Affectation de la santé mentale et physique des collaborateurs.**<br>En l’absence d’une stratégie exhaustive de ressources humaines, de mauvaises<br>conditions de travail peuvent apparaître sur tous les lieux de travail et entraîner des<br>risques psychosociaux, une augmentation de l’absentéisme et des accidents du travail.|
||**Impact négatif**<br>**(Potentiel)**|**SE**||**Heures de travail excessives et mauvais équilibre entre vie professionnelle et vie**<br>**privée.**<br>Des politiques appropriées sont essentielles pour prévenir la dégradation des<br>conditions de travail et protéger le bien-être des employés.|
||**Impact positif**<br>**(Potentiel)**|**SE**||**Contribution à la santé physique et mentale des employés.**<br>La stratégie de Schneider Electric en matière de capital humain promeut le bien-être au<br>travail.|
|**Santé et sécurité**|**Impact négatif**<br>**(Réel)**|**SE**||**Dommages corporels subis par des employés de Schneider Electric.**<br>Dans l’industrie, les risques les plus importants sont rattachés aux 10 principaux<br>dangers : chutes, chariots de manutention motorisés, machines, conduite, dangers<br>électriques, incendies et explosions, opérations de levage, espaces confinés,<br>substances dangereuses et catastrophes naturelles.|
||**Impact négatif**<br>**(Potentiel)**|**SE**||**Exposition des salariés à des agents chimiques, biologiques et physiques**<br>**entraînant des effets néfastes sur la santé.**|
|**Égalité de traitement**<br>**et égalité des**<br>**chances pour tous**|**Impact positif**<br>**(Potentiel)**|**SE**||**Amélioration du bien-être et du sentiment d’appartenance des collaborateurs.**<br>La stratégie du Groupe consiste à promouvoir un lieu de travail favorable à la diversité<br>et à l'inclusion afin de créer un sentiment d’appartenance, pour que chacun se sente<br>inclus, respecté et traité avec attention.|
|**Formation et**<br>**développement des**<br>**compétences**|**Impact positif**<br>**(Potentiel)**|**SE**||**Amélioration de l’employabilité des collaborateurs.**<br>Résultat de la stratégie de capital humain du Groupe qui vise un développement<br>continu des compétences des collaborateurs.|
|**Conditions de travail**<br>**(dans la chaîne de**<br>**valeur)**|**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Risque d’atteinte à la santé mentale et physique des travailleurs de la chaîne de**<br>**valeur.**<br>Selon le rapport « Appel en faveur d’environnements de travail plus sûrs et plus sains »<br>de l’Organisation internationale du travail, l’exposition à de longues journées de travail<br>est le principal facteur de risque entraînant la mort.|
||**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Affectation de la santé mentale des travailleurs de la chaîne de valeur.**<br>En l’absence d’une action appropriée de la direction, des conditions de travail<br>médiocres, conjuguées à un environnement économique incertain, peuvent affecter<br>significativement la santé mentale des travailleurs de la chaîne de valeur.|
||**Impact positif**<br>**(Potentiel)**|**AM**|**AV**|**Contribution au bien-être des travailleurs de la chaîne de valeur en promouvant**<br>**des conditions de travail responsables et éthiques.**|
````

Page 120, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Schneider_Electric-2025-00381`, `Schneider_Electric-2025-00382`, `Schneider_Electric-2025-00383`, `Schneider_Electric-2025-00384`, `Schneider_Electric-2025-00385`, `Schneider_Electric-2025-00386`

````text
|Social (suite)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Enjeu de durabilité**|**Type d’IRO**|**Localisation**|**Localisation**|**Description**|
|**Santé et sécurité**<br>**(dans la chaîne de**<br>**valeur)**|**Impact négatif**<br>**(Réel)**|**AV**||**Dommages corporels subis par des travailleurs de la chaîne de valeur.**<br>Les risques de santé dans la chaîne de valeur sont principalement liés à la santé et à<br>la sécurité au travail (notamment : chutes, chariots de manutention motorisés,<br>machines, conduite, dangers électriques, incendies et explosions, opérations de<br>levage, espaces confinés, substances dangereuses et catastrophes naturelles).|
||**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Exposition des travailleurs de la chaîne de valeur à des agents chimiques,**<br>**biologiques et physiques entraînant des effets néfastes sur la santé.**|
|**Travail forcé (dans la**<br>**chaîne de valeur)**|**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Risque de violation des droits humains fondamentaux et d’atteinte à l’intégrité**<br>**physique ou psychologique des travailleurs de la chaîne de valeur.**<br>En l’absence d’une vigilance suffisante, les travailleurs de la chaîne de valeur de<br>Schneider Electric pourraient être exposés à un risque de travail forcé, entraînant des<br>atteintes physiques, des risques psychosociaux et des violations des droits humains.|
|**Droits des**<br>**communautés**<br>**affectées**|**Impact négatif**<br>**(Potentiel)**|**EX**||**Atteinte aux droits économiques, sociaux et culturels des communautés locales.**<br>Les activités de Schneider Electric dans la chaîne de valeur pourraient être exposées<br>au risque d'être impliquées dans l'atteinte aux droits des communautés, comme le<br>logement convenable, l’alimentation suffisante, l’eau et l’assainissement, les impacts<br>liés aux droits fonciers et à la sécurité.|
||**Impact négatif**<br>**(Potentiel)**|**EX**||**Violation des droits des communautés autochtones.**<br>Les activités de Schneider Electric dans la chaîne de valeur pourraient être exposées<br>au risque d'être impliquées dans l’atteinte à certains droits propres aux peuples<br>autochtones, tels que le consentement préalable, donné librement et en connaissance<br>de cause, l’auto-détermination et les droits culturels.|
|**Sécurité des**<br>**consommateurs et/ou**<br>**des utilisateurs**<br>**finaux**|**Impact négatif**<br>**(Réel)**|**AV**||**Déclenchement de dommages physiques ou matériels.**<br>Les risques liés à l’utilisation des produits du Groupe et les défaillances dans leur mise<br>en œuvre peuvent entraîner des dommages corporels ou matériels et compromettre la<br>sécurité des consommateurs/utilisateurs finaux.|
|**Confidentialité**<br>**des données**|**Impact négatif**<br>**(Réel)**|**AV**||**Risque de fuites d’informations privées et sensibles.**<br>En cas de violation de données ayant un impact sur les produits connectés du<br>Groupe, la protection des données relatives aux clients pourrait être compromise.|
||**Risque financier**|**EX**|**AV**|**Risques juridiques potentiels.**<br>Amendes liées à une non-conformité réglementaire, contentieux et/ou poursuites<br>judiciaires (p. ex. législations sur la protection de la vie privée, RGPD)|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|**Conditions de travail**<br>**(dans la chaîne de**<br>**valeur)**|**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Risque d’atteinte à la santé mentale et physique des travailleurs de la chaîne de**<br>**valeur.**<br>Selon le rapport « Appel en faveur d’environnements de travail plus sûrs et plus sains »<br>de l’Organisation internationale du travail, l’exposition à de longues journées de travail<br>est le principal facteur de risque entraînant la mort.|
||**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Affectation de la santé mentale des travailleurs de la chaîne de valeur.**<br>En l’absence d’une action appropriée de la direction, des conditions de travail<br>médiocres, conjuguées à un environnement économique incertain, peuvent affecter<br>significativement la santé mentale des travailleurs de la chaîne de valeur.|
||**Impact positif**<br>**(Potentiel)**|**AM**|**AV**|**Contribution au bien-être des travailleurs de la chaîne de valeur en promouvant**<br>**des conditions de travail responsables et éthiques.**|
Chapitre 2 – Développement durable
2.2 États de durabilité
AM
Amont
AV
Aval
SE
Opérations de Schneider
EX
Principales parties prenantes
120
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Social (suite)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
````

### 4. Contexte enrichi exact

````text
Chapitre 2 – Développement durable. États de durabilité, résultats de double matérialité : tableau des impacts sociaux potentiels liés aux conditions de travail, à la santé mentale et physique et au bien-être des travailleurs de la chaîne de valeur.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 6 avant, 5 après.

#### Chunk précédent du même tableau (n_tokens 380) : `Schneider_Electric-2025-00374`

Société : Schneider Electric ; pages : [118, 119] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Substances**<br>**préoccupantes et**<br>**extrêmement**<br>**préoccupantes**|**Impact négatif**<br>**(Réel)**|**AM**|**SE**|**AV**|**Menace pour la santé humaine et/ou l’environnement en utilisant des substances**<br>**dangereuses.**<br>Comme pour la plupart des entreprises industrielles, le portefeuille de produits de<br>Schneider Electric est concerné par des substances extrêmement préoccupantes et<br>par des substances préoccupantes, avec notamment la présence de plomb dans<br>certains alliages métalliques, les retardateurs de ﬂamme bromés dans les<br>polychlorobiphényles (PCB), le cobalt dans les traitements de surface, ou les<br>substances polyﬂuoroalkylées et perﬂuoroalkylées (PFAS) dans différents composants.|
É T A T S D E D U R A B I L I T É
E S R S 2
AM
Amont
AV
Aval
SE
Opérations de Schneider
EX
Principales parties prenantes
I R
I R
C H 1
CH2 – DÉVELOPPEMENT
DUR ABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
119
se.com
Schneider Electric
|Environnement (suite)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Enjeu de durabilité**|**Type d’IRO**|**Localisation**|**Localisation**|**Description**|
````

#### Chunk précédent du même tableau (n_tokens 356) : `Schneider_Electric-2025-00375`

Société : Schneider Electric ; pages : [119] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Environnement (suite)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Enjeu de durabilité**|**Type d’IRO**|**Localisation**|**Localisation**|**Description**|
|**Ressources**<br>**entrantes, y compris**<br>**l’utilisation des**|**Impact négatif**<br>**(Réel)**|**AM**|**SE**|**Contribution à la raréfaction des ressources par l’utilisation de matériaux**<br>**critiques.**<br>Schneider Electric dépend de certains minerais/métaux critiques pour la composition|
|**ressources**||||de ses produits ou pour ses procédés de fabrication, tels que les 3TG, le cuivre, le<br>cobalt, le coltan, le mica, le lithium, le cérium et l’erbium.|
||**Impact positif**<br>**(Réel)**|**AM**||**Incitation envers les fournisseurs à fournir des matières premières durables.**<br>L’objectif est d’augmenter la proportion de matières premières durables dans les<br>produits Schneider Electric (thermoplastiques, acier et aluminium) dans le cadre de la<br>stratégie visant à relever les défis en matière de changement climatique, d’épuisement<br>des ressources et de pollution.|
````

#### Chunk précédent du même tableau (n_tokens 351) : `Schneider_Electric-2025-00377`

Société : Schneider Electric ; pages : [119] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||**Risque financier**|**AM**||**Perturbations de l’activité et augmentation des coûts causées par la raréfaction**<br>**des ressources.**<br>L’accélération de l’électrification dans le monde crée une concurrence croissante pour<br>l’accès à certains matériaux essentiels, ce qui peut entraîner une hausse des coûts<br>d’approvisionnement et un manque de résilience chez les fournisseurs.|
|**Ressources sortantes**<br>**liées aux produits**<br>**et services**|**Impact négatif**<br>**(Réel)**|**AV**|**SE**|**Génération d’un ﬂux de matériaux sortants significatif.**<br>La production de Schneider Electric englobe différentes catégories de produits et<br>d’emballages qui contiennent des matériaux tels que des composants électroniques,<br>des plastiques, des semi-conducteurs, des transformateurs et des batteries. Ces<br>produits et emballages ont un impact sur l’environnement, il est donc nécessaire<br>d’améliorer la durabilité, le recyclage et la circularité des produits.|
|Social|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Enjeu de durabilité**|**Type d’IRO**|**Localisation**|**Localisation**|**Description**|
````

#### Chunk précédent du même tableau (n_tokens 326) : `Schneider_Electric-2025-00378`

Société : Schneider Electric ; pages : [119] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Social|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Enjeu de durabilité**|**Type d’IRO**|**Localisation**|**Localisation**|**Description**|
|**Conditions de travail**|**Impact négatif**<br>**(Potentiel)**|**SE**||**Affectation de la santé mentale et physique des collaborateurs.**<br>En l’absence d’une stratégie exhaustive de ressources humaines, de mauvaises<br>conditions de travail peuvent apparaître sur tous les lieux de travail et entraîner des<br>risques psychosociaux, une augmentation de l’absentéisme et des accidents du travail.|
||**Impact négatif**<br>**(Potentiel)**|**SE**||**Heures de travail excessives et mauvais équilibre entre vie professionnelle et vie**<br>**privée.**<br>Des politiques appropriées sont essentielles pour prévenir la dégradation des<br>conditions de travail et protéger le bien-être des employés.|
||**Impact positif**<br>**(Potentiel)**|**SE**||**Contribution à la santé physique et mentale des employés.**<br>La stratégie de Schneider Electric en matière de capital humain promeut le bien-être au<br>travail.|
````

#### Chunk précédent du même tableau (n_tokens 393) : `Schneider_Electric-2025-00379`

Société : Schneider Electric ; pages : [119] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||**Impact positif**<br>**(Potentiel)**|**SE**||**Contribution à la santé physique et mentale des employés.**<br>La stratégie de Schneider Electric en matière de capital humain promeut le bien-être au<br>travail.|
|**Santé et sécurité**|**Impact négatif**<br>**(Réel)**|**SE**||**Dommages corporels subis par des employés de Schneider Electric.**<br>Dans l’industrie, les risques les plus importants sont rattachés aux 10 principaux<br>dangers : chutes, chariots de manutention motorisés, machines, conduite, dangers<br>électriques, incendies et explosions, opérations de levage, espaces confinés,<br>substances dangereuses et catastrophes naturelles.|
||**Impact négatif**<br>**(Potentiel)**|**SE**||**Exposition des salariés à des agents chimiques, biologiques et physiques**<br>**entraînant des effets néfastes sur la santé.**|
|**Égalité de traitement**<br>**et égalité des**<br>**chances pour tous**|**Impact positif**<br>**(Potentiel)**|**SE**||**Amélioration du bien-être et du sentiment d’appartenance des collaborateurs.**<br>La stratégie du Groupe consiste à promouvoir un lieu de travail favorable à la diversité<br>et à l'inclusion afin de créer un sentiment d’appartenance, pour que chacun se sente<br>inclus, respecté et traité avec attention.|
````

#### Chunk précédent du même tableau (n_tokens 375) : `Schneider_Electric-2025-00380`

Société : Schneider Electric ; pages : [119] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Égalité de traitement**<br>**et égalité des**<br>**chances pour tous**|**Impact positif**<br>**(Potentiel)**|**SE**||**Amélioration du bien-être et du sentiment d’appartenance des collaborateurs.**<br>La stratégie du Groupe consiste à promouvoir un lieu de travail favorable à la diversité<br>et à l'inclusion afin de créer un sentiment d’appartenance, pour que chacun se sente<br>inclus, respecté et traité avec attention.|
|**Formation et**<br>**développement des**<br>**compétences**|**Impact positif**<br>**(Potentiel)**|**SE**||**Amélioration de l’employabilité des collaborateurs.**<br>Résultat de la stratégie de capital humain du Groupe qui vise un développement<br>continu des compétences des collaborateurs.|
|**Conditions de travail**<br>**(dans la chaîne de**<br>**valeur)**|**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Risque d’atteinte à la santé mentale et physique des travailleurs de la chaîne de**<br>**valeur.**<br>Selon le rapport « Appel en faveur d’environnements de travail plus sûrs et plus sains »<br>de l’Organisation internationale du travail, l’exposition à de longues journées de travail<br>est le principal facteur de risque entraînant la mort.|
````

#### Chunk suivant du même tableau (n_tokens 320) : `Schneider_Electric-2025-00382`

Société : Schneider Electric ; pages : [120] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
Opérations de Schneider
EX
Principales parties prenantes
120
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Social (suite)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Enjeu de durabilité**|**Type d’IRO**|**Localisation**|**Localisation**|**Description**|
|**Santé et sécurité**<br>**(dans la chaîne de**<br>**valeur)**|**Impact négatif**<br>**(Réel)**|**AV**||**Dommages corporels subis par des travailleurs de la chaîne de valeur.**<br>Les risques de santé dans la chaîne de valeur sont principalement liés à la santé et à<br>la sécurité au travail (notamment : chutes, chariots de manutention motorisés,<br>machines, conduite, dangers électriques, incendies et explosions, opérations de<br>levage, espaces confinés, substances dangereuses et catastrophes naturelles).|
||**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Exposition des travailleurs de la chaîne de valeur à des agents chimiques,**<br>**biologiques et physiques entraînant des effets néfastes sur la santé.**|
````

#### Chunk suivant du même tableau (n_tokens 381) : `Schneider_Electric-2025-00383`

Société : Schneider Electric ; pages : [120] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Exposition des travailleurs de la chaîne de valeur à des agents chimiques,**<br>**biologiques et physiques entraînant des effets néfastes sur la santé.**|
|**Travail forcé (dans la**<br>**chaîne de valeur)**|**Impact négatif**<br>**(Potentiel)**|**AM**|**AV**|**Risque de violation des droits humains fondamentaux et d’atteinte à l’intégrité**<br>**physique ou psychologique des travailleurs de la chaîne de valeur.**<br>En l’absence d’une vigilance suffisante, les travailleurs de la chaîne de valeur de<br>Schneider Electric pourraient être exposés à un risque de travail forcé, entraînant des<br>atteintes physiques, des risques psychosociaux et des violations des droits humains.|
|**Droits des**<br>**communautés**<br>**affectées**|**Impact négatif**<br>**(Potentiel)**|**EX**||**Atteinte aux droits économiques, sociaux et culturels des communautés locales.**<br>Les activités de Schneider Electric dans la chaîne de valeur pourraient être exposées<br>au risque d'être impliquées dans l'atteinte aux droits des communautés, comme le<br>logement convenable, l’alimentation suffisante, l’eau et l’assainissement, les impacts<br>liés aux droits fonciers et à la sécurité.|
````

#### Chunk suivant du même tableau (n_tokens 272) : `Schneider_Electric-2025-00384`

Société : Schneider Electric ; pages : [120] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Droits des**<br>**communautés**<br>**affectées**|**Impact négatif**<br>**(Potentiel)**|**EX**||**Atteinte aux droits économiques, sociaux et culturels des communautés locales.**<br>Les activités de Schneider Electric dans la chaîne de valeur pourraient être exposées<br>au risque d'être impliquées dans l'atteinte aux droits des communautés, comme le<br>logement convenable, l’alimentation suffisante, l’eau et l’assainissement, les impacts<br>liés aux droits fonciers et à la sécurité.|
||**Impact négatif**<br>**(Potentiel)**|**EX**||**Violation des droits des communautés autochtones.**<br>Les activités de Schneider Electric dans la chaîne de valeur pourraient être exposées<br>au risque d'être impliquées dans l’atteinte à certains droits propres aux peuples<br>autochtones, tels que le consentement préalable, donné librement et en connaissance<br>de cause, l’auto-détermination et les droits culturels.|
````

#### Chunk suivant du même tableau (n_tokens 348) : `Schneider_Electric-2025-00385`

Société : Schneider Electric ; pages : [120] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||**Impact négatif**<br>**(Potentiel)**|**EX**||**Violation des droits des communautés autochtones.**<br>Les activités de Schneider Electric dans la chaîne de valeur pourraient être exposées<br>au risque d'être impliquées dans l’atteinte à certains droits propres aux peuples<br>autochtones, tels que le consentement préalable, donné librement et en connaissance<br>de cause, l’auto-détermination et les droits culturels.|
|**Sécurité des**<br>**consommateurs et/ou**<br>**des utilisateurs**<br>**finaux**|**Impact négatif**<br>**(Réel)**|**AV**||**Déclenchement de dommages physiques ou matériels.**<br>Les risques liés à l’utilisation des produits du Groupe et les défaillances dans leur mise<br>en œuvre peuvent entraîner des dommages corporels ou matériels et compromettre la<br>sécurité des consommateurs/utilisateurs finaux.|
|**Confidentialité**<br>**des données**|**Impact négatif**<br>**(Réel)**|**AV**||**Risque de fuites d’informations privées et sensibles.**<br>En cas de violation de données ayant un impact sur les produits connectés du<br>Groupe, la protection des données relatives aux clients pourrait être compromise.|
````

#### Chunk suivant du même tableau (n_tokens 386) : `Schneider_Electric-2025-00386`

Société : Schneider Electric ; pages : [120, 121] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|**Confidentialité**<br>**des données**|**Impact négatif**<br>**(Réel)**|**AV**||**Risque de fuites d’informations privées et sensibles.**<br>En cas de violation de données ayant un impact sur les produits connectés du<br>Groupe, la protection des données relatives aux clients pourrait être compromise.|
||**Risque financier**|**EX**|**AV**|**Risques juridiques potentiels.**<br>Amendes liées à une non-conformité réglementaire, contentieux et/ou poursuites<br>judiciaires (p. ex. législations sur la protection de la vie privée, RGPD)|
É T A T S D E D U R A B I L I T É
E S R S 2
AM
Amont
AV
Aval
SE
Opérations de Schneider
EX
Principales parties prenantes
I R
I R
C H 1
CH2 – DÉVELOPPEMENT
DUR ABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Même si, à ce jour, la plupart des risques significatifs et des potentiels impacts négatifs identifiés ne se sont pas concrétisés de manière
substantielle, le Groupe reconnaît que le développement durable est un domaine en évolution permanente et s’efforce d’améliorer et
d’adapter constamment sa stratégie pour conserver un modèle économique robuste. Pour ce faire, il évalue constamment sa résilience
en matière d’impacts et de risques en s’appuyant sur les différentes évaluations décrites précédemment dans cette section, telles que le
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 398
- Chunk, texte complet sans tokens spéciaux : 398 (multilingual-e5-small) ; 398 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 56 (multilingual-e5-small) ; 56 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 454 (multilingual-e5-small) ; 454 (bge-reranker-v2-m3 / BGE-M3)

### 7. Question associée et classement

Aucune question du jeu de développement n'a de fait requis sur ces pages : pas de rang disponible.

---

## Exemple 10 : Tableau multipage

### 1. Identification

- Société : BNP Paribas
- Page(s) du chunk : [184, 185] (page de départ : 184)
- Identifiant du chunk : `BNP_Paribas-2025-00754`
- Rapport extrait : `data/extracted/bnpparibas_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 184, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `BNP_Paribas-2025-00746`, `BNP_Paribas-2025-00747`, `BNP_Paribas-2025-00748`, `BNP_Paribas-2025-00749`, `BNP_Paribas-2025-00750`, `BNP_Paribas-2025-00751`, `BNP_Paribas-2025-00752`, `BNP_Paribas-2025-00753`, `BNP_Paribas-2025-00754`

````text
|Indicateurs Alternatifs de<br>Performance|Défni ition|Justification de l’utilisation|
|---|---|---|
|Agrégats du compte<br>de résultat de<br>l’Assurance (PNB, frais<br>de gestion, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|Agrégats du compte de résultat de l’Assurance (PNB, résultat brut<br>d’exploitation, résultat d’exploitation, résultat avant impôt) excluant la<br>volatilité générée par la comptabilisation à la juste valeur de certains actifs<br>sur le résultat financier en IFRS 9, transférée en « Autres activités ».<br>Les gains ou pertes réalisés en cas de cession ainsi que les éventuelles<br>dépréciations durables sont inclus dans le compte de résultat de l’assurance.|Présentation du résultat de l’assurance<br>reflétant la performance<br>opérationnelle et intrinsèque<br>(technique et financière)|
|résultat avant impôt)|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles||
|Agrégats du compte<br>de résultat des<br>« Autres activités »|Agrégats du compte de résultat des « Autres Activités incluant les<br>retraitements liés aux activités d’assurance de la volatilité (IFRS 9) et des<br>frais rattachables (distributeurs internes) » suite à l’application à partir du<br>01.01.23 de la norme IFRS 17 « contrats d’assurance » conjointement à<br>l’application de la norme IFRS 9 pour les activités d’assurance incluant :|Externalisation au sein des « Autres<br>activités » de l’impact des frais de<br>gestion dits « rattachables à l’activité<br>d’assurance » sur les contrats de<br>distribution internes afin de ne pas|
||le Retraitement en PNB des « Autres activités » de la volatilité sur le<br>résultat financier générée par la comptabilisation en juste valeur en IFRS 9 <br>de certains actifs de l’Assurance ;<br>■|perturber la continuité dans la lecture<br>de la performance financière des<br>différents métiers|
||les frais de gestion dits « rattachables à l’activité d’assurance », nets de la<br>marge interne, sont présentés comptablement en déduction du PNB et non<br>plus en frais de gestion Ces écritures comptables portent exclusivement sur<br>le métier Assurance et les entités du Groupe (hors métier Assurance)<br>distribuant des contrats d’assurance (dits distributeurs internes) et sont<br>sans effet sur le résultat brut d’exploitation. L’impact des écritures lié aux<br>contrats internes de distribution est porté par le segment « Autres<br>activités ».<br>■||
|Agrégats du compte<br>de résultat des Pôles<br>Opérationnels (PNB,<br>revenus d’intérêt, frais|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles<br>Somme des agrégats du compte de résultat de CPBS (avec les agrégats du<br>compte de résultat des banques commerciales, incluant 2/3 de la banque<br>privée en France, en Italie, en Belgique, au Luxembourg, en Allemagne, en<br>Pologne et en Turquie), IPS et CIB|Mesure représentative de la<br>performance opérationnelle du Groupe<br>BNP Paribas|
|de gestion, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|Agrégats du compte de résultat du Groupe BNP Paribas = Agrégats du compte<br>de résultat des Pôles Opérationnels + agrégats du compte de résultat<br>de Autres Activités||
|résultat avant impôt)|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.||
||Les revenus d’intérêt mentionnés dans les banques commerciales incluent la<br>marge d’intérêts (au sens de la note 2.a des états financiers) ainsi que dans<br>une moindre mesure d’autres revenus (au sein des notes 2.c, 2.d et 2.e des<br>états financiers) et excluent les commissions (au sens de la note 2.b des états<br>financiers). Les agrégats du compte de résultat des banques commerciales ou<br>métiers spécialisés distribuant des contrats d’assurance excluent l’impact de<br>l’application d’IFRS 17 sur la présentation comptable des frais de gestion dits<br>« rattachables à l’activité d’assurance » en déduction du PNB et non plus en<br>frais de gestion, impact porté par « Autres Activités ».||
````

Page 185, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `BNP_Paribas-2025-00754`, `BNP_Paribas-2025-00755`, `BNP_Paribas-2025-00756`, `BNP_Paribas-2025-00757`, `BNP_Paribas-2025-00758`, `BNP_Paribas-2025-00759`

````text
|Indicateurs Alternatifs de<br>Performance|Définition|Justification de l’utilisation|
|---|---|---|
|Agrégats du compte<br>de résultat d’une|Agrégat du compte de résultat d’une activité de banque commerciale,<br>incluant la totalité du compte de résultat de la banque privée|Mesure représentative de la<br>performance de l’activité d’une banque|
|activité de Banque<br>commerciale avec<br>100 % de la Banque<br>Privée|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.|commerciale, y compris la totalité<br>de la performance de la banque privée<br>(avant partage du compte de résultat<br>avec le métier Wealth Management),|
|Agrégats du compte|Agrégat du compte de résultat hors effet PEL/CEL|la banque privée étant sous<br>la responsabilité conjointe de la<br>banque commerciale (2/3 du compte<br>de résultat) et du métier Wealth<br>Management (1/3 du compte de<br>résultat)<br>Mesure représentative des agrégats de|
|de résultat hors effet<br>PEL/CEL (PNB, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.|la période retraités de la variation de<br>provision comptabilisant le risque<br>généré par les PEL et CEL sur<br>l’ensemble de leur durée|
|résultat avant impôt)<br>Coefficient|Rapport entre les coûts et les revenus|Mesure de l’efficacité opérationnelle|
|d’exploitation<br>Coût du risque/encours<br>de crédit à la clientèle|Rapport entre coût du risque (en M€) et encours de crédit à la clientèle<br>début de période|dans le secteur bancaire<br>Mesure du niveau de risque par métier<br>en pourcentage du volume des encours|
|début de période<br>(en points de base)|Le coût du risque n’intègre pas les « Autres charges nettes pour risque sur<br>instruments financiers ».||
|Évolution des frais de|Évolution des frais de gestion excluant les taxes et contributions soumises|Mesure représentative de l’évolution|
|gestion hors impact|à IFRIC 21|des frais de gestion excluant les taxes|
|IFRIC 21||et contributions soumises à IFRIC 21<br>comptabilisées dans leur quasi‑totalité<br>sur le 1  trimestre pour l’ensemble de<br>l’année, donnée afin d’éviter toute<br>er|
|||confusion par rapport aux autres|
|||trimestres|
|Rentabilité des fonds<br>propres (ROE)|Les détails du calcul du ROE sont fournis dans le tableau ci‑dessous « Calcul<br>de la Rentabilité des Fonds Propres »|Mesure de la rentabilité des capitaux<br>propres du Groupe BNP Paribas|
||Les gains et pertes latents ou différés sont inclus dans le dénominateur du|Un changement de méthodologie du|
||ratio Capitaux propres permanents.|ROE a été réalisé à compter du 4T25<br>pour s’aligner avec les pairs du|
|||secteur.|
|RONE|Rapport entre le résultat net avant impôt annualisé et les fonds propres<br>normatifs alloués moyens sur la période.|Mesure de performance opérationnelle<br>représentative de la rentabilité des|
||pour les métiers hors assurance, les fonds propres normatifs sont alloués<br>sur la base d’un multiple de 12 % des actifs pondérés ;<br>■|fonds propres alloués aux métiers ou<br>aux pôles opérationnels tenant compte|
||pour les compagnies d’assurance consolidées du groupe, les fonds propres<br>normatifs sont alloués sur la base d’un besoin de Fonds propres prudentiels<br>dérivé d’un multiple de 160 % de l’exigence de SCR (_Solvency Capital_<br>_Requirement_).<br>■|de leur exposition au risque<br>|
|Rentabilité des fonds<br>propres tangibles|Les détails du calcul du ROTE sont fournis dans le tableau ci‑dessous « Calcul<br>de la Rentabilité des Fonds Propres ».|Mesure de la rentabilité des capitaux<br>propres tangibles du Groupe|
|(ROTE)|Les gains et pertes latents ou différés sont inclus dans le dénominateur|BNP Paribas|
||du ratio Capitaux propres permanents.|Un changement de méthodologie du<br>ROTE a été réalisé à compter du 4T25<br>pour s’aligner avec les pairs du|
|||secteur.|
|Taux de couverture<br>des engagements<br>douteux|Rapport entre les dépréciations stage 3 et les encours dépréciés (stage 3),<br>bilan et hors‑bilan, nettés des garanties reçues, sur la clientèle<br>et les établissements de crédit, y compris les titres de dette au coût amorti et<br>les titres de dette en valeur de marché par capitaux propres (hors assurance)|Mesure du provisionnement des<br>créances douteuses|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
||Les revenus d’intérêt mentionnés dans les banques commerciales incluent la<br>marge d’intérêts (au sens de la note 2.a des états financiers) ainsi que dans<br>une moindre mesure d’autres revenus (au sein des notes 2.c, 2.d et 2.e des<br>états financiers) et excluent les commissions (au sens de la note 2.b des états<br>financiers). Les agrégats du compte de résultat des banques commerciales ou<br>métiers spécialisés distribuant des contrats d’assurance excluent l’impact de<br>l’application d’IFRS 17 sur la présentation comptable des frais de gestion dits<br>« rattachables à l’activité d’assurance » en déduction du PNB et non plus en<br>frais de gestion, impact porté par « Autres Activités ».||
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
183
|Indicateurs Alternatifs de<br>Performance|Définition|Justification de l’utilisation|
|---|---|---|
|Agrégats du compte<br>de résultat d’une|Agrégat du compte de résultat d’une activité de banque commerciale,<br>incluant la totalité du compte de résultat de la banque privée|Mesure représentative de la<br>performance de l’activité d’une banque|
````

### 4. Contexte enrichi exact

````text
Activités et éléments de l’année : Indicateurs alternatifs de performance : tableau de définitions comptables relatif aux revenus d’intérêt et aux agrégats des activités de banque commerciale incluant la Banque Privée.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 8 avant, 5 après.

#### Chunk précédent du même tableau (n_tokens 184) : `BNP_Paribas-2025-00746`

Société : BNP Paribas ; pages : [183, 184] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
Actifs liquides de marché ou éligibles en banques centrales (« counterbalancing capacity ») tenant compte des règles prudentielles, notamment américaines, diminués des
besoins intra‑journaliers des systèmes de paiement.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
181
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
3.9
Indicateurs alternatifs de performance –
Article 223‑1 du Règlement Général de l’AMF
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
182
|Indicateurs Alternatifs de<br>Performance|Défni ition|Justification de l’utilisation|
|---|---|---|
````

#### Chunk précédent du même tableau (n_tokens 332) : `BNP_Paribas-2025-00747`

Société : BNP Paribas ; pages : [184] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
Article 223‑1 du Règlement Général de l’AMF
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
182
|Indicateurs Alternatifs de<br>Performance|Défni ition|Justification de l’utilisation|
|---|---|---|
|Agrégats du compte<br>de résultat de<br>l’Assurance (PNB, frais<br>de gestion, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|Agrégats du compte de résultat de l’Assurance (PNB, résultat brut<br>d’exploitation, résultat d’exploitation, résultat avant impôt) excluant la<br>volatilité générée par la comptabilisation à la juste valeur de certains actifs<br>sur le résultat financier en IFRS 9, transférée en « Autres activités ».<br>Les gains ou pertes réalisés en cas de cession ainsi que les éventuelles<br>dépréciations durables sont inclus dans le compte de résultat de l’assurance.|Présentation du résultat de l’assurance<br>reflétant la performance<br>opérationnelle et intrinsèque<br>(technique et financière)|
|résultat avant impôt)|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles||
````

#### Chunk précédent du même tableau (n_tokens 262) : `BNP_Paribas-2025-00748`

Société : BNP Paribas ; pages : [184] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Agrégats du compte<br>de résultat de<br>l’Assurance (PNB, frais<br>de gestion, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|Agrégats du compte de résultat de l’Assurance (PNB, résultat brut<br>d’exploitation, résultat d’exploitation, résultat avant impôt) excluant la<br>volatilité générée par la comptabilisation à la juste valeur de certains actifs<br>sur le résultat financier en IFRS 9, transférée en « Autres activités ».<br>Les gains ou pertes réalisés en cas de cession ainsi que les éventuelles<br>dépréciations durables sont inclus dans le compte de résultat de l’assurance.|Présentation du résultat de l’assurance<br>reflétant la performance<br>opérationnelle et intrinsèque<br>(technique et financière)|
|résultat avant impôt)|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles||
````

#### Chunk précédent du même tableau (n_tokens 328) : `BNP_Paribas-2025-00749`

Société : BNP Paribas ; pages : [184] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|résultat avant impôt)|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles||
|Agrégats du compte<br>de résultat des<br>« Autres activités »|Agrégats du compte de résultat des « Autres Activités incluant les<br>retraitements liés aux activités d’assurance de la volatilité (IFRS 9) et des<br>frais rattachables (distributeurs internes) » suite à l’application à partir du<br>01.01.23 de la norme IFRS 17 « contrats d’assurance » conjointement à<br>l’application de la norme IFRS 9 pour les activités d’assurance incluant :|Externalisation au sein des « Autres<br>activités » de l’impact des frais de<br>gestion dits « rattachables à l’activité<br>d’assurance » sur les contrats de<br>distribution internes afin de ne pas|
||le Retraitement en PNB des « Autres activités » de la volatilité sur le<br>résultat financier générée par la comptabilisation en juste valeur en IFRS 9 <br>de certains actifs de l’Assurance ;<br>■|perturber la continuité dans la lecture<br>de la performance financière des<br>différents métiers|
````

#### Chunk précédent du même tableau (n_tokens 254) : `BNP_Paribas-2025-00750`

Société : BNP Paribas ; pages : [184] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||le Retraitement en PNB des « Autres activités » de la volatilité sur le<br>résultat financier générée par la comptabilisation en juste valeur en IFRS 9 <br>de certains actifs de l’Assurance ;<br>■|perturber la continuité dans la lecture<br>de la performance financière des<br>différents métiers|
||les frais de gestion dits « rattachables à l’activité d’assurance », nets de la<br>marge interne, sont présentés comptablement en déduction du PNB et non<br>plus en frais de gestion Ces écritures comptables portent exclusivement sur<br>le métier Assurance et les entités du Groupe (hors métier Assurance)<br>distribuant des contrats d’assurance (dits distributeurs internes) et sont<br>sans effet sur le résultat brut d’exploitation. L’impact des écritures lié aux<br>contrats internes de distribution est porté par le segment « Autres<br>activités ».<br>■||
````

#### Chunk précédent du même tableau (n_tokens 346) : `BNP_Paribas-2025-00751`

Société : BNP Paribas ; pages : [184] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||les frais de gestion dits « rattachables à l’activité d’assurance », nets de la<br>marge interne, sont présentés comptablement en déduction du PNB et non<br>plus en frais de gestion Ces écritures comptables portent exclusivement sur<br>le métier Assurance et les entités du Groupe (hors métier Assurance)<br>distribuant des contrats d’assurance (dits distributeurs internes) et sont<br>sans effet sur le résultat brut d’exploitation. L’impact des écritures lié aux<br>contrats internes de distribution est porté par le segment « Autres<br>activités ».<br>■||
|Agrégats du compte<br>de résultat des Pôles<br>Opérationnels (PNB,<br>revenus d’intérêt, frais|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles<br>Somme des agrégats du compte de résultat de CPBS (avec les agrégats du<br>compte de résultat des banques commerciales, incluant 2/3 de la banque<br>privée en France, en Italie, en Belgique, au Luxembourg, en Allemagne, en<br>Pologne et en Turquie), IPS et CIB|Mesure représentative de la<br>performance opérationnelle du Groupe<br>BNP Paribas|
````

#### Chunk précédent du même tableau (n_tokens 305) : `BNP_Paribas-2025-00752`

Société : BNP Paribas ; pages : [184] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Agrégats du compte<br>de résultat des Pôles<br>Opérationnels (PNB,<br>revenus d’intérêt, frais|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles<br>Somme des agrégats du compte de résultat de CPBS (avec les agrégats du<br>compte de résultat des banques commerciales, incluant 2/3 de la banque<br>privée en France, en Italie, en Belgique, au Luxembourg, en Allemagne, en<br>Pologne et en Turquie), IPS et CIB|Mesure représentative de la<br>performance opérationnelle du Groupe<br>BNP Paribas|
|de gestion, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|Agrégats du compte de résultat du Groupe BNP Paribas = Agrégats du compte<br>de résultat des Pôles Opérationnels + agrégats du compte de résultat<br>de Autres Activités||
|résultat avant impôt)|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.||
````

#### Chunk précédent du même tableau (n_tokens 384) : `BNP_Paribas-2025-00753`

Société : BNP Paribas ; pages : [184, 185] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|de gestion, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|Agrégats du compte de résultat du Groupe BNP Paribas = Agrégats du compte<br>de résultat des Pôles Opérationnels + agrégats du compte de résultat<br>de Autres Activités||
|résultat avant impôt)|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.||
||Les revenus d’intérêt mentionnés dans les banques commerciales incluent la<br>marge d’intérêts (au sens de la note 2.a des états financiers) ainsi que dans<br>une moindre mesure d’autres revenus (au sein des notes 2.c, 2.d et 2.e des<br>états financiers) et excluent les commissions (au sens de la note 2.b des états<br>financiers). Les agrégats du compte de résultat des banques commerciales ou<br>métiers spécialisés distribuant des contrats d’assurance excluent l’impact de<br>l’application d’IFRS 17 sur la présentation comptable des frais de gestion dits<br>« rattachables à l’activité d’assurance » en déduction du PNB et non plus en<br>frais de gestion, impact porté par « Autres Activités ».||
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
183
````

#### Chunk suivant du même tableau (n_tokens 377) : `BNP_Paribas-2025-00755`

Société : BNP Paribas ; pages : [185] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|Agrégats du compte<br>de résultat d’une|Agrégat du compte de résultat d’une activité de banque commerciale,<br>incluant la totalité du compte de résultat de la banque privée|Mesure représentative de la<br>performance de l’activité d’une banque|
|activité de Banque<br>commerciale avec<br>100 % de la Banque<br>Privée|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.|commerciale, y compris la totalité<br>de la performance de la banque privée<br>(avant partage du compte de résultat<br>avec le métier Wealth Management),|
|Agrégats du compte|Agrégat du compte de résultat hors effet PEL/CEL|la banque privée étant sous<br>la responsabilité conjointe de la<br>banque commerciale (2/3 du compte<br>de résultat) et du métier Wealth<br>Management (1/3 du compte de<br>résultat)<br>Mesure représentative des agrégats de|
|de résultat hors effet<br>PEL/CEL (PNB, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.|la période retraités de la variation de<br>provision comptabilisant le risque<br>généré par les PEL et CEL sur<br>l’ensemble de leur durée|
````

#### Chunk suivant du même tableau (n_tokens 391) : `BNP_Paribas-2025-00756`

Société : BNP Paribas ; pages : [185] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|de résultat hors effet<br>PEL/CEL (PNB, résultat<br>brut d’exploitation,<br>résultat d’exploitation,|La réconciliation avec les agrégats du compte de résultat du Groupe est<br>fournie dans les séries trimestrielles.|la période retraités de la variation de<br>provision comptabilisant le risque<br>généré par les PEL et CEL sur<br>l’ensemble de leur durée|
|résultat avant impôt)<br>Coefficient|Rapport entre les coûts et les revenus|Mesure de l’efficacité opérationnelle|
|d’exploitation<br>Coût du risque/encours<br>de crédit à la clientèle|Rapport entre coût du risque (en M€) et encours de crédit à la clientèle<br>début de période|dans le secteur bancaire<br>Mesure du niveau de risque par métier<br>en pourcentage du volume des encours|
|début de période<br>(en points de base)|Le coût du risque n’intègre pas les « Autres charges nettes pour risque sur<br>instruments financiers ».||
|Évolution des frais de|Évolution des frais de gestion excluant les taxes et contributions soumises|Mesure représentative de l’évolution|
|gestion hors impact|à IFRIC 21|des frais de gestion excluant les taxes|
|IFRIC 21||et contributions soumises à IFRIC 21<br>comptabilisées dans leur quasi‑totalité<br>sur le 1  trimestre pour l’ensemble de<br>l’année, donnée afin d’éviter toute<br>er|
````

#### Chunk suivant du même tableau (n_tokens 352) : `BNP_Paribas-2025-00757`

Société : BNP Paribas ; pages : [185] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|IFRIC 21||et contributions soumises à IFRIC 21<br>comptabilisées dans leur quasi‑totalité<br>sur le 1  trimestre pour l’ensemble de<br>l’année, donnée afin d’éviter toute<br>er|
|||confusion par rapport aux autres|
|||trimestres|
|Rentabilité des fonds<br>propres (ROE)|Les détails du calcul du ROE sont fournis dans le tableau ci‑dessous « Calcul<br>de la Rentabilité des Fonds Propres »|Mesure de la rentabilité des capitaux<br>propres du Groupe BNP Paribas|
||Les gains et pertes latents ou différés sont inclus dans le dénominateur du|Un changement de méthodologie du|
||ratio Capitaux propres permanents.|ROE a été réalisé à compter du 4T25<br>pour s’aligner avec les pairs du|
|||secteur.|
|RONE|Rapport entre le résultat net avant impôt annualisé et les fonds propres<br>normatifs alloués moyens sur la période.|Mesure de performance opérationnelle<br>représentative de la rentabilité des|
||pour les métiers hors assurance, les fonds propres normatifs sont alloués<br>sur la base d’un multiple de 12 % des actifs pondérés ;<br>■|fonds propres alloués aux métiers ou<br>aux pôles opérationnels tenant compte|
````

#### Chunk suivant du même tableau (n_tokens 322) : `BNP_Paribas-2025-00758`

Société : BNP Paribas ; pages : [185] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
||pour les métiers hors assurance, les fonds propres normatifs sont alloués<br>sur la base d’un multiple de 12 % des actifs pondérés ;<br>■|fonds propres alloués aux métiers ou<br>aux pôles opérationnels tenant compte|
||pour les compagnies d’assurance consolidées du groupe, les fonds propres<br>normatifs sont alloués sur la base d’un besoin de Fonds propres prudentiels<br>dérivé d’un multiple de 160 % de l’exigence de SCR (_Solvency Capital_<br>_Requirement_).<br>■|de leur exposition au risque<br>|
|Rentabilité des fonds<br>propres tangibles|Les détails du calcul du ROTE sont fournis dans le tableau ci‑dessous « Calcul<br>de la Rentabilité des Fonds Propres ».|Mesure de la rentabilité des capitaux<br>propres tangibles du Groupe|
|(ROTE)|Les gains et pertes latents ou différés sont inclus dans le dénominateur|BNP Paribas|
||du ratio Capitaux propres permanents.|Un changement de méthodologie du<br>ROTE a été réalisé à compter du 4T25<br>pour s’aligner avec les pairs du|
|||secteur.|
````

#### Chunk suivant du même tableau (n_tokens 391) : `BNP_Paribas-2025-00759`

Société : BNP Paribas ; pages : [185, 186] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|(ROTE)|Les gains et pertes latents ou différés sont inclus dans le dénominateur|BNP Paribas|
||du ratio Capitaux propres permanents.|Un changement de méthodologie du<br>ROTE a été réalisé à compter du 4T25<br>pour s’aligner avec les pairs du|
|||secteur.|
|Taux de couverture<br>des engagements<br>douteux|Rapport entre les dépréciations stage 3 et les encours dépréciés (stage 3),<br>bilan et hors‑bilan, nettés des garanties reçues, sur la clientèle<br>et les établissements de crédit, y compris les titres de dette au coût amorti et<br>les titres de dette en valeur de marché par capitaux propres (hors assurance)|Mesure du provisionnement des<br>créances douteuses|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
NOTE MÉTHODOLOGIQUE – ANALYSE COMPARATIVE À PÉRIMÈTRE
ET CHANGE CONSTANTS
Les modalités de détermination des effets périmètre sont liées à
différents types d’opérations (acquisitions, cessions, etc.). L’objectif
sous‑tendant le calcul des effets périmètre est d’améliorer la
comparabilité des données d’une période sur l’autre.
En cas de changement de méthode de consolidation, les résultats
sont présentés au taux d’intégration minimum sur les deux années
(exercice courant et exercice antérieur) pour les trimestres faisant
l’objet d’un retraitement à périmètre constant.
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 369
- Chunk, texte complet sans tokens spéciaux : 369 (multilingual-e5-small) ; 369 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 48 (multilingual-e5-small) ; 48 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 417 (multilingual-e5-small) ; 417 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 412 (limite 512)

### 7. Question associée et classement

- Question `u-bnp-08` (non classées) : Pourquoi la volatilité générée par la comptabilisation à la juste valeur de certains actifs de l'Assurance est-elle transférée dans les Autres activités ?
- Société de la question : BNP Paribas ; société détectée dans la question (filtre) : aucune
- Pages de référence (faits requis) : [184]
- Valeurs requises présentes dans le texte du chunk : aucune
- Ce chunk : rang RRF absent des candidats ; rang après reranking non reclassé (hors des 20 candidats reclassés) ; score du reranker —

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `BNP_Paribas-2025-00747` | BNP Paribas | [184] | True | oui | 11 | 0.9833 |
| 2 | `BNP_Paribas-2025-00678` | BNP Paribas | [164] | True | non | 2 | 0.9821 |
| 3 | `BNP_Paribas-2025-00748` | BNP Paribas | [184] | True | oui | 15 | 0.9680 |
| 4 | `BNP_Paribas-2025-00677` | BNP Paribas | [163, 164] | True | non | 5 | 0.9649 |
| 5 | `BNP_Paribas-2025-00750` | BNP Paribas | [184] | True | oui | 1 | 0.9639 |
| 6 | `BNP_Paribas-2025-00749` | BNP Paribas | [184] | True | oui | 3 | 0.9499 |
| 7 | `BNP_Paribas-2025-01002` | BNP Paribas | [244, 245] | False | non | 4 | 0.7538 |
| 8 | `BNP_Paribas-2025-01570` | BNP Paribas | [360] | False | non | 10 | 0.4975 |
| 9 | `BNP_Paribas-2025-00703` | BNP Paribas | [170] | False | non | 9 | 0.3646 |
| 10 | `BNP_Paribas-2025-01219` | BNP Paribas | [290] | False | non | 8 | 0.3216 |

---

## Exemple 11 : Chunk tabulaire bien classé par le reranker

### 1. Identification

- Société : BNP Paribas
- Page(s) du chunk : [154] (page de départ : 154)
- Identifiant du chunk : `BNP_Paribas-2025-00638`
- Rapport extrait : `data/extracted/bnpparibas_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 154, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `BNP_Paribas-2025-00638`, `BNP_Paribas-2025-00639`

````text
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|51 223|48 831|+ 4,9 %|
|Frais de gestion|(31 374)|(30 193)|+ 3,9 %|
|Résultat brut d’exploitation|19 849|18 638|+ 6,5 %|
|Coût du risque|(3 350)|(2 999)|+ 11,7 %|
|Autres charges nettes pour risques sur instruments financiers|(203)|(202)|+ 0,5 %|
|Résultat d’exploitation|16 296|15 437|+ 5,6 %|
|Quote‑part du résultat net des sociétés mises en équivalence|777|701|+ 10,9 %|
|Autres résultats hors exploitation|(8)|50|n.s.|
|Résultat avant impôt|17 065|16 188|+ 5,4 %|
|Impôt sur les bénéfices|(4 207)|(4 001)|+ 5,1 %|
|Intérêts minoritaires|(633)|(499)|+ 26,9 %|
|Résultat net des activités destinées à être cédées|0|0|n.s.|
|Résultat net part du Groupe|12 225|11 688|+ 4,6 %|
|Coefficient d’exploitation|61,2 %|61,8 %|- 0,6 pt|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
(+ 1,2 %/2024). Il intègre le PNB d’AXA IM, à 782 millions d’euros.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
152
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|51 223|48 831|+ 4,9 %|
|Frais de gestion|(31 374)|(30 193)|+ 3,9 %|
|Résultat brut d’exploitation|19 849|18 638|+ 6,5 %|
|Coût du risque|(3 350)|(2 999)|+ 11,7 %|
|Autres charges nettes pour risques sur instruments financiers|(203)|(202)|+ 0,5 %|
|Résultat d’exploitation|16 296|15 437|+ 5,6 %|
|Quote‑part du résultat net des sociétés mises en équivalence|777|701|+ 10,9 %|
|Autres résultats hors exploitation|(8)|50|n.s.|
|Résultat avant impôt|17 065|16 188|+ 5,4 %|
|Impôt sur les bénéfices|(4 207)|(4 001)|+ 5,1 %|
|Intérêts minoritaires|(633)|(499)|+ 26,9 %|
|Résultat net des activités destinées à être cédées|0|0|n.s.|
|Résultat net part du Groupe|12 225|11 688|+ 4,6 %|
|Coefficient d’exploitation|61,2 %|61,8 %|- 0,6 pt|
````

### 4. Contexte enrichi exact

````text
Chapitre « Activités et éléments de l’année 2025 » : Résultats consolidés : tableau comparatif des principaux agrégats du compte de résultat du Groupe, du produit net bancaire au résultat net part du Groupe, et du coefficient d'exploitation.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 0 avant, 1 après.

#### Chunk suivant du même tableau (n_tokens 399) : `BNP_Paribas-2025-00639`

Société : BNP Paribas ; pages : [154, 155] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|51 223|48 831|+ 4,9 %|
|Frais de gestion|(31 374)|(30 193)|+ 3,9 %|
|Résultat brut d’exploitation|19 849|18 638|+ 6,5 %|
|Coût du risque|(3 350)|(2 999)|+ 11,7 %|
|Autres charges nettes pour risques sur instruments financiers|(203)|(202)|+ 0,5 %|
|Résultat d’exploitation|16 296|15 437|+ 5,6 %|
|Quote‑part du résultat net des sociétés mises en équivalence|777|701|+ 10,9 %|
|Autres résultats hors exploitation|(8)|50|n.s.|
|Résultat avant impôt|17 065|16 188|+ 5,4 %|
|Impôt sur les bénéfices|(4 207)|(4 001)|+ 5,1 %|
|Intérêts minoritaires|(633)|(499)|+ 26,9 %|
|Résultat net des activités destinées à être cédées|0|0|n.s.|
|Résultat net part du Groupe|12 225|11 688|+ 4,6 %|
|Coefficient d’exploitation|61,2 %|61,8 %|- 0,6 pt|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats consolidés de BNP Paribas
Le Bénéfice Net Par Action s’établit à 10,29 euros, en hausse de 7,5 %
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 394
- Chunk, texte complet sans tokens spéciaux : 394 (multilingual-e5-small) ; 394 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 61 (multilingual-e5-small) ; 61 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 455 (multilingual-e5-small) ; 455 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 413 (limite 512)

### 7. Question associée et classement

- Question `u-bnp-01` (non classées) : Quel est le produit net bancaire du groupe BNP Paribas en 2025 ?
- Société de la question : BNP Paribas ; société détectée dans la question (filtre) : ['BNP Paribas']
- Pages de référence (faits requis) : [8, 154]
- Valeurs requises présentes dans le texte du chunk : ['51223']
- Ce chunk : rang RRF 19 ; rang après reranking 3 ; score du reranker 0.9981

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `BNP_Paribas-2025-00695` | BNP Paribas | [168, 169] | False | non | 3 | 0.9999 |
| 2 | `BNP_Paribas-2025-00642` | BNP Paribas | [156] | True | non | 14 | 0.9986 |
| 3 | `BNP_Paribas-2025-00638` | BNP Paribas | [154] | True | oui | 19 | 0.9981 |
| 4 | `BNP_Paribas-2025-00698` | BNP Paribas | [169, 170] | True | non | 8 | 0.9975 |
| 5 | `BNP_Paribas-2025-00647` | BNP Paribas | [157, 158] | True | non | 1 | 0.9970 |
| 6 | `BNP_Paribas-2025-00787` | BNP Paribas | [192, 193] | True | non | 15 | 0.9967 |
| 7 | `BNP_Paribas-2025-00639` | BNP Paribas | [154, 155] | True | oui | 6 | 0.9964 |
| 8 | `BNP_Paribas-2025-00779` | BNP Paribas | [190, 191] | True | non | 13 | 0.9963 |
| 9 | `BNP_Paribas-2025-00644` | BNP Paribas | [156, 157] | True | non | 11 | 0.9957 |
| 10 | `BNP_Paribas-2025-01304` | BNP Paribas | [306] | True | non | 2 | 0.9952 |

---

## Exemple 12 : Chunk tabulaire bien classé par le reranker ; en-têtes complexes

### 1. Identification

- Société : TotalEnergies
- Page(s) du chunk : [239, 240] (page de départ : 239)
- Identifiant du chunk : `TotalEnergies-2025-01181`
- Rapport extrait : `data/extracted/totalenergies_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 239, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `TotalEnergies-2025-01181`

````text
|Col1|Col2|Col3|Col4|Col5|Rentabilité des|Émissions de GES|
|---|---|---|---|---|---|---|
|||||Point mort**cash**|capitaux employés|des installations|
|||Rentabilité des||organique avant|moyens (ROACE),|opérées|
||TSR ($)*|capitaux propres|_Gearing _organique|dividende|par comparaison|(Scope 1+2)|
|**2025**|**27,6%**|**13,6%**|**14,5%**|**26,4 $/b**|**TotalEnergies : 12,6%**|**33 Mt CO2e**|
||||||**Pairs** : 9,4%**||
||||||TotalEnergies : 14,8%||
|2024|-14,8%|15,8%|7,3%|25,4 $/b|Pairs** : 12,0%|34 Mt CO2e|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
Note : Les critères de performance étant différents entre l’attribution faite au dirigeant mandataire social et celle faite aux autres bénéficiaires, les taux d’atteinte respectifs sont de
81% et de 82%.
TotalEnergies — Document d’enregistrement universel 2025 239
|Col1|Col2|Col3|Col4|Col5|Rentabilité des|Émissions de GES|
|---|---|---|---|---|---|---|
|||||Point mort**cash**|capitaux employés|des installations|
|||Rentabilité des||organique avant|moyens (ROACE),|opérées|
||TSR ($)*|capitaux propres|_Gearing _organique|dividende|par comparaison|(Scope 1+2)|
|**2025**|**27,6%**|**13,6%**|**14,5%**|**26,4 $/b**|**TotalEnergies : 12,6%**|**33 Mt CO2e**|
||||||**Pairs** : 9,4%**||
||||||TotalEnergies : 14,8%||
|2024|-14,8%|15,8%|7,3%|25,4 $/b|Pairs** : 12,0%|34 Mt CO2e|
Rapport sur le gouvernement d’entreprise
Rémunération des organes d’administration et de direction
4
*
TSR : Total Shareholder Return. Se reporter au point 6.1.2.2 B du chapitre 6.
Une rémunération alignée sur les pratiques de marché et en cohérence avec deux panels de référence
Groupes de comparaison
Ces deux panels de référence incluent des sociétés françaises,
````

### 4. Contexte enrichi exact

````text
Rapport sur le gouvernement d’entreprise / Rémunération des organes d’administration et de direction : Tableau comparatif des indicateurs de performance financière et d'émissions de GES, suivi de l'introduction aux groupes de comparaison des pratiques de rémunération du Président-directeur général.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 0 avant, 0 après.

Aucun autre chunk ne contient de ligne de ces tableaux.

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 395
- Chunk, texte complet sans tokens spéciaux : 395 (multilingual-e5-small) ; 395 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 64 (multilingual-e5-small) ; 64 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 459 (multilingual-e5-small) ; 459 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 417 (limite 512)

### 7. Question associée et classement

- Question `tte-01` (non classées) : Quel est le point mort cash organique avant dividende de TotalEnergies en 2025 ?
- Société de la question : TotalEnergies ; société détectée dans la question (filtre) : ['TotalEnergies']
- Pages de référence (faits requis) : [13, 22, 239, 246, 338]
- Valeurs requises présentes dans le texte du chunk : ['26.4']
- Ce chunk : rang RRF 16 ; rang après reranking 7 ; score du reranker 0.9835

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `TotalEnergies-2025-01214` | TotalEnergies | [246] | False | oui | 1 | 0.9997 |
| 2 | `TotalEnergies-2025-02527` | TotalEnergies | [500] | False | non | 2 | 0.9996 |
| 3 | `TotalEnergies-2025-00063` | TotalEnergies | [22] | False | oui | 4 | 0.9993 |
| 4 | `TotalEnergies-2025-03186` | TotalEnergies | [633] | False | non | 3 | 0.9993 |
| 5 | `TotalEnergies-2025-01299` | TotalEnergies | [262] | False | non | 5 | 0.9983 |
| 6 | `TotalEnergies-2025-00013` | TotalEnergies | [6, 7] | False | non | 15 | 0.9977 |
| 7 | `TotalEnergies-2025-01181` | TotalEnergies | [239, 240] | True | oui | 16 | 0.9835 |
| 8 | `TotalEnergies-2025-01298` | TotalEnergies | [262] | False | non | 9 | 0.9833 |
| 9 | `TotalEnergies-2025-01266` | TotalEnergies | [255] | False | non | 10 | 0.9792 |
| 10 | `TotalEnergies-2025-00244` | TotalEnergies | [57] | False | non | 13 | 0.9747 |

---

## Exemple 13 : Chunk tabulaire pertinent mais écarté par le reranker

### 1. Identification

- Société : Schneider Electric
- Page(s) du chunk : [507, 508] (page de départ : 507)
- Identifiant du chunk : `Schneider_Electric-2025-02210`
- Rapport extrait : `data/extracted/schneider_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 507, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Schneider_Electric-2025-02205`, `Schneider_Electric-2025-02206`, `Schneider_Electric-2025-02208`, `Schneider_Electric-2025-02209`, `Schneider_Electric-2025-02210`, `Schneider_Electric-2025-02211`

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Amortissements et dépréciations inclus dans les coûts des ventes|(595)|(590)|
|Amortissements et dépréciations inclus dans les frais généraux et commerciaux|(617)|(570)|
|Dépréciations incluses dans les charges de restructuration|(19)|-|
|Amortissements des incorporels liés aux acquisitions|(457)|(406)|
|Dépréciations des incorporels liés aux acquisitions|-|-|
|**CHARGES LIÉES AUX AMORTISSEMENTS ET AUX DÉPRÉCIATIONS**|**(1 688)**|**(1 566)**|
````

Page 507, tableau d'indice 1 (`tables[1]`) ; chunks qui en contiennent des lignes : `Schneider_Electric-2025-02205`, `Schneider_Electric-2025-02206`, `Schneider_Electric-2025-02208`, `Schneider_Electric-2025-02209`, `Schneider_Electric-2025-02210`, `Schneider_Electric-2025-02211`

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Plus/(moins) values sur cessions d'actifs|5|6|
|Plus/(moins) values sur cessions d'activités|20|110|
|Coûts liés aux acquisitions, intégrations et séparations|(49)|(96)|
|Autres|(53)|(107)|
|**AUTRES PRODUITS ET CHARGES D'EXPLOITATION**|**(77)**|**(87)**|
````

Page 507, tableau d'indice 2 (`tables[2]`) ; chunks qui en contiennent des lignes : `Schneider_Electric-2025-02205`, `Schneider_Electric-2025-02206`, `Schneider_Electric-2025-02208`, `Schneider_Electric-2025-02209`, `Schneider_Electric-2025-02210`, `Schneider_Electric-2025-02211`

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Résultat de change, net|(47)|3|
|Gains et (pertes) sur situation monétaire nette (IAS 29 Hyperinﬂation)|(4)|(23)|
|Composante financière des charges de retraite et autres avantages postérieurs à l'emploi|(43)|(44)|
|Dividendes reçus|3|4|
|Ajustement à la juste valeur des actifs financiers|(22)|(12)|
|Intérêts financiers - IFRS 16|(62)|(48)|
|Effet de l'actualisation et de la désactualisation|(5)|(16)|
|Autres charges financières nettes|(18)|(12)|
|**AUTRES PRODUITS ET CHARGES FINANCIERS**|**(198)**|**(148)**|
````

Page 508, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Schneider_Electric-2025-02210`, `Schneider_Electric-2025-02211`, `Schneider_Electric-2025-02214`, `Schneider_Electric-2025-02215`

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Impôt courant|(1 382)|(1 599)|
|Impôt différé|(73)|201|
|**CHARGE D'IMPÔT**|**(1 455)**|**(1 398)**|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Plus/(moins) values sur cessions d'actifs|5|6|
|Plus/(moins) values sur cessions d'activités|20|110|
|Coûts liés aux acquisitions, intégrations et séparations|(49)|(96)|
|Autres|(53)|(107)|
|**AUTRES PRODUITS ET CHARGES D'EXPLOITATION**|**(77)**|**(87)**|
|(en millions d'euros)|2025|2024|
|---|---|---|
|Résultat de change, net|(47)|3|
|Gains et (pertes) sur situation monétaire nette (IAS 29 Hyperinﬂation)|(4)|(23)|
|Composante financière des charges de retraite et autres avantages postérieurs à l'emploi|(43)|(44)|
|Dividendes reçus|3|4|
|Ajustement à la juste valeur des actifs financiers|(22)|(12)|
|Intérêts financiers - IFRS 16|(62)|(48)|
|Effet de l'actualisation et de la désactualisation|(5)|(16)|
|Autres charges financières nettes|(18)|(12)|
|**AUTRES PRODUITS ET CHARGES FINANCIERS**|**(198)**|**(148)**|
Chapitre 5 – Comptes consolidés au 31 décembre 2025
5.5 Annexes aux comptes consolidés
Note 9 : Impôts sur les sociétés
Principes comptables
Charge d'impôt sur le résultat
````

### 4. Contexte enrichi exact

````text
Comptes consolidés, annexes aux comptes consolidés : Tableaux des autres produits et charges d’exploitation et des autres produits et charges financiers, suivis de l’introduction de la note sur les impôts sur les sociétés.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 4 avant, 3 après.

#### Chunk précédent du même tableau (n_tokens 376) : `Schneider_Electric-2025-02205`

Société : Schneider Electric ; pages : [506, 507] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|2024|Europe|dont|Asie|dont|Amérique|dont|Reste|Col9|
|---|---|---|---|---|---|---|---|---|
|_(en millions d'euros)_|Europe<br>de l'Ouest|_dont_<br>_ France_|Asie<br>Pacifique|_dont_<br>_ Chine_|Amérique<br>du Nord|_dont_<br>_ États-Unis_|Reste<br>du monde|Total|
|Chiffre d'affaires par zone géographique|8 993|_2 137_|10 347|_4 670_|13 850|_12 108_|4 963|38 153|
|Actifs non courants au 31/12/2024|13 807|_2 975_|5 868|_1 156_|16 328|_15 947_|1 442|37 445|
|(en millions d'euros)|2025|2024|
|---|---|---|
|Dépenses de recherche et développement en coûts des ventes|(648)|(594)|
|Dépenses de recherche et développement en frais de R&D *|(1 365)|(1 308)|
|Projets de développement capitalisés|(367)|(358)|
|**TOTAL DES DÉPENSES DE RECHERCHE ET DÉVELOPPEMENT ****|**(2 380)**|**(2 260)**|
C O M P T E S
Note 6 : Charges liées aux amortissements et
aux dépréciations
````

#### Chunk précédent du même tableau (n_tokens 397) : `Schneider_Electric-2025-02206`

Société : Schneider Electric ; pages : [506, 507] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Dépenses de recherche et développement en coûts des ventes|(648)|(594)|
|Dépenses de recherche et développement en frais de R&D *|(1 365)|(1 308)|
|Projets de développement capitalisés|(367)|(358)|
|**TOTAL DES DÉPENSES DE RECHERCHE ET DÉVELOPPEMENT ****|**(2 380)**|**(2 260)**|
C O M P T E S
Note 6 : Charges liées aux amortissements et
aux dépréciations
Les charges d’amortissement et de dépréciation des immobilisations corporelles, du goodwill et des immobilisations incorporelles sont
les suivantes :
Note 7 : Autres produits et charges d’exploitation
Principes comptables
Les opérations significatives non récurrentes susceptibles
d’altérer la lisibilité de la performance opérationnelle sont
présentées dans la rubrique « Autres produits et charges
d’exploitation ». Elles incluent notamment :
• les plus ou moins-values de cession d’activités ou
de groupes d’actifs ;
• les coûts liés aux acquisitions ou aux opérations de
séparation (honoraires de conseil, coûts liés à des experts
externes intervenant dans le processus de due diligence) ;
• les coûts liés à l’intégration (coûts ponctuels comptabilisés
en charges au cours des trois années suivant l’acquisition,
liés à la mise à niveau ou à la modification des systèmes
informatiques existants afin d’atteindre les standards du
Groupe) ;
• les dotations significatives aux provisions et les pertes de
valeur relatives aux immobilisations corporelles et aux
````

#### Chunk précédent du même tableau (n_tokens 269) : `Schneider_Electric-2025-02208`

Société : Schneider Electric ; pages : [507] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
principalement liés aux acquisitions récentes et aux projets de 2024. Les « Autres » incluent principalement une provision de 104 millions
d’euros liée à la décision de l’Autorité de la concurrence française décrite dans la Note 22.2.
Note 8 : Autres produits et charges financiers
Les autres produits et charges financiers se décomposent de la façon suivante :
507
se.com
Schneider Electric
|(en millions d'euros)|2025|2024|
|---|---|---|
|Amortissements et dépréciations inclus dans les coûts des ventes|(595)|(590)|
|Amortissements et dépréciations inclus dans les frais généraux et commerciaux|(617)|(570)|
|Dépréciations incluses dans les charges de restructuration|(19)|-|
|Amortissements des incorporels liés aux acquisitions|(457)|(406)|
|Dépréciations des incorporels liés aux acquisitions|-|-|
|**CHARGES LIÉES AUX AMORTISSEMENTS ET AUX DÉPRÉCIATIONS**|**(1 688)**|**(1 566)**|
````

#### Chunk précédent du même tableau (n_tokens 318) : `Schneider_Electric-2025-02209`

Société : Schneider Electric ; pages : [507] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Amortissements et dépréciations inclus dans les coûts des ventes|(595)|(590)|
|Amortissements et dépréciations inclus dans les frais généraux et commerciaux|(617)|(570)|
|Dépréciations incluses dans les charges de restructuration|(19)|-|
|Amortissements des incorporels liés aux acquisitions|(457)|(406)|
|Dépréciations des incorporels liés aux acquisitions|-|-|
|**CHARGES LIÉES AUX AMORTISSEMENTS ET AUX DÉPRÉCIATIONS**|**(1 688)**|**(1 566)**|
|(en millions d'euros)|2025|2024|
|---|---|---|
|Plus/(moins) values sur cessions d'actifs|5|6|
|Plus/(moins) values sur cessions d'activités|20|110|
|Coûts liés aux acquisitions, intégrations et séparations|(49)|(96)|
|Autres|(53)|(107)|
|**AUTRES PRODUITS ET CHARGES D'EXPLOITATION**|**(77)**|**(87)**|
````

#### Chunk suivant du même tableau (n_tokens 393) : `Schneider_Electric-2025-02211`

Société : Schneider Electric ; pages : [507, 508] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Résultat de change, net|(47)|3|
|Gains et (pertes) sur situation monétaire nette (IAS 29 Hyperinﬂation)|(4)|(23)|
|Composante financière des charges de retraite et autres avantages postérieurs à l'emploi|(43)|(44)|
|Dividendes reçus|3|4|
|Ajustement à la juste valeur des actifs financiers|(22)|(12)|
|Intérêts financiers - IFRS 16|(62)|(48)|
|Effet de l'actualisation et de la désactualisation|(5)|(16)|
|Autres charges financières nettes|(18)|(12)|
|**AUTRES PRODUITS ET CHARGES FINANCIERS**|**(198)**|**(148)**|
Chapitre 5 – Comptes consolidés au 31 décembre 2025
5.5 Annexes aux comptes consolidés
Note 9 : Impôts sur les sociétés
Principes comptables
Charge d'impôt sur le résultat
Les impôts différés sont évalués en utilisant les taux d’impôt et
les dispositions fiscales adoptés ou quasi adoptés à la date de
clôture et dont l’application est attendue lorsque l’actif d’impôt
différé correspondant sera réalisé ou le passif d’impôt différé
réglé. Les effets des variations des taux d’impôt courant et
différé sont comptabilisés au compte de résultat, sauf dans la
mesure où ils se rapportent à des éléments comptabilisés en
autres éléments du résultat global (OCI) ou directement en
capitaux propres.
L’impôt courant est déterminé sur la base des lois et
````

#### Chunk suivant du même tableau (n_tokens 138) : `Schneider_Electric-2025-02214`

Société : Schneider Electric ; pages : [508] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
9.2 – Charge d’impôt par zone géographique
2025
*
après réallocation des retenues à la source sur dividendes
2024
*
après réallocation des retenues à la source sur dividendes
508
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|(en millions d'euros)|2025|2024|
|---|---|---|
|Impôt courant|(1 382)|(1 599)|
|Impôt différé|(73)|201|
|**CHARGE D'IMPÔT**|**(1 455)**|**(1 398)**|
````

#### Chunk suivant du même tableau (n_tokens 77) : `Schneider_Electric-2025-02215`

Société : Schneider Electric ; pages : [508] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|(en millions d'euros)|2025|2024|
|---|---|---|
|Impôt courant|(1 382)|(1 599)|
|Impôt différé|(73)|201|
|**CHARGE D'IMPÔT**|**(1 455)**|**(1 398)**|
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 390
- Chunk, texte complet sans tokens spéciaux : 390 (multilingual-e5-small) ; 390 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 53 (multilingual-e5-small) ; 53 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 443 (multilingual-e5-small) ; 443 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 419 (limite 512)

### 7. Question associée et classement

- Question `u-sch-15` (tableau) : Comment se décomposent les autres produits et charges financiers en 2025, et quel poste représente la charge la plus importante ?
- Société de la question : Schneider Electric ; société détectée dans la question (filtre) : aucune
- Pages de référence (faits requis) : [507]
- Valeurs requises présentes dans le texte du chunk : ['198', '62']
- Ce chunk : rang RRF 3 ; rang après reranking non retenu dans le top 10 ; score du reranker 0.5233

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Schneider_Electric-2025-02207` | Schneider Electric | [507] | False | oui | 1 | 0.9740 |
| 2 | `Safran-2025-01062` | Safran | [292] | True | non | 2 | 0.9539 |
| 3 | `BNP_Paribas-2025-00703` | BNP Paribas | [170] | False | non | 6 | 0.8529 |
| 4 | `LVMH-2025-01312` | LVMH | [323] | False | non | 5 | 0.8384 |
| 5 | `Schneider_Electric-2025-02415` | Schneider Electric | [554] | False | non | 7 | 0.8337 |
| 6 | `Safran-2025-00770` | Safran | [219] | False | non | 13 | 0.7996 |
| 7 | `Schneider_Electric-2025-02443` | Schneider Electric | [564] | False | non | 9 | 0.7169 |
| 8 | `Schneider_Electric-2025-00057` | Schneider Electric | [22] | True | non | 19 | 0.7047 |
| 9 | `BNP_Paribas-2025-00705` | BNP Paribas | [171] | False | non | 18 | 0.6675 |
| 10 | `LVMH-2025-01857` | LVMH | [419] | True | non | 4 | 0.6467 |

### 8. Chunk textuel non pertinent préféré par le reranker

Premier chunk sans tableau, hors des pages de référence, retenu dans le top 10 : rang RRF 6 ; rang après reranking 3 ; score du reranker 0.8529.

#### Chunk préféré : `BNP_Paribas-2025-00703`

Société : BNP Paribas ; pages : [170] ; `has_table` : False ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
résultat des activités d’assurance et du résultat financier. Le résultat
des activités d’assurance correspond aux revenus des prestations
des services des contrats d’assurance nets des charges afférentes à
ces derniers. Le résultat financier correspond aux produits nets des
placements liés aux activités d’assurance compensés des produits ou
charges financiers afférents aux contrats d’assurance.
Le produit net des activités d’assurance est en baisse de - 13
millions d’euros par rapport à 2024, et s’élève à 2 383 millions
d’euros en 2025.
PRODUITS ET CHARGES DES AUTRES ACTIVITÉS
Ce poste comprend, entre autres, les produits nets des immeubles de
placement, des immobilisations en location simple et des activités
de promotion immobilière. Les produits et charges des autres
activités ont baissé de - 0,5 %, passant de 4 377 millions en 2024 à
4 357 millions d’euros en 2025.
Ce poste regroupe tous les éléments de résultat afférents aux
instruments financiers gérés au sein du portefeuille de transaction,
aux instruments financiers que le Groupe a désignés comme
évaluables en valeur de marché par résultat sur option et aux titres
de dette non détenus à des fins de transaction dont les
caractéristiques ne permettent pas une comptabilisation au coût
amorti ou en valeur de marché par capitaux propres (à l’exception
des produits et charges d’intérêts relatifs à ces deux dernières
catégories, qui apparaissent dans la rubrique « Marge d’intérêts »,
ainsi qu’il est décrit ci‑dessus). Il couvre également les résultats liés
aux titres de capitaux propres non détenus à des fins de transaction
pour lesquels l’option de comptabilisation en valeur de marché par
````

Contexte enrichi exact (`data/contexts.jsonl`, champ `context`) :

````text
Chapitre « Activités et éléments de l’année 2025 » : Compte de résultat : description des agrégats et commentaire financier sur les produits nets des activités d'assurance, les produits et charges des autres activités et les gains nets sur instruments financiers en valeur de marché par résultat.
````

Longueurs :

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 381
- Chunk, texte complet sans tokens spéciaux : 381 (multilingual-e5-small) ; 381 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 65 (multilingual-e5-small) ; 65 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 446 (multilingual-e5-small) ; 446 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 410 (limite 512)

---

## Exemple 14 : Chunk tabulaire pertinent mais écarté par le reranker

### 1. Identification

- Société : Safran
- Page(s) du chunk : [73] (page de départ : 73)
- Identifiant du chunk : `Safran-2025-00244`
- Rapport extrait : `data/extracted/safran_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 73, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `Safran-2025-00242`, `Safran-2025-00243`, `Safran-2025-00244`, `Safran-2025-00245`

````text
|Col1|Col2|Col3|Équipements|Col5|Aircraft|Col7|Holding|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||**Propulsion**|**Propulsion**|**et défense**|**et défense**|**Interiors**|**Interiors**|**et autres**|**et autres**|**Total**|**Total**|
|_(en millions d’euros)_|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|
|Chiffre d’affaires|13 652|15 668|10 618|12 302|3 037|3 349|10|10|27 317|31 329|
|Résultat opérationnel courant|2 819|3 600|1 298|1 565|27|108|(25)|(76)|4 119|5 197|
|Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718|
|Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921|
|Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)|
|Recherche et développement|||||||||||
|R&D autofinancée|(644)|(676)|(511)|(569)|(193)|(167)|N/A|N/A|(1 348)|(1 412)|
|_% du chiffre d’affaires_|_4,7 %_|_4,3 %_|_4,8 %_|_4,6 %_|_6,4 %_|_5,0 %_|_N/A_|_N/A_|_4,9 %_|_4,5 %_|
|Crédit d’impôt recherche (CIR)|74|70|99|101|5|6|N/A|N/A|178|177|
|R&D autofinancée après CIR|(570)|(606)|(412)|(468)|(188)|(161)|N/A|N/A|(1 170)|(1 235)|
|Dépenses capitalisées|110|105|121|154|94|85|N/A|N/A|325|344|
|Amortissements|||||||||||
|et dépréciations R&D|(123)|(123)|(112)|(116)|(48)|(50)|N/A|N/A|(283)|(289)|
|Impact résultat opérationnel|(583)|(624)|(403)|(430)|(142)|(126)|N/A|N/A|(1 128)|(1 180)|
|_% du chiffre d’affaires_|_4,3 %_|_4,0 %_|_3,8 %_|_3,5 %_|_4,7 %_|_3,8 %_|_N/A_|_N/A_|_4,1 %_|_3,8 %_|
|Effectifs(3)|29 782|32 407|48 846|55 292|16 644|18 188|4 092|4 648|99 364|110 535|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|Recherche et développement|||||||||||
|R&D autofinancée|(644)|(676)|(511)|(569)|(193)|(167)|N/A|N/A|(1 348)|(1 412)|
|_% du chiffre d’affaires_|_4,7 %_|_4,3 %_|_4,8 %_|_4,6 %_|_6,4 %_|_5,0 %_|_N/A_|_N/A_|_4,9 %_|_4,5 %_|
|Crédit d’impôt recherche (CIR)|74|70|99|101|5|6|N/A|N/A|178|177|
|R&D autofinancée après CIR|(570)|(606)|(412)|(468)|(188)|(161)|N/A|N/A|(1 170)|(1 235)|
|Dépenses capitalisées|110|105|121|154|94|85|N/A|N/A|325|344|
|Amortissements|||||||||||
|et dépréciations R&D|(123)|(123)|(112)|(116)|(48)|(50)|N/A|N/A|(283)|(289)|
|Impact résultat opérationnel|(583)|(624)|(403)|(430)|(142)|(126)|N/A|N/A|(1 128)|(1 180)|
````

### 4. Contexte enrichi exact

````text
Chapitre « Présentation générale du Groupe » : volet Recherche et développement du tableau des chiffres clés en données ajustées par activité, consacré aux dépenses autofinancées, au crédit d’impôt recherche, à la capitalisation et à l’impact sur le résultat opérationnel.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 2 avant, 1 après.

#### Chunk précédent du même tableau (n_tokens 361) : `Safran-2025-00242`

Société : Safran ; pages : [73] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
acomptes et du rythme de paiement des États clients.
◼taux couvert EUR/USD de 1,12.
Éléments d’attention  : capacités de production de la chaîne
d’approvisionnement.
À partir de 2026, Safran Ventilation Systems, leader de la
ventilation haute performance pour l'aéronautique et la défense,
sera transféré de la branche Aircraft Interiors vers la branche
Équipements & Défense afin de renforcer les synergies avec les
activités de génération de puissance. Cette activité représente
un chiffre d’affaires inférieur à 200 millions d’euros.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
71
|Col1|Col2|Col3|Équipements|Col5|Aircraft|Col7|Holding|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||**Propulsion**|**Propulsion**|**et défense**|**et défense**|**Interiors**|**Interiors**|**et autres**|**et autres**|**Total**|**Total**|
|_(en millions d’euros)_|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|
|Chiffre d’affaires|13 652|15 668|10 618|12 302|3 037|3 349|10|10|27 317|31 329|
````

#### Chunk précédent du même tableau (n_tokens 333) : `Safran-2025-00243`

Société : Safran ; pages : [73] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|_(en millions d’euros)_|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|**2024**|**2025**|
|Chiffre d’affaires|13 652|15 668|10 618|12 302|3 037|3 349|10|10|27 317|31 329|
|Résultat opérationnel courant|2 819|3 600|1 298|1 565|27|108|(25)|(76)|4 119|5 197|
|Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718|
|Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921|
|Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)|
|Recherche et développement|||||||||||
|R&D autofinancée|(644)|(676)|(511)|(569)|(193)|(167)|N/A|N/A|(1 348)|(1 412)|
````

#### Chunk suivant du même tableau (n_tokens 389) : `Safran-2025-00245`

Société : Safran ; pages : [73, 74] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
|et dépréciations R&D|(123)|(123)|(112)|(116)|(48)|(50)|N/A|N/A|(283)|(289)|
|Impact résultat opérationnel|(583)|(624)|(403)|(430)|(142)|(126)|N/A|N/A|(1 128)|(1 180)|
|_% du chiffre d’affaires_|_4,3 %_|_4,0 %_|_3,8 %_|_3,5 %_|_4,7 %_|_3,8 %_|_N/A_|_N/A_|_4,1 %_|_3,8 %_|
|Effectifs(3)|29 782|32 407|48 846|55 292|16 644|18 188|4 092|4 648|99 364|110 535|
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
1.5.5
Feuille de route et ambitions à moyen terme
Feuille de route
Cf. § 1.1.5 Priorités stratégiques.
Ambitions moyen terme
●Équipements & Défense (nouveau périmètre) : environ 15 %
en 2028e (contre environ 15 % auparavant),
●Aircraft Interiors (nouveau périmètre)  : entre 7 et 9  % en
2028e (contre environ 10 % auparavant) ;
◼la génération de cash-flow libre cumulé sur la période 2024-2028e
devrait atteindre environ 21 milliards d’euros (contre 15-17 milliards
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 353
- Chunk, texte complet sans tokens spéciaux : 353 (multilingual-e5-small) ; 353 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 64 (multilingual-e5-small) ; 64 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 417 (multilingual-e5-small) ; 417 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 380 (limite 512)

### 7. Question associée et classement

- Question `u-saf-08` (tableau) : Comment se répartissent les dépenses de R&D autofinancées entre les différentes divisions en 2025 ?
- Société de la question : Safran ; société détectée dans la question (filtre) : aucune
- Pages de référence (faits requis) : [73]
- Valeurs requises présentes dans le texte du chunk : ['676', '569', '167']
- Ce chunk : rang RRF 6 ; rang après reranking non retenu dans le top 10 ; score du reranker 0.1750

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Safran-2025-00200` | Safran | [64] | False | non | 3 | 0.9606 |
| 2 | `Safran-2025-00203` | Safran | [64, 65] | True | non | 2 | 0.9590 |
| 3 | `Safran-2025-01366` | Safran | [377] | False | non | 1 | 0.9236 |
| 4 | `Safran-2025-00199` | Safran | [63, 64] | False | non | 17 | 0.8375 |
| 5 | `Schneider_Electric-2025-02202` | Schneider Electric | [506] | False | non | 5 | 0.8073 |
| 6 | `Schneider_Electric-2025-00061` | Schneider Electric | [23] | False | non | 4 | 0.6449 |
| 7 | `Schneider_Electric-2025-00646` | Schneider Electric | [177, 178] | False | non | 15 | 0.3320 |
| 8 | `Safran-2025-00204` | Safran | [64, 65] | True | non | 9 | 0.2890 |
| 9 | `Safran-2025-00733` | Safran | [210] | False | non | 10 | 0.2627 |
| 10 | `Schneider_Electric-2025-02205` | Schneider Electric | [506, 507] | True | non | 13 | 0.2241 |

### 8. Chunk textuel non pertinent préféré par le reranker

Premier chunk sans tableau, hors des pages de référence, retenu dans le top 10 : rang RRF 3 ; rang après reranking 1 ; score du reranker 0.9606.

#### Chunk préféré : `Safran-2025-00200`

Société : Safran ; pages : [64] ; `has_table` : False ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
et
technologie
(R&T)
autofinancées pour 724 millions d’euros (671 millions d’euros
en 2024) principalement dédiées à la réduction de l’impact
environnemental des produits Safran.
Pour 2025, les dépenses de R&D autofinancées  (1) avant Crédit
d’impôt recherche s’établissent à 1 412 millions d’euros, en hausse
de 64 millions d’euros et comprennent :
L’impact sur le résultat opérationnel courant de la R&D comptabilisée en charges est de 1 179 millions d’euros (1 128 millions d’euros en
2024), avec à la fois une augmentation des dépenses de R&D activées et l’amortissement associé, et représente 3,8  % du chiffre
d’affaires (4,1 % du chiffre d’affaires en 2024).
1.3.2
Investissements industriels
1.3.2.1
Politique industrielle et transformation digitale
Safran s’est imposé comme une référence industrielle reconnue et
un acteur majeur dans ses domaines de compétence : aéronautique,
espace et défense.
La très forte impulsion donnée à l’inspection numérique aidée
par de l’intelligence artificielle a permis, en 2025, de déployer
plus de 25 projets d’inspection numérique dans les sites
industriels du Groupe, dont six utilisent un algorithme construit
par la filiale Safran.AI.
Continuant sur la lancée des précédentes années, les
déploiements se sont poursuivis dans 120  sites prioritaires,
permettant de numériser le pilotage des actions du quotidien,
des activités d’Assurance Qualité et de suivi des outillages.
En 2025, les sociétés du Groupe ont appliqué les diagnostics 4.0
à l’occasion de 80 chantiers supplémentaires.
````

Contexte enrichi exact (`data/contexts.jsonl`, champ `context`) :

````text
Présentation générale du Groupe, Investissements, Recherche et développement et Investissements industriels. Commentaire financier sur la R&D autofinancée et son impact sur le résultat opérationnel courant, puis présentation des actions de politique industrielle et de transformation digitale.
````

Longueurs :

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 383
- Chunk, texte complet sans tokens spéciaux : 383 (multilingual-e5-small) ; 383 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 56 (multilingual-e5-small) ; 56 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 439 (multilingual-e5-small) ; 439 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 410 (limite 512)

---

## Exemple 15 : Chunk tabulaire pertinent mais écarté par le reranker

### 1. Identification

- Société : LVMH
- Page(s) du chunk : [63] (page de départ : 63)
- Identifiant du chunk : `LVMH-2025-00218`
- Rapport extrait : `data/extracted/lvmh_2025.jsonl`

### 2. Tableau(x) original(aux) extrait(s) du PDF avant chunking

Page 63, tableau d'indice 0 (`tables[0]`) ; chunks qui en contiennent des lignes : `LVMH-2025-00217`, `LVMH-2025-00218`

````text
|Col1|2025|2024 (c)|Objectif (année)|
|---|---|---|---|
|Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)|
|Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(baseline_ 2023)<br>Part des énergies renouvelables et bas carbone(b)|- 4,3 %<br>- 15,8 %<br>75 %|- 13,3 %<br>- 4,0 %<br>70 %|- 27 % (2030)<br>- 23 % (2030)<br>100 % (2026)|
|Part des boutiques éclairées entièrement en LED|91 %|87 %|100 % (2026)|
````

### 3. Contenu exact du chunk après chunking

Identique au champ `chunk` de l'index `cac40_bgem3` : oui

````text
|Col1|2025|2024 (c)|Objectif (année)|
|---|---|---|---|
|Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)|
|Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(baseline_ 2023)<br>Part des énergies renouvelables et bas carbone(b)|- 4,3 %<br>- 15,8 %<br>75 %|- 13,3 %<br>- 4,0 %<br>70 %|- 27 % (2030)<br>- 23 % (2030)<br>100 % (2026)|
|Part des boutiques éclairées entièrement en LED|91 %|87 %|100 % (2026)|
````

### 4. Contexte enrichi exact

````text
Tableau de synthèse des résultats LIFE 360 Climat, comparant les indicateurs de décarbonation et d’énergie aux objectifs.
````

### 5. Chunks précédent et suivant du même tableau

Tous les chunks qui contiennent des lignes des mêmes tableaux, dans l'ordre de `data/chunks.jsonl` : 1 avant, 0 après.

#### Chunk précédent du même tableau (n_tokens 292) : `LVMH-2025-00217`

Société : LVMH ; pages : [63] ; `has_table` : True ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
Synthèse des résultats LIFE 360 Biodiversité (dont eau)
Les résultats 2025 des certifications des matières premières stratégiques figurent au §5 Biodiversité et écosystèmes (LIFE 360 Biodiversité).
Synthèse des résultats LIFE 360 Circularité Créative
61
Document d’enregistrement universel 2025
|Col1|2025|2024 (c)|Objectif (année)|
|---|---|---|---|
|Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)|
|Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(baseline_ 2023)<br>Part des énergies renouvelables et bas carbone(b)|- 4,3 %<br>- 15,8 %<br>75 %|- 13,3 %<br>- 4,0 %<br>70 %|- 27 % (2030)<br>- 23 % (2030)<br>100 % (2026)|
|Part des boutiques éclairées entièrement en LED|91 %|87 %|100 % (2026)|
````

### 6. Longueurs en tokens

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 222
- Chunk, texte complet sans tokens spéciaux : 222 (multilingual-e5-small) ; 222 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 29 (multilingual-e5-small) ; 29 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 251 (multilingual-e5-small) ; 251 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 267 (limite 512)

### 7. Question associée et classement

- Question `u-lvmh-10` (tableau) : Quels sont les résultats obtenus en 2025 concernant la réduction des émissions de GES des scopes 1 et 2 et du scope 3, et quels sont les objectifs correspondants pour 2030 ?
- Société de la question : LVMH ; société détectée dans la question (filtre) : aucune
- Pages de référence (faits requis) : [63]
- Valeurs requises présentes dans le texte du chunk : ['37', '68', '4.3', '27', '15.8', '23']
- Ce chunk : rang RRF 7 ; rang après reranking non retenu dans le top 10 ; score du reranker 0.9846

Top 10 transmis au générateur (ordre après reranking) :

| Rang | Chunk | Société | Pages | Tableau | Sur une page de référence | Rang RRF | Score |
|---|---|---|---|---|---|---|---|
| 1 | `Schneider_Electric-2025-00417` | Schneider Electric | [129, 130] | False | non | 5 | 0.9990 |
| 2 | `Schneider_Electric-2025-00413` | Schneider Electric | [128] | False | non | 10 | 0.9988 |
| 3 | `TotalEnergies-2025-01729` | TotalEnergies | [347] | False | non | 3 | 0.9982 |
| 4 | `Schneider_Electric-2025-01528` | Schneider Electric | [346] | False | non | 16 | 0.9979 |
| 5 | `Schneider_Electric-2025-00521` | Schneider Electric | [149, 150] | True | non | 6 | 0.9976 |
| 6 | `TotalEnergies-2025-01730` | TotalEnergies | [347] | False | non | 13 | 0.9970 |
| 7 | `Schneider_Electric-2025-00419` | Schneider Electric | [130] | False | non | 11 | 0.9965 |
| 8 | `Schneider_Electric-2025-00522` | Schneider Electric | [150] | False | non | 20 | 0.9960 |
| 9 | `TotalEnergies-2025-01365` | TotalEnergies | [280] | True | non | 14 | 0.9956 |
| 10 | `TotalEnergies-2025-01367` | TotalEnergies | [280] | True | non | 1 | 0.9956 |

### 8. Chunk textuel non pertinent préféré par le reranker

Premier chunk sans tableau, hors des pages de référence, retenu dans le top 10 : rang RRF 5 ; rang après reranking 1 ; score du reranker 0.9990.

#### Chunk préféré : `Schneider_Electric-2025-00417`

Société : Schneider Electric ; pages : [129, 130] ; `has_table` : False ; identique au champ `chunk` de l'index `cac40_bgem3` : oui

Contenu exact du chunk (`data/chunks.jsonl`, champ `text`) :

````text
• Réduire les émissions du Scope 3 de 25 % en absolu par rapport à 2021
Ambition 2030
• Être Net-Zéro sur l'ensemble de la chaîne de valeur
• Réduire l'ensemble des émissions de 90 % en absolu par rapport à 2021, et
neutraliser les émissions résiduelles grâce à l'absorption carbone
Note : les programmes sont alloués aux catégories dans lesquelles ils ont l'inﬂuence la plus marquée, mais certains peuvent avoir un impact sur plusieurs catégories (p.
ex. l'excellence en circularité et en durabilité a un impact sur les émissions de GES tant en amont qu'en aval de la chaîne de valeur).
129
se.com
Schneider Electric
Chapitre 2 – Développement durable
2.2 États de durabilité
Progrès réalisés
Réduction des
émissions de GES
du Scope 3 amont
par rapport à 2021
Fournisseurs
Scope 3
amont
(market-
based)
-7 %
Depuis 2021, les émissions provenant des Scopes 1 et 2 ont
baissé de -57 % en valeur absolue en approche market-based, par
rapport à une cible de -76 % d’ici 2030. Cela correspond à une
baisse de -82 % depuis 2017. Les émissions du Scope 3 ont quant
à elles été réduites de -12 % en valeur absolue, par rapport à une
cible de -25 % d’ici 2030.
Scope 3 amont : 7,6 MtCO2eq en 2025
13 % de l’empreinte carbone totale
Plus précisément, les émissions market-based des Scopes 1 et 2
ont baissé de -14 % en 2025 par rapport à 2024. La réduction
depuis 2021 est principalement due aux initiatives d’efficacité
énergétique, à l’électrification des sites et de la ﬂotte de véhicules
````

Contexte enrichi exact (`data/contexts.jsonl`, champ `context`) :

````text
Chapitre 2 – Développement durable. États de durabilité, stratégie climatique : fin de la présentation des ambitions Net-Zéro et début de la section Progrès réalisés, avec commentaires et indicateurs de réduction des émissions des opérations et de la chaîne de valeur.
````

Longueurs :

- `n_tokens` stocké dans `data/chunks.jsonl` (multilingual-e5-small, somme des unités, valeur utilisée au chunking) : 400
- Chunk, texte complet sans tokens spéciaux : 400 (multilingual-e5-small) ; 400 (bge-reranker-v2-m3 / BGE-M3)
- Contexte enrichi, sans tokens spéciaux : 61 (multilingual-e5-small) ; 61 (bge-reranker-v2-m3 / BGE-M3)
- Contexte + ligne vide + chunk (format du texte de l'index ctx) : 461 (multilingual-e5-small) ; 461 (bge-reranker-v2-m3 / BGE-M3)
- Paire (question, chunk) telle que lue par le reranker, avec tokens spéciaux : 445 (limite 512)
