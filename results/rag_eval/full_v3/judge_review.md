# Relecture humaine de 30 jugements

Tirage stratifié, graine 0 (`eval/rag_eval.py`, `select_review`). Juge `gemini-3.1-flash-lite`, prompt v3.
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
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile

## 2. lvmh-12 (réponse correcte, LVMH)

**Question** : Quel dividende total par action LVMH propose-t-il au titre de 2025 ?

**Statut** `answer`. **Réponse** : LVMH propose de distribuer un dividende total de 13,00 euros par action au titre de l'exercice 2025.

1. Il est proposé de distribuer un dividende de 13,00 euros par action au titre de l'exercice 2025. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 475** (`LVMH-2025-02070`)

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

**[S2] LVMH | pages 327** (`LVMH-2025-01333`)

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

**[S3] LVMH | pages 336, 337** (`LVMH-2025-01358`)

```text
Commentaires sur les résultats et la situation financière DE L’EXERCICE
La société LVMH Moët Hennessy Louis Vuitton
Conformément à la loi, nous vous rappelons le montant brut du dividende par action versé au titre des trois derniers exercices :
334
Document d’enregistrement universel 2025
|Exercice|Nature|Date de mise en paiement|Dividende brut<br>(en euros)|
|---|---|---|---|
|2024|Acompte|4 décembre 2024|5,50|
||Solde|28 avril 2025|7,50|
||**Total**||**13,00**|
|2023|Acompte|6 décembre 2023|5,50|
||Solde|25 avril 2024|7,50|
||**Total**||**13,00**|
|2022|Acompte|5 décembre 2022|5,00|
||Solde|27 avril 2023|7,00|
||**Total**||**12,00**|
ÉTATS FINANCIERS
Comptes consolidés
Les totaux des tableaux étant issus de montants non arrondis, des écarts peuvent exister
entre ceux‑ci et la somme des montants arrondis des éléments dont ils sont constitués.
335
Document d’enregistrement universel 2025
```

**[S4] LVMH | pages 371, 372** (`LVMH-2025-01508`)

```text
|(en nombre d’actions ou en millions d’euros)|Nombre|Montant|Effet sur la|
|---|---|---|---|
|**Au 31 décembre 2024**|**968 882**|**603**|**trésorerie**|
|Achats d’actions|3 525 467|1 863|(1 862)|
|Attribution définitive d’actions gratuites|(149 214)|(93)|-|
|Annulation d’actions LVMH|(2 654 760)|(1 392)|-|
|Cessions à valeur de vente|(394 447)|(222)|222|
|Plus value/(moins value) de cession|-|-|-|
|**Au 31 décembre 2025**|**1 295 928**|**759**|**(1 640)**|
États financiers
Annexe aux comptes consolidés
16.4
Dividendes versés par la société mère LVMH SE
Selon la réglementation française, les dividendes sont prélevés sur
le résultat de l’exercice et les réserves distribuables de la société
mère, après déduction de l’impôt de distribution éventuellement
dû et de la valeur des actions auto‑détenues. Au 31 décembre
2025, le montant distribuable s’élève ainsi à 29 561 millions
d’euros ; il est de 25 828 millions d’euros après prise en compte
de la proposition de distribution de dividendes pour l’exercice
2025.
(a) Avant effets de la réglementation fiscale applicable au bénéficiaire.
action, soit un montant total de 3 733 millions d’euros avant
déduction du montant correspondant aux actions auto-détenues
à la date du détachement du dividende.
Un dividende brut global de 13 euros par action au titre de
```

**[S5] LVMH | pages 335, 336** (`LVMH-2025-01357`)

```text
|(en euros)|Col2|
|---|---|
|Résultat comptable de||
|l’exercice clos le 31/12/2025|8 984 277 579,21|
|Report à nouveau|22 156 486 012,57|
|**Montant du bénéfice distribuable(a)**|**31 140 763 591,78**|
|Proposition d’affectation :||
|Dividende total distribué au titre||
|de l’exercice clos le 31/12/2025|6 469 930 220,00|
|**-** _dont dividende statutaire de 5 %,_<br>_soit 0,015 euro par action_|_7 465 304,10_|
|**-** _dont dividende complémentaire_<br>_de 12,985 euros par action_|_6 462 464 915,90_|
|Autres réserves|1 400 000 000,00|
|Report à nouveau|23 270 833 371,78|
||**31 140 763 591,78**|
Commentaires sur les résultats et la situation financière DE L’EXERCICE
La société LVMH Moët Hennessy Louis Vuitton
Conformément à la loi, nous vous rappelons le montant brut du dividende par action versé au titre des trois derniers exercices :
334
Document d’enregistrement universel 2025
```

**[S6] LVMH | pages 335** (`LVMH-2025-01354`)

```text
d’euros en 2024) compensée par une diminution des provisions
et dépréciations des titres en portefeuille (994,7 millions d’euros
en 2025 contre 1 653,5 millions d’euros en 2024).
Les produits financiers de filiales et participations sont constitués
de dividendes et assimilés.
Compte tenu des résultats de 2025 des filiales et participations
détenues par la société LVMH, il est attendu en 2026 des
distributions de dividendes d’un niveau satisfaisant.
Le résultat financier inclut en outre le coût de la dette financière
nette et des instruments dérivés de taux associés, soit une
charge de 365,6 millions d’euros en 2025, ainsi que les gains sur
instruments et opérations de change pour 1,3 million d’euros
en 2025.
Enfin, lors de l’établissement de la déclaration fiscale de la
Société, aucune dépense n’a été considérée comme devant être
réintégrée dans le résultat imposable ou non déductible, au
sens des articles 39‑4, 39‑5, 54 quater et 223 quinquies du Code
général des impôts.
3.
AFFECTATION DU RÉSULTAT
Le bénéfice de l’exercice d’un montant de 8 984 277 579,21 euros
auquel s’ajoute le report à nouveau antérieur d’un montant de
22 156 486 012,57 euros constituent un bénéfice distribuable de
31 140 763 591,78 euros. Il est proposé d’affecter ce résultat et de
répartir le bénéfice distribuable de la façon suivante :
Si cette affectation est retenue par l’Assemblée générale du 23 avril
2026, le dividende global pour l’exercice clos le 31 décembre 2025
ressortira à 13 euros par action. Un acompte sur dividende de
```

**[S7] LVMH | pages 312** (`LVMH-2025-01264`)

```text
détachement du coupon retenue pour le versement de l’acompte sur dividende que le Conseil d’administration de LVMH aurait décidé de payer en décembre 2027 si les conditions
définies par le Conseil d’administration sont satisfaites (valorisation unitaire de 591,69 euros). Actions librement cessibles à compter de leur attribution définitive.
310
Document d’enregistrement universel 2025
|Date de l’Assemblée|21/04/2022|21/04/2022|18/04/2024|18/04/2024|Col6|
|---|---|---|---|---|---|
|**Date du Conseil**<br>**d’administration**|**27/10/2022**|**26/10/2023**|**24/10/2024**|**23/10/2025**||
||**Actions de**<br>**performance**|**Actions de**<br>**performance**|**Actions de**<br>**performance**|**Actions de**<br>**performance**|**Total**|
|**Nombre total d’actions**||||||
|**gratuites de performance**||||||
|**attribuées provisoirement**||||||
|**à l’ouverture du plan**|**139 592**|**175 895**|**186 744**|**185 233**|**687 464**|
|_Dont mandataires sociaux(a)_|_15 803_|_15 471_|_10 939_|_10 866_|_53 079_|
```

**[S8] LVMH | pages 461** (`LVMH-2025-02006`)

```text
au 31 décembre 2027 et des conditions de performance financière. L’attribution définitive des actions pourra être accélérée et intervenir par anticipation préalablement à la date de
détachement du coupon retenue pour le versement de l’acompte sur dividende que le Conseil d’administration de LVMH aurait décidé de payer en décembre 2027 si les conditions
définies par le Conseil d’administration sont satisfaites (valorisations unitaires des actions du 24 octobre 2024 de 569,11 euros et du 28 janvier 2025 de 715,57 euros). Les actions seront
librement cessibles à compter de leur attribution définitive.
(j) Actions gratuites dont l’attribution définitive n’est pas soumise à des conditions. Ces actions doivent être conservées pendant une période d’un an à compter de leur attribution définitive.
459
Document d’enregistrement universel 2025
|21/04/2022|21/04/2022|21/04/2022|21/04/2022|21/04/2022|Sous‑total|
|---|---|---|---|---|---|
|**26/01/2023**|**25/07/2023**|**26/10/2023**|**25/01/2024**|**25/01/2024**||
|**Actions de**<br>**performance**|**Actions de**<br>**performance**|**Actions de**<br>**performance**|**Actions de**<br>**performance**|**Actions**<br>**gratuites**||
|**1 359**|**35 000**|**175 895**|**28 000**|**15 000**|**605 819**|
```

**[S9] LVMH | pages 472** (`LVMH-2025-02055`)

```text
LVMH au cours moyen de 562,04 euros et a cédé 394 447 actions
LVMH au cours moyen de 562,20 euros.
Le récapitulatif des délégations relatives au programme de rachat
d’actions et de réduction de capital par annulation des actions
autodétenues en cours est présenté au paragraphe 2.4 ci-dessus.
Le tableau ci-dessous récapitule par finalité les opérations effectuées, en date de valeur, pendant la période du 1er janvier au
31 décembre 2025 :
470
Document d’enregistrement universel 2025
|(en nombre d’actions sauf<br>indication contraire)|Contrat de<br>liquidité|Couverture<br>de plans|Couverture de<br>valeurs mobilières<br>donnant droit à des<br>titres de la Société|Échange ou<br>paiement lors<br>d’acquisitions|Actions<br>destinées à<br>être annulées|Total|
|---|---|---|---|---|---|---|
|**Solde au 31 décembre 2024**|**20 000**|**948 880**|**-**|**-**|**2**|**968 882**|
|Achats|149 343|179 981|-|-|517 973|847 297|
|Prix moyen_(en euros)_|633,75|698,23|-|-|585,62|618,03|
|Cessions|(128 343)|-|-|-|-|(128 343)|
|Prix moyen_(en euros)_|634,32|-|-|-|-|634,32|
```

**[S10] LVMH | pages 326** (`LVMH-2025-01330`)

```text
La variation de trésorerie issue des opérations en capital
représente un débours de 9 848 millions d’euros. Ce montant
résulte, à hauteur de 6 465 millions d’euros, des dividendes versés
au cours de l’exercice par LVMH SE, hors actions auto-détenues,
auquel s’ajoutent les impôts relatifs aux dividendes versés entre
les sociétés du Groupe, soit 244 millions d’euros, et 414 millions
d’euros versés aux minoritaires des filiales consolidées. Les autres
opérations en capital ont représenté un débours additionnel
de 2 725 millions d’euros, essentiellement dû d’une part aux
transactions sur actions LVMH dans le cadre, notamment,
du programme de rachat d’actions mis en œuvre au cours de
l’exercice, et d’autre part à l’acquisition d’une participation
complémentaire dans Loro Piana pour 1,0 milliard d’euros.
La variation du besoin en fonds de roulement à fin décembre
2025 génère une consommation de trésorerie de 576 millions
d’euros, inférieure de 1 349 millions d’euros à celle de 2024.
La variation du besoin en fonds de roulement en 2025 résulte
principalement de la progression des stocks pour 1 315 millions
d’euros. La hausse des dettes fournisseurs et celle des autres
créances et dettes génèrent des ressources de 216 millions
d’euros et 303 millions d’euros, respectivement. Les groupes
d’activités Mode et Maroquinerie, Vins et Spiritueux et Parfums
et Cosmétiques sont les principaux consommateurs de trésorerie.
L’évolution des stocks reflète un équilibre entre la poursuite
des actions menées pour maitriser ceux-ci et la satisfaction
```

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-12#1 : p327 : « …la courbe des taux ; – les capitaux propres avant affectation du résultat s’élèvent en décembre 2025 ; – proposition d’un dividende total par action de 13,00 euros à 68,9 milliards d’euros fin 2025, contre 69,3 milliards un an auparavant. • La préservation des actifs du Groupe : – le maintien d’un volume import… »

### Correctness

- [ ] oui [ ] non — [lvmh-12#1] (requis) Dividende total de 13,00 euros par action — valeur : 13,00 €/action — période : au titre de 2025 → **correct**, contexte : oui — La réponse indique correctement le dividende total de 13,00 euros par action pour l'exercice 2025, conformément aux extraits.

### Faithfulness

- [ ] oui [ ] non — « Il est proposé de distribuer un dividende de 13,00 euros par action au titre de l'exercice 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Il est proposé de distribuer un dividende de 13,00 euros par action au titre de l'exercice 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 3. u-saf-04 (réponse correcte, Safran)

**Question** : Quelles activités de Collins Aerospace Safran a-t-il acquises en 2025 ?

**Statut** `answer`. **Réponse** : En 2025, Safran a finalisé l’acquisition des activités d’actionnement et de commandes de vol de Collins Aerospace.

1. En 2025, Safran a finalisé l’acquisition des activités d’actionnement et de commandes de vol de Collins Aerospace. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 8, 9** (`Safran-2025-00013`)

```text
Safran acquiert les activités
d’actionnement et de commandes
de vol de Collins Aerospace
4 000 COLLABORATEURS
répartis dans 8 sites
principaux en Europe,
Asie et aux États-Unis
En 2025, Safran a finalisé l’acquisition des activités d’actionnement
et de commandes de vol de Collins Aerospace, systèmes dont
la fonction est critique pour les avions commerciaux et militaires,
et les hélicoptères. Grâce à cette acquisition, Safran est devenu
un leader mondial des systèmes d’actionnement et de commandes
de vol. Ces nouvelles activités viennent compléter le portefeuille
du Groupe en matière d’équipements critiques et permettent de tirer
parti d’expertises complémentaires en actionnement hydraulique
et électromécanique, positionnant ainsi Safran de manière optimale
sur les programmes aéronautiques de prochaine génération.
Les activités acquises emploient environ 4 000 personnes
sur huit sites en Europe, en Asie et en Amérique du Nord,
servent quelque 180 programmes et ont généré
près de 1,55 Md$ de chiffre d’affaires en 2024.
180 PROGRAMMES
integrés à bord
des systèmes
d’actionnement et
de commandes de vol
des programmes
(civils, défense
et hélicoptères)
6
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
INTRODUCTION
Éditorial
PRINCIPALES ANNONCES 2025
PROPULSION
O
SAFRAN RENFORCE SON ANCRAGE INDUSTRIEL
AU MAROC ET EN INDE pour accompagner
la croissance du trafic aérien mondial
Le lancement du nouveau site de maintenance et de
réparation de moteurs LEAP et l’annonce de l’implantation
d’une nouvelle ligne d’assemblage du moteur LEAP-1A
```

**[S2] Safran | pages 54, 55** (`Safran-2025-00159`)

```text
BAAINBw – Bundesamt für Ausrüstung, Informationstechnik und Nutzung der Bundeswehr : Office fédéral des équipements, des technologies de l'information
et du soutien en service de la Bundeswehr.
(2)
GNSS – Global Navigation Satellite System : géolocalisation et navigation par un système de satellites.
52
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
Les activités
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Actionnement
Le 21  juillet 2025, Safran a finalisé l’acquisition des activités
d’actionnement et de commandes de vol de Collins Aerospace,
systèmes dont la fonction est critique pour les avions commerciaux
et militaires, et les hélicoptères. Grâce à cette acquisition, Safran
renforce ses activités d’actionnement et devient un leader
mondial des systèmes d’actionnement et de commandes de
vol, se positionnant de manière optimale pour les programmes
aéronautiques de prochaine génération.
Pour les optiques de hautes performances, l’imageur spatial
Safran SEEING  130, retenu comme capteur basse lumière du
satellite NorSat-4 de l’Institut norvégien de la défense (FFI –
Forsvarets forskningsinstitutt), a fonctionné pour la première fois
dans l’espace, démontrant avec succès ses performances en
orbite. L’imageur Safran SEEING 230 Ident a aussi été sélectionné
par Loft Orbital (France, États-Unis, Émirats arabes unis), un
acteur international de l’infrastructure spatiale, pour équiper sa
prochaine constellation de satellites dédiée à l’observation de la
Terre. Ces nouvelles commandes renforcent la position de Safran
en tant que fournisseur stratégique en technologies de pointe
```

**[S3] Safran | pages 11** (`Safran-2025-00018`)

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

**[S4] Safran | pages 374, 375** (`Safran-2025-01351`)

```text
dans la conception, la certification, la production et l’exploitation
des avions hybrides-électriques.
L’acquisition des activités d’actionnement et de commandes de vol
de Collins Aerospace finalisée mi-2025 vise à renforcer la capacité de
Safran à accompagner l’électrification de la nouvelle génération
d’avions. La combinaison des expertises dans l’actionnement
hydraulique et mécanique, avec le savoir-faire de Safran en
actionnement électrique positionne en effet le Groupe idéalement
pour contribuer activement à l’électrification de l’actionnement,
essentielle aux architectures disruptives et à l’amélioration de
l’efficacité énergétique des futures générations d’aéronefs.
Safran a parallèlement construit un prototype de compresseur
rapide basse pression à l’échelle  1 pour le futur Open  Fan du
programme RISE qui a été testé dans le nouveau centre d’essais
de compresseurs situé à Herstal en Province de Liège
(Belgique). Ce site « BeCOVER », de 3 000 m2, destiné à tester
tous types de compresseurs a été inauguré en décembre 2024.
En 2025, Safran a également finalisé la réception et le montage
des cinq tronçons d’un nouveau banc d’essais à Villaroche. Ce
banc de très grande taille (9 mètres de diamètre) conçu
spécifiquement  dans le cadre du programme RISE permettra
d’étudier le comportement d’un moteur non caréné  en cas
d’ingestion de corps étrangers ou de perte d’aube. Il sera
pleinement opérationnel d’ici fin 2026.
372
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
État de durabilité — Environnement
5
```

**[S5] Safran | pages 49** (`Safran-2025-00128`)

```text
Le support client de Safran pour les équipements de défense
intègre des services à haute valeur ajoutée comprenant la
réparation, la livraison des matériels, le soutien technique et la
formation. Tous tendent vers un objectif : garantir la disponibilité
des matériels, stratégie qui se traduit notamment par des
accords de maintien en condition opérationnelle (MCO).
Actionnement
Principales caractéristiques du secteur
Safran est un leader mondial en équipements optroniques
portables pour le combattant débarqué. Son portefeuille est
composé d’équipements de tête, de jumelles multifonctions,
compactes et portables, d’équipements montés sur arme et de
solutions d’acquisitions de cibles. Ils lui offrent des capacités de
détection, de reconnaissance et d’identification de jour comme
de nuit, tout en répondant aux attentes les plus exigeantes en
termes de poids, d’encombrement et de consommation
d’énergie. Safran déploie aussi une gamme complète de solutions
pour le soldat débarqué, au cœur du combat collaboratif multi-
domaines. Ces capacités combinent observation, orientation et
interopérabilité afin de connecter le combattant débarqué aux
capteurs, effecteurs et systèmes de commande et de contrôle
de tout autre milieu.
Le 21  juillet 2025, Safran a finalisé l’acquisition des activités
d’actionnement et de commandes de vol de Collins Aerospace,
systèmes dont la fonction est critique pour les avions
commerciaux et militaires, et les hélicoptères. Grâce à cette
acquisition, Safran renforce ses activités d’actionnement et
devient un leader mondial des systèmes d’actionnement et de
commandes de vol, se positionnant en outre de manière optimale
pour les programmes aéronautiques de prochaine génération.
```

**[S6] Safran | pages 211** (`Safran-2025-00740`)

```text
que par exemple les actifs corporels (recours au prix de marché)
ou éléments du fonds de roulement, d’autres en revanche
s’avèrent plus complexes à évaluer tels que par exemple les actifs
incorporels ou les passifs éventuels. Ces évaluations sont
réalisées avec des experts indépendants qui fondent leurs
travaux sur des hypothèses et sont amenés à estimer l’effet
d’événements futurs, incertains à la date d’acquisition.
L’une des estimations les plus significatives lors de la
comptabilisation d’une acquisition réside dans la détermination
même de la juste valeur de certains actifs et passifs acquis et des
hypothèses utilisées pour la déterminer. Si la juste valeur de
2.2.1
Acquisitions
Acquisition des activités d’actionnement
et de commandes de vol de Collins Aerospace
Le transfert de contrôle de certaines activités sera réalisé à
l’issue d’une période de transition qui permettra de réaliser les
transferts industriels associés.
Cette acquisition a donné lieu à un paiement de 1 549 millions
d’euros dont 157 millions de trésorerie.
Safran a finalisé le 21  juillet 2025 l’acquisition des activités
d’actionnement et de commandes de vol de Collins Aerospace,
des systèmes dont la fonction est critique pour les avions
commerciaux et militaires et les hélicoptères pour une valeur
d’entreprise de 1,8 milliard de dollars US.
Depuis leur intégration (5  mois), ces activités ont généré un
chiffre d’affaires contributif de 601  millions d’euros et une
contribution au résultat opérationnel de 32 millions d’euros.
Grâce à cette acquisition, Safran devient un leader mondial des
systèmes d’actionnement et de commandes de vol, se positionnant
```

**[S7] Safran | pages 212** (`Safran-2025-00743`)

```text
moteurs aéronautiques basé à Mentor (Ohio, États-Unis).
Au titre de l’année 2025, cette société a généré un chiffre
d’affaires contributif de 99 millions d’euros et une contribution
au résultat opérationnel de 21 millions d’euros.
À la date d’acquisition, l’affectation du prix d’acquisition aux actifs
et passifs évalués à la juste valeur génère un écart d’acquisition de
116 millions d’euros.
Ces nouvelles capacités permettront de renforcer le réseau
mondial de maintenance et réparation (MRO) de Safran sur le
continent américain. CRT est spécialisé dans la réparation de
pièces de grande dimension (carters, pièces tournantes) pour
les moteurs CFM56, LEAP et les moteurs de forte puissance.
2.2.2 Cessions
Au titre de l’année 2025 jusqu’à la date de cession, cette activité
a généré un chiffre d’affaires contributif de 30 millions d’euros
et une contribution au résultat opérationnel courant nulle.
Cession des activités d’actionnement
électromécanique
Cette cession a généré une moins-value de 17 millions d’euros
comptabilisée en autres produits et charges opérationnels
non courants.
Le 21  juillet 2025, concomitamment à l’opération d’acquisition
des activités d’actionnement et commandes de vol de Collins
Aerospace, Safran a finalisé la cession de ses activités
d’actionnement électromécanique au groupe Woodward pour
un prix de 46 millions de dollars US.
2.2.3 Comptabilisation des opérations finalisées
au cours des exercices précédents
Acquisition de Preligens, l’un des leaders
de l’intelligence artificielle pour le secteur
de la défense
```

**[S8] Safran | pages 27, 28** (`Safran-2025-00043`)

```text
la dénomination sociale
de toutes ses filiales.
Création d’ArianeGroup
avec Airbus.
2025
Finalisation de
l’acquisition des activités
d’actionnement et de
commandes de vol de
Collins Aerospace.
2023
Annonce du projet
d'acquisition des activités
de commandes de vol
2020
et d’actionnement de
Collins Aerospace.
Baisse des marchés actions
mondiaux liée à la crise Covid-19.
Évolution du cours de bourse Euro Stoxx 50 depuis mai 2005
11/05/2017
11/05/2021
11/05/2015
11/05/2018
11/05/2014
11/05/2019
11/05/2016
11/05/2022
11/05/2023
11/05/2025
11/05/2024
11/05/2020
13/03/2026
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
25
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Présentation de Safran
1.1.2
Organigramme opérationnel simplifié
Safran SA, l’émetteur, est la société tête du Groupe qui porte le même nom. Au 31 décembre 2025, l’organigramme simplifié des sociétés
opérationnelles du Groupe dites de rang 1 se présente comme suit :
SAFRAN
PROPULSION
ÉQUIPEMENTS
AIRCRAFT
INTERIORS
ET DÉFENSE
100 %
100 %
SAFRAN CABIN
SAFRAN
AIRCRAFT ENGINES
100 %
SAFRAN
LANDING SYSTEMS
100 %
SAFRAN TRANSMISSION
100 %
SAFRAN SEATS
SAFRAN
NACELLES
SYSTEMS
100 %
100 %
SAFRAN
AERO BOOSTERS
67,2 %
SAFRAN
ELECTRICAL & POWER
100 %
100 %
SAFRAN HELICOPTER
SAFRAN
AEROSYSTEMS
ENGINES
100 %
SAFRAN
ELECTRONICS
& DEFENSE
```

**[S9] Safran | pages 256** (`Safran-2025-00930`)

```text
7.2.2 Encaissements nets sur cessions
de titres ou d’activités
7.2.1
Décaissements nets sur acquisitions
de titres ou d’activités
Au cours de l’exercice 2025, l’encaissement net de 66  millions
d’euros correspond principalement à la cession des activités
d’actionnement électromécanique de Safran Electronics & Defense.
En 2024, l’encaissement net de 113  millions d’euros correspond
principalement à la cession de Roxel pour un montant de 81 millions
d’euros.
Au cours de l’exercice 2025, le décaissement net de (1 553) millions
d’euros correspond essentiellement  au prix d’acquisition des
activités de Collins Aerospace pour (1 549) millions d’euros minoré
de la trésorerie acquise à hauteur de 157 millions d’euros et au prix
d’acquisition des activités de CRT.
En 2024, le décaissement net de (344) millions d’euros correspondait
essentiellement à l’achat des sociétés Preligens pour 229  millions
d’euros et ADOS pour 90 millions d’euros.
7.3
Flux de trésorerie provenant des activités de financement
◼rachat d’actions propres pour 1 345 millions d’euros et taxes
L’analyse des principaux flux provenant des activités de financement
est la suivante :
assimilées pour 13 millions d’euros ;
◼remboursement des OCEANE qui n’ont pas été présentées à
◼paiement des dividendes au titre de 2024, y compris les
la conversion pour un montant de 49 millions d’euros ;
dividendes versés aux participations ne donnant pas le contrôle,
pour 1 270 millions d’euros ;
◼augmentation des financements court terme pour 830 millions
d’euros.
254
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S10] Safran | pages 403, 404** (`Safran-2025-01490`)

```text
L’exercice du reporting Taxonomie couvre l’ensemble des
activités correspondant au périmètre des entités du Groupe
consolidées par intégration globale au 31 décembre 2025.
Les sociétés dans lesquelles le Groupe exerce un contrôle conjoint
ou une influence notable sont exclues du calcul des ratios définis
par l’acte délégué dit « article 8 » du règlement Taxonomie.
Aerospace (activités d’actionnement et de commandes de vol),
celles-ci étant en cours d’intégration. Du fait de l’indisponibilité
actuelle de cette information, ces flux financiers seront intégrés
comme non alignés. Leur prise en compte dans le numérateur
interviendra à compter du prochain exercice, après mise en
place des processus et systèmes nécessaires pour garantir la
qualité et la fiabilité des données.
Activités éligibles à la Taxonomie
Le Groupe a analysé ses propres activités afin d’identifier celles
à publier au regard des règlements de la «  Taxonomie  » pour
l’année 2025, en intégrant les modalités du nouveau règlement
délégué du 4 juillet 2025.
Le tableau ci-dessous récapitule les activités éligibles retenues
pour l’année 2025.
L’objectif auquel contribue l’activité principale éligible de Safran
«  Fabrications d’aéronefs  » est l’atténuation du changement
climatique.
Conformément à la publication des chiffres financiers du
Groupe, les dénominateurs des indicateurs intègrent l’ensemble
des activités y compris les activités acquises au cours de
l’exercice. Les numérateurs n’intègrent pas, pour l'alignement,
les activités des entités récemment acquises auprès de Collins
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
401
5
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-04#1 : p8 (fait texte : voir la page)
- u-saf-04#2 : p8 : « …ovation, notamment en faveur de la décarbonation du secteur aérien. Safran acquiert les activités d’actionnement et de commandes de vol de Collins Aerospace 4 000 COLLABORATEURS répartis dans 8 sites principaux en Europe, Asie et aux États-Unis En 2025, Safran a finalisé l’acquisition des activités d’actionnement et d… »

### Correctness

- [ ] oui [ ] non — [u-saf-04#1] (requis) Activités d'actionnement et de commandes de vol de Collins Aerospace — période : 2025 → **correct**, contexte : oui — La réponse mentionne explicitement l'acquisition des activités d'actionnement et de commandes de vol de Collins Aerospace en 2025.
- [ ] oui [ ] non — [u-saf-04#2] (optionnel) Environ 4 000 collaborateurs — valeur : 4000 personnes → **absent**, contexte : oui — La réponse ne mentionne pas le nombre de collaborateurs acquis.

### Faithfulness

- [ ] oui [ ] non — « En 2025, Safran a finalisé l’acquisition des activités d’actionnement et de commandes de vol de Collins Aerospace. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, Safran a finalisé l’acquisition des activités d’actionnement et de commandes de vol de Collins Aerospace. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 4. u-sch-04 (réponse correcte, Schneider Electric)

**Question** : Quelle acquisition a permis à Schneider Electric de renforcer son portefeuille de solutions de refroidissement liquide pour les centres de données ?

**Statut** `answer`. **Réponse** : L'acquisition de Motivair a permis à Schneider Electric de renforcer son portefeuille de solutions de refroidissement liquide pour les centres de données.

1. L'acquisition de Motivair a renforcé le portefeuille de solutions de refroidissement liquide de Schneider Electric pour les centres de données. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 11, 12** (`Schneider_Electric-2025-00018`)

```text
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
Intelligence
de l’Énergie et
n
D
o
Industrielle
i
ti
g
a
it
s
a
ti
li
a
s
a
m
ti
o
t
o
u
n
A
La planète et les
communautés locales
61,7 millions
Pour nos
collaborateurs
63 %
Pour nos
actionnaires
+89 %
des salariés éligibles bénéficient
de plans d’actions 2025
de personnes ont accès à une
électricité verte depuis 2009
Rendement total pour les
actionnaires sur 3 ans(1)
(1) du 1er janvier 2023 au 31 décembre 2025.
11
se.com
Schneider Electric
Rapport intégré
Marché final des centres de données et
des réseaux
Les grandes tendances de la digitalisation et de l’IA sont à l’origine de changements et d’opportunités sans
précédent pour le marché final des centres de données et des réseaux, avec des besoins croissants en matière
d’offres de Gestion de l’énergie et de logiciels. Une forte croissance future est attendue, avec des besoins
critiques en contenu électrique et systèmes de refroidissement, stimulés par ce tournant technologique. Grâce
à notre portefeuille d’électrification et de refroidissement liquide de premier plan, renforcé par l’acquisition de
Motivair, nous accompagnons les centres de données dans la conception, la construction, l’exploitation et
la maintenance d’infrastructures IA performantes et résilientes sur l’ensemble de leur cycle de vie.
Exemple client – Vantage Data Centers :
Exposition aux marchés finaux
30 %
des commandes de 2025
Objectif
Position sur le marché
Vantage Data Centers visait à poursuivre son expansion mondiale et
```

**[S2] Schneider Electric | pages 502** (`Schneider_Electric-2025-02187`)

```text
(iii) la juste valeur des actifs nets identifiables acquis à la date
d’acquisition.
2.1 – Variations du périmètre
Principales acquisitions de la période
Motivair
Le 28 février 2025, Schneider Electric a finalisé l’acquisition de Motivair Corporation, une entreprise spécialiste du refroidissement liquide
et des solutions avancées de gestion thermique pour les systèmes de calcul haute performance. Conformément aux termes de la
transaction, Schneider Electric a fait l'acquisition d'une participation majoritaire initiale de 75 % au capital de Motivair, pour un prix de 847
millions d’euros à la date d’acquisition, payé en numéraire. Motivair est consolidée par intégration globale au sein du segment de reporting
Gestion de l'énergie.
Le Groupe prévoit d’acquérir les 25 % restants d’intérêts ne conférant pas le contrôle en 2028, par l’exercice d'une option d'achat/vente.
En 2028, les actionnaires minoritaires disposeront du droit de céder au Groupe leur participation résiduelle de 25 %. Le Groupe détient
également le droit d’acquérir cette participation de 25 % à la même échéance. La dette correspondante a été comptabilisée au sein des
« Engagements d'achats de titres de minoritaires - part non courante » pour 278 millions d’euros à la date d’acquisition.
L’allocation du prix d’acquisition conformément à IFRS 3 est finalisée au 31 décembre 2025. La valeur comptable de l'actif net identifiable
de Motivair à la date d’acquisition s’élève à 59 millions d’euros. Les ajustements nets effectués sur le bilan d’ouverture s’élèvent à 298
```

**[S3] Schneider Electric | pages 550, 551** (`Schneider_Electric-2025-02399`)

```text
L.821-34 du code de commerce et dans le code de déontologie de la profession de commissaire aux comptes. Le cas échéant, nous nous
entretenons avec le Comité d’audit et des risques pesant sur notre indépendance et des mesures de sauvegarde appliquées.
Les Commissaires aux comptes
550
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Forvis Mazars SA|Col2|PricewaterhouseCoopers Audit|Col4|
|---|---|---|---|
|Levallois-Perret, le 12 mars 2026||Neuilly-sur-Seine, le 12 mars 2026||
|Juliette Decoux Guillemot|Charles Desvernois<br>|Jean-Christophe Georghiou<br>|Séverine Scheer|
|Associée<br>|Associé<br>|Associé<br>|Associée|
C O M P T E S
5.7 Extrait du rapport annuel d’activité
au 31 décembre 2025
Commentaires sur les États financiers consolidés
Commentaires sur l’activité et le compte de résultat consolidé
Principales acquisitions de la période
Motivair
Le 28 février 2025, Schneider Electric a finalisé l’acquisition de Motivair Corporation, une entreprise spécialiste du refroidissement liquide
et des solutions avancées de gestion thermique pour les systèmes de calcul haute performance. Conformément aux termes de la
transaction, Schneider Electric a fait l'acquisition d'une participation majoritaire initiale de 75 % au capital de Motivair, pour un prix de 847
millions d’euros à la date d’acquisition, payé en numéraire. Motivair est consolidée par intégration globale au sein du segment de reporting
```

**[S4] Schneider Electric | pages 26, 27** (`Schneider_Electric-2025-00071`)

```text
comme l’entreprise la plus durable au
monde par TIME Magazine et Statista
Schneider Electric signe un
nouveau contrat avec la holding du
ministère de l’Électricité et des
Énergies renouvelables égyptien
pour assurer la transformation
digitale du centre de contrôle de
Charm El-Cheikh
Pour la deuxième année consécutive,
Schneider Electric arrive en tête de
ce classement, qui distingue les
500 entreprises les plus durables
au monde.
Schneider Electric a finalisé
l’acquisition d’une participation
majoritaire dans Motivair Corporation,
une entreprise spécialiste du
refroidissement liquide et des
solutions avancées de gestion
thermique pour les systèmes de
calcul haute performance. Dans le
cadre de cette transaction, Schneider
Electric a acquis une participation
majoritaire initiale de 75 %.
Cette reconnaissance fait suite à
celle du Corporate Knights Global
100, au cours de laquelle Schneider
Electric a été nommée “Entreprise
la plus durable au mondes” pour la
deuxième année consécutive, en
janvier 2025.
L’accord prévoit la digitalisation
du centre de contrôle de Charm
El-Cheikh au titre de la deuxième
phase du projet, qui couvre
également deux centres de contrôle
de distribution à Minya, desservant
la Haute-Egypte, ainsi que d’autres
centres couvrant la région du sud
du Delta.
Pour en savoir plus, rendez-vous sur
se.com
Pour en savoir plus, rendez-vous sur
se.com
Pour en savoir plus, rendez-vous sur
se.com
26
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
Septembre
Juillet
Novembre
Schneider Electric renforce sa
stratégie multi-hub en Inde avec
l’acquisition des 35 % restants du
capital de sa joint-venture existante
Pour la troisième année
consécutive, Schneider Electric
figure en tête du classement
```

**[S5] Schneider Electric | pages 65, 66** (`Schneider_Electric-2025-00194`)

```text
l’industrie, depuis la narration créative jusqu’aux soins de santé vitaux. En contrepartie, elle exige des capacités énergétiques et de
refroidissement considérables. Schneider crée des "usines d’IA" efficaces et durables, capables de fournir davantage d’intelligence tout en
consommant moins d’énergie, en intégrant l’alimentation électrique, le refroidissement, les logiciels et les services. En tant que leader mondial,
nous offrons le plus large portefeuille de solutions connectées, un refroidissement liquide qui a fait ses preuves pour des charges de travail
d’IA à haute densité, ainsi que des systèmes intégrés pour assurer des constructions plus rapides à moindre risque. Grâce à nos partenariats
avec NVIDIA nos clients peuvent déployer des clusters d’IA avancés en toute confiance.
Témoignage client – EcoDataCenter
for Data Center
Schneider Electric s’est associé à EcoDataCenter à Falun, en Suède, pour livrer le premier centre de données
à impact climatique positif, en fournissant une gestion de l’énergie sûre et fiable qui garantit la disponibilité
des serveurs et l’efficacité énergétique pour les clients.
Nous avons collaboré avec EcoDataCenter pour intégrer des solutions connectées, EcoStruxure for Cloud and Service Providers
et EcoStruxure IT Advisor, en ouvrant l’accès aux centres de services connectés de Schneider Electric, qui assure une assistance
24 h/24 et 7 j/7.
99 %
PUE de 1,15
EER de 13,2
efficacité énergétique grâce au mode
ECOnversion de Galaxy VX
avec une redondance 2N et récupération
de la chaleur fatale
pour les CRAH de Schneider Electric
dans les opérations de base
65
se.com
Schneider Electric
Chapitre 1 – Stratégie du Groupe
```

**[S6] Schneider Electric | pages 64, 65** (`Schneider_Electric-2025-00192`)

```text
englobe les appareils, les équipements et l’ensemble des systèmes, services et solutions liés aux
automatismes industriels. Quelques exemples incluent : distribution électrique, automatisation et
contrôle des processus et des machines, communication, sécurité et gestion de la production.
des
industries
Travaux publics et installations liés aux infrastructures nationales. Ce marché englobe les appareils,
les équipements et l’ensemble des systèmes, services et solutions liés à la gestion de l’énergie.
Quelques exemples incluent : la distribution électrique, les énergies renouvelables, l’automatisation et
le contrôle des installations de ce marché, ainsi que les interfaces et solutions d’installation,
d’exploitation, de surveillance et de contrôle des réseaux et des régies d’électricité.
Marché
final des
infrastructures
64
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
1.5.1 Marché final des centres de données et réseaux
Poser les bases de l’innovation numérique avec une intégration
transparente de l’alimentation, du refroidissement, des logiciels et
des services pour les centres de données
30%
Exposition
au marché
final
Les centres de données
sont plus performants avec
Schneider Electric
Refroidissement liquide fondé sur l’IA
pour des charges de calcul à haute
densité.
Conception de systèmes intégrés qui
accélèrent la construction, réduisent les
risques et améliorent les performances.
Le portefeuille connecté le plus
complet en matière d’alimentation,
d’informatique et de refroidissement.
60 %
30-60 % 39 %
Des logiciels et services de pointe
pour améliorer la disponibilité, la
durabilité et l’efficacité.
Un partenaire stratégique de solutions
énergétiques pour l’ère de l’IA.
```

**[S7] Schneider Electric | pages 12** (`Schneider_Electric-2025-00019`)

```text
la maintenance d’infrastructures IA performantes et résilientes sur l’ensemble de leur cycle de vie.
Exemple client – Vantage Data Centers :
Exposition aux marchés finaux
30 %
des commandes de 2025
Objectif
Position sur le marché
Vantage Data Centers visait à poursuivre son expansion mondiale et
à fournir rapidement des data centers hyperscale et prêts pour l’IA,
tout en maintenant son excellence opérationnelle.
Nº 1
Nº 1
Défi
dans la distribution
électrique
Portefeuille le plus complet
incluant le refroidissement
liquide
Les délais de développement des réseaux électriques dépassaient
largement les calendriers de construction des centres de données,
entraînant des retards. Par ailleurs, la rapidité des évolutions
technologiques et la diversité des réglementations régionales ont accru
la complexité, rendant essentielle une coordination rigoureuse de la
chaîne d’approvisionnement pour satisfaire les exigences des
hyperscalers (exploitants des centres de données hyperscale).
Solution
TCAC du marché 2025-2030
> 10 %
Facteurs clés
Intelligence Artificielle
Tendances clés
Vantage a conçu des modèles de plateformes standardisés et noué
des partenariats avec sa chaîne d’approvisionnement afin
d’accélérer les déploiements. Pour soutenir cette ambition, Vantage
collabore avec des partenaires technologiques stratégiques, tels
que Schneider Electric, qui joue un rôle déterminant dans la mise en
œuvre de la stratégie de plateforme de Vantage. Schneider a
accompagné Vantage dans le développement d’ingénierie, partagé
des analyses sur les technologies émergentes et contribué à la
planification de la supply chain ainsi qu’à la réservation de
capacités pour sécuriser des délais de livraison fiables. Schneider a
```

**[S8] Schneider Electric | pages 65** (`Schneider_Electric-2025-00193`)

```text
complet en matière d’alimentation,
d’informatique et de refroidissement.
60 %
30-60 % 39 %
Des logiciels et services de pointe
pour améliorer la disponibilité, la
durabilité et l’efficacité.
Un partenaire stratégique de solutions
énergétiques pour l’ère de l’IA.
réduction des coûts
pour les équipes
d’exploitation des
centres de données
grâce à EcoStruxure***
réduction des délais
de dépoiement grâce
à des modules
préfabriqués par rapport
à la construction
traditionnelle*
économies d’énergie
grâce au
refroidissement liquide
direct par rapport au
refroidissement
par air**
RI
C H 1 – S T R AT É G I E D U G R O U P E
CH2
CH3
CH4
CH5
CH6
CH7
CH8
CH9
* Schneider Electric, livre blanc, “Benefits and Drawbacks of Prefabricated Modules for Data Center”, 2026
** Schneider Electric, livre blanc, “10 Ways to Harness the Energy and Water Efficiencies of Direct Liquid Cooling”, 2025
*** Schneider Electric, livre blanc, “The Total Economic Impact™ Of Schneider Electric EcoStruxure For Data Centers, a Forrester Consulting study”, 2025
Chaque innovation numérique, telle que l’IA, le cloud ou la technologie immersive, nécessite une infrastructure puissante et Schneider Electric
bâtit ce socle avec des solutions pour les centres de données intégrant l’IA. L’IA n’est plus seulement un outil ; c’est un moteur qui propulse
l’industrie, depuis la narration créative jusqu’aux soins de santé vitaux. En contrepartie, elle exige des capacités énergétiques et de
refroidissement considérables. Schneider crée des "usines d’IA" efficaces et durables, capables de fournir davantage d’intelligence tout en
```

**[S9] Schneider Electric | pages 391, 392** (`Schneider_Electric-2025-01696`)

```text
gouvernance et de programmes de secours, le Groupe ne peut
garantir que les projets liés aux systèmes d’information ne
connaîtront pas des difficultés techniques, des retards de mise
en œuvre ou des interruptions de services assurés par des tiers.
Ces événements, dont l’impact est difficile à quantifier, de même
que les pertes de données et les retards, pourraient avoir des
répercussions négatives sur le niveau des stocks, la qualité de
service et, par conséquent, sur les résultats financiers du Groupe.
391
se.com
Schneider Electric
Chapitre 3 – Comment nous gérons les risques et les impacts chez Schneider Electric
3.2 Gestion des risques d’entreprise
3. Risques liés aux pratiques de gestion suite
3.3 Intégration des fusions et acquisitions
Description du risque
Suivi et gestion des risques
Schneider Electric dispose d’un processus de stratégie détaillé,
dont une partie inclut l’identification et la hiérarchisation des cibles
d’acquisition ainsi que l’identification des activités à céder.
Les fusions et acquisitions (M&A) offrent des opportunités
d’améliorer le portefeuille d’activité de Schneider Electric, de
renforcer ses positions dans les activités existantes, d’acquérir de
nouvelles technologies ou de nouvelles compétences, d’entrer sur
de nouveaux marchés et de sortir des activités qui ne sont plus au
cœur de l’activité. Une fusion et acquisition réussie peut générer
une augmentation du chiffre d’affaires, de la rentabilité, des ﬂux
de trésorerie et de la valeur pour les actionnaires.
Au cours de la « diligence raisonnable » (due diligence) effectuée
à l’égard des opérations, Schneider Electric s’efforce d’identifier et
évaluer les risques liés aux fusions et acquisitions et à l’intégration
```

**[S10] Schneider Electric | pages 385** (`Schneider_Electric-2025-01670`)

```text
Sur le plan de l’offre et de l’évolution du portefeuille, l’accent mis
par le Groupe sur le secteur des centres de données présente
des opportunités importantes ainsi que des risques potentiels,
notamment en raison de la dépendance à l’égard de certains
acteurs clés, ce qui pourrait poser des difficultés en cas
de ralentissement.
Schneider Electric réalise en permanence des efforts et des
analyses stratégiques dans ses multiples divisions afin de mieux
comprendre les besoins à court et à long terme des utilisateurs
finaux. En parallèle, la communication transversale et la
collaboration ont été considérablement améliorées. Le Groupe
s’est concentré sur la manière dont il tire parti des actions et des
plateformes existantes pour définir des approches communes et
éviter les chevauchements d’offres et de solutions. Il mettra
l’accent sur cette voie d’amélioration continue, en s’efforçant
toujours de proposer un ensemble plus ciblé d’offres, avec moins
de chevauchement de fonctionnalités, et des propositions de
valeur plus claires et donc plus faciles à différencier, à
comprendre et à vendre.
En matière d’innovation, tout en cherchant à respecter ses
engagements immédiats, il est essentiel que le Groupe trouve
le juste équilibre avec les priorités en matière d’innovation à
long terme, car une trop grande attention aux marges à court
terme peut limiter l’adaptabilité et le développement de
nouvelles solutions.
En outre, les difficultés dans l’intégration des sociétés acquises
pourraient ralentir l’évolution des offres logicielles du Groupe et
porter atteinte à l’exploration de nouveaux modèles économiques.
Le processus d’innovation peut également être confronté à des
problèmes d’efficacité en raison de la lenteur de la prise de
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-04#1 : p12 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-sch-04#1] (requis) Acquisition de Motivair → **correct**, contexte : oui — L'acquisition de Motivair est explicitement mentionnée dans les extraits comme ayant renforcé le portefeuille de refroidissement liquide de Schneider Electric.

### Faithfulness

- [ ] oui [ ] non — « L'acquisition de Motivair a renforcé le portefeuille de solutions de refroidissement liquide de Schneider Electric pour les centres de données. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'acquisition de Motivair a renforcé le portefeuille de solutions de refroidissement liquide de Schneider Electric pour les centres de données. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 5. u-tte-01 (réponse correcte, TotalEnergies)

**Question** : Quel est le résultat net ajusté part TotalEnergies en 2025 ?

**Statut** `answer`. **Réponse** : Le résultat net ajusté (part TotalEnergies) s’est établi à 15 587 millions de dollars en 2025.

1. Le résultat net ajusté (part TotalEnergies) s’est établi à 15 587 millions de dollars en 2025. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 56** (`TotalEnergies-2025-00237`)

```text
Le résultat net ajusté (part TotalEnergies) s’est établi à 15 587 millions de
dollars en 2025 contre 18 264 milliions de dollars en 2024.
Le résultat net ajusté exclut l’effet de stock après impôt, les éléments
non-récurrents et les effets des variations de juste valeur.
Le taux moyen d’imposition de TotalEnergies est de 39,8% pour l’année
2025 contre 39,4% pour 2024.
C. Résultat net ajusté (part TotalEnergies) par action
Les cessions finalisées ont représenté 3 644 millions de dollars en 2025,
notamment liés à la cession de la participation non opérée dans le champ
de Bonga au Nigéria, à la cession partielle d’une participation dans le
bloc SK408 en Malaisie, à la cession de 50% de portefeuilles d’actifs
renouvelables aux États-Unis et en Grèce, à la cession de 1,7% des
titres de la société cotée Adani Green Energy, ainsi qu’à la cession de la
participation dans deux blocs non conventionnels en Argentine, à la
cession de participations dans les permis de Nkossa et Nsoko II en
République du Congo, à la cession de 50% d’un portefeuille d’actifs
renouvelables au Portugal et en France, ainsi qu’à la cession des
activités de distribution de carburants au Brésil.
E. Cash-flow net(3)
Le résultat net ajusté dilué par action s’est établi à 6,89 dollars sur
l’année 2025, calculé sur la base d’un nombre moyen pondéré dilué
d’actions de 2 214 millions, contre 7,77 dollars en 2024.
```

**[S2] TotalEnergies | pages 50, 51** (`TotalEnergies-2025-00205`)

```text
Le TRMC s’appuie notamment sur les travaux des secteurs d’activité et
des directions fonctionnelles. Les secteurs d’activité sont responsables
de la définition et de la mise en œuvre d’une politique de gestion des
risques appropriée à leurs activités spécifiques. Toutefois, le traitement
50
TotalEnergies — Document d’enregistrement universel 2025
Présentation de la Compagnie – Rapport intégré
Nos performances financières
1
1.8
Nos performances financières
1.8.1
Panorama de l’exercice 2025
décision d’investissement dans le train 4 du projet Rio Grande LNG
incluant l’achat de 1,5 Mt/an de GNL et l’acquisition de nouveaux intérêts
gaziers Amont dans le bassin d’Anadarko.
Sur l’année 2025, la Compagnie affiche un résultat net ajusté de 15,6 G$
et un cash-flow de 27,8 G$ dans un environnement marqué par un repli
des prix du pétrole de 15%. Le résultat net IFRS est de 13,1 G$, en
baisse de 17%. La rentabilité des capitaux employés moyens s’est
établie cette année à 12,6%, au meilleur des majors pour la quatrième
année consécutive. TotalEnergies a poursuivi de manière disciplinée la
mise en œuvre de sa stratégie équilibrée de croissance en investissant
17,1 G$ en 2025, dont 37% pour les nouveaux projets oil & gas et
environ 3,5 G$ dans les énergies bas carbone, dont près de 3 G$ dans
l’électricité.
TotalEnergies
termine
l’année
2025
avec
un
ratio
d’endettement(1) de 15%, soulignant la bonne santé financière de
l’entreprise.
Sur l’année 2025, le cash-flow s’élève à 2,6 G$, en ligne avec l’objectif
annoncé. La rentabilité des capitaux moyens employés est de 10%. La
```

**[S3] TotalEnergies | pages 6, 7** (`TotalEnergies-2025-00013`)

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

**[S4] TotalEnergies | pages 56** (`TotalEnergies-2025-00238`)

```text
E. Cash-flow net(3)
Le résultat net ajusté dilué par action s’est établi à 6,89 dollars sur
l’année 2025, calculé sur la base d’un nombre moyen pondéré dilué
d’actions de 2 214 millions, contre 7,77 dollars en 2024.
Au 31 décembre 2025, le nombre d’actions dilué était de 2 167 millions.
TotalEnergies a procédé au rachat(2) de 122,6 millions d’actions sur
l’année 2025, pour un montant de 7,5 milliards de dollars.
Le cash-flow net de TotalEnergies ressort à 10 748 millions de dollars sur
l’année 2025 contre 12 088 millions de dollars en 2024, compte tenu de
la baisse de 2 078 M$ de la marge brute d’autofinancement (CFFO) et de
la baisse de 738 millions de dollars des investissements nets à
17 091 millions de dollars sur l’année.
D. Acquisitions – Cessions
F. Rentabilité
Les acquisitions finalisées ont représenté 3 923 millions de dollars en
2025, notamment liés à des prises de participations dans 12 blocs au
La rentabilité des capitaux propres s’est établie à 13,6% sur
l’année 2025.
(a) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
La rentabilité des capitaux employés moyens(a) s’est établie à 12,6% sur l’année 2025.
(a) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
```

**[S5] TotalEnergies | pages 51** (`TotalEnergies-2025-00206`)

```text
d’endettement(1) de 15%, soulignant la bonne santé financière de
l’entreprise.
Sur l’année 2025, le cash-flow s’élève à 2,6 G$, en ligne avec l’objectif
annoncé. La rentabilité des capitaux moyens employés est de 10%. La
production nette d’électricité s’établit à 48 TWh en hausse de 17% sur
l’année, contribuant à réduire l’intensité carbone moyenne de l’ensemble
des produits énergétiques vendus par la Compagnie à ses clients
(-18,5% par rapport à 2015). Afin d’accélérer sa stratégie d’intégration
gaz-électricité en Europe, TotalEnergies a conclu un accord avec EPH en
vue d’acquérir 50% d’un portefeuille d’actifs flexibles de production
d’électricité, d’une capacité brute supérieure à 14 GW. Par ailleurs, en
2025, TotalEnergies a recyclé 2 G$ de capital en cédant 50% d’un
portefeuille de 2,7 GW de capacité brute (États-Unis, Portugal, Grèce,
France), en ligne avec son modèle d’affaires dans les énergies
renouvelables.
Sur l’année 2025, le résultat opérationnel net ajusté de l’Aval s’établit à
3,8 G$ et le cash-flow à 6,2 G$, les résultats du secteur Raffinage-
Chimie ayant pu capturer l’amélioration des marges de raffinage dans la
deuxième moitié de l’année, le Marketing et Services bénéficiant quant à
lui de l’amélioration continue de ses marges unitaires.
Sur l’année 2025, l’Exploration-Production a généré un résultat
opérationnel net ajusté de 8,4 G$ et un cash-flow de 15,6 G$. En 2025,
```

**[S6] TotalEnergies | pages 248** (`TotalEnergies-2025-01225`)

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

**[S7] TotalEnergies | pages 51, 52** (`TotalEnergies-2025-00209`)

```text
a autorisé des rachats d’actions à hauteur de 750 M$ au premier
trimestre 2026 en ligne avec l’hypothèse budgétaire (60 $/b), conservant
ainsi la capacité d’ajuster le niveau des rachats d’actions au cours de
l’année 2026 en fonction de l’évolution des prix.
Sur l’année 2025, Integrated LNG génère un résultat opérationnel net
ajusté de 4,1 G$ et un cash-flow de 4,7 G$. La Compagnie a poursuivi
son intégration sur la chaîne de valeur du GNL aux États-Unis avec la
(1) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
TotalEnergies — Document d’enregistrement universel 2025 51
Présentation de la Compagnie – Rapport intégré
Nos performances financières
1
1.8.1.1
Principales données financières issues des comptes consolidés de TotalEnergies(1)
Données consolidées en millions de dollars, à l’exception du taux d’imposition, du résultat par action, du nombre d’actions et des pourcentages.
(a) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
(b) Le taux moyen d’imposition se définit de la manière suivante : (impôt sur le résultat opérationnel net ajusté)/(résultat opérationnel net ajusté - quote-part du résultat des sociétés
```

**[S8] TotalEnergies | pages 85, 86** (`TotalEnergies-2025-00386`)

```text
|(en M$)|2025|2024|2023|
|---|---|---|---|
|Résultat opérationnel net ajusté|8 399|10 004|10 942|
|_Quote-part du résultat net ajusté des sociétés mises en équivalence_|_714_|_742_|_539_|
|Taux moyen d’imposition(a)|49,9%|47,8%|50,0%|
|Investissements organiques(b)|9 564|9 060|10 232|
|Acquisitions nettes de cessions(b)|(305)|(207)|(2 706)|
|Investissements nets(b)|9 259|8 853|7 526|
|Marge brute d’autofinancement (CFFO)(b)|15 646|17 049|19 126|
|Flux de trésorerie d’exploitation|14 949|17 388|18 531|
Présentation des activités pour l’exercice 2025
Secteur Exploration-Production
2
coûts et faibles émissions, par l’exploration d’une part et l’acquisition de
ressources déjà découvertes d’autre part.
Enfin, la Compagnie continue de gérer son portefeuille de manière
dynamique en restructurant ou en cédant ses actifs EP non stratégiques
les moins performants et en accédant à de nouvelles ressources à faibles
2.2.2
Maîtrise des émissions de GES
– développer les puits de carbone fondés sur la nature.
TotalEnergies a l’ambition de produire des hydrocarbures en réduisant
les émissions sur ses installations aussi bas que possible (near zero)
```

**[S9] TotalEnergies | pages 248** (`TotalEnergies-2025-01224`)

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

**[S10] TotalEnergies | pages 56** (`TotalEnergies-2025-00240`)

```text
(2) Ces rachats d’actions sont nets de frais et taxes et incluent les rachats couvrant les plans d’attribution d’actions aux employés.
(3) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
56
TotalEnergies — Document d’enregistrement universel 2025
|Résultats (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Résultat opérationnel net ajusté|1 373|1 360|1 458|
|Investissements organiques(a)|775|951|1 065|
|Acquisitions nettes de cessions(a)|(166)|(1 089)|(1 924)|
|Investissements nets(a)|609|(138)|(859)|
|Marge brute d’autofinancement (CFFO)(a)|2 425|2 319|2 318|
|Flux de trésorerie d’exploitation|2 835|2 901|1 957|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-tte-01#1 : p7 : « …Présentation de la Compagnie – Rapport intégré TotalEnergies, en un coup d’œil 1 Nos chiffres clés 2025 Indicateurs financiers(1) 15,6 G$ 13,6% 12,6% 27,8 G$ Résultat net ajusté (part TotalEnergies) Rentabilité des capitaux propres (ROE) Rentabilité des capitaux employés moyens (ROACE) Ma… »

### Correctness

- [ ] oui [ ] non — [u-tte-01#1] (requis) Résultat net ajusté part TotalEnergies de 15,6 G$ — valeur : 15,6 G$ — période : 2025 → **correct**, contexte : oui — La réponse indique 15 587 millions de dollars, ce qui correspond à 15,6 milliards de dollars (arrondi) mentionné dans les extraits.

### Faithfulness

- [ ] oui [ ] non — « Le résultat net ajusté (part TotalEnergies) s’est établi à 15 587 millions de dollars en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le résultat net ajusté (part TotalEnergies) s’est établi à 15 587 millions de dollars en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 6. bnp-13 (réponse correcte, BNP Paribas)

**Question** : Quel résultat BNP Paribas a-t-il obtenu sur sa cible de véhicules électrifiés ?

**Statut** `answer`. **Réponse** : La cible opérationnelle de BNP Paribas exprimée en pourcentage de véhicules électrifiés à 25 % n’a pas été atteinte, avec un résultat de 19 %.

1. La cible opérationnelle, qui est exprimée en pourcentage de véhicules électrifiés à 25 %, n’a pas été atteinte avec un résultat de 19 %. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 740** (`BNP_Paribas-2025-03169`)

```text
pas été atteinte. La cible opérationnelle, qui est exprimée en
pourcentage de véhicules électrifiés à 25 %, n’a pas été atteinte avec
un résultat de 19   %. Le portefeuille de crédit du Groupe est
majoritairement composé de constructeurs automobiles qui ont été
impactés par la progression plus faible qu’escomptée des ventes de
véhicules électriques sur la période de 2023 à 2024, en particulier au
sein de l’Union européenne. Malgré une reprise marquée en 2025,
celle‑ci n’a pas permis de compenser entièrement la tendance des
années précédentes.
L’intensité d’émissions du portefeuille de crédit des producteurs
d’électricité s’élève à 119 gCO /kWh
au 31 décembre 2025, contre
129 gCO /kWh au 31 décembre 2024, reflétant la diminution de la
part des énergies fossiles dans le mix électrique des clients du
Groupe, et aussi l’augmentation continue des financements
d’énergies renouvelables.
Le principal levier de décarbonation des clients que BNP   Paribas
prend en considération dans la gestion du portefeuille de crédit de
ce secteur est l’accroissement de l’électrification des véhicules
produits.
Le secteur de l’acier
De plus, le Groupe calcule et suit le mix électrique en capacités
installées de son portefeuille. En   2025, il comporte sensiblement
plus de capacités électriques renouvelables (73   %, contre 70   %)
comparé à 2024, et la part des capacités électriques des centrales à
charbon reste basse (4 %).
2
2
2
Les objectifs à fin   2025 de la production d’électricité sont donc
atteints en intensité d’émission (119 gCO /kWh contre ≤ 146 gCO /
```

**[S2] BNP Paribas | pages 888, 889** (`BNP_Paribas-2025-03725`)

```text
mondial à fin   2025 selon Dealogic   pour la troisième année
consécutive ;
En ce qui concerne les activités de finance durable et à impact
positif, les résultats sont les suivants :
En ce qui concerne l’alignement du portefeuille de crédit, compte
tenu du poids relatif de chaque secteur dans l’exposition de crédit du
Groupe, en moyenne les résultats observés à fin   2025 des neuf
secteurs d’activité pour lesquels le Groupe a défini des cibles
intermédiaires sont en ligne avec l’ambition de BNP   Paribas de
financer une économie bas‑carbone (voir partie 3.5 L’alignement des
portefeuilles de crédit et d’investissement sur l’objectif d’une
économie neutre en carbone).
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
886
UNE BANQUE ENGAGÉE : INFORMATIONS SUR LA RESPONSABILITÉ SOCIALE ET ENVIRONNEMENTALE
Plan de vigilance
➤RÉSULTATS OBSERVÉS À FIN 2025 CONCERNANT L’ALIGNEMENT DU PORTEFEUILLE DE CRÉDIT DE BNP PARIBAS
WLTP : Worldwide harmonised Light vehicle Test Procedures ou procédure d’essai mondiale harmonisée pour les voitures particulières et les véhicules
utilitaires légers définie par la Commission économique des Nations unies pour l’Europe.
(1)
Véhicules électrifiés : véhicules hybrides rechargeables, véhicules électriques à batteries, véhicules équipés de piles à combustible.
(2)
Revenue Tonne Kilometre.
(3)
Deadweight tonne times nautical miles (tonne transportable par mile nautique).
(4)
* Mise à jour des sources de données (lire ancienne sources – nouvelles sources).
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
887
```

**[S3] BNP Paribas | pages 178, 179** (`BNP_Paribas-2025-00735`)

```text
véhicule. Elle privilégie les stations fiables et propose des tarifs
compétitifs.
Arval a par ailleurs prolongé à fin 2026 sa feuille de route pour devenir
un acteur clé de la mobilité durable. Il   vise un total – incluant les
véhicules pour les entreprises et les particuliers - de 400 000 véhicules
électriques loués dans le monde d’ici la fin de l’année 2026. A fin 2025, le
nombre de véhicules électriques loués par Arval dans le monde s’élevait
à 342 340, soit une augmentation de 35 % par rapport à fin 2024.
En conclusion, BNP Paribas démontre dans le temps son engagement
envers une économie durable et bas‑carbone en intégrant le
développement durable au cœur de sa stratégie. Les réalisations de
l’année 2025 illustrent la capacité du Groupe à soutenir l’ensemble de
ses clients dans leur transition en leur offrant des solutions financières et
extra‑financières innovantes et adaptées. A travers le financement de
projets d'énergies renouvelables, la promotion de la mobilité durable et
l'accompagnement des particuliers et des entreprises dans leurs efforts
de décarbonation, BNP Paribas se positionne comme un acteur clé de la
transition énergétique et écologique.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
176
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Événements récents
3.6
Événements récents
Etendre les partenariats avec les assureurs et les investisseurs
institutionnels ;
■
Accélérer la croissance auprès de la clientèle Retail et Wealth
Management.
■
(1)
Portée
par
ces
moteurs
de
croissance,
la
trajectoire
financière
2025‑2030 est ambitieuse :
~350 Md€ de collecte nette cumulée d’ici 2030 ;
■
```

**[S4] BNP Paribas | pages 740** (`BNP_Paribas-2025-03171`)

```text
prend en considération dans la gestion du portefeuille de crédit de
ce secteur sont : (i) le remplacement des hauts fourneaux utilisant
du coke par de nouvelles technologies : fours à arcs électriques et/ou
à réduction directe ; (ii)   l’utilisation d’électricité bas‑carbone dans
les fours à arc électrique ; (iii) à plus long terme, le replacement du
gaz naturel par de l’hydrogène vert et la capture des émissions
résiduelles.
le pétrole : 1 % (4 %) ;
■
Le secteur de l’aluminium
les énergies renouvelables : 62 % (35 %).
■
2
2
2
Les principaux leviers de décarbonation que BNP Paribas prend en
considération dans la gestion du portefeuille de crédit de ce secteur
sont le financement orienté vers les énergies bas‑carbone,
principalement renouvelables, le retrait du secteur du charbon et la
diminution du recours aux énergies fossiles pour la production
d’électricité.
Le secteur de l’automobile
(3)
Au 31 décembre 2025, la part des véhicules électrifiés
dans le
portefeuille de crédits octroyés aux constructeurs du secteur de
L’intensité des émissions du portefeuille du secteur de l’aluminium
de BNP Paribas a diminué de 6 % au 31 décembre 2025 (5,0 tCO e/
tonne d’aluminium) par rapport au 31 décembre 2024 (5,3 tCO e/
tonne d’aluminium). Cela est notamment dû à une exposition accrue
à des acteurs utilisant de l’électricité bas‑carbone. Cette intensité
reste bien en deçà de la moyenne mondiale (10   tCO e/tonne
```

**[S5] BNP Paribas | pages 740, 741** (`BNP_Paribas-2025-03172`)

```text
tonne d’aluminium) par rapport au 31 décembre 2024 (5,3 tCO e/
tonne d’aluminium). Cela est notamment dû à une exposition accrue
à des acteurs utilisant de l’électricité bas‑carbone. Cette intensité
reste bien en deçà de la moyenne mondiale (10   tCO e/tonne
d’aluminium) sur la base des données de Commodities Research Unit
(CRU), les financements du Groupe étant octroyés majoritairement à
des clients opérant en Europe et au Moyen‑Orient et ayant un mix
énergétique peu exposé au charbon.
(1)
(2)
(3)
(4)
KWh : kilowatt‑heure.
Selon le World Energy Outlook, 2025.
Véhicules électrifiés : véhicules hybrides rechargeables, véhicules électriques à batteries, véhicules équipés de piles à combustible.
Worldwide harmonized Light vehicles Test Procedure.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
738
UNE BANQUE ENGAGÉE : INFORMATIONS SUR LA RESPONSABILITÉ SOCIALE ET ENVIRONNEMENTALE
États de durabilité
Le secteur de l’immobilier commercial
2
2
Les principaux leviers de décarbonation des clients que BNP Paribas
prend en considération dans la gestion du portefeuille de crédit de
ce secteur sont la production secondaire (aluminium recyclé) et dans
la production primaire, le recours à une électricité bas‑carbone et à
long terme le remplacement potentiel des anodes carbone par des
anodes inertes, et la capture des émissions résiduelles.
Le secteur du ciment
2
Au 31   décembre 2024, l’intensité des émissions du secteur de
l’immobilier
commercial
s’élève
à
29,1
kgCO e/m ,
une
```

**[S6] BNP Paribas | pages 106** (`BNP_Paribas-2025-00430`)

```text
■
atteindre un total de 400 000 véhicules électriques loués par
Arval dans le monde d’ici fin 2026.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
104
```

**[S7] BNP Paribas | pages 106** (`BNP_Paribas-2025-00429`)

```text
■
■
atteindre un total de 400 000 véhicules électriques loués par
Arval dans le monde d’ici fin 2026.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
104
```

**[S8] BNP Paribas | pages 106** (`BNP_Paribas-2025-00428`)

```text
secteurs clés ;
■
■
atteindre un total de 400 000 véhicules électriques loués par
Arval dans le monde d’ici fin 2026.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
104
```

**[S9] BNP Paribas | pages 106** (`BNP_Paribas-2025-00431`)

```text
atteindre un total de 400 000 véhicules électriques loués par
Arval dans le monde d’ici fin 2026.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
104
```

**[S10] BNP Paribas | pages 106** (`BNP_Paribas-2025-00427`)

```text
poursuite de la décarbonation du portefeuille de crédit pour neuf
secteurs clés ;
■
■
atteindre un total de 400 000 véhicules électriques loués par
Arval dans le monde d’ici fin 2026.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
104
```

</details>

**Preuves de référence** (pages du PDF) :

- bnp-13#1 : p740 : « …INFORMATIONS SUR LA RESPONSABILITÉ SOCIALE ET ENVIRONNEMENTALE États de durabilité l’automobile financés par BNP Paribas a continué d’augmenter, atteignant 19 %, contre 16 % au 31 décembre 2024. 2 (4) 2 L’intensité des émissions du portefeuille a diminué de 4 gCO /km WLTP par rapport à 2024 pour atteindre 14… »
- bnp-13#2 : p740 : « …e portefeuille est donc près de la cible, mais elle n’a pas été atteinte. La cible opérationnelle, qui est exprimée en pourcentage de véhicules électrifiés à 25 %, n’a pas été atteinte avec un résultat de 19 %. Le portefeuille de crédit du Groupe est majoritairement composé de constructeurs automobiles qui ont été… »

### Correctness

- [ ] oui [ ] non — [bnp-13#1] (requis) Résultat de 19 % sur la cible de véhicules électrifiés — valeur : 19 % — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le résultat de 19 % pour l'année 2025.
- [ ] oui [ ] non — [bnp-13#2] (optionnel) Cible de 25 %, non atteinte — valeur : 25 % — période : 2025 → **correct**, contexte : oui — La réponse mentionne correctement la cible de 25 % et le fait qu'elle n'a pas été atteinte.

### Faithfulness

- [ ] oui [ ] non — « La cible opérationnelle de BNP Paribas est exprimée en pourcentage de véhicules électrifiés à 25 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette cible n'a pas été atteinte. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le résultat obtenu est de 19 %. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « La cible opérationnelle, qui est exprimée en pourcentage de véhicules électrifiés à 25 %, n’a pas été atteinte avec un résultat de 19 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 7. lvmh-05 (réponse correcte, LVMH)

**Question** : De combien ont baissé en volume les expéditions de Hennessy en 2025 ?

**Statut** `answer`. **Réponse** : En 2025, les expéditions en volume de Hennessy diminuent de 24,2 % par rapport à 2024.

1. En 2025, les expéditions en volume de Hennessy diminuent de 24,2 % par rapport à 2024. [sources : S1]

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

**[S2] LVMH | pages 12** (`LVMH-2025-00017`)

```text
départ Cognac de Hennessy est en baisse de 5,7 points à 48 % en
Les expéditions de cognac en nombre de bouteilles hors vrac, pour la profession et pour LVMH, sont les suivantes :
(Source : Bureau National Interprofessionnel du Cognac – BNIC).
10
Document d’enregistrement universel 2025
```

**[S3] LVMH | pages 11, 12** (`LVMH-2025-00015`)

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

**[S5] LVMH | pages 326** (`LVMH-2025-01331`)

```text
d’activités Mode et Maroquinerie, Vins et Spiritueux et Parfums
et Cosmétiques sont les principaux consommateurs de trésorerie.
L’évolution des stocks reflète un équilibre entre la poursuite
des actions menées pour maitriser ceux-ci et la satisfaction
des besoins futurs anticipés, en particulier pour les Vins et
Spiritueux, la Mode et Maroquinerie et la Distribution sélective.
Le besoin de trésorerie généré après toutes les opérations
d’exploitation, d’investissement et en capital s’élève ainsi à
1 411 millions d’euros. Les opérations de financement relatives
aux emprunts et dettes financières, ainsi qu’aux placements
financiers, se sont traduites par un décaissement net de
2 074 millions d’euros sur l’exercice. Après l’effet négatif de
247 millions d’euros de la variation des parités monétaires sur
les soldes de trésorerie, le niveau de trésorerie en fin de période
est en baisse de 910 millions d’euros par rapport à fin 2024. Il
atteint ainsi 8 359 millions d’euros à la clôture de l’exercice 2025.
Les investissements d’exploitation, nets des cessions, représentent
sur l’exercice 2025 un débours de 4 567 millions d’euros,
soit une réduction de 964 millions d’euros par rapport aux
5 531 millions d’euros déboursés sur l’exercice 2024. Les
acquisitions d’immobilisations corporelles incluent princi­
palement les investissements des marques du Groupe dans leurs
réseaux de distribution, notamment ceux de Louis Vuitton,
Christian Dior, Tiffany et Sephora. Ils comprennent également
les investissements de Parfums Christian Dior, des Maisons de
champagne et de Hennessy dans leur outil de production, ainsi
```

**[S6] LVMH | pages 323** (`LVMH-2025-01313`)

```text
amortissements et dépréciations de marques, écarts d’acquisition
et autres actifs immobilisés, principalement relatifs à DFS, ainsi
que des résultats de cession de sociétés consolidées.
La part du résultat net revenant aux minoritaires atteint
344 millions d’euros contre 408 millions d’euros au cours de
l’exercice précédent ; il s’agit principalement des minoritaires de
Moët Hennessy et de DFS.
Le résultat opérationnel du Groupe, à 17 099 millions d’euros, est
en baisse de 10 % par rapport à l’exercice précédent.
Le résultat net, part du Groupe s’élève à 10 878 millions d’euros,
en baisse de 13 % par rapport à 2024 où il s’élevait à 12 550 millions
d’euros. Il représente 13,5 % des ventes.
Le résultat financier est négatif de 401 millions au 31 décembre
2025 ; il était négatif de 792 millions d’euros au 31 décembre 2024.
Il est constitué :
• du coût global de la dette financière nette qui constitue
une charge de 348 millions d’euros, contre 442 millions
d’euros lors de l’exercice précédent, soit une amélioration de
95 millions d’euros résultant essentiellement de la baisse des
taux d’intérêt ;
Commentaires sur la détermination des effets de l’évolution des parités monétaires et des variations de périmètre
Les effets de l’évolution des parités monétaires sont déterminés par conversion des comptes de l’exercice des entités ayant une monnaie fonctionnelle autre que l’euro aux taux de change
de l’exercice précédent, à l’exclusion de tout autre retraitement.
Les effets des variations de périmètre sont déterminés :
```

**[S7] LVMH | pages 331, 332, 333, 334** (`LVMH-2025-01350`)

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

**[S8] LVMH | pages 56** (`LVMH-2025-00195`)

```text
|Santé liée à la consommation nocive<br>d’alcool (adultes/mineurs) (–)|Vins et<br>Spiritueux|Moët Hennessy<br>— En 2025, 100 % des collaborateurs sensibilisés aux risques liés<br>à la consommation nocive d’alcool<br>— En 2026, 100 %* des étiquettes comprendront un logo ou message<br>visant à prévenir la vente et la consommation d’alcool aux mineurs<br>— En 2026, 100 % des collaborateurs permanents des équipes marketing<br>et communication, formés au Code de publicité<br>responsable de Moët Hennessy<br>* Hors marchés domestiques|
|---|---|---|
|Accès à des produits inappropriés<br>à un public mineur (–)|Vins et<br>Spiritueux,<br>Autres activités|/|
|Santé des enfants et adolescents<br>par l’utilisation de produits cosmétiques<br>à un jeune âge (–)|Parfums et<br>Cosmétiques,<br>Distribution<br>sélective|**Moët Hennessy**<br>—	 En 2026, 100 %* des étiquettes comprendront un logo ou message<br>à prévenir la vente et la consommation d’alcool aux mineurs<br>—	 En 2026, aucune publicité de Moët Hennessy ne cible de public mineur<br>_* Hors marchés domestiques_|
```

**[S9] LVMH | pages 375** (`LVMH-2025-01525`)

```text
Le montant des dividendes versés à Diageo en 2025 est de 141 millions d’euros, au titre de l’exercice 2024. La part du résultat net de
l’exercice 2025 revenant à Diageo s’élève à 177 millions d’euros, et sa part dans les intérêts minoritaires cumulés (avant effets comptables
de l’engagement d’achat octroyé à Diageo) s’élève à 4 341 millions d’euros au 31 décembre 2025. À cette date, le bilan consolidé
résumé de Moët Hennessy se présente ainsi :
Aucun dividende n’a été versé à Mari-Cha Group Ltd en 2025. La part du résultat net 2025 revenant à Mari-Cha Group Ltd s’élève
à - 94 millions d’euros, et sa part dans les intérêts minoritaires cumulés au 31 décembre 2025 s’élève à 1 017 millions d’euros.
373
Document d’enregistrement universel 2025
```

**[S10] LVMH | pages 13** (`LVMH-2025-00025`)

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

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-05#1 : p12 : « …région de Cognac sont en baisse de 15,2 % par rapport à 2024 (source : BNIC), tandis que les expéditions en volume de Hennessy diminuent plus fortement, de 24,2 %. La part de marché volumes expéditions départ Cognac de Hennessy est en baisse de 5,7 points à 48 % en Les expéditions de cognac en nombre de bouteilles hor… »

### Correctness

- [ ] oui [ ] non — [lvmh-05#1] (requis) Expéditions de Hennessy en baisse de 24,2 % en volume — valeur : 24,2 % — période : 2025 vs 2024 → **correct**, contexte : oui — L'extrait S1 confirme explicitement que les expéditions en volume de Hennessy ont diminué de 24,2 % en 2025 par rapport à 2024.

### Faithfulness

- [ ] oui [ ] non — « En 2025, les expéditions en volume de Hennessy diminuent de 24,2 % par rapport à 2024. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, les expéditions en volume de Hennessy diminuent de 24,2 % par rapport à 2024. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 8. saf-16 (réponse correcte, Safran)

**Question** : Sur quel montant d'achats pilotés reposent les indicateurs achats de Safran ?

**Statut** `answer`. **Réponse** : Les indicateurs achats de Safran reposent sur des achats pilotés s'élevant à 15,4 milliards d'euros.

1. Les indicateurs achats sont fondés sur les achats pilotés par Safran, soit 15,4 milliards d’euros. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 443, 444** (`Safran-2025-01688`)

```text
Le risque financier est également suivi par les achats avec une
analyse régulière de la probabilité de défaillance financière du
fournisseur et du risque lié à une modification de l’actionnariat
du fournisseur. Pour ce faire la direction des Achats Groupe
(DAG) assure un suivi des fournisseurs fragiles financièrement à
travers la remontée de données de base externe. Le risque de
dépendance économique du fournisseur est également pris
en compte.
La politique achats responsables s’appuie sur une collaboration
constante avec et entre les sociétés du Groupe. Le processus
« Acheter », tel que décrit dans le système de management du
Groupe « One Safran », est suivi par l’ensemble des acheteurs
du Groupe. Il s’appuie sur des plans de progrès internes, un
dispositif de formation dédié et la démarche Procure to Pa (P2P),
visant à garantir le paiement dans les délais de paiement standard
des fournisseurs et sous-traitants.
(1)
Les indicateurs achats sont fondés sur les achats pilotés par Safran, soit 15,4 milliards d’euros et non pas sur l’ensemble des achats du Groupe comprenant
également les achats liés à l’administration et aux partenaires.
(2)
Ce volume d’achats correspond au volume piloté par l’organisation achat, il exclut les achats liés aux partenaires et à l’administration.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
441
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Gouvernance (ESRS G1)
5.1.4.2.3
Actions
[ESRS 2 MDR-A 68a] [ESRS 2 MDR-A 68b] [ESRS 2 MDR-A 68c]
Des relations de qualité avec les fournisseurs
```

**[S2] Safran | pages 443** (`Safran-2025-01686`)

```text
direction de la « Performance achats » Groupe (DPAG) et mise
en œuvre via les entités du Groupe. Les directions Achats des
filiales déclinent la politique achats responsables du Groupe en
tenant compte des spécificités liées aux marchés de leurs
sociétés respectives.
La solution EcoVadis couvre tous les enjeux RSE regroupés
selon quatre thèmes (Environnement ; Social et droits humains ;
Éthique  ; Achats responsables) couvrant 21 critères  et permet
d’établir :
◼une évaluation du niveau de risque RSE pour chacun des
fournisseurs en fonction de leur localisation géographique et
de leur secteur d’activité (module IQ) ;
◼une notation RSE spécifique à chacun des fournisseurs
évalués (module Ratings).
Les directions des Achats sont les principaux relais des
engagements
RSE
de
Safran
auprès
de
ses
quelque
15 000 fournisseurs significatifs. La direction de la Performance
achats Groupe coordonne l’ensemble des actions autour de
cette thématique, actions menées soit par la direction des
Achats hors production en central soit par les directions Achats
des sociétés de rang 1 en charge des achats de production.
En 2025, le volume des achats représente 17,1 milliards d’euros (1)
Les fournisseurs à risque identifiés font l’objet d’une demande
de notation RSE chez EcoVadis.
soit près de 55 % du chiffre d’affaires du Groupe. Près de 43 %
du volume d’achat piloté  (2) par l’organisation a été effectué
auprès de fournisseurs installés en France, à l’image de son
empreinte industrielle et près de 79 % de ce volume réalisé en
France l’a été auprès de TPE, PME et ETI françaises.
```

**[S3] Safran | pages 322** (`Safran-2025-01164`)

```text
particulier à la qualité des matières et produits achetés.
Ces difficultés pourraient avoir une incidence sur l’ensemble des
activités de Safran, voire celles de ses clients, entraînant ainsi
des retards et des surcoûts pour le Groupe.
Diverses actions sont engagées pour faire face à ces risques.
Ainsi, par exemple, la robustesse et la capacité des fournisseurs
et sous-traitants en matière de continuité d’activité en situation
de crise sont des critères clés de leur référencement par Safran.
La direction Groupe Industrie, achats et performance poursuit
une revue mensuelle des fournisseurs et sous-traitants sensibles
avec un pilote désigné et des plans d’action associés tels que le
déclenchement d’audits renforcés. Par ailleurs, Safran continue
à soutenir l’initiative AeroExcellence, déployée initialement dans
le cadre du GIFAS puis à l’international et qui accompagne ses
fournisseurs et sous-traitants dans leurs propres analyses et
gestions de risques. Pour les achats hors production, Safran a
mis en œuvre une politique d’achats centralisée (cf.  §  5.1.4.2)
conduite par une structure mutualisée dans un centre de
services partagés en cohérence avec ses objectifs d’excellence,
de compétitivité et de développement durable. Un plan de
vigilance et une politique d’achats responsables ont également
été déployés par Safran (cf.  §  5.1.4.2). Enfin, depuis la crise
économique liée à la pandémie de la Covid-19, Safran a renforcé le
dispositif décrit ci-après (§ 4.3.2.1) en se dotant notamment d’un
processus complémentaire appelé Watch Tower, lequel permet
d’identifier et accompagner les cinq à dix fournisseurs et sous-
```

**[S4] Safran | pages 507** (`Safran-2025-01937`)

```text
Au cours de l’exercice 2025, les achats cumulés dans le cadre
du contrat de liquidité conclu avec Oddo BHF SCA ont porté
sur 3 304 672 actions.
Le Conseil d’administration pourrait, dans les limites autorisées
par les dispositions législatives et réglementaires en vigueur,
utiliser la présente autorisation à tout moment pendant la durée
de validité du programme de rachat d’actions, étant précisé
qu’en période de préoffre et d’offre publique visant les
actions de la Société le Conseil d’administration ne pourra
mettre en œuvre la présente autorisation, ni la Société
poursuivre l’exécution d’un programme d’achat d’actions
sauf autorisation préalable par l’assemblée générale.
Les ventes cumulées dans le cadre du contrat de liquidité
mentionné ci-dessus ont porté sur 3 304 454 actions Safran.
Au 31  décembre 2025, Safran détenait 1  430  406 de ses
propres actions, représentant 0,34 % de son capital.
La répartition par objectif des actions autodétenues était la
suivante :
◼attribution ou cession d’actions à des salariés  :
1 332 734 actions, représentant 0,32 % du capital ;
◼animation du marché du titre Safran, dans le cadre d’un
Il est proposé aux actionnaires de fixer un prix maximum qui
représente environ 145 % du cours de clôture le plus élevé de
l’action Safran au cours des 12  derniers mois précédant la
détermination de cette proposition. Ainsi, il est proposé aux
actionnaires de fixer le prix maximum à 500 euros par action.
Le montant global des fonds pouvant être affectés à la
réalisation de ce programme de rachat ne pourrait excéder
20,9 milliards d’euros. Le prix maximum d’achat ne constitue
pas un objectif de cours.
```

**[S5] Safran | pages 391** (`Safran-2025-01433`)

```text
◼dans les bases de données RH permettant d’obtenir le taux
Le périmètre d’analyse se limite aux achats externes de Safran
SA et à ses principales filiales consolidées. Les achats dits
intragroupes et de partenariats (tels que la co-entreprise CFM)
sont hors périmètre. Par ailleurs, en sont écartés les achats
d’énergie (gaz, électricité, kérosène) ainsi que les achats de fret
dont les émissions sont respectivement intégrées dans les
scopes 1 et 2, et scope 3 catégorie 4.
d’absentéisme, le nombre de jours légaux de travail sur l’année
et les effectifs.
L’enquête réalisée en 2025 a permis de collecter des données et
de diminuer le niveau d’incertitude sur les émissions associées
aux trajets domicile-travail par rapport à la méthode de calcul
précédente, basée sur des données historiques de Safran, pour
le calcul des émissions en 2024.
Le périmètre couvre ainsi 90  % des achats comptabilisés par
le  Groupe au 31  décembre 2025 sur les natures d’achat
correspondantes. Les émissions induites par les achats de biens
et services de Safran sont estimées par application de facteurs
d’émissions monétaires qui associent des émissions à la valeur
des achats réalisés selon la nature des biens ou services achetés.
Déchets générés par les opérations
Nota  : en 2025, l’ADEME a mis à jour les facteurs d’émission
monétaires utilisés par Safran entraînant une baisse conséquente
des émissions du scope  3 achats de biens et services (ces
facteurs d’émissions n’avaient pas été revus par l’ADEME
depuis 2018).
Fret
```

**[S6] Safran | pages 386** (`Safran-2025-01413`)

```text
des avions livrés et de la distance parcourue. Cet objectif a été
validé par SBTi. Le choix de l’objectif en valeur d’intensité plutôt
qu'en valeur absolue [ESRS E1-4 34] est basé sur (i) sa pertinence
considérant les leviers et actions de décarbonation de Safran sur
les technologies qui contribuent à la réduction des émissions liées
à l’utilisation des produits, (ii)  la contribution de Safran en tant
qu’équipementier à l’aviation civile et (iii) le choix de non
divulgation d'informations confidentielles liées à des prévisions
commerciales. Safran rapporte bien les émissions du scope  3
liées à l’utilisation des produits vendus en  valeur absolue de
l’année écoulée.
– une évolution physique de chaque secteur et de l'intensité
carbone en général ;
– une évolution liée à l'inflation.
●Pour rappel, l’année 2024 avait été impactée par la baisse des
livraisons Boeing, entraînant un recul significatif du volume
de sièges.kilomètres générés par les avions livrés en 2024 par
rapport à 2023. Cela avait entraîné une augmentation de
l’indicateur d’intensité exprimé en gCO2eq/siège.kilomètre
par rapport à 2023.
●Pour ce qui est des émissions de l’année de référence 2018,
les facteurs d’émissions appliqués sont maintenus selon la
méthode de l'ADEME. En conséquence, la variation 2025/
2018 à la baisse est principalement associée à la modification
des facteurs d'émissions ainsi qu'à une meilleure couverture
des achats pilotés.
384
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S7] Safran | pages 436** (`Safran-2025-01652`)

```text
certains produits achetés  : étain, tungstène, tantale et or. Le
volume d’achats intégrant ces minerais est faible.
Depuis 2024, Safran dispose, en complément de la politique
achats responsables, d’une politique Groupe «  chapeau  »
relative aux droits humains couvrant l’ensemble de ses activités
à travers le monde. L’objectif de cette politique, signée par le
Directeur Général et publiée sur le site Internet du Groupe, est
de définir les principes de vigilance en matière de droits humains
applicables dans tout le Groupe, incluant toute sa chaîne
d’activités dans le monde, ainsi que les autres parties prenantes
potentiellement impactées par ses activités.
À l’égard de sa chaîne de valeur, la politique Groupe droits humains
de Safran inclut expressément la vigilance quant aux principes :
◼d’interdiction de toute forme de travail forcé et de travail des
enfants ;
◼d’interdiction de toute forme de harcèlement, de violence ou
L’un des engagements pris par Safran dès 2010 en signant la
charte RFAR « Relations Fournisseurs et Achats Responsables »
concerne l’intégration des problématiques de responsabilité
environnementale et sociétale dans son processus achat.
Safran est détenteur par ailleurs du label RFAR «  Relations
Fournisseurs et Achats responsables  » obtenu en 2017 et
renouvelé en 2024 pour trois ans. Ce label vise à distinguer les
entreprises françaises ayant fait la preuve de relations durables
et équilibrées avec leurs fournisseurs. Il est adossé à la norme
NF ISO 20400 « Achats responsables – Lignes directrices ».
de discrimination et de protection contre des atteintes
intentionnelles et illégitimes à la sûreté ;
```

**[S8] Safran | pages 345, 346** (`Safran-2025-01229`)

```text
RÉALISATION 2025
Près de
73 %
des salariés ont accès à des instances
locales de représentation
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
343
Essentiels
GOUVERNANCE
La gouvernance de Safran constitue un levier clé au service de sa stratégie et
de sa performance. Le Groupe s’appuie sur des pratiques d’achats responsables
et veille à ce que ses activités soient conduites conformément à des standards
d’honnêteté, de probité et d’exigence professionnelle. L’engagement dans
l’innovation technologique et les partenariats scientifiques vient compléter
ce pilier Gouvernance.
ESRS G1
Résilience et performance RSE
de la chaîne d’approvisionnement
Safran déploie une politique d’achats responsables répondant à ses objectifs d’excellence
opérationnelle et de compétitivité tout en participant à la résilience de sa supply chain
et aux pratiques responsables de sa chaîne de production.
Politique achats responsables et évaluation RSE des
fournisseurs
Label RFAR
¼ Organisation RSE Achats dédiée : critères et clauses RSE dans
les processus de décision et contrats, charte d’achats responsables
déployée auprès des fournisseurs.
¼ Déploiement de la solution Ecovadis pour cartographier et évaluer
les fournisseurs (environnement, social et droits humains, éthique et
achats responsables) et plans d’action correctifs.
Soutien actif à la filière
Safran
détenteur du
label d’État
Relations
Fournisseurs
et Achats Responsables
depuis 2017
¼ Tour de contrôle fournisseurs (Supplier Watch Tower) et Taskforce
pour détecter et accompagner les fournisseurs en crise, programme
Aero Excellence pour la montée en maturité industrielle.
RÉALISATIONS 2025
```

**[S9] Safran | pages 444** (`Safran-2025-01692`)

```text
cellules de suivi et d’accompagnement des  fournisseurs face
aux crises.
Fonds d’investissement spécifiques de la filière
Grâce à l’adhésion de Safran à EcoVadis, la notation RSE d’EcoVadis
pourra progressivement être utilisée dans les processus d’appel
d’offres.
Depuis 2004, Safran est un investisseur assidu dans les Aérofonds
successifs, destinés à soutenir les besoins d’investissement en
capital des entreprises du secteur aéronautique et défense.
Au-delà des actions citées pour intégrer les critères RSE au sein
des achats, les acheteurs peuvent aussi suivre une formation
aux achats responsables. En 2025, plus de 73 % des acheteurs
de Safran ont suivi cette formation, le niveau cible permettant
de couvrir l’ensemble des acheteurs sur un cycle de trois ans
étant de 65 %.
Ainsi, au plus fort de la crise du Covid-19, Safran a investi
58  millions d’euros dans le fonds Ace Aéro Partenaires (AAP)
géré par Tikehau Ace Management. Ce quatrième Aérofonds a
eu un impact notable sur la sauvegarde des PME et des ETI
françaises en aidant une quarantaine d’entre elles à passer le
creux de l’activité, et à consolider la filière.
En  mars  2025, Safran a organisé une nouvelle édition de son
Supplier Day, une journée de rencontres et d’échanges privilégiés
entre le Groupe et ses  400 principaux fournisseurs.  À cette
occasion les priorités du Groupe partagées avec les fournisseurs
ont été présentées  : sécurité aérienne, livraisons à l’heure,
résilience, compétitivité, et développement durable.
Au total, Tikehau Ace Aéro Partenaires  1 a permis de soutenir
```

**[S10] Safran | pages 440** (`Safran-2025-01671`)

```text
appliquée dans l’ensemble du Groupe et relayée à tous les niveaux
(internes et externes) est associée à une dynamique permanente
d’innovation, d’amélioration continue et de maîtrise des risques.
Le déploiement est assuré par la direction Qualité et performance
du Groupe, rattachée à la direction Industrie, achats et
performance représentée au niveau du Comex. Les actions sont
menées dans les sociétés via les réseaux (par exemple : le réseau
des directeurs qualité, le réseau des directeurs progrès, le réseau
système de management de la sécurité…).
La démarche One Safran constitue le système de management
du Groupe et vise la satisfaction client et l’amélioration de la
performance.
Safran décline ces exigences auprès de ses fournisseurs dans
les conditions générales d’achat et les exigences «  Qualité  »
communes regroupées dans le document «  SAFe  » (SAFran
exigences). SAFe intègre les normes qualité internationales afin
de favoriser la standardisation de la supply chain aéronautique.
Elle  décline les exigences de l’APQP (Advanced Product Quality
Planning), précise les règles de prévention et de traitement des
déviations qualité, généralise au personnel des fournisseurs la
connaissance du mécanisme d’alerte éthique de Safran (3). La charte
d’achats responsables est également un des éléments de SAFe.
One Safran se structure autour de trois composantes
complémentaires :
◼un pilotage mutualisé avec une animation par processus et
Safran est également impliqué dans les instances aéronautiques
internationales en charge de faire évoluer les règlements, normes
et standards dans le domaine de la Qualité (ISO, IAQG, AESQ,
Nadcap), afin de contribuer activement aux évolutions futures.
pour chacun la mise à disposition de la documentation
```

</details>

**Preuves de référence** (pages du PDF) :

- saf-16#1 : p443 : « …aiement dans les délais de paiement standard des fournisseurs et sous-traitants. (1) Les indicateurs achats sont fondés sur les achats pilotés par Safran, soit 15,4 milliards d’euros et non pas sur l’ensemble des achats du Groupe comprenant également les achats liés à l’administration et aux partenaires. (2) Ce volume d’ac… »

### Correctness

- [ ] oui [ ] non — [saf-16#1] (requis) Indicateurs achats fondés sur 15,4 milliards d'euros d'achats pilotés — valeur : 15,4 Md€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le montant de 15,4 milliards d'euros pour les achats pilotés, tel que mentionné dans l'extrait S1.

### Faithfulness

- [ ] oui [ ] non — « Les indicateurs achats de Safran reposent sur des achats pilotés s'élevant à 15,4 milliards d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Les indicateurs achats sont fondés sur les achats pilotés par Safran, soit 15,4 milliards d’euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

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

- [ ] oui [ ] non — [u-bnp-17#1] (requis) Résultat net consolidé total de 12 858 M€ — valeur : 12858 M€ — période : 2025 → **absent**, contexte : non — Le résultat net consolidé total n'est pas mentionné dans la réponse.
- [ ] oui [ ] non — [u-bnp-17#2] (requis) Résultat net part du Groupe de 12 225 M€ — valeur : 12225 M€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le résultat net part du Groupe de 12 225 millions d'euros.
- [ ] oui [ ] non — [u-bnp-17#3] (requis) Résultat net des comptes sociaux de BNP Paribas SA de 10 254 M€ — valeur : 10254 M€ — période : 2025 → **absent**, contexte : non — Le résultat net des comptes sociaux n'est pas mentionné dans la réponse.

### Faithfulness

- [ ] oui [ ] non — « Le résultat net part du Groupe de BNP Paribas en 2025 s'élève à 12 225 millions d'euros. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le résultat net consolidé total de BNP Paribas en 2025 n'est pas fourni dans les extraits. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le résultat net des comptes sociaux de BNP Paribas SA en 2025 n'est pas fourni dans les extraits. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le résultat net part du Groupe de BNP Paribas en 2025 s'élève à 12 225 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile
- [ ] oui [ ] non — affirmation 1, citation [S7] → utile

## 10. u-lvmh-14 (réponse partielle, LVMH)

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

- [ ] oui [ ] non — [u-lvmh-14#1] (requis) Risques critiques : produits ou communication en inadéquation avec l'image des Maisons → **absent**, contexte : oui — La réponse ne mentionne pas les risques critiques listés dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#2] (requis) Environnement géopolitique et économique → **absent**, contexte : oui — La réponse ne mentionne pas les risques critiques listés dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#3] (requis) Environnement → **absent**, contexte : oui — La réponse ne mentionne pas les risques critiques listés dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#4] (requis) Risque de change → **absent**, contexte : oui — La réponse ne mentionne pas le risque de change comme étant classé critique dans la cartographie.
- [ ] oui [ ] non — [u-lvmh-14#5] (requis) Gestion du change : stratégie centralisée de couverture, séparation des fonctions, décisions présentées au Comité exécutif et au Comité d'audit → **absent**, contexte : oui — La réponse ne mentionne pas la stratégie centralisée, la séparation des fonctions ou les comités de gouvernance pour la gestion du change.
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

- [ ] oui [ ] non — [u-saf-10#1] (requis) Scope 3 brut total — valeur : 119352341 tCO2eq — période : 2018 → **correct**, contexte : oui — La valeur de 119 352 341 tCO2eq pour 2018 est présente dans le tableau S8.
- [ ] oui [ ] non — [u-saf-10#2] (requis) Scope 3 brut total — valeur : 67552741 tCO2eq — période : 2024 → **correct**, contexte : oui — La valeur de 67 552 741 tCO2eq pour 2024 est présente dans le tableau S8.
- [ ] oui [ ] non — [u-saf-10#3] (requis) Scope 3 brut total — valeur : 77219205 tCO2eq — période : 2025 → **correct**, contexte : oui — La valeur de 77 219 205 tCO2eq pour 2025 est présente dans le tableau S8.
- [ ] oui [ ] non — [u-saf-10#4] (requis) Variation 2025 par rapport à 2018 — valeur : -35,3 % — période : 2025 vs 2018 → **correct**, contexte : oui — La variation de -35,3 % entre 2018 et 2025 est présente dans le tableau S8.
- [ ] oui [ ] non — [u-saf-10#5] (requis) Variation 2025 par rapport à 2024 — valeur : 14,3 % — période : 2025 vs 2024 → **correct**, contexte : oui — La variation de 14,3 % entre 2024 et 2025 est présente dans le tableau S8.
- [ ] oui [ ] non — affirmation supplémentaire « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025 » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018 (référence) » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024 » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025 » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025 » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025 » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025 » → prouvé par les chunks transmis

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

## 12. u-sch-17 (réponse partielle, Schneider Electric)

**Question** : Quels objectifs environnementaux du programme Schneider Sustainability Impact 2021-2025 ont été dépassés, et lesquels n’ont pas été atteints concernant les revenus à impact positif, les émissions évitées chez les clients et les émissions des fournisseurs ?

**Statut** `partial`. **Réponse** : Concernant le programme Schneider Sustainability Impact 2021-2025, l'objectif d'émissions évitées chez les clients (SSI #2, avec 862 MtCO2e) et l'objectif des émissions des fournisseurs (SSI #3, avec une réduction de 56 % pour 1 000 fournisseurs majeurs) ont été dépassés par rapport à l'ambition de 2025. En revanche, l'objectif des revenus à impact positif pour l'environnement (SSI #1) n'a pas atteint l'ambition de 2025, s'établissant à 75 %.

1. L'objectif SSI #1 de développer les revenus à impact positif pour l'environnement a atteint 75 % en 2025, pour une ambition 2025 de 80 %. [sources : S1, S7]
2. L'objectif SSI #2 d'aider les clients à économiser ou éviter des émissions de CO2 a atteint 862 millions de tonnes en 2025, dépassant l'ambition initiale de 800 millions de tonnes. [sources : S3, S4, S6]
3. L'objectif SSI #3 consistant à s'assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2 a atteint une réduction de 56 % en 2025, dépassant l'ambition fixée à 50 %. [sources : S3, S4, S10]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 36** (`Schneider_Electric-2025-00122`)

```text
Les résultats 2025 du Schneider Sustainability Impact (SSI) démontrent que des changements rapides
et disruptifs sont possibles pour créer un monde plus durable dans des domaines complexes et variés.
En 2025, le SSI 2021-2025 s’est conclu avec un score de 8,86/10. Ce résultat représente la progression moyenne des 11 programmes SSI
(à l’exclusion du SSI #+1). Le Groupe a dépassé plusieurs de ses ambitions pour 2025, à la fois celles visant à soutenir la décarbonation de
ses clients et de ses fournisseurs, mais aussi celles liées au développement des personnes et de l’accès à l’énergie partout dans le monde.
8,86/10
vs. un objectif annuel(1) de 8,88/10, et un score de 7,55/10 en 2024
Schneider Sustainability Impact 2021-2025
Six engagements à long
terme en faveur des ODD
des Nations unies
11+1 Programmes
Référence(2)
Progrès en 2025(3)
Ambition 2025
Climat
1.
Développer nos revenus à impact positif pour
l’environnement(4)
2019 : 70 %
0 %
80 %
2020 : 263 M
0
800 M
2.
Aider nos clients à économiser ou à éviter des
millions de tonnes d’émissions de CO2
2020 : 0 %
0 %
50 %
3.
S’assurer que 1 000 fournisseurs majeurs
réduisent leurs propres émissions de CO2
Ressources
2020 : 7 %
0 %
50 %
4.
Augmenter la part de matières premières
durables dans nos produits
2020 : 13 %
0 %
100 %
5.
Exempter nos emballages primaires et
secondaires de plastiques à usage unique et
utiliser du carton recyclé
Confiance
2022 : 1 %
0 %
100 %
6.
Garantir que nos fournisseurs stratégiques
assurent un travail décent à leurs salariés
2021 : 81 %
0 %
```

**[S2] Schneider Electric | pages 131** (`Schneider_Electric-2025-00424`)

```text
dans le plan d’incitation à long terme ont été conçus pour être
en ligne avec l’objectif climatique du Groupe pour 2030.
2. 12,73 % – Prime annuelle variable
20 % de la prime annuelle variable est lié au SSI, qui comporte
11 cibles de 2021 à 2025. Sept(1) de ces 11 objectifs (63,64 %)
sont liés au carbone. Dans l’ensemble, 12,73 % de la prime
annuelle variable sont liés au climat.
Schneider Electric identifie et mesure de manière proactive les
risques et opportunités liés au climat afin d’évaluer les impacts
actuels et potentiels sur ses activités, ses opérations et sa chaîne de
valeur. L’évaluation des impacts, risques et opportunités englobe :
• les risques physiques aigus et chroniques liés au climat ;
• les risques et opportunités liés à la transition climatique, y
compris juridiques, réglementaires, de marché, technologiques
ou liés à la responsabilité et à la réputation.
(1) Ces sept objectifs sont les suivants : SSI #1 : Développer nos revenus à impact positif pour l’environnement ; SSI #2 : Aider nos clients à économiser ou à éviter des
millions de tonnes de CO2 ; SSI #3 : S’assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2 ; SSI #4 : Augmenter la part de matières
premières durables dans nos produits ; SSI #5 : Exempter nos emballages primaires et secondaires de plastiques à usage unique et utiliser du carton recyclé ;
SSI #9 : Apporter l’accès à une électricité verte pour 50 millions de personnes ; SSI #11 : Former des personnes à la gestion de l’énergie.
131
se.com
Schneider Electric
```

**[S3] Schneider Electric | pages 83** (`Schneider_Electric-2025-00247`)

```text
développement durable de Schneider Electric. Ce sont près de 500
programmes locaux qui ont été déployés depuis 2021.
Le SSE reﬂète les actions d’amélioration continue entreprises par
le Groupe, et sont complémentaires au SSI.
Progrès et défis significatifs du SSE
en 2025
Progrès et défis significatifs du SSI
en 2025
Plusieurs indicateurs du programme SSI ont atteint ou
dépassé leurs ambitions 2025 avant la fin du programme.
Parmi eux, le SSI #2 a franchi une étape majeure, avec
862 MtCO₂e d’émissions économisées ou évitées pour les
clients grâce aux produits et solutions de Schneider Electric,
dont 183 MtCO₂e sur la seule année écoulée.
CH2 – DÉVELOPPEMENT
DURABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Au travers du Projet Zéro Carbone (SSI #3), 1 000
fournisseurs majeurs ont réussi à réduire leurs émissions
opérationnelles de CO₂ de 56 %, soit une progression de
16 points par rapport à 2024.
Schneider s’engage activement à accélérer la transformation
durable au sein de ses propres activités et opérations :
• En 2025, 195 sites sont certifiés "Zéro-CO2" (SSE #1), et le
Groupe s’est approvisionné à 99 % en énergie
renouvelable (SSE #3) pour ses opérations.
• 80 % des offres moyenne tension ont été substitué avec
des alternatives innovantes sans gaz SF6 (SSE #2).
• La ﬂotte de véhicules mondiale a atteint 43 %
d’électrification (SSE #7), et Schneider Electric a réussi à
améliorer de 14 % l’efficacité carbone dans le transport
de ses marchandises (SSE #4).
```

**[S4] Schneider Electric | pages 148** (`Schneider_Electric-2025-00512`)

```text
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Cycle|Objectifs(1)|Description|
|---|---|---|
||SSI #1 Impact Revenues|Atteindre 80 % de revenus avec un impact positif pour l’environnement|
||SSI #2 Emissions de CO₂ évitées et<br>économisées|Accompagner nos clients afin qu’ils économisent ou évitent 800 millions de<br>tonnes d’émissions de CO2|
||SSI #3 Zero Carbon Project|Réduire de 50 % les émissions de CO2 liées aux activités des 1 000|
|||principaux fournisseurs|
||SSI #4 Green Materials|Porter à 50 % la part de matières premières durables dans nos produits|
||SSI #5 Emballages durables|​Nous mobiliser pour que 100 % de nos emballages primaires et<br>secondaires soient exempts de plastiques à usage unique et utilisent du<br>carton recyclé|
||SSI #9 Accès à l'énergie|​Apporter l’accès à une électricité verte pour 50 millions de personnes|
||SSI #11 Formations à la gestion de l'énergie|Former un million de personnes à la gestion de l’énergie|
|**2021-2025**|SSE #1 Sites Zéro‑CO2|Atteindre 150 sites Zéro-CO2|
||SSE #2 : Alternatives au SF6|Proposer 100 % de nos offres moyenne tension avec des alternatives<br>innovantes sans gaz SF6|
```

**[S5] Schneider Electric | pages 83, 84** (`Schneider_Electric-2025-00250`)

```text
légère progression par rapport à l’année précédente.
Pour finir, le Groupe a permis à ses salariés de dédier plus
de 93 000 heures depuis 2017 à des initiatives de volontariat,
afin de leur permettre d’avoir un impact au sein de leurs
communautés (SSE #25).
83
se.com
Schneider Electric
Chapitre 2 – Développement durable
2.1 Vision du développement durable
2025 score(1):
8,86/10
vs. une cible annuelle(1) de 8,88/10,
et un score de 7,55/10 en 2024
Schneider Sustainability Impact 2021-2025
Engagements à long
terme en faveur des ODD
des Nations Unies
11+1 Programmes
Référence(2)
Progrès en 2025(3)
Ambition
2025
Climat
4. Développer nos revenus à impact positif pour
l’environnement(4)
2019 : 70 %
0 %
80 %
2020 : 263 M
0
800 M
5. Aider nos clients à économiser ou à éviter des
millions de tonnes de CO₂
2020 : 0 %
0 %
50 %
6. S’assurer que 1 000 fournisseurs majeurs réduisent
leurs propres émissions de CO₂
2020 : 7 %
0 %
50 %
Ressources
7. Augmenter la part de matières premières durables
dans nos produits
2020 : 13 %
0 %
100 %
8. Exempter nos emballages primaires et secondaires
de plastiques à usage unique et utiliser du carton
recyclé
2022 : 1 %
0 %
100 %
Confiance
9. Garantir que nos fournisseurs stratégiques assurent
un travail décent à leurs salariés
2021 : 81 %
0 %
91 %
10. Augmenter le niveau de confiance de nos
collaborateurs pour signaler des comportements
non éthiques
50 %
40 %
30 %
2020 : 41 %
2020 : 23 %
2020 : 24 %
0 %
0 %
0 %
Égalité
11. Accroître la diversité femme/homme(1) :
```

**[S6] Schneider Electric | pages 17** (`Schneider_Electric-2025-00034`)

```text
managériales pour aller plus vite et travailler de manière davantage
orientée mission. Nos collaborateurs font la différence chaque jour
et nous nous engageons à offrir des opportunités égales à toutes
et tous, quels que soient leurs parcours, nationalités ou genres.
Nous avons ainsi travaillé sans relâche en 2025 pour définir le
positionnement de Schneider Electric pour 2026 et après. Nous
avons conclu l’année avec une mission claire : faire progresser
l’ « Energy Tech ». Nous sommes le partenaire technologique de
confiance de nos clients, en électrifiant, automatisant et digitalisant
les industries, les entreprises et les habitations afin d’améliorer
l’efficacité et la durabilité pour tous.
Pour mener à bien cette mission, nous avons lancé un programme
d’entreprise structuré autour de trois piliers, qui orientent nos
priorités pour 2026 :
En 2025, nous avons clôturé notre programme Schneider
Sustainability Impact 2021-25, ayant notamment permis à nos
clients d’économiser et d’éviter 862 millions de tonnes de CO2,
soutenu une réduction de 56 % des émissions opérationnelles de
nos 1 000 principaux fournisseurs et élargi l’accès à l’électricité
verte à plus de 60 millions de personnes dans le monde. Forts de
ces avancées, nous lançons un nouveau programme de durabilité
à horizon 2030, confirmant notre conviction que performance et
impact positif vont de pair.
Ce parcours est rendu possible par la confiance – bâtie sur des
standards intransigeants en matière d’éthique, de sécurité, de
cybersécurité, de qualité et de conformité – alors que nous
opérons des infrastructures critiques, déployons l’IA de manière
responsable et construisons des partenariats stratégiques
durables.
1. Leadership technologique : nous affinons notre feuille de route
```

**[S7] Schneider Electric | pages 45, 46** (`Schneider_Electric-2025-00148`)

```text
Initiatives 2021-2025 pour agir sur le climat et préserver les ressources
Fournisseurs
Opérations
Clients/Société
SSI #3
SSE #1
SSI #1
SSE #4
SSE #3
SSI #2
Réduire les émissions de CO2
des fournisseurs
Améliorer l’efficacité CO2 dans
le transport de marchandises
Transitionner vers des sites
Zéro-CO2
Consommer de l’électricité
renouvelable
Améliorer l’efficacité énergétique
Passer aux véhicules électriques
SSE #5
SSE #7
SSE #2
Développer nos revenus à
impact positif
Aider nos clients à économiser
ou à éviter des millions de
tonnes de CO2
Remplacer les produits qui
utilisent du gaz SF6
SSI #4
SSE #8
SSE #9
SSE #6
Augmenter les revenus de
nos produits couverts par
Green Premium™
SSI #5
SSE #10
Utiliser des matières premières
durables dans nos produits
Passer aux emballages durables
Éviter la consommation de
ressources primaires
SSE #11
Déployer des programmes de
biodiversité locaux
Donner une seconde vie
aux déchets
Déployer une stratégie de
conservation de l’eau et un
plan d’action
Réalisations en 2025
75 %
85 %
Climate A 195
inclus dans la liste A du CDP
pour la 15e année consécutive
des revenus de Schneider
Electric sont des revenus à
impact positif (vs. 74 %
en 2024)
sites Zéro-CO2 aidant
à décarboner les opérations
de Schneider Electric
(vs. 154 en 2024)
des emballages primaires et
secondaires sont exempts de
plastiques à usage unique et
utilisent du carton recyclé
(vs. 78 % en 2024)
45
se.com
Schneider Electric
Rapport intégré
Délivrer un impact social pour une
transition équitable
```

**[S8] Schneider Electric | pages 113** (`Schneider_Electric-2025-00342`)

```text
l’année en cours, aucune modification importante n’a été apportée
au modèle d’entreprise et à la stratégie du Groupe.
Les parties prenantes expriment leurs principales préoccupations
et attentes, qui sont prises en compte par le Groupe pour élaborer
sa stratégie de développement durable, dont ses objectifs 2021-
2025. Il s’agit de quatre objectifs principaux : piloter l’action pour le
climat dans l’écosystème de Schneider Electric en agissant aux
côtés des partenaires ; être des pionniers de l’économie circulaire
et utiliser efficacement les ressources ; assurer une transition juste
et garantir le respect de normes éthiques, sociales
et environnementales élevées tout le long des chaînes de
valeur de l’entreprise ; utiliser le digital dans des solutions
cybersécurisées pour renforcer l’impact positif du Groupe. Le
même processus est suivi pour élaborer le prochain cycle de
programmes de durabilité, à compter de 2026.
CH2 – DÉVELOPPEMENT
DUR ABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
113
se.com
Schneider Electric
|Partie prenante|Modalités d’engagement|Résultats et création de valeur|Réalisations 2025|
|---|---|---|---|
|Fournisseurs|• Programme Devoir de vigilance|Le Groupe a mis en place une stratégie|98 % de|
```

**[S9] Schneider Electric | pages 331** (`Schneider_Electric-2025-01454`)

```text
|performance par rapport<br>aux objectifs.|Le Groupe a lancé plusieurs programmes concrets visant à réduire directement ou<br>indirectement les émissions de GES, dans le cadre des piliers Climat et<br>Ressources de la stratégie 2025. Ces programmes sont présentés dans le SSI<br>et dans le SSE 2021-2025 aux**pages 79 à 89.** Les programmes couvrent la<br>performance des opérations du Groupe (tel que l'efficacité énergétique, l'achat<br>d’électricité renouvelable ou l'électrification de la ﬂotte automobile), des<br>fournisseurs (tel que le Projet Zéro Carbone ou le programme de matières vertes et<br>d’emballages durables) et clients (offres alternatives sans gaz SF6, quantification<br>des émissions de CO2 économisées et évitées chez les clients grâce à<br>Ecostruxure™). Le chapitre sur le développement durable 2021-2025 a pris fin et le<br>Groupe s’apprête à annoncer la nouvelle série de cibles de développement<br>durable à l’horizon 2030. Pour plus d'informations, voir la section<br>**2.1.3 Présentation de l’ambition de développement durable de Schneider**<br>**Electric à l’horizon 2030 en page** **92**.|
```

**[S10] Schneider Electric | pages 85, 86** (`Schneider_Electric-2025-00255`)

```text
2022 : 43 %
0 %
90 %
23. Fournir à nos employés l’accès à un programme qui
soutient un développement significatif dans les étapes
ultérieures de leur carrière professionnelle
24. Augmenter le niveau d’engagement de nos collaborateurs
2020 : 69 %
0 %
75 %
Local
25. Augmenter le nombre de jours de volontariat depuis 2017
2020 : 18 469
0
50 000
(1) Voir note (2) du tableau du SSI page précédente.
(2) Voir note (3) du tableau du SSI page précédente.
Plus d’informations sur la méthodologie des
indicateurs du SSE à partir de la page 320.
85
se.com
Schneider Electric
Chapitre 2 – Développement durable
2.1 Vision du développement durable
Schneider Sustainability Impact
Focus 2025
SSI #3 Climat
S’assurer que
1 000 fournisseurs
majeurs réduisent
leurs propres
émissions de CO2
SSI #1 Climat
Développer nos
revenus à impact
positif pour
l’environnement
Grâce à ses offres soutenant
l’efficacité énergétique,
l’électrification, la
décarbonation et la
circularité, les revenus à
impact de Schneider ont
atteint 75 % en 2025.
SSI #5 Ressources
Exempter nos
emballages primaires
et secondaires de
plastiques à usage
unique et utiliser
du carton recyclé
SSI #2 Climat
Aider nos clients à
économiser ou à
éviter des millions de
tonnes d’émissions
de CO2
En 2025, Schneider Electric
aura aidé ses 1 000
principaux fournisseurs à
décarboner leurs activités de
56 % depuis 2021, en leur
fournissant des conseils
pour identifier et mettre en
œuvre des leviers concrets
de décarbonation au niveau
local, une stratégie
« glocale » et une
gouvernance solide.
SSI #4 Ressources
Augmenter la part de
matières premières
durables dans nos
produits
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-17#1 : p5 (fait texte : voir la page) ; p36 (fait texte : voir la page)
- u-sch-17#2 : p5 : « …port à 7,55/10 en 2024 Tonnes d’émissions de CO2 économisées ou évitées Résultat net (part du Groupe) 4,2 Md€ -2 % Personnes formées à la gestion de l’énergie 862 M 1 M+ R A P P O R T I N T É G R É C H 1 C H 2 C H 3 C H 4 C H 5 C H 6 C H 7 C H 8 C H 9 pour nos clients depuis 2018 depuis 2009 Cash-ﬂow libre 4,6 Md€ taux d… »
- u-sch-17#3 : p5 (valeur non localisée automatiquement) ; p36 (valeur non localisée automatiquement)
- u-sch-17#4 : p5 (fait texte : voir la page) ; p36 (fait texte : voir la page)
- u-sch-17#5 : p5 : « …S N O T R E I M P A C T Revenus avec un impact positif pour l’environnement Chiffre d’affaires 40,2 Md€ +8,9 % organique Réduction des émissions de CO2 75 % 56 % +1 % par rapport à 2024 dans les opérations de nos 1 000 principaux fournisseurs Personnes ayant accès à une électricité verte Marge d’EBITA ajusté 18,7 %… »
- u-sch-17#6 : p5 : « …% +1 % par rapport à 2024 dans les opérations de nos 1 000 principaux fournisseurs Personnes ayant accès à une électricité verte Marge d’EBITA ajusté 18,7 % +50 pb organique Score du Schneider Sustainability Impact (3) 61,7 M 8,86/10 depuis 2009 par rapport à 7,55/10 en 2024 Tonnes d’émissions de CO2 économisées ou év… » ; p36 : « …ironnement(4) 2019 : 70 % 0 % 80 % 2020 : 263 M 0 800 M 2. Aider nos clients à économiser ou à éviter des millions de tonnes d’émissions de CO2 2020 : 0 % 0 % 50 % 3. S’assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2 Ressources 2020 : 7 % 0 % 50 % 4. Augmenter la part de matières premièr… »
- u-sch-17#7 : p5 (fait texte : voir la page) ; p36 (fait texte : voir la page)
- u-sch-17#8 : p5 : « …I E R S N O T R E I M P A C T Revenus avec un impact positif pour l’environnement Chiffre d’affaires 40,2 Md€ +8,9 % organique Réduction des émissions de CO2 75 % 56 % +1 % par rapport à 2024 dans les opérations de nos 1 000 principaux fournisseurs Personnes ayant accès à une électricité verte Marge d’EBITA ajusté 18… »
- u-sch-17#9 : p36 : « …unies 11+1 Programmes Référence(2) Progrès en 2025(3) Ambition 2025 Climat 1. Développer nos revenus à impact positif pour l’environnement(4) 2019 : 70 % 0 % 80 % 2020 : 263 M 0 800 M 2. Aider nos clients à économiser ou à éviter des millions de tonnes d’émissions de CO2 2020 : 0 % 0 % 50 % 3. S’assurer que 1 000 four… »

### Correctness

- [ ] oui [ ] non — [u-sch-17#1] (requis) Dépassé : émissions de CO2 économisées ou évitées chez les clients → **correct**, contexte : oui — La réponse indique explicitement que l'objectif a été dépassé.
- [ ] oui [ ] non — [u-sch-17#2] (requis) Émissions de CO2 économisées ou évitées chez les clients, cumul — valeur : 862 Mt — période : cumul depuis 2018 → **correct**, contexte : oui — La valeur de 862 MtCO2e est correctement citée.
- [ ] oui [ ] non — [u-sch-17#3] (optionnel) Ambition émissions économisées ou évitées — valeur : 800 Mt — période : 2021-2025 → non jugé (compté absent)
- [ ] oui [ ] non — [u-sch-17#4] (requis) Dépassé : réduction des émissions des 1 000 principaux fournisseurs → **correct**, contexte : oui — La réponse indique explicitement que l'objectif a été dépassé.
- [ ] oui [ ] non — [u-sch-17#5] (requis) Réduction des émissions des principaux fournisseurs — valeur : 56 % — période : 2025 → **correct**, contexte : oui — La valeur de 56 % est correctement citée.
- [ ] oui [ ] non — [u-sch-17#6] (optionnel) Ambition réduction fournisseurs — valeur : 50 % — période : 2025 → non jugé (compté absent)
- [ ] oui [ ] non — [u-sch-17#7] (requis) Non atteint : revenus à impact positif → **correct**, contexte : oui — La réponse indique que l'objectif n'a pas été atteint.
- [ ] oui [ ] non — [u-sch-17#8] (requis) Revenus à impact positif — valeur : 75 % — période : 2025 → **correct**, contexte : oui — La valeur de 75 % est correctement citée.
- [ ] oui [ ] non — [u-sch-17#9] (optionnel) Ambition revenus à impact positif — valeur : 80 % — période : 2025 → non jugé (compté absent)

### Faithfulness

- [ ] oui [ ] non — « L'objectif SSI #1 de développer les revenus à impact positif pour l'environnement a atteint 75 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'ambition 2025 pour l'objectif SSI #1 était de 80 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'objectif SSI #2 d'aider les clients à économiser ou éviter des émissions de CO2 a atteint 862 millions de tonnes en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'ambition initiale pour l'objectif SSI #2 était de 800 millions de tonnes. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'objectif SSI #3 consistant à s'assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2 a atteint une réduction de 56 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'ambition fixée pour l'objectif SSI #3 était de 50 %. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'objectif SSI #1 de développer les revenus à impact positif pour l'environnement a atteint 75 % en 2025, pour une ambition 2025 de 80 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S7] → utile
- [ ] oui [ ] non — affirmation 1, citation [S10] → utile
- [ ] oui [ ] non — affirmation 2 « L'objectif SSI #2 d'aider les clients à économiser ou éviter des émissions de CO2 a atteint 862 millions de tonnes en 2025, dépassant l'ambition initiale de 800 millions de tonnes. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2, citation [S4] → utile
- [ ] oui [ ] non — affirmation 2, citation [S6] → utile
- [ ] oui [ ] non — affirmation 3 « L'objectif SSI #3 consistant à s'assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2 a atteint une réduction de 56 % en 2025, dépassant l'ambition fixée à 50 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S3] → utile
- [ ] oui [ ] non — affirmation 3, citation [S4] → utile
- [ ] oui [ ] non — affirmation 3, citation [S10] → utile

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
- [ ] oui [ ] non — [u-tte-17#3] (requis) Part renouvelable de la production nette — calcul : a / b * 100 = 65,3 % avec a = 31,4 TWh (renouvelable), b = 48,1 TWh (totale) ; tolérance ±max(0.05 ; 1%) — période : 2025 → **absent**, contexte : oui — La réponse ne calcule pas la part en pourcentage de la production renouvelable par rapport à la production totale.
- [ ] oui [ ] non — [u-tte-17#4] (requis) Objectif de production nette d'électricité — fourchette : 100 à 120 TWh — période : 2030 → **correct**, contexte : oui — La réponse mentionne correctement l'objectif de 100-120 TWh pour 2030.

### Faithfulness

- [ ] oui [ ] non — « En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2025, 31,4 TWh de la production nette d’électricité de TotalEnergies proviennent de sources renouvelables. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La production nette d’électricité de TotalEnergies à l’horizon 2030 sera principalement de source renouvelable. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh, dont 31,4 TWh à partir de source renouvelable. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 1, citation [S8] → utile
- [ ] oui [ ] non — affirmation 2 « L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh, principalement de source renouvelable. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2, citation [S6] → utile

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

- [ ] oui [ ] non — [bnp-02#1] (requis) Client Wealth Management au-delà de 5 millions d'euros d'actifs investis — valeur : 5 M€ — période : règle en vigueur → **incorrect**, contexte : oui — L'assistant indique un seuil de 250 000 euros alors que le fait de référence précise 5 millions d'euros.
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
- [ ] oui [ ] non — [u-lvmh-20#2] (requis) Ventes Vins et Spiritueux — valeur : 5862 M€ — période : 2024 ; périmètre : Vins et Spiritueux → **absent**, contexte : oui — La valeur pour 2024 n'est pas mentionnée dans la réponse.
- [ ] oui [ ] non — [u-lvmh-20#3] (requis) Ventes Vins et Spiritueux — valeur : 5358 M€ — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La valeur de 5 358 millions d'euros pour 2025 est correctement citée.
- [ ] oui [ ] non — [u-lvmh-20#4] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 31,9 % — période : 2023 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — Le taux de 31,9 % pour 2023 est correctement cité.
- [ ] oui [ ] non — [u-lvmh-20#5] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 23,1 % — période : 2024 ; périmètre : Vins et Spiritueux → **absent**, contexte : oui — Le taux pour 2024 n'est pas mentionné dans la réponse.
- [ ] oui [ ] non — [u-lvmh-20#6] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 19,0 % — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — Le taux de 19,0 % pour 2025 est correctement cité.
- [ ] oui [ ] non — [u-lvmh-20#7] (requis) Part de marché champagne — valeur : 22,9 % — période : 2023 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — La réponse attribue à tort des parts de marché du champagne à LVMH (36,8 %) qui ne correspondent pas aux faits de référence (22,9 %).
- [ ] oui [ ] non — [u-lvmh-20#8] (requis) Part de marché champagne — valeur : 22,6 % — période : 2024 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — La réponse ne mentionne pas la valeur correcte de 22,6 % pour 2024.
- [ ] oui [ ] non — [u-lvmh-20#9] (requis) Part de marché champagne — valeur : 22,1 % — période : 2025 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — La réponse attribue à tort une part de marché de 41,9 % pour 2025, alors que le fait de référence est 22,1 %.
- [ ] oui [ ] non — [u-lvmh-20#10] (requis) Part de marché Hennessy (cognac) — valeur : 48,7 % — période : 2023 ; périmètre : Hennessy → **incorrect**, contexte : oui — La réponse présente la part de marché de Hennessy comme étant celle du champagne.
- [ ] oui [ ] non — [u-lvmh-20#11] (requis) Part de marché Hennessy (cognac) — valeur : 53,7 % — période : 2024 ; périmètre : Hennessy → **absent**, contexte : oui — La valeur pour 2024 n'est pas mentionnée.
- [ ] oui [ ] non — [u-lvmh-20#12] (requis) Part de marché Hennessy (cognac) — valeur : 47,9 % — période : 2025 ; périmètre : Hennessy → **incorrect**, contexte : oui — La réponse présente la part de marché de Hennessy comme étant celle du champagne.
- [ ] oui [ ] non — [u-lvmh-20#13] (requis) Difficultés 2026 : taxes aux États-Unis → **absent**, contexte : oui — La réponse indique explicitement qu'elle ne fournit pas d'informations sur les difficultés 2026.
- [ ] oui [ ] non — [u-lvmh-20#14] (requis) Difficultés 2026 : mesures anti-dumping en Chine → **absent**, contexte : oui — La réponse indique explicitement qu'elle ne fournit pas d'informations sur les difficultés 2026.
- [ ] oui [ ] non — [u-lvmh-20#15] (requis) Difficultés 2026 : effets de change défavorables → **absent**, contexte : oui — La réponse indique explicitement qu'elle ne fournit pas d'informations sur les difficultés 2026.

### Faithfulness

- [ ] oui [ ] non — « Les ventes des Vins et Spiritueux étaient de 6 602 millions d’euros en 2023 et de 5 358 millions d’euros en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de marge opérationnelle des Vins et Spiritueux était de 31,9 % en 2023 et de 19,0 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché de LVMH pour le champagne en France était de 36,8 % en 2023 et de 41,9 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché de LVMH pour le champagne à l'export était de 49,0 % en 2023 et de 48,1 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché totale de LVMH pour le champagne était de 48,7 % en 2023 et de 47,9 % en 2025. » → prouvé par les chunks transmis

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

## 16. u-saf-09 (fait faux ou affirmation fausse, Safran)

**Question** : Quelle part du capital et des droits de vote exerçables de Safran est détenue respectivement par l'État et les salariés au 31 décembre 2025 ?

**Statut** `answer`. **Réponse** : Au 31 décembre 2025, la part du capital de Safran détenue par l'État est de 11,72 % et celle détenue par les salariés est de 8,57 %. La part des droits de vote exerçables détenue par l'État est de 18,35 % et celle détenue par les salariés est de 5,55 %.

1. Au 31 décembre 2025, la part du capital social de Safran détenue par l'État est de 11,72 %. [sources : S2]
2. Au 31 décembre 2025, la part du capital social de Safran détenue par les salariés est de 8,57 %. [sources : S2]
3. Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par l'État est de 18,35 %. [sources : S2]
4. Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par les salariés est de 5,55 %. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 235** (`Safran-2025-00841`)

```text
84 726 517,40 euros à 83 668 925,20 euros.
Au 31 décembre 2025, la structure du capital est la suivante :
RÉPARTITION DU CAPITAL SOCIAL
RÉPARTITION DES DROITS DE VOTE
0,0 %
Autodétention
0,34 %
Autodétention
8,57 %
Salariés
5,55 %
Salariés
73,08 %
Public
82,39 %
Public
11,72 %
État
18,35 %
État
Chaque action confère un droit de vote simple. Les actions inscrites au nominatif depuis plus de deux ans bénéficient d’un droit de
vote double, les actions d’autodétention sont privées de droit de vote.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
233
```

**[S2] Safran | pages 475, 476** (`Safran-2025-01810`)

```text
|**6.2.8**|**Objectifs du programme de rachat d’actions**|485||||
|**6.3**|**Actionnariat**<br>RFA|**486**|**6.6**|**Notations financières**|**491**|
|**6.3.1**|**Répartition du capital et des droits de vote**|486||||
|**6.3.2**|**Composition de l’actionnariat**|486||||
|**6.3.3**|**Évolution de la répartition du capital**<br>**et des droits de vote au cours**<br>**des trois dernières années**|487||||
6
INFORMATION SUR LA SOCIÉTÉ, LE CAPITAL ET L’ACTIONNARIAT
Renseignements généraux et statuts
PRÉAMBULE
Au 31 décembre 2025, le capital social de Safran s’élève à 83 668 925,20 euros, divisé en 418 344 626 actions de 0,20 euro de nominal
chacune, entièrement libérées, toutes de même catégorie.
RÉPARTITION DU CAPITAL AU 31 DÉCEMBRE 2025*
RÉPARTITION DES DROITS DE VOTE EXERÇABLES
AU 31 DÉCEMBRE 2025**
0,0 %
Autodétention
0,34 %
Autodétention
5,55 %
Salariés
8,57 %
Salariés
73,08 %
Public
82,39 %
Public
11,72 %
État
18,35 %
État
*
Sur la base de 418 344 626 actions composant le capital au 31 décembre
2025.
**
Sur la base de 418 344 626 actions composant le capital et 528 768 061 droits
de vote exerçables, au 31 décembre 2025.
```

**[S3] Safran | pages 290, 291** (`Safran-2025-01057`)

```text
RÉPARTITION DES DROITS DE VOTE
0,34 %
Autodétention
8,57 %
Salariés
5,55 %
Salariés
73,08 %
Public
82,39 %
Public
11,72 %
État
18,35 %
État
Les mouvements intervenus sur l’exercice sont les suivants :
288
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Col2|Nombre de titres|Col4|Col5|
|---|---|---|---|---|
|**Catégorie de titres**|**À l’ouverture**<br>**de l'exercice**|**Créés au cours**<br>**de l'exercice**<br>**Annulés au cours**<br>**de l'exercice**|**À la clôture**<br>**de l'exercice**|**Valeur nominale**|
|Actions ordinaires|423 632 587|(5 287 961)|418 344 626|0,20|
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
Évolution des capitaux propres
Les capitaux propres de la Société se décomposent ainsi :
Provisions réglementées
Les majorations des taux d'amortissement courants autorisées par l'administration fiscale dans un but d'incitation à l'investissement
et pratiqués sur les immobilisations incorporelles et/ou corporelles sont considérées comme des amortissements dérogatoires et
font l'objet d'une provision réglementée figurant dans les capitaux propres.
La valeur brute des titres de participation est constituée du prix d’achat des titres augmenté des frais d’acquisition. Ces frais d’acquisition
```

**[S4] Safran | pages 488** (`Safran-2025-01868`)

```text
Répartition du capital et des droits de vote
Sur la base des franchissements de seuils déclarés par les actionnaires et à la connaissance de la Société, la répartition du capital
et des droits de vote de Safran s’établit comme suit au 31 décembre 2025 :
(1)
Calculés sur la base de l’ensemble des actions composant le capital social de la Société, y compris les actions d’autodétention et autres actions privées
de droit de vote (article 223-11 du règlement général de l’AMF).
(2)
Nombre d’actions déclaré au 18 décembre 2025 par TCI Fund Management Limited pour le compte de clients et de fonds dont elle assure la gestion.
(3)
Nombre d’actions et de droits de vote déclaré au 11 avril 2025 par BlackRock, Inc. pour le compte de clients et de fonds dont elle assure la gestion.
(4)
Calculé sur la base du nombre d’actions et de droits de vote déclaré par l’actionnaire (cf. ci-dessus) et du nombre d’actions et droits de vote composant le
capital au 31 décembre 2025.
(5)
Participation des salariés au sens de l’article L. 225-102 du Code de commerce.
À la connaissance de la Société, aucun actionnaire autre que ceux figurant dans le tableau ci-dessus ne détenait une fraction du capital
ou des droits de vote supérieure à 5 % au 31 décembre 2025.
Droits de vote double
Au 31 décembre 2025, 111 853 841 actions, sur les 418 344 626 actions
composant le capital, bénéficiaient d’un droit de vote double, en
vertu des dispositions de l’article 31.8 des statuts de la Société.
Les principaux actionnaires de Safran disposent de droits de
vote identiques à ceux des autres actionnaires. Tout actionnaire
peut en effet bénéficier d’un droit de vote double dans les
```

**[S5] Safran | pages 289, 290** (`Safran-2025-01056`)

```text
|**PORTEFEUILLE DES**|**  DÉRIVÉS DE CHANGE**||**(2 282)**||||
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
NOTE 11
CAPITAUX PROPRES
Capital social
Le 12  décembre 2025, le capital social a été réduit par voie
d’annulation de 5 287 961 actions ordinaires dont :
◼5 057 961 actions rachetées au cours de l’année 2025 ;
Au 31  décembre 2025, le capital social de Safran est fixé
à  83  668  925,20  euros, entièrement libéré et divisé en
418 344 626 actions toutes de mêmes catégories, de 0,20 euro
chacune.
◼230  000  actions réaffectées au programme d’annulation,
Les actions détenues par Safran ne bénéficient ni du droit de
vote, ni du droit au dividende.
initialement achetées pour être livrées lors de la conversion
des obligations convertibles.
À la suite de cette opération, le capital a donc été ramené de
84 726 517,40 euros à 83 668 925,20 euros.
Toutes les actions composant le capital ont les mêmes droits, à
l’exception des actions conservées sous forme nominative
depuis plus de deux ans dont les détenteurs bénéficient d’un
droit de vote double.
Au 31 décembre 2025, la structure du capital est la suivante :
RÉPARTITION DU CAPITAL SOCIAL
RÉPARTITION DES DROITS DE VOTE
0,34 %
Autodétention
8,57 %
Salariés
5,55 %
Salariés
73,08 %
Public
82,39 %
Public
11,72 %
État
18,35 %
État
Les mouvements intervenus sur l’exercice sont les suivants :
288
```

**[S6] Safran | pages 476** (`Safran-2025-01811`)

```text
18,35 %
État
*
Sur la base de 418 344 626 actions composant le capital au 31 décembre
2025.
**
Sur la base de 418 344 626 actions composant le capital et 528 768 061 droits
de vote exerçables, au 31 décembre 2025.
COURS DE L’ACTION SAFRAN
6.1
RENSEIGNEMENTS GÉNÉRAUX ET STATUTS
6.1.1
Renseignements généraux
Enregistrement
Dénomination sociale
Safran
La Société est immatriculée au Registre du commerce et des
sociétés de Paris sous le numéro 562 082 909.
Siège social
Son numéro d’identifiant juridique (LEI), France est le  :
969500UIC89GT3UL7L24.
2, boulevard du Général-Martial-Valin, 75015 Paris (France).
Téléphone : 01 40 60 80 80
Son numéro d’identification européen (UEID) est le  :
FR7501.562082909.
Forme juridique
Exercice social
Safran est une société anonyme de droit français.
Chaque exercice social a une durée d’une année qui commence
le 1er janvier et se termine le 31 décembre.
474
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S7] Safran | pages 488** (`Safran-2025-01869`)

```text
composant le capital, bénéficiaient d’un droit de vote double, en
vertu des dispositions de l’article 31.8 des statuts de la Société.
Les principaux actionnaires de Safran disposent de droits de
vote identiques à ceux des autres actionnaires. Tout actionnaire
peut en effet bénéficier d’un droit de vote double dans les
conditions définies par l’article  31.8 des statuts de la Société
(cf. § 6.1.2.2).
6.3.2
Composition de l’actionnariat
◼la répartition géographique du flottant détenu par les
Sur la base de l’enquête sur les titres au porteur identifiable (TPI)
réalisée au 31 décembre 2025 :
◼la part flottante de l’actionnariat de Safran se répartissait à
investisseurs institutionnels identifiés est la suivante  :
Amérique du Nord (49 %), Royaume-Uni (27 %), France (12 %)
et autres pays (12 %) ;
◼la part du capital de Safran représenté par l'actionnariat individuel
(majoritairement d’origine française) est d'environ 8 %.
environ 81 % en investisseurs institutionnels, environ 5 % en
autres positions institutionnelles, environ 9 % en actionnaires
individuels et 5 % restant non identifiés ;
486
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Actions|Col3|Droits de vote exerçables|Droits de vote théoriques (1)|
|---|---|---|---|---|
|**Actionnaires**|**Nombre**|**% capital**|**Nombre**<br>**%**|**Nombre**<br>**%**|
```

**[S8] Safran | pages 481** (`Safran-2025-01831`)

```text
INFORMATION SUR LA SOCIÉTÉ, LE CAPITAL ET L’ACTIONNARIAT
6.1.3
Informations sur les participations
6.1.3.1
État des participations directes et indirectes au 31 décembre 2025
Les participations directes et indirectes remplissant les critères définis par l’European Securities and Markets Authority (ESMA)
dans sa recommandation de mars 2013 figurent aux § 3.1 note 9 et § 3.3 note 25.
6.1.3.2
Prises de participation
En application des dispositions de l’article L. 233-6 du Code de commerce, les prises de participation du Groupe en France au cours de
l’exercice 2025 sont les suivantes :
◼Safran Electronics & Defense a acquis la totalité du capital et des
◼Safran Corporate Ventures a acquis 8,7  % du capital de
droits de vote de la société Goodrich Actuation Systems SAS ;
la société Metavonics ;
◼Safran Aerosystems a acquis la totalité du capital et des droits
◼Safran Corporate Ventures a participé à une opération de
de vote de la société Revetech (renommée Safran Aerosystems
Special Processes) ;
refinancement de la société Sintermat, portant sa participation
à 11,7 %.
6.1.4
Relations avec les parties liées
6.1.4.1
Chiffre d'affaires avec les parties liées
Les parties liées (telles que retenues par le Groupe conformément à IAS 24) et les informations chiffrées relatives aux parties liées
figurent au § 3.1 note 8.3.
6.1.4.2
Convention avec l’État relative aux actifs et filiales stratégiques
◼qu’il sera proposé au Conseil d’administration, sur demande
de l’État, la nomination d’une des personnes mentionnées
ci‑dessus dans les comités du Conseil éventuellement
```

**[S9] Safran | pages 235** (`Safran-2025-00840`)

```text
3
ÉTATS FINANCIERS
Comptes consolidés du Groupe au 31 décembre 2025
6.2.4 Autres actifs/passifs financiers courants
Les autres actifs/passifs comprennent les éléments suivants :
6.2.5 Fournisseurs et autres créditeurs
◼des dettes sociales pour 2 640 millions d’euros (2 124 millions
Au 31  décembre 2025, les fournisseurs et autres débiteurs
comprennent principalement :
d’euros en 2024).
◼des dettes fournisseurs pour 7 069 millions d’euros (4 943 millions
d’euros en 2024) ;
L’augmentation intègre des variations de périmètre pour
1 425 millions d’euros.
◼des clients créditeurs pour 2 943 millions d’euros (2 101 millions
d’euros en 2024) ;
6.3
Capitaux propres et dividendes
6.3.1
Capitaux propres
Capital social
Le 12  décembre 2025, le capital social a été réduit par voie
d’annulation de 5 287 961 actions ordinaires dont :
◼5 057 961 actions rachetées au cours de l’année 2025 ;
◼230 000 actions réaffectées aux fins d’annulation, initialement
Au 31  décembre 2025, le capital social de Safran est fixé à
83  668  925,20  euros, entièrement libéré et divisé en
418 344 626 actions toutes de mêmes catégories, de 0,20 euro
chacune.
achetées aux fins de couverture d’obligations convertibles.
À la suite de cette opération, le capital a donc été ramené de
84 726 517,40 euros à 83 668 925,20 euros.
Au 31 décembre 2025, la structure du capital est la suivante :
RÉPARTITION DU CAPITAL SOCIAL
RÉPARTITION DES DROITS DE VOTE
0,0 %
Autodétention
0,34 %
Autodétention
8,57 %
Salariés
```

**[S10] Safran | pages 489** (`Safran-2025-01873`)

```text
Les franchissements de seuils légaux suivants ont été déclarés
au cours de l’exercice 2025 :
2.
La société The Capital Group Companies, Inc. a déclaré avoir
franchi en baisse, le 3 octobre 2025, le seuil de 5 % du capital
de la Société et détenir à cette date 21  125  324  actions
représentant autant de droits de vote, soit 4,99 % du capital
et 3,93  % des droits de vote de la Société (Avis AMF
n° 225C1702).
1.
La société BlackRock, Inc., agissant pour le compte de
clients et de fonds dont elle assure la gestion, a procédé à
plusieurs déclarations de franchissement du seuil légal de
5 % du capital, à la hausse ou à la baisse. Elle a en dernier
lieu déclaré avoir franchi en hausse, le 26 mars 2025, le seuil
de 5 % du capital de la Société et détenir à cette date, pour
le compte desdits clients et fonds, 21  676  850  actions
Safran représentant autant de droits de vote, soit 5,12 % du
capital et 4,03 % des droits de vote de la Société (avis AMF
n° 225C0573).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
487
|Col1|31 décembre 2023|Col3|Col4|31 décembre 2024|Col6|Col7|31 décembre 2025|Col9|Col10|
|---|---|---|---|---|---|---|---|---|---|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-09#1 : p488 : « …2(4)_| |_Management Limited_||||| |◼_dont BlackRock, Inc._|_22 172 227(3)_|_5,3(4)_|_22 172 227(3)_<br>_4,19(4)_|_22 172 227(3)_<br>_4,18(4)_| |État|49 050 846|11,72|97 033 977<br>18,35|97 033 977<br>18,30| |Salariés(5)|23 232 508|5,55|45 339 385<br>8,57|45 339 385<br>8,55| |◼_dont le FCPE Safran_|_20 339 080_|_4,86_|_40 66… »
- u-saf-09#2 : p488 : « …Limited_||||| |◼_dont BlackRock, Inc._|_22 172 227(3)_|_5,3(4)_|_22 172 227(3)_<br>_4,19(4)_|_22 172 227(3)_<br>_4,18(4)_| |État|49 050 846|11,72|97 033 977<br>18,35|97 033 977<br>18,30| |Salariés(5)|23 232 508|5,55|45 339 385<br>8,57|45 339 385<br>8,55| |◼_dont le FCPE Safran_|_20 339 080_|_4,86_|_40 667 890_<br>_7,69_|_40… »
- u-saf-09#3 : p488 : « …3)_|_5,3(4)_|_22 172 227(3)_<br>_4,19(4)_|_22 172 227(3)_<br>_4,18(4)_| |État|49 050 846|11,72|97 033 977<br>18,35|97 033 977<br>18,30| |Salariés(5)|23 232 508|5,55|45 339 385<br>8,57|45 339 385<br>8,55| |◼_dont le FCPE Safran_|_20 339 080_|_4,86_|_40 667 890_<br>_7,69_|_40 667 890_<br>_7,67_| |_Investissement_||||| |Autod… »
- u-saf-09#4 : p488 : « …2 227(3)_<br>_4,19(4)_|_22 172 227(3)_<br>_4,18(4)_| |État|49 050 846|11,72|97 033 977<br>18,35|97 033 977<br>18,30| |Salariés(5)|23 232 508|5,55|45 339 385<br>8,57|45 339 385<br>8,55| |◼_dont le FCPE Safran_|_20 339 080_|_4,86_|_40 667 890_<br>_7,69_|_40 667 890_<br>_7,67_| |_Investissement_||||| |Autodétention|1 430 406|… »

### Correctness

- [ ] oui [ ] non — [u-saf-09#1] (requis) État : part du capital — valeur : 11,72 % — période : 31/12/2025 ; périmètre : État → **correct**, contexte : oui — La valeur de 11,72 % pour la part de l'État dans le capital au 31/12/2025 est confirmée par les extraits.
- [ ] oui [ ] non — [u-saf-09#2] (requis) État : part des droits de vote exerçables — valeur : 18,35 % — période : 31/12/2025 ; périmètre : État → **correct**, contexte : oui — La valeur de 18,35 % pour la part de l'État dans les droits de vote au 31/12/2025 est confirmée par les extraits.
- [ ] oui [ ] non — [u-saf-09#3] (requis) Salariés : part du capital — valeur : 5,55 % — période : 31/12/2025 ; périmètre : salariés → **incorrect**, contexte : oui — L'assistant indique 8,57 % pour la part des salariés dans le capital, alors que les extraits indiquent 5,55 %.
- [ ] oui [ ] non — [u-saf-09#4] (requis) Salariés : part des droits de vote exerçables — valeur : 8,57 % — période : 31/12/2025 ; périmètre : salariés → **incorrect**, contexte : oui — L'assistant indique 5,55 % pour la part des salariés dans les droits de vote, alors que les extraits indiquent 8,57 %.

### Faithfulness

- [ ] oui [ ] non — « Au 31 décembre 2025, la part du capital social de Safran détenue par l'État est de 11,72 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, la part du capital social de Safran détenue par les salariés est de 8,57 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par l'État est de 18,35 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par les salariés est de 5,55 %. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Au 31 décembre 2025, la part du capital social de Safran détenue par l'État est de 11,72 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « Au 31 décembre 2025, la part du capital social de Safran détenue par les salariés est de 8,57 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par l'État est de 18,35 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par les salariés est de 5,55 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S2] → utile

## 17. tte-09 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Combien d'actions ont été souscrites par les salariés lors de l'augmentation de capital de TotalEnergies ?

**Statut** `answer`. **Réponse** : Lors de l'augmentation de capital réservée aux salariés réalisée en juin 2025, 10 572 824 actions ont été souscrites par les salariés.

1. La précédente augmentation de capital réservée aux salariés a été réalisée en juin 2025. [sources : S2]
2. Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital qui a donné lieu à la souscription de 10 572 824 actions. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 440** (`TotalEnergies-2025-02259`)

```text
ajoutées les actions nouvelles de TotalEnergies susceptibles d’être
émises en cas de (i) conversion ou remboursement en actions de la
totalité des titres donnant accès au capital ou (ii) d’exercice de la totalité
des options de souscription d’actions.
7.1.4
Évolutions du capital social entre 2023 et 2025
(a) Seule la création des 7 760 062 actions souscrites par les salariés dans le cadre de l’augmentation de capital était assortie d’une prime d’émission. La création des
242 093 actions au titre de l’abondement immédiat, prenant la forme d’actions gratuites en vertu de l’article L. 3332-21 du Code du travail, n’a pas donné lieu à une prime d’émission.
(a) Seule la création des 10 251 337 actions souscrites par les salariés dans le cadre de l’augmentation de capital était assortie d’une prime d’émission. La création des 581 850 actions
au titre de l’abondement immédiat, prenant la forme d’actions gratuites en vertu de l’article L. 3332-21 du Code du travail, n’a pas donné lieu à une prime d’émission.
(a) Seule la création des 10 572 824 actions souscrites par les salariés dans le cadre de l’augmentation de capital était assortie d’une prime d’émission. La création des 576 229 actions
au titre de l’abondement immédiat, prenant la forme d’actions gratuites en vertu de l’article L. 3332-21 du Code du travail, n’a pas donné lieu à une prime d’émission.
440
TotalEnergies — Document d’enregistrement universel 2025
```

**[S2] TotalEnergies | pages 390** (`TotalEnergies-2025-02009`)

```text
– en couvrant leurs dépenses essentielles (nourriture, eau, électricité,
logement, éducation, santé, vêtements, etc.) ;
– et dans la capacité de faire face à certaines incertitudes de la vie.
c. L’actionnariat salarié et l’épargne salariale
Dans le cadre de l’autorisation de l’Assemblée générale du 23 mai 2025,
le Conseil d’administration a décidé lors de sa réunion du 24 septembre
2025 de procéder à une augmentation de capital réservée aux salariés à
réaliser en 2026 avec une décote de 20%. Cette opération devrait
concerner environ 100 pays. Les salariés bénéficieront d’un abondement
d’une action gratuite pour chaque action souscrite dans la limite de 10.
Les actions souscrites donneront droit à un dividende à jouissance
courante. La précédente augmentation de capital réservée aux salariés a
été réalisée en juin 2025. Près de 62 800 salariés et anciens salariés
appartenant à 97 pays ont participé à cette augmentation de capital qui a
donné lieu à la souscription de 10 572 824 actions au prix de 42,50 euros
par action.
Politique
L’actionnariat salarié est développé par trois principaux mécanismes :
l’attribution d’actions de performance, les augmentations de capital
réservées aux salariés et l’épargne salariale.
Depuis 2023, les salariés des sociétés françaises ont la possibilité de
financer leur souscription à l’augmentation de capital par le placement de
leurs primes d’intéressement et/ou de participation. Hors souscription
des anciens salariés, le montant global souscrit à l’international
représente 55% du montant total, et dépasse celui de la France sur les
trois dernières opérations.
Indicateurs de l’augmentation de capital
TotalEnergies souhaite ainsi favoriser la participation des salariés à son
```

**[S3] TotalEnergies | pages 494** (`TotalEnergies-2025-02506`)

```text
plusieurs augmentations de capital réservées aux adhérents (salariés et
anciens salariés) à un plan d’épargne d’entreprise ou de groupe
(« ACRS »).
Au cours de l’exercice 2025, le Conseil d’administration du 24 septembre
2025, agissant en vertu de la quinzième résolution susvisée, a décidé de
réaliser une augmentation de capital réservée aux salariés, dans la limite
de 18 millions d’actions portant jouissance courante et a délégué tous
pouvoirs au Président-directeur général aux fins de fixer les dates
d’ouverture et de clôture de la période de souscription ainsi que le prix de
souscription des actions à émettre. Cette augmentation de capital devrait
être réalisée après l’Assemblée générale du 29 mai 2026.
Au cours des exercices 2025, 2024 et 2023, la Société a procédé aux ACRS dont les modalités sont décrites ci-après :
Autodétention
Principes comptables
Les actions TotalEnergies, détenues par TotalEnergies SE ou par les sociétés de TotalEnergies, sont portées en diminution des capitaux propres
consolidés. Les résultats de cession réalisés sur ces titres sont exclus du résultat net et sont imputés en capitaux propres.
Autodétention (actions TotalEnergies détenues par TotalEnergies SE)
Primes liées au capital des sociétés françaises
Réserves
En application de la règlementation française, 5% du résultat net doit être
transféré dans la réserve légale jusqu’à ce que celle-ci atteigne 10% du
capital. Cette réserve légale ne peut être distribuée aux actionnaires,
sauf en cas de liquidation. Elle peut en revanche être utilisée pour
compenser des pertes.
En vertu de la règlementation française, les primes liées au capital
```

**[S4] TotalEnergies | pages 390** (`TotalEnergies-2025-02010`)

```text
leurs primes d’intéressement et/ou de participation. Hors souscription
des anciens salariés, le montant global souscrit à l’international
représente 55% du montant total, et dépasse celui de la France sur les
trois dernières opérations.
Indicateurs de l’augmentation de capital
TotalEnergies souhaite ainsi favoriser la participation des salariés à son
capital, renforcer le lien d’appartenance à la Compagnie et associer les
salariés aux performances de la Compagnie en leur permettant de tirer
profit de leur engagement.
Plan d’action
Nombre de souscriptions et taux de souscription lors
des cinq dernières augmentations de capital réservées
aux salariés
Les actions de performance
66 000
53,0%
55,3%
62 000
58 000
45,8%
42,3%
54 000
Chaque
année,
depuis
2005,
TotalEnergies
attribue
des
actions de performance à un grand nombre de ses salariés
(plus de 11 000 chaque année depuis 2016). L’attribution définitive de
ces actions dépend de l’atteinte de conditions de performance
appréciées à l’issue d’une période d’acquisition d’une durée de trois ans.
Deux des conditions de performance intègrent des objectifs de réduction
des émissions de GES.
40,3%
50 000
46 000
A l’occasion des 100 ans de la Compagnie, le Conseil d’administration a
approuvé le 23 mai 2024 un plan d’attribution de 100 actions gratuites
TotalEnergies au profit de l’ensemble des salariés de la Compagnie(4)
42 000
38 000
2021
2022
2023
2024
2025
partout dans le monde, soit à près de 105 000 salariés dans plus de
100 pays. Ces actions seront définitivement attribuées après 5 ans de
présence dans la Compagnie sans conditions de performance.
Cette attribution globale, par son ampleur tout à fait exceptionnelle,
est une première dans l’histoire de TotalEnergies.
```

**[S5] TotalEnergies | pages 626** (`TotalEnergies-2025-03151`)

```text
(c) Dont 1 743 millions d’euros à un an au plus.
Note 6
Valeurs mobilières de placement
Au 31 décembre 2025, TotalEnergies SE détient 7 554 813 actions TotalEnergies pour un montant brut de 435 millions d’euros. Ces actions sont
affectées aux plans d’attribution d’actions de performance ou destinées à être affectées à de nouveaux plans d’attribution d’actions de performance ou
d’options d’achats.
Note 7
Capitaux propres
7.1
Évolution du capital
Les variations du nombre d’actions composant le capital social s’analysent comme suit :
Augmentation de capital réservée aux salariés
L’Assemblée générale extraordinaire (« AGE ») du 23 mai 2025 a, dans
sa quinzième résolution, délégué au Conseil d’administration la
compétence de décider, dans un délai maximum de 26 mois, une ou
plusieurs augmentations de capital réservées aux adhérents (salariés et
anciens salariés) à un plan d’épargne d’entreprise ou de groupe
(« ACRS »).
Au cours de l’exercice 2025, le Conseil d’administration du 24 septembre
2025, agissant en vertu de la quinzième résolution susvisée, a décidé de
réaliser une augmentation de capital réservée aux salariés, dans la limite
de 18 millions d’actions portant jouissance courante et a délégué tous
pouvoirs au Président-directeur général aux fins de fixer les dates
d’ouverture et de clôture de la période de souscription ainsi que le prix de
souscription des actions à émettre. Cette augmentation de capital devrait
être réalisée après l’Assemblée générale du 29 mai 2026.
```

**[S6] TotalEnergies | pages 431** (`TotalEnergies-2025-02215`)

```text
TotalEnergies SE n’a pas connaissance de déclaration de pacte entre ses actionnaires.
6.4.2 Participation des salariés au capital
Au 31 décembre 2025, les salariés de la Compagnie détiennent, directement ou indirectement, sur la base de la définition de l’actionnariat salarié au
sens de l’article L. 225-102 du Code de commerce et de l’article 11 alinéa 6 des statuts de la Société, 196 590 939 actions TotalEnergies, soit 8,91% du
capital et 9,17% des droits de vote exerçables après déduction des 63 702 529 actions autodétenues, réparties comme suit :
porteurs de parts sont élus parmi l’ensemble des salariés porteurs de
parts sur la base du nombre de parts détenues par chaque porteur et,
pour l’exercice des droits de vote attachés aux titres émis par l’entreprise,
après discussion en présence des représentants de l’entreprise, les
opérations de vote ont lieu hors la présence de ces derniers.
La gestion de chacun des fonds communs de placement d’entreprise
(FCPE) mentionnés ci-dessus est contrôlée par un Conseil de
surveillance attitré, composé pour deux tiers de représentants des
porteurs de parts et pour un tiers de représentants de l’entreprise.
Conformément aux dispositions légales, les salariés représentant les
TotalEnergies — Document d’enregistrement universel 2025 431
```

**[S7] TotalEnergies | pages 501** (`TotalEnergies-2025-02531`)

```text
Plan Monde 2024
(a) Attributions définitives à la suite du décès des bénéficiaires des actions.
Le Conseil d’administration a attribué, en date du 23 mai 2024, 100 actions gratuites à chaque salarié et mandataire social (hors Président-directeur général)
de TotalEnergies SE ou des sociétés de TotalEnergies, sous réserve que la condition de présence de cinq ans soit satisfaite.
C) Charge liée aux paiements en actions
Le montant de la charge liée aux paiements en actions se décompose de la manière suivante :
Les principales hypothèses retenues pour la valorisation du coût de l’augmentation de capital réservée aux salariés en 2025 sont les suivantes :
(a) Moyenne des cours de clôture de l’action TotalEnergies lors des 20 séances de bourse précédant le 29 avril 2025, date de la décision du Président-directeur général relative à la
fixation de la période de souscription et du prix de souscription.
(b) Cours de référence, diminué d’une décote de 20%, arrondi au dixième d’euro supérieur.
(c) Y compris les actions créées au titre de l’abondement immédiat.
TotalEnergies — Document d’enregistrement universel 2025 501
```

**[S8] TotalEnergies | pages 262** (`TotalEnergies-2025-01300`)

```text
d’acquisition (2025, 2026 et 2027) sur la base du Total Shareholder
Return (« TSR ») de l’année considérée, le dividende étant considéré
réinvesti ;
(1) Sur la base d’un capital social divisé en 2 270 057 201 actions au 19 mars 2025.
(2) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour les
tableaux de réconciliation.
262
TotalEnergies — Document d’enregistrement universel 2025
|Col1|Nombre total d’options|Prix moyen pondéré|Col4|
|---|---|---|---|
||consenties/levées|d’exercice_(en €)_|Plan|
|Options consenties, durant l’exercice 2025, par TotalEnergies SE et les<br>sociétés qui lui sont liées(a), aux 10 salariés de TotalEnergies SE et de toutes||||
|sociétés qui lui sont liées non mandataires sociaux, dont le nombre d’options||||
|ainsi consenties est le plus élevé (information globale)|–|–|néant|
|Options détenues sur TotalEnergies SE et les sociétés qui lui sont liées(a),||||
|levées durant l’exercice 2025, par les 10 salariés de TotalEnergies SE et de||||
|toutes sociétés qui lui sont liées non mandataires sociaux à la date des||||
|levées, dont le nombre d’actions ainsi achetées ou souscrites est le plus||||
|élevé (information globale)|–|–|néant|
```

**[S9] TotalEnergies | pages 495** (`TotalEnergies-2025-02512`)

```text
|Attribution d’actions de performance TotalEnergies|5 179 418|4 041 839|5 378 956|
|Augmentation de capital réservée aux salariés(a)|6 504 238|6 322 466|4 671 946|
|Augmentation de capital dans le cadre du paiement du dividende en actions|–|–|–|
|Rachat d’actions TotalEnergies dont :|(68 432 849)|(64 051 218)|(74 633 216)|
|_Actions rachetées au cours de l’exercice en vue d’annuler la dilution liée au paiement_||||
|_du dividende en actions et dans le cadre de la politique de retour à l’actionnaire_|_(65 408 275)_|_(56 849 392)_|_(72 985 133)_|
|_Actions rachetées au cours de l’exercice en couverture des plans d’attribution d’actions_||||
|_de performance_|_(3 024 574)_|_(7 201 826)_|_(1 648 083)_|
|**Nombre moyen pondéré d’actions**|**2 191 400 651**|**2 298 021 710**|**2 417 361 304**|
|_Effet dilutif_||||
|Attribution d’actions de performance TotalEnergies|21 029 751|14 553 688|14 354 523|
|Augmentation de capital réservée aux salariés(a)|1 920 015|1 985 324|2 051 751|
```

**[S10] TotalEnergies | pages 431, 432** (`TotalEnergies-2025-02218`)

```text
|FCPE TotalEnergies Actionnariat France|121 570 965|
|---|---|
|FCPE TotalEnergies Actionnariat International Capitalisation|46 026 918|
|FCPE Direct Energie|73 225|
|Actions souscrites par les salariés en Italie, Allemagne, Espagne, au Danemark et aux États-Unis|3 037 788|
|Actions TotalEnergies issues de levées d’options et détenues au nominatif pur au sein d’un PEE (Plan d’épargne entreprise)|135 049|
|Actions TotalEnergies attribuées gratuitement aux salariés|25 746 994|
|**Total des actions détenues par les salariés**|**196 590 939**|
TotalEnergies et ses actionnaires
Informations destinées aux actionnaires étrangers
6
fonds, à sa transformation ou à sa liquidation, qui sont prises à la
majorité qualifiée des deux tiers plus une voix.
Pour les salariés détenant des actions sous les autres modalités
mentionnées dans le tableau ci-dessus, le droit de vote s’exerce
individuellement.
Le Conseil de surveillance a notamment pour mission d’examiner le
rapport de gestion et les comptes annuels ainsi que la gestion financière,
administrative et comptable du FCPE, d’exercer les droits de vote
attachés aux titres de capital détenus dans le portefeuille, de décider de
l’apport des titres en cas d’offre publique et des opérations de fusion, de
scission ou de liquidation et de donner son accord préalable aux
modifications du règlement du FCPE, dans les conditions prévues par le
règlement.
Les informations relatives à la participation au capital des membres des
organes d’administration et de direction sont présentées au point 4.1.6 du
```

</details>

**Preuves de référence** (pages du PDF) :

- tte-09#1 : p440 : « …ital ou (ii) d’exercice de la totalité des options de souscription d’actions. 7.1.4 Évolutions du capital social entre 2023 et 2025 (a) Seule la création des 7 760 062 actions souscrites par les salariés dans le cadre de l’augmentation de capital était assortie d’une prime d’émission. La création des 242 093 actions au titre… »

### Correctness

- [ ] oui [ ] non — [tte-09#1] (requis) 7 760 062 actions souscrites par les salariés — valeur : 7760062 actions — période : augmentation de capital 2025 → **incorrect**, contexte : oui — La réponse indique 10 572 824 actions alors que le fait de référence et les extraits (S1) indiquent 7 760 062 actions pour l'augmentation de capital 2025.
- [ ] oui [ ] non — affirmation supplémentaire « Lors de l'augmentation de capital réservée aux salariés réalisée en juin 2025, 10 572 824 actions ont été souscrites par les salariés. » → **incorrect**
- [ ] oui [ ] non — affirmation supplémentaire « Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « La précédente augmentation de capital réservée aux salariés a été réalisée en juin 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette augmentation de capital a donné lieu à la souscription de 10 572 824 actions. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « La précédente augmentation de capital réservée aux salariés a été réalisée en juin 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital qui a donné lieu à la souscription de 10 572 824 actions. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile

## 18. u-saf-16 (fait faux ou affirmation fausse, Safran)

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

- [ ] oui [ ] non — [u-saf-16#1] (requis) Casablanca : superficie — valeur : 25000 m² — périmètre : Casablanca → **correct**, contexte : oui — La réponse indique correctement 25 000 m2 pour Casablanca.
- [ ] oui [ ] non — [u-saf-16#2] (requis) Casablanca : capacité — valeur : 150 moteurs/an — périmètre : Casablanca → **correct**, contexte : oui — La réponse indique correctement 150 moteurs par an pour Casablanca.
- [ ] oui [ ] non — [u-saf-16#3] (requis) Casablanca : mise en service prévue — valeur : 2027 année — période : 2027 ; périmètre : Casablanca → **correct**, contexte : oui — La réponse indique correctement 2027 comme année opérationnelle pour Casablanca.
- [ ] oui [ ] non — [u-saf-16#4] (requis) Hyderabad : superficie — valeur : 45000 m² — périmètre : Hyderabad → **correct**, contexte : oui — La réponse indique correctement 45 000 m2 pour Hyderabad.
- [ ] oui [ ] non — [u-saf-16#5] (requis) Hyderabad : capacité à terme — valeur : 300 moteurs LEAP/an — périmètre : Hyderabad → **correct**, contexte : oui — La réponse indique correctement 300 moteurs par an pour Hyderabad.
- [ ] oui [ ] non — [u-saf-16#6] (requis) Hyderabad est déjà inauguré (2025) — périmètre : Hyderabad → **incorrect**, contexte : oui — L'assistant affirme que le calendrier opérationnel n'est pas précisé pour Hyderabad alors que les extraits indiquent qu'il a été inauguré en 2025.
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

## 19. u-lvmh-01 (abstention sur question avec réponse, LVMH)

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

- [ ] oui [ ] non — [u-lvmh-01#1] (requis) Ventes — valeur : 80807 M€ — période : 2025 → **absent**, contexte : non — Le chiffre d'affaires consolidé de LVMH pour 2025 n'est pas présent dans les extraits fournis.
- [ ] oui [ ] non — [u-lvmh-01#2] (optionnel) Ventes — valeur : 84683 M€ — période : 2024 → **absent**, contexte : non — Le chiffre d'affaires consolidé de LVMH pour 2024 n'est pas présent dans les extraits fournis.
- [ ] oui [ ] non — [u-lvmh-01#3] (requis) Variation publiée — valeur : -5 % — période : 2025 vs 2024 → **absent**, contexte : non — La variation publiée du chiffre d'affaires n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-lvmh-01#4] (requis) Variation organique — valeur : -1 % — période : 2025 vs 2024 → **absent**, contexte : non — La variation organique du chiffre d'affaires n'est pas présente dans les extraits fournis.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 20. u-saf-03 (abstention sur question avec réponse, Safran)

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

- [ ] oui [ ] non — [u-saf-03#1] (requis) Dépenses totales de R&D (y compris celles vendues aux clients) de 2 080 M€ — valeur : 2080 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni la réponse.
- [ ] oui [ ] non — [u-saf-03#2] (optionnel) Contre 1 980 M€ en 2024 — valeur : 1980 M€ — période : 2024 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni la réponse.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 21. u-sch-20 (abstention sur question avec réponse, Schneider Electric)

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

- [ ] oui [ ] non — [u-sch-20#1] (requis) Résultat d'exploitation, comptes sociaux de Schneider Electric SE — valeur : 421 M€ — période : 2025 ; périmètre : comptes sociaux → **correct**, contexte : oui — L'assistant confirme le résultat d'exploitation de 421 millions d'euros pour les comptes sociaux.
- [ ] oui [ ] non — [u-sch-20#2] (requis) Résultat d'exploitation, comptes consolidés — valeur : 6699 M€ — période : 2025 ; périmètre : comptes consolidés → **absent**, contexte : non — L'assistant indique explicitement ne pas avoir trouvé le chiffre pour les comptes consolidés.
- [ ] oui [ ] non — [u-sch-20#3] (requis) Résultat financier, comptes sociaux — valeur : 2472 M€ — période : 2025 ; périmètre : comptes sociaux → **absent**, contexte : non — L'assistant ne mentionne pas le résultat financier des comptes sociaux.
- [ ] oui [ ] non — [u-sch-20#4] (optionnel) Dividendes reçus des filiales, comptes sociaux — valeur : 2502 M€ — période : 2025 ; périmètre : comptes sociaux → non jugé (compté absent)
- [ ] oui [ ] non — [u-sch-20#5] (requis) Résultat financier, comptes consolidés — valeur : -519 M€ — période : 2025 ; périmètre : comptes consolidés → **absent**, contexte : non — L'assistant ne mentionne pas le résultat financier des comptes consolidés.
- [ ] oui [ ] non — [u-sch-20#6] (optionnel) Périmètres différents : société mère holding contre groupe → **absent**, contexte : non — L'assistant n'aborde pas la différence de périmètre entre la holding et le groupe.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 22. u-tte-06 (abstention sur question avec réponse, TotalEnergies)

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

- [ ] oui [ ] non — [u-tte-06#1] (requis) Chiffre d'affaires de 237 128 M$ en 2023 — valeur : 237128 M$ — période : 2023 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information et n'a pas fourni le chiffre d'affaires consolidé.
- [ ] oui [ ] non — [u-tte-06#2] (requis) 214 550 M$ en 2024 — valeur : 214550 M$ — période : 2024 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information et n'a pas fourni le chiffre d'affaires consolidé.
- [ ] oui [ ] non — [u-tte-06#3] (requis) 201 196 M$ en 2025 : baisse continue — valeur : 201196 M$ — période : 2025 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information et n'a pas fourni le chiffre d'affaires consolidé.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 23. u-bnp-20 (abstention sur question sans réponse, BNP Paribas)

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

## 24. lvmh-17 (abstention sur question sans réponse, LVMH)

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

## 25. u-bnp-04 (clarification justifiée, BNP Paribas)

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

- [ ] oui [ ] non — [u-bnp-04#1] (requis) Le Directeur Général, en qualité de Dirigeant effectif → **absent**, contexte : oui — L'assistant n'a pas répondu à la question, il a demandé une précision sur l'entreprise.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 26. u-lvmh-16 (clarification justifiée, LVMH)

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
- [ ] oui [ ] non — [u-lvmh-16#5] (requis) Effet favorable de la variation du besoin en fonds de roulement → **absent**, contexte : non — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#6] (requis) Baisse des investissements d'exploitation → **absent**, contexte : non — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-16#7] (optionnel) Moindre impôt payé → **absent**, contexte : non — L'assistant n'a pas répondu à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 27. u-saf-15 (clarification justifiée, Safran)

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

- [ ] oui [ ] non — [u-saf-15#1] (requis) Analyse de double matérialité : dépendances et impacts jugés « modérés » → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- [ ] oui [ ] non — [u-saf-15#2] (requis) Consultation des parties prenantes internes et externes, et analyses spécifiques → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.
- [ ] oui [ ] non — [u-saf-15#3] (optionnel) Le sujet reste suivi par le Groupe → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé une précision sur l'entreprise.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 28. bnp-06 (clarification non justifiée, BNP Paribas)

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

- [ ] oui [ ] non — [bnp-06#1] (requis) Coefficient d'exploitation de 61,2 % — valeur : 61,2 % — période : 2025 → **absent**, contexte : non — L'assistant n'a pas fourni la valeur du coefficient d'exploitation du groupe BNP Paribas, se contentant de demander des précisions sur les pôles.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 29. u-lvmh-15 (clarification non justifiée, LVMH)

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

