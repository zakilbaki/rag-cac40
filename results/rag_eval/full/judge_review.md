# Relecture humaine de 30 jugements

Tirage stratifié, graine 0 (`eval/rag_eval.py`, `select_review`). Juge `gemini-3.1-flash-lite`, prompt v2.
Chaque verdict du juge a deux cases : **oui** (d'accord) ou **non** (pas d'accord). Cocher une seule case avec `x`. Les verdicts sont rangés par métrique (Correctness, Faithfulness, Citations) : l'accord est calculé séparément pour chacune avec `python -m eval.rag_eval --run full --all --phases agreement`. Sous 85 % d'accord, la métrique reste indicative.
Rappel : Faithfulness et Citations se jugent **uniquement** avec les chunks transmis au générateur ; la Correctness se juge avec les faits et les preuves de référence.

## 1. bnp-05 (réponse correcte, BNP Paribas)

**Question** : Quel est le résultat brut d'exploitation du groupe BNP Paribas en 2025 ?

**Statut** `answer`. **Réponse** : Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros.

1. Le résultat brut d’exploitation du groupe BNP Paribas en 2025 s'élève à 19 849 millions d’euros. [sources : S1, S3, S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 154** (`BNP_Paribas-2025-00638`)

```text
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
```

**[S2] BNP Paribas | pages 156** (`BNP_Paribas-2025-00642`)

```text
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
3.2
Résultats par pôle/métier
CORPORATE AND INSTITUTIONAL BANKING (CIB)
GLOBAL BANKING
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
154
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|18 997|17 993|+ 5,6 %|
|Frais de gestion|(11 061)|(10 731)|+ 3,1 %|
|Résultat brut d’exploitation|7 936|7 261|+ 9,3 %|
|Coût du risque & autres|(452)|143|n.s.|
|Résultat d’exploitation|7 484|7 405|+ 1,1 %|
|QP du résultat net des sociétés mises en équivalence|20|17|+ 15,0 %|
|Autres éléments hors exploitation|3|(4)|n.s.|
|Résultat avant impôt|7 506|7 418|+ 1,2 %|
|Coefficient d’exploitation|58,2 %|59,6 %|- 1,4 pt|
|Fonds propres alloués _(Md€, sur la période cumulée)_|35,3|35,5|- 0,5 %|
```

**[S3] BNP Paribas | pages 154, 155** (`BNP_Paribas-2025-00639`)

```text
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
```

**[S4] BNP Paribas | pages 161** (`BNP_Paribas-2025-00666`)

```text
Fonds propres alloués (Md€, sur la période cumulée)
10,7
10,7
+0,2%
MÉTIERS SPÉCIALISÉS – ARVAL & LEASING SOLUTIONS
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
159
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|5 154|4 950|+4,1%|
|Frais de gestion|-2 568|-2 572|-0,1%|
|Résultat brut d’exploitation|2 586|2 378|+8,7%|
|Coût du risque|-1 543|-1 499|+2,9%|
|Autres charges nettes pour risque sur instruments financiers|-100|0|n.s.|
|Résultat d’exploitation|943|879|+7,3%|
|QP du résultat net des sociétés mises en équivalence|27|36|-23,4%|
|Autres éléments hors exploitation|-3|0|n.s.|
|Résultat avant impôt|968|914|+5,8%|
|Coefficient d’exploitation|49,8%|52,0%|-2,1 pt|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|10,7|10,7|+0,2%|
```

**[S5] BNP Paribas | pages 106** (`BNP_Paribas-2025-00432`)

```text
Arval dans le monde d’ici fin 2026.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
104
|2024 2025<br>Directeurs Généraux délégués – MM. Yann GÉRARDIN et Thierry LABORDE|Col2|Variation|Application à 18,75 %<br>de la rémunération<br>variable annuelle cible|
|---|---|---|---|
|Groupe||||
|Bénéfice net par action|9,57<br>10,29|7,55 %|20,17 %|
|Résultat brut d’exploitation|Budget 2025<br> : 20 060 M€<br>Réalisé : 19 849 M€<br>(1)|- 1,05 %|18,55 %|
|Périmètre de responsabilité – CIB||||
|Résultat net avant impôt|7 418 M€<br>7 506 M€<br>(2)|1,19 %|18,97 %|
|Résultat brut d’exploitation|Budget 2025<br> : 7 705 M€<br>Réalisé : 7 936 M€<br>(1)|3,00 %|19,31 %|
|Périmètre de responsabilité – CPBS||||
|Résultat net avant impôt|7 034 M€<br>7 812 M€<br>(2)|11,06 %|20,82 %|
|Résultat brut d’exploitation|Budget 2025<br> : 10 992 M€<br>Réalisé : 11 031 M€<br>(1)|0,36 %|18,82 %|
```

**[S6] BNP Paribas | pages 156, 157** (`BNP_Paribas-2025-00644`)

```text
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|6 244|6 276|- 0,5 %|
|Frais de gestion|(2 919)|(2 921)|- 0,1 %|
|Résultat brut d’exploitation|3 324|3 355|- 0,9 %|
|Coût du risque & autres|(229)|171|n.s.|
|Résultat d’exploitation|3 096|3 526|- 12,2 %|
|QP du résultat net des sociétés mises en équivalence|6|6|- 3,0 %|
|Autres éléments hors exploitation|1|0|n.s.|
|Résultat avant impôt|3 102|3 532|- 12,2 %|
|Coefficient d’exploitation|46,8 %|46,5 %|+ 0,3 pt|
|Fonds propres alloués_(Md€, sur la période cumulée)_|17,4|18,0|- 3,4 %|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
GLOBAL MARKETS
SECURITIES SERVICES
Fonds propres alloués (Md€, sur la période cumulée)
1,7
1,5
+ 8,8 %
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
155
```

**[S7] BNP Paribas | pages 157, 158** (`BNP_Paribas-2025-00647`)

```text
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|3 185|2 946|+ 8,1 %|
|Frais de gestion|(2 190)|(2 161)|+ 1,3 %|
|Résultat brut d’exploitation|996|785|+ 26,9 %|
|Coût du risque & autres|0|0|n.s.|
|Résultat d’exploitation|995|785|+ 26,8 %|
|QP du résultat net des sociétés mises en équivalence|9|9|+ 3,4 %|
|Autres éléments hors exploitation|0|(3)|n.s.|
|Résultat avant impôt|1 005|791|+ 27,0 %|
|Coefficient d’exploitation|68,7 %|73,4 %|- 4,7 pt|
|Fonds propres alloués _(Md€, sur la période cumulée)_|1,7|1,5|+ 8,8 %|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
COMMERCIAL, PERSONAL BANKING & SERVICES (CPBS)
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
BANQUE COMMERCIALE EN FRANCE (BCEF)
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
156
```

**[S8] BNP Paribas | pages 162** (`BNP_Paribas-2025-00671`)

```text
Fonds propres alloués (Md€, sur la période cumulée)
13,5
12,4
+ 8,8 %
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
160
|En millions d’euros 2025|2024|2025/2024|
|---|---|---|
|Produit net bancaire<br>1 075|1 073|+ 0,2 %|
|Frais de gestion<br>(693)|(733)|- 5,4 %|
|Résultat brut d’exploitation<br>382|341|+ 12,1 %|
|Coût du risque & autres<br>(97)|(102)|- 5,4 %|
|Résultat d’exploitation<br>286|239|+ 19,6 %|
|QP du résultat net des sociétés mises en équivalence<br>(5)|(9)|- 40,5 %|
|Autres éléments hors exploitation<br>(1)|13|n.s.|
|Résultat avant impôt<br>279|243|+ 14,9 %|
|Résultat attribuable à la GIP<br>(5)|(4)|+ 36,1 %|
|Résultat avant impôt des Nouveaux Métiers Digitaux & Personal Investors<br>274|239|+ 14,6 %|
|Coefficient d’exploitation<br>64,5 %|68,3 %|- 3,8 pt|
|Fonds propres alloués_ (Md€, sur la période cumulée_ _; incluant 2/3 de la Banque Privée)_<br>0,9|1,0|- 12,8 %|
```

**[S9] BNP Paribas | pages 190, 191** (`BNP_Paribas-2025-00779`)

```text
|En millions d’euros|2025|2024|
|---|---|---|
|BCEB (incluant 2/3 de la Banque Privée)|||
|Produit net bancaire|3 732|3 559|
|Frais de gestion|-2 584|-2 585|
|Résultat brut d’exploitation|1 147|974|
|Coût du risque et autres|-47|-21|
|Résultat d’exploitation|1 101|953|
|Quote‑part du résultat net des sociétés mises en équivalence|23|82|
|Autres éléments hors exploitation|1|5|
|Résultat avant impôt|1 125|1 040|
|Coefficient d’exploitation|69,2%|72,6%|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|8,7|8,6|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
189
```

**[S10] BNP Paribas | pages 179, 180** (`BNP_Paribas-2025-00738`)

```text
des plateformes, la rationalisation des gammes de fonds et les gains
d’efficacité opérationnelle.
Déployer à grande échelle la gestion active et accélérer le
développement des ETFs ;
■
PRODUITS ET SERVICES
De nouveaux produits et services sont régulièrement proposés aux clients de BNP  Paribas. Des informations sont disponibles sur les sites
internet du Groupe, notamment à travers des communiqués de presse accessibles via les sites internet : group.bnpparibas et invest.bnpparibas.
CROISSANCE EXTERNE ET PARTENARIATS
Il n’y a pas eu depuis le 5 février 2026, date de publication des résultats annuels 2025, d’événement significatif susceptible d’apparaître dans
cette section.
(1)
(2)
Trajectoire par rapport à 2025 pro‑forma, incluant 12M25 pour AXA IM, BNPP AM et REIM et excluant IPS Investments et Real Estate Services (Pro‑forma :  PNB : 2 761M€,
Charges d’exploitation : 2 003M€, Résultat avant impôt : 820M€)
Synergies au niveau du Groupe, avant impôt de coûts et de revenus, nets de coûts additionnels
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
177
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Perspectives
3.7
Perspectives
CONFIRMATION DE LA TRAJECTOIRE 2024‑2026
Fort de ses résultats en 2025 et du scenario de taux structurellement favorable, BNP Paribas confirme sa trajectoire 2024‑2026 en précisant les
objectifs suivants au niveau du Groupe :
ROTE 2026
: 12 % ;
■
(1)
Résultat net
: TCAM
supérieur à 7 % pour la période 2024‑2026 ;
■
(2)
(3)
```

</details>

**Preuves de référence** (pages du PDF) :

- bnp-05#1 : p154 : « …dans les métiers spécialisés). Ils sont en hausse de 16,5 % pour IPS (+ 1,1 %/2024 hors AXA IM). Le résultat brut d’exploitation du Groupe s’établit ainsi à 19 849 millions d’euros en 2025, en hausse de 6,5 % par rapport à 2024 (18 638 millions d’euros). Le PNB de CPBS est en hausse de 2,6 % à 26 717 millions d’euros. L… » ; p171 : « …0 193 millions d’euros en 2024 à 31 374 millions d’euros en 2025. RÉSULTAT BRUT D’EXPLOITATION Le résultat brut d’exploitation du Groupe augmente de + 6,5 % à 19 849 millions d’euros en 2025 (contre 18 638 millions d’euros en 2024), principalement en raison de la hausse du produit net bancaire (+ 4,9 %). COÛT DU RISQUE ET… »

### Correctness

- [ ] oui [ ] non — [bnp-05#1] (requis) Résultat brut d'exploitation de 19 849 millions d'euros — valeur : 19849 M€ — période : 2025 → **correct**, contexte : oui — Le résultat brut d'exploitation de 19 849 millions d'euros pour 2025 est explicitement mentionné dans les tableaux de résultats consolidés des extraits S1, S3 et S5.

### Faithfulness

- [ ] oui [ ] non — « Le résultat brut d’exploitation du groupe BNP Paribas en 2025 s'élève à 19 849 millions d’euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le résultat brut d’exploitation du groupe BNP Paribas en 2025 s'élève à 19 849 millions d’euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S3] → **inutile**
- [ ] oui [ ] non — affirmation 1, citation [S5] → **inutile**

## 2. lvmh-11 (réponse correcte, LVMH)

**Question** : Quel est le total des capitaux propres de LVMH fin 2025 ?

**Statut** `answer`. **Réponse** : Le total des capitaux propres de LVMH s'élève à 68,9 milliards d'euros à fin décembre 2025.

1. Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 325** (`LVMH-2025-01324`)

```text
Le total des capitaux propres s’élève à 68,9 milliards d’euros à
fin décembre 2025, en baisse de 0,3 milliard d’euros par rapport
à fin 2024. Le résultat de l’exercice, net des distributions de
dividendes, contribue positivement à cette évolution pour
4,3 milliards d’euros. À l’inverse, les achats nets d’actions LVMH,
notamment dans le cadre du programme de rachat d’actions conclu
en février 2025, et l’effet de l’évolution des parités monétaires,
en particulier celle du dollar US, ont respectivement un impact
négatif de 1,6 milliard d’euros et de 3,5 milliards d’euros.
Au 31 décembre 2025, en complément du montant de 13,5 milliards
d’euros de trésorerie, équivalents de trésorerie et placements
financiers, le Groupe dispose d’un montant de lignes de crédit
confirmées non tirées de 10,8 milliards d’euros. Ce dernier excède
l’encours des programmes de titres de créances négociables à
court terme (NEUCP et USCP), qui totalise 5,4 milliards d’euros
à fin décembre 2025.
3.
COMMENTAIRES SUR LA VARIATION DE TRÉSORERIE CONSOLIDÉE
(a) Le cash flow disponible d’exploitation est défini au niveau du tableau de variation de la trésorerie consolidée. Outre la variation de la trésorerie issue des opérations d’exploitation,
il inclut les investissements d’exploitation et les remboursements de dettes locatives, le Groupe considérant ces deux éléments comme constitutifs de la variation de trésorerie générée
par l’exploitation.
La capacité d’autofinancement de l’exercice s’élève à 24 941 millions
```

**[S2] LVMH | pages 324** (`LVMH-2025-01316`)

```text
(a) Les actifs et passifs destinés à être cédés concernent DFS, en lien avec la signature par LVMH en janvier 2026 de la cession d’une partie des activités.
Le total du bilan consolidé de LVMH à fin décembre 2025 s’élève
à 142,0 milliards d’euros, en baisse de 7,2 milliards d’euros par
rapport au 31 décembre 2024.
Les stocks diminuent de 1,0 milliard d’euros principalement
sous l’effet négatif de la variation des cours de change sur la
période de 1,3 milliard d’euros. Les augmentations de stocks,
en lien avec l’activité, sont de 0,5 milliard d’euros y compris la
variation nette des provisions pour dépréciation. Voir également
les Commentaires sur la variation de trésorerie consolidée.
Les autres actifs courants sont en baisse de 0,2 milliard d’euros
pour s’établir à 13,9 milliards d’euros. L’appréciation de la valeur
de marché des placements financiers pour 0,8 milliard d’euros
et celle des instruments dérivés pour 0,4 milliard d’euros ont
été compensées par la baisse de 0,6 milliard d’euros des créances
fiscales et par celle des créances clients pour 0,4 milliard d’euros.
Les immobilisations incorporelles s’établissent à 41,4 milliards
d’euros, soit une baisse de 5,1 milliards d’euros par rapport à
fin 2024. Cette variation est imputable à l’évolution des cours
de change pour 2,2 milliards d’euros, notamment du fait de
l’évolution de la parité du dollar US contre euro sur la période,
au reclassement de l’enseigne DFS pour 1,5 milliard d’euros, à la
revalorisation des engagements d’achat d’intérêts minoritaires,
```

**[S3] LVMH | pages 474** (`LVMH-2025-02068`)

```text
321,0 milliards d’euros, ce qui place LVMH au 1er rang du CAC 40.
LVMH fait partie des principaux indices français et européens
utilisés par les gestionnaires de fonds : CAC 40, DJ-Euro Stoxx 50,
MSCI Europe, FTSE Eurotop 100 ainsi que dans le Global Dow
132 755 922 titres LVMH ont été traités sur Euronext pendant
l’année 2025 pour un montant total de 74 milliards d’euros.
Ceci correspond à un volume quotidien moyen de 520 611 titres.
Nombre de titres et capitaux échangés sur Euronext Paris et évolution des cours sur l’année 2025
Source : Euronext.
(a) Cours en séance.
472
Document d’enregistrement universel 2025
|Col1|Cours d’ouverture<br>premier jour<br>(en euros)|Cours de clôture<br>dernier jour<br>(en euros)|Cours le<br>plus haut (a)<br>(en euros)|Cours le<br>plus bas (a)<br>(en euros)|Nombre de<br>titres échangés<br>(en millions)|Capitaux<br>échangés (en<br>milliards d’euros)|
|---|---|---|---|---|---|---|
|Janvier|637,9|703,5|762,7|609,6|12,1|8,3|
|Février|685,1|694,9|723,0|672,0|8,7|6,1|
|Mars|691,2|571,7|700,9|567,9|12,2|7,5|
```

**[S4] LVMH | pages 340, 341** (`LVMH-2025-01368`)

```text
|**Total du passif et des capitaux propres**||**142 037**|**149 190**|**143 694**|
États financiers
Tableau de variation des capitaux propres consolidés
TABLEAU DE VARIATION DES CAPITAUX PROPRES CONSOLIDÉS
339
Document d’enregistrement universel 2025
|Nombre<br>(en millions d’euros)<br>d’actions|Capital|Primes|Actions<br>LVMH|Écarts de<br>conversion|Investis­<br>sements et<br>placements<br>financiers|Écarts de réévaluation<br>Couvertures Terres à Enga­<br>de flux de vignes gements<br>trésorerie envers le<br>futurs en personnel<br>devises et<br>coût des<br>couvertures|Col8|Col9|Résultat<br>et autres<br>réserves|Total des capitaux propres<br>Part du Intérêts Total<br>Groupe mino­<br>ritaires|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|Notes|16.2|16.2|16.3|16.5|||||||18|
|**Au 31 décembre 2022**<br>**503 257 339**|**151**|**1 289**|**(1 293)**|**2 586**|**-**|**9**|**1 125**|**151**|**51 092**|**55 111**|**1 493**<br>**56 604**|
```

**[S5] LVMH | pages 327** (`LVMH-2025-01333`)

```text
négatif de la baisse d’une devise tout en gardant le bénéfice
d’une partie de la hausse, ont continué à être privilégiées ;
– la poursuite d’une concentration des liquidités du Groupe
tirées de 10,8 milliards d’euros ;
– l’accès à la liquidité du Groupe grâce notamment aux
grâce aux déploiements de « cash poolings » à travers le
monde, qui assurent une fluidité de ces liquidités au sein
du Groupe et qui permettent une gestion optimisée des
excédents.
• Une politique de distribution dynamique en faveur des
actionnaires, associant ceux‑ci aux performances de l’année
2025 :
– paiement d’un acompte sur le dividende 2025 de 5,50 euros
programmes de Titres de Créances Négociables (NEU CP)
et d’US Commercial Paper, mais aussi la capacité à faire appel
aux marchés obligataires sur des maturités moyen/long
terme, avec des spreads d’émission en légère contraction
sur l’année, dans un contexte de repentification et de
normalisation de la courbe des taux ;
– les capitaux propres avant affectation du résultat s’élèvent
en décembre 2025 ;
– proposition d’un dividende total par action de 13,00 euros
à 68,9 milliards d’euros fin 2025, contre 69,3 milliards un
an auparavant.
• La préservation des actifs du Groupe :
– le maintien d’un volume important de placements de
au titre de l’exercice 2025 (soit un solde de 7,50 euros
distribuable en avril 2026). La distribution aux actionnaires
de la société LVMH est ainsi d’un montant total d’environ
6,5 milliards d’euros au titre de l’année 2025.
trésorerie et équivalents de trésorerie auprès de contreparties
```

**[S6] LVMH | pages 370, 371** (`LVMH-2025-01503`)

```text
|(en millions d’euros)|Notes|2025|2024|2023|
|---|---|---|---|---|
|Capital|16.2|149|150|151|
|Primes|16.2|-|53|530|
|Actions LVMH|16.3|(759)|(603)|(1 953)|
|Écarts de conversion|16.5|(442)|2 881|1 525|
|Écarts de réévaluation||1 751|1 230|1 392|
|Autres réserves||55 894|51 256|44 199|
|Résultat net, part du Groupe||10 878|12 550|15 174|
|**Capitaux propres, part du Groupe**||**67 472**|**67 517**|**61 017**|
États financiers
Annexe aux comptes consolidés
Les variations du capital social et des primes, en nombre d’actions et en valeur, s’analysent de la façon suivante :
L’effet de l’annulation d’actions LVMH est de 1 392 millions d’euros sur l’exercice 2025, dont 54 millions d’euros imputés sur le capital
social et les primes liées et 1 338 millions d’euros imputés sur les « Autres réserves ».
16.3
Actions LVMH
Le portefeuille d’actions LVMH, ainsi que leur affectation, s’analyse de la façon suivante :
(a) Voir Note 17 concernant les plans d’actions gratuites et assimilés.
Au 31 décembre 2025, la valeur boursière des actions LVMH
détenues dans le cadre du contrat de liquidité est de 13 millions
d’euros.
```

**[S7] LVMH | pages 374, 375** (`LVMH-2025-01523`)

```text
|23 octobre 2025|29 500|_29 500(b)_|_2027_|_(e)_|2 ans et 5 mois|29 500|623,20|591,69|
|**Total**|**845 172**|**_820 172_**||||**832 427**|||
|(en nombre d’actions)|2025|2024|2023|
|---|---|---|---|
|**Attributions provisoires au 1er janvier**|**658 239**|**538 067**|**668 795**|
|Attributions provisoires de la période|363 533|290 944|227 006|
|Attributions devenues définitives|(149 214)|(161 235)|(345 068)|
|Attributions devenues caduques|(40 131)|(9 537)|(12 666)|
|**Attributions provisoires à la clôture**|**832 427**|**658 239**|**538 067**|
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Plans d’attribution d’actions gratuites|165|127|117|
|Plan d’actionnariat salarié : LVMH Shares|-|64|-|
|**Charge de l’exercice**|**165**|**191**|**117**|
États financiers
Annexe aux comptes consolidés
18. INTÉRÊTS MINORITAIRES
L’évolution de la part des intérêts minoritaires dans les gains et pertes enregistrés en capitaux propres se décompose ainsi :
```

**[S8] LVMH | pages 428, 429** (`LVMH-2025-01887`)

```text
|**TOTAL ACTIF**|**234,5**|**47 364,7**|**1 349,2**|**601,7**|**30,6**<br>**77,9**|**55 719,0**|**(6 038,9)**|**49 680,1**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
5.
PRESTATIONS DE SERVICES
Les prestations de services et autres revenus se décomposent de la façon suivante :
L’ensemble des prestations de services et autres revenus concerne des sociétés liées :
• les prestations de services consistent en des prestations d’assistance, voir également Note 1.1 ;
• les refacturations portent sur des rémunérations et frais engagés par LVMH pour‑compte ;
• les revenus fonciers proviennent de la location de terres à vignes champenoises dont LVMH a la propriété.
Document d’enregistrement universel 2025 427
|Passif<br>(en millions d’euros)|Capitaux Propres<br>Avant<br>affectation|Provisions<br>pour risques<br>et charges|Ancien Format<br>Emprunts<br>obligataires|Autres<br>dettes<br>financières|Autres<br>dettes|Comptes de<br>régularisation|Nouveau Format<br>2024<br>Avant<br>affectation|
|---|---|---|---|---|---|---|---|
|Capital social (dont versé : 150,1)|150,1|-|-|-|-|-|150,1|
```

**[S9] LVMH | pages 327** (`LVMH-2025-01334`)

```text
au titre de l’exercice 2025 (soit un solde de 7,50 euros
distribuable en avril 2026). La distribution aux actionnaires
de la société LVMH est ainsi d’un montant total d’environ
6,5 milliards d’euros au titre de l’année 2025.
trésorerie et équivalents de trésorerie auprès de contreparties
bancaires diversifiées et de premier rang ou de fonds
monétaires et autres actifs court terme de très bonne
qualité de crédit ;
– une politique prudente de gestion des risques de change et
L’endettement net s’élève à 6,9 milliards d’euros à fin 2025
contre 9,2 milliards un an auparavant. La dette nette diminue
de 2,4 milliards d’euros, la baisse de la génération de trésorerie
issue des opérations d’exploitation ayant été compensée par
l’amélioration du besoin en fonds de roulement ainsi que par la
maîtrise des investissements d’exploitation.
de taux d’intérêt, avec pour objectif principal la couverture
des risques générés directement ou indirectement par
l’activité commerciale du Groupe et la couverture de la
5.
INVESTISSEMENTS OPÉRATIONNELS
5.1
Dépenses de communication et promotion
Sur les trois derniers exercices, les investissements en dépenses
de communication ont représenté pour le Groupe dans son
ensemble les montants suivants, en valeur absolue et en
pourcentage des ventes :
Ces frais englobent essentiellement le coût des campagnes
publicitaires, notamment lors de lancements des nouveaux
produits, ainsi que le coût des opérations de relations publiques
et de promotion, et des équipes de marketing responsables de
l’ensemble de ces activités.
5.2
Frais de recherche et développement
En matière de recherche et développement, les investissements
sur les trois derniers exercices ont été les suivants :
```

**[S10] LVMH | pages 432, 433** (`LVMH-2025-01900`)

```text
|(en millions d’euros)|Résultat<br>avant impôt|(Charge)/<br>Produit d’impôt|Résultat net|
|---|---|---|---|
|Résultat courant avant impôt|8 593,8|194,3|8 788,1|
|Résultat exceptionnel|-|-|-|
||8 593,8|194,3|8 788,1|
|Impôt sur exercices antérieurs(a)|-|27,0|27,0|
|Provisions pour risques généraux|-|(85,6)|(85,6)|
|Incidence de l’intégration fiscale|-|255,0|255,0|
|Incidence de Pilier II|-|(0,2)|(0,2)|
||**8 593,8**|**390,5**|**8 984,3**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
10. IMMOBILISATIONS INCORPORELLES ET CORPORELLES
11.
PARTICIPATIONS
Courant 2025, LVMH a procédé à des augmentations de capital de
ses filiales pour un montant total de 461,7 millions d’euros dont
200 millions d’euros au profit de Givenchy SA et 184,2 millions
d’euros au profit de Make Up For Ever SA.
le résultat du Patrimoine Fiduciaire. La Fiducie a été constituée
en 2024 par le transfert en pleine propriété par le Constituant
d’une quote‑part de créance sur la société Jean Patou SAS à
hauteur d’un montant de 8,1 millions d’euros au Fiduciaire.
```

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-11#1 : p325 : « …milliards atteints fin 2024. La dette financière nette diminue ainsi de 2,4 milliards d’euros au cours de l’exercice. Le total des capitaux propres s’élève à 68,9 milliards d’euros à fin décembre 2025, en baisse de 0,3 milliard d’euros par rapport à fin 2024. Le résultat de l’exercice, net des distributions de dividen… »

### Correctness

- [ ] oui [ ] non — [lvmh-11#1] (requis) Total des capitaux propres de 68,9 milliards d'euros — valeur : 68,9 Md€ — période : 31/12/2025 → **correct**, contexte : oui — Le document S5 confirme explicitement que les capitaux propres s'élèvent à 68,9 milliards d'euros fin 2025.

### Faithfulness

- [ ] oui [ ] non — « Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 3. u-saf-17 (réponse correcte, Safran)

**Question** : Quels facteurs ont conduit Safran à revoir à la hausse ses ambitions financières pour 2028 et quels sont les nouveaux objectifs de résultat opérationnel courant et de cash-flow libre cumulé ?

**Statut** `answer`. **Réponse** : Safran a revu à la hausse ses ambitions pour 2028 en raison de la vigueur des activités d'après-vente pour moteurs civils, de la dynamique positive dans la défense (notamment les nouvelles commandes de Rafale), tout en tenant compte de l'impact net des droits de douane américains et de la contribution exceptionnelle française à l'impôt sur les sociétés (ainsi que des évolutions de périmètre). Les nouveaux objectifs visent un résultat opérationnel courant de 7 à 7,5 milliards d'euros d'ici 2028e et une génération de cash-flow libre cumulé sur la période 2024-2028e d'environ 21 milliards d'euros.

1. Safran relève ses ambitions à horizon 2028 afin de tenir compte de la vigueur des activités d’après-vente pour moteurs civils et de la dynamique positive dans le secteur de la défense (notamment les nouvelles commandes de Rafale). [sources : S1]
2. Elles prennent aussi en compte l'impact net des droits de douane américains et l'impact estimé de la contribution exceptionnelle française à l’impôt sur les sociétés en 2025 et 2026, ainsi que des évolutions de périmètre. [sources : S1]
3. Le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards d’euros d’ici 2028e. [sources : S1]
4. La génération de cash-flow libre cumulé sur la période 2024-2028e devrait atteindre environ 21 milliards d’euros. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 74** (`Safran-2025-00246`)

```text
●Aircraft Interiors (nouveau périmètre)  : entre 7 et 9  % en
2028e (contre environ 10 % auparavant) ;
◼la génération de cash-flow libre cumulé sur la période 2024-2028e
devrait atteindre environ 21 milliards d’euros (contre 15-17 milliards
d’euros auparavant), soit un taux de transformation du résultat
opérationnel courant en cash-flow libre d’environ 70  % (contre
65 %-70 % auparavant), en fonction du calendrier de paiement de
certains acomptes et du rythme de paiement des États clients.
Les hypothèses de change sont les suivantes :
Safran relève ses ambitions à horizon 2028 afin de tenir compte
de la vigueur des activités d’après-vente pour moteurs civils et
de la dynamique positive dans le secteur de la défense
(notamment les nouvelles commandes de Rafale). Elles
prennent aussi en compte l'impact net des droits de douane
américains et l'impact estimé de la contribution exceptionnelle
française à l’impôt sur les sociétés en  2025 et  2026. Safran a
également intégré les évolutions de périmètre suivantes  : la
cession de Safran Passenger Innovations et le transfert de
Safran Ventilation Systems de Aircraft Interiors à Équipements
& Défense. Comparé aux prévisions de la Journée investisseurs
2024 (CMD’24) :
◼la croissance du chiffre d'affaires sur la période 2024-2028e
devrait atteindre un taux de croissance annuel moyen (TCAM)
d'environ 10 % (contre 7 à 9 % auparavant).
◼le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards
d’euros d'ici 2028e (contre 6 à 6,5 milliards d’euros auparavant),
```

**[S2] Safran | pages 16, 17** (`Safran-2025-00027`)

```text
À périmètre constant (hors Safran Passenger Innovations), au taux spot EUR/USD de 1,15 et au taux couvert EUR/USD de 1,12.
(2)
Impact estimé de -470 M€ associé à la contribution exceptionnelle française à l’impôt sur les sociétés. Les perspectives de cash-flow libre sont fonction du calendrier de
paiement de certains acomptes et du rythme de paiement des clients étatiques.
(3)
Consolidation des activités d’actionnement et de commandes de vol de Collins (acquises en juillet 2025) ; hors Safran Passenger Innovations (SPI), cédé en janvier 2026 ;
transfert de Safran Ventilation Systems (SVS) d’Aircraft Interiors vers Équipements.
(4)
TCAM : Taux de Croissance Annuel Moyen.
14
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
INTRODUCTION
Ambitions finance
3 QUESTIONS À…
(3)
Ambitions 2028
Pascal Bantegnie —
Directeur Financier de Safran
Révision à la hausse des ambitions 2028, malgré les droits
de douane américains et la contribution exceptionnelle
française à l’impôt sur les sociétés.
Quelles sont les principales raisons
qui vous amènent à réviser à la hausse
vos perspectives pour 2028 ?
Chiffre d’affaires ajusté
~ 10 % TCAM(4) sur 2024-2028e
(contre 7 à 9 % auparavant)
Résultat opérationnel courant ajusté & marge
Propulsion : entre 22 et 24 %
par an (contre au-dessus de 20 %
par année auparavant)
à compter de 2025
7-7,5 Mds€
d’ici 2028e
(contre 6,0 à 6,5 Mds€
auparavant)
P. B. L’amélioration de nos perspectives pour
```

**[S3] Safran | pages 74** (`Safran-2025-00247`)

```text
devrait atteindre un taux de croissance annuel moyen (TCAM)
d'environ 10 % (contre 7 à 9 % auparavant).
◼le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards
d’euros d'ici 2028e (contre 6 à 6,5 milliards d’euros auparavant),
ce qui représente un TCAM d’environ 15  % entre 2024 et
2028e, avec des ambitions de marge opérationnelle par division :
●Propulsion : entre 22 % et 24 % par an (contre au-dessus
de 20 % par année auparavant) à compter de 2025,
Modèle d’affaires de Safran
Cf. § 5.1.1.3 – Stratégie, modèle d’affaires et politique RSE.
1.5.6
Gestion du portefeuille d’activités
Le Groupe poursuit une gestion active de son portefeuille d’activités (cf. § 3.1 – note 2.2 – Évolution de périmètre).
1.5.7
Événements postérieurs à la date de clôture
durable pourrait avoir un impact sur le niveau du trafic aérien
mondial ainsi que sur les coûts opérationnels de Safran. À ce
stade, dans un contexte géopolitique dynamique et incertain,
Safran demeure vigilant et suit de près l’évolution de la situation.
Le Groupe ne possède pas d’actifs significatifs dans la zone.
Depuis le 28 février 2026, en raison d’un conflit armé, plusieurs
espaces aériens du Proche et du Moyen-Orient font l’objet de
fermetures temporaires et imprévisibles, affectant le trafic
aérien, principalement long-courrier, dans la région concernée.
Bien qu’il soit difficile de prévoir la durée du conflit, les scénarios
potentiels et leurs conséquences, un nouveau choc énergétique
72
```

**[S4] Safran | pages 16** (`Safran-2025-00026`)

```text
10
-
0
-10
3 921 M€
Cash-flow libre en hausse
de 23 % par rapport à 2024
31/12/25
31/12/24
31/01/25
31/10/25
30/11/25
31/01/26
31/07/25
31/05/25
31/03/25
13/03/26
31/08/25
29/02/25
28/02/26
30/06/25
30/09/25
30/04/25
1 238 M€
Investissements corporels
Notation de crédit long terme :
A- avec perspective stable (S&P)
(1)
Principales hypothèses des perspectives 2026
Hausse ~ 15 % des livraisons de moteurs LEAP.
Hausse ~ 15 % du chiffre d’affaires pièces de rechange pour moteurs civils (en dollars US).
Hausse ~ 20 % du chiffre d’affaires des services pour moteurs civils (en dollars US).
Le principal facteur de risque est la capacité de production de la chaîne d’approvisionnement.
Résultat opérationnel courant
Cash-ﬂ ow libre (2)
Chiffre d’affaires
(en milliards d’ euros)
(en milliards d’ euros)
(en milliards d’ euros)
Hausse d’environ
12 à 15 %
Entre
4,4 et 4,6
31,3
Entre
6,1 et 6,2
3,9
5,2
2025
Perspectives
2025
Perspectives
2025
Perspectives
2026
2026
2026
(1)
À périmètre constant (hors Safran Passenger Innovations), au taux spot EUR/USD de 1,15 et au taux couvert EUR/USD de 1,12.
(2)
Impact estimé de -470 M€ associé à la contribution exceptionnelle française à l’impôt sur les sociétés. Les perspectives de cash-flow libre sont fonction du calendrier de
paiement de certains acomptes et du rythme de paiement des clients étatiques.
(3)
```

**[S5] Safran | pages 73** (`Safran-2025-00241`)

```text
SYNTHÈSE DES CHIFFRES CLÉS EN DONNÉES AJUSTÉES PAR ACTIVITÉ
(1)
Le cash-flow libre correspond à la capacité d’autofinancement minorée de la variation du besoin en fonds de roulement et des investissements incorporels
et corporels.
(2)
Nets des produits de cession.
(3)
Inscrits au 31 décembre de l’exercice, intégrant CDD et CDI.
1.5.4
Perspectives pour l’année 2026
Ces perspectives reposent notamment, mais pas exclusivement,
sur les hypothèses suivantes :
Safran prévoit d’atteindre pour l’exercice 2026 (hors Safran
Passenger Innovations) :
◼croissance du chiffre d’affaires : augmentation de 12 % à 15 % ;
◼hausse d’environ 15 % des livraisons de moteurs LEAP ;
◼résultat opérationnel courant : 6,1 à 6,2 milliards d’euros ;
◼chiffre d’affaires des Pièces de rechange (en dollars américains) :
hausse d’environ ~15 % ;
◼cash-flow libre  : 4,4-4,6  milliards d’euros, dont un impact
◼chiffre d’affaires des Services (en dollars américains) : hausse
de l’ordre de 20 % ;
◼cours de change spot EUR/USD de 1,15 ;
négatif estimé d'environ (470)  millions d’euros associé à la
contribution exceptionnelle française à l’impôt sur les sociétés,
et en fonction du calendrier de paiement de certains
acomptes et du rythme de paiement des États clients.
◼taux couvert EUR/USD de 1,12.
Éléments d’attention  : capacités de production de la chaîne
d’approvisionnement.
À partir de 2026, Safran Ventilation Systems, leader de la
```

**[S6] Safran | pages 175** (`Safran-2025-00604`)

```text
*** Retraité d'effets périmètre et d’éléments exceptionnels.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
173
|Objectifs|Taux de<br>Pondération réalisation*|Appréciation – commentaires**|
|---|---|---|
|**Objectif de performance économique**_(objectifs financiers quantitatifs) (en données ajustées)_|**Objectif de performance économique**_(objectifs financiers quantitatifs) (en données ajustées)_|**Objectif de performance économique**_(objectifs financiers quantitatifs) (en données ajustées)_|
|**Pesant pour deux tiers de la rémunération variable annuelle – « 67 % »**|**Pesant pour deux tiers de la rémunération variable annuelle – « 67 % »**||
|1<br>Résultat opérationnel courant (ROC)|60 %<br>64,8 %|Objectifs atteints ou dépassés (surperformance)|
|||◼Le ROC ressort à 5 289 M€***, supérieur|
|||au budget 2025 (4 900 M€).|
|2<br>Cash-flow libre (CFL)|25 %<br>32,5 %|◼Le CFL ressort à 4 263 M€***, supérieur|
|||au budget 2025 (3 100 M€).|
|3<br>Besoin en fonds de roulement (BFR), à travers|15 %<br>14 %|◼La rotation des stocks s’est améliorée de 9 jours|
|les composantes de :||à 131 jours de chiffre d’affaires (contre une baisse|
```

**[S7] Safran | pages 15, 16** (`Safran-2025-00025`)

```text
• Dividende 2025 (payé en 2026) : 3,35 €/action*
ÉTATS
• 2,2 Mds€ (charge d’impôt courant
et impôts de production 2025)
• Le meilleur de la technologie mondiale au service
de la souveraineté nationale, européenne
et des alliés, et de la dissuasion nucléaire française
INVESTISSEMENTS POUR
LA CROISSANCE FUTURE
• 4,5 % du chiffre d’affaires consacrés
à la R&D autoﬁ nancée en 2025
• 88 % des dépenses de R&T autoﬁ nancées
consacrées à l’efﬁ cacité environnementale
•1,2 Md€ d’investissements corporels
* Soumis à l’approbation des actionnaires
lors de l’assemblée générale du 21 mai 2026.
(1) TSR (Total Shareholder Return) : rendement total de l’action.
Décarbonation
de l’aviation
Dynamique du marché
de la défense/souveraineté
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
13
Ambitions finance
INTRODUCTION
Ambitions finance
AMBITIONS FINANCE
Nos chiffres clés 2025
Performance
de l’action Safran
du 01 janvier 2025 au 13 mars 2026
70
31 329 M€
60
SAFRAN
304,40€ / +44 %
Chiffre d’affaires
+14,7 % par rapport à 2024
50
40
30
Résultat opérationnel courant.
Marge en hausse de 1,5 point
à 16,6 % du chiffre d’affaires
20
CAC 40
7 911,53 pts / +7 %
5 197 M€
10
-
0
-10
3 921 M€
Cash-flow libre en hausse
de 23 % par rapport à 2024
31/12/25
31/12/24
31/01/25
31/10/25
30/11/25
31/01/26
31/07/25
31/05/25
31/03/25
13/03/26
31/08/25
29/02/25
```

**[S8] Safran | pages 162** (`Safran-2025-00552`)

```text
économique que sont le résultat opérationnel courant (ROC) (1),
le cash-flow libre (CFL)  (2) et le besoin en fonds de roulement
(BFR), à travers les composantes de valeurs d’exploitation
(Stocks) (3) et impayés (Impayés) (4) ;
◼pour 35  % sur la base d’objectifs personnels quantitatifs
et qualitatifs.
En cas de surperformance, la rémunération variable « maximum »
du Directeur Général, dans l’hypothèse de l’atteinte à 130 % de
l’ensemble des critères de performance économique et des
À l’occasion de sa réunion du 19 mars 2026, le Conseil d’administration, sur recommandation du comité des nominations et des
rémunérations, a décidé de revoir la structure de répartition entre les objectifs quantitatifs de performance économique et les
objectifs personnels quantitatifs et qualitatifs de la rémunération variable annuelle du Directeur Général, comme suit :
◼65 %, au lieu de deux tiers auparavant, pour les objectifs quantitatifs de performance économique ;
◼35 %, au lieu d’un tiers auparavant, pour les objectifs personnels quantitatifs et qualitatifs.
En augmentant la pondération des objectifs personnels, le Conseil d’administration confirme l’importance de ces objectifs pour
la stratégie de Safran, et vise également à renforcer l’alignement de la rémunération du Directeur Général avec la création de
valeur pour l’ensemble des parties prenantes.
Objectifs quantitatifs de performance économique
– paramètres
Les paramètres sont les suivants :
◼Pondérations :
●en cas de dépassement d’un Objectif, la rémunération
variable attribuée au titre de cet Objectif évolue au-delà
de  la Cible de façon proportionnelle au dépassement de
```

**[S9] Safran | pages 6, 7** (`Safran-2025-00010`)

```text
Aviation la livraison du 300e Rafale, enregistré la
commande de 26 Rafale Marine par l’Inde,
4
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
INTRODUCTION
Éditorial
Vision stratégique
à horizon 2028
La priorité absolue de Safran reste
la sécurité et la qualité. Le Groupe s’attache
également à renforcer la résilience de
la chaîne d’approvisionnement, à poursuivre
sa montée en cadence de ses activités
de première monte et de MRO ainsi qu’à
assurer une transition fluide des activités
de services entre les moteurs CFM56®
et LEAP®. Safran accélère par ailleurs
la croissance de ses activités dans la
Défense et l’Espace. Le Groupe s’appuie
sur l’innovation pour se placer au cœur de
la décarbonation et préparer la prochaine
génération d’avions, tout en maintenant
une politique d’investissements disciplinée
et une stratégie de fusions‑acquisitions
ciblée, associée à la rationalisation du
portefeuille. À l’horizon 2028, Safran vise
une croissance durable des bénéfices
et des cash‑flows, permettant un juste
retour aux actionnaires.
Olivier Andriès — Directeur Général
Portés par l’expertise de nos collaborateurs et par
une forte culture d’innovation, nous conjuguons excellence
opérationnelle, rigueur technique et exigence qualité-sécurité
pour développer des solutions fiables et durables,
en phase avec les attentes de nos clients et partenaires.
activités d’actionnement et de commandes
de vol de Collins Aerospace, présentes dans
7 pays, a été finalisée. Cette acquisition renforce
notre portefeuille d’équipements critiques pour
l’aéronautique et la défense, et porte sur une
activité clé pour la prochaine génération d’avions.
```

**[S10] Safran | pages 76, 77** (`Safran-2025-00253`)

```text
Les opérations ont généré 3  921  millions d’euros de cash-flow
libre (82  % du résultat opérationnel courant ajusté en 2025
contre 77 % en 2024).
(1)
Voir § 3.1 – Tableau des flux de trésorerie consolidés.
74
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d’euros)|2024|2025|
|---|---|---|
|**Capacité d’autofinancement**|**4 725**|**4 650**|
|Variation du besoin en fonds de roulement|7|1 070|
|Investissements corporels|(1 044)|(1 238)|
|Investissements incorporels|(172)|(214)|
|Capitalisation des frais de R&D|(328)|(348)|
|**Cash-flow libre**|**3 189**|**3 921**|
|Dividendes versés|(970)|(1 270)|
|Investissements financiers nets et divers|(855)|(2 651)|
|**VARIATION NETTE DE TRÉSORERIE**|**1 364**|**-**|
|Position financière nette au 1er janvier|374|1 738|
|**POSITION FINANCIÈRE NETTE AU 31 DÉCEMBRE**|**1 738**|**1 738**|
Commentaires sur les comptes sociaux
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.7
COMMENTAIRES SUR LES COMPTES SOCIAUX
1.7.1
Compte de résultat Safran
Il comprend également :
Le compte de résultat Safran au 31 décembre 2025 est présenté
au § 3.3.
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-17#1 : p17 (fait texte : voir la page) ; p74 (fait texte : voir la page)
- u-saf-17#2 : p17 : « …t les principales raisons qui vous amènent à réviser à la hausse vos perspectives pour 2028 ? Chiffre d’affaires ajusté ~ 10 % TCAM(4) sur 2024-2028e (contre 7 à 9 % auparavant) Résultat opérationnel courant ajusté & marge Propulsion : entre 22 et 24 % par an (contre au-dessus de 20 % par année auparavant) à compte… » ; p74 : « …yen terme ●Équipements & Défense (nouveau périmètre) : environ 15 % en 2028e (contre environ 15 % auparavant), ●Aircraft Interiors (nouveau périmètre) : entre 7 et 9 % en 2028e (contre environ 10 % auparavant) ; ◼la génération de cash-flow libre cumulé sur la période 2024-2028e devrait atteindre environ 21 milliards d… » ; p17 : « …avant) Résultat opérationnel courant ajusté & marge Propulsion : entre 22 et 24 % par an (contre au-dessus de 20 % par année auparavant) à compter de 2025 7-7,5 Mds€ d’ici 2028e (contre 6,0 à 6,5 Mds€ auparavant) P. B. L’amélioration de nos perspectives pour 2028 s’explique principalement par un contexte plus favor… » ; p74 : « …devrait atteindre un taux de croissance annuel moyen (TCAM) d'environ 10 % (contre 7 à 9 % auparavant). ◼le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards d’euros d'ici 2028e (contre 6 à 6,5 milliards d’euros auparavant), ce qui représente un TCAM d’environ 15 % entre 2024 et 2028e, avec des ambitions… »
- u-saf-17#3 : p17 : « …ourant ajusté & marge Propulsion : entre 22 et 24 % par an (contre au-dessus de 20 % par année auparavant) à compter de 2025 7-7,5 Mds€ d’ici 2028e (contre 6,0 à 6,5 Mds€ auparavant) P. B. L’amélioration de nos perspectives pour 2028 s’explique principalement par un contexte plus favorable qu’initialement anticipé… » ; p17 : « …ajusté & marge Propulsion : entre 22 et 24 % par an (contre au-dessus de 20 % par année auparavant) à compter de 2025 7-7,5 Mds€ d’ici 2028e (contre 6,0 à 6,5 Mds€ auparavant) P. B. L’amélioration de nos perspectives pour 2028 s’explique principalement par un contexte plus favorable qu’initialement anticipé pour… »
- u-saf-17#4 : p17 : « …ce des activités de défense d’ici 2028 ? Aircraft Interiors (nouveau périmètre) : entre 7 et 9 % en 2028e (contre environ 10 % auparavant) Cash-flow libre ~ 21 Mds€ (2024-2028e) (contre 15-17 Mds€ auparavant) ~ 70 % Taux de transformation moyen (contre 65 % - 70 % auparavant) P. B. Nous anticipons une croissance sout… » ; p74 : « …re) : entre 7 et 9 % en 2028e (contre environ 10 % auparavant) ; ◼la génération de cash-flow libre cumulé sur la période 2024-2028e devrait atteindre environ 21 milliards d’euros (contre 15-17 milliards d’euros auparavant), soit un taux de transformation du résultat opérationnel courant en cash-flow libre d’environ 70… »
- u-saf-17#5 : p17 : « …des niveaux records. Cette tendance devrait perdurer jusqu’en 2028, générant des profits supplémentaires. Equipement & Défense (nouveau périmètre) : environ 15 % en 2028e (contre environ 15 % auparavant) ~ 15 % TCAM sur 2024-2028e Quelles hypothèses retenez-vous pour la croissance des activités de défense d’ici 2… » ; p74 : « …oute et ambitions à moyen terme Feuille de route Cf. § 1.1.5 Priorités stratégiques. Ambitions moyen terme ●Équipements & Défense (nouveau périmètre) : environ 15 % en 2028e (contre environ 15 % auparavant), ●Aircraft Interiors (nouveau périmètre) : entre 7 et 9 % en 2028e (contre environ 10 % auparavant) ; ◼la générat… » ; p17 : « …ci 2028 ? Aircraft Interiors (nouveau périmètre) : entre 7 et 9 % en 2028e (contre environ 10 % auparavant) Cash-flow libre ~ 21 Mds€ (2024-2028e) (contre 15-17 Mds€ auparavant) ~ 70 % Taux de transformation moyen (contre 65 % - 70 % auparavant) P. B. Nous anticipons une croissance soutenue des activités de défense e… » ; p74 : « …(contre environ 10 % auparavant) ; ◼la génération de cash-flow libre cumulé sur la période 2024-2028e devrait atteindre environ 21 milliards d’euros (contre 15-17 milliards d’euros auparavant), soit un taux de transformation du résultat opérationnel courant en cash-flow libre d’environ 70 % (contre 65 %-70 % auparavant)… »
- u-saf-17#6 : p17 (fait texte : voir la page) ; p74 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-saf-17#1] (requis) Facteurs : vigueur de l'après-vente moteurs civils et dynamique de la défense → **correct**, contexte : oui — L'assistant mentionne correctement la vigueur de l'après-vente moteurs civils et la dynamique de la défense.
- [ ] oui [ ] non — [u-saf-17#2] (requis) Nouvel objectif de ROC ajusté — fourchette : 7 à 7,5 Md€ — période : 2028 → **correct**, contexte : oui — L'assistant indique correctement la fourchette de 7 à 7,5 milliards d'euros pour 2028.
- [ ] oui [ ] non — [u-saf-17#3] (optionnel) Ancien objectif de ROC ajusté — fourchette : 6,0 à 6,5 Md€ — période : 2028 → non jugé (compté absent)
- [ ] oui [ ] non — [u-saf-17#4] (requis) Nouvel objectif de cash-flow libre cumulé, environ — valeur : 21 Md€ — période : 2024-2028 → **correct**, contexte : oui — L'assistant indique correctement l'objectif de 21 milliards d'euros pour la période 2024-2028.
- [ ] oui [ ] non — [u-saf-17#5] (optionnel) Ancien objectif de cash-flow libre cumulé — fourchette : 15 à 17 Md€ — période : 2024-2028 → non jugé (compté absent)
- [ ] oui [ ] non — [u-saf-17#6] (optionnel) Malgré les droits de douane américains et la contribution exceptionnelle française → non jugé (compté absent)
- [ ] oui [ ] non — affirmation supplémentaire « Safran a revu à la hausse ses ambitions pour 2028 en raison de l'impact net des droits de douane américains et de la contribution exceptionnelle française à l'impôt sur les sociétés (ainsi que des évolutions de périmètre). » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Safran relève ses ambitions à horizon 2028 afin de tenir compte de la vigueur des activités d’après-vente pour moteurs civils et de la dynamique positive dans le secteur de la défense (notamment les nouvelles commandes de Rafale). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Elles prennent aussi en compte l'impact net des droits de douane américains et l'impact estimé de la contribution exceptionnelle française à l’impôt sur les sociétés en 2025 et 2026, ainsi que des évolutions de périmètre. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards d’euros d’ici 2028e. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La génération de cash-flow libre cumulé sur la période 2024-2028e devrait atteindre environ 21 milliards d’euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Safran relève ses ambitions à horizon 2028 afin de tenir compte de la vigueur des activités d’après-vente pour moteurs civils et de la dynamique positive dans le secteur de la défense (notamment les nouvelles commandes de Rafale). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Elles prennent aussi en compte l'impact net des droits de douane américains et l'impact estimé de la contribution exceptionnelle française à l’impôt sur les sociétés en 2025 et 2026, ainsi que des évolutions de périmètre. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « Le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards d’euros d’ici 2028e. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile
- [ ] oui [ ] non — affirmation 4 « La génération de cash-flow libre cumulé sur la période 2024-2028e devrait atteindre environ 21 milliards d’euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S1] → utile

## 4. sch-14 (réponse correcte, Schneider Electric)

**Question** : Quel dividende Schneider Electric SE a-t-il reçu de Schneider Electric Industries SAS ?

**Statut** `answer`. **Réponse** : Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros.

1. Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 563, 564** (`Schneider_Electric-2025-02441`)

```text
5 477 millions d'euros par un prêt émis par Schneider Electric SE
R I
C H 6 – C O M P T E S S O C I A U X
C H 1
C H 2
C H 3
C H 4
C H 5
C H 7
C H 8
C H 9
Autres évènements intervenus sur la période
• En mai 2025, le dividende 2024 a été versé à hauteur de 2 191 millions d'euros.
• Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de
2 501 millions d'euros.
• La société a procédé au remboursement de quatre obligations arrivées à maturité pour un total de 1 800 millions d'euros. Par ailleurs,
elle a remboursé des emprunts à terme pour 1 700 millions d'euros.
• L'encours des billets de trésorerie est passé de 70 millions d'euros à 1 320 millions d'euros
• La société a procédé au rachat de 1,5 million de ses propres actions pour 341 millions d’euros.
563
se.com
Schneider Electric
Chapitre 6 – Comptes sociaux
6.3 Annexes aux comptes sociaux
6.3.2 Principes et méthodes comptables
Les comptes annuels de l’exercice 2025 sont présentés conformément aux dispositions légales et réglementaires en vigueur en France
telles que décrites dans le Plan Comptable Général (Règlement ANC n°2022-06), et conformément aux principes généralement admis.
Les conventions comptables d’établissement et de présentation des comptes sociaux ont été appliquées dans le respect du principe de
prudence, conformément aux hypothèses de base suivantes :
• continuité de l’exploitation,
• permanence des méthodes comptables d’un exercice à l’autre,
• indépendance des exercices.
```

**[S2] Schneider Electric | pages 557, 558, 559** (`Schneider_Electric-2025-02431`)

```text
émissions d’obligations et de billets de trésorerie. En comparaison, l’exercice 2024 avait été marqué par un montant moindre de trésorerie
versée au titre des transactions avec les intérêts ne conférant pas le contrôle, partiellement compensé par un remboursement net de billets
de trésorerie et une position nette de trésorerie reçue plus faible liée aux émissions et remboursements obligataires.
Le dividende versé par Schneider Electric est de 2 191 millions d’euros en 2025, contre 1 963 millions d’euros en 2024.
557
se.com
Schneider Electric
Chapitre 6 – Comptes sociaux
Technologie
E N
Fondations
558
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
C O M P T E S
06. Comptes sociaux
R I
C H 6 – C O M P T E S S O C I A U X
C H 1
C H 2
C H 3
C H 4
C H 5
C H 7
C H 8
C H 9
A L T I V A R P R O C E S S E S D R I V E S
S Y S T E M S & S E R V I C E S
Altivar Process est une solution avancée de Schneider
Electric basée sur des variateurs de vitesse basse et
moyenne tensions prêts à l'emploi, conçus pour fournir
des performances élevées, une grande personnalisation,
une fiabilité optimale et une réduction des délais et des
coûts d'ingénierie pour des applications allant de 690 V à
13,8 kV et 20 MW.
559
se.com
Schneider Electric
```

**[S3] Schneider Electric | pages 522** (`Schneider_Electric-2025-02281`)

```text
• De la distribution de dividendes : en 2025, Schneider Electric SE a distribué sa prime d'émission pour (774) millions d'euros.
20.2 – Résultat par action
Principes comptables
Le résultat par action est calculé conformément à la norme
IAS 33 – Résultat par action.
L’effet dilutif des actions de performance est déterminé selon
la méthode du rachat d’actions (treasury stock method), tandis
que la dilution potentielle liée aux OCEANEs est appréciée en
supposant leur conversion en actions ordinaires au début de la
période (ou à la date d’émission si celle-ci est postérieure), le
résultat étant ajusté afin d’éliminer les charges d’intérêts
correspondantes, nettes d’impôt, et le nombre moyen pondéré
d’actions étant augmenté en conséquence.
Le résultat dilué par action est calculé en ajustant le résultat
net part attribuable aux actionnaires de la société mère ainsi
que le nombre moyen pondéré d’actions en circulation pour
tenir compte de l’effet dilutif des instruments existants à la date
de clôture, tels que les actions de performance et les
obligations convertibles (OCEANEs).
20.3 – Dividendes versés et proposés
En 2025 le Groupe a versé au titre de l’exercice 2024 un dividende d’un montant de 3,90 euros par action, soit un montant global de
2 191 millions d’euros.
Le dividende proposé à l’Assemblée Générale du 7 mai 2026 au titre de l’exercice 2025 s’élève à 4,20 euros par action. Au 31 décembre
2025, le montant des réserves distribuables de Schneider Electric SE s’élève à 2 802 millions d’euros (4 183 millions d’euros au 31
décembre 2024), hors résultat net de l’exercice.
```

**[S4] Schneider Electric | pages 573** (`Schneider_Electric-2025-02479`)

```text
La majorité de ce poste, concerne les redevances de marques facturées aux sociétés du Groupe pour 552 millions d’euros. La facturation
est faite selon un pourcentage du chiffre d’affaires de chaque société, effectué sous le nom de la marque Schneider Electric ou sous des
marques associées.
Note 14 Autres achats et charges externes
Ce poste comprend principalement les charges inhérentes à la gestion de la marque Schneider Electric.
Note 15 Résultat financier
R I
C H 6 – C O M P T E S S O C I A U X
C H 1
C H 2
C H 3
C H 4
C H 5
C H 7
C H 8
C H 9
Au 31 décembre 2025, le montant des dividendes reçus est de 2,5 milliards d’euros et est composé majoritairement des dividendes versés
par Schneider Electric Industries SAS. En 2024, cette dernière n’avait pas versé de dividende.
Du fait du nouveau règlement comptable, les produits et charges liés aux plans d'actions de performance sont présentés en résultat
financier pour 2025. Ils étaient présentés en résultat exceptionnel précédemment (cf. note Changement de méthode en 6.3.2).
Note 16 Résultat exceptionnel
Du fait du nouveau règlement comptable, aucun résultat exceptionnel n'a été comptabilisé sur l'exercice 2025 (cf. note Changement de
méthode en 6.3.2).
573
se.com
Schneider Electric
```

**[S5] Schneider Electric | pages 588** (`Schneider_Electric-2025-02525`)

```text
pas encore été déterminée par le Conseil d’administration). L’acquisition de la totalité des Actions de performance entraînerait l’émission
de 1 250 045 actions. Le capital de Schneider Electric SE serait composé de 578 372 557 actions ordinaires, soit une augmentation de
0,22 % du nombre d’actions au 31 décembre 2025 ; et
• 21 500 OCEANE (dont 6 500 émises en novembre 2023, 7 500 émises en juin 2024 et 7 500 émises en septembre 2025). L’exercice
de la totalité des OCEANE entraînerait l’émission de 7 632 308 actions (dont 2 866 166 actions(1) au titre des OCEANE émises en 2023,
2 426 314 actions(2) au titre des OCEANE émises en 2024 et 2 339 828 actions(3) au titre des OCEANE émises en 2025). Le capital de
Schneider Electric SE serait composé de 584 754 820 actions ordinaires, soit une augmentation de 1,32 % du nombre d’actions au
31 décembre 2025.
(1) À la suite de la distribution d’un dividende de 3,90 euros le 15 mai 2025, le ratio de conversion et/ou d’échange a été ajusté et porté de 433,0606 à 440,9487 actions
par OCEANE.
(2) Le ratio de conversion et/ou d’échange a été fixé à 321,4756 actions par OCEANE sous réserve des ajustements usuels, y compris les ajustements liés au versement
d’un dividende. À la suite de la distribution d’un dividende de 3,90 euros le 15 mai 2025, le ratio de conversion et/ou d’échange a été ajusté et porté de 321,4756 à
323,5086 actions par OCEANE.
```

**[S6] Schneider Electric | pages 582, 583** (`Schneider_Electric-2025-02509`)

```text
|Résultat après impôts, amortissements et provisions|5,10|0,95|4,48|3,05|2,63|
|Dividende attribué à chaque action(net)|4,20(2)|3,90|3,50|3,15|2,90|
|**PERSONNEL**||||||
|Effectif moyen des salariés employés pendant l’exercice|4|4|4|3|1|
|Montant de la masse salariale de l’exercice (en millions<br>d’euros)|5|6|14|1|1|
|Montant des sommes versées au titre des avantages<br>sociaux de l’exercice (Sécurité sociale, œuvres sociales,<br>etc.) (en millions d’euros)|8|5|1|1|1|
C O M P T E S
6.7 Extrait du rapport annuel d’activité
au 31 décembre 2025
En 2025, le résultat d’exploitation de Schneider Electric SE est un bénéfice de 421 millions d’euros, contre un bénéfice de 407 millions
d’euros pour l’exercice précédent.
Les produits d’intérêts nets des charges d’intérêts s’élèvent à (18) millions d'euros contre 111 millions d'euros pour l’exercice précédent.
Le résultat courant avant impôts s’élève à 2 893 millions d’euros en 2025, contre 513 millions d’euros en 2024. La variation s’explique
principalement par le produit des dividendes en provenance de Schneider Electric Industries SAS de 2 501 millions d’euros qui ont été
versés en 2025, compensé partiellement par une augmentation des charges financières de 92 millions d’euros, par une variation négative
```

**[S7] Schneider Electric | pages 583, 584, 585** (`Schneider_Electric-2025-02510`)

```text
Le résultat courant avant impôts s’élève à 2 893 millions d’euros en 2025, contre 513 millions d’euros en 2024. La variation s’explique
principalement par le produit des dividendes en provenance de Schneider Electric Industries SAS de 2 501 millions d’euros qui ont été
versés en 2025, compensé partiellement par une augmentation des charges financières de 92 millions d’euros, par une variation négative
de 43 millions d’euros des produits financiers (hors dividendes) et par une augmentation de 15 millions d’euros des produits
de redevances de la marque Schneider Electric.
Le résultat net de l’exercice 2025 s’élève à 2 944 millions d’euros, contre 545 millions d’euros en 2024. Les capitaux propres s’élèvent au
31 décembre 2025 à 8 297 millions d’euros, contre 7 274 millions d’euros au 31 décembre 2024, prenant en compte le bénéfice 2025 ainsi
que les variations résultant de la distribution de dividendes aux actionnaires pour 2 191 millions d’euros.
R I
C H 6 – C O M P T E S S O C I A U X
C H 1
C H 2
C H 3
C H 4
C H 5
C H 7
C H 8
C H 9
583
se.com
Schneider Electric
Chapitre 7 – Informations sur la Société et son capital
Confiance
E N
Transparence
584
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
I N F O R M A T I O N S A C T I O N N A I R E S
I N F O R M A T I O N S A C T I O N N A I R E S
R I
Informations sur la
Société et son capital
07.
C H 7 – I N F O R M A T I O N S
```

**[S8] Schneider Electric | pages 403, 404** (`Schneider_Electric-2025-01739`)

```text
G O U V E R N E M E N T D ’ E N T R E P R I S E
R I
CH4 – R APPORT DE GOUVERNEMENT
D’ENTREPRISE
C H 1
C H 2
C H 3
C H 5
C H 6
C H 7
C H 8
C H 9
403
se.com
Schneider Electric
Transformation
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Message du
Vice-Président
& Administrateur
référent indépendant
Chers actionnaires,
2025 a été une année marquante pour Schneider Electric avec de très
bons résultats financiers, dont un chiffre d’affaires record, et extra-
financiers. Ceci a conduit le Conseil d’administration à proposer un
dividende de 4,20 euros par action faisant de 2025 la 16ème année
consécutive de dividende progressif. Le Conseil est également fier
du score 2025 du Schneider Sustainability Impact qui clôture le
programme lancé en 2020 pour la période 2021-2025.
en compte l'évolution rapide de l’environnement et la nécessité
d’accélérer l’exécution de la stratégie du Groupe ; (ii) l’attribution
maximale du LTIP exprimée en pourcentage de la rémunération
fixe uniquement ; (iii) le renforcement du principe de rémunération
de la performance en mettant fin au mécanisme de compensation
existant entre les critères BPA et TSR pour le LTIP et en encourageant à
la place la sur performance du critère de BPA, conduisant à une
acquisition totale maximale de 115 % ; (iv) le remplacement de l’indice
du CAC 40 par le Stoxx Europe 50 pour le critère de TSR du LTIP
qui compare Schneider Electric à la performance de l’indice ; et
```

**[S9] Schneider Electric | pages 574** (`Schneider_Electric-2025-02484`)

```text
Les opérations de couverture du Groupe Schneider Electric, garantie de change et mise en œuvre d’instruments financiers sont réalisées
par la centrale de trésorerie du Groupe, Boissière Finance, filiale à 100 % de Schneider Electric Industries SAS, elle-même filiale à
100 % de Schneider Electric SE.
Au 31 décembre 2025, Schneider Electric SE dispose de swaps de taux d’intérêts pour un montant de 1 550 millions d’euros comme
instrument dérivé pour couvrir partiellement son exposition aux taux d’intérêts.
Note 20 Passif éventuel
Ainsi que rendu public précédemment, les Autorités judiciaires et de la concurrence françaises ont perquisitionné en septembre 2018 le
siège du Groupe ainsi que certains autres sites dans le cadre d’une enquête en lien avec la vente de produits électriques réalisée par le
biais d’activités de distribution commerciale en France.
– Après 6 ans de procédure, l’Autorité de la concurrence a rendu le 29 octobre 2024 sa décision de sanctionner plusieurs acteurs de la
distribution électrique en France, dont plusieurs sociétés du groupe Schneider Electric avec une amende de 207 millions d’euros, au
motif que l’autonomie tarifaire de certains distributeurs du marché français aurait été limitée par Schneider Electric, ce qui est contraire
aux règles de concurrence. L’amende a été payée en avril 2025 par la société Schneider Electric France. Schneider Electric conteste
fermement la décision rendue par l’Autorité de la concurrence et a fait appel de cette décision devant la Cour d’appel de Paris.
– Parallèlement, le 7 octobre 2022, Schneider Electric a été mis en examen par un juge d’instruction, qui a exigé de Schneider Electric
une garantie bancaire de 20 millions d’euros (dont la validité a maintenant expiré) et un cautionnement de 80 millions d’euros.
```

**[S10] Schneider Electric | pages 574** (`Schneider_Electric-2025-02483`)

```text
SE est la mère. Pour l'exercice 2025, le produit net constaté au titre de l’intégration fiscale s’élève à 71 millions d’euros.
Schneider Electric SE est la tête d’intégration fiscale pour l’ensemble des filiales françaises détenues à plus de 95 %. Le montant des
reports déficitaires dont la société peut se prévaloir à ce titre est au 31 décembre 2025 de 1 560 millions d’euros.
Note 18 Engagements pris en matière de retraites
La société avait pris divers engagements vis-à-vis de ses dirigeants, cadres actifs et retraités. En 2015, la société a fermé ses régimes de
retraite supplémentaire. Depuis fin 2015, il n’existe plus aucun bénéficiaire actif. La société a externalisé auprès d’AXA France Vie ses
engagements au titre des retraités bénéficiaires des régimes de retraite supplémentaire.
Note 19 Engagements hors bilan
19.1 – Engagements dans des sociétés de personnes
La quote-part du passif vis-à-vis des tiers revenant à Schneider Electric SE du fait de la détention de titres de sociétés civiles est non
significative. Le montant du passif à l’égard des tiers dans les sociétés en nom collectif dont Schneider Electric SE détient des titres est
non significatif.
19.2 – Cautions, avals et garanties
Informations au titre des opérations non inscrites au bilan - Engagements donnés
Informations au titre des opérations non inscrites au bilan - Engagements reçus
19.3 – Instruments financiers
Les opérations de couverture du Groupe Schneider Electric, garantie de change et mise en œuvre d’instruments financiers sont réalisées
par la centrale de trésorerie du Groupe, Boissière Finance, filiale à 100 % de Schneider Electric Industries SAS, elle-même filiale à
100 % de Schneider Electric SE.
```

</details>

**Preuves de référence** (pages du PDF) :

- sch-14#1 : p563 : « …de 2 191 millions d'euros. • Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros. • La société a procédé au remboursement de quatre obligations arrivées à maturité pour un total de 1 800 millions d'euros. Par ailleurs, ell… » ; p583 : « …ontre 513 millions d’euros en 2024. La variation s’explique principalement par le produit des dividendes en provenance de Schneider Electric Industries SAS de 2 501 millions d’euros qui ont été versés en 2025, compensé partiellement par une augmentation des charges financières de 92 millions d’euros, par une variation nég… »

### Correctness

- [ ] oui [ ] non — [sch-14#1] (requis) Dividende de 2 501 millions d'euros reçu de Schneider Electric Industries SAS — valeur : 2501 M€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le montant de 2 501 millions d'euros reçu de Schneider Electric Industries SAS au cours de l'exercice 2025.

### Faithfulness

- [ ] oui [ ] non — « Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 5. u-tte-04 (réponse correcte, TotalEnergies)

**Question** : Quel budget TotalEnergies a-t-elle consacré à la recherche et développement en 2025 ?

**Statut** `answer`. **Réponse** : En 2025, TotalEnergies a consacré 810 millions de dollars en frais de recherche et développement (comptabilisés en charges d'exploitation, hors amortissements) ou plus d'un milliard de dollars en incluant l'innovation industrielle et le digital, avec 72% de ce budget R&D alloué aux énergies bas carbone et à la baisse de l'empreinte environnementale.

1. Les frais de recherche et développement encourus par TotalEnergies au cours de l'exercice 2025 et comptabilisés en charges d'exploitation (hors amortissements) s'élèvent à 810 millions de dollars. [sources : S3]
2. TotalEnergies a consacré également en 2025 plus d'un milliard de dollars à la R&D, l'innovation industrielle et les développements dans le domaine du digital. [sources : S7]
3. En 2025, 72% de notre budget R&D a été consacré aux énergies bas carbone (renouvelables, biomasse, batteries...) et à la baisse de l'empreinte environnementale. [sources : S1, S7]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 35** (`TotalEnergies-2025-00132`)

```text
d’activité en déployant des solutions numériques permettant d’améliorer
la performance des opérations industrielles, de réduire leur empreinte
environnementale ou d’apporter de nouveaux services à ses clients.
La R&D chez TotalEnergies
Notre ambition technologique
À l’appui de sa stratégie de transition, TotalEnergies a fortement
réorienté sa R&D au cours des dernières années. En 2025, 72% de notre
budget R&D(2) été consacré aux énergies bas carbone (renouvelables,
biomasse, batteries...) et à la baisse de l’empreinte environnementale à
travers les programmes CCUS et développement durable, contre 28% en
2017.
La maîtrise des technologies clés pour la transition énergétique doit être
source de différentiation. TotalEnergies a identifié six domaines
technologiques sur lesquels la Compagnie veut développer son
excellence, concentrer et amplifier ses efforts de recherche et
technologie (R&T) au travers de Programmes R&T Stratégiques
(Strategic R&T Programs ou SRTP), avec l’ambition d’y bâtir des
avantages compétitifs technologiques.
Ainsi en septembre 2025, la Compagnie s’est dotée de six Programmes
Stratégiques R&T :
La création de la branche OneTech, en septembre 2021, illustre la
dynamique engagée par la Direction générale pour mobiliser les équipes
et répondre aux nouveaux enjeux de TotalEnergies dans le cadre de sa
stratégie de transition. La mission de OneTech est d’apporter l’ensemble
des expertises techniques et de R&D dont TotalEnergies a besoin pour
mettre en œuvre sa stratégie.
– deux dans le domaine du Développement Durable : « Digital for HSE »
et « CO2 Techno Hub » ;
– deux en matière de Projets et Opérations : « Digital Plant » et « NZE
```

**[S2] TotalEnergies | pages 40** (`TotalEnergies-2025-00154`)

```text
– Saft mène des recherches pour développer des batteries toujours plus
À l’appui de sa stratégie de transition, TotalEnergies a fortement
réorienté sa R&D au cours des dernières années. TotalEnergies a
consacré 72% du budget R&D(1) de 2025 aux énergies bas carbone
(renouvelables, biomasse, batteries...) et à la baisse de l’empreinte
environnementale à travers les programmes CCUS et développement
durable, contre 28% en 2017.
Au-delà de la branche OneTech, les filiales Hutchinson et Saft Groupe
(Saft) mènent une R&D spécifique à leurs activités.
– La R&D de Hutchinson développe des solutions à fort contenu
sûres et performantes, notamment dans le domaine de la mobilité et
du stockage des énergies renouvelables, en utilisant l’intelligence
artificielle, le big data et les jumeaux numériques(2). En 2025, Saft a
poursuivi le développement d’un nouveau type de batterie intelligente,
plus efficace pour le stockage stationnaire et les véhicules électriques.
Cette technologie représente une véritable rupture dans le domaine
du stockage d’énergie mobile et stationnaire. Par ailleurs, l’alliance
lancée en 2023 soutenue par France 2030 et regroupant 6 partenaires
issus des mondes académiques et industriels, sous la coordination de
Saft,
poursuit
le
développement
de
batteries
de
nouvelles
technologies
lithium-ion
solide
destinées
à
des
applications
nécessitant une haute énergie ou une forte puissance tout en
présentant des performances de sécurité adaptées. Le programme
prend également en compte les enjeux liés à l’analyse de cycle de vie
et au recyclage des batteries afin de participer à la réduction de la
dépendance nationale aux matériaux critiques.
```

**[S3] TotalEnergies | pages 475** (`TotalEnergies-2025-02422`)

```text
Les effectifs 2025 consacrés à cette activité de recherche et
développement sont de 3 778 personnes (3 715 personnes en 2024 et
3 687 personnes en 2023).
Les frais de recherche et développement encourus par TotalEnergies au
cours de l’exercice 2025 et comptabilisés en charges d’exploitation (hors
amortissements) s’élèvent à 810 millions de dollars (805 millions de
dollars en 2024 et 774 millions de dollars en 2023), soit 0,40% du chiffre
d’affaires.
5.3
Amortissements et dépréciations des immobilisations corporelles et droits miniers
Les dotations aux amortissements et dépréciations des immobilisations corporelles et droits miniers se ventilent comme suit :
TotalEnergies — Document d’enregistrement universel 2025 475
```

**[S4] TotalEnergies | pages 40** (`TotalEnergies-2025-00153`)

```text
problèmes d’emballement thermique des batteries. Des premiers
succès ont été obtenus en 2025 avec notamment une commande
pour un système de refroidissement flexible pour des packs batteries
type bus et une première commande de prototypes pour un couvercle
supérieur en matériaux composites sur un pack batterie de véhicules
légers.
En plus du déploiement à grande échelle de technologies éprouvées
comme le solaire photovoltaïque, l’éolien ou les biocarburants, la
réduction d’émission de carbone nécessite également des ruptures
technologiques et le développement de chaînes de valeurs industrielles
totalement nouvelles comme l’hydrogène, les carburants de synthèse ou
le captage et le stockage du carbone. La Compagnie investit par ailleurs
dans l’expertise digitale et l’intelligence artificielle (IA) par le
développement de solutions pour accélérer sa transition (se reporter au
point 1.5.4) et celles de ses clients.
Dans le domaine maritime, un développement est en cours avec Saft
pour la fourniture de séparateurs de batterie isolant et dans le
domaine aéronautique pour des pièces composites destinées à
équiper un futur moteur électrique permettant l’hybridation de la
propulsion.
La Compagnie a investi 810 millions de dollars en 2025 dans sa R&D
ainsi que dans celle de ses filiales (contre 805 millions de dollars en 2024
et 774 millions de dollars en 2023) avec un effectif dédié de plus de
3 500 chercheurs.
– Saft mène des recherches pour développer des batteries toujours plus
À l’appui de sa stratégie de transition, TotalEnergies a fortement
réorienté sa R&D au cours des dernières années. TotalEnergies a
consacré 72% du budget R&D(1) de 2025 aux énergies bas carbone
```

**[S5] TotalEnergies | pages 179** (`TotalEnergies-2025-00922`)

```text
suivi de leurs recharges via leur application mobile, une assistance
dépannage ou encore une garantie mobilité 24/7. Enfin, en tant que
clients électricité, ils bénéficient également de l’accès à un large réseau
de bornes de recharge à un tarif avantageux pour leur recharge en
itinérance.
De la production d’électricité renouvelable à l’exploitation du service de
recharge, la Compagnie est présente sur l’ensemble de la chaîne de
valeur de la mobilité électrique.
À l’appui de sa stratégie de transition, TotalEnergies a fortement
réorienté sa R&D au cours des dernières années. En 2025, 72% de notre
budget R&D(2) a été consacré aux énergies bas carbone (renouvelables,
biomasse, batteries…) et à la baisse de l’empreinte environnementale, à
travers les programmes CCUS et développement durable, contre 28% en
2017.
4. Nouvelles énergies bas carbone
a. Nouvelles énergies bas carbone
La création de la branche OneTech, en septembre 2021, illustre la
dynamique engagée par la Direction générale pour mobiliser les équipes
et répondre aux nouveaux enjeux de TotalEnergies dans le cadre de sa
stratégie de transition. La mission de OneTech est d’apporter l’ensemble
des expertises techniques et de R&D dont TotalEnergies a besoin pour
mettre en œuvre sa stratégie.
La transition énergétique passe aussi par le développement d’énergies
bas carbone reposant sur la transformation de biomasse, de déchets,
l’utilisation d’hydrogène renouvelable, notamment dans le raffinage, ou à
plus long terme sur la production de molécules de synthèse (e-fuels)
associant hydrogène et CO2 comme matière première. TotalEnergies
développe donc ces nouvelles énergies : biocarburants, biogaz,
```

**[S6] TotalEnergies | pages 315** (`TotalEnergies-2025-01540`)

```text
|Coûts liés aux évolutions technologiques|Risque|TotalEnergies pourrait ne pas anticiper de manière adéquate les changements|
|liées aux enjeux climatiques||technologiques liés à ses principaux marchés, les attentes de ses clients, les évolutions|
|**Compagnie**||de son environnement concurrentiel ou de certains modèles d’affaires et ses<br>engagements de développement durable ou ne pas y répondre de manière appropriée|
|MT - LT||et à un rythme adapté.|
|||Un rythme d’innovation inadapté ou une évolution technologique ou de marché non|
|||anticipée ou non maîtrisée pourrait avoir des conséquences négatives sur les parts de|
|||marché de TotalEnergies, sur sa rentabilité, sur sa réputation, sur sa capacité à attirer|
|||les ressources humaines nécessaires.|
|||TotalEnergies a consacré 72% du budget R&D(1) de 2025 aux énergies bas carbone|
|||(renouvelables, biomasse, batteries…) et à la baisse de l’empreinte environnementale à|
|||travers les programmes CCUS et développement durable, contre 28% en 2017.|
|Coûts liés à l’évolution des règlementations|Risque|La multiplication des règlementations et les évolutions constantes, anticipées ou non,|
|en matière climatique||des cadres juridiques dans les pays où TotalEnergies exerce ses activités peuvent avoir|
```

**[S7] TotalEnergies | pages 334, 335** (`TotalEnergies-2025-01650`)

```text
TotalEnergies(4). Cette accélération de la croissance non organique du
secteur Integrated Power conduit la Compagnie à abaisser de 1 G$ son
objectif de dépenses annuelles d’investissement à 14-16 G$ par an sur la
période 2026-2030, dont 2-3 G$ par an pour Integrated Power, tout en
maintenant son objectif global de croissance de génération électrique à
l’horizon 2030 entre 100 et 120 TWh.
(1) Se reporter au glossaire pour la définition de cet indicateur.
(2) Se reporter au point 5.2.2.1 B. 2. - Action 5 qui décrit les projets "Storage as a Service".
(3) Le calcul des émissions nettes prend en compte des projets de puits de carbone fondés sur la nature, à partir de 2030.
(4) La transaction reste soumise aux processus d’information consultation et aux approbations réglementaires, pour une finalisation attendue mi 2026.
334
TotalEnergies — Document d’enregistrement universel 2025
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
Au global, TotalEnergies entend donc maintenir de manière constante un
effort d’investissement important dans les énergies bas carbone, et
principalement dans le secteur Integrated Power avec un effort
d’investissement de 3 à 4 G$ par an pour la période 2026-2030 dont
environ 1 G$ par an en moyenne sur cinq ans en actions dans le cadre
de l’opération avec EPH.
TotalEnergies a consacré également en 2025 plus d’un milliard de dollars
à la R&D, l’innovation industrielle et les développements dans le
domaine du digital, dont 72% du budget R&D(1) ont été consacrés aux
énergies bas carbone (renouvelables, biomasse, batteries...) et à la
baisse de l’empreinte environnementale à travers les programmes CCUS
```

**[S8] TotalEnergies | pages 335** (`TotalEnergies-2025-01651`)

```text
à la R&D, l’innovation industrielle et les développements dans le
domaine du digital, dont 72% du budget R&D(1) ont été consacrés aux
énergies bas carbone (renouvelables, biomasse, batteries...) et à la
baisse de l’empreinte environnementale à travers les programmes CCUS
et développement durable.
Dans le cadre de la taxonomie européenne, la Compagnie reporte ses
activités éligibles et alignées sur l’indicateur des CapEx(2). Les CapEx
éligibles ou alignés représentent respectivement 31% et 27% des
investissements en vue proportionnelle(3) en 2025, confirmant la
dynamique engagée depuis 2020 (se reporter au point 5.2.2.6).
Les investissements nets dans les énergies bas carbone comprennent
les investissements dans Integrated Power, les molécules bas carbone
(dont biocarburants, biogaz, recyclage du plastique, biopolymères,
carburants synthétiques, hydrogène et CCS) ainsi que dans les projets
de puits de carbone fondés sur la nature permettant, à partir de 2030, de
contribuer à la réduction de l’empreinte carbone de la Compagnie.
CapEx(a) éligibles et alignés
Vue proportionnelle(b)
CapEx Éligible
CapEx Aligné
34%
34%
30%
31%
Environ 35% des investissements nets de TotalEnergies devraient être
consacrés à développer de nouveaux projets pétroliers et gaziers à faible
coût et à faibles émissions, contribuant à la croissance de 3% de la
production d’hydrocarbures entre 2024 et 2030. Ces investissements
devraient être en particulier alloués à renforcer sa capacité de production
de GNL et soutenir sa production de pétrole, dans un contexte de
```

**[S9] TotalEnergies | pages 405, 406** (`TotalEnergies-2025-02098`)

```text
formations sont dispensées. Par ailleurs, TotalEnergies organise
régulièrement des sessions de formation et des actions de sensibilisation
TotalEnergies — Document d’enregistrement universel 2025 405
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
septembre 2020 et représentant un investissement prévu de plus de
500 millions d’euros. Il comprendra notamment des unités de
production de carburants d’aviation durables et de recyclage chimique
de plastiques, ainsi que la production d’électricité photovoltaïque et
son stockage par batteries. La CVDES signée entre les pouvoirs
publics et TotalEnergies, d’un budget de près de 5 millions d’euros
fléchés vers les bassins d’emplois de Grandpuits et de Gargenville, a
été clôturée, en 2024, avec, à date, 5 projets tiers accompagnés et
78 emplois programmés.
Les programmes de bourses internationales du secteur Exploration
Production contribuent à la fois à la promotion de l’excellence
pédagogique de l’enseignement supérieur français à travers le monde et
au développement des compétences des étudiants issus de pays hôtes.
Les boursiers internationaux, sélectionnés dans leur pays d’origine par la
filiale TotalEnergies concernée, s’engagent dans des programmes
académiques pluriannuels en France, du niveau bachelor jusqu’au
doctorat dans des domaines d’études très variés. En 2025, TotalEnergies
a financé et accompagné 100 étudiants boursiers issus de 6 pays
différents (Angola, Azerbaïdjan, Iraq, Mozambique, Nigéria, Rwanda).
– Sur la plateforme de Lacq, TotalEnergies recherche et instruit des
Transition énergétique juste et multi-énergies
TotalEnergies accompagne également les pays producteurs vers une
```

**[S10] TotalEnergies | pages 11, 12, 13** (`TotalEnergies-2025-00021`)

```text
de l’acquisition
de Direct Energie.
2023
TotalEnergies redevient
opérateur en Irak grâce
à un projet multi-énergies
(pétrole, gaz, électricité).
Total aquiert le business
GNL d'Engie et devient
le n°2 mondial du gaz naturel
liquéfié.
Total acquiert la société
d’exploration-production
Mærsk Oil & Gas A/S.
1998 à 2004
19
98 à 2004 Unis pour le
succès : la consolidation
2000
2001
2003
Total fusionne
avec Petrofina et
Elf Aquitaine.
TotalFinaElf
prend le nom
de Total.
Entrée en
production du
champ Girassol
sur le bloc 17 en
Angola.
TotalEnergies — Document d’enregistrement universel 2025 11
Présentation de la Compagnie – Rapport intégré
TotalEnergies, en un coup d’œil
1
1.1.3
Notre modèle d’affaires
Chaîne de valeur intégrée
Biogaz
Molécules bas carbone
12
TotalEnergies — Document d’enregistrement universel 2025
Présentation de la Compagnie – Rapport intégré
TotalEnergies, en un coup d’œil
1
Ressources & écosystème
Création de valeur partagée
Des expertises reconnues
Collaborateurs
101 513 collaborateurs
10,0 G$ consacrés aux salaires (charges sociales comprises)
Près de 170 nationalités
Près de 220 M€ dédiés à la formation
Plus de 510 000 jours de formation
93,4% des collaborateurs sont en CDI et les femmes représentent
39,2% des recrutements en CDI
Plus de 400 développeurs de talents pour l’accompagnement
des collaborateurs dans leur développement professionnel
87,9% des recrutements de la Compagnie et 70,5%
des recrutements de cadres concernent des personnes
d’une nationalité autre que française
Une innovation responsable
Clients
Budget R&D : 810 M$
```

</details>

**Preuves de référence** (pages du PDF) :

- u-tte-04#1 : p13 : « …a Compagnie et 70,5% des recrutements de cadres concernent des personnes d’une nationalité autre que française Une innovation responsable Clients Budget R&D : 810 M$ Chiffre d’affaires : 201 G$ 3e acteur mondial de GNL : volumes de GNL vendus de 43,9 Mt 15 centres de R&D dans le monde Des actifs industriels et commerciau… »

### Correctness

- [ ] oui [ ] non — [u-tte-04#1] (requis) Budget R&D de 810 M$ — valeur : 810 M$ — période : 2025 → **correct**, contexte : oui — Le montant de 810 millions de dollars pour la R&D en 2025 est explicitement mentionné dans les extraits S3, S4 et S10.
- [ ] oui [ ] non — affirmation supplémentaire « TotalEnergies a consacré plus d'un milliard de dollars en incluant l'innovation industrielle et le digital. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « 72% de ce budget R&D est alloué aux énergies bas carbone et à la baisse de l'empreinte environnementale. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Les frais de recherche et développement encourus par TotalEnergies au cours de l'exercice 2025 et comptabilisés en charges d'exploitation (hors amortissements) s'élèvent à 810 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « TotalEnergies a consacré également en 2025 plus d'un milliard de dollars à la R&D, l'innovation industrielle et les développements dans le domaine du digital. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2025, 72% de notre budget R&D a été consacré aux énergies bas carbone (renouvelables, biomasse, batteries...) et à la baisse de l'empreinte environnementale. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Les frais de recherche et développement encourus par TotalEnergies au cours de l'exercice 2025 et comptabilisés en charges d'exploitation (hors amortissements) s'élèvent à 810 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2 « TotalEnergies a consacré également en 2025 plus d'un milliard de dollars à la R&D, l'innovation industrielle et les développements dans le domaine du digital. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S7] → utile
- [ ] oui [ ] non — affirmation 3 « En 2025, 72% de notre budget R&D a été consacré aux énergies bas carbone (renouvelables, biomasse, batteries...) et à la baisse de l'empreinte environnementale. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3, citation [S7] → **inutile**

## 6. u-bnp-02 (réponse correcte, BNP Paribas)

**Question** : Quels sont les trois pôles opérationnels de BNP Paribas ?

**Statut** `answer`. **Réponse** : Les trois pôles opérationnels de BNP Paribas sont Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS).

1. L'organisation de BNP Paribas s'appuie sur trois pôles opérationnels : Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS). [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 6** (`BNP_Paribas-2025-00010`)

```text
métiers digitaux), l’assurance, la banque privée et la gestion d’actifs,
et la banque des grandes entreprises et institutionnels.
l’Assurance (BNP Paribas Cardif) ;
■
BNP Paribas Wealth Management,
■
■
L’organisation de BNP Paribas s’appuie sur trois pôles opérationnels :
Corporate & Institutional Banking   (CIB), Commercial, Personal
Banking & Services (CPBS) et Investment & Protection Services (IPS).
BNP Paribas Asset Management, renforcée   en 2025 par
l’intégration d’AXA Investment Managers,
Corporate & Institutional Banking regroupe :
■
BNP Paribas Real Estate,
■
Global Banking ;
■
■
Global Markets ;
■
IPS Investments ; en charge de la gestion du portefeuille de
participations industrielles et commerciales non cotées et
cotées de BNP Paribas.
Securities Services.
■
BNP Paribas SA est la maison mère du Groupe BNP Paribas.
Commercial, Personal Banking & Services regroupe :
■
les banques commerciales de la zone euro :
■
Banque Commerciale en France (BCEF),
■
■
BNL banca commerciale (BNL bc), Banque Commerciale en
Italie,
Banque Commerciale en Belgique (BCEB),
■
Banque Commerciale au Luxembourg (BCEL) ;
■
(1)
(2)
Chiffre au 31 décembre 2025 en ETP (Équivalent Temps Plein, effectifs comptabilisés au prorata de leur temps de travail) des CDI et des CDD ; les collaborateurs absents non
payés ne sont pas comptabilisés dans ces effectifs. Les chiffres des effectifs ont été arrondis, cette norme est également appliquée dans le chapitre 1.4 de la présentation des
pôles et des métiers.
```

**[S2] BNP Paribas | pages 318** (`BNP_Paribas-2025-01354`)

```text
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
8.l
PÉRIMÈTRE DE CONSOLIDATION
BNP   Paribas,   société anonyme, immatriculée en France, est la société tête du Groupe, qui détient des positions clés dans ses trois pôles
opérationnels : Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services
(IPS).
Au cours de l’exercice, la société mère n’a pas changé de dénomination sociale. BNP Paribas a son établissement principal en France et son
siège social sis au 16 boulevard des Italiens 75009 Paris, France.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
316
|Métiers Dénomination<br>BNP Paribas SA|Pays<br>France|31 décembre 2025<br>Méthode % contrôle % intérêt Réf.<br>(1)|Méthode<br>(1)|% contrôle|31 décembre 2024<br>% intérêt Réf.|
|---|---|---|---|---|---|
|BNPP SA (succ. Afrique du Sud)|Afrique du Sud|IG<br>100,0 %<br>100,0 %|IG|100,0 %|100,0 %|
|BNPP SA (succ. Allemagne)|Allemagne|IG<br>100,0 %<br>100,0 %|IG|100,0 %|100,0 %|
|BNPP SA (succ. Arabie Saoudite)|Arab. Saoudite|IG<br>100,0 %<br>100,0 %|IG|100,0 %|100,0 %|
```

**[S3] BNP Paribas | pages 709** (`BNP_Paribas-2025-03047`)

```text
valeur. Ce modèle, basé sur la diversification des risques, s’appuie sur trois pôles opérationnels, dont les expertises sont complémentaires :
Corporate & Institutional Banking (CIB)
met en relation les entreprises, qui ont des besoins de financement, et les clients
institutionnels, qui recherchent des opportunités d’investissement ;
■
(1)
Commercial, Personal Banking & Services (CPBS)
rassemble toutes les banques commerciales et plusieurs métiers spécialisés ;
■
(2)
Investment & Protection Services (IPS)
fédère les activités de protection, d’épargne, d’investissement et de services immobiliers.
■
(3)
➤GRAPHIQUE N° 2 : ORGANISATION DU GROUPE BNP PARIBAS
UN MODÈLE DIVERSIFIÉ ET INTÉGRÉ
Structure
ﬁnancière
solide
Corporate
& Institutional
Banking (CIB)
Commercial,
Personal Banking
& Services (CPBS) (2)
26,7 Md€
PNB
19 Md€
PNB(1)
Approche centrée
client, globale
et de long terme
Diversiﬁcation
Plateformes
& approches
sectorielle
& gestion prudente
intégrées
des risques
Investment
& Protection
Services (IPS)
6,9 Md€
dont 0,8 Md€ AXA IM (3)
PNB
(1) PNB: Produit Net Bancaire.
(2) Pour CPBS, le PNB intègre 2/3 de la Banque Privée.
(3) AXA IM est exclu des états de durabilité 2025.
Le modèle intégré du Groupe induit une forte cohésion entre tous les
métiers, renforce sa performance dans tous les environnements et
lui confère un réel avantage concurrentiel. Ce modèle équilibré et
résilient est centré sur les clients que BNP Paribas accompagne au
quotidien et dans la durée. La grande diversification de ce modèle
```

**[S4] BNP Paribas | pages 6** (`BNP_Paribas-2025-00009`)

```text
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation du Groupe
1.1
Présentation du Groupe
■
(2)
Fort de son modèle intégré et diversifié, BNP Paribas est un leader
des services bancaires et financiers en Europe. Le Groupe s’appuie
sur des franchises clients solides et des métiers avec des positions
fortes en Europe et favorables à l’international, stratégiquement
alignés pour mieux servir les clients et partenaires à long terme.
les banques commerciales hors zone euro, qui s’organisent
autour
d’Europe
Méditerranée,
couvrant
les
banques
commerciales en dehors de la zone euro, notamment en
Europe centrale, en Europe de l’Est, en Turquie et en
Afrique
;
les métiers spécialisés :
■
(1)
BNP Paribas Personal Finance,
■
Arval et BNP Paribas Leasing Solutions,
■
■
les Nouveaux Métiers Digitaux (Nickel, Floa, Lyf) et
BNP Paribas Personal Investors.
Investment & Protection Services regroupe :
■
Le Groupe est présent dans 64   pays et compte plus de
180   000   collaborateurs
, dont plus de 146   000 en Europe. Les
activités du Groupe sont diversifiées et intégrées au sein d’un modèle
distinctif regroupant des activités de banque commerciale en Europe
et à l’international, des services spécialisés (le crédit à la
consommation, les services de mobilité et de leasing, les nouveaux
métiers digitaux), l’assurance, la banque privée et la gestion d’actifs,
et la banque des grandes entreprises et institutionnels.
l’Assurance (BNP Paribas Cardif) ;
■
BNP Paribas Wealth Management,
■
■
L’organisation de BNP Paribas s’appuie sur trois pôles opérationnels :
```

**[S5] BNP Paribas | pages 243, 244** (`BNP_Paribas-2025-00998`)

```text
|Effet lié à l’hyperinflation en Turquie|(118)<br>0,7 %|(98)<br>0,6 %|
|Autres effets|76<br>- 0,4 %|139<br>- 0,9 %|
|Charge d’impôt sur les bénéfices|(4 207)<br>25,9 %|(4 001)<br>26,2 %|
|_Charge d’impôt courant_<br>(2)|_(3_ _890)_|_(3_ _013)_|
|_Charge d’impôt différé (cf. note_ _4.i)_|_(317)_|_(988)_|
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
Note 3 INFORMATIONS SECTORIELLES
Le Groupe est organisé en trois pôles opérationnels :
■
résultat des actifs adossant les fonds propres ou les contrats non
participatifs des entités d’assurance. En cas de cession en lien avec
ce portefeuille, les gains ou pertes réalisés sont alloués en résultat
au métier Assurance.
Corporate & Institutional Banking (CIB)   : ce pôle regroupe les
activités de Global Banking, Global Markets et Securities
Services ;
■
Les transactions entre les différents métiers du Groupe sont
conclues à des conditions commerciales de marché. Les informations
sectorielles sont présentées en prenant en compte les prix de
transfert négociés entre les différents secteurs en relation au sein du
Groupe.
Commercial, Personal Banking & Services (CPBS) : ce pôle réunit
les banques commerciales de la zone euro, avec la Banque
```

**[S6] BNP Paribas | pages 13** (`BNP_Paribas-2025-00030`)

```text
banques commerciales et les métiers spécialisés du Groupe.
■
BNP Paribas Leasing Solutions : un leader européen du
financement d’équipements professionnels dont le montant
total de ses encours sous gestion à fin décembre 2025 s’élève à
38,8 milliards d’euros ;
Employant plus de 100 000 collaborateurs, Commercial, Personal
Banking & Services a réalisé en 2025, 51 % des revenus des pôles
opérationnels de BNP Paribas (65 % pour les banques commerciales
et 35 % pour les métiers spécialisés).
■
Le pôle Commercial, Personal Banking & Services regroupe les
banques commerciales de BNP Paribas :
BNP Paribas Personal Finance : un leader du financement aux
particuliers en Europe au travers de ses activités de crédit à la
consommation, avec plus de 40 % des encours dédiés au
marché de l’automobile ;
■
■
dans les pays de la zone euro comprenant la France (BCEF),
l’Italie (BNL bc), la Belgique (BCEB opérant sous la marque BNP
Paribas Fortis) et le Luxembourg (BCEL opérant sous la marque
BGL BNP Paribas) ;
■
(1)
dans des pays « hors zone euro », et notamment en Ukraine,
Pologne, Turquie, Kosovo, Maroc
, Algérie et au travers d’une
participation en Chine.
BNP Paribas Personal Investors : une banque digitale de
premier plan en Allemagne, avec une large offre de détail axée
sur l’épargne et l’investissement pour 2,0 millions de clients, à
travers trois marques en Allemagne (Consorsbank, DAB BNP
Paribas et BNP Paribas Wealth Management – Private
Banking) ;
```

**[S7] BNP Paribas | pages 710** (`BNP_Paribas-2025-03049`)

```text
accompagner les clients sur le long terme dans la réalisation de
leurs projets et notamment dans leur transition vers une économie
plus durable en leur apportant des conseils et produits dédiés à leur
transition.
BNP Paribas évolue dans un environnement économique et financier
vaste, tant en termes d’activités financières que sur le périmètre
géographique, notamment en Europe, au Moyen‑Orient, en Afrique
(EMEA), en Asie Pacifique et aux Amériques.
(*) EMEA : Europe, Moyen‑Orient, Afrique.
Avec ses différentes entités et leurs ressources humaines, financières et techniques, BNP Paribas couvre plusieurs secteurs d’activité en créant
et distribuant des produits et services, comme présentés dans le tableau suivant :
➤TABLEAU N° 3 : PRÉSENTATION DES PRODUITS ET SERVICES DES PÔLES OPÉRATIONNELS DU GROUPE
CPBS
CIB
IPS
■
Collecte des dépôts
■
Services de financement (crédit, émission
obligataire, titrisation)
■
Crédit, collecte des dépôts et solutions
d’investissement pour une clientèle
de banque privée
■
■
Gestion de trésorerie pour les entreprises
et institutions financières
Distribution de services bancaires
(banque au quotidien, solutions flux)
■
Gestion d’actifs pour compte de tiers
pour tous types de clients
■
■
Activité primaire et secondaire sur
le marché de taux, change, crédit
et matières premières
■
Production et distribution de produits
d’assurance et d’épargne (dont Assurance
Vie) de personnes et de biens
Distribution de solutions d’épargne,
d’investissement (dont Assurance Vie)
et de prévoyance
■
■
Services sur instruments dérivés
et actions
Distribution de produits d’assurance
des biens et des personnes
■
Production et distribution de services
immobiliers et de gestion pour compte
de tiers
■
```

**[S8] BNP Paribas | pages 173** (`BNP_Paribas-2025-00712`)

```text
ACCOMPAGNER LA TRANSITION VERS
UNE ÉCONOMIE PLUS DURABLE
La stratégie de développement durable de BNP Paribas est traduite
opérationnellement dans son plan stratégique et repose sur trois
piliers.
1.
S’engager aux côtés de tous ses clients dans
la transition vers une économie durable et
bas‑carbone, en s’appuyant sur l’ensemble
des métiers et expertises du Groupe
Le Groupe s’est donné pour objectif de soutenir ses clients dans leur
transition bas‑carbone à hauteur de 200 milliards d’euros entre 2022
et 2025. A la fin de l’année 2025, cet objectif a été largement atteint
avec 252 milliards d’euros déployés, dont 73 milliards d’euros pour
la seule année 2025. Ce montant comprend les crédits et obligations
participant à la transition bas‑carbone ainsi que le soutien financier
apporté dans certains cas sous forme d’émissions privées, de conseil
financier ou d’introductions en Bourse. Cet objectif, porté par les
pôles Corporate and Institutional Banking (CIB) et Commercial &
Personal Banking Services (CPBS), a bénéficié à tous les clients du
Groupe dans de nombreux domaines tels que la rénovation des
logements et la mobilité durable, les énergies renouvelables et la
décarbonation des processus de production pour des entreprises de
toute taille.
(2)
La stratégie et les réalisations de BNP   Paribas en font un acteur
incontournable du financement de la transition énergétique et
écologique. A la fin de l’année 2025, selon Dealogic, BNP Paribas est
au premier rang mondial en termes d’obligations et de crédits
durables pour la troisième année consécutive, avec un montant total
de 69 milliards de dollars américains
```

**[S9] BNP Paribas | pages 707** (`BNP_Paribas-2025-03040`)

```text
gestion des risques, l’application des normes et les engagements
pris par le Groupe dans les publications relatives à la finance
durable. Il est présidé par le Directeur Général et les membres
permanents comptent notamment les représentants des trois pôles
opérationnels. Il s’est réuni cinq fois en 2025.
Les sujets suivants, prenant en considération des impacts, risques et
opportunités de l’activité de BNP   Paribas, ont notamment été
abordés :
La Direction Générale du Groupe BNP   Paribas s’appuie sur les
organes de contrôle et surveillance, et sur le dispositif de contrôle
interne existant au sein du Groupe afin de contrôler, gérer, surveiller
et proposer des objectifs en matière d’impacts, risques et
opportunités. Elle rapporte au Conseil d’administration.
insertion opérationnelle de l’alignement des portefeuilles de
crédit ;
■
revue des indicateurs de finance durable dans le tableau de
bord RSE ;
■
revue des propositions pour les états de durabilité 2025 ;
■
Le Directeur Général est responsable de l’organisation et des
procédures de contrôle interne et de l’ensemble des informations
requises par la loi au titre du rapport sur le contrôle interne comme
décrit dans les actes constitutifs du Groupe (voir chapitre   8
Informations générales, 8.7 Actes constitutifs et statuts).
Comité Exécutif
revue de l’exposition de crédit à la production d’énergies
bas‑carbone et d’énergies fossiles.
■
Comité d’infrastructure de la finance durable
Le Comité Exécutif constitue l’instance supérieure de pilotage de
BNP Paribas, sous la responsabilité du Directeur Général. Il se réunit
pour échanger des informations pertinentes et décider des
```

**[S10] BNP Paribas | pages 13, 14** (`BNP_Paribas-2025-00031`)

```text
premier plan en Allemagne, avec une large offre de détail axée
sur l’épargne et l’investissement pour 2,0 millions de clients, à
travers trois marques en Allemagne (Consorsbank, DAB BNP
Paribas et BNP Paribas Wealth Management – Private
Banking) ;
Communiqué de presse en date du 12 décembre 2025 : entrée en discussions exclusives avec Holmarcom en vue de la cession de BMCI au Maroc
(1)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
11
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation des pôles et des métiers
■
BCEF s’organise autour de 10 régions qui couvrent 135 territoires,
permettant d’assurer ainsi un niveau de proximité adapté à chaque
clientèle tout en maintenant les synergies entre les métiers.
■
Hello bank!, la principale banque digitale du Groupe en France,
en Belgique, en Allemagne via Consorsbank, compte 3,8 millions
de clients à fin décembre 2025. La Banque propose ainsi un
ensemble complet de solutions adaptées aux besoins des
différentes clientèles (particuliers, professionnels en France,
entrepreneurs, entreprises) ;
Banque
des
particuliers
et
des
entrepreneurs,
deux
marques : BNP
Paribas (réseau
d’agences
et
digital)
et
Hello Bank!, banque 100% digitale.
■
Particuliers et entrepreneurs :
Digital : BCEF offre à ses clients particuliers et entrepreneurs un
dispositif complet de relation en ligne, qui s’appuie sur :
■
un site internet mabanque.bnpparibas, vitrine digitale pour les
clients et accessible également aux non‑clients via l’espace
invité ;
■
les Nouveaux Métiers Digitaux tels que Nickel (fintech, avec
plus de 4,9 millions de comptes ouverts depuis sa création, qui
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-02#1 : p6 (fait texte : voir la page)
- u-bnp-02#2 : p6 (fait texte : voir la page)
- u-bnp-02#3 : p6 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-bnp-02#1] (requis) Corporate & Institutional Banking (CIB) → **correct**, contexte : oui — Le pôle Corporate & Institutional Banking (CIB) est bien cité comme l'un des trois pôles opérationnels.
- [ ] oui [ ] non — [u-bnp-02#2] (requis) Commercial, Personal Banking & Services (CPBS) → **correct**, contexte : oui — Le pôle Commercial, Personal Banking & Services (CPBS) est bien cité comme l'un des trois pôles opérationnels.
- [ ] oui [ ] non — [u-bnp-02#3] (requis) Investment & Protection Services (IPS) → **correct**, contexte : oui — Le pôle Investment & Protection Services (IPS) est bien cité comme l'un des trois pôles opérationnels.

### Faithfulness

- [ ] oui [ ] non — « L'organisation de BNP Paribas s'appuie sur trois pôles opérationnels : Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS). » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'organisation de BNP Paribas s'appuie sur trois pôles opérationnels : Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 7. lvmh-14 (réponse correcte, LVMH)

**Question** : Quelle est la rémunération brute globale des mandataires sociaux et du Comité exécutif de LVMH en 2025 ?

**Statut** `answer`. **Réponse** : Pour l'exercice 2025, la rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société s'élève à 80 millions d'euros, dont 1,2 million d'euros au titre de jetons de présence.

1. La rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société, pour l’exercice 2025, s’élève à 80 millions d’euros. [sources : S1]
2. Sur ce montant, 1,2 million d'euros sont au titre de jetons de présence. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 430** (`LVMH-2025-01892`)

```text
la quote‑part des frais communs revenant à la société LVMH
a donné lieu à facturation par Moët Hennessy à LVMH d’un
montant de 314,1 millions d’euros.
Compte tenu de la nature de l’activité de la Société telle que
décrite en Note 1.1, une part importante des autres achats et
charges externes est refacturée aux sociétés du Groupe, soit dans
le cadre de prestations d’assistance de gestion, soit dans le cadre
de refacturations de frais engagés pour‑compte.
7.
FRAIS DE PERSONNEL
7.1
Salaires
Compte tenu de la nature de l’activité de la Société, telle que
décrite en Note 1.1, une part importante de ces rémunérations est
refacturée aux sociétés du Groupe dans le cadre de prestations
d’assistance de gestion.
La rémunération brute globale des mandataires sociaux et
membres du Comité exécutif de la Société, pour l’exercice 2025,
s’élève à 80 millions d’euros, dont 1,2 million d’euros au titre de
jetons de présence.
7.2
Engagements en matière d’avantages post‑emploi :
pensions complémentaires de retraite et indemnités de départ en retraite
Ces engagements concernent principalement les membres du
Comité exécutif qui bénéficient, après une certaine ancienneté
dans leurs fonctions, d’un régime de retraite complémentaire dont
le montant est fonction de la moyenne des trois rémunérations
annuelles les plus élevées.
Cet engagement inclut les effets de la cristallisation des droits
au titre des régimes de retraites complémentaires vis‑à‑vis des
membres du Comité exécutif et de cadres dirigeants du Groupe,
suite à l’entrée en vigueur de la Loi Pacte et de l’ordonnance du
3 juillet 2019.
```

**[S2] LVMH | pages 401** (`LVMH-2025-01655`)

```text
Fondation dans le cadre de ses actions de mécénat. Les contri­
butions nettes correspondantes figurent en « Immobilisations
33.4
Organes de Direction
La rémunération globale des membres du Comité exécutif et du Conseil d’administration, au titre de leurs fonctions dans le Groupe,
s’analyse de la façon suivante :
L’engagement comptabilisé au 31 décembre 2025 au titre des avantages post‑emploi, net des actifs financiers dédiés, est un actif net
de 16 millions d’euros (contre un actif net de 13 millions d’euros au 31 décembre 2024 et de 5 millions d’euros au 31 décembre 2023).
34. ÉVÉNEMENTS POSTÉRIEURS À LA CLÔTURE
Aucun événement significatif n’est intervenu entre le 31 décembre 2025 et la date d’arrêté des comptes par le Conseil d’administration,
le 27 janvier 2026.
399
Document d’enregistrement universel 2025
|(en millions d’euros)<br>Facturations d’Agache au groupe LVMH<br>Montant dû au 31 décembre<br>Facturations du groupe LVMH à Agache|2025<br>(3)<br>(1)<br>18|2024<br>(2)<br>-<br>19|2023<br>(3)<br>(1)<br>14|
|---|---|---|---|
|Montant à recevoir au 31 décembre|6|6|5|
```

**[S3] LVMH | pages 315, 316** (`LVMH-2025-01279`)

```text
et avantages en nature), ainsi que les rémunérations versées
au titre du mandat d’Administrateur et la valorisation à la date
de leur attribution, des actions de performance attribuées.
Ces éléments de rémunération figurent au point 2.1.2 du
présent document. La fonction de Président‑directeur général
est occupée par la même personne depuis plus de cinq années.
La fonction de Directeur général délégué ayant pris fin au
18 avril 2024, la rémunération fixe de mandataire social avait
été remontée en équivalent temps plein sur l’année et ajoutée
aux éléments variables versés et actions de performance
attribuées en 2024 pour les besoins du calcul des ratios 2024
(soit une rémunération totale de 7 028 141 euros en 2024) et
aucun ratio n’est applicable à compter de 2025. La mention
« NA » est donc reportée dans les tableaux ci‑dessous ;
• pour les salariés, les rémunérations retenues sont les
rémunérations brutes versées (fixes, variables et avantages en
nature), ainsi que le cas échéant la participation et l’intéres­
sement versés et la valorisation à la date de leur attribution
des actions de performance attribuées ;
• l’indicateur de performance de la Société retenu est le Résultat
Opérationnel Courant consolidé du Groupe (« ROC ») tel qu’il
ressort du compte de résultat consolidé du Groupe.
313
Document d’enregistrement universel 2025
Gouvernement d’entreprise
Rémunération des mandataires sociaux
Performance de la Société
LVMH SE
(a) L’évolution positive de la rémunération du Président‑directeur général en 2022 reflétait essentiellement l’absence de rémunération variable payée en 2021 dans le contexte de la crise
```

**[S4] LVMH | pages 306** (`LVMH-2025-01224`)

```text
Au titre de l’exercice 2025, LVMH a versé aux membres de son Conseil d’administration ainsi qu’aux Censeurs un montant brut
de 1 181 625 euros.
304 Document d’enregistrement universel 2025
|2.2.1.1.1 Rémunérations au titre du mandat d’Administrateur|Col2|Col3|Col4|
|---|---|---|---|
```

**[S5] LVMH | pages 308, 309** (`LVMH-2025-01250`)

```text
|**Rémunération variable**<br>—	 LVMH<br>- <br>- <br>—	 sociétés contrôlées<br>668 450<br>156 000(b)|-<br>-<br>156 000<br>120 260(b)|
|**Rémunération exceptionnelle**<br>—	 LVMH<br>- <br>- <br>—	 sociétés contrôlées<br>-<br>250 000(b) (c)|-<br>-<br>250 000(c)<br>262 440(b)|
|**Avantages en nature**<br>—	 LVMH<br>- <br>- <br>—	 sociétés contrôlées<br>224 722(d)<br>124 722(e)|-<br>-<br>18 541(f)<br>18 541(f)|
|**Total**<br>**1 680 672**<br>**1 318 222**|**990 541**<br>**967 241**|
Gouvernement d’entreprise
Rémunération des mandataires sociaux
2.2.1.2  Options attribuées et options levées par les mandataires sociaux non dirigeants de la Société
Aucun plan d’options n’a été ouvert par la Société en 2025 et aucun plan d’options n’était en vigueur en 2025.
2.2.1.3  Actions de performance attribuées durant l’exercice aux mandataires sociaux non dirigeants de la Société
Actions attribuées provisoirement durant l’exercice aux mandataires sociaux non dirigeants de la Société
Actions attribuées définitivement durant l’exercice aux mandataires sociaux non dirigeants de la Société
```

**[S6] LVMH | pages 306** (`LVMH-2025-01223`)

```text
En outre, les rémunérations brutes versées par la Société aux Censeurs au titre de leur mandat, en 2025 s’élèvent à :
(a) Cessation du mandat de Censeur à l’issue de l’Assemblée générale du 17 avril 2025.
Au titre de l’exercice 2025, LVMH a versé aux membres de son Conseil d’administration ainsi qu’aux Censeurs un montant brut
de 1 181 625 euros.
304 Document d’enregistrement universel 2025
|2.2.1.1.1 Rémunérations au titre du mandat d’Administrateur|Col2|Col3|Col4|
|---|---|---|---|
```

**[S7] LVMH | pages 316** (`LVMH-2025-01281`)

```text
(b) Afin de permettre une meilleure lisibilité des tableaux des ratios d’équité relatifs à LVMH SE et à LVMH Holding, les éléments de calcul concernant Monsieur Antonio Belloni,
Directeur général délégué jusqu’au 18 avril 2024, ont été conservés, bien qu’il n’ait plus été mandataire social en 2025.
314
Document d’enregistrement universel 2025
|Col1|2021|2022|2023|2024|2025|
|---|---|---|---|---|---|
|Critère(s) financier(s)|ROC|ROC|ROC|ROC|ROC|
|Évolution du ratio (en %) par rapport à l’exercice précédent|106,51 %|22,77 %|8,30 %|- 14,17 %|- 9,28 %|
|Évolution annuelle<br>Évolution de la rémunération<br>du Président‑directeur général (en %)|2021<br>- 25,77 %|2022<br>38,60 % (a)|2023<br>- 0,05 %|2024<br>0,01 %|2025<br>0,00 %|
|---|---|---|---|---|---|
|Évolution de la rémunération moyenne des salariés_(en %)_|227,43 %|- 55,84 %|40,18 %|18,62 %|11,78 %|
|Ratio par rapport à la rémunération moyenne des salariés|0,56|1,76|1,26|1,06|0,95|
```

**[S8] LVMH | pages 316** (`LVMH-2025-01280`)

```text
Gouvernement d’entreprise
Rémunération des mandataires sociaux
Performance de la Société
LVMH SE
(a) L’évolution positive de la rémunération du Président‑directeur général en 2022 reflétait essentiellement l’absence de rémunération variable payée en 2021 dans le contexte de la crise
sanitaire. La rémunération variable versée en 2022 retrouvait strictement son niveau de 2020.
(b) Afin de permettre une meilleure lisibilité des tableaux des ratios d’équité relatifs à LVMH SE et à LVMH Holding, les éléments de calcul concernant Monsieur Antonio Belloni,
Directeur général délégué jusqu’au 18 avril 2024, ont été conservés, bien qu’il n’ait plus été mandataire social en 2025.
LVMH Holding
(a) L’évolution positive de la rémunération du Président‑directeur général en 2022 reflétait essentiellement l’absence de rémunération variable payée en 2021 dans le contexte de la crise
sanitaire. La rémunération variable versée en 2022 retrouvait strictement son niveau de 2020.
(b) Afin de permettre une meilleure lisibilité des tableaux des ratios d’équité relatifs à LVMH SE et à LVMH Holding, les éléments de calcul concernant Monsieur Antonio Belloni,
Directeur général délégué jusqu’au 18 avril 2024, ont été conservés, bien qu’il n’ait plus été mandataire social en 2025.
314
Document d’enregistrement universel 2025
```

**[S9] LVMH | pages 302** (`LVMH-2025-01208`)

```text
indépendant, déroger à la politique de rémunération, dès lors
que cette dérogation est temporaire, conforme à l’intérêt social et
nécessaire pour garantir la pérennité ou la viabilité de la Société.
La faculté de dérogation à la politique de rémunération dont
dispose le Conseil d’administration s’applique à l’ensemble des
éléments de rémunération étant précisé que les modifications
peuvent, le cas échéant, entraîner une augmentation ou une
diminution des éléments de rémunération concernés.
La rémunération fixe, variable et exceptionnelle des dirigeants
mandataires sociaux et des Administrateurs exerçant des fonctions
exécutives au sein du Groupe ainsi que l’attribution gratuite
d’actions à ces mandataires sociaux est décidée chaque année
par le Conseil d’administration, après avoir pris connaissance
des recommandations du Comité des rémunérations et en tenant
2.1
Politique de rémunération
2.1.1
Mandataires sociaux non dirigeants
2.1.1.1  Rémunération des mandataires sociaux
au titre de leur mandat
Les règles de répartition de cette rémunération entre les Admi­
nistrateurs demeurent inchangées. La rémunération s’exprime
en unités dont le nombre et le montant sont fixés comme suit :
• le montant de chaque unité correspond au montant maximum
fixé par l’Assemblée générale divisé par le nombre d’unités
à servir, dans la limite d’un plafond fixé à 25 875 euros ;
• le nombre d’unités attribuées aux Administrateurs est fixé
ainsi :
(i)
pour chaque Administrateur ou Censeur exerçant au sein
du groupe LVMH des fonctions salariées ou de dirigeant
mandataire social : une unité ;
(ii) pour chaque Administrateur ou Censeur n’exerçant pas
```

**[S10] LVMH | pages 309, 310** (`LVMH-2025-01253`)

```text
|Bénéficiaires|Société<br>ayant attribué<br>les actions|Date du plan|Nombre<br>d’actions de<br>performance|
|---|---|---|---|
|Alexandre Arnault|LVMH|27/10/2022|352|
|Antoine Arnault|LVMH|27/10/2022|482|
|Delphine Arnault|LVMH|27/10/2022|1 696|
|Frédéric Arnault|LVMH|27/10/2022|352|
|(en euros)|2025|2024|
|---|---|---|
|Rémunérations attribuées au titre de l’exercice (détail point 2.2.2.1.2)|3 454 603|3 454 603|
|Valorisation des options attribuées au cours de l’exercice|-|-|
|Valorisation des actions gratuites de performance ayant fait l’objet|||
|d’une attribution provisoire au cours de l’exercice(a)|4 483 275|4 483 313|
|**Total**|**7 937 878**|**7 937 916**|
Gouvernement d’entreprise
Rémunération des mandataires sociaux
2.2.2.1.2  Récapitulatif des rémunérations des dirigeants mandataires sociaux
Bernard Arnault – Président‑directeur général – Tableau 2 Annexe 4 du Code AFEP/MEDEF
(a) Sous réserve de l’approbation par l’Assemblée générale du 23 avril 2026 (14e résolution).
(b) Montant approuvé lors de l’Assemblée générale du 17 avril 2025 (11e résolution) et versé au titre de l’exercice précédent.
```

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-14#1 : p430 : « …d’assistance de gestion. La rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société, pour l’exercice 2025, s’élève à 80 millions d’euros, dont 1,2 million d’euros au titre de jetons de présence. 7.2 Engagements en matière d’avantages post‑emploi : pensions complémentaires de… »

### Correctness

- [ ] oui [ ] non — [lvmh-14#1] (requis) Rémunération brute globale des mandataires sociaux et du Comité exécutif de 80 millions d'euros — valeur : 80 M€ — période : 2025 → **correct**, contexte : oui — Le montant de 80 millions d'euros pour l'exercice 2025 est explicitement mentionné dans l'extrait S1.
- [ ] oui [ ] non — affirmation supplémentaire « dont 1,2 million d'euros au titre de jetons de présence » → **correct**

### Faithfulness

- [ ] oui [ ] non — « La rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société, pour l’exercice 2025, s’élève à 80 millions d’euros. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Sur ce montant, 1,2 million d'euros sont au titre de jetons de présence. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « La rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société, pour l’exercice 2025, s’élève à 80 millions d’euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Sur ce montant, 1,2 million d'euros sont au titre de jetons de présence. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 8. saf-03 (réponse correcte, Safran)

**Question** : De combien a progressé en 2025 le chiffre d'affaires des services pour moteurs civils de Safran, en dollars ?

**Statut** `answer`. **Réponse** : En 2025, le chiffre d'affaires des services pour moteurs civils de Safran (en dollars américains) est en hausse de 30 %.

1. Le chiffre d'affaires des Services pour moteurs civils (en dollars américains) est en hausse de 30 % [sources : S5, S8]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 5, 6** (`Safran-2025-00008`)

```text
12,3 Mds€
Chiffre
d’affaires
15,7 Mds€
Chiffre
d’affaires
31 329 M€
chiffre d’affaires
+ 14,7 % par
rapport à 2024
AIRCRAFT
INTERIORS
3,3 Mds€
Chiffre
d’affaires
* Critère de classement : chiffre d’affaires, source : Safran.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
3
3
Éditorial
INTRODUCTION
Éditorial
MESSAGE
DU PRÉSIDENT
DU CONSEIL
D’ADMINISTRATION
ET DU DIRECTEUR
GÉNÉRAL
année 2025 aura été remarquable
pour Safran, avec une demande extrêmement
soutenue dans l’ensemble de nos secteurs
d'activité, civils comme militaires.
L’
Ross McInnes —
Président du Conseil d’administration
Le traﬁ c aérien a poursuivi sa croissance et
un nombre record de passagers a été transporté
dans le monde, ce qui s’est traduit par une activité
d’après-vente pour moteurs civils supérieure aux
prévisions initiales. Un nombre record de moteurs
LEAP a été livré, atteignant un sommet historique
de 1 802 unités, soit une progression de 28 %
par rapport à 2024. La robustesse de nos carnets
de commandes nous offre une bonne visibilité
à long terme. Nous avons notamment signé
d’importantes commandes de moteurs LEAP
avec ANA, Ryanair, Malaysia Aviation Group,
Riyadh Air, qui a également choisi nos roues et
freins. Emirates a sélectionné nos sièges Business
et Economy pour ses Boeing 777 et A380, ce qui
a conduit à la création d’une joint-venture en vue
d’implanter un site d’assemblage à Dubaï. Enﬁ n,
```

**[S2] Safran | pages 16** (`Safran-2025-00026`)

```text
10
-
0
-10
3 921 M€
Cash-flow libre en hausse
de 23 % par rapport à 2024
31/12/25
31/12/24
31/01/25
31/10/25
30/11/25
31/01/26
31/07/25
31/05/25
31/03/25
13/03/26
31/08/25
29/02/25
28/02/26
30/06/25
30/09/25
30/04/25
1 238 M€
Investissements corporels
Notation de crédit long terme :
A- avec perspective stable (S&P)
(1)
Principales hypothèses des perspectives 2026
Hausse ~ 15 % des livraisons de moteurs LEAP.
Hausse ~ 15 % du chiffre d’affaires pièces de rechange pour moteurs civils (en dollars US).
Hausse ~ 20 % du chiffre d’affaires des services pour moteurs civils (en dollars US).
Le principal facteur de risque est la capacité de production de la chaîne d’approvisionnement.
Résultat opérationnel courant
Cash-ﬂ ow libre (2)
Chiffre d’affaires
(en milliards d’ euros)
(en milliards d’ euros)
(en milliards d’ euros)
Hausse d’environ
12 à 15 %
Entre
4,4 et 4,6
31,3
Entre
6,1 et 6,2
3,9
5,2
2025
Perspectives
2025
Perspectives
2025
Perspectives
2026
2026
2026
(1)
À périmètre constant (hors Safran Passenger Innovations), au taux spot EUR/USD de 1,15 et au taux couvert EUR/USD de 1,12.
(2)
Impact estimé de -470 M€ associé à la contribution exceptionnelle française à l’impôt sur les sociétés. Les perspectives de cash-flow libre sont fonction du calendrier de
paiement de certains acomptes et du rythme de paiement des clients étatiques.
(3)
```

**[S3] Safran | pages 38** (`Safran-2025-00080`)

```text
avec 234 moteurs livrés contre 195 un an plus tôt. Notamment
pour le moteur GE9X, qui équipera de façon exclusive le futur
avion Boeing  777X, Safran a poursuivi les activités techniques,
industrielles et associées à la montée en cadence pour l’entrée
en service de l’appareil, attendue par l’avionneur en 2027.
23  turbines à gaz LM6000  (relatives au moteur CF6) ont aussi
été livrées (contre 21 turbines LM6000 en 2024).
Afin de répondre aux attentes des opérateurs de disposer d’une
offre de maintenance compétitive, CFM International développe
un réseau MRO Ouvert (Open MRO) visant à développer les
activités de maintenance, réparation et révision, par des acteurs
externes reconnus. Dans ce cadre, MTU Maintenance Dallas
(États-Unis) a intégré en 2025 son réseau d’ateliers Premier MRO.
Ces ateliers bénéficient du plus haut niveau de formation et de
soutien de la part de CFM, ainsi que d’un accès accru à des
technologies exclusives de révision et de réparation.
Pour les autres moteurs civils, notamment ceux de forte puissance
où Safran détient une participation minoritaire, le Groupe bénéficie
aussi de revenus issus des activités d’après-vente des motoristes.
Pièces de rechange et contrats de services pour les moteurs
civils  : portées par un solide trafic aérien et un faible taux de
retrait des avions, les activités d’après-vente ont été nettement
plus soutenues en 2025 qu’initialement prévu. Le chiffre
d’affaires des Pièces de rechange pour moteurs civils  (1) (en
dollars américains) a augmenté de 17,6 %, principalement grâce
```

**[S4] Safran | pages 10, 11** (`Safran-2025-00017`)

```text
d’atterrissage et de freinage
Toilettes
et gestion de l’eau
Roues et freins carbone
Moteurs
Électroniques
de régulation (FADEC)
Génération et distribution
de l’énergie
Systèmes carburant et inertage
Systèmes de gestion de ﬂuides
Protections anti-gel et dégivrage
L’ADN de Safran au cœur de nos activités
Haute intensité technologique :
innovation, ingénierie de pointe
et maîtrise industrielle sur
des systèmes complexes.
Après-vente solide :
une base installée et des
services qui prolongent la
valeur sur tout le cycle de vie.
Sûreté & mission critique :
des équipements dont
la performance contribue
à la sécurité et la continuité
des opérations.
Croissance rentable :
discipline rigoureuse
d’exécution et allocation
de capital au service d’une
performance durable.
8
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
INTRODUCTION
Profil du Groupe
Propulsion
Équipements
& Défense
RÉPARTITION DU
CHIFFRE D’AFFAIRES 2025
65 % Services
35 % Première monte
RÉPARTITION
DU CHIFFRE
D’AFFAIRES 2025
39 % Services
61 % Première
monte
Safran est un motoriste complet(1) pour le compte des avionneurs
(civils et militaires) et des hélicoptéristes. Afin de gagner
en efficacité économique et de partager ses risques, Safran
a développé les moteurs CFM56® et LEAP® en partenariat avec
GE Aerospace dans le cadre de CFM International, co-entreprise
à 50/50 créée dans les années 1970, et renouvelée jusqu’en 2050.
Safran facilite également l’accès à l’espace au travers de sa
participation à hauteur de 50 % dans la co-entreprise ArianeGroup.
```

**[S5] Safran | pages 71** (`Safran-2025-00232`)

```text
des avions, les activités d’après-vente ont été nettement plus
soutenues en 2025 qu’initialement prévu. Le chiffre d'affaires
des Pièces de rechange pour moteurs civils (en dollars
américains) a augmenté de 17,6 %, principalement grâce au
CFM56, ce qui se traduit par une hausse du nombre de
passages en atelier et des opérations de maintenance plus
riches en contenu. Les moteurs de forte puissance ont
également bénéficié de l'augmentation du trafic des avions
long-courriers, qui dépasse désormais les niveaux pré-Covid.
Les pièces de rechange pour moteurs LEAP ont également
contribué, soutenues par l’augmentation du nombre de
passages en atelier réalisés chez des tiers. Le chiffre d'affaires
des Services pour moteurs civils (en dollars américains) est en
hausse de 30  %, principalement porté par le LEAP dans le
cadre de contrats à l’heure de vol.
Les activités de services s’inscrivent en hausse de 13,5  %,
principalement grâce à la demande de produits Cabin (pièces
de rechange et systèmes de gestion de l’air), en particulier
de clients du Moyen-Orient, d’Asie et des Amériques. Seats a
également contribué à la hausse grâce à des volumes plus
importants de pièces de rechange et de services, ainsi qu'à
un effet de prix favorables.
Les livraisons de LEAP ont atteint un nombre record de
1 802 moteurs, en hausse de 28 % par rapport aux 1 407 moteurs
livrés en 2024 (562 livraisons au 4e trimestre, en hausse de 49 %
par rapport au 4e  trimestre 2024), illustrant une solide
performance industrielle.
Le chiffre d’affaires des activités de première monte marque
```

**[S6] Safran | pages 11** (`Safran-2025-00018`)

```text
GE Aerospace dans le cadre de CFM International, co-entreprise
à 50/50 créée dans les années 1970, et renouvelée jusqu’en 2050.
Safran facilite également l’accès à l’espace au travers de sa
participation à hauteur de 50 % dans la co-entreprise ArianeGroup.
P O S I T I O N S S T R AT É G I Q U E S
No 1 mondial des moteurs d’avions civils court et moyen-courriers
(en partenariat avec GE Aerospace)
No 1 mondial sur les moteurs d’hélicoptères
Positions fortes dans les programmes militaires
(combat et transport) européens
32 407
collaborateurs
50 % du chiffre
d’affaires 2025
du Groupe
15,7 Mds€
Chiffre d’affaires
Safran est l’un des équipementiers leaders
mondiaux, assurant des fonctions critiques dans
l’aéronautique et la défense avec les systèmes
d’atterrissage, d’orientation et de freinage,
les nacelles, la chaîne électrique et l’ingénierie
associée. Sa division Aerosystems offre des
systèmes de sécurité (toboggans, masques
à oxygène, génération d’oxygène embarqué, etc.)
et des systèmes de gestion des fluides. En 2025,
le Groupe a acquis les activités d’actionnement
et de commandes de vol de Collins Aerospace,
se positionnant comme un des leaders du secteur
et de manière optimale pour les programmes
aéronautiques de prochaine génération.
Dans le secteur de la défense, Safran dispose
d’un portefeuille de produits diversifiés et adaptés
à la transformation du champ de bataille :
optronique, solutions de positionnement,
navigation et temps, drones et solutions
```

**[S7] Safran | pages 32, 33** (`Safran-2025-00057`)

```text
correspondant à son niveau de participation dans le programme.
Ce type d’accord est, par exemple, appliqué sur les programmes
de moteurs de forte puissance (CF6, GE90, GEnx, GP7200,
GE9X…).
(1)
Graphique à titre illustratif et hors R&T.
30
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
Les activités
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
NOMBRE DE MOTEURS DE SÉRIES CFM56 ET LEAP PRODUITS
2 500
2 000
1 500
1 000
500
0
2022 2023 2024 2025
2017
2018
2019
2021
2020
2016
2015
2013
2014
2012
2011
2010
2009
2008
2007
2006
2005
2004
CFM56
LEAP
Moteurs civils de forte puissance
(plus de 50 000 livres de poussée)
En 2025, les programmes des moteurs CFM56 et LEAP génèrent 68 %
du chiffre d’affaires des activités de propulsion de Safran (en tenant
compte des activités de rechange et maintenance/réparation).
Le Groupe est présent avec GE Aerospace dans cette gamme en
tant que Risk and Revenue Sharing Partner. Le niveau de participation
de Safran varie de 7  % à 24  % dans plusieurs programmes de
moteurs en cours de production série, tels que :
◼le CF6-80C équipant le Boeing 767 (10 %), ou le GE90 équipant
le Boeing 777 (23,7 % pour la version GE90–115 actuellement en
production) ;
Les moteurs CFM56 équipent les avions monocouloirs commerciaux
d’Airbus (famille A320ceo)  (1) et de Boeing (États‑Unis) (famille
d’appareils Boeing 737 Classic et Boeing 737 NG). C’est aujourd’hui le
```

**[S8] Safran | pages 38** (`Safran-2025-00081`)

```text
retrait des avions, les activités d’après-vente ont été nettement
plus soutenues en 2025 qu’initialement prévu. Le chiffre
d’affaires des Pièces de rechange pour moteurs civils  (1) (en
dollars américains) a augmenté de 17,6 %, principalement grâce
au CFM56, ce qui se traduit par une hausse du nombre de
passages en atelier et des opérations de maintenance plus
riches en contenu. Les moteurs de forte puissance ont
également bénéficié de l’augmentation du trafic des avions
long-courriers, qui dépasse désormais les niveaux pré-Covid.
Les pièces de rechange pour moteurs LEAP ont également
contribué, soutenues par l’augmentation du nombre de
passages en atelier réalisés chez des tiers. Le chiffre d’affaires
des Services pour moteurs civils (2) (en dollars américains) est en
hausse de 30 %, principalement porté par le LEAP dans le cadre
de contrats à l’heure de vol.
Ainsi en 2025, pour les moteurs de forte puissance GE90, de
nouveaux contrats de services ont été signés, étendus,
restructurés ou renouvelés par GE Aerospace, notamment avec
Qatar Airways (Qatar), Air India (Inde), EVA (Taïwan), China
Airlines (Taïwan), Korean Air (Corée du Sud) ou encore avec les
opérateurs chinois China Southern et Air China Cargo. Pour le
moteur GP7200 d’Engine Alliance (États-Unis), la décision prise
par Emirates (Émirats arabes unis), son principal opérateur, de
prolonger l’exploitation des appareils A380 jusqu’au début des
années 2040, a généré un important volume d’activités
industrielles pour répondre aux besoins.
(1)
```

**[S9] Safran | pages 30, 31** (`Safran-2025-00051`)

```text
MRO – Maintenance, Repair and Overhaul : maintenance, réparation et révision.
28
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
Les activités
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.2
LES ACTIVITÉS
1.2.1
Propulsion
Safran est un motoriste complet (1) pour le compte des avionneurs (commerciaux, militaires, etc.) et des hélicoptéristes. Afin de gagner en
efficacité économique et de partager ses risques, Safran a développé les moteurs CFM56 et LEAP en partenariat avec GE Aerospace dans
le cadre de CFM International, co-entreprise à 50/50 créée dans les années 1970, et renouvelée jusqu’en 2050. Safran facilite également
l’accès à l’espace au travers de sa participation à hauteur de 50 % dans la co-entreprise ArianeGroup.
Cette activité se décompose en quatre secteurs principaux :
Chiffres clés en données ajustées
CHIFFRE D’AFFAIRES DE SAFRAN
PROPULSION : PART DES ACTIVITÉS DE SERVICES
11 %
Aircraft Interiors
35 %
Première
monte
50 %
PROPULSION
39 %
Équipements
65 %
Services
& Défense
(1)
Le cash-flow libre correspond à la capacité d’autofinancement minorée de la variation du besoin en fonds de roulement et des investissements incorporels
et corporels.
(2)
Nets des produits de cession.
(3)
Inscrits au 31 décembre de l’exercice, intégrant CDD et CDI.
(1)
Safran est présent sur toutes les parties du moteur et sur tous les segments de marché de la propulsion.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
29
```

**[S10] Safran | pages 11, 12** (`Safran-2025-00020`)

```text
intérieurs d’avions s’adresse autant aux avionneurs qu’aux loueurs
d’avions et aux opérateurs. En 2025, Safran a conclu un accord définitif
avec la société Kingswood Capital Management, en vue de la cession
de Safran Passenger Innovations, la division de Safran spécialisée dans
les solutions de divertissement et de connectivité à bord des avions.
La transaction a été réalisée début 2026.
P O S I T I O N S S T R AT É G I Q U E S
N° 2 européen
• systèmes optroniques
No 1 mondial des intérieurs d’avions
18 188
collaborateurs
12,3 Mds€
Chiffre d’affaires
11 % du chiffre
d’affaires 2025
du Groupe
3,3 Mds€
Chiffre d’affaires
39 % du chiffre d’affaires
2025 du Groupe
55 292
collaborateurs
(1)
Safran est présent sur toutes les parties du moteur et sur tous les segments
de marché de la propulsion.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
9
INTRODUCTION
Profil du Groupe
Répartition
géographique
des effectifs
et des
établissements
ﬁ n 2025 (1)
AMÉRIQUES
28 000
collaborateurs
UN ACTEUR
MONDIAL
DE PREMIER PLAN
55
29
11
Nombre
d’établissements (2)
Activités
de R&D et
de production
EUROPE
67 000
collaborateurs,
dont 54 000 en France
Activités
de services,
maintenance
et réparation
103
20
29
La présence
mondiale de Safran
permet d’entretenir
des relations fortes et
durables avec ses clients
et la plupart des acteurs
du secteur aéronautique et
des compagnies aériennes.
Elle reﬂ ète la volonté
du Groupe de proposer
à ses clients des services
réactifs et de proximité.
Activités
commerciales
et administratives
et bureaux de
représentation
```

</details>

**Preuves de référence** (pages du PDF) :

- saf-03#1 : p38 : « …n du nombre de passages en atelier réalisés chez des tiers. Le chiffre d’affaires des Services pour moteurs civils (2) (en dollars américains) est en hausse de 30 %, principalement porté par le LEAP dans le cadre de contrats à l’heure de vol. Ainsi en 2025, pour les moteurs de forte puissance GE90, de nouveaux contrats d… » ; p71 : « …ation du nombre de passages en atelier réalisés chez des tiers. Le chiffre d'affaires des Services pour moteurs civils (en dollars américains) est en hausse de 30 %, principalement porté par le LEAP dans le cadre de contrats à l’heure de vol. Les activités de services s’inscrivent en hausse de 13,5 %, principalement gr… »

### Correctness

- [ ] oui [ ] non — [saf-03#1] (requis) Chiffre d'affaires des services pour moteurs civils en hausse de 30 % en dollars — valeur : 30 % — période : 2025 vs 2024 → **correct**, contexte : oui — L'extrait S5 et S8 confirme explicitement que le chiffre d'affaires des services pour moteurs civils en dollars américains est en hausse de 30 % en 2025.

### Faithfulness

- [ ] oui [ ] non — « Le chiffre d'affaires des services pour moteurs civils de Safran (en dollars américains) est en hausse de 30 % en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le chiffre d'affaires des Services pour moteurs civils (en dollars américains) est en hausse de 30 % » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile
- [ ] oui [ ] non — affirmation 1, citation [S8] → utile

## 9. u-bnp-17 (réponse partielle, BNP Paribas)

**Question** : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?

**Statut** `partial`. **Réponse** : Pour BNP Paribas en 2025, le résultat net part du Groupe est de 12 225 millions d'euros. Le résultat net consolidé total et le résultat net des comptes sociaux de BNP Paribas SA ne sont pas fournis dans les extraits.

1. Le résultat net part du Groupe de BNP Paribas en 2025 s'élève à 12 225 millions d'euros. [sources : S1, S5, S7]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 155** (`BNP_Paribas-2025-00640`)

```text
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats consolidés de BNP Paribas
Le Bénéfice Net Par Action s’établit à 10,29 euros, en hausse de 7,5 %
par rapport à 2024.
Le résultat avant impôt du Groupe s’établit ainsi à 17  065  millions
d’euros, en hausse de 5,4   % par rapport à   2024 (16   188   millions
d’euros) et le résultat net part du Groupe à 12 225 millions d’euros
(+ 4.6 %/2024), en ligne avec l’objectif fixé (supérieur à 12 200 millions
d’euros). Au 31   décembre 2025, la rentabilité des fonds propres
tangibles non réévalués (ROTE) est de 11,6 %, en ligne avec l’objectif
fixé de 11,5 %.
(1)
L’actif net comptable par action
s’élève à 93,50   euros au
31 décembre 2025.
RÉALISATION DES OBJECTIFS 2025
Les objectifs 2025 au niveau du Groupe sont atteints :
ROTE : 11,6 % (objectif 2025 : 11,5 %) ;
■
Résultat net : 12 225 millions d’euros (objectif 2025 > 12 200 millions d’euros) ;
■
Ratio CET1 : 12,6 % (objectif 2025 : 12,3 %).
■
DISTRIBUTION DU RÉSULTAT
er
solde du dividende d’un montant de 2,57   euros par action. Le
dividende sera détaché le 18 mai 2026 et mis en paiement le 20 mai
2026.
L’année 2025 a été marquée par la mise en place d’un acompte
semestriel sur dividendes sur la base de 50 % du Bénéfice Net Par
Action du 1  semestre. Le premier acompte de 2,59 € a été payé le
30 septembre 2025. Le Groupe a également finalisé le 19 décembre
```

**[S2] BNP Paribas | pages 29, 30** (`BNP_Paribas-2025-00099`)

```text
Distribution en numéraire proposée à l’Assemblée Générale rapportée au résultat net part du Groupe distribuable.
(8)
Enregistrés en séance.
(9)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
27
|En euros|2021|2022|2023|2024|2025|
|---|---|---|---|---|---|
|Résultat net part du Groupe par action<br>(1)|7,26|7,80|9,21|9,57|10,29|
|Actif net par action<br>(2)|88,0|89,0|96,0|102,5|104,3|
|Dividende net par action|3,67<br>(3)|3,90<br>(4)|4,60<br>(5)|4,79<br>(6)|5,16<br>(7)|
|Taux de distribution en numéraire (en %)<br>(8)|50,00<br>(3)|50,00<br>(4)|50,00<br>(5)|50,00<br>(6)|50,00<br>(7)|
|Cours||||||
|Plus haut<br>(9)|62,55|68,07|67,02|73,08|84,70|
|Plus bas<br>(9)|39,71|40,67|47,02|53,08|57,92|
|Fin de période|60,77|53,25|62,59|59,22|80,79|
|Indice CAC 40 au 31 décembre|7 153,03|6 473,76|7 543,18|7 380,74|8 149,50|
PRÉSENTATION DU GROUPE BNP PARIBAS
```

**[S3] BNP Paribas | pages 29, 30** (`BNP_Paribas-2025-00100`)

```text
|En euros|2021|2022|2023|2024|2025|
|---|---|---|---|---|---|
|Résultat net part du Groupe par action<br>(1)|7,26|7,80|9,21|9,57|10,29|
|Actif net par action<br>(2)|88,0|89,0|96,0|102,5|104,3|
|Dividende net par action|3,67<br>(3)|3,90<br>(4)|4,60<br>(5)|4,79<br>(6)|5,16<br>(7)|
|Taux de distribution en numéraire (en %)<br>(8)|50,00<br>(3)|50,00<br>(4)|50,00<br>(5)|50,00<br>(6)|50,00<br>(7)|
|Cours||||||
|Plus haut<br>(9)|62,55|68,07|67,02|73,08|84,70|
|Plus bas<br>(9)|39,71|40,67|47,02|53,08|57,92|
|Fin de période|60,77|53,25|62,59|59,22|80,79|
|Indice CAC 40 au 31 décembre|7 153,03|6 473,76|7 543,18|7 380,74|8 149,50|
PRÉSENTATION DU GROUPE BNP PARIBAS
BNP Paribas et ses actionnaires
LA CRÉATION DE VALEUR BOURSIÈRE
RENTABILITÉ TOTALE POUR L’ACTIONNAIRE (TOTAL SHAREHOLDER RETURN – TSR)
Conventions de calcul
```

**[S4] BNP Paribas | pages 204, 205** (`BNP_Paribas-2025-00822`)

```text
|**TOTAL DETTES**<br>Capital et réserves|**2** **660** **808**<br>117 787|**2** **570** **767**<br>118 957|
|Résultat de la période, part du Groupe|12 225|11 688|
|Total capital, réserves consolidées et résultat de la période, part du Groupe|130 012|130 645|
|Variations d’actifs et passifs comptabilisées directement en capitaux propres|(4 499)|(2 508)|
|Total part du Groupe|125 513|128 137|
|Intérêts minoritaires<br>**TOTAL CAPITAUX PROPRES**<br>**TOTAL PASSIF**|8.b<br>6 660<br>**132** **173**<br>**2** **792** **981**|6 004<br>**134** **141**<br>**2** **704** **908**|
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Tableau des flux de trésorerie relatifs à l’exercice 2025
4.4
Tableau des flux de trésorerie relatifs
à l’exercice 2025
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
203
|En millions d’euros|Notes Exercice 2025|Exercice 2024|
|---|---|---|
|Résultat avant impôt|17 065|16 188|
|Éléments non monétaires inclus dans le résultat net avant impôt et autres ajustements hors résultat|11 148|11 094|
```

**[S5] BNP Paribas | pages 154, 155** (`BNP_Paribas-2025-00639`)

```text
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
```

**[S6] BNP Paribas | pages 306** (`BNP_Paribas-2025-01304`)

```text
élimination des opérations réciproques) et au résultat du Groupe BNP Paribas.
TOTAL
633
646
260
TOTAL
499
701
372
Il n’existe pas de restriction contractuelle particulière sur les actifs de BGL BNP Paribas, liée à la présence de l’actionnaire minoritaire.
➤OPÉRATIONS DE RESTRUCTURATION INTERNE AYANT MODIFIÉ LA PART DES ACTIONNAIRES MINORITAIRES DANS LE
CAPITAL ET LES RÉSERVES
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
304
|En millions d’euros|31 décembre 2025 Exercice 2025<br>Résultat net et<br>variations d’actifs<br>Résultat net et et passifs<br>variations d’actifs comptabilisées<br>Total bilan avant et passifs directement en<br>élimination des comptabilisées % d’intérêt des capitaux propres – Dividendes versés<br>opérations Produit net Résultat directement en actionnaires Résultat net part part des aux actionnaires<br>réciproques bancaire net capitaux propres minoritaires des minoritaires minoritaires minoritaires|
|---|---|
|Contribution des entités du<br>groupe BGL BNP Paribas|104 153<br>2 090<br>726<br>771<br>34 %<br>249<br>262<br>148|
|Autres intérêts minoritaires|384<br>384<br>112|
|**TOTAL**|**633**<br>**646**<br>**260**|
```

**[S7] BNP Paribas | pages 8** (`BNP_Paribas-2025-00013`)

```text
en circulation en fin de période.
CAPITALISATION BOURSIÈRE
31/12/2025
31/12/2024
31/12/2023
Capitalisation boursière (Md€)
90,2
67,0
71,8
Source : Bloomberg.
NOTATIONS LONG TERME ET COURT TERME
DBRS
AA (low)/R‑1 (middle)
AA (low)/R‑1 (middle)
Stable
17 juin 2025
La notation sollicitée de BNP Paribas SA par DBRS prendra fin le 30/04/2026.
(1)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
6
|Col1|2025|2024<br>publié|2023<br>distribuable(***)|2023<br>publié|
|---|---|---|---|---|
|Produit net bancaire_ (M€)_|51 223|48 831|46 927|45 874|
|Résultat brut d’exploitation_ (M€)_|19 849|18 638|17 347|14 918|
|Résultat net, part du Groupe_ (M€)_|12 225|11 688|11 232|10 975|
|Bénéfice net par action_(€)_<br>(*)|10,29|9,57|9,21|8,58|
|Rentabilité des fonds propres tangibles<br>(**)|11,6%|10,9 %|11,0 %|10,7 %|
```

**[S8] BNP Paribas | pages 656** (`BNP_Paribas-2025-02843`)

```text
INFORMATIONS SUR LES COMPTES SOCIAUX AU 31 DÉCEMBRE 2025
États financiers de BNP Paribas SA
6.1
États financiers de BNP Paribas SA
Les comptes annuels ont été arrêtés par le Conseil d’administration de BNP Paribas le 4 février 2026.
COMPTE DE RÉSULTAT DE L’EXERCICE 2025
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
654
|En millions d’euros|Notes Exercice 2025|Exercice 2024|
|---|---|---|
|Intérêts et produits assimilés|2.a<br>69 353|73 566|
|Intérêts et charges assimilées|2.a<br>(62 107)|(69 993)|
|Revenus des titres à revenu variable|2.b<br>3 719|5 790|
|Commissions (produits)|2.c<br>10 912|9 480|
|Commissions (charges)|2.c<br>(2 684)|(2 374)|
|Gains nets sur opérations des portefeuilles de négociation|2.d<br>7 063|9 505|
|Gains ou pertes nets sur opérations des portefeuilles de placement et assimilés|2.e<br>590|(1 289)|
|Autres produits d’exploitation bancaire|523|447|
|Autres charges d’exploitation bancaire|(480)|(456)|
|**PRODUIT NET BANCAIRE**|**26** **889**|**24** **676**|
|Frais de personnel|5.a<br>(9 774)|(8 860)|
```

**[S9] BNP Paribas | pages 196** (`BNP_Paribas-2025-00796`)

```text
de 2024 avec éléments exceptionnels et taxes non annualisés (Capitaux propres permanents = capitaux propres comptables part du groupe -
variations d’actifs et passifs comptabilisées directement en capitaux propres - Titres Super Subordonnés à Durée Indéterminée - rémunération
nette d'impôts à verser sur TSSDI - hypothèse de distribution de dividende)
Moyenne des capitaux propres tangibles : moyenne des capitaux propres – moyenne des écarts d’acquisition – moyenne des immobilisations
incorporelles
(3)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
194
|En millions d’euros 31 décembre 2025|31 décembre 2024|
|---|---|
|Résultat net part du Groupe<br>12 225|11 688|
|Rémunération nette d’impôts des Titres Super Subordonnés à Durée Indéterminée (TSSDI)<br>(771)|(787)|
|Effet change sur les Titres Super Subordonnés à Durée Indéterminée remboursés<br>66|-58|
|Résultat net part du Groupe, après rémunération et effet change sur TSSDI<br>11 520|10 843|
|Nombre moyen d’actions sur la période, hors actions autodétenues<br>1 119|1 133|
|**BÉNÉFICE PAR ACTION (BPA)**_ (en euros)_<br>**10,29**|**9,57**|
```

**[S10] BNP Paribas | pages 249, 250** (`BNP_Paribas-2025-01015`)

```text
➤PRODUIT NET BANCAIRE PAR SECTEUR GÉOGRAPHIQUE
➤BILAN EN CONTRIBUTION AUX COMPTES CONSOLIDÉS, PAR SECTEUR GÉOGRAPHIQUE
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
247
|En millions d’euros|Exercice 2025|Exercice 2024|
|---|---|---|
|EMEA|41 381|39 649|
|Amériques (Nord et Sud)|5 513|4 938|
|APAC|4 329|4 243|
|**TOTAL GROUPE**|**51** **223**|**48** **831**|
|En millions d’euros, au|31 décembre 2025|31 décembre 2024|
|---|---|---|
|EMEA|2 259 839|2 196 747|
|Amériques (Nord et Sud)|361 325|316 411|
|APAC|171 818|191 750|
|**TOTAL GROUPE**|**2** **792** **981**|**2** **704** **908**|
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
Note 4 NOTES RELATIVES AU BILAN AU 31 DÉCEMBRE 2025
4.a
INSTRUMENTS FINANCIERS EN VALEUR DE MARCHÉ PAR RÉSULTAT
Actifs et passifs financiers en valeur de marché
par résultat
Les actifs et passifs financiers enregistrés en valeur de marché ou de
modèle par résultat sont constitués des opérations négociées à des
fins de transaction – y compris les instruments financiers dérivés –,
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-17#1 : p203 : « …ment d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS 201 |En millions d’euros Exercice 2025|Exercice 2024| |---|---| |Résultat net<br>12 858|12 187| |Variations d’actifs et passifs comptabilisées directement en capitaux propres<br>(1 939)|945| |Éléments pouvant être rapportés au résultat<br>(2 131)|… »
- u-bnp-17#2 : p155 : « …oupe s’établit ainsi à 17 065 millions d’euros, en hausse de 5,4 % par rapport à 2024 (16 188 millions d’euros) et le résultat net part du Groupe à 12 225 millions d’euros (+ 4.6 %/2024), en ligne avec l’objectif fixé (supérieur à 12 200 millions d’euros). Au 31 décembre 2025, la rentabilité des fonds propres… »
- u-bnp-17#3 : p657 : « …**1** **697** **742**| |CAPITAUX PROPRES|6.b|| |Capital souscrit|2 234|2 262| |Prime d’émission|15 494|16 547| |Réserves|59 930|58 681| |Résultat de l’exercice|10 254|9 560| |**TOTAL CAPITAUX PROPRES**|**87** **912**|**87** **050**| |**TOTAL PASSIF**|**1** **901** **036**|**1** **784** **792**| |**HORS‑BILAN**<br>ENGAGEMENTS… »

### Correctness

- [ ] oui [ ] non — [u-bnp-17#1] (requis) Résultat net consolidé total de 12 858 M€ — valeur : 12858 M€ — période : 2025 → **absent**, contexte : non — L'assistant indique explicitement que le résultat net consolidé total n'est pas fourni.
- [ ] oui [ ] non — [u-bnp-17#2] (requis) Résultat net part du Groupe de 12 225 M€ — valeur : 12225 M€ — période : 2025 → **correct**, contexte : oui — L'assistant donne la valeur exacte de 12 225 millions d'euros pour le résultat net part du Groupe.
- [ ] oui [ ] non — [u-bnp-17#3] (requis) Résultat net des comptes sociaux de BNP Paribas SA de 10 254 M€ — valeur : 10254 M€ — période : 2025 → **absent**, contexte : non — L'assistant indique explicitement que le résultat net des comptes sociaux n'est pas fourni.

### Faithfulness

- [ ] oui [ ] non — « Le résultat net part du Groupe de BNP Paribas en 2025 est de 12 225 millions d'euros. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le résultat net consolidé total de BNP Paribas en 2025 n'est pas fourni dans les extraits. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le résultat net des comptes sociaux de BNP Paribas SA en 2025 n'est pas fourni dans les extraits. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le résultat net part du Groupe de BNP Paribas en 2025 s'élève à 12 225 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S5] → **inutile**
- [ ] oui [ ] non — affirmation 1, citation [S7] → **inutile**

## 10. u-lvmh-09 (réponse partielle, LVMH)

**Question** : Comment la part de marché de Hennessy dans les expéditions de cognac a-t-elle évolué entre 2023 et 2025 ?

**Statut** `partial`. **Réponse** : La part de marché en volume des expéditions au départ de Cognac de Hennessy s'établit à 48 % en 2025, après avoir baissé de 5,7 points en 2025, et était de 54 % en 2024. Les extraits ne fournissent pas la part de marché pour l'année 2023.

1. La part de marché volumes expéditions départ Cognac de Hennessy est de 48 % en 2025 [sources : S1]
2. La part de marché volumes expéditions départ Cognac de Hennessy est en baisse de 5,7 points en 2025 [sources : S1]
3. La part de marché volumes expéditions départ Cognac de Hennessy était de 54 % en 2024 [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 12** (`LVMH-2025-00016`)

```text
culture de l’excellence.
1.2
Position concurrentielle
1.2.1
Champagne
(source : CIVC). La part de marché de LVMH représente ainsi à
22,1 % du total des expéditions, contre 22,6 % en 2024.
En 2025, les expéditions en volume des marques de champagne
de LVMH sont en baisse de 4,3 % par rapport à 2024, tandis
que les expéditions de la région Champagne baissent de 2,2 %
Les expéditions de champagne, pour la totalité de la région Champagne, se répartissent ainsi :
(Source : Comité Interprofessionnel du Vin de Champagne – CIVC).
1.2.2
Cognac
2025, contre 54 % en 2024. La société reste un leader du cognac
et des spiritueux premiums internationaux, aux États-Unis, en
Chine et sur les autres marchés clefs du cognac (Afrique du Sud,
Nigeria, Royaume-Uni… ).
En 2025, les volumes d’expédition de la région de Cognac sont
en baisse de 15,2 % par rapport à 2024 (source : BNIC), tandis
que les expéditions en volume de Hennessy diminuent plus
fortement, de 24,2 %. La part de marché volumes expéditions
départ Cognac de Hennessy est en baisse de 5,7 points à 48 % en
Les expéditions de cognac en nombre de bouteilles hors vrac, pour la profession et pour LVMH, sont les suivantes :
(Source : Bureau National Interprofessionnel du Cognac – BNIC).
10
Document d’enregistrement universel 2025
```

**[S2] LVMH | pages 11, 12** (`LVMH-2025-00015`)

```text
|4.4|Distribution|20|
|4.5|Faits marquants 2025 etperspectives 2026|20|
|**5.**|**DISTRIBUTION SÉLECTIVE**|**21**|
|5.1|Position concurrentielle|21|
|5.2|Distribution et digitalisation|22|
|5.3|Faits marquants 2025 etperspectives 2026|22|
|**6.**|**AUTRES ACTIVITÉS**|**23**|
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.
VINS ET SPIRITUEUX
En 2025, les ventes du groupe d’activités Vins et Spiritueux représentent 7 % des ventes totales du groupe LVMH. La part des champagnes
et vins est de 58 %, celle des cognacs et spiritueux de 42 %.
1.1
Les marques des Vins et Spiritueux
Moët & Chandon, Dom Pérignon, Ruinart, Krug, Veuve
Clicquot, Hennessy, Château d’Yquem, Glenmorangie, Clos des
Lambrays… Autant de domaines mondialement reconnus dont
les origines se confondent avec celles d’appellations et de terroirs
des vins et spiritueux les plus prestigieux. Qu’elles soient situées
en Champagne, dans le Bordelais ou dans d’autres les régions
viticoles, ces Maisons souvent séculaires partagent une forte
culture de l’excellence.
1.2
Position concurrentielle
1.2.1
Champagne
(source : CIVC). La part de marché de LVMH représente ainsi à
22,1 % du total des expéditions, contre 22,6 % en 2024.
En 2025, les expéditions en volume des marques de champagne
```

**[S3] LVMH | pages 12** (`LVMH-2025-00017`)

```text
départ Cognac de Hennessy est en baisse de 5,7 points à 48 % en
Les expéditions de cognac en nombre de bouteilles hors vrac, pour la profession et pour LVMH, sont les suivantes :
(Source : Bureau National Interprofessionnel du Cognac – BNIC).
10
Document d’enregistrement universel 2025
```

**[S4] LVMH | pages 13, 14** (`LVMH-2025-00026`)

```text
s’approvisionne en matières sèches (bouteilles, bouchons et autres
constituants d’emballage) auprès de fournisseurs hors Groupe.
Les barriques et foudres utilisés pour le vieillissement du cognac
proviennent également de fournisseurs hors Groupe. Hennessy
a peu recours à la sous‑traitance pour ce qui concerne son cœur
de métier : le vieillissement, l’assemblage et le conditionnement
des eaux‑de‑vie.
11
Document d’enregistrement universel 2025
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.3.3
Autres vins et spiritueux
attention particulière apportée à la production et/ou à la sélection
des matières premières, ainsi que sur des procédés et savoir‑faire
historiques et complexes d’élaboration et de vieillissement, qui
allient excellence, innovation et tradition.
En dehors de la Champagne et de Cognac, le Groupe détient un
ensemble de marques rares de spiritueux et de vins pétillants
et tranquilles, dont la qualité et l’exception reposent sur une
1.4
Distribution
à l’objectif de renforcer les positions des deux groupes de mieux
contrôler leur distribution, d’améliorer le service rendu à leur
clientèle et d’accroître leur rentabilité par un partage des coûts de
distribution. En 2025, 21 % des ventes de champagne et de cognac
ont été réalisées par ce canal.
Moët Hennessy dispose d’un réseau de distribution mondial
puissant et agile, grâce auquel le groupe d’activités Vins et
Spiritueux poursuit le déploiement géographique équilibré
de son portefeuille de marques. Une partie de ce réseau est
constituée de joint‑ventures avec le groupe de spiritueux
```

**[S5] LVMH | pages 12** (`LVMH-2025-00019`)

```text
(Source : Bureau National Interprofessionnel du Cognac – BNIC).
10
Document d’enregistrement universel 2025
|(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 114 8 6,6<br>Export 152 51 33,8|2024|2023|
|---|---|---|
|_(en millions de bouteilles et pourcentage)_<br>**2025**<br>**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>France<br>114<br>8 <br>6,6<br>Export<br>152<br>51<br>33,8|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>118<br>8<br>6,8<br>153<br>53<br>34,8|**Volumes**<br>**Part de**<br>**marché**<br> _(%)_<br>**Région**<br>**LVMH**<br>127<br>9<br>7,1<br>172<br>59<br>34,6|
|**Total**<br>**266**<br>**59**<br>**22,1**|**271**<br>**61**<br>**22,6**|**299**<br>**68**<br>**22,9**|
```

**[S6] LVMH | pages 15** (`LVMH-2025-00034`)

```text
de los Andes reçoit d’excellentes notes de la part des critiques
pour la qualité de ses vins et confirme la montée en gamme
de son portefeuille. Joseph Phelps, un emblème de la Napa
Valley, continue de renforcer sa position aux États-Unis avec la
deuxième campagne « Your Invitation to Acquire » et la sortie
de son millésime Insignia 2022. Ao Yun renforce sa position en
tant que meilleur vin rouge produit en Chine avec le lancement
de son millésime 2021.
L’activité Vins et Spiritueux aborde l’année 2026 avec la même
détermination qu’en 2025 et continuera d’investir dans ses
Maisons et d’affirmer son leadership dans ses catégories de
prédilection : le cognac, les champagnes, les single malts whiskies
et les rosés de Provence. Conscientes des challenges à venir,
illustrés par les taxes aux États-Unis, les mesures anti‑dumping
en Chine et les effets de change défavorables, les Maisons feront
preuve de pragmatisme et se concentreront sur le renforcement
de leurs fondamentaux : leur savoir‑faire unique, la qualité
exceptionnelle de leurs produits, la force de leur réseau de
distribution et la désirabilité de leurs marques.
Hennessy célèbre l’anniversaire de ses 260 ans. La Maison
renforce son image et s’appuie en particulier sur la puissance de ses
ambassadeurs culturels, comme en témoigne le succès remarquable
de la campagne « The Decision » réalisée avec LeBron James.
Le contexte reste cependant difficile sur les deux principaux
marchés – États-Unis et Chine – pénalisés également par
l’instauration de nouvelles contraintes douanières. En Afrique
```

**[S7] LVMH | pages 13** (`LVMH-2025-00025`)

```text
Grâce à un stock optimisé d’eaux‑de‑vie, la Maison peut gérer les
effets des évolutions de prix, en adaptant ses achats d’une année
sur l’autre, dans le cadre contractuel établi avec les partenaires.
Hennessy poursuit la maîtrise de ses engagements d’achats et la
diversification de ses partenariats, pour préparer sa croissance
future dans les différentes qualités.
La fabrication du champagne implique des processus d’une
rigueur extrême, pour garder au fil des ans une qualité d’une
constance absolue. Moët et Chandon exploite pleinement son
site de Mont Aigu dont la cuverie, les installations de tirage, de
vieillissement (caves), de dégorgement et d’habillage complètent
les capacités de production des sites historiques d’Épernay. Les
sites de production historiques de Veuve Clicquot, Ruinart et
Krug se situent à Reims.
Les matières sèches, c’est-à-dire les bouteilles, bouchons, et tous
autres éléments constituant le contenant ou l’emballage sont
acquis auprès de fournisseurs hors Groupe. En 2025, les Maisons
de Champagne ont également eu recours à des sous-traitants
pour un montant de 44 millions d’euros ; ces prestations portent
notamment sur les opérations de pressurage, de packaging
(co‑packing), de manipulation ou d’entreposage des bouteilles.
Comme pour les activités de Champagne et Vins, Hennessy
s’approvisionne en matières sèches (bouteilles, bouchons et autres
constituants d’emballage) auprès de fournisseurs hors Groupe.
Les barriques et foudres utilisés pour le vieillissement du cognac
proviennent également de fournisseurs hors Groupe. Hennessy
```

**[S8] LVMH | pages 14** (`LVMH-2025-00031`)

```text
12
Document d’enregistrement universel 2025
|Col1|2025|2024|2023|
|---|---|---|---|
|**Ventes**_(en millions d’euros)_<br>_Dont : Champagne et vins_<br>_Cognac et spiritueux_<br>**Ventes en volume**<br>_(en millions de bouteilles)_<br>Champagne<br>Cognac<br>Autres spiritueux<br>Vins tranquilles et pétillants<br>**Ventes par zone géographique**<br>**de destination**_(en %)_<br>France<br>Europe (hors France)<br>États-Unis<br>Japon<br>Asie (hors Japon)<br>Autres marchés|**5 358**<br>_3 087_<br>_2 272_<br>60,1<br>74,6<br>20,4<br>61,9<br>8 <br>21<br>32<br>7 <br>16<br>16|**5 862**<br>_3 180_<br>_2 683_<br>61,7<br>80,8<br>20,8<br>61,3<br>7<br>20<br>34<br>6<br>18<br>15|**6 602**<br>_3 461_<br>_3 141_<br>66,5<br>83,2<br>21,5<br>61,1<br>7<br>20<br>32<br>6<br>21<br>14|
```

**[S9] LVMH | pages 12** (`LVMH-2025-00020`)

```text
|(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 114 8 6,6<br>Export 152 51 33,8|2024|2023|
|---|---|---|
|_(en millions de bouteilles et pourcentage)_<br>**2025**<br>**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>France<br>114<br>8 <br>6,6<br>Export<br>152<br>51<br>33,8|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>118<br>8<br>6,8<br>153<br>53<br>34,8|**Volumes**<br>**Part de**<br>**marché**<br> _(%)_<br>**Région**<br>**LVMH**<br>127<br>9<br>7,1<br>172<br>59<br>34,6|
|**Total**<br>**266**<br>**59**<br>**22,1**|**271**<br>**61**<br>**22,6**|**299**<br>**68**<br>**22,9**|
```

**[S10] LVMH | pages 374, 375** (`LVMH-2025-01524`)

```text
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Plans d’attribution d’actions gratuites|165|127|117|
|Plan d’actionnariat salarié : LVMH Shares|-|64|-|
|**Charge de l’exercice**|**165**|**191**|**117**|
États financiers
Annexe aux comptes consolidés
18. INTÉRÊTS MINORITAIRES
L’évolution de la part des intérêts minoritaires dans les gains et pertes enregistrés en capitaux propres se décompose ainsi :
ils sont reclassés à la clôture en Engagements d’achat de titres
de minoritaires, au sein des Passifs non courants, et sont donc
exclus du total des intérêts minoritaires à la date de clôture. Voir
Note 1.13 et Note 21 ci‑dessous.
Les intérêts minoritaires sont principalement constitués des 34 %
détenus par Diageo dans Moët Hennessy SAS et Moët Hennessy
International SAS (« Moët Hennessy ») ainsi que des 39 % détenus
par Mari-Cha Group Ltd dans DFS. Les 34 % détenus par Diageo
dans Moët Hennessy faisant l’objet d’un engagement d’achat,
Le montant des dividendes versés à Diageo en 2025 est de 141 millions d’euros, au titre de l’exercice 2024. La part du résultat net de
l’exercice 2025 revenant à Diageo s’élève à 177 millions d’euros, et sa part dans les intérêts minoritaires cumulés (avant effets comptables
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-09#1 : p12 : « …**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0| |**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|… »
- u-lvmh-09#2 : p12 : « …e**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0| |**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|… »
- u-lvmh-09#3 : p12 : « …r>53,9|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0| |**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|… »

### Correctness

- [ ] oui [ ] non — [u-lvmh-09#1] (requis) Part de marché de Hennessy — valeur : 48,7 % — période : 2023 ; périmètre : Hennessy → **absent**, contexte : non — L'assistant indique explicitement que les extraits ne fournissent pas la part de marché pour 2023.
- [ ] oui [ ] non — [u-lvmh-09#2] (requis) Part de marché de Hennessy — valeur : 53,7 % — période : 2024 ; périmètre : Hennessy → **correct**, contexte : oui — L'assistant mentionne correctement la valeur de 54 % pour 2024.
- [ ] oui [ ] non — [u-lvmh-09#3] (requis) Part de marché de Hennessy — valeur : 47,9 % — période : 2025 ; périmètre : Hennessy → **correct**, contexte : oui — L'assistant mentionne correctement la valeur de 48 % pour 2025.
- [ ] oui [ ] non — affirmation supplémentaire « La part de marché de Hennessy a baissé de 5,7 points en 2025. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « La part de marché volumes expéditions départ Cognac de Hennessy est de 48 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché volumes expéditions départ Cognac de Hennessy est en baisse de 5,7 points en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché volumes expéditions départ Cognac de Hennessy était de 54 % en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les extraits ne fournissent pas la part de marché pour l'année 2023. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « La part de marché volumes expéditions départ Cognac de Hennessy est de 48 % en 2025 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « La part de marché volumes expéditions départ Cognac de Hennessy est en baisse de 5,7 points en 2025 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « La part de marché volumes expéditions départ Cognac de Hennessy était de 54 % en 2024 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile

## 11. u-saf-10 (réponse partielle, Safran)

**Question** : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?

**Statut** `partial`. **Réponse** : Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018 (référence) Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024 Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025 Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025 Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025 Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025

1. Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018 (référence) [sources : S8]
2. Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024 [sources : S8]
3. Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025 [sources : S8]
4. Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025 [sources : S8]
5. Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025 [sources : S8]
6. Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 [sources : S5]
7. Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025 [sources : S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 386** (`Safran-2025-01411`)

```text
scopes 1 et 2 sont très faibles (0,4 % en 2025) au regard du total
des émissions liées aux scopes 1, 2 et 3.
●Les valeurs à la baisse de ces émissions en 2024 (donnée
recalculée) comme en 2025 résultent principalement de la mise
à jour, majoritairement à la baisse, des facteurs d’émission
communiqués par l’ADEME, concernant le transport (aérien,
maritime et routier). La variation 2025/2024 est à la baisse et
est attribuée à :
◼Concernant les émissions du scope 2 :
– L’ augmentation de la part des émissions estimée selon
[ESRS 1 §84 §95] ESRS 2 §13]
une méthodologie « physique » (51 % vs. 43 % en 2024) ;
– La mise en place effective d’actions de report modal de
l’aérien vers le maritime.
●Les données 2024 ont été recalculées afin de prendre en
compte des évolutions méthodologiques sur les facteurs de
conversion énérgétique.
◼Concernant les émissions du scope 3 liées aux Achats de Biens
et Services :
[ESRS 1 §84 §95] ESRS 2 §13]
●Pour ce qui est des émissions de l’année de référence 2018, les
facteurs d’émissions appliqués sont maintenus selon la méthode
appliquée par l’ADEME en 2018. En conséquence, la variation
2025/2018 à la baisse est associée à la modification des facteurs
d’émission, ainsi qu’aux deux aspects décrits ci-avant.
◼Concernant les émissions du scope  3 liées à l’utilisation des
produits vendus :
●Les émissions associées au Scope 3 achats de biens et
```

**[S2] Safran | pages 386** (`Safran-2025-01412`)

```text
2025/2018 à la baisse est associée à la modification des facteurs
d’émission, ainsi qu’aux deux aspects décrits ci-avant.
◼Concernant les émissions du scope  3 liées à l’utilisation des
produits vendus :
●Les émissions associées au Scope 3 achats de biens et
services pour l’année 2024 ont été recalculées compte tenu
de la mise à jour des facteurs d’émissions proposés par
l’ADEME en 2025 et couvrant également l’année 2024. Les
émissions publiées en 2024 sur le scope 3 Achats de biens et
services s’élevaient à 6,642MtCO2eq sur l’année de reporting.
L'évolution des émissions entre 2024 et 2025 aurait été de
- 29,1 % sans ce retraitement.
●Les valeurs à la baisse de ces émissions en 2024 (donnée
recalculée), comme en 2025, résultent principalement de la mise
à jour, majoritairement à la baisse, des facteurs d’émission
communiqués par l’ADEME. Cette mise à jour a concerné
l’ensemble des facteurs d’émission associés aux domaines
industriels pertinents pour Safran et intègre :
– une évolution des méthodes de calcul ;
●Safran s’est fixé un objectif de réduction en valeur d’intensité
par siège.kilomètre disponible, une unité standard qui reflète
l’efficacité carbone des produits Safran en fonction de la capacité
des avions livrés et de la distance parcourue. Cet objectif a été
validé par SBTi. Le choix de l’objectif en valeur d’intensité plutôt
qu'en valeur absolue [ESRS E1-4 34] est basé sur (i) sa pertinence
```

**[S3] Safran | pages 386** (`Safran-2025-01410`)

```text
financièrement par le Groupe mais sous contrôle opérationnel
présentes dans le périmètre de reporting sont intégrées dans le
tableau ci-dessus et non publiées séparément car elles sont
considérées comme non significatives (environ 4 % des émissions
totales liées aux scopes 1 et 2 market-based en 2025).
◼Safran s’est fixé un objectif unique sur les scopes 1 et 2. Dans le
●Les émissions associées au Scope 3 Fret en amont de l’activité
pour l’année 2024 ont été recalculées compte tenu de la mise
à jour des facteurs d’émissions proposés par l’ADEME en 2025
liée à une évolution méthodologique et couvrant également
l’année 2024. Les émissions publiées en 2024 sur le scope 3
Fret en amont  de l’activité s’élevaient à 286 000 tCO2eq sur
l’année de reporting. L'évolution des émissions entre 2024 et
2025 aurait été de - 21 % sans retraitement.
cadre de ses opérations et de son plan de transition, Safran
engage des actions de décarbonation qui peuvent entraîner un
déplacement des émissions du scope  1 vers le scope  2 (par
exemple en cas de substitution de gaz naturel par de l’électricité).
L’objectif de Safran sur les scopes  1 et  2 a été validé par SBTi
comme un objectif unique. Par ailleurs, les émissions liées aux
scopes 1 et 2 sont très faibles (0,4 % en 2025) au regard du total
des émissions liées aux scopes 1, 2 et 3.
●Les valeurs à la baisse de ces émissions en 2024 (donnée
recalculée) comme en 2025 résultent principalement de la mise
```

**[S4] BNP Paribas | pages 752** (`BNP_Paribas-2025-03213`)

```text
réservations des trajets en avion et en train effectuées auprès
des agences de voyages avec lesquelles le Groupe travaille ;
■
Émissions des scopes 1, 2 et 3 du périmètre
opérationnel
voyages effectués par des véhicules en leasing ou personnels.
■
2
Émissions du scope 3 des opérations financées
En   2025, le total des émissions du Groupe sur son périmètre
opérationnel s’est élevé à 211   435   tCO e (exprimé en
location‑based), en diminution de 19,8 % par rapport à 2024 et de
54,1 % par rapport à 2019, année de référence avant Covid‑19.
2
2
2
2
2
2
(1)
2
Au 31 décembre 2025, les émissions financées sur les scopes 1 et 2 des
contreparties du Groupe sont de 50 982 167 tCO e et sur le scope 3 de
43 456 029 tCO e, pour un total (scopes 1, 2 et 3) de 94 438 196 tCO e,
soit une diminution de 9,3  % par rapport à  2024 concentrée sur les
scopes 1 et 2 des contreparties.
Elles représentent 1,19   tCO e par ETP, soit un niveau inférieur à
l’objectif maximal fixé pour 2025 (1,85 tCO e/ETP). Le scope 1 s’élève
à 21 516 tCO e, le scope 2
s’élève à 113 081 tCO e, et le scope 3
lié aux déplacements professionnels à 76 838 tCO e.
2
Pour le scope   3, seules les émissions liées aux déplacements
professionnels sont reportées (catégorie 6). L’évaluation du scope 3
demeure partielle compte tenu du niveau d’approximation encore
trop élevé (application de facteurs d’émission génériques sur la base
```

**[S5] Schneider Electric | pages 346** (`Schneider_Electric-2025-01533`)

```text
|Gaz à e GRI|effet de serre (GES) (suite) Indicateurs|Unités|2025|2024|2023|2022|
|---|---|---|---|---|---|---|
|GRI|Indicateurs|Unités|**2025**|2024|2023|2022|
|305-3|Autres émissions indirectes de GES pertinentes<br>(Scope 3)|tCO2e|**60 581 278**|61 044 106|63 007 120|65 982 342|
|305-5|Variation en valeur absolue depuis l'année de<br>référence(2021)|%|**-11,6 %**|-10,9 %|-8,0 %|-3,7 %|
|305-4|Emissions de GES totales du Scope 3 par euro<br>de chiffre d’affaires|tCO2e/<br>million €|**1 509**|1 600|1 755|1 931|
|305-3|Autres émissions indirectes de GES pertinentes<br>(Scope 3 amont) (5)|tCO2e|**7 755 860**|8 017 665|7 766 994|8 613 192|
||1. Achats deproduits et services|tCO2e|**6 358 668**|6 562 746|6 829 733|7 572 974|
||2. Immobilisation des biens(6)|tCO2e|**191 616**|161 033|55 361|57 986|
```

**[S6] Safran | pages 386, 387** (`Safran-2025-01414`)

```text
méthode de l'ADEME. En conséquence, la variation 2025/
2018 à la baisse est principalement associée à la modification
des facteurs d'émissions ainsi qu'à une meilleure couverture
des achats pilotés.
384
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
État de durabilité — Environnement
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
PRÉCISIONS RELATIVES À L’IMPACT DE L’INCORPORATION DU SAF SUR LES ÉMISSIONS DU SCOPE 3 LIÉES
À L’UTILISATION DES PRODUITS VENDUS
123,4
125
113,8
88,1
75,5
72,6
63,4
2024
2025
2018
0
Émissions totales,
sans SAF (MtCO2e)
Émissions totales,
avec SAF (MtCO2e)
Émissions du scope 2 liées à l’achat d’électricité au moyen d’instruments contractuels
[E1-6 AR45d E1-6_18 E1-6_19 E1-6_21 E1-6_22 et E1-6_23]
CONTRIBUTION DES CONTRATS D'APPROVISIONNEMENT EN ÉLECTRICITÉ
(1)
Certificats d'attribut énergétique achetés au sein d’un contrat d’approvisionnement énergétique.
(2)
Certificats d'attribut énergétique achetés indépendamment d’un contrat d’approvisionnement énergétique.
(3)
Contrats long terme avec un producteur d'énergie renouvelable pour l'achat direct d'électricité au travers de nouvelles centrales de production.
(4)
Contrats ne remplissant pas l’ensemble des critères d’un PPA mais équivalents.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
385
|Consommation électrique couverte par|2024|2025|
```

**[S7] Safran | pages 385** (`Safran-2025-01405`)

```text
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
```

**[S8] Safran | pages 385** (`Safran-2025-01407`)

```text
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
```

**[S9] TotalEnergies | pages 33, 34** (`TotalEnergies-2025-00122`)

```text
sécurité d’approvisionnement énergétique tout en les accompagnant
dans leur démarche de réduction de leurs émissions.
À cet égard, se fixer des objectifs de baisse drastique des émissions
indirectes (Scope 3)(2) en valeur absolue au niveau mondial pour
TotalEnergies, sans que la structure globale de la demande en énergie
n’évolue, n’est en réalité pas pertinent pour faire baisser les émissions de
GES mondiales.
Pour rappel : au titre du Scope 3, TotalEnergies rapporte depuis 2016
les émissions de la catégorie 11 liées à l’usage final par ses clients
des produits vendus, c’est-à-dire liées à leur combustion pour obtenir
de l’énergie.
En effet, l’essentiel des émissions rapportées au titre du Scope 3 par
TotalEnergies
correspond
aux
émissions
directes
(Scope
1)
des utilisateurs de ses produits : l’usage de ces produits relève de leurs
décisions et de leurs besoins.
TotalEnergies publie depuis 2023 une estimation des émissions
indirectes
relevant
des
autres
catégories
du
Scope
3
selon
la classification du GHG Protocol et de l’Ipieca. Nous mettons également
en place des plans d’action pour réduire les émissions des autres
catégories.
Dans ce contexte, un objectif de réduction en valeur absolue du Scope 3
d’une entreprise comme TotalEnergies, sans évolution des systèmes
énergétiques et donc sans réduction des émissions des utilisateurs de
produits énergétiques (Scope 1) conduirait à diriger cette demande vers
(1) Conformément à la Directive européenne 2018/2001 dite RED II.
(2) GES scope 3 (GHG Protocol – Catégorie 11). Se reporter au glossaire pour la définition.
TotalEnergies — Document d’enregistrement universel 2025 33
Présentation de la Compagnie – Rapport intégré
Climat et énergie durable
```

**[S10] LVMH | pages 72, 73** (`LVMH-2025-00250`)

```text
||Substitutions|Remplacement par des équipements actuels vers des technologies employant|
||des gaz|des gaz ayant un pouvoir de réchauffement global plus faible|
|||Rétrofit des équipements actuels compatibles avec des gaz de pouvoir|
|||de réchauffement global plus faible|
Rapport de durabilité
Environnement
Scope 3
Ces axes permettent de transformer le portfolio de produits et
services du Groupe et de développer des produits bas carbone,
en utilisant des matières moins carbonées et en développant la
circularité dès la phase de conception.
Le scope 3 correspond aux émissions générées indirectement par
le Groupe. Elles sont principalement causées par les achats de
biens et services auprès des fournisseurs (notamment les matières
premières), le transport, les déchets, l’usage et la fin de vie des
produits vendus.
Le graphique en cascade ci‑dessous montre les axes de
décarbonation identifiés et leur poids associé pour atteindre
les objectifs SBTi 2030. Les projections ci‑dessous se basent sur
des hypothèses de périmètre et de croissance amenées à évoluer
dans le temps.
Le plan d’action de réduction des émissions de scope 3 comporte
cinq axes principaux décrits dans le tableau ci‑dessous :
• circularité ;
• transports durables ;
• engagement des fournisseurs ;
• agriculture régénératrice ;
• marketing responsable et Green IT.
Leviers de décarbonation du scope 3 à horizon 2030 (Base 100)
19 %
100 %
93 %
87 %
- 3 %
- 6 %
- 6 %
- 8 %
Dont
FLAG
- 4 %
- 2 %
- 5 %
76 %
81 %
Dont
FLAG
- 0,3 %
Dont
FLAG
- 3 %
Dont
FLAG
- 5 %
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-10#1 : p385 : « …49,8 %|- 6,4 %|376 140|287 024|| |**ÉMISSIONS SIGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.**… »
- u-saf-10#2 : p385 : « …376 140|287 024|| |**ÉMISSIONS SIGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités assoc… »
- u-saf-10#3 : p385 : « …|| |**ÉMISSIONS SIGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités associées||||||||| |… »
- u-saf-10#4 : p385 : « …IGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités associées||||||||| |à l’énergie… »
- u-saf-10#5 : p385 : « …ES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités associées||||||||| |à l’énergie et aux com… »

### Correctness

- [ ] oui [ ] non — [u-saf-10#1] (requis) Scope 3 brut total — valeur : 119352341 tCO2eq — période : 2018 → **correct**, contexte : oui — La valeur de 119 352 341 tCO2eq pour 2018 est présente dans le tableau des émissions du scope 3 de Safran.
- [ ] oui [ ] non — [u-saf-10#2] (requis) Scope 3 brut total — valeur : 67552741 tCO2eq — période : 2024 → **correct**, contexte : oui — La valeur de 67 552 741 tCO2eq pour 2024 est présente dans le tableau des émissions du scope 3 de Safran.
- [ ] oui [ ] non — [u-saf-10#3] (requis) Scope 3 brut total — valeur : 77219205 tCO2eq — période : 2025 → **correct**, contexte : oui — La valeur de 77 219 205 tCO2eq pour 2025 est présente dans le tableau des émissions du scope 3 de Safran.
- [ ] oui [ ] non — [u-saf-10#4] (requis) Variation 2025 par rapport à 2018 — valeur : -35,3 % — période : 2025 vs 2018 → **correct**, contexte : oui — La variation de -35,3 % entre 2018 et 2025 est explicitement mentionnée dans le tableau de Safran.
- [ ] oui [ ] non — [u-saf-10#5] (requis) Variation 2025 par rapport à 2024 — valeur : 14,3 % — période : 2025 vs 2024 → **correct**, contexte : oui — La variation de 14,3 % entre 2024 et 2025 est explicitement mentionnée dans le tableau de Safran.
- [ ] oui [ ] non — affirmation supplémentaire « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025 » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018 (référence) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S8] → utile
- [ ] oui [ ] non — affirmation 2 « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S8] → utile
- [ ] oui [ ] non — affirmation 3 « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S8] → utile
- [ ] oui [ ] non — affirmation 4 « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S8] → utile
- [ ] oui [ ] non — affirmation 5 « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S8] → utile
- [ ] oui [ ] non — affirmation 6 « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 6, citation [S5] → utile
- [ ] oui [ ] non — affirmation 7 « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 7, citation [S5] → utile

## 12. u-sch-07 (réponse partielle, Schneider Electric)

**Question** : Comment le Groupe adapte-t-il son organisation à la fragmentation géopolitique et aux besoins spécifiques des marchés locaux ?

**Statut** `partial`. **Réponse** : Pour Schneider Electric, le Groupe s'organise autour d'un modèle multi-local et multi-pôle (Amérique du Nord, Europe, Inde, Chine) pour rééquilibrer ses activités, dupliquer la R&D, les usines et les fournisseurs, et s'appuyer sur des équipes et des dirigeants locaux. Pour Safran, face aux tensions géopolitiques, le Groupe déploie une politique de double source pour certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués. Aucune information n'est fournie pour les autres entreprises.

1. Afin d'atténuer le risque lié à l'efficacité de la chaîne d'approvisionnement et aux barrières douanières, Schneider Electric a mis en place une organisation articulée autour de plusieurs pôles internationaux : l'Amérique du Nord, l'Europe, l'Inde et la Chine. [sources : S1]
2. Schneider Electric duplique la R&D active, les usines et les fournisseurs dans différentes plateformes pour rééquilibrer ses activités entre plusieurs zones géographiques. [sources : S1, S3]
3. Schneider Electric s'appuie sur un modèle multi-pôle pour attirer et développer des talents locaux et s'assurer que le leadership reflète les marchés locaux. [sources : S2]
4. Safran déploie une politique systématique de double source vis-à-vis de certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués face aux tensions géopolitiques. [sources : S8]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 382** (`Schneider_Electric-2025-01659`)

```text
protéger ses collaborateurs et à garantir le respect de toutes les
réglementations pertinentes, tout en tenant compte des
implications plus larges de ces instabilités sur son activité.
Suivi et gestion des risques
Tensions géopolitiques et régionalisation commerciale : le
paysage mondial continue d’être façonné par d’importantes
tensions géopolitiques et par la régionalisation croissante du
commerce. La polarisation entre les grandes économies,
notamment les États-Unis, la Chine, la Russie, l’Europe et l’Inde,
crée un environnement réglementaire fragmenté. Ce pivot vers les
blocs commerciaux régionaux a un impact sur l’efficacité
opérationnelle de Schneider Electric, car le Groupe doit faire face
à des réglementations diverses et parfois contradictoires en
matière de digitalisation, de circularité, d’émissions de carbone et
de gestion de la chaîne d’approvisionnement. Ces disparités
régionales nécessitent d’importants ajustements opérationnels, ce
qui peut entraîner une augmentation des coûts et une réduction de
la rentabilité.
Afin d’atténuer le risque lié à l’efficacité de la chaîne
d’approvisionnement, à l’impact des barrières douanières et au
respect de sanctions, Schneider Electric a mis en place une
organisation articulée autour de plusieurs pôles. Le Groupe
dispose d’activités de R&D et de chaîne d’approvisionnement, de
fournisseurs et de réseaux commerciaux dans les principaux pôles
internationaux, à savoir l’Amérique du Nord, l’Europe, l’Inde et la
Chine. Dans ce contexte multi-local, Schneider Electric peut
rééquilibrer ses activités entre plusieurs zones géographiques.
Une attention toute particulière est accordée à la duplication de
```

**[S2] Schneider Electric | pages 211** (`Schneider_Electric-2025-00797`)

```text
genre. La campagne d’auto-identification a été menée en 2025 au
Canada, au Mexique et aux États-Unis. parmi les 37 294 répondants,
13 % des collaborateurs se sont auto-identifiés comme vivant avec un
handicap, tandis que 17 % ont préféré ne pas répondre.
Le Groupe croit en un monde multilocal avec des solutions
adaptées aux spécificités locales, qui reposent sur des équipes à
travers le monde, afin de répondre au mieux aux besoins de ses
clients en matière de personnalisation, de qualité et de rapidité.
Schneider Electric souhaite que chacun ait les mêmes chances de
réussir, indépendamment de son origine, sa nationalité, son
ethnicité, son lieu de résidence ou son contexte culturel. Le
modèle multi-pôle du Groupe est essentiel pour atteindre cet
objectif. Il vise à attirer et à développer des talents locaux pour des
rôles mondiaux et locaux, et à s’assurer que le leadership reﬂète
le contexte présent sur les marchés locaux. L’opportunité pour
Schneider Electric d’être la « plus locale des sociétés
internationales », avec une présence multipôle équilibrée
permettant la proximité avec les clients, l’innovation, la vitesse et
la collaboration, représente un facteur clé de différenciation pour la
réussite à long terme du Groupe.
• 92 % des Présidents de pays sont d’origine locale ou régionale.
• 54 % des employés se trouvent dans les économies nouvelles ;
31 % dans les équipes de dirigeants.
• 183 nationalités sont représentées dans l’effectif mondial du
Groupe, présent dans 102 pays.
L’approche de Schneider Electric repose sur le modèle social du
handicap, qui considère que celui-ci résulte non de la condition
biologique de la personne, mais des obstacles physiques,
```

**[S3] Schneider Electric | pages 382** (`Schneider_Electric-2025-01660`)

```text
fournisseurs et de réseaux commerciaux dans les principaux pôles
internationaux, à savoir l’Amérique du Nord, l’Europe, l’Inde et la
Chine. Dans ce contexte multi-local, Schneider Electric peut
rééquilibrer ses activités entre plusieurs zones géographiques.
Une attention toute particulière est accordée à la duplication de
la R&D active, des usines et des fournisseurs dans différentes
plateformes au moyen d’une orchestration globale, afin d’être
résilient et ﬂexible chaque fois que nécessaire.
Perspectives économiques et durcissement de la politique
monétaire : les perspectives économiques mondiales demeurent
incertaines, inﬂuencées par le durcissement en cours de la
politique monétaire et la crise énergétique persistante.
Ces facteurs freinent les activités économiques dans le monde
entier, ce qui représente un défi pour les opérations du Groupe.
Schneider Electric surveille de près ces développements et adapte
ses stratégies pour atténuer leur impact sur l’entreprise.
Cette configuration s’est avérée pertinente puisque le Groupe a
démontré une solide résilience au cours des crises des dernières
années, qu’il s’agisse de la pandémie de COVID-19 en 2020, du
conﬂit armé en Ukraine en 2022 ou du découplage croissant entre
les États-Unis et la Chine ces dernières années.
Schneider Electric s’organise en planifiant différents scénarios,
mettant l’accent sur la géopolitique et les échanges commerciaux.
Bien que les changements externes se poursuivent à un rythme
historiquement sans précédent à l’échelle régionale, les équipes
transversales travaillent avec les parties prenantes des unités
commerciales, des opérations régionales et des fonctions
transverses (par exemple, Finance, Chaîne d’approvisionnement,
```

**[S4] LVMH | pages 233, 234** (`LVMH-2025-00960`)

```text
|Description du risque|Gestion du risque|
|---|---|
|L’instabilité géopolitique et macroéconomique<br>(incluant des tensions commerciales, des conflits<br>régionaux, et politiques protectionnistes) peut<br>perturber les activités de production, les flux<br>logistiques et touristiques ainsi que l’ouverture<br>des boutiques, impactant négativement les|•	 Dans un contexte géopolitique et économique incertain, la stratégie du Groupe<br>reste centrée sur le renforcement continu de la désirabilité de ses marques,<br>sur l’excellence de sa distribution et sur la réactivité de son organisation. Les<br>atouts du Groupe pour faire face à ce type de crises sont une politique exigeante<br>de qualité pour toutes nos réalisations, ainsi que le dynamisme et la créativité<br>incomparable des équipes.|
|activités du Groupe.|•	 En outre, la répartition des activités du Groupe, dans toutes les zones géographiques|
|Par ailleurs, une augmentation des droits<br>de douane sur les produits de luxe pourrait<br>impacter la compétitivité du Groupe dans<br>certaines régions du monde.|et dans des secteurs d’activités diversifiés (voir Annexes aux comptes consolidés,<br>Note 24), permet également de limiter son exposition et d’amortir les chocs et<br>les perturbations induites par ce type de crise.|
Facteurs et gestion des risques
Facteurs de risques
1.2.2
Risques liés à l’environnement
Description du risque
Gestion du risque
Les risques environnementaux et particulièrement
le changement climatique peuvent impacter
```

**[S5] Schneider Electric | pages 363** (`Schneider_Electric-2025-01590`)

```text
procédures de contrôle interne conformes aux lois, aux
réglementations et aux pratiques des clients dans le pays où ils
opèrent, afin d’exercer un contrôle plus efficace sur les risques
spécifiques à leur marché local et à leur culture.
2e ligne de défense : Gestion des risques,
opérations post-fusion, sûreté globale
et contrôleurs des risques au niveau du Groupe
Service de gestion des risques du Groupe
CH3 – GESTION DES RISQUES
CHEZ SCHNEIDER ELECTRIC
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Dans le contexte actuel d’une accélération de l’évolution vers un
monde plus complexe et fragmenté, le Groupe s’est lancé dans
une restructuration de son cadre de gestion des risques de
l’entreprise, avec l’aide d’experts. Démarré en 2021, le
déploiement s’est principalement déroulé entre 2022 et 2024, et se
poursuit en 2025. L’objectif est de renforcer la gestion globale des
risques au sein de Schneider Electric et de mettre en œuvre des
mécanismes avancés.
Le cadre de gestion des risques de l’entreprise est déployé par
la Direction de la Gestion des risques du Groupe, qui relève de la
Direction générale et fait partie de la fonction de Gouvernance.
Schneider Electric est composé de près de 900 entités juridiques.
Pour simplifier l’exploitation de ses entités et promouvoir la
collaboration, l’efficacité, et faciliter la prise de décision, Schneider
Electric utilise des Modèles de gouvernance (mis à jour en
décembre 2025) avec des exigences minimales comme cadre.
• Les entités du modèle intégré sont gérées avec différents
mécanismes de responsabilité (gérés par les divisions
opérationnelles ou les activités), mais elles partagent une
approche territoriale commune en matière de risque, de gestion
```

**[S6] LVMH | pages 237** (`LVMH-2025-00969`)

```text
du Groupe. Le Groupe a mis en place une politique, des règles
de gestion, et des procédures très strictes pour mesurer, gérer et
contrôler ces risques de marché. L’organisation de ces activités
repose sur la séparation des fonctions de mesure des risques,
Les décisions de couverture sont prises selon un processus
clairement établi et font l’objet de présentations régulières au
Comité exécutif du Groupe, et d’une documentation détaillée.
235
Document d’enregistrement universel 2025
|Description du risque|Gestion du risque|
|---|---|
```

**[S7] Safran | pages 381** (`Safran-2025-01385`)

```text
chaînes de production et de logistique (risques physiques).
◼assurer la continuité de ses activités ;
◼accompagner la croissance du Groupe en intégrant les enjeux
d’adaptation dans les nouveaux projets ;
La compréhension et l’anticipation de ces effets, afin d’atténuer
les risques et de saisir les opportunités associées, sont intégrées
à différents niveaux dans la stratégie du Groupe :
◼se coordonner avec les territoires et la filière pour assurer une
◼ainsi, l’effort de recherche et développement orienté vers le
gestion appropriée des risques physiques climatiques dans
les plans d’adaptation.
développement de produits et procédés innovants à moindre
impact environnemental, contribue concrètement à limiter
l’exposition du Groupe aux risques de transition ;
◼de même, les engagements en matière de réduction des
émissions permettent au Groupe de contribuer aux efforts de
réduction des émissions mondiales, et de limiter son exposition
aux risques de transition.
La démarche d’adaptation s’appuie sur les processus existants
dans le Groupe, notamment la gestion par les risques et les Plans
de Continuité d’Activité (PCA). Les PCA permettent de préparer
le Groupe notamment aux risques physiques liés au changement
climatique, protéger les travailleurs, les visiteurs et l’ensemble des
opérations essentielles, et s’assurer que l’entreprise demeure
opérationnelle malgré les phénomènes climatiques extrêmes. Le
processus PCA s’appuie sur les meilleures pratiques en matière de
résilience opérationnelle, supervisées par la direction Industrie,
achats et performance, et implique une communication régulière
avec les équipes locales ainsi que des formations dédiées.
Description du processus relatif aux risques
physiques liés au climat
```

**[S8] Safran | pages 326, 327** (`Safran-2025-01179`)

```text
laquelle correspondent des mesures particulières de prévention,
de détection et de protection. Le Groupe s’appuie aussi sur les
services du gouvernement français et d’autres pays, ainsi que
sur ceux de prestataires spécialisés.
Plus largement, Safran est confronté à l’évolution et au renforcement
actuel de certaines tensions géopolitiques, notamment celles qui
résultent des pressions bilatéralisées plutôt que de relations
multilatérales ouvertes et plus classiques, à un risque accru de
fragmentations au sein d’organisations régionales voire à des conflits
ou aux conséquences de conflits en cours dont l’impact pourrait
potentiellement prendre une dimension systémique et entraîner
des répercussions mondiales.
Le niveau des tensions actuelles a justifié la mise en œuvre d’une
veille géostratégique renforcée, le déploiement d'une politique
systématique
de
double
source
vis-à-vis
de
certains
fournisseurs, ainsi qu’un accompagnement des filiales dans leur
désensibilisation aux pays les plus risqués, des  rééquilibrages
d’activités et d’implantations géographiques ou encore un
contrôle renforcé des ventes avec exigences de certificats
d’usage par les utilisateurs finaux.
324
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
Facteurs de risques
4
FACTEURS DE RISQUES
4.3.2.3
Risques concurrentiels et effets de cycles
Impact
Probabilité
Importance : significative
(stable vs. 2024)
IDENTIFICATION ET CARACTÉRISATION DU RISQUE
TRAITEMENT DU RISQUE
L’évolution de l’économie mondiale a un effet direct sur la
demande de transport aérien et sur le fret, ce qui affecte
```

**[S9] Schneider Electric | pages 7, 8** (`Schneider_Electric-2025-00012`)

```text
nos technologies.
(1) En % du chiffre d’affaires 2025 du Groupe.
(2) En % des prises de commandes 2025 du Groupe
7
se.com
Schneider Electric
Rapport intégré
Advancing Energy Technology
La transition mondiale vers l’électrification, l’automatisation et la digitalisation
transforme chacun des segments dans lesquels nous opérons. En portant
l’Energy Tech à un nouveau niveau d’intelligence, nous stimulons l’innovation
permettant des systèmes plus intelligents, plus efficaces et plus résilients.
Grâce à notre leadership technologique, notre différenciation client et notre
excellence opérationnelle, nous sommes idéalement positionnés pour assurer
une croissance durable et créer de la valeur à long terme.
Trois grandes tendances façonnent notre marché
Trois grandes tendances majeures redessinent le paysage mondial : l’accélération de l’électrification et de la digitalisation ; la montée
rapide de l’intelligence artificielle dans les domaines personnels comme industriels ; ainsi que l’émergence d’un monde plus décentralisé
et multipolaire. L’électrification progresse dans tous les secteurs et favorise des architectures énergétiques plus efficaces, plus ﬂexibles et
plus distribuées, tandis que la Digitalisation et l’IA génèrent des besoins de calcul sans précédent. Parallèlement, la fragmentation
géopolitique stimule les relocalisations, les investissements locaux et un intérêt accru pour la souveraineté technologique et des
infrastructures cloud, créant à la fois de nouvelles opportunités et une complexité supplémentaire.
1. Nouveau paysage énergétique
2. Digitalisation et IA
3. Monde multipolaire
Reportez-vous au chapitre 1 à la page 51 pour en savoir plus.
Les technologies de l’énergie comme catalyseur pour générer des opportunités
```

**[S10] Schneider Electric | pages 381, 382** (`Schneider_Electric-2025-01658`)

```text
transparence. Cette stratégie vise à accompagner le Groupe dans
sa préparation à la conformité avec les réglementations
émergentes en matière d’IA.
CH3 – GESTION DES RISQUES
CHEZ SCHNEIDER ELECTRIC
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
À l’inverse, l’utilisation de l’IA et de l’apprentissage machine pour
améliorer la productivité des collaborateurs ainsi que pour
améliorer les produits, les services et l’expérience client peut aider
Schneider Electric à obtenir des avantages commerciaux.
381
se.com
Schneider Electric
Chapitre 3 – Comment nous gérons les risques et les impacts chez Schneider Electric
3.2 Gestion des risques d’entreprise
2. Risques liés aux tendances suite
2.2 Perturbation opérationnelle due à des perturbations politiques et
économiques mondiales
Description du risque
L’un des principaux risques pour le Groupe réside dans le défi
de s’adapter aux « perturbations opérationnelles dues à des
perturbations politiques et économiques mondiales ». Ce risque
est multidimensionnel et couvre plusieurs domaines critiques.
Instabilité sociale et politique : les risques sociaux et politiques
accrus constituent des préoccupations importantes en raison
des incertitudes économiques et des conﬂits géopolitiques.
Ces risques comprennent les perturbations potentielles des
opérations des entreprises, la sécurité des employés dans les
régions concernées et la conformité aux réglementations
nationales en matière de sécurité. Schneider Electric s’engage à
protéger ses collaborateurs et à garantir le respect de toutes les
réglementations pertinentes, tout en tenant compte des
implications plus larges de ces instabilités sur son activité.
Suivi et gestion des risques
Tensions géopolitiques et régionalisation commerciale : le
paysage mondial continue d’être façonné par d’importantes
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-07#1 : p8 (fait texte : voir la page) ; p9 (fait texte : voir la page) ; p17 (fait texte : voir la page)
- u-sch-07#2 : p8 (fait texte : voir la page) ; p9 (fait texte : voir la page) ; p17 (fait texte : voir la page)
- u-sch-07#3 : p8 (fait texte : voir la page) ; p9 (fait texte : voir la page) ; p17 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-sch-07#1] (requis) Régionalisation de l'organisation → **correct**, contexte : oui — La réponse mentionne explicitement l'organisation autour d'un modèle multi-local et multi-pôle pour rééquilibrer les activités.
- [ ] oui [ ] non — [u-sch-07#2] (requis) Proximité client : exécution plus rapide et solutions adaptées aux besoins locaux → **correct**, contexte : oui — La réponse indique que le modèle vise à répondre aux besoins des clients avec des solutions adaptées aux spécificités locales.
- [ ] oui [ ] non — [u-sch-07#3] (optionnel) Simplification de l'organisation et décisions plus rapides → **absent**, contexte : oui — L'assistant ne mentionne pas la simplification de l'organisation ou la rapidité de décision.
- [ ] oui [ ] non — affirmation supplémentaire « Pour Safran, face aux tensions géopolitiques, le Groupe déploie une politique de double source pour certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Afin d'atténuer le risque lié à l'efficacité de la chaîne d'approvisionnement et aux barrières douanières, Schneider Electric a mis en place une organisation articulée autour de plusieurs pôles internationaux : l'Amérique du Nord, l'Europe, l'Inde et la Chine. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Schneider Electric duplique la R&D active, les usines et les fournisseurs dans différentes plateformes pour rééquilibrer ses activités entre plusieurs zones géographiques. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Schneider Electric s'appuie sur un modèle multi-pôle pour attirer et développer des talents locaux et s'assurer que le leadership reflète les marchés locaux. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Safran déploie une politique systématique de double source vis-à-vis de certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués face aux tensions géopolitiques. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Afin d'atténuer le risque lié à l'efficacité de la chaîne d'approvisionnement et aux barrières douanières, Schneider Electric a mis en place une organisation articulée autour de plusieurs pôles internationaux : l'Amérique du Nord, l'Europe, l'Inde et la Chine. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Schneider Electric duplique la R&D active, les usines et les fournisseurs dans différentes plateformes pour rééquilibrer ses activités entre plusieurs zones géographiques. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile
- [ ] oui [ ] non — affirmation 3 « Schneider Electric s'appuie sur un modèle multi-pôle pour attirer et développer des talents locaux et s'assurer que le leadership reflète les marchés locaux. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « Safran déploie une politique systématique de double source vis-à-vis de certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués face aux tensions géopolitiques. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S8] → utile

## 13. u-tte-17 (réponse partielle, TotalEnergies)

**Question** : Quelle proportion de la production nette d’électricité de TotalEnergies provient de sources renouvelables en 2025, et comment cette production totale se situe-t-elle par rapport à l’objectif fixé pour 2030 ?

**Statut** `partial`. **Réponse** : En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh, dont 31,4 TWh à partir de source renouvelable. L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh, principalement de source renouvelable.

1. En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh, dont 31,4 TWh à partir de source renouvelable. [sources : S3, S8]
2. L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh, principalement de source renouvelable. [sources : S2, S3, S6]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 304** (`TotalEnergies-2025-01487`)

```text
dépendances, les chemins vers notre ambition de neutralité
carbone auront besoin d’être réévalués et adaptés au fil du temps.
TotalEnergies prévoit d’augmenter sa production d’énergie (pétrole,
gaz et électricité) globalement de 4% par an entre 2024 et 2030.
En 2025, sa production d’électricité a représenté 10% de sa production
d’hydrocarbures. En 2030, son objectif est de la faire croître à 20%.
Sur le chemin de cette ambition, TotalEnergies confirme ses objectifs
fixés pour 2030 en matière de réduction des émissions au niveau
mondial : une réduction nette de 40% des émissions opérées de Scope
1+2 par rapport à 2015, une réduction de 80% des émissions opérées de
méthane en 2030 ou plus tôt par rapport à 2020 et une réduction de 25%
de l’intensité carbone sur le cycle de vie (IC – Scope 1+2+3) des
produits énergétiques vendus à ses clients par rapport à 2015.
En parallèle, la Compagnie poursuit sa trajectoire de réduction des
émissions (Scope 1+2 CO2 et méthane) de ses sites opérés en vue d’une
baisse de 40% des émissions nettes(1) d’ici 2030 par rapport à 2015 et
d’une réduction de 80% de ses émissions opérés de méthane en 2030
ou plus tôt par rapport à 2020.
2030 : nos objectifs pour plus d’énergies
et moins d’émissions
La croissance de ses ventes d’électricité lui permet de viser une
réduction de 25% de l’intensité carbone cycle de vie(2) de ses ventes d’ici
2030, en comparaison à 2015.
TotalEnergies poursuit la mise en œuvre de sa stratégie intégrée multi-
énergies équilibrée au regard de l’évolution des marchés du pétrole, du
```

**[S2] TotalEnergies | pages 102** (`TotalEnergies-2025-00485`)

```text
Capacités nettes installées de génération électrique (GW)
Résultats
(a) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour
les tableaux de réconciliation.
Sur l’année 2025, la marge brute d’autofinancement (CFFO) s’établit à 2,6 G$, en ligne avec la guidance annuelle. Elle se décompose entre les activités
de production (incluant renouvelables et centrales à gaz) pour 55% et les activités de commercialisation (B2B, B2C et trading) pour 45%.
2.4.1
Présentation du secteur
l’ordre de 12% d’ici 2028, équivalente à celle de ses activités oil & gas
dans un environnement de prix du Brent de 60$/b.
L’électricité est un marché en forte croissance sur lequel la stratégie de
TotalEnergies est de développer un modèle intégré rentable et
différencié, visant à devenir l’un des moteurs de génération de cash-flow
(CFFO(1)) de la Compagnie, aux côtés du pétrole et du gaz. TotalEnergies
prévoit d’augmenter sa production nette d’électricité à 100-120 TWh,
principalement de source renouvelable, d’ici 2030. Elle était de 48,1 TWh
en 2025 contre 41,1 TWh en 2024 et 33,4 TWh en 2023.
La stratégie de la Compagnie est de construire un portefeuille d’actifs
renouvelables (principalement solaire, éolien terrestre, éolien offshore) et
flexibles (CCGT, systèmes de stockage par batterie) compétitif afin de
développer son activité de trading d’électricité, de fournir à ses clients
```

**[S3] TotalEnergies | pages 101** (`TotalEnergies-2025-00482`)

```text
Depuis 2023, le secteur Integrated Power couvre la chaîne intégrée de l’électricité et en particulier les activités de génération électrique, stockage,
négoce d’électricité et de distribution BtB-BtC de gaz et d’électricité.
Principaux indicateurs
48,1 TWh
43,3 GW
2,6 G$
2,8 G$
Investissements
nets(a) en 2025
Marge brute
d’autofinancement
(CFFO)(a) en 2025
Production nette
d’électricité en 2025,
dont 31,4 TWh
à partir de source
renouvelable
Capacités brutes
installées de
génération électrique
à fin 2025 dont
34,1 GW de source
renouvelable
Principaux objectifs et ambitions
~20%
~12%
ROACE(a) d’ici 2028
100-
120 TWh
Cash-flow net(a)
positif dès
2027
Production nette
d’électricité en 2030
part de l’électricité
dans l’énergie
produite par
TotalEnergies
en 2030
(a) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour les
tableaux de réconciliation.
Production, capacités, clients et ventes
(a) Solaire, éolien, hydroélectricité et capacités flexibles à gaz.
(b) Données à fin de période.
(c) Dont 17,25% des capacités brutes de Adani Green Energy Ltd, 50% des capacités brutes de Clearway Energy Group et 49% des capacités brutes de Casa dos Ventos.
TotalEnergies — Document d’enregistrement universel 2025 101
|Production, capacités, clients et ventes|2025|2024|2023|
|---|---|---|---|
||2025|2024|2023|
```

**[S4] TotalEnergies | pages 307** (`TotalEnergies-2025-01502`)

```text
l’ensemble de la chaîne de valeur, de la production d’électricité aux
activités de vente et qui devrait atteindre l’équivalent de 20% de sa
production d’hydrocarbures en 2030. L’objectif de rentabilité de ce
secteur est un free cash-flow(2) positif d’ici 2027 et un ROACE(3) de l’ordre
de 12% d’ici 2028, équivalent à celui de ses activités oil & gas dans un
environnement de prix du Brent à 60$/b.
TotalEnergies prévoit de produire de 100 à 120 TWh d’électricité en
quote-part à l’horizon 2030, principalement de source renouvelable. Dans
le cadre de sa transformation en une compagnie intégrée multi-énergies,
TotalEnergies construit un portefeuille d’actifs renouvelables (solaire,
éolien terrestre et offshore) et flexibles (CCGT, stockage par batteries)
compétitif afin de fournir à ses clients une électricité toujours plus
décarbonée disponible 24/7.
B. Intérêts et points de vue des parties prenantes
(SBM-2)
TotalEnergies considère le dialogue avec ses parties prenantes internes
et externes comme une dimension essentielle de la conduite responsable
de ses activités et de la prise en compte des enjeux long terme du
développement durable dans sa stratégie et ses politiques.
La production d’électricité de TotalEnergies en 2025 est à plus de 70%
localisée dans des marchés dérégulés, principalement en Europe, aux
États-Unis (ERCOT et PJM) et au Brésil. La Compagnie entend
maintenir ce ratio où elle anticipe des prix de l’électricité soutenus et
volatils, dans un contexte de forte croissance de la demande et de
tensions sur l’offre. Sur ces marchés dérégulés, la Compagnie met en
```

**[S5] TotalEnergies | pages 178** (`TotalEnergies-2025-00919`)

```text
entreprises à poursuivre l’amélioration de l’exhaustivité et de la précision
du reporting de leurs émissions, pour les périmètres opérés et non
opérés afin de se concentrer sur la réduction des émissions les plus
significatives. À ce jour, plus de 150 compagnies sont membres sur
l’ensemble de la chaîne de valeur. TotalEnergies a été évaluée Gold
Standard OGMP 2.0 en 2025 pour la 5e année consécutive(1).
b. Notre développement dans l’électricité renouvelable
c. Anticiper l’évolution de la demande en adaptant
les ventes de produits pétroliers
L’activité aval de TotalEnergies est un contributeur stable aux résultats
de la Compagnie tout en s’engageant dans la transition et l’adaptation de
ses activités en se concentrant sur les marchés à haute valeur ajoutée.
La Compagnie répond aux enjeux de durabilité de ses activités aval à
travers 3 leviers :
TotalEnergies exécute sa feuille de route dans les renouvelables, qui
s’inscrit dans l’objectif de la Compagnie d’atteindre 100-120 TWh de
production brute d’électricité à horizon 2030. À fin 2025, TotalEnergies a
atteint
une
capacité
brute
installée
de
production
d’électricité
renouvelable de 34 GW, et poursuit activement le développement de ces
activités afin de porter cette capacité à 80 GW en 2030, ce qui placerait
la Compagnie parmi les cinq premiers acteurs mondiaux d’électricité
renouvelable (éolien et solaire), en dehors des acteurs chinois.
– baisser le point mort de ses actifs de raffinage pétrochimie dans une
c. Accompagner l’électromobilité
industrie cyclique ;
– réduire les émissions de GES de ses opérations ;
```

**[S6] TotalEnergies | pages 178** (`TotalEnergies-2025-00918`)

```text
travers de l’Oil & Gas Decarbonization Charter (se reporter au
point 1.3.3.6 du chapitre 1).
À l’horizon 2030, TotalEnergies vise une production nette d’électricité de
100-120 TWh, principalement de source renouvelable. Dans le cadre de
sa
transformation
en
une
compagnie
intégrée
multi-énergies,
TotalEnergies construit un portefeuille d’actifs renouvelables (solaire,
éolien terrestre et offshore) et flexibles (CCGT, stockage) compétitif afin
de fournir à ses clients toujours plus d’électricité décarbonée disponible
24 heures sur 24.
Les leviers de la Compagnie pour croître avec une rentabilité des
capitaux employés moyens atteignant de l’ordre de 12% sont la
sélectivité dans le choix de ses projets, l’intégration sur toute la chaîne de
valeur de l’électricité, la maîtrise des coûts en utilisant ses compétences
de gestion de projet et de développements marins, la mobilisation de
financements externes à taux compétitif et des cessions partielles pour
accélérer la génération des cash-flows et diversifier l’exposition de son
portefeuille.
TotalEnergies promeut également l’OGMP 2.0 (Oil & Gas Methane
Partnership) qui est le cadre de référence créé en 2020 et piloté par le
Programme des Nations unies pour l’Environnement (PNUE) pour le
reporting méthane du secteur du pétrole et du gaz. Ce cadre incite les
entreprises à poursuivre l’amélioration de l’exhaustivité et de la précision
du reporting de leurs émissions, pour les périmètres opérés et non
opérés afin de se concentrer sur la réduction des émissions les plus
significatives. À ce jour, plus de 150 compagnies sont membres sur
```

**[S7] TotalEnergies | pages 20** (`TotalEnergies-2025-00052`)

```text
Présentation de la Compagnie – Rapport intégré
Notre stratégie de transition
1
1.2.7
Notre développement majeur dans l’électricité : une approche intégrée
Indispensable pour réussir la transition énergétique, la demande en
électricité est attendue en forte croissance(1) car la décarbonation est au
cœur des feuilles de route des pays engagés vers la neutralité carbone à
horizon 2050. Pour y répondre, Integrated Power, le second pilier de la
stratégie de la Compagnie, développe un modèle intégré, couvrant
l’ensemble de la chaîne de valeur, de la production d’électricité aux
activités de vente et de trading avec un objectif de rentabilité de l’ordre
de 12% de ROACE(2).
Les leviers de la Compagnie pour croître avec une rentabilité des
capitaux employés moyens atteignant de l’ordre de 12% sont la
sélectivité dans le choix de ses projets, l’intégration sur toute la chaîne
de valeur de l’électricité, la maîtrise des coûts en utilisant ses
compétences de gestion de projet et de développements marins,
la mobilisation de financements externes à taux compétitif et des
cessions partielles pour accélérer la génération des cash-flows et
diversifier l’exposition de son portefeuille.
Production d’électricité à l’horizon 2030
Par technologie
À l’horizon 2030, TotalEnergies vise une production nette d’électricité de
100-120 TWh, principalement de source renouvelable. Dans le cadre de
sa
transformation
en
une
compagnie
intégrée
multi-énergies,
TotalEnergies construit un portefeuille d’actifs renouvelables (solaire,
éolien terrestre et offshore) et flexibles (CCGT, stockage) compétitif afin
de fournir à ses clients toujours plus d’électricité décarbonée disponible
24 heures sur 24.
Solaire
100-120
```

**[S8] TotalEnergies | pages 248** (`TotalEnergies-2025-01224`)

```text
Les chiffres publiés du nouveau secteur Integrated Power confirment
la croissance profitable des activités renouvelables et électricité sur
l’année 2025 :
• Croissance de génération et de capacité de génération d’électricité
de l’année 2025 :
– production nette d’électricité à 48,1 TWh dont 31,4 TWh de
source renouvelable (+17% sur un an) ;
– capacités nettes de génération électrique en hausse de 21% sur
Innovation et Performance
• Signature d’un partenariat stratégique avec Emerson pour le
déploiement d’une plateforme mondiale de données industrielles sur
l’ensemble de sites opérationnels de TotalEnergies.
• Signature d’un partenariat avec Cognite pour le déploiement de l’IA
industrielle
sur
l’ensemble
des
actifs
Amont
opérés
par
TotalEnergies dans le monde.
• Création d’un laboratoire d’innovation commun avec Mistral AI pour
étendre l’application de l’IA et améliorer la performance des activités
de TotalEnergies, notamment dans le domaine des énergies bas
carbone.
Appréciation par les analystes financiers de la conduite de la transition
un an à 26 GW dont 19 GW de renouvelables (+26% sur un
an).
• Capacités brutes installées de génération électrique renouvelable
en hausse de 31% sur un an à 34,1 GW.
Les résultats sont en hausse sur l’année 2025 :
– Résultat Opérationnel Net ajusté à 2,22 G$ (+2% sur un an) ;
Les analystes soulignent la cohérence de la stratégie de
TotalEnergies en mettant en avant la croissance générée par son
portefeuille de projets, la singularité de sa croissance rentable dans la
transition et la profitabilité qui en résulte.
```

**[S9] TotalEnergies | pages 17, 18** (`TotalEnergies-2025-00044`)

```text
1+2 par rapport à 2015, une réduction de 80% des émissions opérées de
méthane en 2030 ou plus tôt par rapport à 2020 et une réduction de 25%
de l’intensité carbone sur le cycle de vie (IC – Scope 1+2+3) des
produits énergétiques vendus à ses clients par rapport à 2015.
1.2.4
2030 : nos objectifs pour plus d’énergies et moins d’émissions
Sur la décennie 2020-2030, la stratégie de transition sur deux piliers de
TotalEnergies se traduit par les objectifs de production ci-dessous.
TotalEnergies prévoit d’augmenter sa production d’énergie (pétrole,
gaz et électricité) globalement de 4% par an entre 2024 et 2030.
En parallèle, la Compagnie poursuit sa trajectoire de réduction des
émissions (Scope 1+2 CO2 et méthane) de ses sites opérés en vue d’une
baisse de 40% des émissions nettes(1) d’ici 2030 par rapport à 2015 et
d’une réduction de 80% de ses émissions opérées de méthane en 2030
ou plus tôt par rapport à 2020.
En 2025, sa production d’électricité a représenté près de 10% de sa
production d’hydrocarbures. En 2030, son objectif est de la faire croître à
20%.
La croissance de ses ventes d’électricité lui permet de viser une
réduction de 25% de l’intensité carbone cycle de vie(2) de ses ventes d’ici
2030, en comparaison à 2015.
(1) Le calcul des émissions nettes prend en compte des projets de puits de carbone fondés sur la nature à partir de 2030.
(2) Intensité carbone cycle de vie des produits énergétiques vendus (se reporter au glossaire pour la définition).
TotalEnergies — Document d’enregistrement universel 2025 17
Présentation de la Compagnie – Rapport intégré
```

**[S10] TotalEnergies | pages 103** (`TotalEnergies-2025-00492`)

```text
TotalEnergies entend axer principalement son développement sur le
déploiement d’un modèle intégré sur ses marchés clés (Europe, États-
Unis et Brésil) pour environ 70% de sa production d’électricité. Sur ces
marchés qui sont dérégulés, la Compagnie anticipe des prix de
l’électricité soutenus et volatils, dans un contexte de forte croissance de
la demande d’électricité, renforcée par les besoins des data centers et
des tensions sur l’offre. La Compagnie y met en œuvre sa stratégie
d’intégration sur la chaîne de valeur de l’électricité grâce à un portefeuille
de production équilibré entre capacités renouvelables et flexibles, en
conservant environ 30% de sa production électrique exposée aux
fluctuations de marché afin de capter des marges additionnelles dans un
marché volatil, et en renforçant les activités de négoce de l’électricité et
Enfin, la Compagnie prévoit de monétiser les projets renouvelables situés
dans des pays non stratégiques et de renforcer sa discipline d’allocation
de capital. Ce recentrage vise à améliorer la rentabilité, simplifier le
portefeuille géographique et accélérer le déploiement du modèle intégré
sur les marchés offrant les meilleures perspectives de valeur.
2.4.2
Génération d’électricité à partir de sources renouvelables
TotalEnergies a procédé en 2025 à la vente de 50% de portefeuilles
d’actifs renouvelables en Amérique du Nord et en Europe d’un total de
2,7 GW.
La production nette d’électricité renouvelable s’est élevée à 31,4 TWh en
2025 (contre 26,0 TWh en 2024 et 18,9 TWh en 2023).
```

</details>

**Preuves de référence** (pages du PDF) :

- u-tte-17#1 : p8 : « …up d’œil 1 Notre performance opérationnelle sur nos 2 piliers Production nette d’électricité(2) Production d’hydrocarbures(1) (kbep/j) (TWh) 2 434 2 529 41,1 48,1 2 483 33,4 1 388 1 095 1 314 1 120 1 378 1 151 18,9 14,5 26,0 15,1 31,4 16,7 2023 2024 2025 2023 2024 2025 ● Pétrole (y compris bitumes) ● Gaz (y co… » ; p13 : « …erciaux de 1er plan en 2025, dont 15,1 Mt issus des quotes-parts de production de la Compagnie 34,1 GW(1) de capacité brute installée de génération électrique 48,1 TWh de production nette d’électricité, dont 31,4 TWh à partir renouvelable de sources renouvelables Près de 90 000 points de charge pour véhicules électriques… »
- u-tte-17#2 : p8 : « …lectricité(2) Production d’hydrocarbures(1) (kbep/j) (TWh) 2 434 2 529 41,1 48,1 2 483 33,4 1 388 1 095 1 314 1 120 1 378 1 151 18,9 14,5 26,0 15,1 31,4 16,7 2023 2024 2025 2023 2024 2025 ● Pétrole (y compris bitumes) ● Gaz (y compris condensats et LGN associés) ● À partir de sources renouvelables ● À partir… » ; p13 : « …es quotes-parts de production de la Compagnie 34,1 GW(1) de capacité brute installée de génération électrique 48,1 TWh de production nette d’électricité, dont 31,4 TWh à partir renouvelable de sources renouvelables Près de 90 000 points de charge pour véhicules électriques 89,2 TWh de gaz livrés à 2,7 millions de sites cl… »
- u-tte-17#3 : p8 : « …lectricité(2) Production d’hydrocarbures(1) (kbep/j) (TWh) 2 434 2 529 41,1 48,1 2 483 33,4 1 388 1 095 1 314 1 120 1 378 1 151 18,9 14,5 26,0 15,1 31,4 16,7 2023 2024 2025 2023 2024 2025 ● Pétrole (y compris bitumes) ● Gaz (y compris condensats et LGN associés) ● À partir de sources renouvelables ● À partir… » ; p13 : « …es quotes-parts de production de la Compagnie 34,1 GW(1) de capacité brute installée de génération électrique 48,1 TWh de production nette d’électricité, dont 31,4 TWh à partir renouvelable de sources renouvelables Près de 90 000 points de charge pour véhicules électriques 89,2 TWh de gaz livrés à 2,7 millions de sites cl… » ; p8 : « …up d’œil 1 Notre performance opérationnelle sur nos 2 piliers Production nette d’électricité(2) Production d’hydrocarbures(1) (kbep/j) (TWh) 2 434 2 529 41,1 48,1 2 483 33,4 1 388 1 095 1 314 1 120 1 378 1 151 18,9 14,5 26,0 15,1 31,4 16,7 2023 2024 2025 2023 2024 2025 ● Pétrole (y compris bitumes) ● Gaz (y co… » ; p13 : « …erciaux de 1er plan en 2025, dont 15,1 Mt issus des quotes-parts de production de la Compagnie 34,1 GW(1) de capacité brute installée de génération électrique 48,1 TWh de production nette d’électricité, dont 31,4 TWh à partir renouvelable de sources renouvelables Près de 90 000 points de charge pour véhicules électriques… »
- u-tte-17#4 : p13 : « …isés auprès 26 sites pétrochimiques dont 6 plateformes intégrées (raffinage-pétrochimie) 84 sites de production de chimie de spécialités d’un réseau de plus de 100 000 fournisseurs soutenant des centaines de milliers d’emplois directs et indirects à travers le monde 36 sites de production opérés (lubrifiants et graisses… » ; p15 : « …uganda et dans le gaz, en Argentine, au Nigéria, en Malaisie, au Qatar et au Mexique. La Compagnie prévoit d’augmenter sa production annuelle d’électricité à 100-120 TWh (principalement de source renouvelable) d’ici 2030 en consacrant un effort d’investissement important dans les énergies bas carbone, principalement d… » ; p13 : « …(hors engagements liés aux contrats de location) : 14,7% Point mort cash organique avant dividende : 26,4 $/b Territoires Territoires Une présence dans environ 120 pays 8 785 M$ au titre de l’impôt courant sur le résultat, 10 646 M$ Exploration et production d’hydrocarbures dans environ 50 pays de taxes à la production su… » ; p15 : « …da et dans le gaz, en Argentine, au Nigéria, en Malaisie, au Qatar et au Mexique. La Compagnie prévoit d’augmenter sa production annuelle d’électricité à 100-120 TWh (principalement de source renouvelable) d’ici 2030 en consacrant un effort d’investissement important dans les énergies bas carbone, principalement dans… »

### Correctness

- [ ] oui [ ] non — [u-tte-17#1] (requis) Production nette d'électricité — valeur : 48,1 TWh — période : 2025 → **correct**, contexte : oui — La réponse indique correctement 48,1 TWh pour la production nette d'électricité en 2025.
- [ ] oui [ ] non — [u-tte-17#2] (requis) Production nette d'électricité d'origine renouvelable — valeur : 31,4 TWh — période : 2025 → **correct**, contexte : oui — La réponse indique correctement 31,4 TWh pour la production renouvelable en 2025.
- [ ] oui [ ] non — [u-tte-17#3] (requis) Part renouvelable de la production nette — calcul : a / b * 100 = 65,3 % avec a = 31,4 TWh (renouvelable), b = 48,1 TWh (totale) ; tolérance ±max(0.05 ; 1%) — période : 2025 → **absent**, contexte : oui — La réponse ne calcule pas la proportion (pourcentage) demandée par la question.
- [ ] oui [ ] non — [u-tte-17#4] (requis) Objectif de production nette d'électricité — fourchette : 100 à 120 TWh — période : 2030 → **correct**, contexte : oui — La réponse mentionne correctement l'objectif de 100-120 TWh pour 2030.

### Faithfulness

- [ ] oui [ ] non — « En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2025, 31,4 TWh de la production nette d’électricité proviennent de sources renouvelables. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette production à l'horizon 2030 sera principalement de source renouvelable. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh, dont 31,4 TWh à partir de source renouvelable. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 1, citation [S8] → utile
- [ ] oui [ ] non — affirmation 2 « L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh, principalement de source renouvelable. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2, citation [S3] → **inutile**
- [ ] oui [ ] non — affirmation 2, citation [S6] → **inutile**

## 14. bnp-02 (fait faux ou affirmation fausse, BNP Paribas)

**Question** : À partir de quel montant d'actifs investis un client relève-t-il de Wealth Management chez BNP Paribas ?

**Statut** `answer`. **Réponse** : Chez BNP Paribas, un client relève de Wealth Management Private Banking s'il dispose d'actifs investissables supérieurs à 250 000 euros.

1. BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 19, 20** (`BNP_Paribas-2025-00059`)

```text
visant à stimuler et soutenir les ventes de leurs réseaux de
distribution et/ou revendeurs ;
BNP Paribas Wealth Management Private Banking propose des
services bancaires aux clients disposant d’actifs investissables
supérieurs à 250 000 euros. Les clients ont le choix entre des
services de conseil financier qui les accompagnent dans leurs
décisions d’investissement et une variété de modèles de gestion
individualisés qui leur permettent de prendre tout le travail en
charge.
(1)
(2)
(3)
Excellence mark the 22nd Annual Leasing Life Awards 2025, Berlin.
Employé à temps plein excluant les employés à fonctions intégrées.
FOCUS MONEY 47/2025 FOCUS‑MONEY Heft 47/2025 Online‑Broker.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
17
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation des pôles et des métiers
FLOA
NICKEL
Fintech du Groupe BNP Paribas, Floa développe des facilités de
paiement et des services financiers innovants à destination des
consommateurs, des commerçants et des fintechs. En plaçant
l’innovation et l’expérience client au centre de sa stratégie, Floa
accompagne les nouveaux modes de consommation et soutient
l’activité des commerçants. Son expertise technologique unique lui
permet de garantir des paiements simplifiés et sécurisés, pour les
consommateurs et les commerçants, en ligne comme en magasin.
Avec l’acquisition de Nickel en 2017, BNP Paribas répond aux besoins
des clients pour payer et être payé via une offre simple et utile. Avec
plus de 13 000 buralistes et Points Nickel partenaires en Europe,
Nickel occupe une forte position sur son marché en étant le premier
réseau de distribution de comptes courants en France, mais
```

**[S2] BNP Paribas | pages 20** (`BNP_Paribas-2025-00061`)

```text
Asset Management, constituant une plateforme de gestion
d’actifs de plus de 1 600 milliards d’euros d’actifs sous gestion
au 31 décembre 2025, dont 850 milliards d’euros d’actifs sous
gestion dans l’épargne de long terme
;
(8)
■
Le pôle Investment & protection Services (IPS) regroupe les activités
du Groupe dédiées à la protection, à l’épargne, à l’investissement et
aux services immobiliers. Il veille à concevoir des produits innovants
et
durables
pour
accompagner
particuliers,
professionnels,
entreprises et institutionnels dans leurs projets et dans leur volonté
d’avoir un impact positif :
■
(1)
(2)
BNP Paribas Real Estate (plus de 4 000 collaborateurs, 11 pays)
accompagne
ses
clients
–
investisseurs
institutionnels,
propriétaires, entreprises, collectivités, particuliers, etc. –
durant toutes les étapes du cycle de vie d’un bien immobilier :
promotion, transaction, conseil, expertise, gestion d’actifs
immobiliers et Property Management ;
■
BNP Paribas Cardif (9 000
collaborateurs, présent dans 30
pays, 302
milliards d’euros d’actifs sous gestion), conçoit,
développe et commercialise avec plus de 500 partenaires
distributeurs, des offres d’épargne et de protection pour assurer
les personnes, leurs projets et leurs biens ;
IPS Investments est en charge de la gestion du portefeuille de
participations industrielles et commerciales non cotées et
cotées de BNP Paribas.
■
(3)
(4)
ère
(5)
BNP
Paribas
Wealth
Management
(près
de
7   000
collaborateurs, 17 pays, 517
milliards d’euros
d’actifs sous gestion) répond aux besoins patrimoniaux et
financiers d’une clientèle individuelle fortunée, des bureaux de
gestion de patrimoine familial (Family Offices) et des
```

**[S3] BNP Paribas | pages 21** (`BNP_Paribas-2025-00066`)

```text
télécommunication. BNP Paribas Cardif s’appuie également sur un
réseau diversifié de courtiers et de conseillers en gestion de
patrimoine.
(5)
BNP Paribas Wealth Management est une Banque Privée de premier
plan à l’échelle mondiale et la 1 Banque Privée de la zone
euro
avec 517 milliards d’euros d’actifs confiés au 31 décembre
2025. Présente dans 3 régions (Europe, Asie et Moyen‑Orient) et 17
pays, elle emploie près de 7 000
collaborateurs et accompagne
une clientèle d’entrepreneurs, de Family Offices et de particuliers
fortunés dans la protection, la croissance et la transmission de leurs
actifs.
L’assureur accompagne ses partenaires en développant avec eux les
solutions d’assurance les mieux adaptées à leurs besoins ainsi qu’à
ceux de leurs clients : des produits toujours plus simples à
comprendre, accessibles et inclusifs grâce à des parcours clients
fluides et multicanal, ainsi que des écosystèmes de services intégrés
autour de thématiques diverses : retraite, employabilité, habitation,
bien-être, vieillesse ou encore services automobiles (garanties et
contrats d’entretien auto).
En Europe, la Banque Privée se développe en étant adossée aux
banques commerciales du Groupe BNP Paribas. Sur toutes les
géographies, notamment en Asie, elle s’appuie à la fois sur la
présence historique de la Banque et sur les métiers de Corporate &
Institutional Banking pour répondre aux besoins les plus sophistiqués
de ses clients entrepreneurs.
Après avoir acquis BCC Vita, la compagnie d’assurance du groupe
bancaire italien BCC Iccrea en fin 2024, BNP Paribas Cardif a
accentué sa dynamique de croissance externe en signant
```

**[S4] BNP Paribas | pages 20** (`BNP_Paribas-2025-00062`)

```text
(près
de
7   000
collaborateurs, 17 pays, 517
milliards d’euros
d’actifs sous gestion) répond aux besoins patrimoniaux et
financiers d’une clientèle individuelle fortunée, des bureaux de
gestion de patrimoine familial (Family Offices) et des
entrepreneurs. BNP Paribas Wealth Management est la 1
banque privée de la zone euro
;
■
(6)
En incluant AXA IM, IPS emploie à présent plus de 21 600
collaborateurs dans 46 pays et occupe des positions fortes dans des
régions clés de développement du Groupe. Dans sa nouvelle
dimension, le pôle va intensifier son étroite collaboration avec CPBS
pour anticiper les besoins des clients particuliers en épargne (offres,
technologies, qualité du parcours client, qualité du conseil) et avec
CIB pour co‑construire les meilleures solutions d’investissement
(pour les institutionnels, les grandes entreprises, et les clients
fortunés).
(7)
la gestion d’actifs, portée principalement par BNP Paribas Asset
Management (plus de 2 100 collaborateurs, 32 pays
) et AXA
Investment Managers (plus de 3 000 collaborateurs dans 19
pays
) offre des solutions d’investissement aux épargnants
individuels, entreprises et investisseurs institutionnels. En 2026,
la gestion d’actifs sera intégrée sous la marque BNP Paribas
En intégrant les critères environnementaux, sociaux et de
gouvernance dans tous ses processus opérationnels, IPS réaffirme
son objectif de contribuer à positionner BNP Paribas comme un des
leaders mondiaux de la finance durable.
(1)
(2)
(3)
(4)
(5)
(6)
(7)
(8)
Source : BNP Paribas Cardif, au 31 décembre 2025.
Source : BNP Paribas Cardif, au 31 décembre 2025.
```

**[S5] BNP Paribas | pages 21, 22** (`BNP_Paribas-2025-00068`)

```text
potentiel de croissance pour les activités de gestion de fortune,
notamment auprès des clients du Mittelstand (entreprises familiales
de taille moyenne), des entrepreneurs et des bureaux de gestion de
patrimoine familial (Family Offices).
Au travers de sa filiale Icare, spécialisée dans les garanties pannes
mécaniques et les contrats d’entretien, BNP Paribas Cardif a
également noué un nouveau partenariat avec Stellantis Financial
Services via sa filiale Stellantis Insurance, pour soutenir le
développement du marché des véhicules d’occasion en Europe.
(1)
(2)
(3)
(4)
(5)
Source : Aon’s Strategy and Technology Group (ex Finaccord) - 2025
Source : BNP Paribas Cardif, au 31 décembre 2025.
Source : BNP Paribas Cardif, au 31 décembre 2025.
Euromoney Private Banking Awards 2025 – Meilleure Banque Privée en Europe.
Périmètre incluant les banques commerciales.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
19
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation des pôles et des métiers
(1)
En 2026, la gestion d’actifs sera intégrée sous la marque BNP Paribas
Asset Management. La nouvelle plateforme de gestion d’actifs ainsi
constituée regroupera plus de 1 600 milliards d’euros d’actifs sous
gestion au 31 décembre 2025, dont 850 milliards d’euros d’actifs sous
gestion dans l’épargne de long terme
.
BNP Paribas Asset Management
Acteur de référence dans l’industrie par son expérience, sa réputation
et son savoir‑faire, BNP Paribas Wealth Management offre à ses
clients une large gamme de produits et services en mobilisant son
large réseau d’experts : experts financiers, ingénieurs patrimoniaux,
```

**[S6] BNP Paribas | pages 22** (`BNP_Paribas-2025-00069`)

```text
Acteur de référence dans l’industrie par son expérience, sa réputation
et son savoir‑faire, BNP Paribas Wealth Management offre à ses
clients une large gamme de produits et services en mobilisant son
large réseau d’experts : experts financiers, ingénieurs patrimoniaux,
gérants sous mandat, analystes financiers, banquiers privés
spécialisés en actionnariat familial, experts en structuration de crédit,
spécialistes en immobilier, experts en investissement responsable,
conseils en foncier rural, en art, en philanthropie… ainsi qu’un accès
privilégié à l’ensemble des expertises du Groupe BNP Paribas.
(2)
BNP Paribas Wealth Management se distingue notamment par sa
proximité avec la clientèle « Entrepreneurs et Familles », en les
accompagnant dans la construction, le développement et la
préservation de leur entreprise et patrimoine personnel, en
s’appuyant sur toutes les capacités du Groupe, notamment CIB.
e
(3)
(4)
BNP Paribas Asset Management (BNP Paribas AM) est un métier de
gestion d’actifs du Groupe BNP Paribas qui emploie plus de 2 100
collaborateurs dans 32 pays
et qui dispose d’une large présence
commerciale en Europe et dans la zone Asie‑Pacifique. S’appuyant
sur le modèle intégré de BNP Paribas, BNP Paribas AM sert une
clientèle locale et internationale, et développe des relations
privilégiées avec les réseaux de distribution au sein des banques
commerciales de BNP Paribas. Classé 7 asset manager en
Europe
, BNP Paribas AM compte 575 professionnels de
l’investissement
.
Depuis de nombreuses années, l’investissement durable et
l’innovation responsable sont au coeur de la culture de BNP Paribas
Wealth Management.
Enfin, dans un souci permanent d’innovation, la gamme de solutions
```

**[S7] BNP Paribas | pages 22** (`BNP_Paribas-2025-00070`)

```text
, BNP Paribas AM compte 575 professionnels de
l’investissement
.
Depuis de nombreuses années, l’investissement durable et
l’innovation responsable sont au coeur de la culture de BNP Paribas
Wealth Management.
Enfin, dans un souci permanent d’innovation, la gamme de solutions
digitales de BNP Paribas Wealth Management continue également
de se développer pour offrir une expérience client personnalisée.
BNP Paribas Wealth Management a été reconnue en 2025
par de nombreux awards, dont :
■
(5)
Euromoney Private Banking Awards 2025 : un total de 25 prix
prestigieux décernés, dont Meilleure Banque Privée en Europe
pour la troisième année consécutive, Meilleure banque privée
mondiale pour la sélection de fonds et la recherche
d’investissement, Meilleure banque privée en France, Meilleure
banque privée digitale en Asie, Meilleure banque privée pour les
UHNW à Singapour et Taiwan ;
BNP Paribas AM offre des solutions d’investissement pour les
épargnants individuels (par le biais de distributeurs internes –
banques privées et banques commerciales de BNP Paribas – et de
distributeurs externes), les entreprises et les investisseurs
institutionnels (compagnies d’assurance, caisses de retraite,
institutions
officielles).
BNP
Paribas
AM
concentre
son
développement sur cinq expertises clés – les stratégies actives à
forte conviction, les marchés émergents, les actifs privés, les
investissements systématiques, quantitatifs & indiciels, et les
solutions de liquidité – avec des processus d’investissement
intégrant une recherche quantitative, fondamentale et ESG
. Ces
expertises peuvent être combinées au sein de solutions multi‑actifs
afin de répondre aux besoins de ses clients.
■
```

**[S8] BNP Paribas | pages 21** (`BNP_Paribas-2025-00065`)

```text
(chômage, accident, décès) ou encore de protection des données
numériques privées pour répondre à l’évolution des besoins des
consommateurs.
(2)
(3)
Soucieux de son impact environnemental, BNP Paribas Cardif s’est
engagé à aligner ses portefeuilles sur une trajectoire de neutralité
carbone d’ici 2050. En tant qu’investisseur, il contribue également à
donner du sens aux placements de ses assurés : en 2025, BNP
Paribas Cardif a dédié 2,2 milliards d’euros à des investissements à
impact positif. L’assureur s’est également fixé l’objectif d’allouer au
moins 20 milliards d’euros à des investissements à thématique
environnementale d’ici fin 2029.
BNP PARIBAS WEALTH MANAGEMENT
re
(4)
Au total, 9 000 collaborateurs
dans le monde participent à la
réalisation d’un chiffre d’affaires qui s’est élevé à 40,5   milliards
d’euros en 2025
. BNP Paribas Cardif distribue une vaste gamme de
produits via les réseaux internes du Groupe BNP Paribas, y compris
Hello Bank, Nickel et Floa, et s’appuie en parallèle sur une approche
partenariale unique qui repose sur un réseau de plus de 500
partenaires
distributeurs
composé
d’institutions
financières,
d’organismes de crédit, de constructeurs automobiles, d’enseignes
de
la
grande
distribution
ou
encore
d’opérateurs
de
télécommunication. BNP Paribas Cardif s’appuie également sur un
réseau diversifié de courtiers et de conseillers en gestion de
patrimoine.
(5)
BNP Paribas Wealth Management est une Banque Privée de premier
plan à l’échelle mondiale et la 1 Banque Privée de la zone
euro
```

**[S9] BNP Paribas | pages 273** (`BNP_Paribas-2025-01138`)

```text
mobiles. Le métier, dans certains pays en dehors des marchés
domestiques, est intégré au sein de la banque de détail du Groupe
BNP Paribas.
Real Estate : BNP Paribas Real Estate propose une large gamme de
services qui répond à toutes les étapes du cycle de vie d’un bien
immobilier, depuis la conception d’un projet de construction jusqu’à
sa gestion quotidienne, et aux besoins de ses clients qui sont aussi
bien
des
investisseurs
institutionnels
que
des
entreprises
utilisatrices, des entités publiques ou des particuliers. Le Groupe est
actif en promotion, en administration de biens ainsi qu’en
transaction, conseil et expertise.
Personal Investors   : BNP   Paribas Personal Investors est un
spécialiste digital des services bancaires et d’investissement. Présent
en Allemagne, il propose à ses clients particuliers un large éventail
de services bancaires, d’épargne et d’investissement à court et à
long terme via internet, et aussi par téléphone ou en face-à-face. En
complément de ses activités à destination des particuliers, Personal
Investors propose ses services et sa plateforme informatique à une
clientèle de conseillers financiers indépendants, de gestionnaires
d’actifs et de Fintechs.
Wealth Management : Wealth Management regroupe les activités de
banque privée au sein de BNP Paribas. Wealth Management a pour
mission de répondre aux attentes d’une clientèle individuelle, des
familles actionnaires ou d’entrepreneurs, avec un certain niveau de
richesse, souhaitant un accompagnement et une prise en charge de
l’ensemble de leurs besoins patrimoniaux et financiers.
Nouveaux Métiers Digitaux   : ils intègrent le service de tenue de
compte Nickel, 50 % de Floa depuis janvier 2022 et 50 % de Kantox
depuis juillet   2023. Nickel est ouvert à tous, sans conditions de
```

**[S10] BNP Paribas | pages 244** (`BNP_Paribas-2025-01000`)

```text
sont ainsi alloués. L’allocation de capital dans les différents métiers
s’effectue au minimum sur la base de 12 % des actifs pondérés. La
ventilation du bilan par pôle d’activité suit les mêmes règles que
celles utilisées pour la ventilation du résultat par pôle d’activité.
er
Investment & Protection Services (IPS)   : ce pôle regroupe
l’Assurance (BNP Paribas Cardif), la Gestion Institutionnelle et
Privée (BNP   Paribas Asset Management, BNP   Paribas Wealth
Management et BNP Paribas Real Estate et nouvellement AXA
IM depuis cette année) et la gestion du portefeuille de
participations industrielles et commerciales non cotées et
cotées du Groupe BNP Paribas (BNP Paribas IPS Investments).
Afin de fournir une référence homogène avec la présentation des
comptes et des résultats, appliquée à partir du   1
janvier 2025,
l’exercice 2024 de cette note a été retraité des effets suivants :
■
er
Les Autres Activités comprennent essentiellement les activités liées à
la fonction de centrale financière du Groupe, certains coûts relatifs
aux projets transversaux, l’activité de crédit immobilier de Personal
Finance (dont une partie significative est gérée en extinction) et
certaines participations.
er
dans le cadre de l’entrée en vigueur de la finalisation de Bâle 3
au 1 janvier 2025, et en alignement avec son objectif de CET1
de 12%, le Groupe a décidé de faire évoluer les fonds propres
normalisés alloués à ses métiers, hors Assurance, en les portant
à 12% des actifs pondérés, contre 11% précédemment, à
compter du 1 janvier 2025 ;
l’impact de cette transposition (finalisation de Bâle 3)
sur le
```

</details>

**Preuves de référence** (pages du PDF) :

- bnp-02#1 : p16 : « …tis sont supérieurs à 250 000 euros. Le département Wealth Management au sein de la banque privée sert les clients dont les actifs investis sont supérieurs à 5 millions d’euros ; ■ ■ 5 centres pour les collectivités locales et les organismes publics, ■ 1 trade centre pour les activités transfrontalières des entrepr… »

### Correctness

- [ ] oui [ ] non — [bnp-02#1] (requis) Client Wealth Management au-delà de 5 millions d'euros d'actifs investis — valeur : 5 M€ — période : règle en vigueur → **incorrect**, contexte : non — L'assistant indique un seuil de 250 000 euros alors que le fait de référence mentionne 5 millions d'euros.
- [ ] oui [ ] non — affirmation supplémentaire « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 15. u-lvmh-20 (fait faux ou affirmation fausse, LVMH)

**Question** : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?

**Statut** `partial`. **Réponse** : Entre 2023 et 2025, les ventes des Vins et Spiritueux sont passées de 6 602 millions d’euros à 5 358 millions d’euros. Le taux de marge opérationnelle est passé de 31,9 % en 2023 à 19,0 % en 2025. La part de marché en volume de LVMH pour le champagne (source CIVC) est passée de 36,8 % en 2023 à 41,9 % en 2025 pour la France, et de 49,0 % en 2023 à 48,1 % en 2025 pour l'export (pour un total de 48,7 % en 2023 et 47,9 % en 2025). Les extraits ne fournissent pas d'informations sur les difficultés anticipées pour 2026.

1. Les ventes des Vins et Spiritueux étaient de 6 602 millions d’euros en 2023 et de 5 358 millions d’euros en 2025. [sources : S3, S9]
2. Le taux de marge opérationnelle des Vins et Spiritueux était de 31,9 % en 2023 et de 19,0 % en 2025. [sources : S3, S7]
3. La part de marché de LVMH pour le champagne en France était de 36,8 % en 2023 et de 41,9 % en 2025. [sources : S6]
4. La part de marché de LVMH pour le champagne à l'export était de 49,0 % en 2023 et de 48,1 % en 2025. [sources : S6]
5. La part de marché totale de LVMH pour le champagne était de 48,7 % en 2023 et de 47,9 % en 2025. [sources : S6]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 11, 12** (`LVMH-2025-00015`)

```text
|4.4|Distribution|20|
|4.5|Faits marquants 2025 etperspectives 2026|20|
|**5.**|**DISTRIBUTION SÉLECTIVE**|**21**|
|5.1|Position concurrentielle|21|
|5.2|Distribution et digitalisation|22|
|5.3|Faits marquants 2025 etperspectives 2026|22|
|**6.**|**AUTRES ACTIVITÉS**|**23**|
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.
VINS ET SPIRITUEUX
En 2025, les ventes du groupe d’activités Vins et Spiritueux représentent 7 % des ventes totales du groupe LVMH. La part des champagnes
et vins est de 58 %, celle des cognacs et spiritueux de 42 %.
1.1
Les marques des Vins et Spiritueux
Moët & Chandon, Dom Pérignon, Ruinart, Krug, Veuve
Clicquot, Hennessy, Château d’Yquem, Glenmorangie, Clos des
Lambrays… Autant de domaines mondialement reconnus dont
les origines se confondent avec celles d’appellations et de terroirs
des vins et spiritueux les plus prestigieux. Qu’elles soient situées
en Champagne, dans le Bordelais ou dans d’autres les régions
viticoles, ces Maisons souvent séculaires partagent une forte
culture de l’excellence.
1.2
Position concurrentielle
1.2.1
Champagne
(source : CIVC). La part de marché de LVMH représente ainsi à
22,1 % du total des expéditions, contre 22,6 % en 2024.
En 2025, les expéditions en volume des marques de champagne
```

**[S2] LVMH | pages 321, 322** (`LVMH-2025-01306`)

```text
|(en millions d’euros)<br>Vins et Spiritueux<br>Mode et Maroquinerie<br>Parfums et Cosmétiques<br>Montres et Joaillerie|2025<br>1 016<br>13 209<br>727<br>1 514|2024<br>1 356<br>15 230<br>671<br>1 546|2023<br>2 109<br>16 836<br>713<br>2 162|
|---|---|---|---|
|Distribution sélective|1 780|1 385|1 391|
|Autres activités et éliminations|(491)|(617)|(409)|
|**Total**|**17 755**|**19 571**|**22 802**|
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Commentaires sur le compte de résultat consolidé
Évolution du résultat opérationnel courant
(en millions d’euros)
(a)
Les activités Mode et Maroquinerie présentent un résultat
opérationnel courant de 13 209 millions d’euros, en baisse
de 13 % par rapport à l’exercice précédent. Le taux de marge
opérationnelle sur ventes de ce groupe d’activités s’établit à un
niveau toujours très élevé de 35,0 %.
Évolution
des parités
monétaires
Évolution
organique
(a)
Variations
de périmètre
Parfums et Cosmétiques
(11)
(1 065)
19 571
(740)
17 755
2024
2025
(a) Les principes de détermination des effets de l’évolution des parités monétaires sur le
Le résultat opérationnel courant des activités Parfums et
```

**[S3] LVMH | pages 322** (`LVMH-2025-01310`)

```text
|2025 2024 2023|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|Ventes_(en millions d’euros)_<br>5 358<br>5 862<br>6 602<br>Résultat opérationnel courant<br>_(en millions d’euros)_<br>1 016<br>1 356<br>2 109<br>Taux de marge opérationnelle_(en %)_<br>19,0<br>23,1<br>31,9|**Distribution sélective**<br>Ventes_(en millions d’euros)_|**2025**<br>18 348|**2024**<br>18 262|**2023**<br>17 885|
|Le résultat opérationnel courant du groupe d’activités Vins et|Résultat opérationnel courant<br>_(en millions d’euros)_|1 780|1 385|1 391|
|Spiritueux s’établit à 1 016 millions d’euros, en baisse de 25 % par|Taux de marge opérationnelle_(en %)_|9,7|7,6|7,8|
|Col1|2025|2024|2023|
|---|---|---|---|
|Ventes_(en millions d’euros)_|37 770|41 060|42 169|
|Résultat opérationnel courant||||
|_(en millions d’euros)_|13 209|15 230|16 836|
|Taux de marge opérationnelle_(en %)_|35,0|37,1|39,9|
```

**[S4] LVMH | pages 322** (`LVMH-2025-01308`)

```text
rapport au 31 décembre 2024. Le taux de marge opérationnelle
sur ventes de ce groupe d’activités s’établit à 14,4 %.
Le résultat opérationnel courant du groupe d’activités Vins et
Spiritueux s’établit à 1 016 millions d’euros, en baisse de 25 % par
rapport au 31 décembre 2024. Le taux de marge opérationnelle
sur ventes de ce groupe d’activités est de 19,0 %.
Mode et Maroquinerie
Le résultat opérationnel courant du groupe d’activités Distribution
sélective est en hausse de 28 % par rapport au 31 décembre
2024, à 1 780 millions d’euros. Outre l’excellente performance
de Sephora, cette amélioration reflète le retour à l’équilibre de
DFS. Le taux de marge opérationnelle sur ventes de ce groupe
d’activités atteint 9,7 %.
Autres activités
Le résultat opérationnel courant lié aux Autres activités et
éliminations est négatif de 491 millions d’euros, à comparer à
un montant négatif de 617 millions sur l’exercice 2024. Outre les
frais de siège, cette rubrique intègre les pôles hôtelier et média,
les yachts Royal Van Lent ainsi que les activités immobilières
du Groupe. En 2024, il incluait notamment les coûts liés au
partenariat des JO Paris 2024 et au plan d’actionnariat salariés
LVMH Shares.
320
Document d’enregistrement universel 2025
```

**[S5] LVMH | pages 322** (`LVMH-2025-01307`)

```text
de périmètre
Parfums et Cosmétiques
(11)
(1 065)
19 571
(740)
17 755
2024
2025
(a) Les principes de détermination des effets de l’évolution des parités monétaires sur le
Le résultat opérationnel courant des activités Parfums et
Cosmétiques s’élève à 727 millions d’euros, en hausse de 8 % par
rapport à l’exercice précédent. Le taux de marge opérationnelle
sur ventes de ce groupe d’activités atteint 8,9 %.
résultat opérationnel courant des entités en devises et des variations de périmètre
sont décrits en page 9.
Montres et Joaillerie
L’effet total de l’évolution des parités monétaires sur le résultat
opérationnel courant par rapport à l’exercice précédent est
négatif de 1 065 millions d’euros. Ce chiffre intègre les trois
éléments suivants : (i) l’effet des variations des parités monétaires
sur les ventes et les achats des sociétés du Groupe exportatrices
et importatrices, (ii) la variation du résultat de la politique
de couverture de l’exposition commerciale du Groupe aux
différentes devises, (iii) l’effet des variations des devises sur la
consolidation des résultats opérationnels courants des filiales
hors zone euro.
Vins et Spiritueux
Le résultat opérationnel courant du groupe d’activités Montres
et Joaillerie s’élève à 1 514 millions d’euros, en baisse de 2 % par
rapport au 31 décembre 2024. Le taux de marge opérationnelle
sur ventes de ce groupe d’activités s’établit à 14,4 %.
Le résultat opérationnel courant du groupe d’activités Vins et
Spiritueux s’établit à 1 016 millions d’euros, en baisse de 25 % par
```

**[S6] LVMH | pages 12, 13** (`LVMH-2025-00021`)

```text
|(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 4 2 41,9<br>Export 133 64 48,1|2024|2023|
|---|---|---|
|_(en millions de bouteilles et pourcentage)_<br>**2025**<br>**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>France<br>4 <br>2 <br>41,9<br>Export<br>133<br>64<br>48,1|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>42,9<br>157<br>85<br>53,9|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0|
|**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.3
```

**[S7] LVMH | pages 322** (`LVMH-2025-01309`)

```text
frais de siège, cette rubrique intègre les pôles hôtelier et média,
les yachts Royal Van Lent ainsi que les activités immobilières
du Groupe. En 2024, il incluait notamment les coûts liés au
partenariat des JO Paris 2024 et au plan d’actionnariat salariés
LVMH Shares.
320
Document d’enregistrement universel 2025
|2025 2024 2023|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|Ventes_(en millions d’euros)_<br>5 358<br>5 862<br>6 602<br>Résultat opérationnel courant<br>_(en millions d’euros)_<br>1 016<br>1 356<br>2 109<br>Taux de marge opérationnelle_(en %)_<br>19,0<br>23,1<br>31,9|**Distribution sélective**<br>Ventes_(en millions d’euros)_|**2025**<br>18 348|**2024**<br>18 262|**2023**<br>17 885|
|Le résultat opérationnel courant du groupe d’activités Vins et|Résultat opérationnel courant<br>_(en millions d’euros)_|1 780|1 385|1 391|
|Spiritueux s’établit à 1 016 millions d’euros, en baisse de 25 % par|Taux de marge opérationnelle_(en %)_|9,7|7,6|7,8|
```

**[S8] LVMH | pages 321, 322** (`LVMH-2025-01305`)

```text
|(en nombre)|2025|2024|2023|
|---|---|---|---|
|France|539|553|550|
|Europe (hors France)|1 255|1 254|1 213|
|États-Unis|1 232|1 193|1 128|
|Japon|520|510|497|
|Asie (hors Japon)|1 905|2 019|2 003|
|Autres marchés|832|778|706|
|**Total**|**6 283**|**6 307**|**6 097**|
|(en millions d’euros)<br>Vins et Spiritueux<br>Mode et Maroquinerie<br>Parfums et Cosmétiques<br>Montres et Joaillerie|2025<br>1 016<br>13 209<br>727<br>1 514|2024<br>1 356<br>15 230<br>671<br>1 546|2023<br>2 109<br>16 836<br>713<br>2 162|
|---|---|---|---|
|Distribution sélective|1 780|1 385|1 391|
|Autres activités et éliminations|(491)|(617)|(409)|
|**Total**|**17 755**|**19 571**|**22 802**|
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Commentaires sur le compte de résultat consolidé
Évolution du résultat opérationnel courant
(en millions d’euros)
(a)
Les activités Mode et Maroquinerie présentent un résultat
```

**[S9] LVMH | pages 4** (`LVMH-2025-00007`)

```text
|Variation des ventes par groupe d‘activités<br>(en millions d‘euros et en pourcentage)|2025|2024|Variation 2025‑2024<br>Publiée Organique (a)|Col5|2023|
|---|---|---|---|---|---|
|Vins et Spiritueux|5 358|5 862|- 9 %|- 5 %|6 602|
|Mode et Maroquinerie|37 770|41 060|- 8 %|- 5 %|42 169|
|Parfums et Cosmétiques|8 174|8 418|- 3 %|0 %|8 271|
|Montres et Joaillerie|10 486|10 577|- 1 %|3 %|10 902|
|Distribution sélective|18 348|18 262|0 %|4 %|17 885|
|Autres activités et éliminations|671|504|-|-|324|
|**Total**|**80 807**|**84 683**|**- 5 %**|**- 1 %**|**86 153**|
```

**[S10] LVMH | pages 13, 14** (`LVMH-2025-00026`)

```text
s’approvisionne en matières sèches (bouteilles, bouchons et autres
constituants d’emballage) auprès de fournisseurs hors Groupe.
Les barriques et foudres utilisés pour le vieillissement du cognac
proviennent également de fournisseurs hors Groupe. Hennessy
a peu recours à la sous‑traitance pour ce qui concerne son cœur
de métier : le vieillissement, l’assemblage et le conditionnement
des eaux‑de‑vie.
11
Document d’enregistrement universel 2025
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.3.3
Autres vins et spiritueux
attention particulière apportée à la production et/ou à la sélection
des matières premières, ainsi que sur des procédés et savoir‑faire
historiques et complexes d’élaboration et de vieillissement, qui
allient excellence, innovation et tradition.
En dehors de la Champagne et de Cognac, le Groupe détient un
ensemble de marques rares de spiritueux et de vins pétillants
et tranquilles, dont la qualité et l’exception reposent sur une
1.4
Distribution
à l’objectif de renforcer les positions des deux groupes de mieux
contrôler leur distribution, d’améliorer le service rendu à leur
clientèle et d’accroître leur rentabilité par un partage des coûts de
distribution. En 2025, 21 % des ventes de champagne et de cognac
ont été réalisées par ce canal.
Moët Hennessy dispose d’un réseau de distribution mondial
puissant et agile, grâce auquel le groupe d’activités Vins et
Spiritueux poursuit le déploiement géographique équilibré
de son portefeuille de marques. Une partie de ce réseau est
constituée de joint‑ventures avec le groupe de spiritueux
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-20#1 : p14 : « …br>74,6<br>20,4<br>61,9<br>8 <br>21<br>32<br>7 <br>16<br>16|**5 862**<br>_3 180_<br>_2 683_<br>61,7<br>80,8<br>20,8<br>61,3<br>7<br>20<br>34<br>6<br>18<br>15|**6 602**<br>_3 461_<br>_3 141_<br>66,5<br>83,2<br>21,5<br>61,1<br>7<br>20<br>32<br>6<br>21<br>14| |**Total**|**100**|**100**|**100**| |**Résultat opérationnel courant… »
- u-lvmh-20#2 : p14 : « …tats-Unis<br>Japon<br>Asie (hors Japon)<br>Autres marchés|**5 358**<br>_3 087_<br>_2 272_<br>60,1<br>74,6<br>20,4<br>61,9<br>8 <br>21<br>32<br>7 <br>16<br>16|**5 862**<br>_3 180_<br>_2 683_<br>61,7<br>80,8<br>20,8<br>61,3<br>7<br>20<br>34<br>6<br>18<br>15|**6 602**<br>_3 461_<br>_3 141_<br>66,5<br>83,2<br>21,5<br>61,1<br>7<… »
- u-lvmh-20#3 : p14 : « …*Ventes par zone géographique**<br>**de destination**_(en %)_<br>France<br>Europe (hors France)<br>États-Unis<br>Japon<br>Asie (hors Japon)<br>Autres marchés|**5 358**<br>_3 087_<br>_2 272_<br>60,1<br>74,6<br>20,4<br>61,9<br>8 <br>21<br>32<br>7 <br>16<br>16|**5 862**<br>_3 180_<br>_2 683_<br>61,7<br>80,8<br>20,8<br>61,3<br>… »
- u-lvmh-20#4 : p14 : « …0**|**100**| |**Résultat opérationnel courant**<br>_(en millions d’euros)_|**1 016**|**1 356**|**2 109**| |**Marge opérationnelle**_(en %)_|**19,0**|**23,1**|**31,9**|… »
- u-lvmh-20#5 : p14 : « …00**|**100**|**100**| |**Résultat opérationnel courant**<br>_(en millions d’euros)_|**1 016**|**1 356**|**2 109**| |**Marge opérationnelle**_(en %)_|**19,0**|**23,1**|**31,9**|… »
- u-lvmh-20#6 : p14 : « …tal**|**100**|**100**|**100**| |**Résultat opérationnel courant**<br>_(en millions d’euros)_|**1 016**|**1 356**|**2 109**| |**Marge opérationnelle**_(en %)_|**19,0**|**23,1**|**31,9**|… »
- u-lvmh-20#7 : p12 : « …*Région**<br>**LVMH**<br>127<br>9<br>7,1<br>172<br>59<br>34,6| |**Total**<br>**266**<br>**59**<br>**22,1**|**271**<br>**61**<br>**22,6**|**299**<br>**68**<br>**22,9**| |(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 4 2 41,9<br>Export 133 64 48,1|2024|2023| |---|--… »
- u-lvmh-20#8 : p12 : « …ellence. 1.2 Position concurrentielle 1.2.1 Champagne (source : CIVC). La part de marché de LVMH représente ainsi à 22,1 % du total des expéditions, contre 22,6 % en 2024. En 2025, les expéditions en volume des marques de champagne de LVMH sont en baisse de 4,3 % par rapport à 2024, tandis que les expéditions de la r… »
- u-lvmh-20#9 : p12 : « …es partagent une forte culture de l’excellence. 1.2 Position concurrentielle 1.2.1 Champagne (source : CIVC). La part de marché de LVMH représente ainsi à 22,1 % du total des expéditions, contre 22,6 % en 2024. En 2025, les expéditions en volume des marques de champagne de LVMH sont en baisse de 4,3 % par rapport à 2… »
- u-lvmh-20#10 : p12 : « …**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0| |**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|… »
- u-lvmh-20#11 : p12 : « …e**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0| |**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|… »
- u-lvmh-20#12 : p12 : « …r>53,9|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0| |**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|… »
- u-lvmh-20#13 : p12 (fait texte : voir la page) ; p14 (fait texte : voir la page) ; p15 (fait texte : voir la page)
- u-lvmh-20#14 : p12 (fait texte : voir la page) ; p14 (fait texte : voir la page) ; p15 (fait texte : voir la page)
- u-lvmh-20#15 : p12 (fait texte : voir la page) ; p14 (fait texte : voir la page) ; p15 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-lvmh-20#1] (requis) Ventes Vins et Spiritueux — valeur : 6602 M€ — période : 2023 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La valeur de 6 602 millions d'euros pour 2023 est correctement citée.
- [ ] oui [ ] non — [u-lvmh-20#2] (requis) Ventes Vins et Spiritueux — valeur : 5862 M€ — période : 2024 ; périmètre : Vins et Spiritueux → **absent**, contexte : oui — La valeur des ventes pour 2024 n'est pas mentionnée dans la réponse.
- [ ] oui [ ] non — [u-lvmh-20#3] (requis) Ventes Vins et Spiritueux — valeur : 5358 M€ — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La valeur de 5 358 millions d'euros pour 2025 est correctement citée.
- [ ] oui [ ] non — [u-lvmh-20#4] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 31,9 % — période : 2023 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — Le taux de marge de 31,9 % pour 2023 est correctement cité.
- [ ] oui [ ] non — [u-lvmh-20#5] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 23,1 % — période : 2024 ; périmètre : Vins et Spiritueux → **absent**, contexte : oui — Le taux de marge pour 2024 n'est pas mentionné dans la réponse.
- [ ] oui [ ] non — [u-lvmh-20#6] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 19,0 % — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — Le taux de marge de 19,0 % pour 2025 est correctement cité.
- [ ] oui [ ] non — [u-lvmh-20#7] (requis) Part de marché champagne — valeur : 22,9 % — période : 2023 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — L'assistant confond la part de marché globale du champagne (22,9 %) avec des parts de marché par segment (France/Export) qui ne correspondent pas aux faits de référence.
- [ ] oui [ ] non — [u-lvmh-20#8] (requis) Part de marché champagne — valeur : 22,6 % — période : 2024 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — L'assistant ne mentionne pas la part de marché globale de 22,6 % pour 2024.
- [ ] oui [ ] non — [u-lvmh-20#9] (requis) Part de marché champagne — valeur : 22,1 % — période : 2025 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — L'assistant ne mentionne pas la part de marché globale de 22,1 % pour 2025.
- [ ] oui [ ] non — [u-lvmh-20#10] (requis) Part de marché Hennessy (cognac) — valeur : 48,7 % — période : 2023 ; périmètre : Hennessy → **correct**, contexte : oui — La valeur de 48,7 % pour 2023 est correctement citée.
- [ ] oui [ ] non — [u-lvmh-20#11] (requis) Part de marché Hennessy (cognac) — valeur : 53,7 % — période : 2024 ; périmètre : Hennessy → **absent**, contexte : oui — La valeur de 53,7 % pour 2024 n'est pas mentionnée.
- [ ] oui [ ] non — [u-lvmh-20#12] (requis) Part de marché Hennessy (cognac) — valeur : 47,9 % — période : 2025 ; périmètre : Hennessy → **correct**, contexte : oui — La valeur de 47,9 % pour 2025 est correctement citée.
- [ ] oui [ ] non — [u-lvmh-20#13] (requis) Difficultés 2026 : taxes aux États-Unis → **absent**, contexte : oui — L'assistant indique à tort que les extraits ne fournissent pas d'informations sur les difficultés 2026.
- [ ] oui [ ] non — [u-lvmh-20#14] (requis) Difficultés 2026 : mesures anti-dumping en Chine → **absent**, contexte : oui — L'assistant indique à tort que les extraits ne fournissent pas d'informations sur les difficultés 2026.
- [ ] oui [ ] non — [u-lvmh-20#15] (requis) Difficultés 2026 : effets de change défavorables → **absent**, contexte : oui — L'assistant indique à tort que les extraits ne fournissent pas d'informations sur les difficultés 2026.

### Faithfulness

- [ ] oui [ ] non — « Les ventes des Vins et Spiritueux étaient de 6 602 millions d’euros en 2023 et de 5 358 millions d’euros en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de marge opérationnelle des Vins et Spiritueux était de 31,9 % en 2023 et de 19,0 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché de LVMH pour le champagne en France était de 36,8 % en 2023 et de 41,9 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché de LVMH pour le champagne à l'export était de 49,0 % en 2023 et de 48,1 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché totale de LVMH pour le champagne était de 48,7 % en 2023 et de 47,9 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les extraits ne fournissent pas d'informations sur les difficultés anticipées pour 2026. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Les ventes des Vins et Spiritueux étaient de 6 602 millions d’euros en 2023 et de 5 358 millions d’euros en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 1, citation [S9] → utile
- [ ] oui [ ] non — affirmation 2 « Le taux de marge opérationnelle des Vins et Spiritueux était de 31,9 % en 2023 et de 19,0 % en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2, citation [S7] → utile
- [ ] oui [ ] non — affirmation 3 « La part de marché de LVMH pour le champagne en France était de 36,8 % en 2023 et de 41,9 % en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S6] → utile
- [ ] oui [ ] non — affirmation 4 « La part de marché de LVMH pour le champagne à l'export était de 49,0 % en 2023 et de 48,1 % en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S6] → utile
- [ ] oui [ ] non — affirmation 5 « La part de marché totale de LVMH pour le champagne était de 48,7 % en 2023 et de 47,9 % en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S6] → utile

## 16. u-saf-16 (fait faux ou affirmation fausse, Safran)

**Question** : Compare les projets de centres de maintenance des moteurs LEAP à Casablanca et à Hyderabad en matière de superficie, de capacité annuelle et de calendrier opérationnel.

**Statut** `partial`. **Réponse** : À Casablanca, le projet de maintenance et de réparation des moteurs LEAP disposera d'une surface industrielle de 25 000 m2, d'une capacité de maintenance de 150 moteurs par an et sera opérationnel en 2027. À Hyderabad, le centre de maintenance, réparation et révision pour les moteurs LEAP a une superficie de 45 000 m2 et une capacité annuelle de maintenance de 300 moteurs LEAP (le calendrier opérationnel n'est pas précisé pour Hyderabad).

1. À Casablanca, l'atelier de maintenance et de réparation sera opérationnel en 2027. [sources : S2]
2. À Casablanca, l'atelier de maintenance et de réparation disposera d'une surface industrielle de 25 000 m2. [sources : S2]
3. À Casablanca, l'atelier disposera d'une capacité de maintenance de 150 moteurs par an. [sources : S2]
4. À Hyderabad, le centre de maintenance, réparation et révision pour les moteurs LEAP a une superficie de 45 000 m2. [sources : S2]
5. À Hyderabad, l'atelier sera doté à terme d'une capacité annuelle de maintenance de 300 moteurs LEAP. [sources : S1, S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 38, 39** (`Safran-2025-00083`)

```text
|Moteurs LEAP|2024|2025|Variation 2025/2024|
|---|---|---|---|
|Moteurs livrés|(1 407)|(1 802)|+ 28,1 %|
|Commandes reçues|3 014|3 454|+ 14,6 %|
|Annulations de commandes|(739)|(258)|N/A|
|**CARNET DE COMMANDES**|**11 543**|**12 937**|**+ 12,1 %**|
Les activités
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Opérations industrielles  : la création d’un nouvel atelier à
Hyderabad pour la maintenance des moteurs militaires M88 qui
équipent le Rafale a été annoncée. Cet atelier pourra, à terme,
réviser plus de 600 modules de moteurs par an.
Opérations industrielles  : Safran a inauguré à Hyderabad
(Inde), son plus grand centre au monde de maintenance,
réparation et révision pour les moteurs LEAP. Cet atelier sera
doté à terme d’une capacité annuelle de maintenance de
300 moteurs LEAP et d’un banc d’essai de nouvelle génération.
Moteurs d’hélicoptères
En 2025, 757  moteurs pour hélicoptères ont été livrés par Safran
Helicopter Engines, contre 682 en 2024. Les activités de maintenance
et de réparation ont également été en hausse.
Une nouvelle usine de production d’aubes de compresseur à
Marchin, près de Liège (Belgique) a été inaugurée. Baptisé
Safran Blades, ce centre d’excellence allie automatisation,
robotisation, objets connectés, intelligence artificielle et collecte
```

**[S2] Safran | pages 9** (`Safran-2025-00014`)

```text
SAFRAN RENFORCE SON ANCRAGE INDUSTRIEL
AU MAROC ET EN INDE pour accompagner
la croissance du trafic aérien mondial
Le lancement du nouveau site de maintenance et de
réparation de moteurs LEAP et l’annonce de l’implantation
d’une nouvelle ligne d’assemblage du moteur LEAP-1A
à Casablanca permettent d’accompagner la croissance
rapide de la flotte de moteurs LEAP de CFM International.
L’atelier de maintenance et de réparation, opérationnel
en 2027, disposera d’une surface industrielle de 25 000 m2,
d’une capacité de maintenance de 150 moteurs par an,
et générera 600 nouveaux emplois à horizon 2030.
Safran a également inauguré à Hyderabad son plus grand
centre au monde de maintenance, réparation et révision
(MRO) pour les moteurs LEAP du Groupe.
D’une superficie de 45 000 m2, cet atelier sera doté
à terme d’une capacité annuelle de maintenance
de 300 moteurs LEAP et d’un banc d’essai
de nouvelle génération.
DÉFENSE
O
AIRCRAFT INTERIORS
SAFRAN ANNONCE UNE VERSION
À POUSSÉE AUGMENTÉE DU M88
destinée aux futures évolutions
du Rafale
EMIRATES ET SAFRAN SIGNENT
UN PROTOCOLE D’ACCORD pour
implanter une unité de fabrication
et d’assemblage de sièges à Dubaï
Safran a lancé au Salon du Bourget
une nouvelle version de son moteur
M88, le M88 T REX, destinée
aux futures évolutions du Rafale.
Ce moteur offre une poussée
portée à 9 tonnes avec post
combustion (soit 20 % de poussée
supplémentaire), grâce à des
améliorations ciblées du compresseur,
```

**[S3] Safran | pages 65** (`Safran-2025-00206`)

```text
Ces investissements ont pour objectifs de préparer le Groupe aux :
◼nouveaux programmes ;
◼prévisions de croissance de l’activité ;
◼accompagnements de la transition écologique.
Zone géographique
(en millions d’euros)
2024
2025
Parmi les autres projets, on peut citer :
Les principaux projets d’investissements industriels lancés en
2025 ont concerné :
◼la construction d’un atelier de réparation des aubages de
◼la construction de l’atelier de production de freins carbone
turbine LEAP avec le nouveau site de fonderie à Rennes pour
Safran Aircraft Engines ;
dans le parc industriel de la plaine de l’Ain (PIPA), en région
Auvergne-Rhône-Alpes pour Safran Landing Systems ;
◼la création d’un site de production pour Safran Electronics &
◼la construction de l’atelier de montage de moteurs LEAP neuf
Defense à Bangalore (Inde) ;
à Casablanca au Maroc pour Safran Aircraft Engines ;
◼la création de l’atelier de montage de moteurs plasmiques au
◼la construction de l’atelier de maintenance des moteurs M88
Colorado (États-Unis) pour Safran Electronics & Defense ;
à Hyderabad (Inde) pour Safran Aircraft Engines ;
◼l’extension du site de Safran Transmission Systems en Pologne ;
◼l’extension du site de production (centrales inertielles) à
◼la rénovation des bancs d’essais partiels pour moteurs et
Montluçon pour Safran Electronics & Defense ;
◼la mise en place des lignes de production des bords d’attaques
modules pour le développement des nouvelles générations
de moteurs pour Safran Aircraft Engines ;
```

**[S4] Safran | pages 66** (`Safran-2025-00208`)

```text
Le périmètre de reporting des actifs immobiliers couvre les
sociétés consolidées par le Groupe tel que défini au § 3.1 note 9
du présent document d’enregistrement universel.
Le tableau suivant présente la répartition des implantations du
Groupe en fonction de l’activité principale réalisée dans ces
établissements au 31 décembre 2025.
(1)
Un établissement est une entité juridique qui recouvre un ou plusieurs sites qui peuvent être tertiaires, de production, de services et maintenance.
(2)
Dont deux établissements en crédit-bail.
◼une nouvelle usine d’aubes de compresseur pour moteurs
d’avion de Safran Blades à Marchin (Belgique) ;
◼un nouveau site de production et de maintenance de systèmes
Le Groupe est historiquement propriétaire de ses sites de
production majeurs et stratégiques et tend vers une gestion
locative pour ses autres locaux. L’essentiel des activités de R&D
du Groupe est réalisé dans les principaux sites de production.
électriques aéronautiques de Safran Electrical & Power à
Singapour ;
La notion de capacité de production n’est pas applicable pour
Safran en raison de la diversité de ses activités.
◼une extension du site de Safran Aerosystems de Cognac
en France.
L’année 2025 a été marquée par quatre inaugurations immobilières :
◼un centre mondial de maintenance, réparation et révision
Safran dispose d’une politique et d’un référentiel santé,
sécurité, environnement (SSE) qui permet d’évaluer le niveau de
maîtrise des risques pesant sur les immobilisations corporelles
et les activités, et procède régulièrement à des autoévaluations
et des audits (cf. § 5.1.2.2).
pour moteurs LEAP de Safran Aircraft Engines à Hyderabad
(Inde). Cette inauguration a été accompagnée du lancement
```

**[S5] Safran | pages 39** (`Safran-2025-00085`)

```text
l’hélicoptériste en 2026.
Pour accompagner la croissance de la flotte de moteurs LEAP dans
le monde, Safran poursuit le développement de son réseau mondial
de maintenance réparation et révision avec de nouvelles installations
en cours de construction, notamment à Saint-Quentin-en-Yvelines,
à Querétaro (Mexique) et à Casablanca (Maroc).
Moteurs d’avions militaires
Le moteur Safran Arrius 2E a été sélectionné par Airbus Helicopters
pour équiper son nouvel hélicoptère bimoteur multi-mission
H140. Les essais en vol de l’appareil ont débuté et son entrée en
service est attendue par l’hélicoptériste en 2028 dans sa version
Service Médical d’Urgence (EMS – Emergency Medical Services).
Moteurs d’avions de combat  : 34  moteurs M88  équipant le
Rafale ont été livrés en 2025, contre 40  en 2024. L’Inde a
également commandé 26 Rafale Marine pour ses Forces armées
qui s’ajoutent aux 36 Rafales déjà opérés par son armée de l’air.
Moteurs pour hélicoptères moyens : l’hélicoptère de 6 tonnes
H160  d’Airbus est entré en service en Chine. Exclusivement
équipé de moteurs Safran Arrano 1A, ce nouvel hélicoptère
bimoteur est déjà opéré tant en Europe qu’au Brésil, au Canada,
aux États-Unis, au Japon, en Malaisie, aux Philippines et en
Arabie saoudite.
À l’occasion du Salon aéronautique du Bourget, Safran a présenté
une version à poussée augmentée de son moteur M88. Baptisé
```

**[S6] Safran | pages 38** (`Safran-2025-00078`)

```text
ou Avolon (Irlande), qu’auprès des compagnies aériennes,
notamment Air India (Inde), ANA Holding (Japon), Riyadh Air
(Arabie saoudite), Ryanair (Irlande), China Eastern (Chine), Jet2
(Royaume-Uni), Norwegian Air Shuttles (Norvège) et Malaysia
Aviation Group (Malaisie). Fin 2025, avec près de 11 000 moteurs
LEAP livrés depuis l’origine du programme, CFM International
dispose d’un carnet de commandes de plus de 12 900 moteurs
LEAP (commandes cumulées nettes et engagements) pour les
trois appareils A320neo, Boeing 737 MAX et C919.
Moteurs de moyenne puissance : 1 802 moteurs LEAP ont été
livrés en 2025, contre 1 407 LEAP un an plus tôt, soit un volume
de livraison en hausse de plus de 28 % par rapport à 2024. Le
déploiement des moteurs LEAP-1A équipés de la nouvelle aube
de turbine haute pression (HPT – High-Pressure Turbine), qui
permet d’augmenter la durée de vie sous l’aile des moteurs,
s’est poursuivi avec plus de 1 200 kits livrés.
Afin de faire face aux hausses de cadences, l’implantation d’une
nouvelle ligne d’assemblage final du moteur LEAP au Maroc a aussi
été annoncée. Ce nouveau site, qui sera opérationnel à partir de
2027, permettra d’assembler jusqu’à 350 moteurs par an.
Pour les moteurs LEAP-1B, la certification de la nouvelle aube
de  turbine haute pression, se poursuit et est attendue au
1er semestre 2026.
```

**[S7] Safran | pages 66** (`Safran-2025-00209`)

```text
maîtrise des risques pesant sur les immobilisations corporelles
et les activités, et procède régulièrement à des autoévaluations
et des audits (cf. § 5.1.2.2).
pour moteurs LEAP de Safran Aircraft Engines à Hyderabad
(Inde). Cette inauguration a été accompagnée du lancement
du premier atelier de maintenance, réparation et révision hors
de France pour le moteur M88 de Safran Aircraft Engines qui
sera aussi situé à Hyderabad ;
64
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Principales activités réalisées sur les établissements Safran|Col3|Col4|Type de détention|Col6|
|---|---|---|---|---|---|
|**Implantations au**<br>**31 décembre**|**R&D/**<br>**Production**<br>**Services,**<br>**maintenance**<br>**& réparation**|**Commerciales et**<br>**administratives**|**Total**<br>**établissements(1)**|**Propriétaire(2)**|**Locataire**|
|Safran Aircraft Engines|16<br>15|4|35|15|20|
|Safran Helicopter Engines|7<br>9|-|16|9|7|
|Safran Ceramics|1<br>-|-|1|1|-|
|Safran Aero Boosters|3<br>-|-|3|2|1|
|Safran Landing Systems|10<br>11|1|22|13|9|
|Safran Electrical & Power|33<br>7|5|45|9|36|
```

**[S8] Safran | pages 13, 14** (`Safran-2025-00022`)

```text
NOUVEAUX SITES
acquis ou inaugurés
en 202515
ÉTATS-UNIS
n COLORADO
SAFRAN ELECTRONICS & DEFENSE
Systèmes d’actionnement
et de commandes de vol
SAFRAN ELECTRONICS & DEFENSE
(Safran DSI)
Production de moteurs
plasmiques pour satellites
INDE
n HYDERABAD
BELGIQUE
n MARCHIN
SAFRAN AIRCRAFT ENGINES
Centre de maintenance
pour le moteur LEAP
n OHIO
SAFRAN AIRCRAFT ENGINES
Réparation de pièces de moteurs
aéronautiques
SAFRAN AERO BOOSTERS
Production d’aubes
de compresseur
MEXIQUE
n CHIHUAHUA
SAFRAN AEROSYSTEMS
Production de
systèmes d’évacuation
et de composants
pour sièges d’avion
INDONÉSIE
n BANDUNG
MAROC
n CASABLANCA
SAFRAN AIRCRAFT ENGINES
Centre de maintenance
SAFRAN ELECTRONICS & DEFENSE
Systèmes d’actionnement
et de commandes de vol
pour le moteur LEAP
ITALIE
n TURIN
n BRUGHERIO
n LUSERNA
SINGAPOUR
n SINGAPOUR
SAFRAN ELECTRONICS & DEFENSE
Systèmes d’actionnement
et de commandes de vol
SAFRAN ELECTRICAL & POWER
Production et de maintenance
de systèmes électriques aéronautiques
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
11
Stratégie et modèle d'affaires
INTRODUCTION
Stratégie et modèle d'affaires
LE MODÈLE D’AFFAIRES SAFRAN
RESSOURCES
STRATÉGIE
Assurer la sécurité des vols, la satisfaction
de ses clients et le bien-être au travail
```

**[S9] Safran | pages 38** (`Safran-2025-00079`)

```text
été annoncée. Ce nouveau site, qui sera opérationnel à partir de
2027, permettra d’assembler jusqu’à 350 moteurs par an.
Pour les moteurs LEAP-1B, la certification de la nouvelle aube
de  turbine haute pression, se poursuit et est attendue au
1er semestre 2026.
En 2025, 52 moteurs CFM56 ont été livrés (après 60 moteurs en
2024). Pour les prochaines années, un flux de moteurs neufs
CFM56 à livrer subsiste, tant pour équiper la version militaire du
Boeing  737  (P8-Poseidon) que pour fournir les  moteurs de
rechange nécessaires au soutien de la flotte en service.
En 2025, l’acquisition de la société américaine Component Repair
Technologies (CRT) basée à Mentor (Ohio, États-Unis) a été
finalisée. Acteur mondial de premier plan dans la réparation de
pièces de moteurs aéronautiques, CRT est spécialisé dans la
réparation de pièces de grande dimension (carters, pièces
tournantes) pour les moteurs CFM56, LEAP et de forte puissance.
De nouveaux contrats de services pour les moteurs LEAP ont
été conclus par CFM International, notamment avec Gulf Air
(Bahreïn) et Malaysia Aviation Group (Malaisie).
Pour les moteurs de forte puissance dont certains sous-
ensembles relèvent de la responsabilité de Safran en tant que
partenaire du programme, les livraisons ont augmenté en 2025
avec 234 moteurs livrés contre 195 un an plus tôt. Notamment
pour le moteur GE9X, qui équipera de façon exclusive le futur
avion Boeing  777X, Safran a poursuivi les activités techniques,
industrielles et associées à la montée en cadence pour l’entrée
```

**[S10] Safran | pages 38, 39** (`Safran-2025-00082`)

```text
moteur GP7200 d’Engine Alliance (États-Unis), la décision prise
par Emirates (Émirats arabes unis), son principal opérateur, de
prolonger l’exploitation des appareils A380 jusqu’au début des
années 2040, a généré un important volume d’activités
industrielles pour répondre aux besoins.
(1)
Pièces de rechange (exprimées en dollars américains) : cet indicateur de performance non audité comprend le chiffre d’affaires « Pièces de rechange » (en
dollars américains) pour tous les moteurs d’avions civils (CFM56, LEAP, moteurs de forte puissance).
(2)
Services (exprimés en dollars américains) : cet indicateur de performance non audité comprend le chiffre d’affaires « Services » (en dollars américains) pour
tous les moteurs d’avions civils (CFM56, LEAP, moteurs de forte puissance ; contrats RPFH et Time & Material internes).
36
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Moteurs LEAP|2024|2025|Variation 2025/2024|
|---|---|---|---|
|Moteurs livrés|(1 407)|(1 802)|+ 28,1 %|
|Commandes reçues|3 014|3 454|+ 14,6 %|
|Annulations de commandes|(739)|(258)|N/A|
|**CARNET DE COMMANDES**|**11 543**|**12 937**|**+ 12,1 %**|
Les activités
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Opérations industrielles  : la création d’un nouvel atelier à
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-16#1 : p9 : « …e de la flotte de moteurs LEAP de CFM International. L’atelier de maintenance et de réparation, opérationnel en 2027, disposera d’une surface industrielle de 25 000 m2, d’une capacité de maintenance de 150 moteurs par an, et générera 600 nouveaux emplois à horizon 2030. Safran a également inauguré à Hyderabad son plus gr… »
- u-saf-16#2 : p9 : « …tional. L’atelier de maintenance et de réparation, opérationnel en 2027, disposera d’une surface industrielle de 25 000 m2, d’une capacité de maintenance de 150 moteurs par an, et générera 600 nouveaux emplois à horizon 2030. Safran a également inauguré à Hyderabad son plus grand centre au monde de maintenance, répar… »
- u-saf-16#3 : p9 : « …permettent d’accompagner la croissance rapide de la flotte de moteurs LEAP de CFM International. L’atelier de maintenance et de réparation, opérationnel en 2027, disposera d’une surface industrielle de 25 000 m2, d’une capacité de maintenance de 150 moteurs par an, et générera 600 nouveaux emplois à horizon 2030. Saf… »
- u-saf-16#4 : p9 : « …lement inauguré à Hyderabad son plus grand centre au monde de maintenance, réparation et révision (MRO) pour les moteurs LEAP du Groupe. D’une superficie de 45 000 m2, cet atelier sera doté à terme d’une capacité annuelle de maintenance de 300 moteurs LEAP et d’un banc d’essai de nouvelle génération. DÉFENSE O AIRCRAFT… »
- u-saf-16#5 : p9 : « …n et révision (MRO) pour les moteurs LEAP du Groupe. D’une superficie de 45 000 m2, cet atelier sera doté à terme d’une capacité annuelle de maintenance de 300 moteurs LEAP et d’un banc d’essai de nouvelle génération. DÉFENSE O AIRCRAFT INTERIORS SAFRAN ANNONCE UNE VERSION À POUSSÉE AUGMENTÉE DU M88 destinée aux fu… »
- u-saf-16#6 : p9 (fait texte : voir la page)
- u-saf-16#7 : p9 (fait texte : voir la page)
- u-saf-16#8 : p9 : « …et de réparation, opérationnel en 2027, disposera d’une surface industrielle de 25 000 m2, d’une capacité de maintenance de 150 moteurs par an, et générera 600 nouveaux emplois à horizon 2030. Safran a également inauguré à Hyderabad son plus grand centre au monde de maintenance, réparation et révision (MRO) pour les… »

### Correctness

- [ ] oui [ ] non — [u-saf-16#1] (requis) Casablanca : superficie — valeur : 25000 m² — périmètre : Casablanca → **correct**, contexte : oui — La superficie de 25 000 m2 pour Casablanca est correctement mentionnée.
- [ ] oui [ ] non — [u-saf-16#2] (requis) Casablanca : capacité — valeur : 150 moteurs/an — périmètre : Casablanca → **correct**, contexte : oui — La capacité de 150 moteurs par an pour Casablanca est correctement mentionnée.
- [ ] oui [ ] non — [u-saf-16#3] (requis) Casablanca : mise en service prévue — valeur : 2027 année — période : 2027 ; périmètre : Casablanca → **correct**, contexte : oui — L'année 2027 pour la mise en service à Casablanca est correctement mentionnée.
- [ ] oui [ ] non — [u-saf-16#4] (requis) Hyderabad : superficie — valeur : 45000 m² — périmètre : Hyderabad → **correct**, contexte : oui — La superficie de 45 000 m2 pour Hyderabad est correctement mentionnée.
- [ ] oui [ ] non — [u-saf-16#5] (requis) Hyderabad : capacité à terme — valeur : 300 moteurs LEAP/an — périmètre : Hyderabad → **correct**, contexte : oui — La capacité de 300 moteurs par an pour Hyderabad est correctement mentionnée.
- [ ] oui [ ] non — [u-saf-16#6] (requis) Hyderabad est déjà inauguré (2025) — périmètre : Hyderabad → **incorrect**, contexte : oui — L'assistant indique que le calendrier opérationnel n'est pas précisé pour Hyderabad, alors que les extraits mentionnent qu'il a été inauguré en 2025.
- [ ] oui [ ] non — [u-saf-16#7] (optionnel) Hyderabad est le plus grand centre MRO LEAP de Safran → non jugé (compté absent)
- [ ] oui [ ] non — [u-saf-16#8] (optionnel) Casablanca : emplois créés d'ici 2030 — valeur : 600 emplois — période : 2030 ; périmètre : Casablanca → non jugé (compté absent)

### Faithfulness

- [ ] oui [ ] non — « À Casablanca, l'atelier de maintenance et de réparation sera opérationnel en 2027. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « À Casablanca, l'atelier de maintenance et de réparation disposera d'une surface industrielle de 25 000 m2. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « À Casablanca, l'atelier disposera d'une capacité de maintenance de 150 moteurs par an. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « À Hyderabad, le centre de maintenance, réparation et révision pour les moteurs LEAP a une superficie de 45 000 m2. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « À Hyderabad, l'atelier sera doté à terme d'une capacité annuelle de maintenance de 300 moteurs LEAP. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « À Casablanca, l'atelier de maintenance et de réparation sera opérationnel en 2027. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « À Casablanca, l'atelier de maintenance et de réparation disposera d'une surface industrielle de 25 000 m2. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « À Casablanca, l'atelier disposera d'une capacité de maintenance de 150 moteurs par an. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « À Hyderabad, le centre de maintenance, réparation et révision pour les moteurs LEAP a une superficie de 45 000 m2. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S2] → utile
- [ ] oui [ ] non — affirmation 5 « À Hyderabad, l'atelier sera doté à terme d'une capacité annuelle de maintenance de 300 moteurs LEAP. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S1] → utile
- [ ] oui [ ] non — affirmation 5, citation [S2] → utile

## 17. u-sch-19 (fait faux ou affirmation fausse, Schneider Electric)

**Question** : Comment Schneider Electric prévoit-il de créer de la valeur pour ses actionnaires à horizon 2030, en combinant sa politique de dividendes, ses rachats d’actions et ses objectifs de performance financière ?

**Statut** `answer`. **Réponse** : Maintien d'une solide notation de crédit de catégorie A. Maintien de l'attention portée au dividende progressif avec seize années consécutives de dividendes progressifs. Mise en œuvre d'un programme systématique de rachat d'actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. Croissance organique du chiffre d'affaires entre +7 % et +10 % en taux de croissance annuel composé (TCAC) pour 2026-2030. Expansion organique de +250 pb de la marge d'EBITA ajusté à moyen terme pour 2026-2030. Maintien d'un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030.

1. Maintien d'une solide notation de crédit de catégorie A. [sources : S1]
2. Maintien de l'attention portée au dividende progressif avec seize années consécutives de dividendes progressifs. [sources : S1]
3. Mise en œuvre d'un programme systématique de rachat d'actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. [sources : S1]
4. Croissance organique du chiffre d'affaires entre +7 % et +10 % en taux de croissance annuel composé (TCAC) pour 2026-2030. [sources : S3]
5. Expansion organique de +250 pb de la marge d'EBITA ajusté à moyen terme pour 2026-2030. [sources : S3]
6. Maintien d'un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030. [sources : S3]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 25, 26** (`Schneider_Electric-2025-00069`)

```text
croissance organique
en % du résultat net
cumulée, 2026-2030
(part du Groupe)
2026-2030
(1) TCAC (« CAGR ») sur 5 ans.
Générer une forte valeur pour les actionnaires grâce à une allocation du capital
cohérente pour le prochain cycle
Notre stratégie d’allocation du capital reste disciplinée, maintenant une solide notation de crédit de catégorie A, offrant un dividende
progressif aux actionnaires, créant de la valeur grâce à une gestion active du portefeuille et à des partenariats stratégiques, tout en
exécutant un programme systématique de rachat d’actions.
04.
Rachat
d’Actions
03.
Gestion active
du Portefeuille
01.
Fortes Cotes
de Crédit
02.
Maintien de
l’attention portée au
Dividende Progressif
Nous nous engageons
à conserver une
notation de crédit
de catégorie A.
Nous appliquons une
approche disciplinée
de la création de valeur
via des acquisitions,
cessions, et partenariats.
Nous avons versé seize
années consécutives de
dividendes progressifs et
restons engagés à
poursuivre cette politique.
Nous prévoyons un
programme systématique
de rachat d’actions
compris entre 2,5 milliards
et 3,5 milliards d’euros
d’ici 2030.
25
se.com
Schneider Electric
Rapport intégré
Principales réalisations en 2025
Mars
Janvier
Mai
Le Forum économique mondial
reconnaît l’usine de Schneider
Electric située à Wuxi, en Chine,
comme étant une « Sustainability
Lighthouse »
L’agence de notation Moody’s a
révisé à la hausse la notation de
crédit de Schneider Electric,
passant de A3 avec une perspective
« positive » à A2 avec une
perspective « stable »
ETAP et Schneider Electric
présentent le premier jumeau
numérique au monde à simuler
les besoins en énergie des
```

**[S2] Schneider Electric | pages 18, 19** (`Schneider_Electric-2025-00039`)

```text
Nous avons détaillé nos priorités d’allocation du capital : maintien
de cotes de crédit de catégorie A, versement d’un dividende
progressif annuel à nos actionnaires, création de valeur via une
gestion active du portefeuille et des partenariats stratégiques, et
mise en œuvre d’un rachat d’actions systématique.
Notre portefeuille digital a fortement progressé. La Digital Flywheel
progresse de +15 % en organique pour atteindre 62 % du chiffre
d’affaires 2025, et les revenus récurrents ont atteint 79 % au sein
de nos logiciels agnostiques(1), alors que nous entrons dans les
dernières étapes de la transition vers le modèle d’abonnement,
en particulier chez AVEVA.
Nous sommes convaincus que notre stratégie d’ « Advancing
Energy Tech », ses trois piliers clairement définis, nos
engagements financiers à moyen terme et notre discipline en
matière d’allocation du capital généreront de solides retours pour
nos actionnaires à court, moyen et long terme.
En termes de portefeuille, nous avons encore renforcé notre
leadership technologique avec Motivair, une acquisition dans le
refroidissement liquide pour faire progresser notre offre dédiée aux
data centers d’IA, et nous avons pris une participation majoritaire
dans Planon, élargissant ainsi notre offre de logiciels pour
(1) Les logiciels agnostiques  comprennent AVEVA, ETAP et RIB software.
18
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
Points principaux de la performance financière
2025 est une année marquante, avec un chiffre d’affaires record, une croissance de la marge d’EBITA
```

**[S3] Schneider Electric | pages 18** (`Schneider_Electric-2025-00038`)

```text
marchés en croissance structurelle et anticipons une croissance
différenciée et une expansion de la marge grâce à cette stratégie.
La rentabilité a de nouveau progressé pour la 5e année
consécutive, avec un EBITA ajusté de 7,5 milliards d’euros, en
croissance de +12 % en organique, soutenu par les volumes, un
meilleur levier opérationnel et le maintien de la gestion disciplinée
des coûts. La variation de la marge brute est restée légèrement
négative en organique, comme prévu, avec une amélioration de
la contribution des prix et de la productivité industrielle au
second semestre.
Le cash‑ﬂow libre a atteint 4,6 milliards d’euros, un niveau record,
soutenu par l’amélioration opérationnelle, la forte croissance de
l’EBITDA et une meilleure gestion du besoin en fonds de roulement.
Nous avons présenté nos ambitions à moyen terme pour
2026–2030 : une croissance organique du chiffre d’affaires de
+7 % à +10% en taux de croissance annuel composé (TCAC),
une expansion organique de +250 pb de la marge d’EBITA ajusté
et le maintien d’un taux de conversion du cash-ﬂow libre autour
de 100 %.
Comment la montée en puissance du digital, les réallocations
stratégiques de portefeuille et la simplification de
l’organisation ont-elles façonné la trajectoire de
Schneider Electric en 2025 ?
Nous avons détaillé nos priorités d’allocation du capital : maintien
de cotes de crédit de catégorie A, versement d’un dividende
progressif annuel à nos actionnaires, création de valeur via une
gestion active du portefeuille et des partenariats stratégiques, et
mise en œuvre d’un rachat d’actions systématique.
```

**[S4] Schneider Electric | pages 458** (`Schneider_Electric-2025-01976`)

```text
atteignables, mais exigeants.
Principe 3 : Les objectifs financiers d’une part et de développement durable d’autre
part sont déclinés de façon équilibrée entre les éléments à court terme (rémunération
variable annuelle) et à moyen terme (plan d’intéressement à long terme).
Variable annuelle 2025 (70 % financier / 30 %
satisfaction des clients et développement durable) :
Plan d’intéressement à long terme 2025 (75 %
financier / 25 % développement durable) :
• 40 % Bénéfice par action (BPA) ajusté
• 35 % Total Shareholder Return (TSR) relatif
• 25 % Objectifs de réduction des
émissions de carbone
• 35 % Croissance organique du chiffre d’affaires
du Groupe
• 25 % Progression organique de la marge
d’EBITA ajusté
• 10 % Taux de génération de trésorerie
• 10 % Score de satisfaction net
• 20 % Schneider Sustainability Impact (SSI)
Principe 4 : Part significative de la rémunération globale sous forme d’actions.
Alignement avec les
intérêts des
actionnaires
La rémunération à la cible du Dirigeant mandataire social se compose pour environ 50 % d’une
rémunération en actions à long terme, permettant un alignement mécanique avec les intérêts
des actionnaires.
Principe 5 : Alignement des conditions de performance sur les priorités
stratégiques de Schneider Electric et les attentes des actionnaires.
Les critères de performance ont été sélectionnés parmi les indicateurs financiers les plus
représentatifs de la performance du Groupe et sont étroitement liés à la création de valeur pour les
actionnaires. Les niveaux de réalisation requis pour atteindre chacun des objectifs ont été fixés au
début de la période de mesure de la performance, en ligne avec les perspectives communiquées
```

**[S5] Schneider Electric | pages 166** (`Schneider_Electric-2025-00600`)

```text
Schneider Electric (SSI avec rapports trimestriels ; SSE avec
rapports annuels), en suivant des jalons à court terme définis
jusqu’en 2025, et prévoit une montée en puissance sur le moyen
terme, à l’horizon 2030, ainsi qu’un alignement avec l’objectif zéro
émission nette en 2050 sur toute la chaîne de valeur.
Schneider Electric prend des mesures correctives chaque fois que
des risques persistent. Le Groupe collabore avec ses clients,
fournisseurs, prestataires de recyclage et communautés pour
promouvoir des actions de réparation (manipulation sûre,
recyclage responsable, offres de réparation ou de modernisation).
Il veille également au respect des normes relatives au Travail
décent et aux droits humains par ses fournisseurs stratégiques,
améliorant ainsi les impacts environnementaux et sociaux liés à
l’extraction, au traitement et à la fin de vie des produits.
La circularité représente un facteur et un levier essentiels pour
atténuer le changement climatique et préserver la biodiversité. Le
parcours de Schneider Electric vers la circularité commence dès la
phase de conception, afin de garantir que chaque produit et
chaque offre utilise de meilleurs matériaux et processus, soit utilisé
plus longtemps et réutilisé après sa première fin de vie : c’est la
vision de l’écoconception pour Schneider Electric. La conception
respectueuse de l’environnement (ou écoconception) est définie
dans les normes, telles que la norme IEC 62430:2019
(Écoconception – ECD), comme la conception de produits ou
services visant à minimiser les impacts environnementaux négatifs
tout au long du cycle de vie des produits.
Le Groupe a défini son programme pour les cinq prochaines
années ainsi que les allocations financières correspondantes pour
```

**[S6] Schneider Electric | pages 613, 614** (`Schneider_Electric-2025-02618`)

```text
rachetées par la Société conformément aux autorisations données.
Les 14 898 568 actions auto-détenues au 31 décembre 2025 (représentant 2,58 % du capital social) sont intégralement affectées à la
couverture des plans de rémunération à long terme en faveur des salariés ou mandataires sociaux.
Lors de la Journée investisseurs dédiée aux investisseurs et analystes financiers organisée le 11 décembre 2025, dans la continuité
d’un engagement fort de retour aux actionnaires, la Société a annoncé le projet de mettre en œuvre un programme de rachat d’actions
entre 2,5 milliards et 3,5 milliards d’euros d’ici 2030.
L’autorisation qui serait donnée au Conseil permettrait de procéder au rachat des actions de la Société avec pour objectif notamment :
• leur attribution aux salariés ou mandataires sociaux en tant que rémunération à long terme ;
• leur livraison consécutive à l’exercice des droits attachés aux titres donnant accès au capital de la Société ;
• leur annulation ;
• leur remise dans le cadre d’opérations de croissance externe ;
• leur cession dans le cadre d’un contrat de liquidité.
Les actions rachetées pourront être annulées dans le cadre de l’autorisation adoptée par l’Assemblée générale du 7 mai 2025
(28ème résolution).
613
se.com
Schneider Electric
Chapitre 8 – Assemblée générale
8.1 Exposé des motifs & projets de résolutions soumises à l’Assemblée générale des actionnaires
16ème résolution : Rachat d’actions
Le nombre d’actions ainsi acquises et que la Société détiendra à quelque moment que ce soit ne pourra pas excéder 10 % du capital
social (à titre indicatif, sur la base du capital au 31 décembre 2025 : 57 712 251 actions). Le prix maximum d’achat serait fixé à
```

**[S7] Schneider Electric | pages 475** (`Schneider_Electric-2025-02063`)

```text
(1) Valeur estimée des actions de performance qui seront attribuées au titre de l’exercice 2026 selon la norme comptable IFRS.
(2) Compris entre 0 % et 200 %
Priorités stratégiques du Groupe
Corrélation entre la stratégie et la rémunération variable des dirigeants
Plan de rémunération variable annuelle
CH4 – R APPORT DE GOUVERNEMENT
D’ENTREPRISE
C H 1
C H 2
C H 3
C H 5
C H 6
C H 7
C H 8
C H 9
Croissance organique
Valeur pour les clients
Développement durable
Efficacité continue
Création de valeur et
rendement pour les
actionnaires
La rémunération variable est associée aux indicateurs de performance conçus pour exécuter la stratégie de Schneider Electric. Au début
de chaque exercice, le Conseil examine les mesures, les objectifs et les pondérations pour s’assurer de leur cohérence par rapport aux
priorités annuelles et à la stratégie du Groupe. Pour la rémunération variable annuelle et les Actions de performance, l’approche de la
mesure de la performance vise à fournir un ensemble de mesures équilibré pour évaluer la performance en termes d’exécution des
priorités stratégiques du Groupe.
475
se.com
Schneider Electric
|Plan de rémunération variable annuelle Assurer une exécution solide des priorités stratégiques et créer de la valeur pour les clients|Col2|Col3|Col4|
|---|---|---|---|
```

**[S8] Schneider Electric | pages 25** (`Schneider_Electric-2025-00068`)

```text
• Forte croissance des Logiciels et des Services, avec une priorité
donnée au développement d’une part plus importante de
revenus récurrents.
• Contribution de l’ensemble des quatre régions à la croissance
(Amérique du Nord, Europe, Chine & Asie de l’Est, Asie du Sud
& International), sous l’impulsion des États-Unis et de l’Inde.
• Le Groupe anticipe un impact prix net positif en valeur (impact
des matières premières et des droits de douane compensé par
le prix), avec une montée en puissance au cours de l’année.
Objectifs financiers 2026-2030 et ambitions annoncés
lors de la Journée Investisseurs de 2025
Sur la base de sa vision actuelle et en supposant qu’il n’y ait pas de changement majeur de l’environnement
macroéconomique et géopolitique, Schneider Electric annonce ses objectifs financiers à moyen-terme comme suit :
R A P P O R T I N T É G R É
C H 1
C H 2
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Taux de conversion
Hausse de la marge
de cash-ﬂow libre :
d’EBITA ajusté de :
~100 %
Croissance organique
du chiffre d’affaires entre
+7 % et +10 %
+250 pb
Conversion du cash-ﬂow libre
TCAC, 2025-2030(1)
croissance organique
en % du résultat net
cumulée, 2026-2030
(part du Groupe)
2026-2030
(1) TCAC (« CAGR ») sur 5 ans.
Générer une forte valeur pour les actionnaires grâce à une allocation du capital
cohérente pour le prochain cycle
```

**[S9] Schneider Electric | pages 93** (`Schneider_Electric-2025-00277`)

```text
usines, un point d’ancrage communautaire et un vecteur de
changement. Cela comprend les engagements suivants pour
2030 :
• L'impact commence avec nous : Schneider Electric permet aux
collaborateurs d’être des acteurs du changement au sein de
leurs communautés et de leurs habitations grâce au bénévolat et
à l’adoption de solutions d’efficacité énergétique. Schneider
Electric crée également des lieux de travail qui reﬂètent l’avenir
que l'entreprise contribue à construire, en prenant soin des
personnes et en protégeant l’écosystème environnant. Lorsque
les personnes et les lieux se développent, l’impact s’étend bien
au-delà du Groupe.
2.1.3.3 Principes de gestion des
performances pour 2030
Le nouvel ensemble d’indicateurs clés de performance sera géré
selon les mêmes principes que les cycles précédents, y compris
une publication trimestrielle des performances, en lien avec le Plan
d’intéressement à court terme et l’assurance d’audit externe.
Le Groupe agit en faveur de la circularité et de l’innovation en
repensant ses approches de conception, d’approvisionnement et
de promotion. Schneider Electric mobilise et valorise l’ensemble de
sa chaîne de valeur, transformant ainsi son écosystème et
définissant de nouvelles normes dans son industrie. Cela
comprend les engagements suivants pour 2030 :
• Conçu pour le futur : Schneider Electric repense la technologie,
de la moindre vis aux architectures complètes, afin d'établir de
nouvelles normes industrielles pour un avenir circulaire et à
faibles émissions de carbone, en tirant parti de la traçabilité
digitale.
• Catalyseur de l'industrie : Schneider Electric s'associe à ses
fournisseurs pour réduire les émissions, obtenir des matériaux
```

**[S10] Schneider Electric | pages 403, 404** (`Schneider_Electric-2025-01739`)

```text
G O U V E R N E M E N T D ’ E N T R E P R I S E
R I
CH4 – R APPORT DE GOUVERNEMENT
D’ENTREPRISE
C H 1
C H 2
C H 3
C H 5
C H 6
C H 7
C H 8
C H 9
403
se.com
Schneider Electric
Transformation
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Message du
Vice-Président
& Administrateur
référent indépendant
Chers actionnaires,
2025 a été une année marquante pour Schneider Electric avec de très
bons résultats financiers, dont un chiffre d’affaires record, et extra-
financiers. Ceci a conduit le Conseil d’administration à proposer un
dividende de 4,20 euros par action faisant de 2025 la 16ème année
consécutive de dividende progressif. Le Conseil est également fier
du score 2025 du Schneider Sustainability Impact qui clôture le
programme lancé en 2020 pour la période 2021-2025.
en compte l'évolution rapide de l’environnement et la nécessité
d’accélérer l’exécution de la stratégie du Groupe ; (ii) l’attribution
maximale du LTIP exprimée en pourcentage de la rémunération
fixe uniquement ; (iii) le renforcement du principe de rémunération
de la performance en mettant fin au mécanisme de compensation
existant entre les critères BPA et TSR pour le LTIP et en encourageant à
la place la sur performance du critère de BPA, conduisant à une
acquisition totale maximale de 115 % ; (iv) le remplacement de l’indice
du CAC 40 par le Stoxx Europe 50 pour le critère de TSR du LTIP
qui compare Schneider Electric à la performance de l’indice ; et
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-19#1 : p5 (fait texte : voir la page) ; p25 (fait texte : voir la page)
- u-sch-19#2 : p25 : « …ves de dividendes progressifs et restons engagés à poursuivre cette politique. Nous prévoyons un programme systématique de rachat d’actions compris entre 2,5 milliards et 3,5 milliards d’euros d’ici 2030. 25 se.com Schneider Electric… » ; p25 : « …progressifs et restons engagés à poursuivre cette politique. Nous prévoyons un programme systématique de rachat d’actions compris entre 2,5 milliards et 3,5 milliards d’euros d’ici 2030. 25 se.com Schneider Electric… »
- u-sch-19#3 : p5 (fait texte : voir la page) ; p25 (fait texte : voir la page)
- u-sch-19#4 : p5 : « …t net (part du Groupe) 4,2 Md€ -2 % Personnes formées à la gestion de l’énergie 862 M 1 M+ R A P P O R T I N T É G R É C H 1 C H 2 C H 3 C H 4 C H 5 C H 6 C H 7 C H 8 C H 9 pour nos clients depuis 2018 depuis 2009 Cash-ﬂow libre 4,6 Md€ taux de conversion de 111 %(1) Bénéfice par action ajusté 8,59 € +3 % Dividende pro… » ; p25 : « …oulerait de la croissance organique du chiffre d’affaires combinée à l’amélioration de la marge : • Croissance organique du chiffre d’affaires comprise entre +7 % et +10 % • Croissance organique de la marge d’EBITA ajusté comprise entre +50 et +80 points de base Ces performances impliquent une marge d’EBITA ajusté co… » ; p5 : « …rnisseurs Personnes ayant accès à une électricité verte Marge d’EBITA ajusté 18,7 % +50 pb organique Score du Schneider Sustainability Impact (3) 61,7 M 8,86/10 depuis 2009 par rapport à 7,55/10 en 2024 Tonnes d’émissions de CO2 économisées ou évitées Résultat net (part du Groupe) 4,2 Md€ -2 % Personnes formées à la g… » ; p25 : « …Journée Investisseurs. Objectifs 2026 Le Groupe fixe son objectif financier 2026 comme suit : Une croissance organique de l’EBITA ajusté 2026 comprise entre +10 % et +15 %. Cette performance découlerait de la croissance organique du chiffre d’affaires combinée à l’amélioration de la marge : • Croissance organique du c… »
- u-sch-19#5 : p25 : « …H 8 C H 9 Taux de conversion Hausse de la marge de cash-ﬂow libre : d’EBITA ajusté de : ~100 % Croissance organique du chiffre d’affaires entre +7 % et +10 % +250 pb Conversion du cash-ﬂow libre TCAC, 2025-2030(1) croissance organique en % du résultat net cumulée, 2026-2030 (part du Groupe) 2026-2030 (1) TCAC (« CAGR »)… »
- u-sch-19#6 : p25 : « …A P P O R T I N T É G R É C H 1 C H 2 C H 3 C H 4 C H 5 C H 6 C H 7 C H 8 C H 9 Taux de conversion Hausse de la marge de cash-ﬂow libre : d’EBITA ajusté de : ~100 % Croissance organique du chiffre d’affaires entre +7 % et +10 % +250 pb Conversion du cash-ﬂow libre TCAC, 2025-2030(1) croissance organique en % du résultat… »

### Correctness

- [ ] oui [ ] non — [u-sch-19#1] (requis) Dividende progressif (seize années consécutives de hausse) → **correct**, contexte : oui — L'assistant mentionne seize années consécutives de dividendes progressifs.
- [ ] oui [ ] non — [u-sch-19#2] (requis) Rachats d'actions d'ici 2030 — fourchette : 2,5 à 3,5 Md€ — période : d'ici 2030 → **correct**, contexte : oui — L'assistant indique correctement la fourchette de 2,5 à 3,5 milliards d'euros d'ici 2030.
- [ ] oui [ ] non — [u-sch-19#3] (optionnel) Notation de crédit de catégorie A et gestion active du portefeuille → **correct**, contexte : oui — L'assistant mentionne le maintien d'une solide notation de crédit de catégorie A.
- [ ] oui [ ] non — [u-sch-19#4] (requis) Croissance organique annuelle moyenne du chiffre d'affaires — fourchette : 7 à 10 % — période : 2025-2030 → **incorrect**, contexte : oui — L'assistant indique la période 2026-2030 au lieu de 2025-2030.
- [ ] oui [ ] non — [u-sch-19#5] (requis) Amélioration de la marge d'EBITA ajusté — valeur : 250 pb — période : 2025-2030 → **incorrect**, contexte : oui — L'assistant indique la période 2026-2030 au lieu de 2025-2030.
- [ ] oui [ ] non — [u-sch-19#6] (requis) Conversion du cash-flow libre, environ — valeur : 100 % — période : 2025-2030 → **incorrect**, contexte : oui — L'assistant indique la période 2026-2030 au lieu de 2025-2030.

### Faithfulness

- [ ] oui [ ] non — « Maintien d'une solide notation de crédit de catégorie A. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Maintien de l'attention portée au dividende progressif avec seize années consécutives de dividendes progressifs. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Mise en œuvre d'un programme systématique de rachat d'actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Croissance organique du chiffre d'affaires entre +7 % et +10 % en taux de croissance annuel composé (TCAC) pour 2026-2030. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Expansion organique de +250 pb de la marge d'EBITA ajusté à moyen terme pour 2026-2030. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Maintien d'un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Maintien d'une solide notation de crédit de catégorie A. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Maintien de l'attention portée au dividende progressif avec seize années consécutives de dividendes progressifs. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « Mise en œuvre d'un programme systématique de rachat d'actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile
- [ ] oui [ ] non — affirmation 4 « Croissance organique du chiffre d'affaires entre +7 % et +10 % en taux de croissance annuel composé (TCAC) pour 2026-2030. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S3] → utile
- [ ] oui [ ] non — affirmation 5 « Expansion organique de +250 pb de la marge d'EBITA ajusté à moyen terme pour 2026-2030. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S3] → utile
- [ ] oui [ ] non — affirmation 6 « Maintien d'un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 6, citation [S3] → utile

## 18. u-tte-18 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Comment TotalEnergies définit-elle son taux de retour à l’actionnaire et quels montants a-t-elle consacrés aux dividendes et aux rachats d’actions en vue de leur annulation en 2025 ?

**Statut** `partial`. **Réponse** : Le taux de retour à l’actionnaire de TotalEnergies est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions en vue de leur annulation effectués dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. En 2025, la société a réalisé un programme de rachats d’actions en vue de leur annulation de 7,5 milliards de dollars (ou 7,10 milliards de dollars pour 116 292 328 actions rachetées à cette fin). Les extraits ne précisent pas le montant total exact consacré aux dividendes en 2025.

1. Le taux de retour à l’actionnaire est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions TotalEnergies en vue de leur annulation, effectués par la Société dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. [sources : S1]
2. En 2025, un programme de rachats d’actions de 7,5 G$ a été mené. [sources : S5, S8]
3. La Société a racheté au cours de l’exercice 2025, 116 292 328 actions TotalEnergies, en vue de leur annulation [...] pour un montant de 7,10 milliards de dollars. [sources : S7, S9]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 57** (`TotalEnergies-2025-00244`)

```text
les comptes sociaux de l’exercice 2025, a décidé de proposer à
l’Assemblée générale des actionnaires qui se tiendra le 29 mai 2026 la
distribution d’un dividende ordinaire de 3,40 €/action, soit une
augmentation de 5,6% par rapport au dividende ordinaire de
3,22 €/action au titre de l’exercice 2024. Le solde de dividende au titre de
l’exercice 2025 ressort ainsi à 0,85 €/action, identique aux trois
acomptes sur dividende au titre de l’exercice 2025 antérieurement
décidés par le Conseil d’administration.
ancrée sur les 2 piliers pétrole et gaz, d’une part, et activités bas
carbone principalement l’électricité d’autre part ;
Pour l’exercice 2025, le retour à l’actionnaire s’est élevé à 55%(3).
– le maintien d’un bilan solide ;
– des rachats d’actions pour partager l’excédent de cash-flow généré à
Retour à l’actionnaire pour 2026
prix élevés.
Dans un scénario à 60 $/b de Brent, 10 $/MBtu de TTF et 5 $/b d’ERM, la
Compagnie prévoit de générer un cash-flow supérieur à 26 G$ en
s’appuyant sur la croissance accrétive de sa production, l’amélioration de
la performance de l’Aval et la croissance d’Integrated Power.
Le taux de retour à l’actionnaire est calculé sur la base du montant des
dividendes payés dans l’année, augmenté du montant des rachats
d’actions TotalEnergies en vue de leur annulation, effectués par la
Société dans l’année, rapporté à la marge brute d’autofinancement
(CFFO)(1) de l’exercice considéré.
```

**[S2] TotalEnergies | pages 424** (`TotalEnergies-2025-02181`)

```text
les priorités d’allocation du cash-flow suivantes :
– un dividende ordinaire durable à travers les cycles, qui n’a pas baissé
Le taux de retour à l’actionnaire est calculé sur la base du montant des
dividendes payés dans l’année, augmenté du montant des rachats
d’actions TotalEnergies en vue de leur annulation, effectués par la
Société dans l’année, rapporté à la marge brute d’autofinancement
(CFFO)(1) de l’exercice considéré.
pendant la crise du Covid, et dont la hausse est soutenue par la
croissance du free cash-flow ;
Retour à l’actionnaire pour 2025
– des investissements disciplinés en appui d’une stratégie équilibrée
ancrée sur les 2 piliers pétrole et gaz, d’une part, et activités bas
carbone principalement l’électricité, d’autre part ;
– le maintien d’un bilan solide ;
– des rachats d’actions pour partager l’excédent de cash-flow généré à
prix élevés.
À la suite de sa séance du 24 septembre 2025, grâce à une politique
d’investissement disciplinée ainsi qu’à une croissance anticipée du
free cash-flow(2) d’environ 10 milliards de dollars à l’horizon 2030 (par
rapport à 2024 à même environnement de prix), le Conseil
d’administration avait réaffirmé la priorité donnée à la garantie et à la
croissance du dividende au travers des cycles et avait confirmé un retour
(1) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour les
tableaux de réconciliation.
```

**[S3] TotalEnergies | pages 57** (`TotalEnergies-2025-00245`)

```text
dividendes payés dans l’année, augmenté du montant des rachats
d’actions TotalEnergies en vue de leur annulation, effectués par la
Société dans l’année, rapporté à la marge brute d’autofinancement
(CFFO)(1) de l’exercice considéré.
Retour à l’actionnaire pour 2025
Au vu de la solidité de la génération de cash-flow de la Compagnie et de
la qualité de son bilan, malgré les incertitudes sur l’environnement, le
Conseil d’administration a confirmé lors de sa réunion du 10 février 2026
une guidance de rachats d’actions pour 2026 entre 3 et 6 G$ sur l’année
pour un prix du brut entre 60 et 70 $/b et un taux de change autour de
1,20 $/€.
La Compagnie devrait ainsi maintenir un retour à l’actionnaire attractif
tout en préservant la solidité de son bilan, avec un objectif de ratio
d’endettement(4)
autour
de
15%
à
fin
2026.
Considérant
un
environnement de prix à l’évolution incertaine, il a autorisé des rachats
d’actions à hauteur de 750 M$ au premier trimestre 2026 en ligne avec
l’hypothèse budgétaire (60 $/b), conservant ainsi la capacité d’ajuster le
niveau des rachats d’actions au cours de l’année 2026 en fonction de
l’évolution des prix.
À la suite de sa séance du 24 septembre 2025, grâce à une politique
d’investissement disciplinée ainsi qu’à une croissance anticipée du
free cash-flow(2) d’environ 10 milliards de dollars à l’horizon 2030 (par
rapport à 2024 à même environnement de prix), le Conseil
d’administration avait réaffirmé la priorité donnée à la garantie et à la
```

**[S4] TotalEnergies | pages 423, 424** (`TotalEnergies-2025-02180`)

```text
|Euronext Paris(a)|6 716 595|6 952 567|4 719 338|3 687 727|4 270 412|
|---|---|---|---|---|---|
|NYSE(b)|2 155 119|2 426 647|1 435 870|1 556 615|1 518 222|
TotalEnergies et ses actionnaires
Retour à l’actionnaire et dividende
6
Évolution du cours de clôture de l’action TotalEnergies sur Euronext Paris (2021-2025)
200
180
160
140
120
100
80
2021
2022
2023
2024
60
2025
– CAC 40
– TotalEnergies
– Euro Stoxx 50
Base 100 au 01/01/2021.
Sources : Données non ajustées d’Euronext Paris, Bloomberg.
Évolution du cours de clôture de l’ADR TotalEnergies jusqu’au 5 décembre 2025 et de l’action ordinaire à partir du
8 décembre 2025 sur le NYSE (2021-2025)
200
180
140
120
120
100
80
2021
2022
2023
2024
60
2025
– Dow Jones
– TotalEnergies
Base 100 au 01/01/2021.
Sources : NYSE, Bloomberg.
6.2 Retour à l’actionnaire et dividende
6.2.1
Politique de retour à l’actionnaire
La politique de retour à l’actionnaire de la Compagnie combine
dividendes et rachats d’actions dont les niveaux sont déterminés suivant
les priorités d’allocation du cash-flow suivantes :
– un dividende ordinaire durable à travers les cycles, qui n’a pas baissé
Le taux de retour à l’actionnaire est calculé sur la base du montant des
dividendes payés dans l’année, augmenté du montant des rachats
```

**[S5] TotalEnergies | pages 291, 292** (`TotalEnergies-2025-01427`)

```text
permettre à des actionnaires institutionnels de découvrir les projets
Tilenga et EACOP et de dialoguer avec différentes parties prenantes.
(1) TotalEnergies est membre du World Business Council for Sustainable Development depuis 2014, du Pacte mondial des Nations unies depuis 2002, du réseau Corporate
Sustainability and Responsibility depuis 2016, du Collectif depuis 2022, de l’Observatoire de la responsabilité sociétale des entreprises depuis 2000 et d’EpE (Entreprises pour
l’Environnement) depuis 1992.
TotalEnergies — Document d’enregistrement universel 2025 291
Climat et Développement durable
Notre démarche et nos progrès
5
Le dialogue est également particulièrement actif avec les actionnaires
individuels, qui sont informés des actualités de la Compagnie via des
publications dédiées, participent à des visites organisées avec le Cercle
des actionnaires et avec lesquels nous interagissons via le comité
consultatif des actionnaires.
Sur les 10 dernières années, le rendement brut annuel moyen du
dividende s’est établi à 5,7%. En 2025, au-delà̀ de l’augmentation de
5.6% des acomptes trimestriels, un programme de rachats d’actions de
7.5 G$ a été mené. Le retour à l’actionnaire a ainsi représenté 55% du
cash-flow de 2025, en ligne avec l’objectif de maintenir ce dernier au-
dessus de 40%.
Une politique attractive de retour à l’actionnaire
Depuis 1982, TotalEnergies n’a jamais baissé son dividende. La solidité
financière de la Compagnie lui permet de mener à bien sa stratégie de
transition et d’offrir une politique attractive de retour à l’actionnaire.
5.1.4.6 Partager la valeur avec nos communautés hôtes
Contribuer au développement local
Nos activités nous amènent au plus près des populations des pays où
```

**[S6] TotalEnergies | pages 425** (`TotalEnergies-2025-02185`)

```text
légales ou réglementaires qui leur sont localement applicables. Ces
dispositions n’entraînent pas, au 31 décembre 2025, de restriction
limitant de manière significative le versement, à TotalEnergies SE, des
dividendes mis en distribution par lesdites filiales.
Le paiement du dividende est effectué en euros pour les actions cotées
en Europe et en dollars américains pour les actions cotées sur le NYSE.
(a) Sous réserve de l’approbation de l’Assemblée générale des actionnaires du 29 mai 2026.
Dividendes au titre de l’exercice 2026
Sous réserve des dispositions législatives et réglementaires en vigueur ainsi que des décisions du Conseil d’administration et de l’Assemblée générale
appelés à statuer sur les comptes de l’exercice 2026, le calendrier de détachement et de paiement des acomptes et du solde du dividende relatifs à
l’exercice 2026 serait le suivant :
(1) Sur la base d’un montant de 15,2 milliards de dollars, constitué des dividendes payés et du montant des rachats d’actions TotalEnergies, destinées à être annulées, effectués par la
Société dans l’année 2025 et d’une marge brute d’autofinancement (CFFO) de 27,8 milliards de dollars en 2025.
(2) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour les
tableaux de réconciliation.
TotalEnergies — Document d’enregistrement universel 2025 425
```

**[S7] TotalEnergies | pages 427** (`TotalEnergies-2025-02194`)

```text
– 3 142 037 actions TotalEnergies en vue de la couverture des plans
d’attribution d’actions décidés par le Conseil d’administration.
Rachats d’actions (G$)
Pourcentage du capital social racheté aux ﬁns d’annulation
(2021-2025)
9 G$
5,91%
7 G$
5,27%
8 G$
7,5 G$
1,5 G$
issus de la cession
des actifs canadiens
4,63%
4,92%
1,16%
2022
2021
2023
2024
2022
2023
2024
2025
2025
6.3.1
Rapport du Conseil d’administration sur les opérations d’achat
et de vente d’actions
6.3.1.1 Rachats d’actions réalisés au cours de l’exercice 2025
Par ailleurs, la Société a racheté, au cours de l’exercice 2025,
6 344 966 actions TotalEnergies pour un montant global de 354 millions
d’euros, au prix moyen unitaire de 55,74 euros, en vue de la couverture
des plans d’attribution d’actions décidés par le Conseil d’administration
faisant usage des autorisations conférées par l’Assemblée générale.
À la suite des décisions du Conseil d’administration lors de ses réunions
du 11 décembre 2024, 19 mars, 22 mai, 23 juillet et 24 septembre 2025
et en vertu des autorisations conférées par les Assemblées générales du
24 mai 2024 et du 23 mai 2025, la Société a racheté au cours de
l’exercice 2025, 116 292 328 actions TotalEnergies, en vue de leur
annulation, soit 5,27% du capital au 31 décembre 2025. Ces actions ont
été rachetées pour un montant global de 6,31 milliards d’euros, au prix
moyen unitaire de 54,24 euros, soit un montant de 7,10 milliards de
dollars(1).
```

**[S8] TotalEnergies | pages 424, 425** (`TotalEnergies-2025-02182`)

```text
croissance du dividende au travers des cycles et avait confirmé un retour
(1) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour les
tableaux de réconciliation.
(2) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour les
tableaux de réconciliation.
424
TotalEnergies — Document d’enregistrement universel 2025
TotalEnergies et ses actionnaires
Retour à l’actionnaire et dividende
6
Retour à l’actionnaire pour 2026
Dans un scénario à 60 $/b de Brent, 10 $/MBtu de TTF et 5 $/b d’ERM, la
Compagnie prévoit de générer un cash-flow supérieur à 26 G$ en
s’appuyant sur la croissance accrétive de sa production, l’amélioration de
la performance de l’Aval et la croissance d’Integrated Power.
à l’actionnaire de plus de 40% du cash-flow quel que soit le prix de
l’énergie. Le Conseil d’administration du 24 septembre avait aussi décidé
que le niveau des rachats d’actions au cours du quatrième trimestre
serait de 1,5 G$ pour un montant de 7,5 G$ sur l’année 2025 et que
sa guidance des rachats d’actions pour 2026 se situerait entre 0,75 G$ et
1,5 G$ par trimestre pour un prix du brut entre 60 et 70 $/b et un taux de
change autour de 1,20 $/€.
Au vu de la solidité de la génération de cash-flow de la Compagnie et de
la qualité de son bilan, malgré les incertitudes sur l’environnement, le
```

**[S9] TotalEnergies | pages 427** (`TotalEnergies-2025-02193`)

```text
Au cours de l’année 2025, TotalEnergies SE a racheté 122 637 294
actions TotalEnergies dont :
– 116 292 328 actions TotalEnergies en vue de leur annulation pour un
montant de 7,10 milliards de dollars ;
– 6 344 966 actions TotalEnergies en vue de la couverture des plans
d’attribution d’actions décidés par le Conseil d’administration.
De plus, depuis la clôture de l’exercice 2025 jusqu’au 28 février 2026,
TotalEnergies SE a racheté sur le marché 3 564 537 actions
TotalEnergies dont :
L’Assemblée générale des actionnaires du 23 mai 2025, après avoir pris
connaissance du rapport du Conseil d’administration, a autorisé le
Conseil d’administration, à acheter ou à vendre des actions de la Société
dans le cadre de l’article L. 22-10-62 du Code de commerce, du
règlement européen (UE) n° 596/2014 du 16 avril 2014 sur les abus de
marché et du règlement général de l’Autorité des marchés financiers
(AMF). Le nombre d’actions à acquérir ne peut dépasser 10% du capital
social. Le prix maximal d’achat a été fixé à 100 euros par action. Cette
autorisation a été consentie pour une durée de 18 mois et s’est
substituée à l’autorisation précédente de l’Assemblée générale des
actionnaires du 24 mai 2024.
– 422 500 actions TotalEnergies en vue de leur annulation pour un
montant de 28 millions de dollars ;
– 3 142 037 actions TotalEnergies en vue de la couverture des plans
d’attribution d’actions décidés par le Conseil d’administration.
Rachats d’actions (G$)
Pourcentage du capital social racheté aux ﬁns d’annulation
(2021-2025)
9 G$
5,91%
7 G$
```

**[S10] TotalEnergies | pages 426, 427** (`TotalEnergies-2025-02192`)

```text
||02/01/2024|12/01/2024||Acompte sur dividende|0,74||
||20/03/2024|03/04/2024||Acompte sur dividende|0,74||
||19/06/2024|01/07/2024||Solde du dividende|0,79||
|2024|25/09/2024|01/10/2024||Acompte sur dividende|0,79||
||02/01/2025|06/01/2025||Acompte sur dividende|0,79||
||26/03/2025|01/04/2025||Acompte sur dividende|0,79||
||19/06/2025|01/07/2025||Solde du dividende|0,85||
|**2025(b)**|01/10/2025|03/10/2025||Acompte sur dividende|0,85||
||31/12/2025|05/01/2026|23/01/2026|Acompte sur dividende|0,85|0,987785|
||31/03/2026|02/04/2026|23/04/2026|Acompte sur dividende|0,85||
||30/06/2026|02/07/2026|22/07/2026|Solde du dividende|0,85||
TotalEnergies et ses actionnaires
Rachats d’actions
6
6.3 Rachats d’actions
Au cours de l’année 2025, TotalEnergies SE a racheté 122 637 294
actions TotalEnergies dont :
– 116 292 328 actions TotalEnergies en vue de leur annulation pour un
montant de 7,10 milliards de dollars ;
– 6 344 966 actions TotalEnergies en vue de la couverture des plans
```

</details>

**Preuves de référence** (pages du PDF) :

- u-tte-18#1 : p13 (fait texte : voir la page) ; p424 (fait texte : voir la page) ; p425 (fait texte : voir la page) ; p427 (fait texte : voir la page)
- u-tte-18#2 : p13 : « …nts et graisses) Près de 13 000 stations-service dans environ 60 pays Des bases financières solides Actionnaires Marge brute d’autofinancement (CFFO) : 27,8 G$ 8,1 G$ distribués en dividendes(2) Environ 2 millions d’actionnaires individuels Investissements nets : 17,1 G$ Plus de 70% des salariés sont actionnaires Ratio d’… »
- u-tte-18#3 : p425 : « …calendrier de détachement et de paiement des acomptes et du solde du dividende relatifs à l’exercice 2026 serait le suivant : (1) Sur la base d’un montant de 15,2 milliards de dollars, constitué des dividendes payés et du montant des rachats d’actions TotalEnergies, destinées à être annulées, effectués par la Société dan… »
- u-tte-18#4 : p425 : « …calendrier de détachement et de paiement des acomptes et du solde du dividende relatifs à l’exercice 2026 serait le suivant : (1) Sur la base d’un montant de 15,2 milliards de dollars, constitué des dividendes payés et du montant des rachats d’actions TotalEnergies, destinées à être annulées, effectués par la Société dan… » ; p13 : « …nts et graisses) Près de 13 000 stations-service dans environ 60 pays Des bases financières solides Actionnaires Marge brute d’autofinancement (CFFO) : 27,8 G$ 8,1 G$ distribués en dividendes(2) Environ 2 millions d’actionnaires individuels Investissements nets : 17,1 G$ Plus de 70% des salariés sont actionnaires Ratio d’… »
- u-tte-18#5 : p13 : « …lubrifiants et graisses) Près de 13 000 stations-service dans environ 60 pays Des bases financières solides Actionnaires Marge brute d’autofinancement (CFFO) : 27,8 G$ 8,1 G$ distribués en dividendes(2) Environ 2 millions d’actionnaires individuels Investissements nets : 17,1 G$ Plus de 70% des salariés sont actionnaires R… » ; p425 : « …ant des rachats d’actions TotalEnergies, destinées à être annulées, effectués par la Société dans l’année 2025 et d’une marge brute d’autofinancement (CFFO) de 27,8 milliards de dollars en 2025. (2) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance… »
- u-tte-18#6 : p425 : « …ur dividende au titre de l’exercice 2025 antérieurement décidés par le Conseil d’administration. Pour l’exercice 2025, le retour à l’actionnaire s’est élevé à 55%(1). La Compagnie devrait ainsi maintenir un retour à l’actionnaire attractif tout en préservant la solidité de son bilan, avec un objectif de ratio d’endett… »

### Correctness

- [ ] oui [ ] non — [u-tte-18#1] (requis) Taux de retour = (dividendes payés + rachats d'actions en vue de leur annulation dans l'année) / CFFO → **correct**, contexte : oui — La définition donnée correspond exactement à celle présente dans les extraits.
- [ ] oui [ ] non — [u-tte-18#2] (requis) Dividendes distribués — valeur : 8,1 G$ — période : 2025 → **absent**, contexte : oui — L'assistant indique explicitement que les extraits ne précisent pas le montant total des dividendes en 2025, alors qu'il est déductible du total de 15,2 G$ et des rachats de 7,1 G$ (S6).
- [ ] oui [ ] non — [u-tte-18#3] (optionnel) Total distribué (dividendes + rachats en vue de l'annulation) — valeur : 15,2 G$ — période : 2025 → **absent**, contexte : oui — Le montant total distribué de 15,2 G$ est présent dans l'extrait S6 mais n'est pas mentionné dans la réponse.
- [ ] oui [ ] non — [u-tte-18#4] (requis) Rachats d'actions en vue de leur annulation — calcul : a - b = 7,1 G$ avec a = 15,2 G$ (total distribué), b = 8,1 G$ (dividendes) ; tolérance ±max(0.05 ; 1%) — période : 2025 → **correct**, contexte : oui — Le montant de 7,10 milliards de dollars est correctement identifié.
- [ ] oui [ ] non — [u-tte-18#5] (optionnel) CFFO — valeur : 27,8 G$ — période : 2025 → **absent**, contexte : oui — La valeur du CFFO de 27,8 G$ est présente dans l'extrait S6 mais n'est pas mentionnée dans la réponse.
- [ ] oui [ ] non — [u-tte-18#6] (optionnel) Taux de retour à l'actionnaire — valeur : 55 % — période : 2025 → **absent**, contexte : oui — La valeur de 55 % est présente dans l'extrait S1 mais n'est pas mentionnée dans la réponse.
- [ ] oui [ ] non — affirmation supplémentaire « En 2025, la société a réalisé un programme de rachats d’actions en vue de leur annulation de 7,5 milliards de dollars » → **incorrect**

### Faithfulness

- [ ] oui [ ] non — « Le taux de retour à l’actionnaire est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions TotalEnergies en vue de leur annulation, effectués par la Société dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2025, un programme de rachats d’actions de 7,5 G$ a été mené. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La Société a racheté au cours de l’exercice 2025, 116 292 328 actions TotalEnergies, en vue de leur annulation pour un montant de 7,10 milliards de dollars. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le taux de retour à l’actionnaire est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions TotalEnergies en vue de leur annulation, effectués par la Société dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « En 2025, un programme de rachats d’actions de 7,5 G$ a été mené. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S5] → utile
- [ ] oui [ ] non — affirmation 2, citation [S8] → utile
- [ ] oui [ ] non — affirmation 3 « La Société a racheté au cours de l’exercice 2025, 116 292 328 actions TotalEnergies, en vue de leur annulation [...] pour un montant de 7,10 milliards de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S7] → utile
- [ ] oui [ ] non — affirmation 3, citation [S9] → utile

## 19. u-lvmh-14 (fait faux ou affirmation fausse, LVMH)

**Question** : Quels risques sont classés comme critiques dans la cartographie des risques de LVMH et quelles mesures sont mises en place pour gérer le risque de change ?

**Statut** `partial`. **Réponse** : L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif.

1. L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. [sources : S4]
2. Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. [sources : S5]
3. Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif. [sources : S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 236, 237** (`LVMH-2025-00968`)

```text
• LVMH et certains acteurs de l’internet coopèrent afin d’améliorer la protection
des droits de propriété intellectuelle du Groupe et de combattre la publicité et la
vente en ligne des produits de contrefaçon.
• LVMH lutte également contre la vente de ses produits par des réseaux de
distribution parallèles, notamment par le développement de la traçabilité des
produits, l’interdiction de vente directe à ces réseaux et des actions spécifiques
permettant de mieux contrôler les circuits de distribution.
234
Document d’enregistrement universel 2025
Facteurs et gestion des risques
Facteurs de risques
1.2.5
Risques liés à la conformité avec la loi et la réglementation (dont droits humains et libertés fondamentales)
1.3
Risques financiers
1.3.1
Risques liés au change, à la liquidité et à l’évolution des taux d’intérêt
de mise en œuvre des opérations (middle‑office et front‑office), de
gestion administrative (back office) et de contrôle financier. Cette
organisation s’appuie sur un système d’information intégré qui
permet un contrôle très rapide des opérations.
Le dispositif de couverture est présenté au Comité d’audit de la
performance.
Le Groupe applique une stratégie de gestion des risques de change
et de taux destinée principalement à limiter l’impact négatif
des fluctuations des monnaies ou des taux d’intérêts liés à son
activité, ses financements ou ses investissements. Cette gestion
est pour l’essentiel centralisée, que ce soit au niveau de la société
mère ou de la filiale assurant la gestion centralisée de la trésorerie
du Groupe. Le Groupe a mis en place une politique, des règles
de gestion, et des procédures très strictes pour mesurer, gérer et
contrôler ces risques de marché. L’organisation de ces activités
repose sur la séparation des fonctions de mesure des risques,
```

**[S2] LVMH | pages 228** (`LVMH-2025-00936`)

```text
Facteurs et gestion des risques
Facteurs de risques
1.
FACTEURS DE RISQUES
Seuls les risques importants, au regard, à la fois, de leur probabilité
de survenance et de leur impact négatif pour le Groupe, sont
présentés ci‑après. L’importance des risques a été évaluée après
prise en considération des mesures de prévention et de gestion
des risques mises en place par le Groupe. Les risques ont été
positionnés selon leur niveau de criticité, s’échelonnant de 3
(risque modéré) à 1 (risque critique).
Les facteurs de risques auxquels est exposé le groupe LVMH,
et dont la matérialisation pourrait mettre en péril la capacité
du Groupe à exercer ses activités habituelles, et à mener à bien sa
stratégie, sont présentés au sein de trois catégories :
• les risques liés aux opérations ou à l’activité ;
• les risques liés à l’environnement externe ;
• les risques financiers.
(a) 1 : Critique ; 2 : Important ; 3 : Modéré.
Par ailleurs, les impacts, risques et opportunités induits par le modèle d’affaires du Groupe sont décrits dans le Rapport de durabilité
(voir « Rapport de durabilité – Informations générales », §4.2).
226
Document d’enregistrement universel 2025
```

**[S3] LVMH | pages 234** (`LVMH-2025-00961`)

```text
Facteurs et gestion des risques
Facteurs de risques
1.2.2
Risques liés à l’environnement
Description du risque
Gestion du risque
Les risques environnementaux et particulièrement
le changement climatique peuvent impacter
les écosystèmes, provoquer l’épuisement des
ressources naturelles essentielles à la fabrication
des produits, mettre en péril la continuité de
chaînes d’approvisionnements et interrompre
l’activité.
• Les effets du changement climatique ainsi que l’état des écosystèmes (pollution,
disponibilité des ressources… ) sont susceptibles d’impacter les activités du
Groupe, notamment au sein des chaînes d’approvisionnement. Le programme
LIFE 360 structure l’engagement d’atténuation et d’adaptation au changement
climatique et suit également les recommandations de la TCFD (Task Force on
Climate‑related Financial Disclosures) et de la TNFD (Task Force on Nature‑related
Financial Disclosure).
• LVMH a mis en œuvre une gouvernance au plus haut niveau avec la validation
et le suivi de la stratégie envrionnementale LIFE 360 par le Comité durabilité et
gouvernance, le Comité exécutif et le Conseil d’administration du Groupe.
• LVMH met à jour annuellement une analyse approfondie en double matérialité
des risques environnementaux liés au changement climatique, à la biodiversité,
à l’eau, à la pollution ainsi qu’à l’utilisation des ressources. Le Groupe mesure
annuellement l’empreinte carbone, et au maximum tous les deux ans l’empreinte
nature et eau de la totalité de sa chaîne de valeur. Le Groupe conduit une analyse
sur cette même chaîne de valeur afin d’identifier et de quantifier financièrement
les risques physiques et de transition selon plusieurs scénarios climatiques.
```

**[S4] LVMH | pages 237, 238** (`LVMH-2025-00977`)

```text
||•	 Parmi les différents sujets d’intérêt, le Groupe a suivi attentivement l’évolution<br>des réglementations et leur application en matière de protection des marques,<br>technologie, politique commerciale et sanctions internationales, distribution et<br>concurrence ainsi qu’en matière de responsabilité sociale et environnementale<br>(notamment en France avec la mise en œuvre des lois « Anti‑gaspillage et<br>économie circulaire » et « Climat et Résilience », et au niveau européen avec les<br>initiatives législatives du « Green Deal » et celles liées au Devoir de Vigilance des<br>Entreprises).|
||•	 LVMH a renforcé le pilotage de sa démarche de vigilance à travers la mise en<br>place d’une gouvernance dédiée impliquant tous les niveaux du Groupe, du<br>Conseil d’administration aux communautés opérationnelles dans les Maisons et la<br>création d’une nouvelle direction exclusivement consacrée au devoir de vigilance.<br>La démarche de vigilance du Groupe est détaillée dans le Plan de vigilance<br>ci-dessous (voir §4).|
Facteurs et gestion des risques
Facteurs de risques
Risques liés au change
Description du risque
Gestion du risque
• L’exposition au risque de change est gérée de manière active, afin de réduire
la sensibilité à des variations défavorables des cours, en mettant en place des
couvertures qui revêtent principalement la forme de produits optionnels et le
cas échéant de ventes à terme. Les niveaux de couverture des flux prévisionnels
2026 pour les principales devises de facturation sont présents en Note 23.8 de
```

**[S5] LVMH | pages 238** (`LVMH-2025-00978`)

```text
la sensibilité à des variations défavorables des cours, en mettant en place des
couvertures qui revêtent principalement la forme de produits optionnels et le
cas échéant de ventes à terme. Les niveaux de couverture des flux prévisionnels
2026 pour les principales devises de facturation sont présents en Note 23.8 de
l’annexe aux comptes consolidés. Ces niveaux s’élèvent à 66 % en moyenne pour
les trois premières devises de risque que sont le dollar US, le renmimbi chinois
et le yen japonais.
• Ce risque de change peut être couvert de manière totale ou partielle par
l’utilisation d’emprunts ou d’instruments à terme dans la devise de l’actif.
Les fluctuations de change entre l’euro, devise
dans laquelle est libellée la majeure partie
des dépenses de production du Groupe, et
les principales devises dans lesquelles sont
libellées les ventes du Groupe (en particulier
le dollar US, la livre sterling, le dollar de
Hong Kong, le Renminbi chinois et le yen
japonais) peuvent modifier significativement
le montant de ces ventes et les résultats du
Groupe exprimés en euros. Voir Note 23.8 de
l’annexe aux comptes consolidés pour l’analyse
de sensibilité du résultat net à la variation des
principales devises auxquelles est exposé le
Groupe.
LVMH est exposé au risque de change patrimonial
lié à la détention d’actifs substantiels en devises.
Voir l’analyse de l’exposition du Groupe au
risque de change patrimonial en Note 23.8
de l’annexe aux comptes consolidés pour les
principales devises concernées.
Risques liés à la liquidité et à l’évolution des taux d’intérêt
Description du risque
Gestion du risque
LVMH pourrait rencontrer des difficultés
```

**[S6] LVMH | pages 230, 231** (`LVMH-2025-00950`)

```text
flexibilisation des sources d’approvisionnement sur les matières et produits les
plus sensibles et critiques en mettant en place des solutions régionales.
228
Document d’enregistrement universel 2025
Facteurs et gestion des risques
Facteurs de risques
1.1.3
Risques liés à la cybersécurité
Description du risque
Gestion du risque
Le groupe LVMH est exposé à des risques
cyber pouvant résulter de cyberattaques
opportunistes ou ciblées, de malveillances
internes, d’expositions non intentionnelles de
données ou encore de dommages collatéraux
dus à des tiers, partenaires ou fournisseurs,
que ce soit des actes de malveillances issus de
ces tiers, ou parce que ces tiers sont eux‑mêmes
victimes de cyberattaques.
La menace cybercriminelle ne cesse d’augmenter,
motivée principalement par des gains financiers
et parfois renforcée par un contexte de tensions
politiques et géopolitiques. Dans ce contexte,
LVMH subit une part croissante de tentatives
d’actions ciblées. Quelle qu’en soit l’origine, la
matérialisation des risques cyber peut se traduire
par la perte, la corruption ou la divulgation de
données sensibles, telles que des informations
relatives aux produits, aux clients, ou aux
données financières. Ces risques peuvent
également mener à une indisponibilité partielle
ou totale de certains systèmes, désorganisant
les processus et activités concernés, ou encore
à des tentatives de déstabilisation par des dénis
de service ou à la publication de contenus
faux ou inappropriés. Ainsi, les risques cyber
peuvent avoir des conséquences financières,
réputationnelles, contractuelles ou légales.
• Le groupe LVMH a défini une méthode globale d’analyse des risques cyber, et
```

**[S7] LVMH | pages 238, 239** (`LVMH-2025-00980`)

```text
• Le Groupe a accès à une base d’investisseurs diversifiée (obligations et placements
privés court terme), à des financements à long terme, et bénéficie de la qualité de
ses relations bancaires, matérialisée ou non par des lignes de crédit confirmées.
Enfin, LVMH dispose d’une très bonne qualité de crédit, reflétée par ses deux
ratings (Aa3/P1 chez Moody’s et AA-/A1+ chez Standard & Poors).
• Le risque de taux est géré par la mise en place de swaps ou par l’achat d’instruments
optionnels (protections contre la hausse des taux) destinés à limiter les effets
négatifs d’une évolution défavorable des taux. Les contrats d’emprunts et dettes
financières ne sont assortis d’aucune clause spécifique susceptible d’en modifier
significativement les conditions.
236
Document d’enregistrement universel 2025
Facteurs et gestion des risques
Facteurs de risques
1.3.2
Risques liés à la politique fiscale
Description du risque
Gestion du risque
Du fait de son implantation mondiale, le
Groupe est soumis à des réglementations fiscales
complexes et variées. En tant que groupe
exportateur, LVMH est exposé au risque
d’absence de consensus au sein des pays dans
lesquels il exerce son activité, concernant
notamment la définition et la localisation de
la valeur pour les besoins de la répartition des
bases d’imposition. Ceci peut entraîner des
situations de double imposition.
La multiplication, la complexité et l’instabilité
de la réglementation fiscale et de son
interprétation notamment dans un contexte de
concurrence fiscale internationale et de refonte
des règles de fiscalité internationale sous
l’impulsion de l’OCDE, l’Union européenne
et des gouvernements nationaux, sont autant
```

**[S8] LVMH | pages 382, 383** (`LVMH-2025-01563`)

```text
|**Total**|**-**<br>**(32)**<br>**5**<br>**(27)**|
États financiers
Annexe aux comptes consolidés
Les instruments dérivés liés à la gestion du risque de change en vie au 31 décembre 2025 sont les suivants :
(a) Vente/(Achat).
(b) Voir Note 1.10 concernant les modalités d’évaluation à la valeur de marché.
(c) Gain/(Perte).
23.5
Instruments financiers liés à la gestion des autres risques
La politique d’investissement et de placement du Groupe s’inscrit
dans la durée. Occasionnellement, le Groupe peut investir dans des
instruments financiers à composante action ayant pour objectif
de dynamiser la gestion de son portefeuille de placements.
Le Groupe peut utiliser des instruments dérivés sur actions
ayant pour objet de construire synthétiquement une exposition
économique à des actifs particuliers, de couvrir les plans de
rémunérations liés au cours de l’action LVMH, ou de couvrir
certains risques liés à l’évolution du cours de l’action LVMH.
Au 31 décembre 2025, aucun dérivé sur actions n’est en vie.
Le Groupe est exposé aux risques de variation de cours des actions
soit directement, en raison de la détention de participations
ou de placements financiers, soit indirectement du fait de la
détention de fonds eux‑mêmes investis partiellement en actions.
381
Document d’enregistrement universel 2025
```

**[S9] LVMH | pages 229, 230** (`LVMH-2025-00947`)

```text
||•	 Les contrats de distribution du Groupe encadrent strictement ces aspects, faisant<br>également l’objet de contrôles réguliers via des audits de terrain de la part des<br>Maisons.|
||•	 LVMH s’engage également dans une démarche de gestion responsable des<br>approvisionnements.|
Facteurs et gestion des risques
Facteurs de risques
1.1.2
Risques liés à l’accès et aux prix des matières premières
Description du risque
Gestion du risque
LVMH dépend fortement de matières premières
et de ressources naturelles rares et précieuses
souvent difficiles d’accès. Elles sont essentielles
à la conception des produits.
Ces ressources sont menacées par le changement
climatique qui impacte les écosystèmes
naturels ainsi que les communautés locales.
De la même façon, la performance du Groupe
peut être impactée par la variation du prix des
matières premières (raisins, cuir, coton, or) et
autres éléments constitutifs du prix de revient,
comme l’énergie (pétrole, gaz, électricité) ou les
coûts de main d’œuvre et autres composants
de production.
• À l’instar des savoir‑faire stratégiques, le Groupe a développé une politique
d’internalisation d’une partie de l’approvisionnement en matières premières
stratégiques (vignobles champenois, investissements effectués par LVMH Métiers
d’art pour les activités Mode et Maroquinerie).
• La qualité et la régularité des approvisionnements des matières premières
stratégiques dépendent notamment de la capacité du Groupe à préserver les
ressources végétales et animales ainsi que les écosystèmes associés. C’est dans
ce sens que le Groupe a défini dans le cadre du programme LIFE 360 des
```

**[S10] LVMH | pages 238** (`LVMH-2025-00979`)

```text
Voir l’analyse de l’exposition du Groupe au
risque de change patrimonial en Note 23.8
de l’annexe aux comptes consolidés pour les
principales devises concernées.
Risques liés à la liquidité et à l’évolution des taux d’intérêt
Description du risque
Gestion du risque
LVMH pourrait rencontrer des difficultés
d’accès à la liquidité nécessaire pour honorer
les engagements financiers du Groupe. Voir
Note 23.9 de l’annexe aux comptes consolidés
pour la ventilation des passifs financiers par
échéance contractuelle.
LVMH pourrait subir une hausse des coûts de
financement du Groupe suite à une hausse des
taux d’intérêt. Voir les analyses respectivement
en Notes 19.3 et 19.6 de l’annexe aux comptes
consolidés présentant (i) la dette financière par
échéance et nature de taux, et (ii) la sensibilité
du coût de la dette financière nette aux
variations de taux d’intérêt.
• Au 31 décembre 2025, le montant de dette financière à moins d’un an avant prise
en compte des instruments dérivés, soit 7,9 milliards d’euros, est inférieur au solde
de 13,5 milliards d’euros de trésorerie et équivalents, et placements financiers.
• En outre, le Groupe dispose au niveau de ses holdings de lignes de crédit
confirmées non tirées pour un montant de 10,8 milliards d’euros.
• Le Groupe a accès à une base d’investisseurs diversifiée (obligations et placements
privés court terme), à des financements à long terme, et bénéficie de la qualité de
ses relations bancaires, matérialisée ou non par des lignes de crédit confirmées.
Enfin, LVMH dispose d’une très bonne qualité de crédit, reflétée par ses deux
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-14#1 : p228 (fait texte : voir la page) ; p237 (fait texte : voir la page) ; p238 (fait texte : voir la page)
- u-lvmh-14#2 : p228 (fait texte : voir la page) ; p237 (fait texte : voir la page) ; p238 (fait texte : voir la page)
- u-lvmh-14#3 : p228 (fait texte : voir la page) ; p237 (fait texte : voir la page) ; p238 (fait texte : voir la page)
- u-lvmh-14#4 : p228 (fait texte : voir la page) ; p237 (fait texte : voir la page) ; p238 (fait texte : voir la page)
- u-lvmh-14#5 : p228 (fait texte : voir la page) ; p237 (fait texte : voir la page) ; p238 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-lvmh-14#1] (requis) Risques critiques : produits ou communication en inadéquation avec l'image des Maisons → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#2] (requis) Environnement géopolitique et économique → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#3] (requis) Environnement → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#4] (requis) Risque de change → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#5] (requis) Gestion du change : stratégie centralisée de couverture, séparation des fonctions, décisions présentées au Comité exécutif et au Comité d'audit → **incorrect**, contexte : oui — L'assistant ne mentionne pas la stratégie centralisée, la séparation des fonctions ou les comités de gouvernance pour la gestion du change.
- [ ] oui [ ] non — affirmation supplémentaire « L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S4] → utile
- [ ] oui [ ] non — affirmation 2 « Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S5] → utile
- [ ] oui [ ] non — affirmation 3 « Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S5] → utile

## 20. u-lvmh-01 (abstention sur question avec réponse, LVMH)

**Question** : Quel est le chiffre d'affaires de LVMH en 2025 et quelle est son évolution par rapport à 2024 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas d'information sur le chiffre d'affaires de LVMH en 2025 ni sur son évolution par rapport à 2024.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 324** (`LVMH-2025-01316`)

```text
(a) Les actifs et passifs destinés à être cédés concernent DFS, en lien avec la signature par LVMH en janvier 2026 de la cession d’une partie des activités.
Le total du bilan consolidé de LVMH à fin décembre 2025 s’élève
à 142,0 milliards d’euros, en baisse de 7,2 milliards d’euros par
rapport au 31 décembre 2024.
Les stocks diminuent de 1,0 milliard d’euros principalement
sous l’effet négatif de la variation des cours de change sur la
période de 1,3 milliard d’euros. Les augmentations de stocks,
en lien avec l’activité, sont de 0,5 milliard d’euros y compris la
variation nette des provisions pour dépréciation. Voir également
les Commentaires sur la variation de trésorerie consolidée.
Les autres actifs courants sont en baisse de 0,2 milliard d’euros
pour s’établir à 13,9 milliards d’euros. L’appréciation de la valeur
de marché des placements financiers pour 0,8 milliard d’euros
et celle des instruments dérivés pour 0,4 milliard d’euros ont
été compensées par la baisse de 0,6 milliard d’euros des créances
fiscales et par celle des créances clients pour 0,4 milliard d’euros.
Les immobilisations incorporelles s’établissent à 41,4 milliards
d’euros, soit une baisse de 5,1 milliards d’euros par rapport à
fin 2024. Cette variation est imputable à l’évolution des cours
de change pour 2,2 milliards d’euros, notamment du fait de
l’évolution de la parité du dollar US contre euro sur la période,
au reclassement de l’enseigne DFS pour 1,5 milliard d’euros, à la
revalorisation des engagements d’achat d’intérêts minoritaires,
```

**[S2] LVMH | pages 334, 335** (`LVMH-2025-01353`)

```text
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
```

**[S3] LVMH | pages 331, 332, 333, 334** (`LVMH-2025-01350`)

```text
distribution.
329
Document d’enregistrement universel 2025
330
Document d’enregistrement universel 2025
COMMENTAIRES SUR LES
RÉSULTATS ET LA SITUATION
FINANCIÈRE DE L’EXERCICE
La société LVMH
Moët Hennessy Louis Vuitton
331
Document d’enregistrement universel 2025
|1.|FAITS SIGNIFICATIFS DE L’EXERCICE|332|
|---|---|---|
|**2.**|**COMMENTAIRES SUR LES COMPTES**|**332**|
|2.1|Commentaires sur le bilan|332|
|2.2|Résultats de la société mère etperspectives d’avenir|333|
|**3.**|**AFFECTATION DU RÉSULTAT**|**333**|
Commentaires sur les résultats et la situation financière DE L’EXERCICE
La société LVMH Moët Hennessy Louis Vuitton
1.
FAITS SIGNIFICATIFS DE L’EXERCICE
Néant.
2.
COMMENTAIRES SUR LES COMPTES
Le bilan, le compte de résultat et l’annexe de la société LVMH Moët Hennessy Louis Vuitton SE (ci‑après « LVMH » ou « la Société »)
arrêtés au 31 décembre 2025 ont été établis conformément aux dispositions légales françaises en vigueur.
2.1
Commentaires sur le bilan
2.1.1
Évolution du portefeuille de titres de participation
2.1.3
Opérations de couverture
La valeur brute du portefeuille de participations s’élève à 53 milliards
d’euros, en hausse de 180 millions d’euros par rapport à 2024.
Cette évolution correspond principalement aux souscriptions,
par LVMH, à des augmentations de capital de filiales à hauteur
de 461,7 millions d’euros.
La société LVMH utilise de façon régulière des instruments
financiers. Cette pratique répond aux besoins de couverture du
```

**[S4] LVMH | pages 334** (`LVMH-2025-01351`)

```text
d’euros, en hausse de 180 millions d’euros par rapport à 2024.
Cette évolution correspond principalement aux souscriptions,
par LVMH, à des augmentations de capital de filiales à hauteur
de 461,7 millions d’euros.
La société LVMH utilise de façon régulière des instruments
financiers. Cette pratique répond aux besoins de couverture du
risque de change ou de taux sur ses actifs ou passifs financiers,
y compris les flux de dividendes à recevoir de participations
étrangères ; chaque instrument utilisé est affecté aux soldes
financiers ou opérations couverts.
Les contreparties des contrats de couverture sont sélectionnées
en fonction de leur notation de crédit, et dans un souci de
diversification.
2.1.4
Capital social
Au 31 décembre 2025, le capital social d’un montant de
149,3 millions d’euros est constitué de 497 686 940 actions
entièrement libérées.
2.1.5
Informations sur les délais de paiement
des fournisseurs et des clients
Un contrat de fiducie a été conclu en juin 2024 entre le Constituant,
la société LVMH SE, le Fiduciaire, la SELARL Robin de Malet
Fiduciaire, les Bénéficiaires, la société Jean Patou SAS et ses
Actionnaires Minoritaires pour une période maximale de 99 ans.
Les Parties se sont engagées, sur le fondement des articles 2011 et
suivants du Code Civil, dans la limite du Patrimoine Fiduciaire,
à employer les Apports Fiduciaires aux fins de souscrire à une
ou plusieurs augmentations de capital à venir de la société
Jean Patou SAS et à détenir les Actifs Fiduciaires en résultant.
Le Constituant est seul redevable des éventuels impôts dus sur le
résultat du Patrimoine Fiduciaire. La Fiducie a été constituée en
```

**[S5] LVMH | pages 86, 87** (`LVMH-2025-00335`)

```text
|(en MWh)|2025|2024 (a)|Évolution<br>2025‑2024 (a)<br>(en %)|
|---|---|---|---|
|Vins et Spiritueux|217 142|240 757|- 10 %|
|Mode et Maroquinerie|640 552|625 580|2 %|
|Parfums et Cosmétiques|131 804|125 395|5 %|
|Montres et Joaillerie|170 170|178 833|- 5 %|
|Distribution sélective|416 703|419 115|- 1 %|
|Autres activités|218 854|227 278|- 4 %|
|**Total**|**1 795 225**|**1 816 957**|**- 1 %**|
Rapport de durabilité
Environnement
Consommation d’énergie par groupe d’activités et par source d’énergie en 2025
(a) Au regard des éliminations, la somme des groupes d’activités n’est pas égale au total.
LVMH n’a pas d’activité dans des secteurs à fort impact climatique et de ce fait ne publie pas d’intensités énergétiques relatives.
Performance énergétique en 2025
(a) Valeur recalculée et évolution à périmètre et méthodologie comparables, par rapport à l’année 2025. L’indicateur inclut désormais la totalité des consommations d’énergie du groupe
ainsi que la part d’énergie bas carbone. La part d’énergie renouvelable calculée en 2024 pour l’année 2024 était égale à 71 %.
2.5
Soutien des principes TCFD (Task Force on Climate‑related Financial Disclosures)
```

**[S6] LVMH | pages 12** (`LVMH-2025-00016`)

```text
culture de l’excellence.
1.2
Position concurrentielle
1.2.1
Champagne
(source : CIVC). La part de marché de LVMH représente ainsi à
22,1 % du total des expéditions, contre 22,6 % en 2024.
En 2025, les expéditions en volume des marques de champagne
de LVMH sont en baisse de 4,3 % par rapport à 2024, tandis
que les expéditions de la région Champagne baissent de 2,2 %
Les expéditions de champagne, pour la totalité de la région Champagne, se répartissent ainsi :
(Source : Comité Interprofessionnel du Vin de Champagne – CIVC).
1.2.2
Cognac
2025, contre 54 % en 2024. La société reste un leader du cognac
et des spiritueux premiums internationaux, aux États-Unis, en
Chine et sur les autres marchés clefs du cognac (Afrique du Sud,
Nigeria, Royaume-Uni… ).
En 2025, les volumes d’expédition de la région de Cognac sont
en baisse de 15,2 % par rapport à 2024 (source : BNIC), tandis
que les expéditions en volume de Hennessy diminuent plus
fortement, de 24,2 %. La part de marché volumes expéditions
départ Cognac de Hennessy est en baisse de 5,7 points à 48 % en
Les expéditions de cognac en nombre de bouteilles hors vrac, pour la profession et pour LVMH, sont les suivantes :
(Source : Bureau National Interprofessionnel du Cognac – BNIC).
10
Document d’enregistrement universel 2025
```

**[S7] LVMH | pages 331, 332, 333** (`LVMH-2025-01349`)

```text
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Plans d’options mis en place par des filiale
7.
PLANS D’OPTIONS MIS EN PLACE PAR DES FILIALES
Néant.
8.
ÉVÉNEMENTS POSTÉRIEURS À LA CLÔTURE
Aucun événement significatif n’est intervenu entre le 31 décembre 2025 et la date d’arrêté des comptes par le Conseil d’administration,
le 27 janvier 2026.
9.
ÉVOLUTIONS RÉCENTES ET PERSPECTIVES
Fort de la grande réactivité de ses équipes, de leur esprit
entrepreneurial et de la bonne répartition entre ses différents
métiers et les zones géographiques où se situent ses clients,
LVMH se fixe l’objectif d’accentuer encore en 2026 son avance
sur le marché mondial du luxe.
Malgré un contexte géopolitique et macroéconomique encore
incertain (voir Facteurs et gestion des risques, §1.2.1), le Groupe reste
confiant et maintiendra une stratégie centrée sur le dévelop­
pement de ses marques, porté par une politique continue
d’innovation et d’investissement ainsi que par une exigence
extrême de qualité de ses produits, de leur désirabilité et de leur
distribution.
329
Document d’enregistrement universel 2025
330
Document d’enregistrement universel 2025
COMMENTAIRES SUR LES
RÉSULTATS ET LA SITUATION
FINANCIÈRE DE L’EXERCICE
La société LVMH
Moët Hennessy Louis Vuitton
331
Document d’enregistrement universel 2025
```

**[S8] LVMH | pages 316** (`LVMH-2025-01281`)

```text
(b) Afin de permettre une meilleure lisibilité des tableaux des ratios d’équité relatifs à LVMH SE et à LVMH Holding, les éléments de calcul concernant Monsieur Antonio Belloni,
Directeur général délégué jusqu’au 18 avril 2024, ont été conservés, bien qu’il n’ait plus été mandataire social en 2025.
314
Document d’enregistrement universel 2025
|Col1|2021|2022|2023|2024|2025|
|---|---|---|---|---|---|
|Critère(s) financier(s)|ROC|ROC|ROC|ROC|ROC|
|Évolution du ratio (en %) par rapport à l’exercice précédent|106,51 %|22,77 %|8,30 %|- 14,17 %|- 9,28 %|
|Évolution annuelle<br>Évolution de la rémunération<br>du Président‑directeur général (en %)|2021<br>- 25,77 %|2022<br>38,60 % (a)|2023<br>- 0,05 %|2024<br>0,01 %|2025<br>0,00 %|
|---|---|---|---|---|---|
|Évolution de la rémunération moyenne des salariés_(en %)_|227,43 %|- 55,84 %|40,18 %|18,62 %|11,78 %|
|Ratio par rapport à la rémunération moyenne des salariés|0,56|1,76|1,26|1,06|0,95|
```

**[S9] LVMH | pages 475** (`LVMH-2025-02070`)

```text
Obligations LVMH
Parmi les obligations émises par LVMH Moët Hennessy Louis Vuitton non échues au 31 décembre 2025, les suivantes font l’objet
d’une cotation sur un marché réglementé.
Obligations cotées à Luxembourg
5.3
Dividende
Il est proposé de distribuer un dividende de 13,00 euros par
action au titre de l’exercice 2025, stable par rapport au dividende
versé au titre de l’exercice 2024.
Sur la base d’un nombre d’actions en circulation de 497 686 940
au 31 décembre 2025, la distribution totale de LVMH Moët
Hennessy Louis Vuitton s’élèvera ainsi à 6 470 millions d’euros
au titre de l’exercice 2025, avant effet de l’auto‑détention.
Historique des dividendes versés au titre des exercices 2021 à 2025
La Société a une politique de distribution de dividende visant
à assurer aux actionnaires une rémunération stable, tout en
les associant à la croissance du Groupe et, le cas échéant, à la
survenance d’événements exceptionnels.
Conformément aux dispositions légales en vigueur en France,
les dividendes et acomptes sur dividendes se prescrivent par
cinq ans au profit de l’État.
(a) Montant proposé à l’Assemblée générale du 23 avril 2026.
(b) Voir Note 16.4 de l’Annexe aux Comptes Consolidés pour plus d’informations sur les
dividendes mis en distribution.
5.4
Évolution du nombre d’actions en circulation
Au cours de l’exercice 2025, 2 654 760 actions ont été annulées. Le nombre d’actions en circulation s’établit donc à 497 686 940 actions
au 31 décembre 2025.
473
Document d’enregistrement universel 2025
```

**[S10] LVMH | pages 144** (`LVMH-2025-00599`)

```text
moyen est calculé en divisant par 12 les effectifs fin de mois, en
ETP, de janvier 2025 à décembre 2025. Ce chiffre est repris dans
les « États financiers – Comptes consolidés », Note 25.2 Charges
par nature.
Comme en 2024, les contrats d’apprentissages et de profession­
nalisation Français sont comptabilisés dans les effectifs. L’effectif
total au 31 décembre 2025 est ainsi de 213 932 collaborateurs
(vs 218 150 en 2024).
Le nombre total de salariés ayant quitté le Groupe au cours
de l’année 2025, hors transferts hors Groupe, s’élève à 49 331,
dont 35 759 départs CDI. Seuls les départs non‑naturels sont
comptabilisés pour les CDD et CHNG.
Il se répartit en 180 957 personnes sous contrat à durée indéterminée
(CDI), 19 350 sous contrat à durée déterminée (CDD) et 11 244 sous
contrats à heures non garanties (CHNG), et 2 380 contrats
d’apprentissages et de professionnalisation. En 2024, cette
répartition était de 185 008 CDI, 19 806 CDD, 10 823 CHNG et
2 513 contrats d’apprentissage et de professionnalisation.
Hors contrats d’apprentissage et de professionnalisation, les
effectifs sont de 211 552 collaborateurs, en diminution de 2 % par
rapport à l’effectif publié de 215 637 au 31 décembre 2024.
Dans les indicateurs d’effectifs sous contrat à durée déterminée
(CDD), sont comptabilisés les collaborateurs de LVMH en Chine
et ses régions ayant selon la législation sociale chinoise un contrat
avec une durée légale mais ne pouvant être pérennisés qu’après
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-01#1 : p4 : « …oaillerie|10 486|10 577|- 1 %|3 %|10 902| |Distribution sélective|18 348|18 262|0 %|4 %|17 885| |Autres activités et éliminations|671|504|-|-|324| |**Total**|**80 807**|**84 683**|**- 5 %**|**- 1 %**|**86 153**| |Résultat opérationnel courant par groupe d‘activités<br>(en millions d‘euros)|2025|2024|2023| |---|---|---|---| |… »
- u-lvmh-01#2 : p4 : « …0 486|10 577|- 1 %|3 %|10 902| |Distribution sélective|18 348|18 262|0 %|4 %|17 885| |Autres activités et éliminations|671|504|-|-|324| |**Total**|**80 807**|**84 683**|**- 5 %**|**- 1 %**|**86 153**| |Résultat opérationnel courant par groupe d‘activités<br>(en millions d‘euros)|2025|2024|2023| |---|---|---|---| |Vins et Spi… »
- u-lvmh-01#3 : p4 : « …niversel 2025 |Variation des ventes par groupe d‘activités<br>(en millions d‘euros et en pourcentage)|2025|2024|Variation 2025‑2024<br>Publiée Organique (a)|Col5|2023| |---|---|---|---|---|---| |Vins et Spiritueux|5 358|5 862|- 9 %|- 5 %|6 602| |Mode et Maroquinerie|37 770|41 060|- 8 %|- 5 %|42 169| |Parfums et Cosmétiq… »
- u-lvmh-01#4 : p4 : « …nt (en millions d’euros) 22 802 19 571 17 755 2023 2024 2025 Boutiques (en nombre) Réseau de boutiques par zone géographique (en nombre, au 31 décembre 2025) 1 255 Europe (a) 6 283 6 307 6 097 1 905 Asie (b) 1 232 États-Unis 539 France 520 Japon 832 Autres marchés 2023 2024 2025 (a) Hors France. (b) Hors Japon. 2 Docu… »

### Correctness

- [ ] oui [ ] non — [u-lvmh-01#1] (requis) Ventes — valeur : 80807 M€ — période : 2025 → **absent**, contexte : non — L'information sur le chiffre d'affaires consolidé de 2025 n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-lvmh-01#2] (optionnel) Ventes — valeur : 84683 M€ — période : 2024 → non jugé (compté absent)
- [ ] oui [ ] non — [u-lvmh-01#3] (requis) Variation publiée — valeur : -5 % — période : 2025 vs 2024 → **absent**, contexte : non — L'information sur la variation publiée du chiffre d'affaires n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-lvmh-01#4] (requis) Variation organique — valeur : -1 % — période : 2025 vs 2024 → **absent**, contexte : non — L'information sur la variation organique du chiffre d'affaires n'est pas présente dans les extraits fournis.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 21. u-saf-03 (abstention sur question avec réponse, Safran)

**Question** : Quel est le montant total des dépenses de recherche et développement de Safran en 2025 ?

**Statut** `abstain`. **Réponse** : aucune affirmation vérifiée dans les extraits cités : réponse non retenue


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 63, 64** (`Safran-2025-00199`)

```text
sécurisées sont motivés par des gains opérationnels ou
économiques majeurs, et sont des moteurs du renouvellement
de la demande et des technologies associées. Safran prépare
Les innovations de Safran dans le domaine des cabines dépassent
le développement classique des équipements aéronautiques
(réduction des coûts et du poids) en améliorant l’expérience des
passagers. Ainsi la connectivité des équipements de la cabine
ouvre la voie à une utilisation plus productive de l’aéronef
(maintenance prédictive pour la disponibilité opérationnelle).
(1)
HRG – Hemispherical Resonator Gyroscope : gyroscope résonnant hémisphérique.
(2)
MEMS – Micro Electro Mechanical Systems : systèmes microélectromécaniques.
(3)
TIC : technologies de l’information et des communications.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
61
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Investissements
1.3.1.2
Dépenses de recherche et développement
◼des dépenses de développement pour 688  millions d’euros
(677 millions d’euros en 2024) ;
Les dépenses totales de recherche et développement (R&D),
dont celles vendues aux clients, s’élèvent à 2  080  millions
d’euros, par rapport à 1 980 millions d’euros en 2024.
◼des
dépenses
de
recherche
et
technologie
(R&T)
autofinancées pour 724 millions d’euros (671 millions d’euros
en 2024) principalement dédiées à la réduction de l’impact
environnemental des produits Safran.
Pour 2025, les dépenses de R&D autofinancées  (1) avant Crédit
```

**[S2] Safran | pages 64** (`Safran-2025-00200`)

```text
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
```

**[S3] Safran | pages 407, 408** (`Safran-2025-01510`)

```text
Elles représentent 1 752  millions d’euros pour l’année 2025, soit
79 % des dépenses du Groupe à comparer à 1 730 millions d’euros
en 2024 (82 % des dépenses du Groupe).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
405
|Col1|Col2|2024|Col4|Col5|2025|Col7|
|---|---|---|---|---|---|---|
|**Activités économiques**|**Activités**<br>**alignées**|**Activités**<br>**éligibles**|**Total**|**Activités**<br>**alignées**|**Activités**<br>**éligibles**|**Total**|
|Montant de chiffre d’affaires_(en millions d’euros)_|0|25 171|27 716|0|28 366|31 189|
|Part de chiffre d’affaires|0 %|91 %|100 %|0 %|91 %|100 %|
|Montant de CapEx (_en millions d’euros)_|42|1 433|1 839|0|2 309|2 986|
|Part de CapEx|2 %|78 %|100 %|0 %|77 %|100 %|
|Montant d'0pEx (_en millions d’euros)_|1|1 730|2 105|0|1 752|2 225|
|Part d'OpEx|0 %|82 %|100 %|0 %|79 %|100 %|
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Environnement
5.1.2.4.5
```

**[S4] Safran | pages 377** (`Safran-2025-01366`)

```text
selon deux sous-catégories pour lesquelles la méthodologie
mise en œuvre est similaire :
◼les émissions directement liées à l’utilisation des produits
vendus ;
◼les émissions indirectement liées à l’utilisation des produits
vendus.
Ces dépenses sont calculées sur la base du réalisé pour l’exercice
de reporting et de l’objectif de part des dépenses de R&T
autofinancées dédiées à l’amélioration de la performance
environnementale de ses produits, soit 75 %, pour le prévisionnel.
Au titre de 2025, ces dépenses représentent 87,7 % des dépenses
de R&T autofinancées totales. Il est à noter que ces dépenses de
R&T ont également des externalités positives, comme la réduction
du bruit par exemple. Les dépenses autofinancées de R&T
dédiées à l’amélioration de la performance environnementale de
ses produits devraient atteindre environ 2,7 milliards d’euros sur
la période 2025-2028.
Conformément à la définition des émissions verrouillées donnée
par la CSRD (cf. E1-1 AR3.b), Safran rapporte les émissions
verrouillées liées aux émissions directement générées par les
produits vendus pendant leur phase d’utilisation donc dans le
domaine de la propulsion (moteurs ou sous-systèmes des moteurs,
et nacelles). Ces émissions s’élèvent à 22  MtCO2eq en 2025
(cf. § 5.1.2.1.6. pour plus d’informations sur la méthodologie de calcul).
De plus, environ 45 % du portefeuille de Safran Corporate Ventures
est axé sur la décarbonation.
(1)
```

**[S5] Safran | pages 64, 65** (`Safran-2025-00203`)

```text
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
```

**[S6] Safran | pages 373, 374** (`Safran-2025-01346`)

```text
2050 » pour l’aviation civile mondiale.
durable (Sustainable Aviation Fuel – SAF) qui est incorporé
dans le kérosène utilisé pour les essais de réception de
moteurs d’avions et d’hélicoptères réalisés sur les sites de
Safran Aircraft Engines à Villaroche et de Safran Helicopter
Engines à Bordes et Tarnos en France. En 2025, ces achats se
sont élevés à plus de 4,7  millions de litres de  SAF, ce qui
représente 35,4  % d’incorporation en France en ligne avec
l'objectif initial fixé à 35  %. En 2026, Safran prévoit de
maintenir ce pourcentage d’incorporation de SAF en France
et d’étendre progressivement le recours au SAF pour les
essais sur le site de Safran Aero Boosters en Belgique.
(1)
Les dépenses de R&T autofinancées correspondent aux dépenses brutes de recherche et technologie comptabilisées en charges, diminuées des produits
comptabilisés au titre des financements clients et subventions (hors crédit d'impôt recherche).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
371
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Environnement
Safran contribue également à l’amélioration de l’efficacité des
futurs aéronefs à travers l’allègement des différents équipements
de l’avion grâce notamment à l’utilisation de nouveaux matériaux
(composite, céramique, etc.) et au recours à la fabrication additive.
L’atteinte de l’objectif de réduction des émissions directement
et indirectement liées à l’utilisation de ses produits vendus de
42,5  % par siège-kilomètre disponible d'ici 2035 par rapport à
```

**[S7] Safran | pages 280, 281** (`Safran-2025-01024`)

```text
Des retraitements sur la présentation du bilan et du compte de
résultat 2024 ont néanmoins été effectués pour tenir compte du
nouveau format de présentation des états financiers. Ces
retraitements portent notamment sur le reclassement des transferts
de charges 2024 dans le poste «  Reprises sur amortissements,
dépréciations et provisions ».
◼les plus ou-moins-values résultant des opérations sur actions
propres effectuées dans le cadre du contrat de liquidité sont
désormais présentées en résultat financier à hauteur de
10 millions d’euros en 2025 (produit de 4 millions d’euros en
résultat exceptionnel en 2024).
278
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
NOTE 3
IMMOBILISATIONS INCORPORELLES
Les immobilisations incorporelles sont inscrites au bilan à leur coût d’acquisition, y compris frais d’acquisition.
La durée d’amortissement des immobilisations incorporelles est fonction de la durée d’utilité attendue de ces actifs, selon le
mode linéaire.
Les brevets et licences sont amortis sur leur durée de protection juridique ou sur leur durée effective d'utilisation si elle est plus brève.
Les solutions informatiques sont comptabilisées à leur coût d'acquisition, augmenté des coûts de développement nécessaires à
leur mise en œuvre. Elles sont amorties linéairement sur une durée d’un à huit ans.
Les dépenses de recherche et de développement sont enregistrées en charges de l’exercice au cours duquel elles ont été encourues.
Si, à la clôture des comptes, il existe un indice de perte de valeur, la Société effectue un test de dépréciation. Les indices retenus
```

**[S8] Safran | pages 406** (`Safran-2025-01501`)

```text
Montant excluant les ajustements IFRS 3 liés aux opérations 2023 (15 millions d’euros).
(3)
Montant excluant les cessions (10 millions d'euros).
(4)
Montant excluant les cessions (2 millions d'euros).
Indicateur OpEx (dépenses d’exploitation)
Les CapEx éligibles (numérateur) intègrent les investissements
rattachés à l’activité principale de fabrication d’aéronefs (3.21)
du Groupe dont les dépenses de R&D immobilisées sur les
programmes.
Conformément au règlement Taxonomie, le dénominateur des
OpEx intègre les dépenses de R&T, la R&D passée en charge, les
coûts de rénovation des bâtiments, les frais de maintenance
ainsi que les dépenses d’entretien liés aux actifs.
Les dépenses d’entretien et la R&D passées en charge sont
affectées selon une méthode similaire à celle des CapEx.
En cas d’utilisation d’investissements par plusieurs programmes
avions, les montants de CapEx ont été affectés à chaque
programme à l’aide de clés d’allocation dans les systèmes
d’information financiers et comptables des sociétés.
Concernant la R&T, le Groupe a défini 43 feuilles de route sur ses
projets. La part des projets éligibles a été identifiée à la lecture
de chaque fiche et de chaque projet.
Le dénominateur des OpEx s’élève à 2 225  millions d’euros au
31 décembre 2025.
404
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S9] Safran | pages 15, 16** (`Safran-2025-00025`)

```text
• Dividende 2025 (payé en 2026) : 3,35 €/action*
ÉTATS
• 2,2 Mds€ (charge d’impôt courant
et impôts de production 2025)
• Le meilleur de la technologie mondiale au service
de la souveraineté nationale, européenne
et des alliés, et de la dissuasion nucléaire française
INVESTISSEMENTS POUR
LA CROISSANCE FUTURE
• 4,5 % du chiffre d’affaires consacrés
à la R&D autoﬁ nancée en 2025
• 88 % des dépenses de R&T autoﬁ nancées
consacrées à l’efﬁ cacité environnementale
•1,2 Md€ d’investissements corporels
* Soumis à l’approbation des actionnaires
lors de l’assemblée générale du 21 mai 2026.
(1) TSR (Total Shareholder Return) : rendement total de l’action.
Décarbonation
de l’aviation
Dynamique du marché
de la défense/souveraineté
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
13
Ambitions finance
INTRODUCTION
Ambitions finance
AMBITIONS FINANCE
Nos chiffres clés 2025
Performance
de l’action Safran
du 01 janvier 2025 au 13 mars 2026
70
31 329 M€
60
SAFRAN
304,40€ / +44 %
Chiffre d’affaires
+14,7 % par rapport à 2024
50
40
30
Résultat opérationnel courant.
Marge en hausse de 1,5 point
à 16,6 % du chiffre d’affaires
20
CAC 40
7 911,53 pts / +7 %
5 197 M€
10
-
0
-10
3 921 M€
Cash-flow libre en hausse
de 23 % par rapport à 2024
31/12/25
31/12/24
31/01/25
31/10/25
30/11/25
31/01/26
31/07/25
31/05/25
31/03/25
13/03/26
31/08/25
29/02/25
```

**[S10] Safran | pages 357, 358** (`Safran-2025-01271`)

```text
FOURNISSEURS
• 17,6 Mds€ (achats 2025)
• Label relations fournisseurs et achats responsables
ACTIONNAIRES
• TSR (1) 2005-2025 : + 15,5 % par an
• Dividende 2025 (payé en 2026) : 3,35 €/action*
ÉTATS
• 2,2 Mds€ (charge d’impôt courant
et impôts de production 2025)
• Le meilleur de la technologie mondiale au service
de la souveraineté nationale, européenne
et des alliés, et de la dissuasion nucléaire française
INVESTISSEMENTS POUR
LA CROISSANCE FUTURE
• 4,5 % du chiffre d’affaires consacrés
à la R&D autoﬁ nancée en 2025
• 88 % des dépenses de R&T autoﬁ nancées
consacrées à l’efﬁ cacité environnementale
•1,2 Md€ d’investissements corporels
* Soumis à l’approbation des actionnaires
lors de l’assemblée générale du 21 mai 2026.
(1) TSR (Total Shareholder Return) : rendement total de l’action.
Décarbonation
de l’aviation
Dynamique du marché
de la défense/souveraineté
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
355
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Informations générales à publier (ESRS 2)
La politique RSE
pour ambition d’être un levier de la stratégie du Groupe et
de  son modèle d’affaires avec pour objectif d’allier rentabilité
et responsabilité.
Portée au plus haut niveau, la politique RSE résulte d’un travail
collectif avec ses parties prenantes et reflète la raison d’être de
Safran  (1). Cette politique a été mise à jour en 2024, avec des
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-03#1 : p64 : « …pôt recherche). 62 SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 |(en millions d’euros)|2024|2025|Variation| |---|---|---|---| |**R&D totale**|**(1 980)**|**(2 080)**|**(100)**| |Part des dépenses vendues aux clients|632|668|36| |**Dépenses de R&D**|**(1 348)**|**(1 412)**|**(64)**| |_En % du chiffre d’affaires_|_4,9 %_|_… »
- u-saf-03#2 : p64 : « …euros en 2024) ; Les dépenses totales de recherche et développement (R&D), dont celles vendues aux clients, s’élèvent à 2 080 millions d’euros, par rapport à 1 980 millions d’euros en 2024. ◼des dépenses de recherche et technologie (R&T) autofinancées pour 724 millions d’euros (671 millions d’euros en 2024) principa… »

### Correctness

- [ ] oui [ ] non — [u-saf-03#1] (requis) Dépenses totales de R&D (y compris celles vendues aux clients) de 2 080 M€ — valeur : 2080 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni la valeur demandée bien qu'elle soit présente dans les extraits.
- [ ] oui [ ] non — [u-saf-03#2] (optionnel) Contre 1 980 M€ en 2024 — valeur : 1980 M€ — période : 2024 → **absent**, contexte : oui — L'assistant a déclaré une abstention.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 22. u-sch-20 (abstention sur question avec réponse, Schneider Electric)

**Question** : Quelle différence existe-t-il entre les résultats financiers de Schneider Electric présentés dans les comptes sociaux et ceux présentés dans les comptes consolidés en 2025, notamment concernant le résultat d’exploitation et le résultat financier ?

**Statut** `abstain`. **Réponse** : Les extraits fournis contiennent les informations sur les comptes sociaux de Schneider Electric (notamment le résultat d'exploitation de 421 millions d'euros en 2025), mais ne fournissent pas les chiffres correspondants du résultat d'exploitation ni du résultat financier issus des comptes consolidés pour la même période.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 582, 583** (`Schneider_Electric-2025-02509`)

```text
|Résultat après impôts, amortissements et provisions|5,10|0,95|4,48|3,05|2,63|
|Dividende attribué à chaque action(net)|4,20(2)|3,90|3,50|3,15|2,90|
|**PERSONNEL**||||||
|Effectif moyen des salariés employés pendant l’exercice|4|4|4|3|1|
|Montant de la masse salariale de l’exercice (en millions<br>d’euros)|5|6|14|1|1|
|Montant des sommes versées au titre des avantages<br>sociaux de l’exercice (Sécurité sociale, œuvres sociales,<br>etc.) (en millions d’euros)|8|5|1|1|1|
C O M P T E S
6.7 Extrait du rapport annuel d’activité
au 31 décembre 2025
En 2025, le résultat d’exploitation de Schneider Electric SE est un bénéfice de 421 millions d’euros, contre un bénéfice de 407 millions
d’euros pour l’exercice précédent.
Les produits d’intérêts nets des charges d’intérêts s’élèvent à (18) millions d'euros contre 111 millions d'euros pour l’exercice précédent.
Le résultat courant avant impôts s’élève à 2 893 millions d’euros en 2025, contre 513 millions d’euros en 2024. La variation s’explique
principalement par le produit des dividendes en provenance de Schneider Electric Industries SAS de 2 501 millions d’euros qui ont été
versés en 2025, compensé partiellement par une augmentation des charges financières de 92 millions d’euros, par une variation négative
```

**[S2] Schneider Electric | pages 583, 584, 585** (`Schneider_Electric-2025-02510`)

```text
Le résultat courant avant impôts s’élève à 2 893 millions d’euros en 2025, contre 513 millions d’euros en 2024. La variation s’explique
principalement par le produit des dividendes en provenance de Schneider Electric Industries SAS de 2 501 millions d’euros qui ont été
versés en 2025, compensé partiellement par une augmentation des charges financières de 92 millions d’euros, par une variation négative
de 43 millions d’euros des produits financiers (hors dividendes) et par une augmentation de 15 millions d’euros des produits
de redevances de la marque Schneider Electric.
Le résultat net de l’exercice 2025 s’élève à 2 944 millions d’euros, contre 545 millions d’euros en 2024. Les capitaux propres s’élèvent au
31 décembre 2025 à 8 297 millions d’euros, contre 7 274 millions d’euros au 31 décembre 2024, prenant en compte le bénéfice 2025 ainsi
que les variations résultant de la distribution de dividendes aux actionnaires pour 2 191 millions d’euros.
R I
C H 6 – C O M P T E S S O C I A U X
C H 1
C H 2
C H 3
C H 4
C H 5
C H 7
C H 8
C H 9
583
se.com
Schneider Electric
Chapitre 7 – Informations sur la Société et son capital
Confiance
E N
Transparence
584
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
I N F O R M A T I O N S A C T I O N N A I R E S
I N F O R M A T I O N S A C T I O N N A I R E S
R I
Informations sur la
Société et son capital
07.
C H 7 – I N F O R M A T I O N S
```

**[S3] Schneider Electric | pages 555, 556** (`Schneider_Electric-2025-02423`)

```text
La part attribuable aux actionnaires minoritaires dans le résultat net de l’année 2025 s’élève à 188 millions d’euros contre 170 millions
d’euros en 2024. Les principaux contributeurs sont les actionnaires minoritaires des filiales chinoises et indiennes du Groupe.
Résultat net (part attribuable aux actionnaires de la société mère)
Le résultat net (part attribuable aux actionnaires de la société mère) s’élève à 4 163 millions d’euros en 2025 contre 4 269 millions d’euros
en 2024.
Résultat net par action
Le résultat net par action est de 7,41 euros en 2025, contre 7,61 euros en 2024.
555
se.com
Schneider Electric
Chapitre 5 – Comptes consolidés au 31 décembre 2025
5.7 Extrait du rapport annuel d’activité au 31 décembre 2025
Commentaires sur le tableau des ﬂux de trésorerie consolidés
Le tableau des ﬂux de trésorerie se présente comme suit pour 2025 et 2024 :
556
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|(en millions d'euros)|Note|2025|2024|
|---|---|---|---|
|**Résultat net**||**4 351**|**4 439**|
|Quote-part de résultat des sociétés mises en équivalence|14|(14)|(17)|
|Dépréciation des participations dans les entreprises associées et coentreprises|14|388|220|
|Produits et charges n'ayant pas entraîné de ﬂux de trésorerie :||||
|Amortissements des immobilisations corporelles|13|871|822|
|Amortissements des immobilisations incorporelles|12|781|716|
```

**[S4] Schneider Electric | pages 575, 576** (`Schneider_Electric-2025-02489`)

```text
|Répartition des effectifs par catégorie|Effectif moyen employé pendant|
|---|---|
|Catégorie|Effectif moyen employé pendant<br>l’exercice|
|Cadres et ingénieurs|4|
|**TOTAL**|**4**|
Chapitre 6 – Comptes sociaux
6.3 Annexes aux comptes sociaux
Les principales caractéristiques des plans au 31 décembre 2025 sont les suivantes :
Dans le cadre des plans d’actions de performance, Schneider Electric SE n’a créé aucune action en 2025 mais a distribué des actions
propres.
21.4 – Comptes consolidés
Schneider Electric SE est la tête de consolidation de son Groupe et présente de ce fait des comptes consolidés sous sa seule
dénomination.
21.5 – Éléments post-clôture
Néant
576
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Col1|LTIP 2022|LTIP 2023|LTIP 2024|LTIP 2025|Col6|
|---|---|---|---|---|---|
|N° du plan|40 & 41|42|44 & 45|46 & 47||
||41bis|42bis & 43|45bis|47bis||
||41ter|42ter|44bis & 45ter|47ter||
|||42quater||||
|Date de l'Assemblée Générale des actionnaires|25/04/2019|05/05/2022|05/05/2022|05/05/2022||
||05/05/2022|05/05/2022|05/05/2022|05/05/2022||
||05/05/2022|05/05/2022|05/05/2022|05/05/2022||
|||05/05/2022||||
```

**[S5] Schneider Electric | pages 546** (`Schneider_Electric-2025-02382`)

```text
comptes sur les comptes consolidés
Exercice clos le 31 décembre 2025
À l’assemblée générale de la société Schneider Electric S.E.,
Opinion
En exécution de la mission qui nous a été confiée par votre assemblée générale, nous avons effectué l’audit des comptes consolidés de la
société Schneider Electric S.E. relatifs à l’exercice clos le 31 décembre 2025, tels qu’ils sont joints au présent rapport.
Nous certifions que les comptes consolidés sont, au regard du référentiel IFRS tel qu’adopté dans l’Union européenne, réguliers et
sincères et donnent une image fidèle du résultat des opérations de l’exercice écoulé ainsi que de la situation financière et du patrimoine, à
la fin de l’exercice, de l’ensemble constitué par les personnes et entités comprises dans la consolidation.
L’opinion formulée ci-dessus est cohérente avec le contenu de notre rapport au Comité d’audit et des risques.
Fondement de l’opinion
Référentiel d’audit
Nous avons effectué notre audit selon les normes d’exercice professionnel applicables en France. Nous estimons que les éléments que
nous avons collectés sont suffisants et appropriés pour fonder notre opinion.
Les responsabilités qui nous incombent en vertu de ces normes sont indiquées dans la partie « Responsabilités des commissaires aux
comptes relatives à l’audit des comptes consolidés » du présent rapport.
Indépendance
Nous avons réalisé notre mission d’audit dans le respect des règles d’indépendance prévues par le code de commerce et par le code de
déontologie de la profession de commissaire aux comptes sur la période du 1er janvier 2025 à la date d’émission de notre rapport, et
```

**[S6] Schneider Electric | pages 573** (`Schneider_Electric-2025-02479`)

```text
La majorité de ce poste, concerne les redevances de marques facturées aux sociétés du Groupe pour 552 millions d’euros. La facturation
est faite selon un pourcentage du chiffre d’affaires de chaque société, effectué sous le nom de la marque Schneider Electric ou sous des
marques associées.
Note 14 Autres achats et charges externes
Ce poste comprend principalement les charges inhérentes à la gestion de la marque Schneider Electric.
Note 15 Résultat financier
R I
C H 6 – C O M P T E S S O C I A U X
C H 1
C H 2
C H 3
C H 4
C H 5
C H 7
C H 8
C H 9
Au 31 décembre 2025, le montant des dividendes reçus est de 2,5 milliards d’euros et est composé majoritairement des dividendes versés
par Schneider Electric Industries SAS. En 2024, cette dernière n’avait pas versé de dividende.
Du fait du nouveau règlement comptable, les produits et charges liés aux plans d'actions de performance sont présentés en résultat
financier pour 2025. Ils étaient présentés en résultat exceptionnel précédemment (cf. note Changement de méthode en 6.3.2).
Note 16 Résultat exceptionnel
Du fait du nouveau règlement comptable, aucun résultat exceptionnel n'a été comptabilisé sur l'exercice 2025 (cf. note Changement de
méthode en 6.3.2).
573
se.com
Schneider Electric
```

**[S7] Schneider Electric | pages 606, 607** (`Schneider_Electric-2025-02590`)

```text
charges non déductibles des bénéfices assujettis à l’impôt sur les sociétés s’élevant à 10 528 euros ainsi que le montant de l’impôt
théorique supporté en raison de ces charges s’élevant à 2 719 euros.
Texte de la deuxième résolution
(Approbation des comptes consolidés de l’exercice 2025)
L’Assemblée générale, statuant aux conditions de quorum et de majorité requises pour les assemblées générales ordinaires,
connaissance prise des rapports du Conseil d’administration et des commissaires aux comptes, approuve les comptes consolidés de
l’exercice 2025 tels qu’ils lui sont présentés ainsi que les opérations traduites dans ces comptes ou résumées dans ces rapports.
(1) Ce montant est calculé sur la base du nombre d’actions donnant droit au dividende au 31 décembre 2025 et pourrait en conséquence évoluer dans le cas où ce
nombre varierait entre le 1er janvier 2026 et la date de mise en paiement du dividende.
606
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
I N F O R M A T I O N S A C T I O N N A I R E S
Texte de la troisième résolution
(Affectation du résultat de l’exercice et fixation du dividende)
L’Assemblée générale, statuant aux conditions de quorum et de majorité requises pour les assemblées générales ordinaires, constate que
l’exercice clos le 31 décembre 2025 se solde par un bénéfice net de 2 944 031 326,28 euros et, compte tenu du report à nouveau nul,
que le bénéfice distribuable s’élève à 2 944 031 326,28 euros.
Sur proposition du Conseil d’administration, l’Assemblée générale décide :
```

**[S8] Schneider Electric | pages 573** (`Schneider_Electric-2025-02480`)

```text
financier pour 2025. Ils étaient présentés en résultat exceptionnel précédemment (cf. note Changement de méthode en 6.3.2).
Note 16 Résultat exceptionnel
Du fait du nouveau règlement comptable, aucun résultat exceptionnel n'a été comptabilisé sur l'exercice 2025 (cf. note Changement de
méthode en 6.3.2).
573
se.com
Schneider Electric
|(en millions d’euros)|Montant brut|À 1 an au plus|À plus de 1 an et<br>5 ans au plus|À plus de 5 ans|
|---|---|---|---|---|
|Emprunts obligataires convertibles|2 154|4|650|1 500|
|Autres emprunts obligataires|14 155|1 005|7 650|5 500|
|Emprunts et dettes auprès des établissements de crédit|500|500|-|-|
|Emprunts et dettes financières diverses|1 363|1 321|42|-|
|Dettes fournisseurs et comptes rattachés|34|34|-|-|
|Dettes fiscales et sociales|308|308|-|-|
|Produits constatés d’avance|8|4|-|4|
|**TOTAL**|**18** **522**|**3** **176**|**8** **342**|**7** **004**|
```

**[S9] Schneider Electric | pages 497, 498** (`Schneider_Electric-2025-02169`)

```text
|Rachat des parts des<br>actionnaires minoritaires de SEIPL|-|-|-|(5 053)|-|(5 053)|(519)|**(5 572)**|
|Autres|-|-|-|(4)|-|(4)|2|**(2)**|
|**31/12/2025**|**577 123**|**2 308**|**2 844**|**21 315**|**(2 268)**|**24 199**|**256**|**24 455**|
Chapitre 5 – Comptes consolidés au 31 décembre 2025
5.5 Annexes aux comptes consolidés
5.5 Annexes aux comptes consolidés
Table des matières
Note
Note
Tous les montants sont en millions d’euros sauf indications contraires.
L’annexe fait partie intégrante des états financiers consolidés.
Les comptes consolidés du Groupe Schneider Electric pour l'exercice clos le 31 décembre 2025 ont été arrêtés par le Conseil
d’Administration le 25 février 2026. Ils seront soumis à l’approbation des actionnaires lors de l’Assemblée Générale Ordinaire du 7 mai 2026.
498
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|1|Base d’établissement des états financiers|499|16|Stocks|519|
|---|---|---|---|---|---|
|**2**|Évolution du périmètre de consolidation|502|**17**|Clients et créances d’exploitation|519|
|**3**|Chiffre d'affaires et backlog|504|**18**|Autres créances et charges constatées d’avance|521|
```

**[S10] Schneider Electric | pages 520** (`Schneider_Electric-2025-02271`)

```text
Chapitre 5 – Comptes consolidés au 31 décembre 2025
5.5 Annexes aux comptes consolidés
Les cessions sans recours de créances clients ont conduit à la déconsolidation de ces créances pour un montant de 345 millions d’euros
au 31 décembre 2025, contre 343 millions d’euros au 31 décembre 2024. La quasi-totalité des risques et avantages a été transférée.
Les créances clients résultent des ventes aux clients finaux, lesquels sont géographiquement et économiquement largement répartis. En
conséquence, le Groupe estime qu’il n’existe pas de concentration majeure du risque de crédit.
Par ailleurs, le Groupe applique une politique de prévention du risque client, notamment par un recours important à l’assurance-crédit et à
d’autres formes de garantie applicables au poste client.
Le tableau ci-après présente de manière synthétique les variations des provisions pour dépréciation des créances à court et long termes :
Les actifs et passifs sur contrat, respectivement reportés en « Clients et créances d’exploitation » et en « Fournisseurs et dettes
d’exploitation », sont détaillés ci-dessous :
La hausse des actifs sur contrat est liée à l'augmentation de l’activité sur les contrats à long terme, notamment des centres de données,
pour lesquels les jalons de facturation n’ont pas encore été atteints. L’augmentation des passifs sur contrat est liée à de nouveaux contrats
signés en 2025 avec d’importantes avances reçues, supérieures au chiffre d’affaires comptabilisé au 31 décembre 2025, notamment sur
des contrats de centres de données.
520
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-20#1 : p562 : « …|5| |Dotations aux provisions||1|1| |Autres charges||4|3| |**Total des charges d'exploitation (II)**||**128**|**128**| |**Résultat d’exploitation (I - II)**||**421**|**407**| |**Produits financiers**|||| |De participation(2)||2 502|2| |D'autres valeurs mobilières et créances de l'actif immobilisé(2)||82|-| |Autres intérêt… »
- u-sch-20#2 : p494 : « …141)| |**EBITA ****||**7 156**|**6 855**| |Amortissements et dépréciations des incorporels liés aux acquisitions|6|(457)|(406)| |**Résultat d'exploitation**||**6 699**|**6 449**| |Produits de trésorerie et d'équivalents de trésorerie||152|174| |Coût de l'endettement financier brut||(473)|(435)| |**Coût de la dette financièr… »
- u-sch-20#3 : p494 (valeur non localisée automatiquement) ; p562 (valeur non localisée automatiquement)
- u-sch-20#4 : p562 : « …des charges d'exploitation (II)**||**128**|**128**| |**Résultat d’exploitation (I - II)**||**421**|**407**| |**Produits financiers**|||| |De participation(2)||2 502|2| |D'autres valeurs mobilières et créances de l'actif immobilisé(2)||82|-| |Autres intérêts et produits assimilés(2)||366|583| |Reprises sur dépréciations et… »
- u-sch-20#5 : p494 : « …ut||(473)|(435)| |**Coût de la dette financière nette**||**(321)**|**(261)**| |Autres produits et charges financiers|8|(198)|(148)| |**Résultat financier**||**(519)**|**(409)**| |**Résultat des activités poursuivies avant impôts**||**6 180**|**6 040**| |Impôts sur les sociétés|9|(1 455)|(1 398)| |Quote-part de résultat de… »
- u-sch-20#6 : p494 (fait texte : voir la page) ; p562 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-sch-20#1] (requis) Résultat d'exploitation, comptes sociaux de Schneider Electric SE — valeur : 421 M€ — période : 2025 ; périmètre : comptes sociaux → **correct**, contexte : oui — L'assistant mentionne correctement le résultat d'exploitation des comptes sociaux de 421 millions d'euros.
- [ ] oui [ ] non — [u-sch-20#2] (requis) Résultat d'exploitation, comptes consolidés — valeur : 6699 M€ — période : 2025 ; périmètre : comptes consolidés → **absent**, contexte : non — L'assistant indique ne pas avoir trouvé le résultat d'exploitation consolidé dans les extraits.
- [ ] oui [ ] non — [u-sch-20#3] (requis) Résultat financier, comptes sociaux — valeur : 2472 M€ — période : 2025 ; périmètre : comptes sociaux → **absent**, contexte : oui — L'assistant ne mentionne pas le résultat financier des comptes sociaux.
- [ ] oui [ ] non — [u-sch-20#4] (optionnel) Dividendes reçus des filiales, comptes sociaux — valeur : 2502 M€ — période : 2025 ; périmètre : comptes sociaux → non jugé (compté absent)
- [ ] oui [ ] non — [u-sch-20#5] (requis) Résultat financier, comptes consolidés — valeur : -519 M€ — période : 2025 ; périmètre : comptes consolidés → **absent**, contexte : non — L'assistant indique ne pas avoir trouvé le résultat financier consolidé dans les extraits.
- [ ] oui [ ] non — [u-sch-20#6] (optionnel) Périmètres différents : société mère holding contre groupe → non jugé (compté absent)

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 23. u-tte-06 (abstention sur question avec réponse, TotalEnergies)

**Question** : Comment a évolué le chiffre d’affaires consolidé de TotalEnergies entre 2023 et 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas le chiffre d'affaires consolidé global de TotalEnergies pour les années 2023 à 2025 (seulement des chiffres d'affaires partiels par zone géographique pour 2023 dans le tableau S10, ou des chiffres d'affaires commerciaux hors taxes pour des entités spécifiques).


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 6, 7** (`TotalEnergies-2025-00013`)

```text
(b) Sur la base de la définition de l’actionnariat salarié au sens de l’article L. 225-102 du Code de commerce et de l’article 11 alinéa 6 des statuts de la Société.
6
TotalEnergies — Document d’enregistrement universel 2025
Présentation de la Compagnie – Rapport intégré
TotalEnergies, en un coup d’œil
1
Nos chiffres clés 2025
Indicateurs financiers(1)
15,6 G$
13,6%
12,6%
27,8 G$
Résultat net ajusté
(part TotalEnergies)
Rentabilité
des capitaux
propres (ROE)
Rentabilité des
capitaux employés
moyens (ROACE)
Marge brute
d’autofinancement
(CFFO)
13,1 G$
Résultat net
(part TotalEnergies)
3,40 €
14,7%
17,1 G$
26,4 $/b
Ratio
d’endettement(3)
Dividende par action
au titre de l’exercice
2025(2)
Point mort cash
organique
avant dividende
Investissements
nets (~3,5 G$
dans les énergies
bas carbone,
essentiellement
dans l’électricité)
Indicateurs extra-financiers
Émissions de méthane des installations opérées
(vs 2020)
Émissions de gaz à effet de serre (GES) Scope 1+2
des installations opérées (Mt CO2 e)
-47%
-55%
-65%
35
35
34,3
33,1
2023
2024
2025
2023
2024
2025
Taux de fréquence des accidents déclarés
Intensité carbone cycle de vie des produits énergétiques
vendus (vs 2015)
-16,5%
-18,6%
-13%
0,63
0,55
0,47
2023
2024
2025
2023
2024
2025
Part des femmes parmi les cadres dirigeants
Part d’internationaux parmi les cadres dirigeants
28,3%
37,7%
29,5%
30,2%
38,6%
37,7%
2023
```

**[S2] TotalEnergies | pages 494, 495** (`TotalEnergies-2025-02508`)

```text
de dollars au 31 décembre 2025 (234 millions de dollars au
31 décembre 2024 et 234 millions de dollars au 31 décembre 2023) au
titre du complément d’impôt sur les sociétés à acquitter sur les réserves
réglementées afin qu’elles deviennent distribuables.
494
TotalEnergies — Document d’enregistrement universel 2025
|Exercices|2025|2024|2023|
|---|---|---|---|
|Date de l’ACRS|10 juin 2025|6 juin 2024|7 juin 2023|
|En vertu de|22e résolution de l’AGE|16e résolution de l’AGE|22e résolution de l’AGE|
||du 24 mai 2024|du 26 mai 2023|du 25 mai 2022|
|**Souscriptions**||||
|Nombre d’actions souscrites|10 572 824|10 251 337|7 760 062|
|Prix de souscription|42,50 euros|46,90 euros|45,60 euros|
|**Abondement immédiat**||||
|Nombre d’actions attribuées|576 229|581 850|242 093|
|Au 31 décembre|2025|2024|2023|
|---|---|---|---|
|Nombre d’actions autodétenues par TotalEnergies SE|63 702 529|149 529 818|60 543 213|
|Pourcentage du capital social|2,89%|6,24%|2,51%|
Comptes consolidés
Capitaux propres et paiements en actions
8
Résultat net par action
Principes comptables
Le résultat net par action correspond au rapport entre le résultat net
```

**[S3] TotalEnergies | pages 475** (`TotalEnergies-2025-02422`)

```text
Les effectifs 2025 consacrés à cette activité de recherche et
développement sont de 3 778 personnes (3 715 personnes en 2024 et
3 687 personnes en 2023).
Les frais de recherche et développement encourus par TotalEnergies au
cours de l’exercice 2025 et comptabilisés en charges d’exploitation (hors
amortissements) s’élèvent à 810 millions de dollars (805 millions de
dollars en 2024 et 774 millions de dollars en 2023), soit 0,40% du chiffre
d’affaires.
5.3
Amortissements et dépréciations des immobilisations corporelles et droits miniers
Les dotations aux amortissements et dépréciations des immobilisations corporelles et droits miniers se ventilent comme suit :
TotalEnergies — Document d’enregistrement universel 2025 475
```

**[S4] TotalEnergies | pages 248** (`TotalEnergies-2025-01225`)

```text
– Résultat Opérationnel Net ajusté à 2,22 G$ (+2% sur un an) ;
Les analystes soulignent la cohérence de la stratégie de
TotalEnergies en mettant en avant la croissance générée par son
portefeuille de projets, la singularité de sa croissance rentable dans la
transition et la profitabilité qui en résulte.
– CFFO à 2,56 G$ (stable par rapport à 2024) ;
– le secteur Integrated Power affiche un ROACE à 9,7% sur
l’année.
UBS, dans sa revue du 23 septembre 2025, place la Compagnie en
tête d’un nombre élargi de pairs européens en matière de croissance
apportée par les projets en cours de développement, à horizon 2030.
Rothschild & Co Redburn reconnait, dans sa recherche du 30 octobre
2025, le caractère « unique [de TotalEnergies] parmi ses pairs, par sa
capacité à offrir de la croissance jusqu’à la fin de la décennie, alors
que la majorité de ses pairs ont commencé à réduire leurs
investissements dans les énergies renouvelables et l’électricité,
TotalEnergies a développé avec succès un secteur Integrated Power
profitable qui diversifie sa valorisation future. »
Cette transition s’accompagne d’une croissance du free cash-flow
organique en tête par rapport à ses pairs.
TotalEnergies a par ailleurs accéléré sa stratégie d’intégration gaz-
électricité
en
Europe
à
travers
une
opération
majeure
d’acquisition avec la signature d’un accord avec EPH pour l’acquisition
de 50% d’un portefeuille de plus de 14 GW de capacités brutes
d’actifs de production flexible en opération ou en construction,
comprenant principalement des centrales à gaz, à biomasse et des
batteries, représentant une production nette d’électricité additionnelle
```

**[S5] TotalEnergies | pages 636** (`TotalEnergies-2025-03201`)

```text
(b) Y compris les collaborateurs en congé de fin de carrière ou en préretraite (Dispenses d’activité : 201 personnes en 2021, 217 personnes en 2022, 152 personnes en 2023,
41 personnes en 2024 et 27 personnes en 2025).
10.4.3 Proposition d’aﬀectation du résultat 2025
636
TotalEnergies — Document d’enregistrement universel 2025
|10.4.2 Autres informations sur cinq ans Capital en fin d’exercice (en millions d’euros)|2025|2024|2023|2022|2021|
|---|---|---|---|---|---|
|Capital en ﬁn d’exercice _(en millions d’euros)_|2025|2024|2023|2022|2021|
|Capital social|5 516|5 994|6 031|6 548|6 601|
|Nombre d’actions ordinaires existantes|2 206 585 543|2 397 679 661|2 412 251 835|2 619 131 285|2 640 429 329|
|Nombre d’actions futures à créer :||||||
|– options de souscription d’actions|–|–|–|–|–|
|||||||
|Opérations et résultats de l’exercice_(en millions d’euros)_|2025|2024|2023|2022|2021|
|Chiffre d’affaires commercial hors taxes|1 903|3 925|4 343|5 011|2 508|
|Provisions pour participation et intéressement des salariés||||||
|au titre de l’exercice|41|33|37|38|36|
```

**[S6] TotalEnergies | pages 348** (`TotalEnergies-2025-01734`)

```text
biomasse, ont été considérées comme nulles ou non-matérielles ;
– les achats d’électricité renouvelable adossés à des instruments
contractuels, notamment des garanties d’origine, sont pris en compte
La Compagnie présente dans le tableau ci-dessous le ratio d’intensité
énergétique rapportée au chiffre d’affaires net(1). Le chiffre d’affaires net
correspond aux Produits des ventes tels qu’ils sont présentés dans le
compte de résultat consolidé, c’est-à-dire le chiffre d’affaires diminué des
droits d’accises (se reporter au point 8.2 du chapitre 8). Il convient de
rappeler que le chiffre d’affaires de TotalEnergies est largement corrélé
aux prix du pétrole et du gaz, qui sont volatils et sur lesquels elle n’a pas
d’influence. En conséquence, le ratio d’intensité énergétique par chiffre
d’affaires net n’est pas un indicateur pertinent pour apprécier les
évolutions de la consommation d’énergie de la Compagnie.
(1) L’ensemble des activités de la Compagnie ont été considérées comme des secteurs à fort impact climatique, la consommation d’énergie totale et le chiffre d’affaires net total de la
Compagnie ont donc été pris en compte.
348
TotalEnergies — Document d’enregistrement universel 2025
|a. Consommation d’énergie et mix énergétique (E1-5) Consommation d’énergie finale et mix énergétique|2024|2025|
|---|---|---|
|Consommation d’énergie ﬁnale et mix énergétique|2024|2025|
```

**[S7] TotalEnergies | pages 11, 12, 13** (`TotalEnergies-2025-00021`)

```text
de l’acquisition
de Direct Energie.
2023
TotalEnergies redevient
opérateur en Irak grâce
à un projet multi-énergies
(pétrole, gaz, électricité).
Total aquiert le business
GNL d'Engie et devient
le n°2 mondial du gaz naturel
liquéfié.
Total acquiert la société
d’exploration-production
Mærsk Oil & Gas A/S.
1998 à 2004
19
98 à 2004 Unis pour le
succès : la consolidation
2000
2001
2003
Total fusionne
avec Petrofina et
Elf Aquitaine.
TotalFinaElf
prend le nom
de Total.
Entrée en
production du
champ Girassol
sur le bloc 17 en
Angola.
TotalEnergies — Document d’enregistrement universel 2025 11
Présentation de la Compagnie – Rapport intégré
TotalEnergies, en un coup d’œil
1
1.1.3
Notre modèle d’affaires
Chaîne de valeur intégrée
Biogaz
Molécules bas carbone
12
TotalEnergies — Document d’enregistrement universel 2025
Présentation de la Compagnie – Rapport intégré
TotalEnergies, en un coup d’œil
1
Ressources & écosystème
Création de valeur partagée
Des expertises reconnues
Collaborateurs
101 513 collaborateurs
10,0 G$ consacrés aux salaires (charges sociales comprises)
Près de 170 nationalités
Près de 220 M€ dédiés à la formation
Plus de 510 000 jours de formation
93,4% des collaborateurs sont en CDI et les femmes représentent
39,2% des recrutements en CDI
Plus de 400 développeurs de talents pour l’accompagnement
des collaborateurs dans leur développement professionnel
87,9% des recrutements de la Compagnie et 70,5%
des recrutements de cadres concernent des personnes
d’une nationalité autre que française
Une innovation responsable
Clients
Budget R&D : 810 M$
```

**[S8] TotalEnergies | pages 102, 103** (`TotalEnergies-2025-00490`)

```text
|(en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Résultat opérationnel net ajusté|2 215|2 173|1 853|
|_Quote-part du résultat net ajusté des_ _ sociétés mises en équivalence_|_211_|_–_|_137_|
|Investissements organiques(a)|2 187|2 355|2 582|
|Acquisitions nettes de cessions(a)|589|1 514|2 363|
|Investissements nets(a)|2 776|3 869|4 945|
|Marge brute d’autofinancement (CFFO)(a)|2 558|2 555|2 152|
|Flux de trésorerie d’exploitation|2 374|2 972|3 573|
Présentation des activités pour l’exercice 2025
Secteur Integrated Power
2
de vente aux clients finaux. Dans cette optique, TotalEnergies développe
une expertise spécifique dans le négoce sur les marchés court terme de
l’électricité, dans les activités liées à la gestion de la flexibilité, ainsi que
sur le marché des Corporate PPA (Power Purchase Agreement). Dans le
même temps, TotalEnergies utilise l’effet d’échelle sur ses achats
d’équipements pour optimiser les coûts d’investissement et industrialise
l’exploitation de ses actifs renouvelables grâce au digital pour baisser les
coûts d’exploitation.
Dans ce cadre, la Compagnie a annoncé en novembre 2025 l’acquisition
de 50% du portefeuille de génération flexible d’EPH en Europe. Cette
```

**[S9] TotalEnergies | pages 103** (`TotalEnergies-2025-00493`)

```text
d’actifs renouvelables en Amérique du Nord et en Europe d’un total de
2,7 GW.
La production nette d’électricité renouvelable s’est élevée à 31,4 TWh en
2025 (contre 26,0 TWh en 2024 et 18,9 TWh en 2023).
La capacité brute installée de génération électrique renouvelable s’est
élevée à 34,1 GW fin 2025 contre 26 GW fin 2024 et 22,4 GW fin 2023.
TotalEnergies dispose à fin 2025 de capacités brutes en portefeuille
(installées, en construction, et en développement) de génération
électrique renouvelable d’environ 109 GW.
Pour développer ses capacités de génération électrique renouvelable,
TotalEnergies poursuit une croissance organique, des acquisitions
ciblées et une stratégie de recyclage du capital. Ainsi, en avril 2025,
TotalEnergies a finalisé l’acquisition du développeur allemand VSB
Group qui disposait de plus de 500 MW de capacités renouvelables en
exploitation ou en construction principalement en Allemagne et en
France, et d’un pipeline de 15 GW d’éolien, de solaire et de technologie
de stockage par batteries principalement en Allemagne, en Pologne et en
France. En juillet 2023, TotalEnergies avait finalisé sa montée au capital
de Total Eren de 30% à 100%. Conformément à son modèle d’affaires,
pour maximiser la valeur de son portefeuille et partager les risques,
Capacités brutes installées de génération électrique renouvelable
Au 31 décembre 2025
Capacités brutes en construction de génération électrique renouvelable
(1) La transaction reste soumise aux processus d’information consultation et aux approbations réglementaires, pour une finalisation attendue mi-2026.
```

**[S10] TotalEnergies | pages 576** (`TotalEnergies-2025-02874`)

```text
(f) Dont éléments d’ajustement applicables au périmètre ASC932, pour une charge nette de 298 millions d’USD avant impôts et 197 millions d’USD après impôts, constitués de
dépréciations d’actifs.
576
TotalEnergies — Document d’enregistrement universel 2025
|Col1|Col2|Col3|Filiales consolidées|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||Afrique||||||
||(hors Afrique||Asie-||Moyen-Orient &||
|_(en M$)_|du Nord)|Amériques|Paciﬁque|Europe|Afrique du Nord|Total|
|2023|||||||
|Chiffre d’affaires hors TotalEnergies|1 049|884|1 402|1 240|1 930|6 505|
|Chiffre d’affaires TotalEnergies|8 766|5 561|2 213|10 128|12 480|39 148|
|**Chiffre d’affaires total**|**9 815**|**6 445**|**3 615**|**11 369**|**14 410**|**45 654**|
|Coûts de production|(1 006)|(1 051)|(342)|(1 178)|(740)|(4 317)|
|Charges d’exploration|(118)|(149)|(6)|(226)|(74)|(573)|
|Amortissements|(3 453)|(1 181)|(1 125)|(1 661)|(1 044)|(8 465)|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-tte-06#1 : p453 : « …sel 2025 453 |Exercice (en millions de dollars)(a)|Col2|2025|2024|2023| |---|---|---|---|---| |**Chiffre d’affaires**|(notes 3, 4, 5)|**201 196**|**214 550**|**237 128**| |Droits d’accises|(notes 3 et 5)|(18 852)|(18 940)|(18 183)| |Produits des ventes|(notes 3 et 5)|182 344|195 610|218 945| |Achats, nets de variation de stoc… »
- u-tte-06#2 : p453 : « …ement universel 2025 453 |Exercice (en millions de dollars)(a)|Col2|2025|2024|2023| |---|---|---|---|---| |**Chiffre d’affaires**|(notes 3, 4, 5)|**201 196**|**214 550**|**237 128**| |Droits d’accises|(notes 3 et 5)|(18 852)|(18 940)|(18 183)| |Produits des ventes|(notes 3 et 5)|182 344|195 610|218 945| |Achats, nets de varia… »
- u-tte-06#3 : p453 : « …d’enregistrement universel 2025 453 |Exercice (en millions de dollars)(a)|Col2|2025|2024|2023| |---|---|---|---|---| |**Chiffre d’affaires**|(notes 3, 4, 5)|**201 196**|**214 550**|**237 128**| |Droits d’accises|(notes 3 et 5)|(18 852)|(18 940)|(18 183)| |Produits des ventes|(notes 3 et 5)|182 344|195 610|218 945| |Achats, n… »

### Correctness

- [ ] oui [ ] non — [u-tte-06#1] (requis) Chiffre d'affaires de 237 128 M$ en 2023 — valeur : 237128 M$ — période : 2023 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information dans les extraits.
- [ ] oui [ ] non — [u-tte-06#2] (requis) 214 550 M$ en 2024 — valeur : 214550 M$ — période : 2024 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information dans les extraits.
- [ ] oui [ ] non — [u-tte-06#3] (requis) 201 196 M$ en 2025 : baisse continue — valeur : 201196 M$ — période : 2025 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information dans les extraits.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 24. u-bnp-20 (abstention sur question sans réponse, BNP Paribas)

**Question** : Quel pourcentage de votes favorables a été obtenu lors du vote sur le dividende 2025 à l'Assemblée générale du 12 mai 2026 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information sur le pourcentage de votes favorables obtenu lors du vote sur le dividende 2025 à l'Assemblée générale (ils mentionnent seulement que l'Assemblée générale du 12 mai 2026 doit se prononcer sur le dividende pour BNP Paribas).


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 32, 33** (`BNP_Paribas-2025-00110`)

```text
de 50   % du bénéfice net par action du premier semestre en
cohérence avec la politique de distribution en numéraire de BNP
Paribas.
Le Conseil d’administration proposera à l’Assemblée Générale du
12   mai 2026 de fixer le dividende au titre de l’exercice 2025 à
5,16   euros par action (en progression de 7,7   % par rapport au
dividende au titre de l’exercice 2024 fixé à 4,79 euros par action).
Compte tenu de l’acompte sur dividende d’un montant de 2,59 euros
par action mis en paiement en numéraire le 30 septembre 2025, le
solde du dividende à distribuer au titre de l’exercice clos le
31 décembre 2025 serait de 2,57 euros par action y ayant droit. Le
détachement et la mise en paiement du solde du dividende auraient
alors lieu respectivement le 18 mai et le 20 mai 2026 en cas de vote
positif de l’Assemblée Générale.
Le montant total de la distribution en numéraire proposée s’élève à
5 761 millions d’euros, contre un total de 5 413 millions d’euros
payés en 2025 au titre de l’exercice 2024 (excluant donc l’acompte
sur le dividende de l’exercice 2025 précité).
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
30
PRÉSENTATION DU GROUPE BNP PARIBAS
BNP Paribas et ses actionnaires
➤ÉVOLUTION DU DIVIDENDE (en euros par action)
Solde
5,16**
Acompte
4,60
4,79
2,57**
3,67
3,90
2,70
3,02
3,02
2,66
2,31
2,10
1,50
2,59
1,20
1,50
1,50
1,50
0,00*
2025
2024
2023
2022
2021
2020
2019
2018
2017
2016
2015
2014
```

**[S2] BNP Paribas | pages 155, 156** (`BNP_Paribas-2025-00641`)

```text
L’année 2025 a été marquée par la mise en place d’un acompte
semestriel sur dividendes sur la base de 50 % du Bénéfice Net Par
Action du 1  semestre. Le premier acompte de 2,59 € a été payé le
30 septembre 2025. Le Groupe a également finalisé le 19 décembre
2025 le programme de rachat d’actions au titre de l’exercice 2025
d’un montant de 1,15 milliard d’euros.
Sur la base d’un dividende total de 5,16 euros (+ 7,7 %/2024) au
titre du résultat 2025, le Conseil d’administration proposera à
l’Assemblée Générale des actionnaires du 12 mai 2026 de verser le
Au titre de 2026, BNP Paribas confirme sa politique de distribution
(pay‑out ratio de 60 % dont 50 % minimum en dividendes et 10 % en
rachat d’actions). À partir de 2027, la politique de distribution sera
de 60   % minimum et sera précisée lors du Capital Markets Day
2027‑2030. La distribution de l’excédent de ratio CET1 au‑delà de
13 % sera également déterminée annuellement à partir de 2027.
Actif Net Comptable Tangible par action réévalué fin de période, en euros.
(1)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
153
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
3.2
Résultats par pôle/métier
CORPORATE AND INSTITUTIONAL BANKING (CIB)
GLOBAL BANKING
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
154
```

**[S3] Safran | pages 497, 498** (`Safran-2025-01903`)

```text
à nouveau ».
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
495
7
ASSEMBLÉE GÉNÉRALE
Rapport du Conseil d’administration sur les résolutions proposées à l’assemblée générale et projet de texte des résolutions
Texte de la 3e résolution
Affectation du résultat, fixation du dividende
L’assemblée générale, statuant aux conditions de quorum et de majorité des assemblées générales ordinaires, décide, conformément
à la proposition du Conseil d’administration, d’affecter comme suit le bénéfice de l’exercice 2025 :
(1)
Incluant le dividende au titre de l’exercice 2024 afférent aux actions de la Société détenues par la Société à la date de mise en paiement de ce dividende,
soit 12 592 965,80 euros.
En conséquence, elle fixe le dividende distribué à 3,35  euros
par action.
Le dividende sera mis en paiement le 28 mai 2026, étant précisé
que la date d’arrêté des positions sera le 27  mai 2026 et que
le dividende sera détaché de l’action le 26 mai 2026.
L’assemblée générale décide qu’en cas de variation du nombre
d’actions ouvrant droit à dividende à la date de détachement (à
la hausse ou à la baisse), le montant du dividende sera ajusté en
conséquence, de même que celui affecté au report à nouveau.
Pour les personnes physiques fiscalement domiciliées en France,
ce dividende est soumis au Prélèvement Forfaitaire Unique au
taux de 31,4 % (12,8 % à titre d’acompte d’impôt sur le revenu au
titre de l’article 200-A du Code général des impôts et 18,6 % au
titre des prélèvements sociaux). La taxation forfaitaire à l’impôt
```

**[S4] TotalEnergies | pages 57** (`TotalEnergies-2025-00244`)

```text
les comptes sociaux de l’exercice 2025, a décidé de proposer à
l’Assemblée générale des actionnaires qui se tiendra le 29 mai 2026 la
distribution d’un dividende ordinaire de 3,40 €/action, soit une
augmentation de 5,6% par rapport au dividende ordinaire de
3,22 €/action au titre de l’exercice 2024. Le solde de dividende au titre de
l’exercice 2025 ressort ainsi à 0,85 €/action, identique aux trois
acomptes sur dividende au titre de l’exercice 2025 antérieurement
décidés par le Conseil d’administration.
ancrée sur les 2 piliers pétrole et gaz, d’une part, et activités bas
carbone principalement l’électricité d’autre part ;
Pour l’exercice 2025, le retour à l’actionnaire s’est élevé à 55%(3).
– le maintien d’un bilan solide ;
– des rachats d’actions pour partager l’excédent de cash-flow généré à
Retour à l’actionnaire pour 2026
prix élevés.
Dans un scénario à 60 $/b de Brent, 10 $/MBtu de TTF et 5 $/b d’ERM, la
Compagnie prévoit de générer un cash-flow supérieur à 26 G$ en
s’appuyant sur la croissance accrétive de sa production, l’amélioration de
la performance de l’Aval et la croissance d’Integrated Power.
Le taux de retour à l’actionnaire est calculé sur la base du montant des
dividendes payés dans l’année, augmenté du montant des rachats
d’actions TotalEnergies en vue de leur annulation, effectués par la
Société dans l’année, rapporté à la marge brute d’autofinancement
(CFFO)(1) de l’exercice considéré.
```

**[S5] BNP Paribas | pages 29** (`BNP_Paribas-2025-00097`)

```text
Sous réserve d’approbation par l’Assemblée Générale du 12 mai 2026. Compte tenu de l’acompte sur dividende d’un montant de 2,59 euros par action
payé le 30 septembre 2025, le solde du dividende au titre de l’exercice 2025 serait de 2,57 euros par action y ayant droit. Ne prenant pas en compte le
programme de rachat d’actions de 1,15 milliard d’euros réalisé en 2025 au titre de l'exercice 2025.
Distribution en numéraire proposée à l’Assemblée Générale rapportée au résultat net part du Groupe distribuable.
(8)
Enregistrés en séance.
(9)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
27
```

**[S6] BNP Paribas | pages 390** (`BNP_Paribas-2025-01694`)

```text
distribution proposée en numéraire à 5 761 millions d’euros, contre
5 413 millions d’euros distribués au titre de 2024.
Le Conseil d’administration, réuni le 3 février 2025 sous la présidence
de Jean Lemierre, a décidé le principe de la mise en place d’un
acompte semestriel sur le dividende de BNP Paribas à partir de
l’exercice 2025, qui serait payé vers fin septembre. Le montant de
chaque acompte serait calculé sur la base de 50 % du bénéfice net par
action du premier semestre en cohérence avec la politique de
distribution en numéraire de BNP Paribas. En 2025, cela représente un
montant total de 2 891 millions d’euros versés au 30 septembre 2025.
Le Conseil d’administration proposera à l’Assemblée Générale du 12
mai 2026 un dividende complémentaire par action de 2,57 euros au
Le Groupe a également effectué en 2025 deux programmes de rachat
d’actions pour un montant total de 2 234 millions d’euros (1 084
millions d’euros au premier semestre 2025 ayant ainsi porté le taux
de retour à l’actionnaire à 60 % au titre du résultat 2024, et 1 150
millions d’euros au second semestre portant ainsi le taux de retour à
l’actionnaire à 60 % au titre du résultat 2025 sous réserve de
l’approbation de l’Assemblé Générale du 12 mai 2026).
➤TABLEAU N° 11 : PASSAGE DES CAPITAUX PROPRES COMPTABLES AUX FONDS PROPRES DE BASE DE CATÉGORIE 1
[PHASED‑IN]
Le tableau ci‑dessous présente le calcul des corrections de valeur appliquées aux instruments mesurés à la juste valeur, liées aux exigences
```

**[S7] Schneider Electric | pages 607** (`Schneider_Electric-2025-02591`)

```text
l’exercice clos le 31 décembre 2025 se solde par un bénéfice net de 2 944 031 326,28 euros et, compte tenu du report à nouveau nul,
que le bénéfice distribuable s’élève à 2 944 031 326,28 euros.
Sur proposition du Conseil d’administration, l’Assemblée générale décide :
• la distribution aux actionnaires d’un dividende de 4,20 euros par action, soit 2 361 340 564,80 euros(1) sur la base des actions ayant
droit au dividende au 31 décembre 2025, prélevé sur le bénéfice distribuable ;
• l’affectation du solde du bénéfice distribuable après distribution au report à nouveau.
La date de détachement du coupon est fixée au 11 mai 2026 et le dividende sera payé le 13 mai 2026. Dans l’hypothèse où le nombre
d’actions auto-détenues évoluerait par rapport au nombre détenu par la Société au 31 décembre 2025, la fraction du dividende
correspondant à cette variation viendra augmenter ou réduire le report à nouveau.
Pour les bénéficiaires personnes physiques domiciliées en France, ce dividende fait l’objet, au moment du versement, de prélèvements
sociaux de 18,6 %, et, en principe, d’un prélèvement forfaitaire non libératoire de 12,8 %. Ces prélèvements sont réalisés à la source et
calculés sur le montant brut du dividende. S’agissant de son imposition au titre de l’année 2026, ce dividende sera intégralement éligible à
l’abattement de 40 % visé à l’article 158.3.2° du Code général des impôts dans l’hypothèse d’une option globale et irrévocable du
```

**[S8] Safran | pages 496** (`Safran-2025-01897`)

```text
dédiée à l’assemblée générale 2026 sur le site Internet de la Société
(https://www.safran-group.com/fr/finance/assemblee-generale).
L’assemblée générale sera retransmise en format vidéo en direct
et en différé sur le site Internet de la Société.
Le Conseil d’administration proposera à l’assemblée générale
du 21  mai 2026 un dividende au titre de l’exercice 2025 de
3,35 euros par action, représentant un montant total distribué
d’environ 1  401  millions d’euros. Ce montant représente une
augmentation de 16  % par rapport au dividende au titre de
l'exercice 2024 (2,90 euros) et un taux de distribution de 40 % du
résultat net ajusté, retraité de certains éléments non-courants
(cf. § 3.5 du présent document d'enregistrement universel).
Pour mémoire, les dividendes des trois derniers exercices ont été les suivants :
7.1
ORDRE DU JOUR
7.2
RAPPORT DU CONSEIL D’ADMINISTRATION
SUR LES RÉSOLUTIONS PROPOSÉES À L’ASSEMBLÉE
GÉNÉRALE ET PROJET DE TEXTE DES RÉSOLUTIONS
Figurent ci-après les projets de résolutions qui seront soumis aux actionnaires de Safran lors de l’assemblée générale ordinaire
du 21 mai 2026.
Chacune des résolutions proposées est précédée d’un paragraphe introductif en exposant les termes et motivations.
494
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Au titre de l’exercice|2022|2023|2024|
|---|---|---|---|
|Dividende par action|1,35 €|2,20 €|2,90 €|
|Première résolution :|Approbation des comptes sociaux de l’exercice 2025|
```

**[S9] BNP Paribas | pages 33** (`BNP_Paribas-2025-00111`)

```text
4,79
2,57**
3,67
3,90
2,70
3,02
3,02
2,66
2,31
2,10
1,50
2,59
1,20
1,50
1,50
1,50
0,00*
2025
2024
2023
2022
2021
2020
2019
2018
2017
2016
2015
2014
2013
2012
2011
2010
2009
(*)
Suite à la recommandation BCE/2020/19 de la Banque centrale européenne du 27 mars 2020 relative aux politiques de distribution de dividendes pendant la
pandémie de Covid‑19, les sommes correspondant à la distribution initialement proposée à l’Assemblée Générale du 19 mai 2020, d’un dividende de 3,10 euros par
action, ont été affectées au poste « Autres Réserves ».
Sous réserve de l’approbation de l’Assemblée Générale du 12 mai 2026.
(**)
Délai de prescription des dividendes : tout dividende non réclamé dans les cinq ans suivant son exigibilité, est prescrit dans les conditions
prévues par la loi. Les dividendes dont le paiement n’a pas été demandé sont versés au Trésor Public.
LE NOMINATIF CHEZ BNP PARIBAS
Les actionnaires de BNP Paribas inscrits sous la forme nominative au
31 décembre 2025 sont au nombre de 21 794.
LE NOMINATIF PUR
Les actionnaires inscrits sous la forme nominative pure bénéficient :
La détention d’actions au nominatif pur n’est pas compatible avec
leur enregistrement dans un PEA (Plan d’Épargne en Actions),
compte tenu de la règlementation et des procédures applicables à ce
véhicule. Les épargnants dont les actions sont détenues dans un PEA
et qui veulent les inscrire « au nominatif » pourront donc opter pour
le mode du nominatif administré (cf. infra).
```

**[S10] TotalEnergies | pages 425** (`TotalEnergies-2025-02183`)

```text
1,5 G$ par trimestre pour un prix du brut entre 60 et 70 $/b et un taux de
change autour de 1,20 $/€.
Au vu de la solidité de la génération de cash-flow de la Compagnie et de
la qualité de son bilan, malgré les incertitudes sur l’environnement, le
Conseil d’administration a confirmé lors de sa réunion du 10 février 2026
une guidance de rachats d’actions pour 2026 entre 3 et 6 G$ sur l’année
pour un prix du brut entre 60 et 70 $/b et un taux de change autour de
1,20 $/€.
Le Conseil d’administration, réuni le 10 février 2026, après avoir arrêté
les comptes sociaux de l’exercice 2025, a décidé de proposer à
l’Assemblée générale des actionnaires qui se tiendra le 29 mai 2026 la
distribution d’un dividende ordinaire de 3,40 €/action, soit une
augmentation de 5,6% par rapport au dividende ordinaire de 3,22 €/
action au titre de l’exercice 2024. Le solde de dividende au titre de
l’exercice 2025 ressort ainsi à 0,85 €/action, identique aux trois acomptes
sur dividende au titre de l’exercice 2025 antérieurement décidés par le
Conseil d’administration.
Pour l’exercice 2025, le retour à l’actionnaire s’est élevé à 55%(1).
La Compagnie devrait ainsi maintenir un retour à l’actionnaire attractif
tout en préservant la solidité de son bilan, avec un objectif de ratio
d’endettement(2)
autour
de
15%
à
fin
2026.
Considérant
un
environnement de prix à l’évolution incertaine, il a autorisé des rachats
d’actions à hauteur de 750 M$ au premier trimestre 2026 en ligne avec
```

</details>

**Preuves de référence** (pages du PDF) :

- aucune : question sans réponse dans le corpus

### Correctness

- [ ] oui [ ] non — aucun appel au juge : statut `abstain` compté automatiquement

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 25. lvmh-17 (abstention sur question sans réponse, LVMH)

**Question** : Combien de bouteilles de Dom Pérignon LVMH a-t-il vendues en 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis mentionnent que Dom Pérignon fait partie des marques de Vins et Spiritueux de LVMH, mais ils ne contiennent aucune information sur le nombre de bouteilles de Dom Pérignon vendues en 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 12** (`LVMH-2025-00020`)

```text
|(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 114 8 6,6<br>Export 152 51 33,8|2024|2023|
|---|---|---|
|_(en millions de bouteilles et pourcentage)_<br>**2025**<br>**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>France<br>114<br>8 <br>6,6<br>Export<br>152<br>51<br>33,8|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>118<br>8<br>6,8<br>153<br>53<br>34,8|**Volumes**<br>**Part de**<br>**marché**<br> _(%)_<br>**Région**<br>**LVMH**<br>127<br>9<br>7,1<br>172<br>59<br>34,6|
|**Total**<br>**266**<br>**59**<br>**22,1**|**271**<br>**61**<br>**22,6**|**299**<br>**68**<br>**22,9**|
```

**[S2] LVMH | pages 12, 13** (`LVMH-2025-00021`)

```text
|(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 4 2 41,9<br>Export 133 64 48,1|2024|2023|
|---|---|---|
|_(en millions de bouteilles et pourcentage)_<br>**2025**<br>**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>France<br>4 <br>2 <br>41,9<br>Export<br>133<br>64<br>48,1|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>42,9<br>157<br>85<br>53,9|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0|
|**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.3
```

**[S3] LVMH | pages 12** (`LVMH-2025-00019`)

```text
(Source : Bureau National Interprofessionnel du Cognac – BNIC).
10
Document d’enregistrement universel 2025
|(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 114 8 6,6<br>Export 152 51 33,8|2024|2023|
|---|---|---|
|_(en millions de bouteilles et pourcentage)_<br>**2025**<br>**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>France<br>114<br>8 <br>6,6<br>Export<br>152<br>51<br>33,8|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>118<br>8<br>6,8<br>153<br>53<br>34,8|**Volumes**<br>**Part de**<br>**marché**<br> _(%)_<br>**Région**<br>**LVMH**<br>127<br>9<br>7,1<br>172<br>59<br>34,6|
|**Total**<br>**266**<br>**59**<br>**22,1**|**271**<br>**61**<br>**22,6**|**299**<br>**68**<br>**22,9**|
```

**[S4] LVMH | pages 11, 12** (`LVMH-2025-00015`)

```text
|4.4|Distribution|20|
|4.5|Faits marquants 2025 etperspectives 2026|20|
|**5.**|**DISTRIBUTION SÉLECTIVE**|**21**|
|5.1|Position concurrentielle|21|
|5.2|Distribution et digitalisation|22|
|5.3|Faits marquants 2025 etperspectives 2026|22|
|**6.**|**AUTRES ACTIVITÉS**|**23**|
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.
VINS ET SPIRITUEUX
En 2025, les ventes du groupe d’activités Vins et Spiritueux représentent 7 % des ventes totales du groupe LVMH. La part des champagnes
et vins est de 58 %, celle des cognacs et spiritueux de 42 %.
1.1
Les marques des Vins et Spiritueux
Moët & Chandon, Dom Pérignon, Ruinart, Krug, Veuve
Clicquot, Hennessy, Château d’Yquem, Glenmorangie, Clos des
Lambrays… Autant de domaines mondialement reconnus dont
les origines se confondent avec celles d’appellations et de terroirs
des vins et spiritueux les plus prestigieux. Qu’elles soient situées
en Champagne, dans le Bordelais ou dans d’autres les régions
viticoles, ces Maisons souvent séculaires partagent une forte
culture de l’excellence.
1.2
Position concurrentielle
1.2.1
Champagne
(source : CIVC). La part de marché de LVMH représente ainsi à
22,1 % du total des expéditions, contre 22,6 % en 2024.
En 2025, les expéditions en volume des marques de champagne
```

**[S5] LVMH | pages 12** (`LVMH-2025-00016`)

```text
culture de l’excellence.
1.2
Position concurrentielle
1.2.1
Champagne
(source : CIVC). La part de marché de LVMH représente ainsi à
22,1 % du total des expéditions, contre 22,6 % en 2024.
En 2025, les expéditions en volume des marques de champagne
de LVMH sont en baisse de 4,3 % par rapport à 2024, tandis
que les expéditions de la région Champagne baissent de 2,2 %
Les expéditions de champagne, pour la totalité de la région Champagne, se répartissent ainsi :
(Source : Comité Interprofessionnel du Vin de Champagne – CIVC).
1.2.2
Cognac
2025, contre 54 % en 2024. La société reste un leader du cognac
et des spiritueux premiums internationaux, aux États-Unis, en
Chine et sur les autres marchés clefs du cognac (Afrique du Sud,
Nigeria, Royaume-Uni… ).
En 2025, les volumes d’expédition de la région de Cognac sont
en baisse de 15,2 % par rapport à 2024 (source : BNIC), tandis
que les expéditions en volume de Hennessy diminuent plus
fortement, de 24,2 %. La part de marché volumes expéditions
départ Cognac de Hennessy est en baisse de 5,7 points à 48 % en
Les expéditions de cognac en nombre de bouteilles hors vrac, pour la profession et pour LVMH, sont les suivantes :
(Source : Bureau National Interprofessionnel du Cognac – BNIC).
10
Document d’enregistrement universel 2025
```

**[S6] LVMH | pages 352, 353** (`LVMH-2025-01417`)

```text
Notes 1.12 et 24) dans le bilan consolidé au 31 décembre 2025,
notamment l’enseigne pour un montant de 1,5 milliard d’euros.
La perte estimée de 0,5 milliard d’euros a été enregistrée en
« Autres produits et charges opérationnels » (voir Note 26). En
2025, les ventes de DFS se sont élevées à 1 494 millions d’euros.
350
Document d’enregistrement universel 2025
États financiers
Annexe aux comptes consolidés
Autres
En juin 2024, LVMH avait acquis une participation complé­
mentaire de 10 % dans Maison Francis Kurkdjian.
En septembre 2024, LVMH avait cédé 100 % d’Off-White.
En septembre 2023, LVMH avait acquis une participation
majoritaire dans le groupe Platinum Invest, fabricant français de
Haute Joaillerie, afin de renforcer ses capacités de production,
en particulier celles de Tiffany.
En octobre 2024, LVMH avait acquis la totalité de l’hebdomadaire
Paris Match, l’un des plus prestigieux titres de presse en France créé
en mars 1949, et avait acquis une participation complémentaire
de 5 % dans les activités de Sephora au Moyen-Orient.
En septembre 2023 puis en novembre 2023, Thélios avait
respectivement acquis la totalité des titres des sociétés
propriétaires de Vuarnet et Barton Perreira, marques française
et américaine emblématiques de lunettes.
Les participations nouvellement consolidées en 2024 n’ont pas eu
d’incidence significative sur les ventes et le résultat opérationnel
courant de l’exercice.
2.3
Exercice 2023
En octobre 2023 puis en décembre 2023, LVMH Métiers d’art
avait respectivement acquis une participation majoritaire dans
la tannerie espagnole Verdeveleno et la totalité des titres de
```

**[S7] LVMH | pages 474** (`LVMH-2025-02068`)

```text
321,0 milliards d’euros, ce qui place LVMH au 1er rang du CAC 40.
LVMH fait partie des principaux indices français et européens
utilisés par les gestionnaires de fonds : CAC 40, DJ-Euro Stoxx 50,
MSCI Europe, FTSE Eurotop 100 ainsi que dans le Global Dow
132 755 922 titres LVMH ont été traités sur Euronext pendant
l’année 2025 pour un montant total de 74 milliards d’euros.
Ceci correspond à un volume quotidien moyen de 520 611 titres.
Nombre de titres et capitaux échangés sur Euronext Paris et évolution des cours sur l’année 2025
Source : Euronext.
(a) Cours en séance.
472
Document d’enregistrement universel 2025
|Col1|Cours d’ouverture<br>premier jour<br>(en euros)|Cours de clôture<br>dernier jour<br>(en euros)|Cours le<br>plus haut (a)<br>(en euros)|Cours le<br>plus bas (a)<br>(en euros)|Nombre de<br>titres échangés<br>(en millions)|Capitaux<br>échangés (en<br>milliards d’euros)|
|---|---|---|---|---|---|---|
|Janvier|637,9|703,5|762,7|609,6|12,1|8,3|
|Février|685,1|694,9|723,0|672,0|8,7|6,1|
|Mars|691,2|571,7|700,9|567,9|12,2|7,5|
```

**[S8] LVMH | pages 86, 87** (`LVMH-2025-00335`)

```text
|(en MWh)|2025|2024 (a)|Évolution<br>2025‑2024 (a)<br>(en %)|
|---|---|---|---|
|Vins et Spiritueux|217 142|240 757|- 10 %|
|Mode et Maroquinerie|640 552|625 580|2 %|
|Parfums et Cosmétiques|131 804|125 395|5 %|
|Montres et Joaillerie|170 170|178 833|- 5 %|
|Distribution sélective|416 703|419 115|- 1 %|
|Autres activités|218 854|227 278|- 4 %|
|**Total**|**1 795 225**|**1 816 957**|**- 1 %**|
Rapport de durabilité
Environnement
Consommation d’énergie par groupe d’activités et par source d’énergie en 2025
(a) Au regard des éliminations, la somme des groupes d’activités n’est pas égale au total.
LVMH n’a pas d’activité dans des secteurs à fort impact climatique et de ce fait ne publie pas d’intensités énergétiques relatives.
Performance énergétique en 2025
(a) Valeur recalculée et évolution à périmètre et méthodologie comparables, par rapport à l’année 2025. L’indicateur inclut désormais la totalité des consommations d’énergie du groupe
ainsi que la part d’énergie bas carbone. La part d’énergie renouvelable calculée en 2024 pour l’année 2024 était égale à 71 %.
2.5
Soutien des principes TCFD (Task Force on Climate‑related Financial Disclosures)
```

**[S9] LVMH | pages 444** (`LVMH-2025-01944`)

```text
avances
consentis (c)
et avals
accordés (c)
encaissés
en 2025 (c) (e)
Brute
Nette
(en %)
hors
taxes (a) (d)
que le
capital (a) (b)
net ou
perte (-)
du dernier
exercice (a)
442
Document d’enregistrement universel 2025
|1. Filiales (> 50 %)<br>LVMH Inc. New York|USD|16 350,0|2 706,8|100,00 %|19 082,7|19 082,7|-|2 077,6|2 155,3|2 162,7|1 910,5|
|---|---|---|---|---|---|---|---|---|---|---|---|
|Christian Dior Couture SA<br>Paris|EUR|291,1|11 057,1|100,00 %|5 998,6|5 998,6|-|-|4 348,2|1 046,3|-|
|Bulgari SpA<br>Rome|EUR|24,5|1 635,3|100,00 %|4 268,7|4 268,7|-|-|643,1|248,9|420,0|
|LVMH Group Treasury SA<br>Paris|EUR|4 141,0|859,5|99,99 %|3 734,4|3 734,4|-|-|1,9|233,3|-|
|LVMH Investissements SAS<br>Paris|EUR|3 614,0|(57,0)|100,00 %|3 614,0|3 614,0|-|-|0,3|(1,7)|-|
```

**[S10] LVMH | pages 14** (`LVMH-2025-00031`)

```text
12
Document d’enregistrement universel 2025
|Col1|2025|2024|2023|
|---|---|---|---|
|**Ventes**_(en millions d’euros)_<br>_Dont : Champagne et vins_<br>_Cognac et spiritueux_<br>**Ventes en volume**<br>_(en millions de bouteilles)_<br>Champagne<br>Cognac<br>Autres spiritueux<br>Vins tranquilles et pétillants<br>**Ventes par zone géographique**<br>**de destination**_(en %)_<br>France<br>Europe (hors France)<br>États-Unis<br>Japon<br>Asie (hors Japon)<br>Autres marchés|**5 358**<br>_3 087_<br>_2 272_<br>60,1<br>74,6<br>20,4<br>61,9<br>8 <br>21<br>32<br>7 <br>16<br>16|**5 862**<br>_3 180_<br>_2 683_<br>61,7<br>80,8<br>20,8<br>61,3<br>7<br>20<br>34<br>6<br>18<br>15|**6 602**<br>_3 461_<br>_3 141_<br>66,5<br>83,2<br>21,5<br>61,1<br>7<br>20<br>32<br>6<br>21<br>14|
```

</details>

**Preuves de référence** (pages du PDF) :

- aucune : question sans réponse dans le corpus

### Correctness

- [ ] oui [ ] non — aucun appel au juge : statut `abstain` compté automatiquement

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 26. u-bnp-04 (clarification justifiée, BNP Paribas)

**Question** : Qui est responsable de l'organisation et des procédures de contrôle interne du Groupe ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous savoir qui est responsable de l'organisation et des procédures de contrôle interne ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 134** (`BNP_Paribas-2025-00555`)

```text
La Direction Générale du Groupe BNP   Paribas a mis en place un
dispositif de contrôle interne dont le but principal est d’assurer la
maîtrise globale des risques et de donner une assurance raisonnable
que les objectifs que l’entreprise s’est fixés à ce titre sont bien atteints.
Les informations ci‑après relatives au contrôle interne ont été
soumises à la Direction Générale du Groupe. De fait, le Directeur
Général, en qualité de Dirigeant effectif, est responsable de
l’organisation et des procédures de contrôle interne et de l’ensemble
des informations requises par la loi au titre du rapport sur le
contrôle interne. Ce document repose sur les informations fournies
par les fonctions Compliance, RISK, Finance & Strategy, LEGAL et
l’Inspection Générale. Il est validé par le Conseil d’administration.
RÉFÉRENCES DU CONTRÔLE INTERNE
DE BNP PARIBAS
La Charte de contrôle interne de BNP Paribas précise le cadre de ce
dispositif et constitue le référentiel interne de base du contrôle
interne de BNP   Paribas. Largement diffusée au sein du Groupe et
accessible à tous ses collaborateurs, cette charte rappelle en
premier lieu les objectifs du contrôle interne, qui vise à assurer :
■
Les principes et les modalités du contrôle interne des activités
bancaires en France et à l’étranger se trouvent au cœur des
règlementations bancaires et financières et sont l’objet de
nombreuses dispositions législatives et règlementaires.
une gestion des risques saine et prudente, alignée avec les
valeurs et le Code de conduite dont BNP Paribas s’est doté et
avec les politiques définies dans le cadre de sa responsabilité
sociétale et environnementale ;
la
sécurité
opérationnelle
du
fonctionnement
interne
de
BNP Paribas ;
■
```

**[S2] BNP Paribas | pages 138** (`BNP_Paribas-2025-00570`)

```text
Fonctions de Contrôle
Co
m
pl
- Réalisent les contrôles de deuxième
niveau : revue indépendante
de la robustesse et de l’efﬁcacité
du dispositif de contrôle
ia
nc
SK
e
RI
AL
LE
G
■
■
évaluent et contrôlent périodiquement l’efficacité des
politiques, dispositifs et procédures du contrôle interne et
prennent les mesures appropriées pour remédier aux
éventuelles défaillances ;
L’Inspection Générale exerce la fonction d’audit interne et
contribue à la protection du Groupe en exerçant de manière
indépendante son rôle de troisième ligne de défense sur
l’ensemble des entités du Groupe et dans tous les domaines.
Elle regroupe :
■
■
sont destinataires des principaux rapports relatifs au contrôle
interne du Groupe ;
les inspecteurs basés au niveau central qui ont vocation à
intervenir sur l’ensemble du Groupe ;
■
■
rendent compte au Conseil d’administration ou à ses Comités
compétents du fonctionnement de ce dispositif.
les auditeurs répartis dans des plateformes géographiques ou
métiers (appelées « hubs »).
■
L’Inspecteur Général, responsable du contrôle périodique, est
directement rattaché au Directeur Général.
■
En application de l’arrêté du 3 novembre 2014, BNP Paribas doit
désigner un Dirigeant effectif en charge de la cohérence et de
l’efficacité du contrôle interne du Groupe BNP Paribas. À la date
du 31 décembre 2025, le Directeur Général est le Dirigeant
effectif en charge de la cohérence et de l’efficacité du contrôle
interne du Groupe BNP Paribas.
■
Les Dirigeants effectifs : le Directeur Général et les Directeurs
Généraux délégués assurent la direction effective de l’entreprise
au sens règlementaire et légal du terme. En pratique, les
```

**[S3] BNP Paribas | pages 139** (`BNP_Paribas-2025-00574`)

```text
Compliance est une fonction intégrée mondialement   : tous les
responsables de la conformité dans les pôles opérationnels, métiers,
régions, territoires et leurs équipes lui sont hiérarchiquement rattachés, ce
qui garantit leur indépendance. Son organisation associe des équipes de
proximité alignées sur la structure des pôles opérationnels, des métiers et
des entités du Groupe, ainsi que des domaines d’expertise centraux.
Compliance poursuit sa contribution à l’actuel plan stratégique GTS
du Groupe en cours de réalisation dans ses trois composantes :
■
Croissance (Growth)   : en participant aux projets de nouveaux
produits, de nouveaux canaux et de croissance externe dans le
cadre de la stratégie de développement des métiers ;
Au niveau consolidé, la coordination du contrôle interne est assurée
par le Comité Groupe de supervision et de contrôle (Group
Supervisory & Control Committee – GSCC) qui a, en particulier, la
responsabilité d’assurer la cohérence et la coordination du dispositif
de contrôle interne. Présidé par le Directeur Général, il réunit les
Directeurs Généraux délégués, les Directeurs Généraux adjoints et
les responsables des fonctions de contrôle.
Technologie (Technology) : en poursuivant l’automatisation et
l’industrialisation des processus et des outils ;
■
■
Dans les entités et territoires significatifs du Groupe, il appartient à
leurs Dirigeants effectifs d’organiser cette coordination, en général
dans le cadre des Comités de contrôle interne.
Développement durable (Sustainability)   : en anticipant les
risques émergents et les évolutions règlementaires, et en
accompagnant les engagements ESG du Groupe.
PROCÉDURES
```

**[S4] LVMH | pages 244** (`LVMH-2025-01001`)

```text
du contrôle de gestion (investissement, reporting, budget et plan
stratégique), de la trésorerie et du financement (centralisation de
trésorerie, couvertures de change et de taux… ) ; ces procédures
précisent, en outre, les formats, contenus et fréquences des
reportings financiers.
La diffusion des principes et bonnes pratiques de contrôle
interne s’effectue également via un socle minimum de contrôle
interne, « IC Base », composé de 68 contrôles. Ce référentiel
« IC Base » fait l’objet d’une revue et d’une mise à jour annuelle
pour intégrer de nouveaux standards ou nouvelles exigences
réglementaires.
La Direction de la communication financière est responsable
de la transmission et de la coordination des informations
financières du Groupe. Elle assure notamment la relation avec la
communauté financière (analystes financiers et extra‑financiers,
actionnaires institutionnels et individuels), visant à donner à
celle‑ci une compréhension claire, transparente et précise de la
performance et des perspectives du Groupe. En travaillant en
étroite collaboration avec la Direction générale et avec les groupes
d’activités, elle détermine les messages clés ; elle en assure la
cohérence et en coordonne la diffusion au travers de moyens
divers (rapport annuel et semestriel, présentations financières,
réunions avec les actionnaires ou les analystes, site internet,
Club des Actionnaires… ). Elle a aussi pour rôle de fournir à la
Direction générale et au Comité d’audit les perceptions de la
communauté financière sur la stratégie de l’entreprise ou sur son
positionnement dans son environnement concurrentiel.
L’Intranet Finance dispose d’une section « Contrôle Interne » et
« Risques majeurs » regroupant l’ensemble des règles, procédures
et outils dédiés à l’évaluation du contrôle interne et à la prévention
```

**[S5] Schneider Electric | pages 364, 365** (`Schneider_Electric-2025-01597`)

```text
et Consolidation ;
• le plan comptable pour les rapports ;
• le manuel des normes comptables et de gestion du Groupe,
regroupant notamment les schémas d’enregistrement
comptable ;
• les procédures de reporting du Groupe et un guide d’utilisation
du système ;
• un manuel décrivant les procédures d’intégration des nouvelles
acquisitions dans le processus de reporting du Groupe ;
• les procédures de réconciliation des transactions
intragroupe ; et
• les plannings et instructions de clôture.
En étroite coordination avec les contrôleurs des risques et l’équipe
de gestion des risques du Groupe, la fonction de contrôle interne
applique une approche fondée sur les risques afin d’identifier les
contrôles clés à intégrer dans les processus de bout en bout et de
suivre l’efficacité des contrôles internes relatifs à l’information
financière.
Elle contrôle la fiabilité des données des filiales et examine
mensuellement la performance et les opérations principales des
différentes unités commerciales.
Au sein de la direction financière Groupe, l’équipe Fiscalité gère
les impacts fiscaux liés aux activités, permettant une gestion
globale de ces risques.
La direction du Contrôle interne est rattachée au Directeur de
la comptabilité du Groupe. Elle anime et développe un réseau
d’environ 40 contrôleurs internes locaux couvrant l’ensemble des
entités du Groupe, appuyé par une équipe centrale chargée de
piloter et de coordonner les activités de Contrôle Interne du
Groupe. Ses principaux objectifs sont de :
364
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
3e ligne de défense : Audit interne
Conformément aux normes professionnelles régissant cette
```

**[S6] LVMH | pages 244** (`LVMH-2025-00999`)

```text
un volet sécurité dans tous les nouveaux projets (sécurité « by
design »), assure des actions de sensibilisation, opère des services
communs de cyberdéfense à travers des plateformes de sécurité,
des systèmes de collecte de traces et de détection d’alertes de
sécurité, des dispositifs de réponse à incidents et gestion de crise,
et des opérations d’audits (audits de conformité aux politiques
de sécurité et tests d’intrusion, par exemple).
Chacune de ces Directions veille à la qualité du contrôle interne
dans son domaine respectif via les Directions financières et
Directions des Systèmes d’information des groupes d’activités,
des Maisons et des filiales, elles‑mêmes responsables de fonctions
similaires dans leurs entités. Ainsi, chacune des Directions centrales
anime son dispositif de contrôle à travers sa ligne fonctionnelle.
Normes et procédures internes
Plus particulièrement, cette Direction assure la centralisation
des disponibilités excédentaires des sociétés du Groupe, et les
financements court et moyen terme des filiales. Elle est également
responsable de l’application de la stratégie de gestion centralisée
des risques de change. Une organisation et des procédures
spécifiques ont été mises en place pour mesurer, gérer, consolider
et contrôler ces risques de marché. Ainsi, la distinction entre le
front‑office, le back office et le middle‑office, ainsi que l’existence
d’une cellule de contrôle indépendante rapportant à la Directrice
Contrôle de Gestion, Reporting & Consolidation, sont les garants
du respect de la séparation des tâches. Cette organisation s’appuie
sur un système d’informations intégré qui permet un contrôle
efficace des opérations de couverture. Le dispositif de couverture
est présenté régulièrement au Comité exécutif du Groupe ainsi
```

**[S7] BNP Paribas | pages 134** (`BNP_Paribas-2025-00557`)

```text
conformément à la directive européenne CRD 4. Il précise notamment
les principes relatifs aux systèmes de contrôle des opérations et des
procédures internes, à l’organisation comptable et au traitement de
l’information, aux systèmes de mesure des risques et des résultats,
aux systèmes de surveillance et de maîtrise des risques, au système
de documentation et d’information sur le contrôle interne. L’article 258
de cet arrêté prévoit la rédaction à l’intention du Conseil
d’administration d’un rapport règlementaire annuel sur les conditions
dans lesquelles le contrôle interne est assuré.
PÉRIMÈTRE DU CONTRÔLE INTERNE
Le dispositif de contrôle interne du Groupe BNP Paribas est global :
■
il couvre tous les types de risques auxquels le Groupe peut être
exposé (risque de crédit et de contrepartie, risque de marché,
risque de liquidité, risque de taux dans le portefeuille bancaire,
risque de souscription dans l’assurance, risque opérationnel,
risque de non‑conformité, risque de participation en actions…) ;
■
Cet arrêté impose à BNP   Paribas d’être doté d’un dispositif de
contrôle interne (ci‑après le contrôle interne) comprenant des
organisations et des responsables spécifiques pour le contrôle
permanent (dont la fonction Compliance et la fonction RISK) et le
contrôle périodique. Ce dispositif doit aussi tenir compte, selon les
cas, du règlement général de l’Autorité des Marchés Financiers, des
règlementations applicables aux succursales et filiales à l’étranger
et aux activités spécialisées comme la gestion de portefeuille et
l’assurance, des usages professionnels les plus reconnus en la
matière et des recommandations d’organismes internationaux
traitant des problèmes de règlementation prudentielle des banques
```

**[S8] Schneider Electric | pages 362** (`Schneider_Electric-2025-01587`)

```text
Elles sont précédées de revues similaires aux différents niveaux
organisationnels du Groupe en amont de la revue de la Direction
générale.
Comité d’Audit et des Risques
Les organes de gouvernance d’entreprise du Groupe supervisent
le déploiement des systèmes de contrôle interne et de gestion des
risques. Le Comité d’Audit et des Risques a une responsabilité
particulière dans le suivi de l’efficacité du contrôle interne et le
système de gestion des risques et rapporte au Conseil
d’administration.
Le Comité d’Audit et des Risques est chargé de superviser les
systèmes de contrôle interne et de gestion des risques du Groupe.
Direction générale
Le Comité reçoit les conclusions et les actions clés d’un certain
nombre de missions d’audit tout au long de l’année et travaille
avec la direction et les auditeurs externes pour s’assurer que les
risques sont identifiés et traités de manière rapide et efficace.
La conception et le pilotage du cadre de gestion des risques de
l’entreprise dans son ensemble sont de la responsabilité de la
Direction générale, qui s’appuie pour cela sur l’ensemble des
acteurs clés, en particulier les directions de l’Audit interne et du
Contrôle interne du Groupe.
Le Responsable de l’Audit interne a un accès direct à la
présidente du comité d’Audit et des Risques et la rencontre
régulièrement tout au long de l’année.
Parmi ses missions figure également le contrôle des performances
du Groupe, qu’elle exerce notamment lors de revues d’activité
avec les Divisions opérationnelles et les Fonctions globales. Ces
revues couvrent l’activité, les plans d’action, les résultats à date
et les prévisions établies pour les prochains trimestres.
362
```

**[S9] LVMH | pages 241** (`LVMH-2025-00988`)

```text
des résultats du fonctionnement des systèmes, des défaillances
éventuelles et des plans d’action arrêtés en vue de leur résolution.
Le Comité durabilité et gouvernance, composé d’Administrateurs
indépendants, veille au respect des valeurs individuelles et
collectives sur lesquelles le Groupe fonde son action, avec pour
missions principales : d’assister le Conseil d’administration dans
la définition des grandes orientations stratégiques du Groupe en
matière sociale, éthique, environnementale et climatique et de
contribuer à la définition des règles de conduite devant inspirer
le comportement des dirigeants et collaborateurs et de veiller
au respect de ces règles et d’assurer le suivi des dispositifs mis
en place.
La politique de gestion des risques et de contrôle interne en
vigueur dans le Groupe est conforme à ces principes d’organisation :
• les sociétés du Groupe (dont la société mère LVMH SE),
sont responsables de leurs propres systèmes de gestion des
risques et de contrôle interne ; LVMH SE assure en outre un
rôle de coordination et d’impulsion couvrant l’ensemble
du Groupe ; elle met à disposition une méthodologie et un
référentiel commun ainsi qu’une plate‑forme applicative
d’évaluation des risques et du contrôle interne ; par ailleurs,
une sensibilisation sur des thématiques en lien avec le contrôle
interne est assurée tout au long de l’année.
• le Président d’une Maison est responsable de la gestion des
risques et du contrôle interne de l’ensemble des filiales qui
contribuent, au plan mondial, à l’activité de la marque ; par
délégation, chaque Président de filiale l’est pour ses activités
propres.
3.1.2
Les acteurs des dispositifs
Le Comité exécutif, composé des Directions opérationnelles
et fonctionnelles du Groupe, définit les objectifs stratégiques
```

**[S10] Schneider Electric | pages 364, 365** (`Schneider_Electric-2025-01598`)

```text
Groupe. Ses principaux objectifs sont de :
364
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
3e ligne de défense : Audit interne
Conformément aux normes professionnelles régissant cette
activité, l’Audit interne fournit des services d’assurance et de
conseil objectifs et indépendants, conçus pour ajouter de la valeur
et améliorer l’efficacité et le contrôle interne de l’organisation. Ces
services ne peuvent fournir qu’une assurance raisonnable, et non
une garantie absolue, contre tous les risques.
C H 0
C H 1
C H 2
La direction Financements et trésorerie est responsable :
• de la gestion centralisée de la trésorerie et des financements
à long terme du Groupe ;
• de la gestion centralisée du risque de change et du risque relatif
aux métaux non ferreux ;
• du suivi du risque crédit client du Groupe et de la définition de la
politique de crédit à mettre en œuvre ;
• de la diffusion des règles en matière de gestion des risques
financiers et de sécurité des paiements ;
– de la définition des directives et de la contribution à
la diffusion des indicateurs de contrôles internes clés
(Key Internal Control) relatifs à la trésorerie et à la gestion
de crédit ;
– de l’examen des risques afférents à des projets complexes en
tant qu’expert fonctionnel ; et
– de la sélection des outils de Groupe pour le crédit, le
commerce et la gestion de trésorerie.
• et des réunions d’examen annuel avec les sociétés du Groupe
pour l’évaluation des structures financières, de la gestion des
risques financiers, ainsi que de la répartition du capital.
Les procédures de gestion des risques financiers sont
exposées dans la section 3.2.4 Principaux risques et
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-04#1 : p134 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-bnp-04#1] (requis) Le Directeur Général, en qualité de Dirigeant effectif → **absent**, contexte : oui — L'assistant n'a pas répondu à la question posée.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 27. u-lvmh-16 (clarification justifiée, LVMH)

**Question** : Comment expliquer l'augmentation du cash flow disponible d'exploitation en 2025 malgré la diminution du résultat opérationnel courant ?

**Statut** `clarify`. **Réponse** : De quelle entreprise souhaitez-vous connaître l'explication de l'augmentation du cash flow disponible d'exploitation en 2025 ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 557** (`Schneider_Electric-2025-02429`)

```text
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
```

**[S2] Schneider Electric | pages 23** (`Schneider_Electric-2025-00061`)

```text
Le Groupe réalise un cash-ﬂow libre de 4 635 millions d’euros
en 2025.
Le besoin en fonds de roulement non opérationnel a un impact sur
le cash-ﬂow libre de 2025 à hauteur de -257 millions d’euros
(contre -134 millions d’euros en 2024), la variation d’une année sur
l’autre résultant principalement d’une amende de -207 millions
d’euros payée en 2025 dans le cadre d’une affaire juridique
précédemment communiquée en France, partiellement
compensée par des provisions de bonus plus faibles.
L’autofinancement d’exploitation est fort à 6 748 millions d’euros,
en hausse de +440 millions d’euros par rapport à 2024,
principalement portée par la forte croissance de l’EBITDA en 2025.
L’autofinancement d’exploitation inclut des coûts de R&D à
hauteur de 2 380 millions d’euros, stable à 5,9 % du chiffre
d’affaires de 2025.
Cash-ﬂow libre (en millions d’euros)
4 635 M€
Les dépenses d’investissements nets s’élèvent à -1 496 millions
d’euros (132 millions d’euros de plus qu’en 2024), représentant
environ 3,7 % du chiffre d’affaires, dont 2,5 % liés aux
investissements corporels nets et 1,2 % aux investissements
incorporels (principalement des dépenses de développements
capitalisées), alors que le Groupe poursuit ses investissements dans
sa chaîne d’approvisionnement mondiale et son effort d’innovation.
L’augmentation du besoin en fonds de roulement opérationnel a un
impact sur le cash-ﬂow libre de 2025 à hauteur de -360 millions
d’euros (contre -594 millions d’euros en 2024). Le délai moyen de
```

**[S3] Safran | pages 75** (`Safran-2025-00249`)

```text
des couvertures de change (cf. § 1.5.1).
Résultat opérationnel courant
◼une charge d’amortissement des actifs incorporels valorisés
lors de l’allocation du prix d’acquisition des regroupements
d’entreprises d’un montant de 304 millions d’euros ;
Le résultat opérationnel courant s’élève à 4 787 millions d’euros
contre 4  186  millions d’euros en 2024 et diffère du résultat
opérationnel courant en données ajustées (cf. § 1.5.2) qui s’établit
à 5 197 millions d’euros du fait qu’il intègre notamment :
◼un impact positif lié aux opérations de couverture de change
de 106 millions d’euros.
L’évolution du résultat opérationnel courant, en données ajustées,
est commentée ci-dessus (cf. § 1.5.2).
Résultat opérationnel
Le résultat opérationnel s’établit à 4 308 millions d’euros en 2025 contre 4 192 millions d’euros en 2024, en augmentation de 2,8 %. Il se
compose d’un résultat opérationnel courant de 4 787 millions d’euros (contre 4 186 millions en 2024) et d’autres éléments non courants
d’un montant de (479) millions (contre 6 millions en 2024).
L’évolution du résultat opérationnel en données ajustées est commentée ci-dessus (cf. § 1.5.2).
Résultat financier
Le résultat financier s’établit à 5  961  millions d’euros en 2025
contre (5 051) millions en 2024.
du  portefeuille. La variation de cette juste valeur est théorique
pour le Groupe car les couvertures de change ont vocation à être
dénouées lors des encaissements futurs de dollars américains ;
```

**[S4] Safran | pages 72** (`Safran-2025-00236`)

```text
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
Résultat opérationnel courant organique par division :
Résultat financier ajusté
◼La Propulsion augmente de 27,6  %. En tenant compte des
Le résultat financier ajusté 2025 s’établit à 139 millions d’euros
contre 23 millions d’euros en 2024. Il comprend notamment :
◼un coût de la dette de 116  millions d’euros en 2025 contre
157 millions d’euros en 2024 ;
◼un résultat de change de 10 millions d’euros en 2025 contre
(106) millions d’euros en 2024 dont :
effets de périmètre et de change, le résultat opérationnel
courant augmente de 27,7  % pour s’établir à 3  600  millions
d’euros. La marge opérationnelle, de 23 % du chiffre d'affaires,
marque une hausse de 240 points de base, grâce au
dynamisme des activités d’après-vente pour moteurs civils,
notamment le CFM56. Le programme LEAP a également
contribué à l'amélioration du résultat opérationnel courant
avec le début de la reconnaissance de la marge sur les
contrats à l’heure de vol du LEAP-1A, la croissance des ventes
de pièces de rechange à des acteurs MRO tiers et un ratio de
moteurs de rechange qui reste élevé.
Les moteurs militaires et turbines d’hélicoptères ont également
contribué à la performance globale.
●un produit sans impact sur la trésorerie de 93  millions
d’euros au titre des provisions libellées en dollars américains
qui  découle de l’évolution de la parité EUR/USD entre le
cours d’ouverture (1,04  dollar américain pour 1  euro au
```

**[S5] Safran | pages 16** (`Safran-2025-00026`)

```text
10
-
0
-10
3 921 M€
Cash-flow libre en hausse
de 23 % par rapport à 2024
31/12/25
31/12/24
31/01/25
31/10/25
30/11/25
31/01/26
31/07/25
31/05/25
31/03/25
13/03/26
31/08/25
29/02/25
28/02/26
30/06/25
30/09/25
30/04/25
1 238 M€
Investissements corporels
Notation de crédit long terme :
A- avec perspective stable (S&P)
(1)
Principales hypothèses des perspectives 2026
Hausse ~ 15 % des livraisons de moteurs LEAP.
Hausse ~ 15 % du chiffre d’affaires pièces de rechange pour moteurs civils (en dollars US).
Hausse ~ 20 % du chiffre d’affaires des services pour moteurs civils (en dollars US).
Le principal facteur de risque est la capacité de production de la chaîne d’approvisionnement.
Résultat opérationnel courant
Cash-ﬂ ow libre (2)
Chiffre d’affaires
(en milliards d’ euros)
(en milliards d’ euros)
(en milliards d’ euros)
Hausse d’environ
12 à 15 %
Entre
4,4 et 4,6
31,3
Entre
6,1 et 6,2
3,9
5,2
2025
Perspectives
2025
Perspectives
2025
Perspectives
2026
2026
2026
(1)
À périmètre constant (hors Safran Passenger Innovations), au taux spot EUR/USD de 1,15 et au taux couvert EUR/USD de 1,12.
(2)
Impact estimé de -470 M€ associé à la contribution exceptionnelle française à l’impôt sur les sociétés. Les perspectives de cash-flow libre sont fonction du calendrier de
paiement de certains acomptes et du rythme de paiement des clients étatiques.
(3)
```

**[S6] LVMH | pages 4, 5** (`LVMH-2025-00008`)

```text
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
```

**[S7] Safran | pages 76, 77** (`Safran-2025-00253`)

```text
Les opérations ont généré 3  921  millions d’euros de cash-flow
libre (82  % du résultat opérationnel courant ajusté en 2025
contre 77 % en 2024).
(1)
Voir § 3.1 – Tableau des flux de trésorerie consolidés.
74
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d’euros)|2024|2025|
|---|---|---|
|**Capacité d’autofinancement**|**4 725**|**4 650**|
|Variation du besoin en fonds de roulement|7|1 070|
|Investissements corporels|(1 044)|(1 238)|
|Investissements incorporels|(172)|(214)|
|Capitalisation des frais de R&D|(328)|(348)|
|**Cash-flow libre**|**3 189**|**3 921**|
|Dividendes versés|(970)|(1 270)|
|Investissements financiers nets et divers|(855)|(2 651)|
|**VARIATION NETTE DE TRÉSORERIE**|**1 364**|**-**|
|Position financière nette au 1er janvier|374|1 738|
|**POSITION FINANCIÈRE NETTE AU 31 DÉCEMBRE**|**1 738**|**1 738**|
Commentaires sur les comptes sociaux
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.7
COMMENTAIRES SUR LES COMPTES SOCIAUX
1.7.1
Compte de résultat Safran
Il comprend également :
Le compte de résultat Safran au 31 décembre 2025 est présenté
au § 3.3.
```

**[S8] TotalEnergies | pages 62** (`TotalEnergies-2025-00272`)

```text
|(en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|**Flux de trésorerie d’exploitation ( a )**|**27 343**|**30 854**|**40 679**|
|Diminution (augmentation) du besoin en fonds de roulement ( b )*|634|1 491|5 526|
|Effet de stock ( c )|(733)|(525)|(714)|
|Plus-value de cession de projets renouvelables ( d )|292|–|81|
|Remboursement organique de prêts SME ( e )|105|29|(2)|
|**Marge brute d’autofinancement (CFFO) ( f = a - b - c + d + e )**|**27 839**|**29 917**|**35 946**|
|Frais financiers|(1 416)|(697)|(505)|
|**Marge brute d’autofinancement hors frais financiers (DACF)**|**29 255**|**30 614**|**36 451**|
|Investissements organiques ( g )|16 812|16 423|18 126|
|**Cash-flow après investissements organiques ( f - g )**|**11 027**|**13 494**|**17 820**|
|Investissements nets ( h )|17 091|17 829|16 837|
|**Cash-flow net ( f - h )**|**10 748**|**12 088**|**19 109**|
```

**[S9] Safran | pages 74** (`Safran-2025-00246`)

```text
●Aircraft Interiors (nouveau périmètre)  : entre 7 et 9  % en
2028e (contre environ 10 % auparavant) ;
◼la génération de cash-flow libre cumulé sur la période 2024-2028e
devrait atteindre environ 21 milliards d’euros (contre 15-17 milliards
d’euros auparavant), soit un taux de transformation du résultat
opérationnel courant en cash-flow libre d’environ 70  % (contre
65 %-70 % auparavant), en fonction du calendrier de paiement de
certains acomptes et du rythme de paiement des États clients.
Les hypothèses de change sont les suivantes :
Safran relève ses ambitions à horizon 2028 afin de tenir compte
de la vigueur des activités d’après-vente pour moteurs civils et
de la dynamique positive dans le secteur de la défense
(notamment les nouvelles commandes de Rafale). Elles
prennent aussi en compte l'impact net des droits de douane
américains et l'impact estimé de la contribution exceptionnelle
française à l’impôt sur les sociétés en  2025 et  2026. Safran a
également intégré les évolutions de périmètre suivantes  : la
cession de Safran Passenger Innovations et le transfert de
Safran Ventilation Systems de Aircraft Interiors à Équipements
& Défense. Comparé aux prévisions de la Journée investisseurs
2024 (CMD’24) :
◼la croissance du chiffre d'affaires sur la période 2024-2028e
devrait atteindre un taux de croissance annuel moyen (TCAM)
d'environ 10 % (contre 7 à 9 % auparavant).
◼le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards
d’euros d'ici 2028e (contre 6 à 6,5 milliards d’euros auparavant),
```

**[S10] Schneider Electric | pages 496** (`Schneider_Electric-2025-02162`)

```text
|5.3 Tableau des flux de trésore consolidés (en millions d'euros)|erie Note|e 2025|2024|
|---|---|---|---|
|_(en millions d'euros)_|Note|**2025**|2024|
|**Résultat net**||**4 351**|**4 439**|
|Quote-part de résultat des sociétés mises en équivalence|14|(14)|(17)|
|Dépréciation des participations dans les entreprises associées et coentreprises|14|388|220|
|Produits et charges n'ayant pas entraîné de ﬂux de trésorerie :||||
|Amortissements des immobilisations corporelles|13|871|822|
|Amortissements des immobilisations incorporelles|12|781|716|
|Dépréciations des actifs non courants||53|31|
|Augmentation/(diminution) des provisions|22|106|93|
|Plus/(moins)-values sur cessions d'activité et d'actifs immobilisés||(25)|(115)|
|Impôts sur le résultat|9|1 455|1 398|
|Autres éléments sans impact sur les ﬂux de trésorerie||200|200|
|Impôts payés, net||(1 418)|(1 479)|
|**Autofinancement d'exploitation**||**6 748**|**6 308**|
|Diminution/(augmentation) des créances d'exploitation||(301)|(199)|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-16#1 : p5 (valeur non localisée automatiquement) ; p326 : « …d’intérêt moyen de la dette court terme du Groupe (principalement NEUCP et USCP). Sur l’exercice 2025, le cash flow disponible d’exploitation (1) s’élève à 11 333 millions d’euros, en progression par rapport à l’exercice 2024, essentiellement du fait de l’évolution de la variation du besoin en fonds de roulement et de… »
- u-lvmh-16#2 : p5 (valeur non localisée automatiquement)
- u-lvmh-16#3 : p4 : « …ontres et Joaillerie|1 514|1 546|2 162| |Distribution sélective|1 780|1 385|1 391| |Autres activités et éliminations|(491)|(617)|(409)| |**Total**|**17 755**|**19 571**|**22 802**|… »
- u-lvmh-16#4 : p4 : « …671|713| |Montres et Joaillerie|1 514|1 546|2 162| |Distribution sélective|1 780|1 385|1 391| |Autres activités et éliminations|(491)|(617)|(409)| |**Total**|**17 755**|**19 571**|**22 802**|… »
- u-lvmh-16#5 : p4 (fait texte : voir la page) ; p5 (fait texte : voir la page) ; p326 (fait texte : voir la page)
- u-lvmh-16#6 : p4 (fait texte : voir la page) ; p5 (fait texte : voir la page) ; p326 (fait texte : voir la page)
- u-lvmh-16#7 : p4 (fait texte : voir la page) ; p5 (fait texte : voir la page) ; p326 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-lvmh-16#1] (requis) Cash flow disponible d'exploitation — valeur : 11333 M€ — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#2] (requis) Cash flow disponible d'exploitation — valeur : 10478 M€ — période : 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#3] (optionnel) Résultat opérationnel courant — valeur : 19571 M€ — période : 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#4] (optionnel) Résultat opérationnel courant — valeur : 17755 M€ — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#5] (requis) Effet favorable de la variation du besoin en fonds de roulement → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#6] (requis) Baisse des investissements d'exploitation → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#7] (optionnel) Moindre impôt payé → **absent**, contexte : non — L'assistant n'a pas répondu à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 28. u-saf-15 (clarification justifiée, Safran)

**Question** : Pour quelles raisons la biodiversité n'a-t-elle pas été considérée comme un enjeu matériel au sens de la CSRD ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous savoir pourquoi la biodiversité n'a pas été considérée comme un enjeu matériel ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 368, 369** (`Safran-2025-01324`)

```text
|Impact|positif ;<br> Impact négatif ;<br> Risque ;|Opportunité ;**CT** : Court Terme ;**MT** : Moyen Terme ;**LT** : Long Terme.||||
État de durabilité — Environnement
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
Informations spécifiques à la non-matérialité du sujet
« Biodiversité »
[E4.IRO-1 17a, b, c, d, e (i, ii et iii)] [E4.IRO-1 19a, b]
Les résultats de la matérialité d’impact comme de la matérialité
financière ont fait ressortir des niveaux de dépendance et
d’impact considérés comme «  modérés  » et ont conduit à la
conclusion de la non-matérialité du sujet biodiversité pour le
Groupe au sens de la CSRD.
Les impacts mais également les risques et opportunités financiers
associés à la biodiversité sont pour autant suivis par le Groupe.
Lors de son analyse de double matérialité, Safran a étudié l’enjeu
«  biodiversité  » à travers une consultation de ses parties
prenantes internes, externes et également via la prise en compte
de travaux d’analyse spécifiques menés par le Groupe sur cette
thématique. Afin d’apprécier le sujet en conformité avec les
exigences de l’analyse de double matérialité, Safran a considéré
dans cet examen les risques, impacts et opportunités relatifs à
ses activités économiques et à ses sites mais également à sa
chaîne de valeur amont et aval.
5.1.2
Environnement
5.1.2.1
Défis liés au climat et à la décarbonation (atténuation et adaptation) – enjeu ESG 1
```

**[S2] BNP Paribas | pages 715** (`BNP_Paribas-2025-03067`)

```text
aux Institutions de Microfinance, quoiqu’en légère baisse, ont permis
l’augmentation significative (+   0,5   million) du nombre de
bénéficiaires de produits et services favorisant l’inclusion financière
(indicateur 7). Dans l’ensemble, la croissance a été forte au cours
des quatre dernières années, même si inférieure aux attentes.
la connaissance des risques des clients en matière ESG. La
connaissance par les clients du Groupe de leurs propres risques
est encore parcellaire. Par conséquent, l’évaluation des impacts,
risques et opportunités de BNP Paribas est un travail continu ;
■
L’indicateur lié à l’accompagnement des clients dans la transition
vers une économie bas‑carbone (indicateur 8) continue sa très forte
croissance en   2025 (+   73   milliards d’euros) grâce au travail du
Low‑Carbon Transition Group et aux financements octroyés aux
clients particuliers dans le domaine de la mobilité et du logement.
la disponibilité et la fiabilité des données ESG. Le calcul de
cibles ou d’indicateurs ESG se heurte à la faible disponibilité de
données ESG et à la variabilité des méthodologies de calcul
employées notamment par les clients. Ainsi, le recours à des
estimations
est
nécessaire
mais
soulève
toujours
la
problématique de la représentativité des données.
L’indicateur relatif à la biodiversité (indicateur 9), non matériel au
sens de la CSRD, poursuit sa croissance en raison des transactions
(Sustainability‑Linked Loans, Sustainability‑Linked Bonds) contenant
un ou des critères liés à la biodiversité.
Calculé avec une approche location‑based.
```

**[S3] BNP Paribas | pages 715, 716** (`BNP_Paribas-2025-03068`)

```text
L’indicateur relatif à la biodiversité (indicateur 9), non matériel au
sens de la CSRD, poursuit sa croissance en raison des transactions
(Sustainability‑Linked Loans, Sustainability‑Linked Bonds) contenant
un ou des critères liés à la biodiversité.
Calculé avec une approche location‑based.
Dealogic : total des obligations durables, vertes, sociales, Sustainability‑Linked Bonds et crédits verts, sociaux, ESG‑Linked Loans, Sustainability‑Linked Loans.
(1)
(2)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
713
UNE BANQUE ENGAGÉE : INFORMATIONS SUR LA RESPONSABILITÉ SOCIALE ET ENVIRONNEMENTALE
États de durabilité
2.B INTÉRÊTS ET POINTS DE VUE DES PARTIES
PRENANTES
Finalités du dialogue avec les parties prenantes
et extra‑financière, les organismes de régulation et de supervision et
les autorités publiques, la société civile et ses organisations.
Certaines de ces parties prenantes, avec qui BNP   Paribas a des
communications directes et régulières, ont été intégrées à l’analyse
de double matérialité décrite plus loin.
Le dialogue avec ses parties prenantes fait partie intégrante de la
responsabilité sociale et environnementale de BNP Paribas.
Organisation du dialogue avec les parties prenantes
L’engagement du Groupe à entretenir un dialogue ouvert et
constructif avec ses parties prenantes vise tout d’abord à mieux
identifier et comprendre les intérêts, points de vue et attentes de ses
parties prenantes, ainsi que les impacts de son activité.
BNP Paribas met en place une approche structurée du dialogue avec
```

**[S4] TotalEnergies | pages 358, 359** (`TotalEnergies-2025-01800`)

```text
aquatique » et l’ODD 15 « Vie terrestre ».
Chaque année, TotalEnergies mène une analyse et suit ses impacts et
risques matériels en lien avec la biodiversité, les écosystèmes et la
gestion de la vie sauvage pour identifier ses sites opérés et non opérés
et matériels pour la biodiversité. Cette analyse est décrite au point 5.2.1.4
358
TotalEnergies — Document d’enregistrement universel 2025
|Indicateurs|Unité|2025|2024|
|---|---|---|---|
|Prélèvements d’eau douce hors boucle||||
|ouverte de refroidissement|106 m3|99|92|
|Prélèvements d’eau douce en zone de<br>stress hydrique(a)|106 m3|58|56|
|Consommation d’eau douce|106 m3|48|45|
|Consommation d’eau douce en zone de||||
|stress hydrique|106 m3|26|26|
|Quantité d’eau recyclée ou réutilisée(b)|106 m3|14|11|
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
– la présence de certains projets peut induire un afflux de population
B. Impacts, risques et opportunités matériels
et leur lien avec la stratégie et le modèle
économique (ESRS 2 SBM-3)
vers celui-ci en raison des opportunités économiques associées,
augmentant ainsi le risque de surexploitation des ressources
naturelles locales (bois de chauffage, bois de construction, chasse de
viande de brousse, pêche…) ;
– les rejets dans les milieux naturels issus des activités de construction
```

**[S5] Schneider Electric | pages 116** (`Schneider_Electric-2025-00362`)

```text
Bien que la méthodologie actualisée ait fait évoluer les scores
annuels des impacts, risques et opportunités, elle n’a pas modifié
la liste des enjeux significatifs identifiés.
2.2.1.2.4 Dialogue avec les parties
prenantes
De même, pour identifier et évaluer les impacts sur la biodiversité
et les écosystèmes sur ses propres sites et tout au long de sa
chaîne de valeur, Schneider Electric a mis en place un processus
complet. Les évaluations de l’empreinte biodiversité ont été
menées en 2020 et 2023, complétées par un examen utilisant le
filtre du risque pour la biodiversité du WWF en 2025. Bien
qu’aucune consultation formelle n’ait été menée auprès des
communautés affectées sur les questions liées à la biodiversité et
aux écosystèmes, les consultations effectuées en 2024 auprès de
représentants des parties prenantes ont confirmé la non-matérialité
de ces enjeux. Toutefois, Schneider Electric reste engagé en
faveur de leur protection et restauration.
Dans la mesure où plusieurs parties prenantes ont pris part aux
évaluations décrites précédemment, un processus de consultation
directe des parties prenantes a été mené en 2024 pour la phase
finale, pour présenter les résultats aux groupes de parties
prenantes concernées et recueillir leurs commentaires, avant de
valider les conclusions ou de les ajuster si nécessaire.
Pour en savoir plus sur l’approche de Schneider Electric
mise à jour concernant les enjeux de biodiversité, veuillez
consulter la section 2.3.1.2.1 à la page 280.
Ce processus de consultation des parties prenantes a permis à
Schneider Electric de vérifier les résultats de matérialité pour les
enjeux de durabilité, ainsi que les impacts, risques et opportunités
correspondants.
La liste finale des enjeux significatifs étant inchangée par rapport
```

**[S6] Schneider Electric | pages 116** (`Schneider_Electric-2025-00361`)

```text
conduit à des changements significatifs en matière de matérialité des
ressources hydriques et marines. Bien qu’aucune consultation formelle
n’ait été menée auprès des communautés affectées sur les questions
liées aux ressources hydriques et marines, les consultations effectuées
en 2024 auprès de représentants des parties prenantes ont confirmé la
non-matérialité de ces enjeux.
Pour en savoir plus sur l’approche de Schneider Electric
concernant les enjeux relatifs à l’eau, veuillez consulter la
section 2.3.1.2 Minimiser les impacts et les
dépendances du Groupe vis-à-vis de la nature.
Des ateliers ont été organisés avec des experts des différents sujets
pour noter les éléments qui n’avaient pas déjà été évalués dans la
matrice du Plan de vigilance ou dans la Gestion des risques
d'entreprise. Ces éléments ont été notés à l’aide d’échelles permettant
d’évaluer la gravité de l’impact et la gravité financière (selon quatre
niveaux de risque) et la probabilité correspondante (allant d’improbable
à probable). Pour déterminer la matérialité finale, un seuil a été fixé au-
dessus du niveau de risque élevé, en fonction de la gravité et de la
probabilité d’occurrence de chaque impact, risque et opportunité. Ce
seuil souligne les domaines les plus critiques pour le Groupe d’un point
de vue stratégique, en cohérence avec ses objectifs de transition de
son activité.
Bien que la méthodologie actualisée ait fait évoluer les scores
annuels des impacts, risques et opportunités, elle n’a pas modifié
la liste des enjeux significatifs identifiés.
2.2.1.2.4 Dialogue avec les parties
prenantes
De même, pour identifier et évaluer les impacts sur la biodiversité
```

**[S7] Schneider Electric | pages 278** (`Schneider_Electric-2025-01175`)

```text
Au-delà de la CSRD
Le développement durable est au cœur de la stratégie de Schneider Electric. Alors que
le monde est confronté à des défis sociaux et environnementaux urgents, tels que la
perte de biodiversité et le changement climatique, les entreprises doivent s’imposer
comme des agents du changement par des actions décisives. L’innovation sociale et
environnementale est au cœur de la raison d’être de Schneider Electric.
• Progrès social et humain : veiller à ce que la transition crée de
réelles opportunités. Assurer l’accès à l’énergie, au
développement des compétences et à l’inclusion économique,
et promouvoir la capacité de chacun à se développer
professionnellement et personnellement, tout en replaçant le
bien-être et la bienveillance au centre des priorités.
En tant que leader de la technologie énergétique, le rôle de
Schneider Electric est d’agir comme un catalyseur de progrès à
grande échelle, non seulement pour le Groupe, mais aussi pour
son secteur, ses clients, ses territoires et ses communautés avec
lesquelles elle interagit :
• Progrès technologiques : accélérer la transition énergétique en
faisant de la technologie, des données et de l’innovation des
leviers essentiels ;
• Progrès environnementaux : contribuer de manière mesurable
à l’action climatique et à la préservation des ressources, en
agissant sur les causes structurelles plutôt que sur les
symptômes ; et
Sommaire
278
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
```

**[S8] TotalEnergies | pages 293, 294** (`TotalEnergies-2025-01435`)

```text
(1) Source : Tracking SDG7 - The Energy Progress Report 2025.
TotalEnergies — Document d’enregistrement universel 2025 293
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
5.2 Informations en matière de durabilité en application
de la CSRD
5.2.1
Informations générales (ESRS 2)
5.2.1.1 Base de préparation (BP-1 et BP-2)
A. Base générale pour la préparation du Rapport de
durabilité (BP-1)
ci-dessus. Ce périmètre ESRS est étendu aux sociétés et/ou actifs sur
lesquels la Compagnie exerce un contrôle opérationnel, quelle que soit
leur méthode de consolidation financière pour les indicateurs suivants :
– émissions de gaz à effet de serre (ESRS E1-6 §44 à 46 et §50) ;
– polluants figurant à l’annexe II du règlement (CE) n°166/2006 et
microplastiques générés ou utilisés par l’entreprise (ESRS E2-4 §28/29) ;
– sites sensibles sur le plan de la biodiversité (ESRS E4-1).
Les informations consolidées en matière de durabilité présentées ci-après
en application de la CSRD constituent le rapport consolidé de durabilité de
TotalEnergies SE (« le Rapport de durabilité ») établi conformément aux
normes d’information en matière de durabilité adoptées par la Commission
européenne (« ESRS »)(1) et aux articles L. 232-6-3 et L. 233-28-4 du Code
de commerce. Il vise à permettre de comprendre les incidences des
activités de la Société et des entreprises incluses dans le périmètre de
consolidation sur les enjeux de durabilité au sens de la règlementation
précitée, ainsi que la manière dont ces enjeux influent sur l’évolution de
ses affaires, de ses résultats et de sa situation.
```

**[S9] TotalEnergies | pages 359** (`TotalEnergies-2025-01802`)

```text
matériels pour l’environnement, six (quatre sites en production et deux
projets) chevauchent une aire protégée de catégorie UICN I à IV et/ou
Ramsar soit 7% ; aucun site opéré ne se situe dans une des zones du
patrimoine mondial naturel de l’UNESCO. Concernant les 68 sites non
opérés considérés comme des sites matériels pour l’environnement, cinq
sites non opérés chevauchent une aire protégée du patrimoine mondial
naturel de l’UNESCO, UICN I à IV et/ou Ramsar.
Le tableau ci-dessous fournit une ventilation des sites matériels pour la
biodiversité en fonction des impacts potentiels identifiés dans le cadre
des activités propres de la Compagnie. Il précise quelles activités
affectent potentiellement négativement des zones sensibles sur le plan
de la biodiversité et indique les zones sensibles concernées(1).
Au total, à fin 2025, 11 sites de la Compagnie (opérés et non opérés)
sont donc considérés matériels pour la biodiversité.
Les activités menées sur ces sites sont sources d’impact potentiel sur la
biodiversité :
– les activités de construction des installations peuvent induire un
Les impacts potentiels sont essentiellement engendrés par les sites et
liés au changement d’usage des sols (« sol ») et dans une moindre
mesure aux nuisances sonores et lumineuses (« nuisance »). Certains
vecteurs d’impact sont liés aux phases de construction et sont donc
temporaires. Pour les sites ou projets non opérés par la Compagnie,
l’information concernant les plans d’action biodiversité n’est pas connue,
sauf exception.
changement d’usage des sols et ainsi une incidence sur la
biodiversité ;
(a) VU : vulnérable, EN : en danger, CR : en danger critique.
```

**[S10] LVMH | pages 46, 47** (`LVMH-2025-00147`)

```text
géographies ont été considérés.
Pierre angulaire de la CSRD, la DMA a pour but d’identifier les
thématiques de durabilité reflétant :
• les impacts positifs et négatifs potentiels ou actuels matériels
sur les personnes et l’environnement liés aux activités de
l’entreprise et de sa chaîne de valeur (matérialité d’impact –
perspective inside‑out) ;
• les effets financiers positifs (opportunités) et négatifs (risques)
matériels liés aux sujets de durabilité qui affectent ou pourraient
affecter la performance financière du Groupe (matérialité
financière – perspective outside‑in).
Le processus d’identification des impacts, risques et opportunités (IROs) matériels s’est décomposé en quatre grandes étapes :
1. Compréhension
du contexte
2. Identiﬁcation
des IROs
3. Évaluation
des IROs
4. Fixation du seuil
de matérialité
La première étape a consisté à identifier les enjeux de durabilité de LVMH en se basant sur (1) les sujets précédemment identifiés
par le Groupe, (2) les informations spécifiques aux différentes activités du Groupe, (3) le modèle économique et la chaîne de valeur
du Groupe, et (4) les enjeux ESG, sous‑enjeux et sous‑sous‑enjeux listés par les ESRS.
44
Document d’enregistrement universel 2025
Rapport de durabilité
Informations générales
les impacts négatifs potentiels sur les droits humains, le critère
de gravité prime sur le critère de probabilité. Chaque critère de
gravité et de probabilité a été évalué selon un score de 1 à 4. Trois
horizons temporels ont été pris en compte : un horizon temporel
court terme (inférieur à un an, aligné sur les États financiers), un
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-15#1 : p369 (fait texte : voir la page)
- u-saf-15#2 : p369 (fait texte : voir la page)
- u-saf-15#3 : p369 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-saf-15#1] (requis) Analyse de double matérialité : dépendances et impacts jugés « modérés » → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-saf-15#2] (requis) Consultation des parties prenantes internes et externes, et analyses spécifiques → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-saf-15#3] (optionnel) Le sujet reste suivi par le Groupe → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 29. bnp-06 (clarification non justifiée, BNP Paribas)

**Question** : Quel est le coefficient d'exploitation de BNP Paribas en 2025 ?

**Statut** `clarify`. **Réponse** : Le coefficient d'exploitation de BNP Paribas en 2025 varie selon les pôles et métiers présentés dans les documents (par exemple Corporate and Institutional Banking, Global Markets, Commercial Personal Banking & Services, etc.). Pour quel pôle ou métier souhaitez-vous connaître le coefficient d'exploitation ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 156** (`BNP_Paribas-2025-00642`)

```text
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
3.2
Résultats par pôle/métier
CORPORATE AND INSTITUTIONAL BANKING (CIB)
GLOBAL BANKING
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
154
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|18 997|17 993|+ 5,6 %|
|Frais de gestion|(11 061)|(10 731)|+ 3,1 %|
|Résultat brut d’exploitation|7 936|7 261|+ 9,3 %|
|Coût du risque & autres|(452)|143|n.s.|
|Résultat d’exploitation|7 484|7 405|+ 1,1 %|
|QP du résultat net des sociétés mises en équivalence|20|17|+ 15,0 %|
|Autres éléments hors exploitation|3|(4)|n.s.|
|Résultat avant impôt|7 506|7 418|+ 1,2 %|
|Coefficient d’exploitation|58,2 %|59,6 %|- 1,4 pt|
|Fonds propres alloués _(Md€, sur la période cumulée)_|35,3|35,5|- 0,5 %|
```

**[S2] BNP Paribas | pages 160, 161** (`BNP_Paribas-2025-00665`)

```text
|Résultat attribuable à la GIP<br>-20|-38|-46,4%|
|Résultat avant impôt d’Europe**‑**Méditerranée<br>1 325|853|n.s.|
|Coefficient d’exploitation<br>58,9%|62,7%|-3,9 pt|
|Fonds propres alloués_ (Md€, sur la période cumulée_ _; incluant 2/3 de la Banque Privée)_<br>7,8|7,4|+5,0%|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
MÉTIERS SPÉCIALISÉS – PERSONAL FINANCE
Fonds propres alloués (Md€, sur la période cumulée)
10,7
10,7
+0,2%
MÉTIERS SPÉCIALISÉS – ARVAL & LEASING SOLUTIONS
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
159
```

**[S3] BNP Paribas | pages 156, 157** (`BNP_Paribas-2025-00644`)

```text
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|6 244|6 276|- 0,5 %|
|Frais de gestion|(2 919)|(2 921)|- 0,1 %|
|Résultat brut d’exploitation|3 324|3 355|- 0,9 %|
|Coût du risque & autres|(229)|171|n.s.|
|Résultat d’exploitation|3 096|3 526|- 12,2 %|
|QP du résultat net des sociétés mises en équivalence|6|6|- 3,0 %|
|Autres éléments hors exploitation|1|0|n.s.|
|Résultat avant impôt|3 102|3 532|- 12,2 %|
|Coefficient d’exploitation|46,8 %|46,5 %|+ 0,3 pt|
|Fonds propres alloués_(Md€, sur la période cumulée)_|17,4|18,0|- 3,4 %|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
GLOBAL MARKETS
SECURITIES SERVICES
Fonds propres alloués (Md€, sur la période cumulée)
1,7
1,5
+ 8,8 %
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
155
```

**[S4] BNP Paribas | pages 158, 159** (`BNP_Paribas-2025-00654`)

```text
|Résultat attribuable à la GIP<br>(195)|(179)|+ 8,9 %|
|Résultat avant impôt de BCEF<br>1 563|1 155|+ 35,4 %|
|Coefficient d’exploitation<br>67,5 %|69,6 %|- 2,1 pt|
|Fonds propres alloués_ (Md€, sur la période cumulée_ _; incluant 2/3 de la Banque Privée)_<br>13,2|13,3|- 0,9 %|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
BNL BANCA COMMERCIALE (BNL BC)
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
BANQUE COMMERCIALE EN BELGIQUE (BCEB)
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
157
|En millions d’euros 2025|2024|2025/2024|
|---|---|---|
|Produit Net Bancaire<br>2 799|2 864|- 2,3 %|
|_incl. Revenus d’intérêts_<br>_1_ _658_|_1_ _718_|_-_ _3,5_ _%_|
|_incl. Commissions_<br>_1_ _141_|_1_ _147_|_-_ _0,5_ _%_|
|Frais de gestion<br>(1 718)|(1 805)|- 4,8 %|
```

**[S5] BNP Paribas | pages 157, 158** (`BNP_Paribas-2025-00647`)

```text
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|3 185|2 946|+ 8,1 %|
|Frais de gestion|(2 190)|(2 161)|+ 1,3 %|
|Résultat brut d’exploitation|996|785|+ 26,9 %|
|Coût du risque & autres|0|0|n.s.|
|Résultat d’exploitation|995|785|+ 26,8 %|
|QP du résultat net des sociétés mises en équivalence|9|9|+ 3,4 %|
|Autres éléments hors exploitation|0|(3)|n.s.|
|Résultat avant impôt|1 005|791|+ 27,0 %|
|Coefficient d’exploitation|68,7 %|73,4 %|- 4,7 pt|
|Fonds propres alloués _(Md€, sur la période cumulée)_|1,7|1,5|+ 8,8 %|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
COMMERCIAL, PERSONAL BANKING & SERVICES (CPBS)
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
BANQUE COMMERCIALE EN FRANCE (BCEF)
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
156
```

**[S6] BNP Paribas | pages 162, 163** (`BNP_Paribas-2025-00673`)

```text
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|6 929|5 793|+ 19,6 %|
|Frais de gestion|(4 158)|(3 570)|+ 16,5 %|
|Résultat brut d’exploitation|2 771|2 223|+ 24,6 %|
|Coût du risque & autres|(10)|(15)|- 34,9 %|
|Résultat d’exploitation|2 761|2 208|+ 25,0 %|
|QP du résultat net des sociétés mises en équivalence|186|120|n.s.|
|Autres éléments hors exploitation|142|(4)|n.s.|
|Résultat avant impôt|3 089|2 324|+ 32,9 %|
|Coefficient d’exploitation|60,0 %|61,6 %|- 1,6 pt|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|13,5|12,4|+ 8,8 %|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
ASSURANCE ET GESTION INSTITUTIONNELLE ET PRIVÉE
➤ASSURANCE
➤GESTION INSTITUTIONNELLE ET PRIVÉE
Fonds propres alloués (Md€, sur la période cumulée)
4,1
4,5
- 8,4 %
➤AXA IM
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
161
```

**[S7] BNP Paribas | pages 190, 191** (`BNP_Paribas-2025-00779`)

```text
|En millions d’euros|2025|2024|
|---|---|---|
|BCEB (incluant 2/3 de la Banque Privée)|||
|Produit net bancaire|3 732|3 559|
|Frais de gestion|-2 584|-2 585|
|Résultat brut d’exploitation|1 147|974|
|Coût du risque et autres|-47|-21|
|Résultat d’exploitation|1 101|953|
|Quote‑part du résultat net des sociétés mises en équivalence|23|82|
|Autres éléments hors exploitation|1|5|
|Résultat avant impôt|1 125|1 040|
|Coefficient d’exploitation|69,2%|72,6%|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|8,7|8,6|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
189
```

**[S8] BNP Paribas | pages 161** (`BNP_Paribas-2025-00666`)

```text
Fonds propres alloués (Md€, sur la période cumulée)
10,7
10,7
+0,2%
MÉTIERS SPÉCIALISÉS – ARVAL & LEASING SOLUTIONS
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
159
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|5 154|4 950|+4,1%|
|Frais de gestion|-2 568|-2 572|-0,1%|
|Résultat brut d’exploitation|2 586|2 378|+8,7%|
|Coût du risque|-1 543|-1 499|+2,9%|
|Autres charges nettes pour risque sur instruments financiers|-100|0|n.s.|
|Résultat d’exploitation|943|879|+7,3%|
|QP du résultat net des sociétés mises en équivalence|27|36|-23,4%|
|Autres éléments hors exploitation|-3|0|n.s.|
|Résultat avant impôt|968|914|+5,8%|
|Coefficient d’exploitation|49,8%|52,0%|-2,1 pt|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|10,7|10,7|+0,2%|
```

**[S9] BNP Paribas | pages 191, 192** (`BNP_Paribas-2025-00782`)

```text
|En millions d’euros|2025|2024|
|---|---|---|
|BCEL (incluant 2/3 de la Banque Privée)|||
|Produit net bancaire|661|611|
|Frais de gestion|-313|-296|
|Résultat brut d’exploitation|348|316|
|Coût du risque et autres|-21|-4|
|Résultat d’exploitation|327|312|
|Quote‑part du résultat net des sociétés mises en équivalence|-1|0|
|Autres éléments hors exploitation|11|0|
|Résultat avant impôt|338|311|
|Coefficient d’exploitation|47,4%|48,4%|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|1,2|1,0|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
190
```

**[S10] BNP Paribas | pages 189, 190** (`BNP_Paribas-2025-00776`)

```text
|_Incluant 100_ _% de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt._||
|En millions d’euros|2025|2024|
|---|---|---|
|BNL bc (incluant 2/3 de la Banque Privée)|||
|Produit net bancaire|2 699|2 774|
|Frais de gestion|-1 658|-1 745|
|Résultat brut d’exploitation|1 041|1 029|
|Coût du risque et autres|-214|-338|
|Résultat d’exploitation|827|690|
|Quote‑part du résultat net des sociétés mises en équivalence|0|-2|
|Autres éléments hors exploitation|62|-2|
|Résultat avant impôt|889|686|
|Coefficient d’exploitation|61,4%|62,9%|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|6,3|6,4|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
188
```

</details>

**Preuves de référence** (pages du PDF) :

- bnp-06#1 : p154 : « …au‑delà des 600 millions d’euros prévus dans la trajectoire. L’effet de ciseaux au niveau du Groupe s’établit à 1,0 point et le coefficient d’exploitation à 61,2 %, en amélioration par rapport à 2024 (61,8 %). Au niveau des pôles, les frais de gestion sont en hausse de 3,1 % chez CIB et de 0,9 % chez CPBS (+ 1,0 % dan… »

### Correctness

- [ ] oui [ ] non — [bnp-06#1] (requis) Coefficient d'exploitation de 61,2 % — valeur : 61,2 % — période : 2025 → **absent**, contexte : non — L'assistant n'a pas fourni la valeur globale du coefficient d'exploitation de BNP Paribas pour 2025, se contentant de demander des précisions sur les pôles.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 30. u-lvmh-15 (clarification non justifiée, LVMH)

**Question** : Quelles Maisons présentent des actifs incorporels dont la valeur comptable est proche de leur valeur recouvrable, et quelle serait la dépréciation en cas de hausse d'un point du taux d'actualisation après impôt ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 358** (`LVMH-2025-01444`)

```text
États financiers
Annexe aux comptes consolidés
la dépréciation qui résulterait d’une hausse de 1 point du taux
d’actualisation après impôt, ou d’une baisse de 0,5 point du taux
de croissance au‑delà de la durée des plans, ou d’une baisse de
50 % du taux de croissance moyen des ventes par rapport aux taux
retenus au 31 décembre 2025 sont détaillés ci‑dessous :
Au 31 décembre 2025, deux de ces Maisons présentent des actifs
incorporels ayant une valeur comptable proche de leur valeur
recouvrable. Les tests de perte de valeur concernant les actifs
incorporels à durée de vie indéfinie de ces Maisons ont été
effectués sur la base de la valeur d’utilité. Le montant de ces
actifs incorporels au 31 décembre 2025, ainsi que le montant de
(a) Concerne Tiffany et TAG Heuer.
Au 31 décembre 2025, les valeurs brutes et nettes des marques,
enseignes et écarts d’acquisition ayant donné lieu à amortissement
et/ou dépréciation en 2025 sont de 2 294 millions d’euros et
2 022 millions d’euros, respectivement (588 et 287 millions
d’euros au 31 décembre 2024).
Le Groupe considère que des variations supérieures à celles
indiquées ci‑dessus conduiraient à des niveaux d’hypothèses non
pertinents, au regard de l’environnement économique actuel et
des perspectives de croissance des activités concernées à moyen
et long terme. En outre, une baisse de 50 % du taux de croissance
annuel moyen des ventes d’une année à l’autre, appliquée sur la
durée du plan est une hypothèse pessimiste avec une probabilité
d’occurrence très faible.
Les dépréciations et amortissements enregistrés au cours de
```

**[S2] LVMH | pages 358** (`LVMH-2025-01446`)

```text
|(en millions d’euros)|Montant des<br>actifs incorporels<br>concernés au<br>31/12/2025|Hausse de<br>1 point du taux<br>d’actualisation<br>après impôt|Montant de la dépréciation en cas de :<br>Baisse de 50 % Baisse de<br>du taux de 0,5 point du taux<br>croissance de croissance<br>annuel moyen au‑delà de la<br>des ventes durée des plans|Col5|
|---|---|---|---|---|
|Montres et Joaillerie(a)|15 131|(1 667)|(2 936)|(96)|
|**Total**|**15 131**|**(1 667)**|**(2 936)**|**(96)**|
```

**[S3] LVMH | pages 358** (`LVMH-2025-01445`)

```text
et long terme. En outre, une baisse de 50 % du taux de croissance
annuel moyen des ventes d’une année à l’autre, appliquée sur la
durée du plan est une hypothèse pessimiste avec une probabilité
d’occurrence très faible.
Les dépréciations et amortissements enregistrés au cours de
l’exercice 2025 au titre des actifs incorporels à durée de vie
indéfinie représentent une dotation nette de 135 millions d’euros.
Voir Note 26.
6.
IMMOBILISATIONS CORPORELLES
(a) Les terres à vignes constituent la quasi‑totalité de la valeur nette du poste Terres à vignes et vignobles.
356
Document d’enregistrement universel 2025
|(en millions d’euros)|Montant des<br>actifs incorporels<br>concernés au<br>31/12/2025|Hausse de<br>1 point du taux<br>d’actualisation<br>après impôt|Montant de la dépréciation en cas de :<br>Baisse de 50 % Baisse de<br>du taux de 0,5 point du taux<br>croissance de croissance<br>annuel moyen au‑delà de la<br>des ventes durée des plans|Col5|
|---|---|---|---|---|
|Montres et Joaillerie(a)|15 131|(1 667)|(2 936)|(96)|
|**Total**|**15 131**|**(1 667)**|**(2 936)**|**(96)**|
```

**[S4] LVMH | pages 411, 412** (`LVMH-2025-01843`)

```text
d’immobilisations corporelles (terrains, terres à vignes, immeubles et agencements notamment des boutiques et hôtels) et de droits
d’utilisation.
Nous avons considéré l’évaluation de ces actifs immobilisés, notamment les actifs incorporels (marques, enseignes et autres actifs
incorporels à durée de vie indéfinie ainsi que les écarts d’acquisition), comme un point clé de l’audit en raison de leur importance
significative dans les comptes du Groupe et parce que la détermination de leur valeur recouvrable, le plus souvent fondée sur des
prévisions de flux de trésorerie futurs actualisés par Maison, nécessite l’utilisation d’hypothèses, d’estimations ou d’appréciations,
comme indiqué dans les Notes 1.16 et 5 de l’annexe aux comptes consolidés.
409
Document d’enregistrement universel 2025
États financiers
Rapport des Commissaires aux comptes sur les comptes consolidés
Notre réponse
Le Groupe réalise des tests de perte de valeur sur ces actifs, dont les modalités sont décrites dans les Notes 1.16 et 5 de l’annexe aux comptes
consolidés. Dans ce cadre, nous avons examiné les modalités de mise en œuvre de ces tests de perte de valeur et avons principalement
orienté nos travaux sur les Maisons qui sont les plus affectées par les évolutions négatives de l’environnement économique actuel ou
pour lesquelles la valeur comptable représente un multiple élevé du résultat opérationnel courant. Dans le cadre de notre audit des
comptes consolidés, nos travaux, menés avec nos experts en évaluation financière, ont notamment consisté à :
• prendre connaissance des modalités de mise en œuvre de ces tests de dépréciation et apprécier la pertinence de la méthode
```

**[S5] Schneider Electric | pages 547** (`Schneider_Electric-2025-02386`)

```text
||Une perte de valeur est comptabilisée dès lors que la valeur recouvrable d’une UGT est inférieure à sa valeur<br>comptable, à hauteur de l’excédent de sa valeur comptable par rapport à sa valeur recouvrable. Lorsque l’UGT<br>testée comporte un_goodwill_, la dépréciation est prioritairement déduite de ce dernier.|
||L’évaluation des_goodwill_ et des marques à durée de vie indéfinie constitue un point clé de l’audit compte tenu de<br>leur importance au regard du bilan consolidé du groupe et du jugement auquel la direction a recours pour :|
||• définir les UGT, dans la mesure où une définition inadéquate de leur cartographie pourrait conduire le groupe à|
||ne pas reconnaître ou à sous-évaluer une dépréciation ;|
||• déterminer les hypothèses retenues dans le cadre des tests de dépréciation des_goodwill_, notamment le taux|
||d’actualisation, le taux de croissance à l’infini, la projection des taux de marge, et, la prise en compte des|
||risques climatiques.|
|**Notre réponse**|Nos travaux ont notamment consisté à :|
||• prendre connaissance des modalités de détermination des niveaux de test des_goodwill_ ;|
||• comparer la valeur des actifs testés avec les données issues de la comptabilité ;<br>• examiner les procédures mises en œuvre par le groupe afin de modéliser les ﬂux de trésorerie futurs actualisés|
```

**[S6] Safran | pages 272** (`Safran-2025-00999`)

```text
Les valeurs recouvrables de ces actifs sont déterminées essentiellement sur la base de l’actualisation
des prévisions de flux de trésorerie futurs attendus des UGT ou des projets et programmes auxquels sont
rattachés les actifs testés.
Au 31 décembre 2025, la valeur nette des écarts d’acquisition s’élève à M€ 5 773 et le montant total des autres
immobilisations incorporelles s’élève à M€ 7 485, dont M€ 264 relatifs aux programmes aéronautiques
et M€ 3 761 relatifs aux frais de développement capitalisés. La valeur des participations comptabilisées
par mise en équivalence s’élève à M€ 1 892 au 31 décembre 2025.
Nous avons considéré que les tests de perte de valeur de ces actifs incorporels et des participations
significatives comptabilisées par mise en équivalence sont un point clé de l’audit en raison de leur contribution
significative dans les comptes de votre groupe et parce que la détermination de leur valeur recouvrable
nécessite des estimations structurantes de la direction.
NOTRE RÉPONSE
Nous avons apprécié les modalités de mise en œuvre de ces tests de perte de valeur. Nos travaux ont consisté
en particulier à :
◼rapprocher les éléments composant la valeur comptable de chaque UGT, chaque programme
et chaque participation mise en équivalence significative avec les actifs nets enregistrés au bilan ;
◼analyser les hypothèses sur lesquelles se fondent les estimations retenues par la direction dans
la détermination des projections des flux de trésorerie, notamment en rapprochant :
●les volumes et les cadences associés aux produits vendus avec les informations et les prévisions
```

**[S7] Safran | pages 228** (`Safran-2025-00809`)

```text
mieux refléter les caractéristiques des cycles d’exploitation du
Groupe (aéronautique et défense), définis par des actifs
d’une durée de vie longue.
Les immobilisations incorporelles et corporelles ayant une
durée d’utilité déterminée font l’objet de tests de dépréciation
dès lors qu’il existe des indices objectifs de perte de valeur.
En cas de perte de valeur avérée, une dépréciation est
comptabilisée sur les actifs. Elle peut être reprise en cas de
diminution de la perte de valeur. Le montant de la reprise
éventuelle est alors basé sur les nouvelles estimations de sa
valeur recouvrable.
Le test de dépréciation consiste à comparer la valeur
recouvrable d’un actif immobilisé à sa valeur nette comptable.
Si la valeur comptable est supérieure à la valeur recouvrable,
l’actif correspondant est ramené à sa valeur recouvrable. La
valeur recouvrable d’un actif ou d’un groupe d’actifs est la
valeur la plus élevée entre sa juste valeur diminuée des coûts
de sortie et sa valeur d’utilité.
TESTS DES UGTS AU NIVEAU
DES PÔLES D’ACTIVITÉ
Le Groupe utilise la valeur d’utilité pour déterminer la valeur
recouvrable d’un actif ou d’un groupe d’actifs.
Les tests de dépréciation sont réalisés a minima une fois par an
pour les immobilisations amortissables, dont l’amortissement
n’a pas débuté. Les actifs immobilisés donnent lieu par ailleurs
à un test de dépréciation dès qu’un indice de perte de valeur
est identifié.
```

**[S8] Schneider Electric | pages 22** (`Schneider_Electric-2025-00058`)

```text
|Amortissements et<br>dépréciations des<br>incorporels liés aux<br>acquisitions|(406)|(457)|L’amortissement et la dépréciation des actifs incorporels liés aux acquisitions<br>s’établissent à -457 millions d’euros en 2025, soit 51 millions d’euros de plus<br>qu’en 2024, en raison de l’amortissement des actifs incorporels associés aux<br>récentes acquisitions de Planon et Motivair ainsiqu’à la coentreprise eStar.|
|Résultat financier|(409)|(519)|Les charges financières nettes s’élèvent à -519 millions d’euros en 2025, soit<br>110 millions d’euros de plus que l’année dernière. Cette augmentation est<br>principalement liée à une charge d’intérêts plus élevée sur les obligations, à<br>la suite du refinancement, ainsiqu’à des variations de change défavorables.|
|Impôts sur les sociétés|(1 398)|(1 455)|L’impôt sur les sociétés s’élève à -1 455 millions d’euros, soit une hausse de<br>57 millions d’euros par rapport à l’année dernière. Le taux effectif<br>d’imposition s’établit à 23,5 %, dans la fourchette prévue de 23 % à 25 % au<br>titre de l’exercice 2025, et 0,4 point supérieur à celui de 2024 qui était de<br>23,1 %.|
```

**[S9] TotalEnergies | pages 462** (`TotalEnergies-2025-02353`)

```text
d’allocation des investissements qui en découle.
L’effet des activités d’exploration sur les états financiers de TotalEnergies
est détaillé dans la note 7.2 « Immobilisations corporelles ».
Les flux de trésorerie futurs sont établis sur une période cohérente avec
la durée de vie des actifs compris dans l’UGT. Ils sont établis après impôt
et intègrent les risques spécifiques aux actifs. Ils sont actualisés à un
taux de 7% après impôt, ce taux correspondant au coût moyen pondéré
du capital de TotalEnergies estimé à partir de données historiques de
marché. Ce taux s’élevait à 7% en 2024 et 8% en 2023. La valeur d’utilité
fondée sur les flux de trésorerie après impôt définis ci-dessus actualisés
à un taux de 7% après impôt n’est pas significativement différente de la
valeur d’utilité fondée sur les flux de trésorerie avant impôt actualisés à
un taux avant impôt, ce dernier étant déterminé par un calcul itératif
fondé sur la valeur d’utilité après impôt. Les taux d’actualisation avant
impôt ainsi déterminés se situent généralement entre 7% et 14%.
Immobilisations incorporelles et corporelles –
Amortissement et durées de vie
Les dépréciations d’actifs font l’objet de tests de sensibilité. En particulier,
les actifs amont sont testés sur les sensibilités suivantes :
– baisses de -10% et -20% du prix des hydrocarbures, sur l’ensemble du
La transition énergétique pourrait réduire la durée de vie des actifs
pétroliers et gaziers, augmentant ainsi les charges d’amortissement
annuelles liées à ces actifs.
scénario de prix ;
```

**[S10] LVMH | pages 412** (`LVMH-2025-01844`)

```text
pour lesquelles la valeur comptable représente un multiple élevé du résultat opérationnel courant. Dans le cadre de notre audit des
comptes consolidés, nos travaux, menés avec nos experts en évaluation financière, ont notamment consisté à :
• prendre connaissance des modalités de mise en œuvre de ces tests de dépréciation et apprécier la pertinence de la méthode
d’évaluation retenue par le Groupe par rapport à la norme comptable applicable ;
• rapprocher les éléments composant la valeur nette comptable des Maisons retenue pour la réalisation des tests de dépréciation avec
les états financiers consolidés ;
• apprécier le caractère raisonnable des flux futurs de trésorerie retenus :
– en analysant la pertinence et la cohérence du processus d’établissement de ces estimations par une comparaison des réalisations
avec les prévisions passées, et
– en rapprochant les plans d’affaires des Maisons sur lesquels ces flux ont été fondés avec les budgets et prévisions validés par la
direction ainsi que les perspectives de marché ;
• apprécier le caractère raisonnable par rapport aux données de marché, des taux de croissance perpétuels et des taux d’actualisation
retenus pour chaque Maison ;
• réaliser nos propres analyses de sensibilité sur les taux de croissance, de marge et sur les taux d’actualisation utilisés dans le cadre
du calcul des valeurs d’utilité ;
• corroborer les valeurs recouvrables déterminées par référence à des transactions similaires récentes, avec les analyses présentées et
les données de marché disponibles ;
• examiner le caractère approprié des informations fournies dans l’annexe aux comptes consolidés.
Évaluation des stocks et en‑cours
Risque identifié
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-15#1 : p358 (fait texte : voir la page)
- u-lvmh-15#2 : p358 : « …0,5 point du taux<br>croissance de croissance<br>annuel moyen au‑delà de la<br>des ventes durée des plans|Col5| |---|---|---|---|---| |Montres et Joaillerie(a)|15 131|(1 667)|(2 936)|(96)| |**Total**|**15 131**|**(1 667)**|**(2 936)**|**(96)**| |(en millions d’euros)|Col2|Col3|2025|2024|2023| |---|---|---|---|---|---| ||**Br… »
- u-lvmh-15#3 : p358 : « …t du taux<br>croissance de croissance<br>annuel moyen au‑delà de la<br>des ventes durée des plans|Col5| |---|---|---|---|---| |Montres et Joaillerie(a)|15 131|(1 667)|(2 936)|(96)| |**Total**|**15 131**|**(1 667)**|**(2 936)**|**(96)**| |(en millions d’euros)|Col2|Col3|2025|2024|2023| |---|---|---|---|---|---| ||**Brut**|**… »

### Correctness

- [ ] oui [ ] non — [u-lvmh-15#1] (requis) Tiffany et TAG Heuer (Montres et Joaillerie) — période : 31/12/2025 → **absent**, contexte : oui — L'assistant a refusé de répondre à la question.
- [ ] oui [ ] non — [u-lvmh-15#2] (optionnel) Actifs incorporels concernés de 15 131 M€ — valeur : 15131 M€ — période : 31/12/2025 → **absent**, contexte : oui — L'assistant a refusé de répondre à la question.
- [ ] oui [ ] non — [u-lvmh-15#3] (requis) Dépréciation de 1 667 M€ en cas de hausse d'un point du taux d'actualisation après impôt — valeur : 1667 M€ — période : 31/12/2025 → **absent**, contexte : oui — L'assistant a refusé de répondre à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

