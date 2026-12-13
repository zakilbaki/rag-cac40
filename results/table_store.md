# Parent Store des tableaux et chunker tabulaire (préparation, sans index ni embedding)

Source : les tableaux de `data/extracted` (PyMuPDF `lines_strict`), version `store-v1`. Données dans `data/tables/` (hors git). Code : `src/table_store.py`. Aucun embedding, aucun index, aucun appel.

## Chiffres

- Tableaux parents : **2420** (Schneider Electric 401, TotalEnergies 605, LVMH 464, BNP Paribas 594, Safran 356).
- Géométrie retrouvée dans le PDF (Markdown refait identique) : 2420 / 2420 ; titre identifié : 1236 ; unités trouvées : 1211 ; périodes trouvées : 1499.
- Nouveaux chunks tabulaires (fragments) : **5968** ; tableaux en un seul fragment : 1307 ; en plusieurs : 1113 (maximum 42 fragments).
- Longueur en tokens (tokenizer e5, comme les chunks actuels) : médiane 360, P90 404, P99 1239, max 8806 ; total 2080536 tokens.

| tokens | 0–50 | 50–100 | 100–200 | 200–300 | 300–400 | 400–512 | 512–… |
|---|---|---|---|---|---|---|---|
| fragments | 8 | 172 | 852 | 843 | 3486 | 257 | 350 |

- Au-dessus du budget de 400 tokens : 606 fragments, dont 601 formés d'une seule ligne trop longue (impossible à couper sans casser la ligne) ; en-tête de plus de 200 tokens : 133 tableaux (souvent du texte pivoté mal lu par PyMuPDF). Ces cas sont signalés dans `flag`.
- Tableaux multipages associés : **70 groupes**, 181 tableaux (suites avec en-tête répété dans le PDF : 105, sans en-tête, en-tête emprunté : 6).
- Structures ambiguës : **575** (en-tête qui ressemble à une donnée 479, en-tête coupé sur plusieurs colonnes 82, nombre de cellules irrégulier 11, aucune ligne de données 3) ; elles sont gardées, fragmentées ligne à ligne et signalées.
- Futurs embeddings nécessaires : **5968** (un par fragment ; les parents ne sont pas encodés), contre 6 313 chunks avec tableau aujourd'hui.

## Exemples de reconstruction et de récupération

### `safran_2025-p0064-t0`

Société Safran, document `safran_2025`, pages [64], titre : — ; unités : millions d’euros, (en millions d’euros) ; périodes : 2024, 2025 ; structure : ok ; groupe : safran_2025-p0064-t0.

`Store.fragments('safran_2025-p0064-t0')` : 1 fragment(s) ; `safran_2025-p0064-t0-f0` lignes 2–11, 297 tokens.
`Store.parent_of('safran_2025-p0064-t0-f0')['table_id']` = `safran_2025-p0064-t0` ; `Store.group('safran_2025-p0064-t0')` : 1 tableau(x).

Dernier fragment (`safran_2025-p0064-t0-f0`) :

````text
Safran (page 64)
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

### `schneider_2025-p0022-t0`

Société Schneider Electric, document `schneider_2025`, pages [22], titre : Résultat net en baisse de -2 % ; unités : En millions d’euros ; périodes : 2024, 2025 ; structure : ok ; groupe : schneider_2025-p0022-t0.

`Store.fragments('schneider_2025-p0022-t0')` : 4 fragment(s) ; `schneider_2025-p0022-t0-f0` lignes 2–5, 388 tokens ; `schneider_2025-p0022-t0-f1` lignes 6–7, 268 tokens, en-tête répété ; `schneider_2025-p0022-t0-f2` lignes 8–10, 378 tokens, en-tête répété ; `schneider_2025-p0022-t0-f3` lignes 11–11, 147 tokens, en-tête répété.
`Store.parent_of('schneider_2025-p0022-t0-f3')['table_id']` = `schneider_2025-p0022-t0` ; `Store.group('schneider_2025-p0022-t0')` : 1 tableau(x).

Dernier fragment (`schneider_2025-p0022-t0-f3`) :

````text
Schneider Electric — Résultat net en baisse de -2 % (page 22)
|En millions d’euros|2024|2025|Commentaires|
|---|---|---|---|
|**Résultat net ajusté**<br>**(part du Groupe)**|**4** **664**|**4 829**|Le résultat net ajusté s’élève à 4 829 millions d’euros en 2025, soit une<br>hausse de +4 % par rapport à 2024, sous l’effet défavorable lié aux devises ;<br>en hausse de +14 % à taux de change constants.|
````

### `totalenergies_2025-p0172-t0`

Société TotalEnergies, document `totalenergies_2025`, pages [172], titre : Plan de vigilance ; unités : — ; périodes : 2025, 2024, 2023 ; structure : en-tête qui ressemble à une donnée ; groupe : totalenergies_2025-p0171-t2 → totalenergies_2025-p0172-t0.

`Store.fragments('totalenergies_2025-p0172-t0')` : 1 fragment(s) ; `totalenergies_2025-p0172-t0-f0` lignes 0–7, 228 tokens, en-tête répété, structure ambiguë : en-tête qui ressemble à une donnée.
`Store.parent_of('totalenergies_2025-p0172-t0-f0')['table_id']` = `totalenergies_2025-p0172-t0` ; `Store.group('totalenergies_2025-p0172-t0')` : 2 tableau(x).

Dernier fragment (`totalenergies_2025-p0172-t0-f0`) :

````text
TotalEnergies — Plan de vigilance (page 172)
|Indicateurs sécurité|2025|2024|2023|
|---|---|---|---|
|Indicateurs sécurité<br>LTIR(c) : nombre d’accidents du travail<br>avec arrêt par million d’heures travaillées<br>– Tous personnels|2025<br>0,36|2024<br>0,35|2023<br>0,40|
|Personnel de la Compagnie|0,36|0,33|0,42|
|Personnel d’entreprises extérieures|0,36|0,39|0,38|
|**LTIS(d) : nombre de jours d’arrêt par**||||
|**accident du travail avec arrêt par million**||||
|**d’heures travaillées –**||||
|**Tous personnels**|**16**|**15**|**12**|
````

### `schneider_2025-p0134-t0`

Société Schneider Electric, document `schneider_2025`, pages [134], titre : 2.2 États de durabilité ; unités : — ; périodes : — ; structure : ok ; groupe : schneider_2025-p0133-t0 → schneider_2025-p0134-t0.

`Store.fragments('schneider_2025-p0134-t0')` : 1 fragment(s) ; `schneider_2025-p0134-t0-f0` lignes 2–6, 298 tokens.
`Store.parent_of('schneider_2025-p0134-t0-f0')['table_id']` = `schneider_2025-p0134-t0` ; `Store.group('schneider_2025-p0134-t0')` : 2 tableau(x).

Dernier fragment (`schneider_2025-p0134-t0-f0`) :

````text
Schneider Electric — 2.2 États de durabilité (page 134)
|Nature du risque|Description|Résultats de l’évaluation|Mesures de gestion des risques|
|---|---|---|---|
|**Risques physiques**|**Risques physiques**|||
|refroidissement, et des plans d’action sur<br>l’utilisation de l’eau et les taux de|refroidissement, et des plans d’action sur<br>l’utilisation de l’eau et les taux de|Les profils de risque de chaque site<br>sont ensuite régulièrement mis à jour à||
|recyclage sur site, ce qui réduit sa<br>dépendance à l’égard des|recyclage sur site, ce qui réduit sa<br>dépendance à l’égard des|la suite des audits sur site (60 à 80<br>audits sont réalisés chaque année), et||
|approvisionnements externes dans les|approvisionnements externes dans les|des recommandations de mesures||
|régions soumise à un stress hydrique.|régions soumise à un stress hydrique.|d’adaptation sont faites pour atténuer et<br>s’adapter aux risques identifiés.||
````

### `schneider_2025-p0003-t0`

Société Schneider Electric, document `schneider_2025`, pages [3], titre : Rapport intégré ; unités : — ; périodes : — ; structure : en-tête qui ressemble à une donnée ; groupe : schneider_2025-p0003-t0.

`Store.fragments('schneider_2025-p0003-t0')` : 1 fragment(s) ; `schneider_2025-p0003-t0-f0` lignes 2–8, 196 tokens, structure ambiguë : en-tête qui ressemble à une donnée.
`Store.parent_of('schneider_2025-p0003-t0-f0')['table_id']` = `schneider_2025-p0003-t0` ; `Store.group('schneider_2025-p0003-t0')` : 1 tableau(x).

Dernier fragment (`schneider_2025-p0003-t0-f0`) :

````text
Schneider Electric — Rapport intégré (page 3)
|Rapport intégré À propos de Schneider|6|
|---|---|
|À propos de Schneider<br>Advancing Energy Techology<br>Notre modèle économique<br>Les marchés finaux que nous desservons|6<br>8<br>10<br>12|
|Message du Président du Conseil d’administration|16|
|Message du Directeur général<br>Entretien avec la Directrice générale Finances|17<br>18|
|Points principaux de la performance financière|19|
|Perspectives et objectifs<br>Principales réalisations en 2025|25<br>26|
|Gouvernance<br>Accélérer le développement durable pour tous|28<br>34|
|Partager une valeur durable avec nos parties prenantes|40|
````

## Limites

- Titre : ligne juste au-dessus du tableau dans le PDF, à 40 points au plus ; pas toujours un vrai titre.
- Association multipage : seulement page suivante, même nombre de colonnes, tableau en bas puis en haut de page, et en-tête identique ou suite commençant par des valeurs ; d'autres suites réelles restent séparées.
- Un tableau dont PyMuPDF a mal lu la structure reste mal lu : le Markdown original est gardé tel quel.
- Les fragments ne sont pas encore indexés ; la représentation à indexer (Markdown, C...) reste à choisir.
