# Relecture humaine de 30 jugements

Tirage stratifié, graine 0 (`eval/rag_eval.py`, `select_review`). Juge `gemini-3.1-flash-lite`, prompt v3.
Chaque verdict du juge a deux cases : **oui** (d'accord) ou **non** (pas d'accord). Cocher une seule case avec `x`. Les verdicts sont rangés par métrique (Correctness, Faithfulness, Citations) : l'accord est calculé séparément pour chacune avec `python -m eval.rag_eval --run full --all --phases agreement`. Sous 85 % d'accord, la métrique reste indicative.
Rappel : Faithfulness et Citations se jugent **uniquement** avec les chunks transmis au générateur ; la Correctness se juge avec les faits et les preuves de référence.

## 1. bnp-05 (réponse correcte, BNP Paribas)

**Question** : Quel est le résultat brut d'exploitation du groupe BNP Paribas en 2025 ?

**Statut** `answer`. **Réponse** : Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros.

1. Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros. [sources : S1, S2, S3]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 154, 155** (`BNP_Paribas-2025-00639`)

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

**[S2] BNP Paribas | pages 154** (`BNP_Paribas-2025-00638`)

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

**[S3] BNP Paribas | pages 8** (`BNP_Paribas-2025-00013`)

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

**[S4] BNP Paribas | pages 156, 157** (`BNP_Paribas-2025-00644`)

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

**[S6] BNP Paribas | pages 156** (`BNP_Paribas-2025-00642`)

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

**[S7] BNP Paribas | pages 106** (`BNP_Paribas-2025-00432`)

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

**[S8] BNP Paribas | pages 190, 191** (`BNP_Paribas-2025-00779`)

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

**[S10] BNP Paribas | pages 157** (`BNP_Paribas-2025-00645`)

```text
Résultats par pôle/métier
GLOBAL MARKETS
SECURITIES SERVICES
Fonds propres alloués (Md€, sur la période cumulée)
1,7
1,5
+ 8,8 %
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
155
|En millions d’euros|2025|2024|2025/2024|
|---|---|---|---|
|Produit net bancaire|9 568|8 770|+ 9,1 %|
|_incl. FICC_|_5_ _522_|_5_ _100_|_+_ _8,3_ _%_|
|_incl. EPS_|_4_ _046_|_3_ _671_|_+_ _10,2_ _%_|
|Frais de gestion|(5 952)|(5 649)|+ 5,4 %|
|Résultat brut d’exploitation|3 616|3 122|+ 15,8 %|
|Coût du risque & autres|(223)|(28)|n.s.|
|Résultat d’exploitation|3 393|3 093|+ 9,7 %|
|QP du résultat net des sociétés mises en équivalence|5|2|n.s.|
|Autres éléments hors exploitation|2|(1)|n.s.|
|Résultat avant impôt|3 399|3 095|+ 9,8 %|
|Coefficient d’exploitation|62,2 %|64,4 %|- 2,2 pt|
|Fonds propres alloués _(Md€, sur la période cumulée)_|16,3|16,0|+ 1,9 %|
```

</details>

**Preuves de référence** (pages du PDF) :

- bnp-05#1 : p154 : « …dans les métiers spécialisés). Ils sont en hausse de 16,5 % pour IPS (+ 1,1 %/2024 hors AXA IM). Le résultat brut d’exploitation du Groupe s’établit ainsi à 19 849 millions d’euros en 2025, en hausse de 6,5 % par rapport à 2024 (18 638 millions d’euros). Le PNB de CPBS est en hausse de 2,6 % à 26 717 millions d’euros. L… » ; p171 : « …0 193 millions d’euros en 2024 à 31 374 millions d’euros en 2025. RÉSULTAT BRUT D’EXPLOITATION Le résultat brut d’exploitation du Groupe augmente de + 6,5 % à 19 849 millions d’euros en 2025 (contre 18 638 millions d’euros en 2024), principalement en raison de la hausse du produit net bancaire (+ 4,9 %). COÛT DU RISQUE ET… »

### Correctness

- [ ] oui [ ] non — [bnp-05#1] (requis) Résultat brut d'exploitation de 19 849 millions d'euros — valeur : 19849 M€ — période : 2025 → **correct**, contexte : oui — Le résultat brut d'exploitation du groupe BNP Paribas en 2025 est bien de 19 849 millions d'euros, comme indiqué dans les tableaux de résultats consolidés.

### Faithfulness

- [ ] oui [ ] non — « Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → **inutile**
- [ ] oui [ ] non — affirmation 1, citation [S3] → **inutile**

## 2. lvmh-09 (réponse correcte, LVMH)

**Question** : Combien de collaborateurs le LVMH Heart Fund a-t-il accompagnés depuis 2021 ?

**Statut** `answer`. **Réponse** : Depuis son lancement en 2021, le LVMH Heart Fund a accompagné près de 15 000 collaborateurs ou personnes.

1. Depuis son lancement en 2021, le LVMH Heart Fund a accompagné près de 15 000 collaborateurs [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 253** (`LVMH-2025-01040`)

```text
représentatives du personnel, avec un budget de plus de 78,4 millions d’euros alloué en 2025.
Équilibre de vie,
bien‑être au travail
et LVMH Heart Fund
(RDD – Social, §1.4.5)
LVMH met en œuvre des dispositifs visant à préserver l’équilibre entre vie professionnelle et vie personnelle et à prévenir
les risques psychosociaux. Le Groupe porte une attention particulière au droit à la déconnexion, décliné au sein des
Maisons par des chartes spécifiques, et favorise, lorsque l’activité le permet, des formes d’organisation du travail plus
flexibles. En complément, le Groupe a mis en place le « LVMH Heart Fund », un dispositif mondial, gratuit, anonyme
et confidentiel, accessible à l’ensemble des collaborateurs, proposant un accompagnement social et psychologique
ainsi qu’une aide financière ponctuelle en cas de situation personnelle grave ou urgente. Depuis son lancement
en 2021, le « LVMH Heart Fund » a accompagné près de 15 000 collaborateurs à travers un soutien psychologique, social
et/ou financier.
LVMH Global Pulse Survey
(RDD – Social, §1.1.5)
LVMH déploie un programme régulier d’écoute des collaborateurs visant à identifier les facteurs de risques sociaux
liés notamment à l’engagement, au bien-être, à l’environnement de travail et au développement professionnel.
La dernière campagne, menée en 2024, a mobilisé plus de 145 000 collaborateurs. Les résultats ont fait l’objet d’analyses
et de restitutions à l’échelle du Groupe et des Maisons, et ont conduit à la mise en œuvre de plans d’action adaptés.
Ces actions incluent notamment le lancement du programme Groupe « Career Compass », destiné à structurer
```

**[S2] LVMH | pages 153** (`LVMH-2025-00638`)

```text
chaque Maison. Le Groupe favorise, quand l’activité le permet,
la flexibilité de l’organisation du travail pour les collaborateurs.
Depuis son lancement, le « LVMH Heart Fund » a pu accompagner
près de 15 000 personnes, venant des cinq continents, via le
soutien psychologique, social et/ou financier.
Le LVMH Heart Fund
Indicateurs relatifs à l’équilibre entre
vie professionnelle et vie privée
Au niveau mondial, 16 % des salariés bénéficient d’horaires
variables ou aménagés et 49 % travaillent en équipe ou en horaires
alternants.
Pour faire face aux aléas de la vie auxquels peuvent être confrontés
les collaborateurs du Groupe, LVMH a mis en place le « LVMH
Heart Fund ». Lancé le 8 juin 2021, il manifeste la solidarité et
l’engagement dont veut faire preuve LVMH auprès de l’ensemble
de ses collaborateurs et ce de manière inclusive, en s’adressant à
151
Document d’enregistrement universel 2025
|Taux de couverture Couverture des<br>négociations collectives<br>Salariés – Salariés –<br>EEE (a) non EEE (b)<br>France États-Unis<br>0 – 19 % X<br>20 – 39 %<br>40 – 59 %<br>60 – 79 %<br>80 – 100 % X|Col2|Dialogue social|Col4|Col5|Col6|
|---|---|---|---|---|---|
```

**[S3] LVMH | pages 45** (`LVMH-2025-00142`)

```text
Évolutions sociétales
Création de valeur
• Politique Diversité
et Inclusion
• Charte
Santé/Sécurité
• Politique Éthique
& Compliance
Valeur pour les collaborateurs
• 13,9 milliards d’euros versés : salaires, primes, régimes spéciaux
• LVMH Heart Fund : près de 15 000 demandes reçues depuis 2021
pour le soutien social, psychologique et/ou ﬁnancier
• LVMH Shares : premier plan d’actionnariat salarié du Groupe
lancé en 2024
Valeur ﬁnancière
• 4,6 milliards d’euros d’investissements d’exploitation
• 7,1 milliards d’euros de dividendes versés
• 10 % de gearing (dete/fonds propres)
Formation et transmission des savoir-faire
Approvisionnement
• Certiﬁcation des ﬁlières d’approvisionnement
selon les standards les plus robustes « chain of custody »
• Code de conduite fournisseurs et partenaires
commerciaux et audits
• 25 % des achats réalisés en France ;
58 % en Europe (chiﬀres 2024)
• Recours au secteur protégé
• Accompagnement des fournisseurs
dans leur transition environnementale
• Approche One Welfare des économies locales
• Développement des pratiques d’agriculture régénératrice
• Charte relative à l’approvisionnement responsable
des matières premières animales
• + de 10 300 personnes ont visité le salon de l’artisanat,
de la création et de l’expérience client You and ME
• 8 743 collégiens sensibilisés aux Métiers d’Excellence LVMH
• + de 470 000 membres actifs sur la plateforme INSIDE LVMH,
+ de 193 000 personnes certiﬁées depuis 2021
Valeur sociétale
AUX PRODUITS
D’EXCEPTION
DE SES MAISONS
```

**[S4] LVMH | pages 153** (`LVMH-2025-00637`)

```text
confidentielle. Les deux services sont accessibles également en se
connectant sur le site internet géré par le partenaire externe WPO,
ou en téléchargeant l’application mobile gratuite iConnectYou.
Par son Code de conduite, LVMH souhaite assurer le bien‑être
au travail de ses collaborateurs. LVMH crée les conditions
permettant à l’ensemble de ses collaborateurs de s’épanouir dans
le cadre de leurs fonctions et de développer tout leur potentiel.
LVMH encourage les managers à favoriser le développement
de modes de travail collaboratifs et agiles, et à mobiliser les
capacités d’initiative, les compétences et les responsabilités
professionnelles des membres de leur équipe. Les managers sont
incités à porter une attention à l’instauration d’un environnement
de confiance, de dialogue constructif et de reconnaissance des
contributions de chacun. Le Groupe est attentif aux remontées
venant de ses collaborateurs et de ses partenaires sociaux.
Le « LVMH Heart Fund » a été le sujet de plusieurs newsletters
envoyées à l’ensemble des collaborateurs du Groupe et de
communications régulières par les équipes des Ressources
Humaines dans chacune des Maisons.
LVMH veille au respect de l’équilibre entre vie professionnelle et
vie personnelle de ses collaborateurs, conscient qu’il s’agit d’un
levier essentiel du bien‑être et de la qualité de vie au travail de
chacun d’entre eux. Le Groupe porte une attention particulière
au droit à la déconnexion par des chartes spécifiques adaptées à
chaque Maison. Le Groupe favorise, quand l’activité le permet,
la flexibilité de l’organisation du travail pour les collaborateurs.
Depuis son lancement, le « LVMH Heart Fund » a pu accompagner
près de 15 000 personnes, venant des cinq continents, via le
```

**[S5] LVMH | pages 179** (`LVMH-2025-00751`)

```text
territoires éloignés de l’enseignement supérieur sélectif, qui
permet le financement de bourses d’études. LVMH encourage
également ses managers à parrainer des jeunes de cette filière.
En 2021, LVMH a reconduit son engagement pour cinq ans.
Au total, en 2025, sept étudiants étaient accompagnés par des
managers du Groupe.
LVMH s’est associé au Spelman College, un établissement composé
historiquement d’étudiants africains américains (Historically
Black Colleges & Universities), dans le cadre d’un programme
de conservation artistique au sein duquel le Groupe contribue
à élaborer un cursus éducatif axé sur les arts. LVMH soutient et
organise depuis plusieurs années des programmes artistiques
à l’échelle mondiale ; collaborer avec le département d’arts de
Spelman pour concevoir des programmes éducatifs destinés aux
étudiantes en arts s’inscrit parfaitement dans l’engagement de
longue date de LVMH envers les arts.
Grâce à ces actions concrètes, LVMH démontre son engagement à
promouvoir l’inclusion et la collaboration, faisant ainsi progresser
la reconnaissance et la représentation des talents divers au sein
de l’industrie de la mode.
En 2025, LVMH a poursuivi son partenariat avec Clichy‑sous-
Bois et Montfermeil, villes situées dans le département de la
Seine-Saint-Denis en France, aux populations jeunes et diverses.
Porté par une ambition commune d’excellence, ce programme
contribue à faciliter l’insertion de jeunes issus de quartiers
défavorisés. Il déploie une palette d’actions : près de 200 places
en stage de découverte de l’entreprise offertes aux collégiens et
lycéens, visites des Maisons du Groupe, soutien à la recherche
```

**[S6] LVMH | pages 157, 158** (`LVMH-2025-00660`)

```text
en développant l’attractivité de leur CV et en nourrissant leur
préparation aux entretiens d’embauche.
L’Organisme de Formation créé en juillet 2024 a pour ambition
d’accompagner le développement des compétences tout au long
de la carrière. Tous les talents du Groupe exerçant ou souhaitant
exercer un Métier d’Excellence peuvent en bénéficier. L’Académie
répond ainsi aux demandes des Maisons. Elle s’est fixée comme
objectif de mettre à disposition une formation pour chaque
catégorie métiers d’excellence en 2025 (création, artisanat et
expérience client). L’objectif a été atteint : 107 collaborateurs
ont été formés, 185 heures de formation ont été dispensées au
bénéfice de 9 Maisons. Deux nouvelles formations sont déjà
prévues pour un lancement en 2026.
En 2025, l’expérience apprenante du Certificat a été enrichie dans
le cadre de la refonte du site, et a permis à l’initiative d’atteindre
des nouveaux records : en 2025, plus de 75 000 personnes ont
été certifiées et la promotion d’octobre 2025 a enregistré plus de
150 000 inscrits.
Depuis son lancement en mai 2021, plus de 193 000 personnes
ont obtenu leur certificat INSIDE LVMH.
155
Document d’enregistrement universel 2025
Rapport de durabilité
Social
Accélérer l’intégration, le développement
et la rétention des jeunes générations
LVMH Academy – Accompagner le développement
des compétences et la formation des collaborateurs
LVMH déploie une offre toujours plus riche pour connecter
cette communauté de jeunes talents stratégiques à l’ambition
du Groupe.
En 2025, LVMH a créé la LVMH Academy, une bannière unique
qui fédère l’ensemble des initiatives d’apprentissage du Groupe
– la LVMH Academy à Londres, les antennes régionales de la
```

**[S7] LVMH | pages 164** (`LVMH-2025-00692`)

```text
de violences domestiques ou sexuelles, tout en poursuivant son
engagement avec le LVMH Heart Fund depuis 2021. Plusieurs
Maisons, comme Celine et Parfums Christian Dior, sont certifiées
Safe Place et déploient des actions concrètes telles que des
équipes de soutien et des dispositifs de signalement, permettant
de renforcer une culture fondée sur le respect, la sécurité et
l’inclusion au sein du Groupe.
La plateforme EllesVMH.com, accessible à tous les collaborateurs,
joue un rôle essentiel dans l’autonomisation des femmes au sein
du Groupe. Conçue pour soutenir le développement de carrière,
elle propose des ressources de formation telles que :
• la Shero Academy, qui propose des modules sur des compétences
clés comme le personal branding, l’esprit entrepreneurial,
la négociation, et la progression de carrière.
En matière d’équité, un pilotage rigoureux des salaires à l’échelle
mondiale permet d’assurer que les talents féminins et masculins
sont rémunérés de manière égale à niveaux de responsabilité
équivalents. Ce pilotage est renforcé par une enquête annuelle
sur les éventuels écarts salariaux entre les hommes et les femmes.
Calculé sur la base des données salariales 2025, pour les CDI de
la catégorie des cadres, la plus exposée au risque de traitement
différencié, l’écart ajusté entre les hommes et les femmes est de
2,9 % soit en‑dessous du seuil de significativité statistique. Au
niveau des Maisons, LVMH poursuit l’accompagnement pour
la certification EDGE (Équité, Diversité et Égalité des Genres),
qui évalue les efforts d’une organisation selon quatre piliers
clés : représentation, équité salariale, efficacité des politiques et
```

**[S8] LVMH | pages 253** (`LVMH-2025-01041`)

```text
La dernière campagne, menée en 2024, a mobilisé plus de 145 000 collaborateurs. Les résultats ont fait l’objet d’analyses
et de restitutions à l’échelle du Groupe et des Maisons, et ont conduit à la mise en œuvre de plans d’action adaptés.
Ces actions incluent notamment le lancement du programme Groupe « Career Compass », destiné à structurer
l’accompagnement des parcours professionnels et le rôle des managers, ainsi que l’organisation d’ateliers collaboratifs
au sein des Maisons afin de coconstruire des actions d’amélioration en réponse aux enjeux identifiés.
Charte sur les relations
de travail avec
les mannequins
(RDD – Social, §1.4.3)
En 2017, LVMH a établi, en collaboration avec le groupe Kering et des professionnels du secteur, une Charte sur les
relations de travail avec les mannequins visant à définir des standards communs en matière de respect de la dignité, de la
santé et du bien‑être. Cette Charte est applicable à l’ensemble des Maisons du Groupe. En 2025, un travail d’actualisation
a été engagé afin d’en assurer la cohérence et l’adéquation avec les évolutions du secteur.
Gestion des
données personnelles
(RDD – Social, §4.6)
Le Groupe accorde une grande importance au respect de la vie privée de ses clients, et notamment à la protection de
leurs données personnelles. À ce titre, le Groupe a déployé six grands principes, édictés dans le Code de conduite LVMH
et précisés dans une Charte Vie Privée LVMH à paraître. Chaque Maison décline ces principes au travers de sa propre
politique, avec l’appui d’un réseau de Délégués à la protection des données ou de Privacy Leaders. En 2025, le Groupe
```

**[S9] LVMH | pages 153** (`LVMH-2025-00636`)

```text
attentives au respect des dispositions légales applicables et à la
possibilité pour les collaborateurs de s’exprimer directement
notamment via des surveys internes et/ou par l’intermédiaire de
leurs représentants du personnel.
1.4.5
Équilibre de vie, bien‑être au travail
et LVMH Heart Fund
Pour contribuer à la santé physique et mentale des collaborateurs,
ce programme Groupe comprend deux types de services gratuits,
anonymes et confidentiels. Le premier est un accompagnement
social et psychologique ouvert à tous les collaborateurs, sans
critère d’éligibilité, afin de les aider à faire face à tous types
de difficultés du quotidien. Le second est une aide financière,
conditionnée à une grille d’éligibilité, rapide et ponctuelle pour
apporter un soutien aux collaborateurs confrontés à une situation
personnelle urgente, inattendue, sérieuse et grave.
Politique relative à l’équilibre de vie et au bien‑être au travail
Depuis son lancement, le « LVMH Heart Fund » a été parti­
culièrement actif, notamment lors des catastrophes naturelles
survenues ces dernières années. Il a alors mobilisé des aides
financières et un soutien social et psychologique, individuel et
collectif.
Chaque collaborateur dans le monde peut solliciter le « LVMH
Heart Fund » : en composant le numéro de téléphone par pays
en langue locale. Cette ligne d’écoute est accessible 24 heures sur
24 et 7 jours sur 7 par tous gratuitement, de manière anonyme et
confidentielle. Les deux services sont accessibles également en se
connectant sur le site internet géré par le partenaire externe WPO,
ou en téléchargeant l’application mobile gratuite iConnectYou.
Par son Code de conduite, LVMH souhaite assurer le bien‑être
au travail de ses collaborateurs. LVMH crée les conditions
```

**[S10] LVMH | pages 45** (`LVMH-2025-00143`)

```text
• 8 743 collégiens sensibilisés aux Métiers d’Excellence LVMH
• + de 470 000 membres actifs sur la plateforme INSIDE LVMH,
+ de 193 000 personnes certiﬁées depuis 2021
Valeur sociétale
AUX PRODUITS
D’EXCEPTION
DE SES MAISONS
• 67 937 recrutements dont 34 327 CDI
• 6 campus LIVE - L’Institut des Vocations pour l’Emploi
• 5,5 milliards d’euros d’impôts sur les sociétés
(1er contributeur ﬁscal français)
• Plus de 1 000 associations et fondations agissant
pour l’intérêt général
• + de 50 millions d’euros de dons ﬁnanciers
• + de 2,5 millions de personnes aidées à travers les partenariats
de LVMH et de ses Maisons
Valeur nature
Production
• Transmission et maintien des métiers
et savoir-faire d’excellence
• Certiﬁcation du management
environnemental des sites
• Plan LVMH de sobriété énergétique
• Contrôle strict de l’utilisation des substances
chimiques dangereuses lors des process
de transformation (Mode et Maroquinerie)
• Création et/ou maintien d’emplois
dans les territoires
• Réduction de 37 % des émissions liées aux scopes 1 et 2
(market-based) baseline 2023
• Réduction de 4,3 % des émissions de GES du scope 3
liées aux pratiques agricoles (baseline 2023)
• Réduction de 15,8 % des émissions de GES du scope 3
liées aux processus industriels (baseline 2023)
• 75 % de la consommation énergétique provient
des énergies renouvelables
• 4,3 millions d’hectares d’habitat de faune et de ﬂore
préservés ou réhabilités
Transport et logistique
• Optimisation des chaînes logistiques globales
et par zones géographiques
```

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-09#1 : p253 : « …qu’une aide financière ponctuelle en cas de situation personnelle grave ou urgente. Depuis son lancement en 2021, le « LVMH Heart Fund » a accompagné près de 15 000 collaborateurs à travers un soutien psychologique, social et/ou financier. LVMH Global Pulse Survey (RDD – Social, §1.1.5) LVMH déploie un programme régulier… »

### Correctness

- [ ] oui [ ] non — [lvmh-09#1] (requis) Près de 15 000 collaborateurs accompagnés par le LVMH Heart Fund — valeur : 15000 collaborateurs — période : depuis 2021 → **correct**, contexte : oui — La réponse indique correctement le nombre de collaborateurs accompagnés (près de 15 000) et la période depuis 2021.

### Faithfulness

- [ ] oui [ ] non — « Depuis son lancement en 2021, le LVMH Heart Fund a accompagné près de 15 000 collaborateurs. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Depuis son lancement en 2021, le LVMH Heart Fund a accompagné près de 15 000 collaborateurs » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 3. saf-13 (réponse correcte, Safran)

**Question** : Pour quel montant Safran a-t-il acheté Preligens ?

**Statut** `answer`. **Réponse** : En 2024, le décaissement net pour l'achat de Preligens était de 229 millions d'euros.

1. En 2024, le décaissement net de (344) millions d'euros correspondait essentiellement à l'achat des sociétés Preligens pour 229 millions d'euros et ADOS pour 90 millions d'euros. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 212** (`Safran-2025-00744`)

```text
d’actionnement électromécanique au groupe Woodward pour
un prix de 46 millions de dollars US.
2.2.3 Comptabilisation des opérations finalisées
au cours des exercices précédents
Acquisition de Preligens, l’un des leaders
de l’intelligence artificielle pour le secteur
de la défense
Cette transaction inclut la propriété intellectuelle, les actifs
opérationnels, les salariés et les accords à long terme avec les
clients concernant le système d’actionneur de compensation du
stabilisateur horizontal (HSTA) (1). Ce dernier assure la stabilisation
de l’avion et le maintien de son assiette, favorisant un vol sûr et
efficace.
Le Groupe avait finalisé le 2  septembre 2024, l’acquisition de
Preligens, renommée Safran.AI.
La cession comprend également d'autres produits électromécaniques
et des unités de commandes électroniques avec un portefeuille
d'applications pour l’aviation commerciale et d'affaires.
Au 30  juin 2025, l’allocation définitive du prix d’acquisition de la
société a été réalisée et conduit à constater un écart d’acquisition
de 120 millions d’euros.
L’allocation définitive du prix d’acquisition est la suivante :
(1)
Notamment utilisé à bord des Airbus A350.
210
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S2] Safran | pages 256** (`Safran-2025-00930`)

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

**[S3] Safran | pages 212** (`Safran-2025-00743`)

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

**[S4] Safran | pages 236** (`Safran-2025-00845`)

```text
En février 2019, la société Safran a conclu un contrat de liquidité
avec la société Oddo BHF SCA pour une durée de 12  mois,
renouvelable annuellement par tacite reconduction.
Au cours de l’année 2025, au titre de ce contrat de liquidité, la
société Safran a :
Le 13  janvier 2026, Safran a conclu une convention avec un
prestataire de services d’investissement pour une tranche de
rachat d’actions pour annulation. Suivant les termes de cette
convention, Safran achètera ses propres actions pour un
montant maximum de 500  millions d’euros à compter du
14 janvier 2026 et jusqu’au 14 avril 2026 au plus tard.
◼acheté 3 304 672 actions pour 880 millions d’euros ;
◼vendu 3 304 454 actions pour 881 millions d’euros.
Cette opération sera réalisée conformément à l’autorisation
relative au rachat d’actions donnée le 22 mai 2025 par l’assemblée
générale des actionnaires.
Au 31 décembre 2025, 97 672 actions sont autodétenues dans le
cadre de ce contrat de liquidité.
Cette opération s’inscrit dans le contexte du plan de rachat
d’actions pour annulation de 5  milliards d’euros, à mettre en
œuvre entre 2025 et 2028.
Programme de rachat d’actions
◼Convention avec un prestataire de services d’investissement
pour le rachat de ses propres actions du 9 janvier 2025
●Prix de revient total hors taxes : 350 millions d’euros.
Taxe sur les réductions de capital consécutives
aux rachats d’actions propres prévue par la Loi
de finances pour 2025 publiée le 14 février 2025
●Période d’exécution : du 10 janvier au 3 avril 2025.
●Objectifs de la tranche : annulation d’actions.
```

**[S5] Safran | pages 321, 322** (`Safran-2025-01163`)

```text
l’éloignement de ses implantations et participations dans une
trentaine de pays en 2025.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
319
4
FACTEURS DE RISQUES
Facteurs de risques
4.3.1.4
Risques liés aux fournisseurs et sous-traitants
Impact
Probabilité
Importance : critique
(stable vs. 2024)
IDENTIFICATION ET CARACTÉRISATION DU RISQUE
TRAITEMENT DU RISQUE
Safran a acheté, en 2025, pour 17,6 milliards d’euros de biens et
services (production et hors production), soit environ 56  % de
son chiffre d’affaires. Nombreux sont les difficultés et les risques
liés aux défaillances financières ou capacitaires les hausses
aléatoires des coûts matières auxquels sont exposés les
fournisseurs et sous-traitants du Groupe et qui pourraient impacter
Safran. Les tensions géopolitiques actuelles peuvent accentuer
encore ces difficultés en affectant le coût et la disponibilité de
produits ou de matières ainsi que les flux logistiques et le transport
nécessaires à leur usage. Il pourrait en résulter pour Safran des
tensions sur la continuité d’approvisionnement de certaines
matières premières et composants électroniques (cf. §  4.3.2.1),
principalement en provenance d’Asie.
Enfin, dans ce contexte de tensions, Safran reste exposé au
risque de fraudes de ses fournisseurs et sous-traitants, en
particulier à la qualité des matières et produits achetés.
Ces difficultés pourraient avoir une incidence sur l’ensemble des
activités de Safran, voire celles de ses clients, entraînant ainsi
des retards et des surcoûts pour le Groupe.
Diverses actions sont engagées pour faire face à ces risques.
```

**[S6] Safran | pages 279** (`Safran-2025-01019`)

```text
Safran est autorisé par l’assemblée générale à vendre et à
acheter ses propres actions dans le respect des dispositions
législatives et réglementaires en vigueur.
Objectifs de la tranche : annulation d’actions.
Nombre d’actions rachetées au titre de la tranche : 1 907 092 actions.
Une autorisation, valable 18  mois, donnée par l’assemblée
générale mixte du 22  mai 2025 et mettant ainsi fin à celle
consentie par l’assemblée générale du 23 mai 2024, fixe le cours
limite d’acquisition à 365 euros par action.
Convention avec un prestataire de services
d’investissement pour le rachat de ses propres
actions du 19 septembre 2025
Contrat de liquidité
Prix de revient total hors taxes : 499 millions d’euros.
Période d’exécution : du 22 septembre au 21 novembre 2025.
En février 2019, la société Safran a conclu un contrat de liquidité
avec la société Oddo BHF SCA pour une durée de 12  mois,
renouvelable annuellement par tacite reconduction.
Objectifs de la tranche : annulation d’actions.
Nombre d’actions rachetées au titre de la tranche : 1 682 671 actions.
Au cours de l’année 2025, au titre de ce contrat de liquidité, la
société Safran a :
◼acheté 3 304 672 actions pour 880 millions d’euros ;
Safran a donc racheté 5 057 961 actions au titre des programmes
réalisés sur l’année 2025.
◼vendu 3 304 454 actions pour 881 millions d’euros.
Au 31 décembre 2025, 97 672 actions sont autodétenues dans le
cadre de ce contrat de liquidité.
Le compte en espèces associé s’élève à 27 millions d’euros.
Taxe sur les réductions de capital consécutives
```

**[S7] Safran | pages 71** (`Safran-2025-00234`)

```text
malgré l’impact lié aux droits de douane.
La
croissance
du
chiffre
d'affaires
des
turbines
d'hélicoptères est principalement portée par l’après-vente et,
dans une moindre mesure, par une augmentation des
livraisons de turbines neuves. En outre, le chiffre d’affaires des
systèmes de propulsion de missiles a augmenté, tiré par une
accélération des livraisons.
Le résultat opérationnel courant intègre un effet de périmètre de
61 millions d’euros et un effet de change de (39) millions d’euros.
◼La division Équipements & Défense progresse de 11,4  %
(15,9 % comprenant les effets de périmètre et de change).
La marge opérationnelle s’élève à 16,6 % du chiffre d’affaires, en
hausse de 150 points de base par rapport à 2024 (15,1 % en 2024).
(1)
Acquisition des activités aéronautiques d’oxygène et d’azote d’Air Liquide en février 2024, de Preligens en septembre 2024, de Component Repair
Technologies Inc. (CRT) en janvier 2025 et des activités d’actionnement et de commandes de vol de Collins Aerospace en juillet 2025. Consolidation des
activités de Thalès Aeronautical Electrical Systems en Amérique du Nord à compter d'octobre 2024 et de Safran Data Systems India, Syrlinks et Thalès
Aeronautical Electrical Systems à Singapour à compter de janvier 2025.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
69
```

**[S8] Safran | pages 486** (`Safran-2025-01861`)

```text
2022 (dont 13 883 actions livrées à Olivier Andriès, cf. § 2.6.3.3.2).
◼le 19 septembre 2025, une convention avec un prestataire de
services d’investissement pour la mise en œuvre d’une
tranche de rachat d’actions pour annulation, pour un montant
maximum de 500 millions d’euros à compter du 22 septembre
2025 et jusqu’au 5 décembre 2025 au plus tard. Dans le cadre
de cette tranche, un total de 1 682 671 actions a été racheté.
Contrat de liquidité
Le 25  mai 2023, le Conseil d’administration a fait usage de
l’autorisation conférée par la 28e résolution de l’assemblée générale
du même jour et autorisé l’attribution gratuite de 10 actions Safran
(ou leur équivalent) au profit de tous les salariés du Groupe (y
compris hors de France), à l’exclusion du Directeur Général (cf.
§  7.3.7.1 du document d’enregistrement universel 2023). Cette
attribution n’était pas soumise à conditions de performance,
mais uniquement à une condition de présence (période
d’acquisition de deux ans). Un total de 703 190 actions ordinaires
a été définitivement livré aux bénéficiaires au titre de ce plan.
En février 2019, la Société a conclu un nouveau contrat de liquidité
avec la société Oddo BHF SCA pour une durée de  12  mois,
renouvelable annuellement par tacite reconduction.
Situation au 31 décembre 2025
Rachat d’actions en exécution du contrat de liquidité
Au 31  décembre 2025, Safran détenait directement 1  430  406
de ses propres actions, représentant 0,34 % de son capital.
Au cours de l’exercice 2025, il a été acquis, dans le cadre du
contrat de liquidité, un total de 3 304 672 actions Safran, dont :
```

**[S9] Safran | pages 235, 236** (`Safran-2025-00844`)

```text
|(en millions d'euros)|31.12.2024|31.12.2025|
|---|---|---|
|Dettes sur acquisition d'immobilisations corporelles et incorporelles|144|168|
|Dettes sur acquisition de titres|4|6|
|**AUTRES PASSIFS FINANCIERS COURANTS**|**148**|**174**|
3
ÉTATS FINANCIERS
Comptes consolidés du Groupe au 31 décembre 2025
◼Convention avec un prestataire de services d’investissement
Actions propres
pour le rachat de ses propres actions du 19 septembre 2025
●Prix de revient total hors taxes : 499 millions d’euros.
●Période d’exécution : du 22 septembre au 21 novembre 2025.
Safran est autorisé par l’assemblée générale à vendre et à
acheter ses propres actions dans le respect des dispositions
législatives et réglementaires en vigueur.
●Objectifs de la tranche : annulation d’actions.
●Nombre d’actions rachetées au titre de la tranche  :
1 682 671 actions.
Une autorisation, valable 18 mois, donnée par l’assemblée générale
mixte du 22  mai 2025 et mettant ainsi fin à celle consentie par
l’assemblée générale du 23 mai 2024, fixe le cours limite d’acquisition
à 365 euros par action.
Safran a donc racheté 5 057 961 actions au titre des programmes
réalisés sur l’année 2025.
Contrat de liquidité
En février 2019, la société Safran a conclu un contrat de liquidité
avec la société Oddo BHF SCA pour une durée de 12  mois,
renouvelable annuellement par tacite reconduction.
Au cours de l’année 2025, au titre de ce contrat de liquidité, la
société Safran a :
```

**[S10] Safran | pages 485** (`Safran-2025-01858`)

```text
|Col1|Col2|Nominal|Montant|Nombre|Prime d’émission|
|---|---|---|---|---|---|
|||**de l’action**|**du capital social**|**d’actions**|_(montant cumulé_|
|**Date**|**Opération**|_(en euros)_|_(en euros)_|**en circulation**|_en euros)_|
|1er décembre 2018|Fusion/absorption|0,20|89 434 167|447 170 835(1)|5 289 486 113,84|
||de Zodiac Aerospace|||||
|13 février 2018|Règlement-livraison d’actions<br>de préférence A remises en échange<br>dans le cadre de l’offre publique<br>d’échange subsidiaire de Safran|0,20|88 736 128,60|443 680 643(1)|5 289 486 113,84|
||sur les actions Zodiac Aerospace|||||
|11 mai 2005|Fusion/absorption de Snecma<br>par Sagem SA renommée Safran|0,20|83 405 917|417 029 585|3 051 330 263|
|17 mars 2005|Règlement-livraison des actions<br>Sagem remises en échange dans<br>le cadre de l’offre publique d’échange<br>de Sagem sur les actions Snecma|0,20|73 054 834|365 274 170|3 051 330 263|
```

</details>

**Preuves de référence** (pages du PDF) :

- saf-13#1 : p256 : « …d’acquisition des activités de CRT. En 2024, le décaissement net de (344) millions d’euros correspondait essentiellement à l’achat des sociétés Preligens pour 229 millions d’euros et ADOS pour 90 millions d’euros. 7.3 Flux de trésorerie provenant des activités de financement ◼rachat d’actions propres pour 1 345 millions… »

### Correctness

- [ ] oui [ ] non — [saf-13#1] (requis) Acquisition de Preligens pour 229 millions d'euros — valeur : 229 M€ — période : date d'acquisition → **correct**, contexte : oui — La réponse indique correctement le montant de 229 millions d'euros pour l'acquisition de Preligens.
- [ ] oui [ ] non — affirmation supplémentaire « En 2024, le décaissement net de (344) millions d'euros correspondait essentiellement à l'achat des sociétés Preligens pour 229 millions d'euros et ADOS pour 90 millions d'euros. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « En 2024, le décaissement net pour l'achat de Preligens était de 229 millions d'euros. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2024, le décaissement net de 344 millions d'euros correspondait essentiellement à l'achat des sociétés Preligens pour 229 millions d'euros et ADOS pour 90 millions d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2024, le décaissement net de (344) millions d'euros correspondait essentiellement à l'achat des sociétés Preligens pour 229 millions d'euros et ADOS pour 90 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

## 4. sch-02 (réponse correcte, Schneider Electric)

**Question** : De combien ont progressé les revenus récurrents annualisés (ARR) d'AVEVA au 31 décembre 2025 ?

**Statut** `answer`. **Réponse** : Réponse pour Schneider Electric (indice dans la question : « aveva »). Les offres de logiciels industriels agnostiques d'AVEVA enregistrent une bonne croissance des revenus récurrents annualisés (« ARR »), en hausse de +12 % au 31 décembre 2025.

1. Les offres de logiciels industriels agnostiques d'AVEVA enregistrent une bonne croissance des revenus récurrents annualisés (« ARR »), en hausse de +12 % au 31 décembre 2025. [sources : S1, S2, S3, S4, S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 20** (`Schneider_Electric-2025-00045`)

```text
récurrents annualisés (« ARR »), en hausse de +12 % au 31 décembre
2025, la transition en cours vers un modèle d’abonnement restant bien
engagée. La reprise progressive attendue de la demande sur le
marché des industries manufacturières (« discrete ») continue de se
matérialiser et se reﬂète dans la croissance des ventes au second
semestre, se traduisant par une croissance des ventes faible à un
chiffre (« low-single digit ») sur l’ensemble de l’exercice. Les ventes sur
le marché des industries de procédés continus (« process ») &
hybrides reculent légèrement, pénalisées par un environnement plus
incertain et par la volatilité des prix des matières premières conduisant
les clients à retarder leurs décisions d’investissement. L’Amérique du
Nord est en croissance organique de +0,3 %, la croissance des ventes
de logiciels industriels chez AVEVA et sur le marché des industries
manufacturières (« discrete ») étant compensée par le recul sur le
marché des industries de procédés continus (« process ») & hybrides.
L’Europe de l’Ouest réalise une croissance organique de +2,3 %, avec
l’Italie et l’Espagne en croissance moyenne à un chiffre (« mid-single
digit »), tandis que le Royaume-Uni et l’Allemagne sont quasi stables,
bénéficiant respectivement des logiciels et sur le marché des industries
manufacturières (« discrete »), tandis que le marché des industries de
procédés continus (« process ») & hybrides reste faible. La France
recule globalement en raison de la faiblesse du marché des industries
manufacturières (« discrete ») et des logiciels.
Résultats Financiers Résumés
```

**[S2] Schneider Electric | pages 553** (`Schneider_Electric-2025-02411`)

```text
récurrents annualisés (« ARR »), en hausse de +12% au 31 décembre 2025, la transition en cours vers un modèle d’abonnement restant
bien engagée. La reprise progressive attendue de la demande sur le marché des industries manufacturières (« discrete ») continue de se
matérialiser et se reﬂète dans la croissance des ventes au second semestre, se traduisant par une croissance des ventes faible à un chiffre
(« low-single digit ») sur l’ensemble de l’exercice. Les ventes sur le marché des industries de procédés continus (« process ») & hybrides
reculent légèrement, pénalisées par un environnement plus incertain et par la volatilité des prix des matières premières conduisant les
clients à retarder leurs décisions d’investissement. L’Amérique du Nord est en croissance organique de +0,3%, la croissance des ventes
de logiciels industriels chez AVEVA et sur le marché des industries manufacturières (« discrete ») étant compensée par le recul sur le
marché des industries de procédés continus (« process ») & hybrides. L’Europe de l’Ouest réalise une croissance organique de +2,3%,
avec l’Italie et l’Espagne en croissance moyenne à un chiffre (« mid-single digit »), tandis que le Royaume-Uni et l’Allemagne sont quasi
stables, bénéficiant respectivement des logiciels et sur le marché des industries manufacturières (« discrete »), tandis que le marché des
industries de procédés continus (« process ») & hybrides reste faible. La France recule globalement en raison de la faiblesse du marché
```

**[S3] Schneider Electric | pages 553** (`Schneider_Electric-2025-02410`)

```text
reﬂétant la solidité du Groupe sur l’ensemble des marchés finaux et le succès continu de sa stratégie multimarque dans le pays. La Chine
est en croissance faible à un chiffre (« low-single digit »), avec une croissance tirée par le marché final des centres de données, tandis que
le marché des Bâtiments reste faible. L’Australie affiche une croissance à deux chiffres («double-digit»), portée par l’exécution de projets
sur le marché final des centres de données. Le Reste du monde est en croissance organique de +7,4%, portée par le Moyen-Orient et
l’Afrique en croissance à deux chiffres (« double-digit »), stimulée par l’exécution des offres de Systèmes, et soutenue par une croissance
moyenne à un chiffre (« mid-single digit ») en Amérique du Sud.
R I
C H 5 – C O M P T E S C O N S O L I D É S
C H 1
C H 2
C H 3
C H 4
C H 6
C H 7
C H 8
C H 9
Le segment Automatismes industriels réalise un chiffre d’affaires de 7 022 millions d’euros, soit 17% du chiffre d’affaires du Groupe, en
croissance organique de +3,0%. Les offres de logiciels industriels agnostiques d’AVEVA enregistrent une bonne croissance des revenus
récurrents annualisés (« ARR »), en hausse de +12% au 31 décembre 2025, la transition en cours vers un modèle d’abonnement restant
bien engagée. La reprise progressive attendue de la demande sur le marché des industries manufacturières (« discrete ») continue de se
```

**[S4] Schneider Electric | pages 20** (`Schneider_Electric-2025-00044`)

```text
marché des industries de procédés continus (« process ») &
hybrides. L’Inde réalise une croissance moyenne à un chiffre (« mid-
single digit »), portée par la hausse à la fois du marché des industries
manufacturières (« discrete ») et du marché des industries de
procédés continus (« process ») & hybrides. Le reste de la région
affiche globalement une croissance de faible à un chiffre (« low-single
digit »). La région Reste du monde réalise une croissance organique
de +8,3 %, portée par une forte croissance du marché des industries
de procédés continus (« process ») & hybrides au Moyen-Orient et en
Amérique du Sud, ainsi que des logiciels industriels chez AVEVA. Les
ventes sur le marché des industries manufacturières (« discrete »)
progressent globalement sur l’ensemble de la région.
Amérique du Nord
1 553 M€ (+0,3 % org.)
Europe de l’Ouest
1 949 M€ (+2,3 % org.)
Asie-Pacifique
2 229 M€ (+2,6 % org.)
Reste du Monde
1 291 M€ (+8,3 % org.)
L’activité Automatismes industriels réalise un chiffre d’affaires de 7 022
millions d’euros, soit 17 % du chiffre d’affaires du Groupe, en
croissance organique de +3,0 %. Les offres de logiciels industriels
agnostiques d’AVEVA enregistrent une bonne croissance des revenus
récurrents annualisés (« ARR »), en hausse de +12 % au 31 décembre
2025, la transition en cours vers un modèle d’abonnement restant bien
engagée. La reprise progressive attendue de la demande sur le
marché des industries manufacturières (« discrete ») continue de se
```

**[S5] Schneider Electric | pages 24, 25** (`Schneider_Electric-2025-00066`)

```text
agnostiques(1) vers environ 80 % d’ici 2027
Chiffre d’affaires 2025
62 %
Chiffre d’affaires 2025
79 %
% du CA des logiciels
agnostiques
% du CA du Groupe
Ambition de 60 % à 65 %
d’ici 2027
Ambition d’env. 80 %
d’ici 2027
Faits marquants de 2025 :
• L’innovation comme moteur de la forte croissance à deux chiffres (« strong double-digit ») des Produits Connectables
• Croissance du Edge Control portée par les offres de Gestion de l’énergie et par la reprise du marché des Industries manufacturières
(« discrete »)
• Croissance des revenus récurrents annualisés (« ARR »), d’AVEVA de +12 %
• Hausse de +2 pts sur un an du chiffre d’affaires récurrent des Logiciels agnostiques(1), atteignant 79 %
• Forte croissance des Services sur Site, soutenue par l’augmentation de la base installée, en particulier dans les centres de données
(1) Les logiciels agnostiques du Groupe comprennent AVEVA, ETAP et RIB Software.
24
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
Perspectives et objectifs
Tendances attendues en 2026
• Le Groupe anticipe que les autres leviers de l’expansion de la
marge d’EBITA ajusté soient alignés avec ceux présentés lors
de sa récente Journée Investisseurs.
Objectifs 2026
Le Groupe fixe son objectif financier 2026 comme suit :
Une croissance organique de l’EBITA ajusté 2026
comprise entre +10 % et +15 %.
Cette performance découlerait de la croissance organique du
```

**[S6] Schneider Electric | pages 24** (`Schneider_Electric-2025-00065`)

```text
Groupe continue de créer de la valeur pour ses clients grâce à la digitalisation de son offre de Produits, fondation d’“Advancing Energy
Tech”. Dans l’ensemble, les Logiciels & Services représentent 19 % du chiffre d’affaires du Groupe en 2025, avec l’ambition de porter cette
part à environ 25 % d’ici 2030. Les Services digitaux affichent une croissance forte, tandis que les offres de logiciels agnostiques du
Groupe contribuent également de manière significative malgré leur transition en cours vers un modèle d’abonnement. Les revenus
récurrents au sein des logiciels agnostiques progressent à 79 % (contre 77 % en 2024) portés par AVEVA qui atteint près de 85 % comme
présenté lors de la Journée Investisseurs 2025 du Groupe. Le Groupe vise à doubler le poids des revenus récurrents totaux d’ici 2030.
Les offres digitales (« Digital Flywheel ») progressent à 62 % du chiffre d’affaires
annuel du Groupe
Logiciels & Services Digitaux
+9 %
croissance organique
8 %*
Services
sur Site
Edge
Control
+15 %
9 %*
11 %*
croissance
+9 %
croissance
+9 %
croissance
organique
organique
organique
en 2025
34 %*
Produits Connectables
+21 %
croissance organique
*du chiffre d’affaires du Groupe en 2025
Vers un objectif de 60 % à 65 % du chiffre d’affaires du Groupe
d’ici 2027
Augmentation du chiffre d’affaires récurrent des logiciels
agnostiques(1) vers environ 80 % d’ici 2027
Chiffre d’affaires 2025
62 %
Chiffre d’affaires 2025
79 %
% du CA des logiciels
agnostiques
% du CA du Groupe
Ambition de 60 % à 65 %
d’ici 2027
```

**[S7] Schneider Electric | pages 18, 19** (`Schneider_Electric-2025-00039`)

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

**[S8] Schneider Electric | pages 513, 514** (`Schneider_Electric-2025-02243`)

```text
|(en millions d'euros)|31/12/2025|31/12/2024|
|---|---|---|
|APC (Énergie Sécurisée)|1 565|1 770|
|Asco (Basse Tension)|106|120|
|Clipsal (Basse Tension)|102|114|
|OSIsoft (Logiciels d'Automatismes Industriels)|80|107|
|Aveva (Logiciels d'Automatismes Industriels)|87|92|
|Invensys - Triconex and Foxboro (Automatismes Industriels)|47|53|
|Motivair (Énergie Sécurisée)|35|-|
|Digital (Automatismes Industriels)|30|33|
|Planon (Medium Voltage)|28|32|
|Lauritz Knudsen (Basse Tension)|13|25|
|Autres|72|84|
|**VALEUR NETTE DES MARQUES**|**2 165**|**2 430**|
Chapitre 5 – Comptes consolidés au 31 décembre 2025
5.5 Annexes aux comptes consolidés
Note 13 : Immobilisations corporelles
Passifs de location
Principes comptables
Immobilisations corporelles
Les immobilisations corporelles sont comptabilisées à leur coût
d’acquisition, net des amortissements cumulés et des pertes
de valeur cumulées éventuelles.
À la date de commencement d’un contrat de location, le
Groupe comptabilise un passif de location, évalué à la valeur
actuelle des paiements de loyers à verser sur la durée de
location. La valeur actuelle est déterminée principalement en
```

**[S9] Schneider Electric | pages 553** (`Schneider_Electric-2025-02413`)

```text
ainsi que des logiciels industriels chez AVEVA. Les ventes sur le marché des industries manufacturières (« discrete ») progressent
globalement sur l’ensemble de la région.
Marge brute
La marge brute est en croissance organique de +7,6 % avec un taux de marge brute en recul de -40 points de base en organique pour
s’établir à 42,1 % en 2025. Le Groupe réalise de forts niveaux de productivité industrielle et enregistre une accélération des actions sur les
prix des Produits au quatrième trimestre. Toutefois, cela ne compense pas pleinement les effets défavorables du mix sur la marge brute,
reﬂétant la croissance soutenue des Systèmes, ainsi que l’impact de l’inﬂation du coût des matières premières, incluant les droits de
douane.
Coût des fonctions supports : recherche et développement et frais généraux et commerciaux
En 2025, les frais de recherche et développement, nets de capitalisation et hors coûts comptabilisés en coût des ventes, s’élèvent à 1 365
millions d’euros contre 1 308 millions d’euros en 2024, en hausse de 4,4 %. En pourcentage du chiffre d’affaires, les frais de recherche et
développement sont stables à 3,4 % en 2024 et 2025.
Le total des frais de recherche et développement, y compris la partie capitalisée et les coûts comptabilisés en coût des ventes (présenté
en Note 5 des états financiers), s’élève à 2 380 millions d’euros en 2025 contre 2 260 millions d’euros en 2024, en hausse de 5,3 %. En
pourcentage du chiffre d’affaires, les frais de recherche et développement restent stables à 5,9 % en 2024 et 2025.
```

**[S10] TotalEnergies | pages 580** (`TotalEnergies-2025-02896`)

```text
|**Calcul normalisé des cash-flows nets futurs actualisés**|**20 283**|**19 520**|**15 004**|**5 519**|**10 504**|**70 830**|
|Au 31 décembre 2025|||||||
|Revenus futurs|73 871|79 591|40 106|51 222|170 467|415 256|
|Coûts de production futurs|(19 437)|(22 817)|(7 171)|(14 841)|(124 076)|(188 342)|
|Coûts de développement futurs|(13 051)|(11 888)|(3 557)|(11 697)|(19 518)|(59 711)|
|Impôts futurs|(9 690)|(9 305)|(6 392)|(17 310)|(6 998)|(49 695)|
|**Cash-flows nets futurs, après impôts**|**31 693**|**35 580**|**22 987**|**7 373**|**19 875**|**117 508**|
|Actualisation à 10%|(15 684)|(17 740)|(11 073)|(2 154)|(10 018)|(56 669)|
|**Calcul normalisé des cash-flows nets futurs actualisés**|**16 009**|**17 840**|**11 914**|**5 219**|**9 856**|**60 839**|
|Part des minoritaires dans les cash-ﬂows nets futurs|||||||
```

</details>

**Preuves de référence** (pages du PDF) :

- sch-02#1 : p20 : « …+3,0 %. Les offres de logiciels industriels agnostiques d’AVEVA enregistrent une bonne croissance des revenus récurrents annualisés (« ARR »), en hausse de +12 % au 31 décembre 2025, la transition en cours vers un modèle d’abonnement restant bien engagée. La reprise progressive attendue de la demande sur le marché… »

### Correctness

- [ ] oui [ ] non — [sch-02#1] (requis) Revenus récurrents annualisés (ARR) d'AVEVA en hausse de 12 % — valeur : 12 % — période : 31/12/2025 → **correct**, contexte : oui — La réponse indique correctement une hausse de 12 % des revenus récurrents annualisés (ARR) d'AVEVA au 31 décembre 2025, conformément aux extraits.

### Faithfulness

- [ ] oui [ ] non — « Les offres de logiciels industriels agnostiques d'AVEVA enregistrent une croissance des revenus récurrents annualisés (ARR) de +12 % au 31 décembre 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Les offres de logiciels industriels agnostiques d'AVEVA enregistrent une bonne croissance des revenus récurrents annualisés (« ARR »), en hausse de +12 % au 31 décembre 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 1, citation [S4] → utile
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile

## 5. tte-14 (réponse correcte, TotalEnergies)

**Question** : Quel est le montant des provisions pour retraites de TotalEnergies SE au 31 décembre 2025 ?

**Statut** `answer`. **Réponse** : Au 31 décembre 2025, les provisions pour retraites, pensions et obligations similaires de TotalEnergies SE s'élèvent à 175 millions d'euros.

1. Les provisions pour retraites, pensions et obligations similaires au 31 décembre 2025 s’élèvent à 175 millions d’euros. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 628** (`TotalEnergies-2025-03161`)

```text
Provisions pour retraites, pensions et obligations similaires
10
Note 9
Provisions pour retraites, pensions et obligations similaires
TotalEnergies SE participe à des régimes de prévoyance, retraite,
préretraite et indemnités de départ. Pour les régimes à cotisations
définies et les régimes mutualisés avec d’autres employeurs, les charges
correspondent aux cotisations versées.
Pour les régimes à prestations définies, les engagements sont évalués à
l’aide de la méthode prospective dite des « unités de crédits projetées ».
L’estimation actuarielle dépend de différents paramètres tels que
l’ancienneté, l’espérance de vie, le taux de rotation du personnel de
l’entreprise ainsi que les hypothèses de revalorisation et d’actualisation.
Les provisions pour retraites, pensions et obligations similaires au
31 décembre 2025 s’élèvent à 175 millions d’euros. Elles s’élevaient à
166 millions d’euros au 31 décembre 2024.
Les hypothèses actuarielles utilisées au 31 décembre sont les suivantes :
Les gains et pertes actuariels résultant notamment des changements
dans les hypothèses sont amortis linéairement sur la durée de vie active
restante du personnel concerné.
TotalEnergies SE enregistre dans ses comptes une provision
correspondant à la dette actuarielle nette des actifs de retraite et des
éléments différés à amortir lorsque cette somme constitue un passif de
retraite.
L’engagement de la Société pour les régimes non confiés à des organismes d’assurance extérieurs se rapproche de la provision constatée de la manière
suivante :
```

**[S2] TotalEnergies | pages 502, 503** (`TotalEnergies-2025-02537`)

```text
– les principes à respecter en matière d’allocation des placements ;
– ils sont versés sous forme de capital ou de rente.
– la procédure d’approbation en cas de mise en place ou de modification
de régimes ;
– les principes de gestion administrative, de communication et de reporting.
502
TotalEnergies — Document d’enregistrement universel 2025
|Au 31 décembre (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Provisions pour engagements de retraite|1 529|1 290|1 453|
|Provisions pour autres engagements sociaux|423|411|468|
|Provisions pour restructurations (plans de préretraite)|66|52|72|
|**Total**|**2 018**|**1 753**|**1 993**|
|Provisions nettes pour engagements sociaux relatives à des actifs destinés à la vente|–|–|–|
Comptes consolidés
Charges et avantages au personnel
8
Évolution des engagements et des actifs de couverture
La valeur actuarielle des droits accumulés au titre des régimes à prestations définies et la valeur des préfinancements incluses dans les comptes
consolidés s’analysent comme suit :
(a) Le montant pour 2025 intègre un ajustement de (14) millions de dollars lié au plafonnement d’actifs qui impacte la situation nette (engagement - actifs).
Au 31 décembre 2025, la contribution des principales zones géographiques dans la provision pour engagements de retraite figurant au bilan est la
suivante : 79% sur la zone Euro, 8% sur les États-Unis et 2% sur le Royaume-Uni.
```

**[S3] TotalEnergies | pages 251** (`TotalEnergies-2025-01243`)

```text
départ à la retraite) sont externalisés pour l’ensemble des bénéficiaires
auprès de compagnies d’assurance pour la quasi-totalité de leur montant,
le solde non externalisé étant apprécié annuellement et faisant l’objet
d’un ajustement par provision dans les comptes. Le montant de ces
engagements s’élève, au 31 décembre 2025, à 17,4 millions d’euros pour
le Président-directeur général (17,5 millions d’euros pour le Président-
directeur général et les mandataires sociaux bénéficiant de ces régimes).
Ces montants correspondent à la valeur brute des engagements de
TotalEnergies SE vis-à-vis de ces bénéficiaires basés sur les pensions
brutes annuelles de retraite estimées au 31 décembre 2025, ainsi que
sur une espérance de vie statistique des bénéficiaires.
Ce régime concerne l’ensemble des salariés de TotalEnergies SE dont la
rémunération de référence excédait au 4 juillet 2019 un montant égal à
8 fois le plafond annuel de la sécurité sociale (PASS) fixé à 40 524 euros
pour 2019 (soit 324 192 euros), montant au-delà duquel il n’existe pas de
système de retraite conventionnel.
Le cumul des montants de tous les régimes de retraite confondus dont
bénéficie M. Pouyanné représenterait, au 31 décembre 2025, une
pension brute annuelle estimée à 893 049 euros, correspondant à
21,86% de la rémunération brute annuelle de M. Pouyanné définie ci-
dessus (part fixe annuelle de 2025 et part variable versée en 2026 au
titre de l’exercice 2025).
En cohérence avec les principes de détermination de la rémunération
des dirigeants mandataires sociaux fixés par le Code AFEP-MEDEF
```

**[S4] TotalEnergies | pages 631, 632** (`TotalEnergies-2025-03179`)

```text
|Au 31 décembre (en millions d’euros)|2025|2024|
|---|---|---|
|Provisions sur pensions, retraites et obligations similaires|167|157|
|Autres, nets|41|40|
|**Total (actif) passif net**|**208**|**197**|
Comptes sociaux de TotalEnergies SE
Risque de change et de contrepartie
10
Note 22 Risque de change et de contrepartie
L’encours d’instruments financiers est contrôlé par un service indépendant
de la salle des marchés qui procède à des évaluations à la valeur de
marché et à des estimations de sensibilité. Le risque de contrepartie est
suivi régulièrement, en référence à un dispositif de limites définies par la
Direction générale de la Compagnie.
La position de change générée, le cas échéant, par l’activité commerciale
est systématiquement couverte par achat/vente de devises, essentiellement
au comptant et parfois à terme. Quant aux actifs long terme en devises
étrangères, TotalEnergies SE s’efforce de réduire le risque de change associé
en adossant, si cela est possible, un financement dans la même devise.
Note 23 Engagements hors bilan
(a) Cette rubrique regroupe principalement les engagements suivants : accords actionnaires, garanties des financements, garanties de paiements, garanties de réservation de
capacité de transport et stockage des hydrocarbures.
(b) Garanties des emprunts obligataires et des programmes de financements court terme émis par TotalEnergies Capital, TotalEnergies Capital International et TotalEnergies Capital
```

**[S5] TotalEnergies | pages 257** (`TotalEnergies-2025-01275`)

```text
Rémunération des organes d’administration et de direction
4
départ à la retraite) sont externalisés pour l’ensemble des bénéficiaires
auprès de compagnies d’assurance pour la quasi-totalité de leur montant,
le solde non externalisé étant apprécié annuellement et faisant l’objet
d’un ajustement par provision dans les comptes. Le montant de ces
engagements s’élève, au 31 décembre 2025, à 17,4 millions d’euros pour
le Président-directeur général (17,5 millions d’euros pour le Président-
directeur général et les mandataires sociaux bénéficiant de ces régimes).
Ces montants correspondent à la valeur brute des engagements de
TotalEnergies vis-à-vis de ces bénéficiaires basée sur les pensions
brutes annuelles de retraite estimées au 31 décembre 2025, ainsi que
sur une espérance de vie statistique des bénéficiaires.
Le Président-directeur général bénéficie également d’un régime
supplémentaire de retraite à prestations définies, visé à l’article L. 137-11
du Code de la sécurité sociale, mis en place et financé par la Société,
approuvé par le Conseil d’administration du 13 mars 2001, et dont la
gestion est externalisée auprès de deux compagnies d’assurance, avec
prise d’effet au 1er janvier 2012. En application de l’ordonnance 2019-697
publiée le 4 juillet 2019, ce régime est fermé à tout nouveau participant à
compter du 4 juillet 2019 et, pour les participants au 4 juillet 2019 partant
à la retraite à compter du 1er janvier 2020, le montant de la retraite
supplémentaire prévue par ce régime est calculé sur la base d’une
ancienneté arrêtée au 31 décembre 2019 et limitée à 20 ans.
Ce régime concerne l’ensemble des salariés de TotalEnergies SE dont la
rémunération de référence excédait au 4 juillet 2019 un montant égal à
```

**[S6] TotalEnergies | pages 628, 629** (`TotalEnergies-2025-03163`)

```text
|(en millions d’euros)|2025|2024|
|---|---|---|
|Dette actuarielle au 31 décembre|404|396|
|Actifs de retraite|(354)|(363)|
|**Engagement net au 31 décembre**|**50**|**33**|
|**Provisions pour retraites et autres au 31 décembre**|**75**|**63**|
Dettes ﬁnancières
Comptes sociaux de TotalEnergies SE
10
Note 10 Dettes ﬁnancières
(a) Les titres subordonnés ont été émis pour une durée indéterminée, ils sont considérés comme des dettes financières long terme et sont inclus dans la catégorie « à plus de 5 ans »
en l’absence de l’exercice d’option de remboursement avant la date de clôture.
(b) Dont 34 699 millions d’euros en 2025 et 35 418 millions d’euros en 2024 concernant les entreprises liées.
(c) Dont 2 351 millions d’euros en 2025 et 2 496 millions d’euros en 2024 concernant les entreprises liées.
Au cours de l’année 2025, TotalEnergies SE a procédé au remboursement
intégral du montant nominal résiduel de 1 082 millions d’euros de titres
subordonnés à durée indéterminée portant un coupon de 2,625% émis
en février 2015, à leur date de première option de remboursement (call),
le 26 février 2025. Cette émission avait fait l’objet d’une offre de rachat
partiel pour un montant de 1 418 millions d’euros le 22 novembre 2024.
Note 11
Dettes d’exploitation
(a) À l’exclusion des factures non parvenues (448 millions d’euros), il reste un encours de 258 millions d’euros, dont :
```

**[S7] TotalEnergies | pages 628, 629** (`TotalEnergies-2025-03162`)

```text
correspondant à la dette actuarielle nette des actifs de retraite et des
éléments différés à amortir lorsque cette somme constitue un passif de
retraite.
L’engagement de la Société pour les régimes non confiés à des organismes d’assurance extérieurs se rapproche de la provision constatée de la manière
suivante :
L’engagement de la Société pour les régimes externalisés auprès de fonds d’assurance s’élève à :
628
TotalEnergies — Document d’enregistrement universel 2025
|Col1|2025|2024|
|---|---|---|
|Taux d’actualisation|3,70%|3,47%|
|Taux moyen de revalorisation des salaires|3,05%|3,12%|
|Espérance de durée résiduelle moyenne d’activité|2-18 ans|10-20 ans|
|(en millions d’euros)|2025|2024|
|---|---|---|
|Dette actuarielle au 31 décembre|73|72|
|Éléments différés à amortir|27|31|
|**Provisions pour retraites et autres au 31 décembre**|**100**|**103**|
|(en millions d’euros)|2025|2024|
|---|---|---|
|Dette actuarielle au 31 décembre|404|396|
|Actifs de retraite|(354)|(363)|
|**Engagement net au 31 décembre**|**50**|**33**|
|**Provisions pour retraites et autres au 31 décembre**|**75**|**63**|
Dettes ﬁnancières
Comptes sociaux de TotalEnergies SE
10
Note 10 Dettes ﬁnancières
```

**[S8] TotalEnergies | pages 631, 632** (`TotalEnergies-2025-03178`)

```text
|Note 17 Dividendes (en millions d’euros)|2025|2024|
|---|---|---|
|_(en millions d’euros)_|2025|2024|
|Exploration-Production|3 358|–|
|Integrated LNG|22|35|
|Integrated Power|902|194|
|Marketing & Services|598|404|
|Raffinage-Chimie|3 315|7 193|
|Holding|9 891|7 364|
|**Total**|**18 086**|**15 190**|
|Note 18 (Dotations) reprises aux provisions financières (en millions d’euros)|2025|2024|
|---|---|---|
|_(en millions d’euros)_|2025|2024|
|Exploration-Production|(2 584)|(68)|
|Integrated LNG|(3)|–|
|Integrated Power|–|93|
|Marketing & Services|–|–|
|Raffinage-Chimie|(614)|(53)|
|Holding|327|1 463|
|**Total**|**(2 874)**|**1 435**|
|Au 31 décembre (en millions d’euros)|2025|2024|
|---|---|---|
|Provisions sur pensions, retraites et obligations similaires|167|157|
|Autres, nets|41|40|
|**Total (actif) passif net**|**208**|**197**|
Comptes sociaux de TotalEnergies SE
Risque de change et de contrepartie
10
```

**[S9] TotalEnergies | pages 503** (`TotalEnergies-2025-02538`)

```text
(a) Le montant pour 2025 intègre un ajustement de (14) millions de dollars lié au plafonnement d’actifs qui impacte la situation nette (engagement - actifs).
Au 31 décembre 2025, la contribution des principales zones géographiques dans la provision pour engagements de retraite figurant au bilan est la
suivante : 79% sur la zone Euro, 8% sur les États-Unis et 2% sur le Royaume-Uni.
Au cours de l’exercice 2024, une opération de buy-in a été réalisée au Royaume-Uni afin de couvrir les engagements des bénéficiaires non inclus dans
le buy-in conclu en 2014. Cette opération a donné lieu à la reconnaissance d’une perte actuarielle à hauteur de 147 millions de dollars sur les actifs
financiers constatée en autres éléments du résultat global.
TotalEnergies — Document d’enregistrement universel 2025 503
|Col1|Engagements de retraite|Col3|Col4|Autres engagements sociaux|Col6|
|---|---|---|---|---|---|
|Au 31 décembre_(en millions de dollars)_|2025|2024|2023|2025|2024<br>2023|
|**Variation de la valeur actuarielle des droits accumulés**||||||
|– Valeur actuarielle des droits accumulés au début de la période|8 176|8 847|8 267|411|468<br>467|
|– Coût des services rendus de la période|212|191|178|10|8<br>12|
|– Coût financier|369|328|355|16|19<br>20|
```

**[S10] TotalEnergies | pages 250, 251** (`TotalEnergies-2025-01241`)

```text
(1) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 du chapitre 1 pour les
tableaux de réconciliation.
250
TotalEnergies — Document d’enregistrement universel 2025
Rapport sur le gouvernement d’entreprise
Rémunération des organes d’administration et de direction
4
Régimes de retraite supplémentaire
rémunération de référence comprise entre 8 et 40 PASS et de 20%
appliqué à la part de la rémunération de référence comprise entre 40 et
60 PASS.
Le Président-directeur général bénéficie, conformément à la législation
applicable du régime d’assurance vieillesse de la sécurité sociale, du
régime complémentaire AGIRC-ARRCO.
Les engagements pris par TotalEnergies SE à l’égard de son Président-
directeur général au titre des régimes supplémentaires de retraite à
prestations définies et assimilés représenteraient ainsi, au 31 décembre
2025, une pension brute annuelle de retraite estimée à 730 992 euros
basée sur l’ancienneté plafonnée de 20 ans acquise par M. Pouyanné au
31 décembre 2016. Elle correspond à 17,89% de la rémunération brute
annuelle de M. Pouyanné composée de la part fixe annuelle de 2025
(soit 1 550 000 euros) et de la part variable versée en 2026(1) au titre de
l’exercice 2025 (soit 2 535 800 euros).
Il bénéficie également du régime interne de retraite à cotisations définies
applicable à l’ensemble des salariés de TotalEnergies SE dénommé
PERO (Plan d’épargne retraite obligatoire) visé à l’article L. 242-1 du
Code de la sécurité sociale. L’engagement de la Société est limité au
versement de sa quote-part de cotisations auprès de la compagnie
```

</details>

**Preuves de référence** (pages du PDF) :

- tte-14#1 : p628 : « …nsi que les hypothèses de revalorisation et d’actualisation. Les provisions pour retraites, pensions et obligations similaires au 31 décembre 2025 s’élèvent à 175 millions d’euros. Elles s’élevaient à 166 millions d’euros au 31 décembre 2024. Les hypothèses actuarielles utilisées au 31 décembre sont les suivantes : Les… »

### Correctness

- [ ] oui [ ] non — [tte-14#1] (requis) Provisions pour retraites de TotalEnergies SE de 175 millions d'euros — valeur : 175 M€ — période : 31/12/2025 → **correct**, contexte : oui — L'extrait S1 indique explicitement que les provisions pour retraites, pensions et obligations similaires au 31 décembre 2025 s'élèvent à 175 millions d'euros pour TotalEnergies SE.

### Faithfulness

- [ ] oui [ ] non — « Les provisions pour retraites, pensions et obligations similaires au 31 décembre 2025 s’élèvent à 175 millions d’euros. » → **non prouvé** par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Les provisions pour retraites, pensions et obligations similaires au 31 décembre 2025 s’élèvent à 175 millions d’euros. » → **non prouvée** par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → **inutile**

## 6. u-bnp-11 (réponse correcte, BNP Paribas)

**Question** : Quel est le montant des financements wholesale à moyen et long termes libellés en dollars américains au 31 décembre 2025 ?

**Statut** `answer`. **Réponse** : Réponse pour BNP Paribas (indice dans la question : « financements wholesale »). Le montant des financements wholesale moyen et long termes libellés en dollars américains (USD) au 31 décembre 2025 est de 106 716 millions d'euros.

1. Le montant des financements wholesale moyen et long termes libellés en dollars américains (USD) au 31 décembre 2025 est de 106 716 millions d'euros. [sources : S2, S3]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 566, 567** (`BNP_Paribas-2025-02486`)

```text
|En millions d’euros|EUR|USD|Autres|31 décembre 2024<br>Toutes devises|
|---|---|---|---|---|
|Financements_wholesale_très court terme stérilisés|45 571|16 736|14 091|76 398|
|Financements_wholesale_ court terme|68 716|53 259|39 459|161 435|
|Financements_wholesale_ moyen et long termes|116 000|97 437|32 922|246 358|
|**TOTAL****_WHOLESALE_**|**230** **287**|**167** **433**|**86** **471**|**484** **191**|
RISQUES ET ADÉQUATION DES FONDS PROPRES - PILIER 3
Risque de liquidité
➤TABLEAU N° 94 : COMPOSITION DES FINANCEMENTS WHOLESALE MOYEN ET LONG TERMES DU GROUPE
Les instruments sont présentés pour leur valeur comptable (y compris notamment les intérêts courus non échus et réévaluation de la
composante couverte).
➤TABLEAU N° 95 : ÉVOLUTION DES RESSOURCES DE MARCHÉ MOYEN ET LONG TERMES DU GROUPE
Évolution du financement wholesale en fonction
des évolutions règlementaires
L’encours de financement wholesale moyen et long terme s’est établi
à 263,6   milliards d’euros au 31   décembre 2025, contre
246,4 milliards d’euros au 31 décembre 2024.
Le montant des ressources wholesale levées par le Groupe sur les
marchés au cours de l’année 2025, dont la durée de vie initiale est
```

**[S2] BNP Paribas | pages 566, 567** (`BNP_Paribas-2025-02485`)

```text
|En millions d’euros|31 décembre 2025<br>EUR USD Autres Toutes devises|
|---|---|
|Financements_wholesale_ très court terme stérilisés|48 510<br>19 667<br>17 250<br>85 427|
|Financements_wholesale_ court terme|59 856<br>46 001<br>30 288<br>136 145|
|Financements_wholesale_ moyen et long termes|118 719<br>106 716<br>38 188<br>263 623|
|**TOTAL****_WHOLESALE_**|**227** **085**<br>**172** **384**<br>**85** **727**<br>**485** **196**|
|En millions d’euros|EUR|USD|Autres|31 décembre 2024<br>Toutes devises|
|---|---|---|---|---|
|Financements_wholesale_très court terme stérilisés|45 571|16 736|14 091|76 398|
|Financements_wholesale_ court terme|68 716|53 259|39 459|161 435|
|Financements_wholesale_ moyen et long termes|116 000|97 437|32 922|246 358|
|**TOTAL****_WHOLESALE_**|**230** **287**|**167** **433**|**86** **471**|**484** **191**|
RISQUES ET ADÉQUATION DES FONDS PROPRES - PILIER 3
Risque de liquidité
```

**[S3] BNP Paribas | pages 566** (`BNP_Paribas-2025-02484`)

```text
La répartition des sources de financement wholesale par devise correspond aux besoins du Groupe et à un objectif de diversification.
TOTAL WHOLESALE
227 085
172 384
85 727
485 196
TOTAL WHOLESALE
230 287
167 433
86 471
484 191
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
564
|En millions d’euros|31 décembre 2025<br>EUR USD Autres Toutes devises|
|---|---|
|Financements_wholesale_ très court terme stérilisés|48 510<br>19 667<br>17 250<br>85 427|
|Financements_wholesale_ court terme|59 856<br>46 001<br>30 288<br>136 145|
|Financements_wholesale_ moyen et long termes|118 719<br>106 716<br>38 188<br>263 623|
|**TOTAL****_WHOLESALE_**|**227** **085**<br>**172** **384**<br>**85** **727**<br>**485** **196**|
```

**[S4] BNP Paribas | pages 566** (`BNP_Paribas-2025-02483`)

```text
afin d’en assurer la diversification. De plus, le Groupe veille à
optimiser la structure par terme.
Cette définition est plus large que les financements de marché. Par
exemple, cette définition inclut sur le court terme les dépôts non
opérationnels de l’activité Securities Services.
À fin  2025, les financements wholesale très court terme stérilisés
représentent 85,4  milliards d’euros (conduisant à une stérilisation
d’un montant équivalent dans la réserve de liquidité du Groupe), les
financements wholesale court terme diversifiés représentent
136,1 milliards d’euros et les financements wholesale moyen et long
termes diversifiés représentent 263,6 milliards d’euros.
Le Groupe a une politique de gestion conservatrice de ces
financements wholesale en s’assurant de ne pas dépendre des
financements très court termes et en diversifiant ces sources de
financement.
➤TABLEAU N° 93 : VENTILATION DES FINANCEMENTS WHOLESALE PAR DEVISE
La répartition des sources de financement wholesale par devise correspond aux besoins du Groupe et à un objectif de diversification.
TOTAL WHOLESALE
227 085
172 384
85 727
485 196
TOTAL WHOLESALE
230 287
167 433
86 471
484 191
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
564
```

**[S5] BNP Paribas | pages 568** (`BNP_Paribas-2025-02492`)

```text
21,4   milliards d’euros de dette senior préférée, éligible au ratio
MREL.
Au 31 décembre 2025, BNP Paribas a émis au total 79,4 milliards
d’euros de dette senior non préférée (dont 71,0 milliards d’euros de
dette sont éligibles au TLAC et MREL). Cette dette est composée
d’émissions publiques et de placements privés dans des devises
variées avec des maturités différentes.
Les principales caractéristiques de ces instruments de dettes sont
les suivantes :
Pour satisfaire les exigences de TLAC et de MREL, le Groupe prévoit
en 2026 l’émission de 10 milliards d’euros de dette senior (senior
préférée et senior non préférée), sous réserve des conditions de
marché. Le Groupe a réalisé 38 % de son programme d’émission au 6
mars 2026 pour cette catégorie de dette.
■
émissions sous programmes EMTN et US   MTN, obligations
senior non préférées (cf.   article   L.   613‑30‑3‑I‑4 du Code
monétaire et financier) ou dettes non structurées ;
Financements wholesale à moyen et long terme
sécurisés
d’échéances initiales supérieures à un an ;
■
sujettes à conversion ou dépréciation avant la dette senior
préférée et après la dette subordonnée ;
■
Les financements sécurisés à moyen et long termes sont mesurés en
distinguant les actifs représentatifs de titres et de crédits. Les
financements obtenus des banques centrales ne sont pas repris dans
le tableau ci‑dessous.
dont la documentation précise obligatoirement l’appartenance
de cette dette à cette catégorie statutaire.
■
➤TABLEAU N° 96 : FINANCEMENTS WHOLESALE À MOYEN ET LONG TERMES SÉCURISÉS
```

**[S6] BNP Paribas | pages 567** (`BNP_Paribas-2025-02487`)

```text
à 263,6   milliards d’euros au 31   décembre 2025, contre
246,4 milliards d’euros au 31 décembre 2024.
Le montant des ressources wholesale levées par le Groupe sur les
marchés au cours de l’année 2025, dont la durée de vie initiale est
supérieure à un an, a atteint 82,9   milliards d’euros, après
66,9 milliards d’euros en 2024.
Parallèlement aux objectifs de gestion de la liquidité du Groupe, le
recours au financement wholesale répond également aux exigences
règlementaires relatives au rétablissement et à la résolution, avec
l’application de l’exigence de Total Loss Absorbing Capacity (TLAC) et
de
Minimum
Requirement
on
own
funds
and
Eligible
Liabilities (MREL) (voir paragraphe Rétablissement et résolution dans
la partie Adéquation des fonds propres et anticipation des besoins en
capital de la section 5.2).
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
565
```

**[S7] TotalEnergies | pages 66** (`TotalEnergies-2025-00299`)

```text
dollars ne sont pas utilisés (10 779 millions de dollars non utilisés au
31 décembre 2024).
Conformément aux dispositions de la norme IAS 32 – Instruments
Financiers – Présentation, du fait de leurs caractéristiques (notamment
66
TotalEnergies — Document d’enregistrement universel 2025
|Capitaux à long terme au 31 décembre (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Capitaux propres|117 523|120 255|119 453|
|Dettes financières non courantes|48 995|43 533|40 478|
|Actifs financiers non courants|(3 270)|(2 305)|(2 395)|
|**Total net des capitaux non courants**|**163 248**|**161 483**|**157 536**|
|Capitaux à court terme au 31 décembre_(en millions de dollars)_|2025|2024|2023|
|Dettes financières courantes|12 038|10 024|9 590|
|Actifs financiers courants nets|(3 332)|(6 914)|(6 585)|
|**Dettes financières courantes nettes**|**8 706**|**3 110**|**3 005**|
|Trésorerie et équivalents de trésorerie|(26 202)|(25 844)|(27 263)|
```

**[S8] BNP Paribas | pages 568** (`BNP_Paribas-2025-02493`)

```text
financements obtenus des banques centrales ne sont pas repris dans
le tableau ci‑dessous.
dont la documentation précise obligatoirement l’appartenance
de cette dette à cette catégorie statutaire.
■
➤TABLEAU N° 96 : FINANCEMENTS WHOLESALE À MOYEN ET LONG TERMES SÉCURISÉS
Montants bruts de haircuts
(1)
Montants nets de haircuts
(2)
Simulations de stress et réserve de liquidité [Audité]
Le montant des financements à moyen et long terme collatéralisés
(hors politique monétaire) représente 4,9 % du total des financements
wholesale à moyen et long termes en 2025 (5,5 % en 2024). La Banque
gère avec vigilance son pourcentage de financement sécurisé, ainsi que
la sur‑collatéralisation qui y est associée, ceci afin de protéger ses
créanciers détenteurs de dette non sécurisée.
Des simulations de crise de liquidité, prenant en compte les facteurs
généraux de marché ou spécifiques au Groupe, sont régulièrement
réalisées sur différentes échéances (de 1   jour à 12   mois) et selon
différents scénarios, idiosyncratique (i.e.   spécifique à BNP   Paribas),
crise systémique (affectant les institutions financières) ou crise
combinée.
Les obligations garanties et les programmes de titrisation sont les
principales sources de financements sécurisés du Groupe. En
moyenne, les obligations garanties sont collatéralisées à hauteur de
112  % et les programmes de titrisation de 106 %.
Situation de liquidité à moyen et long termes
[Audité]
Pour chaque scénario de crise envisagé, les emprunts et dettes sont
supposés ne se renouveler que partiellement tandis que les
```

**[S9] TotalEnergies | pages 66** (`TotalEnergies-2025-00300`)

```text
|Capitaux à long terme au 31 décembre (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Capitaux propres|117 523|120 255|119 453|
|Dettes financières non courantes|48 995|43 533|40 478|
|Actifs financiers non courants|(3 270)|(2 305)|(2 395)|
|**Total net des capitaux non courants**|**163 248**|**161 483**|**157 536**|
|Capitaux à court terme au 31 décembre_(en millions de dollars)_|2025|2024|2023|
|Dettes financières courantes|12 038|10 024|9 590|
|Actifs financiers courants nets|(3 332)|(6 914)|(6 585)|
|**Dettes financières courantes nettes**|**8 706**|**3 110**|**3 005**|
|Trésorerie et équivalents de trésorerie|(26 202)|(25 844)|(27 263)|
```

**[S10] TotalEnergies | pages 519, 520** (`TotalEnergies-2025-02613`)

```text
|Au 31 décembre|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|_(en millions de dollars)_|2025|%|2024|%|2023|%|
|Dollar américain|36 225|79%|38 002|92%|34 789|91%|
|Euro|8 682|19%|2 206|5%|2 322|6%|
|Autres devises|818|2%|1 020|3%|972|3%|
|**Total**|**45 725**|**100%**|**41 228**|**100%**|**38 083**|**100%**|
|Au 31 décembre|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|_(en millions de dollars)_|2025|%|2024|%|2023|%|
|Taux fixe|35 740|78%|30 922|75%|30 311|80%|
|Taux variable|9 985|22%|10 306|25%|7 772|20%|
|**Total**|**45 725**|**100%**|**41 228**|**100%**|**38 083**|**100%**|
Comptes consolidés
Structure ﬁnancière et coûts ﬁnanciers
8
B) Actifs et passifs ﬁnanciers courants
comprennent les appels de marges initiales (initial margin) versés dans
le cadre des activités de la Compagnie sur les marchés organisés.
Les dettes financières courantes consistent principalement en des tirages
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-11#1 : p566 : « …9 667<br>17 250<br>85 427| |Financements_wholesale_ court terme|59 856<br>46 001<br>30 288<br>136 145| |Financements_wholesale_ moyen et long termes|118 719<br>106 716<br>38 188<br>263 623| |**TOTAL****_WHOLESALE_**|**227** **085**<br>**172** **384**<br>**85** **727**<br>**485** **196**| |En millions d’euros|EUR|USD|Autres|31… »

### Correctness

- [ ] oui [ ] non — [u-bnp-11#1] (requis) Financements wholesale à moyen et long termes en dollars de 106 716 millions d'euros — valeur : 106716 M€ — période : 31/12/2025 → **correct**, contexte : oui — Le montant de 106 716 millions d'euros est explicitement indiqué dans le tableau des financements wholesale au 31 décembre 2025 pour la devise USD.

### Faithfulness

- [ ] oui [ ] non — « Le montant des financements wholesale moyen et long termes libellés en dollars américains (USD) au 31 décembre 2025 est de 106 716 millions d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le montant des financements wholesale moyen et long termes libellés en dollars américains (USD) au 31 décembre 2025 est de 106 716 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile

## 7. lvmh-08 (réponse correcte, LVMH)

**Question** : À combien sont estimés les revenus des réparations et services de recharge de LVMH en 2025 ?

**Statut** `answer`. **Réponse** : Les revenus associés aux réparations et services de recharge de LVMH sont estimés à plus de 500 millions d’euros en 2025.

1. Les revenus associés aux réparations et services de recharge sont estimés à plus de 500 millions d’euros en 2025. [sources : S1, S2, S3]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 130** (`LVMH-2025-00537`)

```text
Des objectifs liés au développement et aux impacts financiers des services circulaires sont en cours d’étude. Les revenus associés aux
réparations et services de recharge sont estimés à plus de 500 millions d’euros en 2025.
128
Document d’enregistrement universel 2025
|Gestion des métriques liées à|la longévité accrue des produits|
|---|---|
|**Nom et description**<br>**des métriques**|**Définition**<br>Suivi du développement des services circulaires|
|**Méthodologie utilisée**|Les données liées au déploiement des services circulaires est suivi par le Groupe via les outils<br>de_reporting_ du Groupe|
|**Limite**|Un objectif est en cours d’étude pour améliorer le suivi du développement des services circulaires|
|**Unité de mesure**|—	 Réparation : nombre de produits réparés (données réelles)<br>—	 Recharge : nombre de recharges réalisées en boutiques ou achetées (données réelles)<br>—	 Reprise : nombre de produits en fin de vie collectés auprès des clients en boutiques (données réelles)|
|**Validation externe**|/|
|**Processus de suivi**<br>**et de validation**|—	 Collecte de données annuelles auprès des Maisons via les outils de_reporting_ du Groupe<br>—	 Validation des données par le département Environnement|
|**Révisions et ajustements**|/|
|**Fréquence de mise à jour**|Annuelle|
```

**[S2] LVMH | pages 130** (`LVMH-2025-00535`)

```text
les Maisons de Mode et Maroquinerie, Montres et Joaillerie,
Distribution sélective, Parfums et Cosmétiques, ainsi que les
Vins et Spiritueux.
Les résultats liés aux services circulaires permettant la longévité des produits du Groupe sont les suivants :
Des objectifs liés au développement et aux impacts financiers des services circulaires sont en cours d’étude. Les revenus associés aux
réparations et services de recharge sont estimés à plus de 500 millions d’euros en 2025.
128
Document d’enregistrement universel 2025
```

**[S3] LVMH | pages 130** (`LVMH-2025-00536`)

```text
Les résultats liés aux services circulaires permettant la longévité des produits du Groupe sont les suivants :
Des objectifs liés au développement et aux impacts financiers des services circulaires sont en cours d’étude. Les revenus associés aux
réparations et services de recharge sont estimés à plus de 500 millions d’euros en 2025.
128
Document d’enregistrement universel 2025
```

**[S4] LVMH | pages 427, 428** (`LVMH-2025-01883`)

```text
|**RÉSULTAT NET**|**651,4**|**(303,4)**|**(876,2)**|**10 212,3**|**(470,3)**|**(1,6)**|**(27,2)**|**402,5**|**9 587,5**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
Bilan
426
Document d’enregistrement universel 2025
|Actif<br>(en millions d’euros)|Immobilisations<br>incorporelles<br>et corporelles|Immobilisations<br>financières|Créances|Actions<br>LVMH|Ancien Format<br>Disponibilités Comptes de<br>régularisation|Brut|Nouveau Format<br>2024<br>Amortis­ Net<br>sement et<br>dépréciations|Col9|
|---|---|---|---|---|---|---|---|---|
|**Immobilisations incorporelles**|**21,5**|**-**|**-**|**-**|**-**<br>**-**|**184,3**|**(162,8)**|**21,5**|
|Terres à vignes|45,2|-|-|-|-<br>-|45,2|-|45,2|
|Autres immobilisations<br>corporelles|13,9|-|-|-|-<br>-|16,7|(2,8)|13,9|
```

**[S5] LVMH | pages 352, 353** (`LVMH-2025-01417`)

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

**[S6] LVMH | pages 429, 430** (`LVMH-2025-01891`)

```text
|Écarts de conversion et différences<br>d’évaluation – Passif|-|-|-|-|-|0,5|0,5|
|**TOTAL PASSIF**|**29 427,7**|**1 480,2**|**13 608,1**|**4 594,0**|**569,6**|**0,5**|**49 680,1**|
|(en millions d’euros)|2025|2024|
|---|---|---|
|Prestations de services|286,0|283,1|
|Refacturations|454,1|368,3|
|Revenus fonciers|8,6|8,9|
|**Total**|**748,7**|**660,3**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
6.
AUTRES ACHATS ET CHARGES EXTERNES
Les autres achats et charges externes sont constituées notamment
d’honoraires, frais de communication, primes d’assurances et
loyers.
En outre, lors de la prise de participation de Diageo dans le
groupe Moët Hennessy en 1994, a été établie une convention
entre Diageo et LVMH ayant pour objet la répartition des frais
communs de holding entre Moët Hennessy SAS et les autres
holdings du groupe LVMH. En application de cette convention,
la quote‑part des frais communs revenant à la société LVMH
a donné lieu à facturation par Moët Hennessy à LVMH d’un
montant de 314,1 millions d’euros.
Compte tenu de la nature de l’activité de la Société telle que
décrite en Note 1.1, une part importante des autres achats et
```

**[S7] LVMH | pages 137, 138** (`LVMH-2025-00579`)

```text
Indicateurs relatifs aux ventes et aux charges de maintenance, R&D et location (Opex)
Groupe (environ 2 %). À ce titre, LVMH a appliqué l’exemption
de matérialité sur les Opex.
Les activités principales de LVMH n’étant pas visées à ce stade
par le Règlement, les indicateurs relatifs aux ventes sont présentés
comme étant nuls pour LVMH au titre des exercices 2025 et 2024.
Les tableaux requis par le Règlement sont présentés en Annexes
ci‑après.
Les charges de maintenance des actifs immobiliers, de R&D
et de location (relatives aux contrats court terme), soit environ
1 427 millions d’euros au titre de l’exercice 2025, représentent
une part non significative des charges opérationnelles totales du
135
Document d’enregistrement universel 2025
Rapport de durabilité
Environnement
Tableau 1 – Synthèse
Part du chiffre d’affaires, des dépenses Capex et Opex issue des produits ou services associés à des activités économiques
alignées sur la taxonomie – Informations pour l’année 2025
Année de reporting
2025
Les données relatives aux dépenses de Recherche et développement non capitalisées et aux contrats de location à court terme sont
issues du reporting financier consolidé 2025. La donnée relative aux dépenses d’entretien quotidien des actifs n’étant pas disponible
dans le reporting financier consolidé, elle a été extrapolée sur la base de l’analyse menée pour l’année 2021 sur un échantillon des
principales Maisons.
Tableau 2 – CAPEX
Part des dépenses CapEx issue des produits ou services associés à des activités économiques alignées
sur la taxonomie – Informations pour l’année 2025
KPI
CapEx
Année de reporting
2025
136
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

**[S10] LVMH | pages 430, 431** (`LVMH-2025-01893`)

```text
Cet engagement inclut les effets de la cristallisation des droits
au titre des régimes de retraites complémentaires vis‑à‑vis des
membres du Comité exécutif et de cadres dirigeants du Groupe,
suite à l’entrée en vigueur de la Loi Pacte et de l’ordonnance du
3 juillet 2019.
Le taux d’actualisation retenu dans l’estimation de cet engagement
est de 3,65 %.
Au 31 décembre 2025, les actifs de couverture nets d’engagement,
non comptabilisés, déterminés selon les mêmes principes que
ceux utilisés pour les comptes consolidés du groupe LVMH, sont
de 21,4 millions d’euros.
Les versements effectués en couverture de cet engagement, soit
3 millions d’euros en 2025 (3 millions d’euros en 2024), sont
comptabilisés dans la rubrique Autres achats et charges externes.
7.3
Effectif moyen
L’effectif moyen de la Société pour 2025 est de 28 personnes (2024 : 28).
428
Document d’enregistrement universel 2025
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
8.
RÉSULTAT FINANCIER
8.1
Gestion des filiales et participations
Le résultat provenant de la gestion des filiales et participations s’analyse de la façon suivante :
Concernant la variation des dépréciations et provisions, voir également Note 17.
8.2
Coût de la dette financière nette
Le coût de la dette financière nette, y compris effet des instruments de couverture de taux, s’analyse de la façon suivante :
8.3
Résultat de change
Le résultat de change est constitué des éléments suivants :
Sur la variation des provisions, voir également Note 17.
Le résultat de change est principalement constitué des pertes et gains générés par les encours d’emprunts en devises ainsi que par les
```

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-08#1 : p130 : « …et aux impacts financiers des services circulaires sont en cours d’étude. Les revenus associés aux réparations et services de recharge sont estimés à plus de 500 millions d’euros en 2025. 128 Document d’enregistrement universel 2025 |Gestion des métriques liées à|la longévité accrue des produits| |---|---| |**Nom et des… »

### Correctness

- [ ] oui [ ] non — [lvmh-08#1] (requis) Revenus des réparations et services de recharge estimés à plus de 500 millions d'euros — valeur : 500 M€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le montant estimé de plus de 500 millions d'euros pour 2025, conformément aux extraits.

### Faithfulness

- [ ] oui [ ] non — « Les revenus associés aux réparations et services de recharge sont estimés à plus de 500 millions d’euros en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Les revenus associés aux réparations et services de recharge sont estimés à plus de 500 millions d’euros en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → **inutile**
- [ ] oui [ ] non — affirmation 1, citation [S3] → **inutile**

## 8. saf-16 (réponse correcte, Safran)

**Question** : Sur quel montant d'achats pilotés reposent les indicateurs achats de Safran ?

**Statut** `answer`. **Réponse** : Les indicateurs achats de Safran reposent sur des achats pilotés d'un montant de 15,4 milliards d'euros.

1. Les indicateurs achats sont fondés sur les achats pilotés par Safran, soit 15,4 milliards d'euros. [sources : S1]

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

**[S7] Safran | pages 284, 285** (`Safran-2025-01039`)

```text
à vendre et à acheter des actions de la Société dans le respect
des dispositions législatives et réglementaires en vigueur.
Tableau de mouvements de l’exercice sur les actions propres
Évolution en nombre
282
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Valeurs mobilières|Autres immobilisations|
|---|---|---|
||**de placement**|** financières**|
|**Au 1er janvier 2025**|**2 420 426**|**4 437 041**|
|Achat dans le cadre du contrat de liquidité ODDO BHF||3 304 672|
|Cession dans le cadre du contrat de liquidité ODDO BHF||(3 304 454)|
|Achats pour allocation ou cession à des salariés ou mandataires sociaux|||
|Achat pour affectation en actions propres en voie d’annulation||5 057 961|
|Livraison au titre des plans d'actions de performance / plan actions gratuites<br>sans conditions de performance|(1 398 992)||
|Cession au titre de l'exercice de droit de conversion sur OCEANE||(3 798 287)|
|Annulation actions propres autodétenues traduite en diminution du capital|||
|et autres réserves||(5 287 961)|
|Actions reclassées|311 300|(311 300)|
|**AU 31 DÉCEMBRE 2025**|**1 332 734**|**97 672**|
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
Évolution en valeur
NOTE 7
```

**[S8] Safran | pages 436** (`Safran-2025-01652`)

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

**[S9] Safran | pages 345, 346** (`Safran-2025-01229`)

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

**[S10] Safran | pages 391, 392** (`Safran-2025-01437`)

```text
départ de l’Union européenne, ainsi que via l’achat de carburants
d’aviation durables auprès d’Air France-KLM.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
389
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Environnement
POURCENTAGE DES ÉMISSIONS DU SCOPE 3 INCLUSES DANS LE REPORTING CALCULÉES À PARTIR
DE DONNÉES PRIMAIRES
390
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Catégorie du GHG|Col2|Pourcentage des émissions du scope 3 calculées|
|---|---|---|
|**_Protocol_**|**Application pour Safran**|**à partir de données primaires**|
|**1. Achats de biens**<br>**et services**|Ces émissions concernent les achats externes<br>de Safran SA et ses principales filiales consolidées.|Les calculs sont réalisés sur une base de 90 %<br>des achats comptabilisés par le Groupe|
||Les achats dits intragroupes et de partenariats sont|au 31 décembre 2025 sur les natures|
||hors périmètre. Par ailleurs, en sont écartés les achats|d’achat correspondantes.|
||d’énergie (gaz, électricité, kérosène) ainsi que<br>les achats de fret dont les émissions sont<br>respectivement intégrées dans les scopes 1 et 2,|Calcul des émissions : 100 % issues de données<br>secondaires (monétaires)|
```

</details>

**Preuves de référence** (pages du PDF) :

- saf-16#1 : p443 : « …aiement dans les délais de paiement standard des fournisseurs et sous-traitants. (1) Les indicateurs achats sont fondés sur les achats pilotés par Safran, soit 15,4 milliards d’euros et non pas sur l’ensemble des achats du Groupe comprenant également les achats liés à l’administration et aux partenaires. (2) Ce volume d’ac… »

### Correctness

- [ ] oui [ ] non — [saf-16#1] (requis) Indicateurs achats fondés sur 15,4 milliards d'euros d'achats pilotés — valeur : 15,4 Md€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le montant de 15,4 milliards d'euros pour les achats pilotés servant de base aux indicateurs achats en 2025.

### Faithfulness

- [ ] oui [ ] non — « Les indicateurs achats de Safran reposent sur des achats pilotés d'un montant de 15,4 milliards d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Les indicateurs achats sont fondés sur les achats pilotés par Safran, soit 15,4 milliards d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 9. u-bnp-17 (réponse partielle, BNP Paribas)

**Question** : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?

**Statut** `partial`. **Réponse** : Résultat net part du Groupe de BNP Paribas en 2025 : 12 225 millions d'euros

1. Résultat net part du Groupe de BNP Paribas en 2025 : 12 225 millions d'euros [sources : S1, S2]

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

**[S2] BNP Paribas | pages 154, 155** (`BNP_Paribas-2025-00639`)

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

**[S3] BNP Paribas | pages 29, 30** (`BNP_Paribas-2025-00099`)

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

**[S4] BNP Paribas | pages 153, 154** (`BNP_Paribas-2025-00634`)

```text
|**3.9**|**Indicateurs alternatifs de performance – Article 223**‑**1 du Règlement**<br>**Général de l’AMF**|**182**|
||Note méthodologique – Analyse comparative à périmètre et change||
||constants|184|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats consolidés de BNP Paribas
3.1
Résultats consolidés de BNP Paribas
575/2013, du passage de l’allocation des fonds propres normalisés
de 11% à 12% des actifs pondérés et du reclassement de données de
résultat et d’activité du périmètre non stratégique de Personal
Finance dans Autres Activités.
La section inclut, la recomposition publiée le 28 mars 2025 des
séries trimestrielles de l’année 2024 pour tenir compte notamment
de la  transposition en droit de l’Union européenne de la finalisation
de Bâle 3 (Bâle 4) par le règlement (EU) 2024/1623 du Parlement
Européen et du Conseil du 31 mai 2024 amendant le règlement (EU)
DES RÉSULTATS SOLIDES
Pour l’ensemble de l’année 2025, le PNB s’élève à 51 223 millions
d’euros, en hausse de 4,9 % par rapport à 2024 (ci‑après 2024).
Le PNB de CIB (18   997   millions d’euros) augmente de 5,6   % par
rapport à 2024, soutenu par la progression des revenus de Global
Markets (+ 9,1 %/2024) et de Securities Services (+ 8,1 %/2024).
e
Les frais de gestion du Groupe s’élèvent à 31 374 millions d’euros, en
```

**[S5] BNP Paribas | pages 8** (`BNP_Paribas-2025-00013`)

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

**[S6] BNP Paribas | pages 656, 657** (`BNP_Paribas-2025-02845`)

```text
|**RÉSULTAT NET**|**10** **254**|**9** **560**|
INFORMATIONS SUR LES COMPTES SOCIAUX AU 31 DÉCEMBRE 2025
États financiers de BNP Paribas SA
BILAN AU 31 DÉCEMBRE 2025
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
655
|En millions d’euros, au|Notes 31 décembre 2025|31 décembre 2024|
|---|---|---|
|ACTIF|||
|Caisse, banques centrales|158 650|142 855|
|Effets publics et valeurs assimilées|3.c<br>197 360|172 478|
|Créances sur les établissements de crédit|3.a<br>286 131|280 623|
|Opérations avec la clientèle|3.b<br>629 960|608 500|
|Obligations et autres titres à revenu fixe|3.c<br>204 242|176 215|
|Actions et autres titres à revenu variable|3.c<br>3 770|3 210|
|Participations et autres titres détenus à long terme|3.c<br>4 369|3 920|
|Parts dans les entreprises liées|3.c<br>57 661|50 804|
|Immobilisations incorporelles|3.j<br>2 744|2 646|
|Immobilisations corporelles|3.j<br>2 227|2 087|
|Actions propres|3.d<br>1 188|38|
|Autres actifs|3.h<br>225 392|208 536|
```

**[S7] BNP Paribas | pages 29, 30** (`BNP_Paribas-2025-00100`)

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

**[S8] BNP Paribas | pages 249, 250** (`BNP_Paribas-2025-01015`)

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

**[S9] BNP Paribas | pages 204, 205** (`BNP_Paribas-2025-00822`)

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

**[S10] BNP Paribas | pages 656** (`BNP_Paribas-2025-02843`)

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

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-17#1 : p203 : « …ment d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS 201 |En millions d’euros Exercice 2025|Exercice 2024| |---|---| |Résultat net<br>12 858|12 187| |Variations d’actifs et passifs comptabilisées directement en capitaux propres<br>(1 939)|945| |Éléments pouvant être rapportés au résultat<br>(2 131)|… »
- u-bnp-17#2 : p155 : « …oupe s’établit ainsi à 17 065 millions d’euros, en hausse de 5,4 % par rapport à 2024 (16 188 millions d’euros) et le résultat net part du Groupe à 12 225 millions d’euros (+ 4.6 %/2024), en ligne avec l’objectif fixé (supérieur à 12 200 millions d’euros). Au 31 décembre 2025, la rentabilité des fonds propres… »
- u-bnp-17#3 : p657 : « …**1** **697** **742**| |CAPITAUX PROPRES|6.b|| |Capital souscrit|2 234|2 262| |Prime d’émission|15 494|16 547| |Réserves|59 930|58 681| |Résultat de l’exercice|10 254|9 560| |**TOTAL CAPITAUX PROPRES**|**87** **912**|**87** **050**| |**TOTAL PASSIF**|**1** **901** **036**|**1** **784** **792**| |**HORS‑BILAN**<br>ENGAGEMENTS… »

### Correctness

- [ ] oui [ ] non — [u-bnp-17#1] (requis) Résultat net consolidé total de 12 858 M€ — valeur : 12858 M€ — période : 2025 → **absent**, contexte : oui — La réponse ne mentionne pas le résultat net consolidé total.
- [ ] oui [ ] non — [u-bnp-17#2] (requis) Résultat net part du Groupe de 12 225 M€ — valeur : 12225 M€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le résultat net part du Groupe de 12 225 millions d'euros.
- [ ] oui [ ] non — [u-bnp-17#3] (requis) Résultat net des comptes sociaux de BNP Paribas SA de 10 254 M€ — valeur : 10254 M€ — période : 2025 → **absent**, contexte : oui — La réponse ne mentionne pas le résultat net des comptes sociaux de BNP Paribas SA.

### Faithfulness

- [ ] oui [ ] non — « Le résultat net part du Groupe de BNP Paribas en 2025 est de 12 225 millions d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Résultat net part du Groupe de BNP Paribas en 2025 : 12 225 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

## 10. u-lvmh-18 (réponse partielle, LVMH)

**Question** : Quel est le chiffre d'affaires par salarié des activités Mode et Maroquinerie et Distribution sélective en 2025, en utilisant les effectifs au 31 décembre ?

**Statut** `partial`. **Réponse** : Effectif total au 31 décembre 2025 pour Mode et Maroquinerie : 72 795 Effectif total au 31 décembre 2025 pour Distribution sélective : 59 416 Ventes (chiffre d'affaires) pour Mode et Maroquinerie en 2025 : 37 770 millions d'euros Ventes (chiffre d'affaires) pour Distribution sélective en 2025 : 18 348 millions d'euros Chiffre d'affaires par salarié en 2025 pour Mode et Maroquinerie : 37770/72795 = 0,518854 millions d'euros Chiffre d'affaires par salarié en 2025 pour Distribution sélective : 18348/59416 = 0,308806 millions d'euros

1. Effectif total au 31 décembre 2025 pour Mode et Maroquinerie : 72 795 [sources : S1]
2. Effectif total au 31 décembre 2025 pour Distribution sélective : 59 416 [sources : S1]
3. Ventes (chiffre d'affaires) pour Mode et Maroquinerie en 2025 : 37 770 millions d'euros [sources : S10]
4. Ventes (chiffre d'affaires) pour Distribution sélective en 2025 : 18 348 millions d'euros [sources : S10]
5. Chiffre d'affaires par salarié en 2025 pour Mode et Maroquinerie : 37770/72795 = 0,518854 millions d'euros [sources : S1, S10]
6. Chiffre d'affaires par salarié en 2025 pour Distribution sélective : 18348/59416 = 0,308806 millions d'euros [sources : S1, S10]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 145** (`LVMH-2025-00603`)

```text
|Effectif total au 31 décembre (a)|2025|%|2024|%|
|---|---|---|---|---|
|Vins et Spiritueux|8 697|4 %|8 880|4 %|
|Mode et Maroquinerie|72 795|35 %|74 401|35 %|
|Parfums et Cosmétiques|32 505|15 %|33 189|15 %|
|Montres et Joaillerie|27 809|13 %|28 072|13 %|
|Distribution sélective|59 416|28 %|60 648|28 %|
|Autres activités|10 329|5 %|10 447|5 %|
|**Total**|**211 552**|**100 %**|**215 637**|**100 %**|
|Effectif total au 31 décembre (a)|2025|%|2024|%|
|---|---|---|---|---|
|Cadres|50 137|24 %|49 357|23 %|
|Techniciens, responsables d’équipe|16 720|8 %|17 133|8 %|
|Employés administratifs, personnel de vente|111 818|53 %|114 576|53 %|
|Personnel de production|32 877|16 %|34 571|16 %|
|**Total**|**211 552**|**100 %**|**215 637**|**100 %**|
```

**[S2] LVMH | pages 145** (`LVMH-2025-00602`)

```text
(a) Effectif total CDI, CDD et CHNG, hors contrats d’apprentissage et de professionnalisation. En incluant les contrats d’apprentissage et de professionnalisation, la part de la France en
2025 s’élève à 20 %, celle des États-Unis reste à 20 %.
143
Document d’enregistrement universel 2025
|Effectif total au 31 décembre (a)|2025|%|2024|%|
|---|---|---|---|---|
|Vins et Spiritueux|8 697|4 %|8 880|4 %|
|Mode et Maroquinerie|72 795|35 %|74 401|35 %|
|Parfums et Cosmétiques|32 505|15 %|33 189|15 %|
|Montres et Joaillerie|27 809|13 %|28 072|13 %|
|Distribution sélective|59 416|28 %|60 648|28 %|
|Autres activités|10 329|5 %|10 447|5 %|
|**Total**|**211 552**|**100 %**|**215 637**|**100 %**|
```

**[S3] LVMH | pages 391** (`LVMH-2025-01608`)

```text
par les groupes Mode et Maroquinerie et Distribution sélective
est de 6 283 (6 307 en 2024, 6 097 en 2023).
Les charges de personnel sont constituées des éléments suivants :
(a) Voir Note 30.
(b) Voir Note 17.5.
La répartition par catégorie professionnelle de l’effectif moyen de 2025 en équivalent temps plein s’établit ainsi :
389
Document d’enregistrement universel 2025
|(en millions d’euros)<br>Ventes réalisées par les marques et enseignes|2025<br>80 139|2024<br>84 046|2023<br>85 538|
|---|---|---|---|
|Royalties et revenus de licences|139|131|157|
|Revenus des immeubles locatifs|33|30|24|
|Autres revenus|496|475|434|
|**Total**|**80 807**|**84 683**|**86 153**|
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Frais de publicité et de promotion|9 214|9 762|10 221|
|Charges de personnel|15 218|15 361|14 349|
```

**[S4] LVMH | pages 126** (`LVMH-2025-00514`)

```text
|(en tonnes)|2025|2025<br>pro‑forma (a)|2024|Évolution (b)<br>(en %)|
|---|---|---|---|---|
|Vins et Spiritueux|157 146|157 146|186 971|(16)(c)|
|Mode et Maroquinerie|23 713|23 713|23 606|-|
|Parfums et Cosmétiques|26 634|26 634|34 695|(23)(c)|
|Montres et Joaillerie|3 616|3 616|2 905|(24)(c)|
|Distribution sélective|12 672|12 672|13 769|(8)|
|Autres activités|14|14|-|-|
|**Total**|**223 795**|**223 795**|**261 946**|**(15)**|
```

**[S5] LVMH | pages 390, 391** (`LVMH-2025-01607`)

```text
|Quatrième trimestre|1 912|11 257|2 250|2 951|5 454|476|(352)|23 948|
|**Total 2023**|**6 602**|**42 169**|**8 271**|**10 902**|**17 885**|**1 820**|**(1 496)**|**86 153**|
États financiers
Annexe aux comptes consolidés
25. VENTES ET CHARGES PAR NATURE
25.1
Analyse des ventes
Les ventes sont constituées des éléments suivants :
en 2024, 77 % en 2023), soit 63 085 millions d’euros en 2025
(65 733 millions d’euros en 2024, 66 416 millions d’euros en 2023).
La part des ventes réalisées par le Groupe dans ses propres
boutiques, y compris les ventes réalisées via les sites de
e‑commerce, représente environ 78 % des ventes en 2025 (78 %
25.2
Charges par nature
Le résultat opérationnel courant inclut notamment les charges suivantes :
Voir également Note 7 concernant le détail des charges liées aux
contrats de location.
Les frais de publicité et de promotion sont principalement
constitués du coût des campagnes médias et des frais de publicité
sur les lieux de vente ; ils intègrent également les frais du personnel
dédié à cette fonction. Au 31 décembre 2025, le nombre de
magasins exploités par le Groupe dans le monde, en particulier
par les groupes Mode et Maroquinerie et Distribution sélective
est de 6 283 (6 307 en 2024, 6 097 en 2023).
Les charges de personnel sont constituées des éléments suivants :
(a) Voir Note 30.
(b) Voir Note 17.5.
```

**[S6] LVMH | pages 321, 322** (`LVMH-2025-01305`)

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

**[S7] LVMH | pages 321, 322** (`LVMH-2025-01306`)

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

**[S8] LVMH | pages 355, 356** (`LVMH-2025-01430`)

```text
|Effets des variations de change|447|132|21|4|604|
|Reclassements|-|-|295|(272)|22|
|**Au 31 décembre 2024**|**21 855**|**2 467**|**1 230**|**728**|**26 280**|
|(en millions d’euros)|Col2|Col3|2025|2024|2023|
|---|---|---|---|---|---|
||**Brut**|**Amortissements**<br>**et dépréciations**|**Net**|**Net**|**Net**|
|Vins et Spiritueux|1 487|(123)|1 365|1 454|1 402|
|Mode et Maroquinerie|8 830|(316)|8 514|8 518|8 704|
|Parfums et Cosmétiques|684|(67)|617|629|631|
|Montres et Joaillerie|10 174|(106)|10 068|10 864|10 458|
|Distribution sélective|265|(1)|265|2 467|2 336|
|Autres activités|563|(173)|390|390|290|
|**Total**|**22 004**|**(785)**|**21 218**|**24 322**|**23 821**|
États financiers
Annexe aux comptes consolidés
4.
ÉCARTS D’ACQUISITION
Les variations sur les exercices présentés du solde net des écarts d’acquisition s’analysent de la façon suivante :
```

**[S9] LVMH | pages 322** (`LVMH-2025-01308`)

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

**[S10] LVMH | pages 4** (`LVMH-2025-00006`)

```text
Réseau de boutiques par zone géographique
(en nombre, au 31 décembre 2025)
1 255
Europe (a)
6 283
6 307
6 097
1 905
Asie (b)
1 232
États-Unis
539
France
520
Japon
832
Autres marchés
2023
2024
2025
(a) Hors France. (b) Hors Japon.
2
Document d’enregistrement universel 2025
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

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-18#1 : p4 : « …2024|Variation 2025‑2024<br>Publiée Organique (a)|Col5|2023| |---|---|---|---|---|---| |Vins et Spiritueux|5 358|5 862|- 9 %|- 5 %|6 602| |Mode et Maroquinerie|37 770|41 060|- 8 %|- 5 %|42 169| |Parfums et Cosmétiques|8 174|8 418|- 3 %|0 %|8 271| |Montres et Joaillerie|10 486|10 577|- 1 %|3 %|10 902| |Distribution sélective|… » ; p145 : « …istrement universel 2025 |Effectif total au 31 décembre (a)|2025|%|2024|%| |---|---|---|---|---| |Vins et Spiritueux|8 697|4 %|8 880|4 %| |Mode et Maroquinerie|72 795|35 %|74 401|35 %| |Parfums et Cosmétiques|32 505|15 %|33 189|15 %| |Montres et Joaillerie|27 809|13 %|28 072|13 %| |Distribution sélective|59 416|28 %|60 648|2… »
- u-lvmh-18#2 : p4 : « …|41 060|- 8 %|- 5 %|42 169| |Parfums et Cosmétiques|8 174|8 418|- 3 %|0 %|8 271| |Montres et Joaillerie|10 486|10 577|- 1 %|3 %|10 902| |Distribution sélective|18 348|18 262|0 %|4 %|17 885| |Autres activités et éliminations|671|504|-|-|324| |**Total**|**80 807**|**84 683**|**- 5 %**|**- 1 %**|**86 153**| |Résultat opérationn… » ; p145 : « …Maroquinerie|72 795|35 %|74 401|35 %| |Parfums et Cosmétiques|32 505|15 %|33 189|15 %| |Montres et Joaillerie|27 809|13 %|28 072|13 %| |Distribution sélective|59 416|28 %|60 648|28 %| |Autres activités|10 329|5 %|10 447|5 %| |**Total**|**211 552**|**100 %**|**215 637**|**100 %**| |Effectif total au 31 décembre (a)|2025|%|20… »

### Correctness

- [ ] oui [ ] non — [u-lvmh-18#1] (requis) Chiffre d'affaires par salarié, Mode et Maroquinerie — calcul : a / b * 1000 = 518,9 k€ par salarié avec a = 37770 M€ (ventes), b = 72795 salariés (effectif au 31/12) ; tolérance ±max(0.05 ; 1%) — période : 2025 ; périmètre : Mode et Maroquinerie → **correct**, contexte : oui — Le calcul 37770 / 72795 donne environ 0,51885 M€, soit 518,9 k€, ce qui est conforme au fait de référence.
- [ ] oui [ ] non — [u-lvmh-18#2] (requis) Chiffre d'affaires par salarié, Distribution sélective — calcul : a / b * 1000 = 308,8 k€ par salarié avec a = 18348 M€ (ventes), b = 59416 salariés (effectif au 31/12) ; tolérance ±max(0.05 ; 1%) — période : 2025 ; périmètre : Distribution sélective → **correct**, contexte : oui — Le calcul 18348 / 59416 donne environ 0,3088 M€, soit 308,8 k€, ce qui est conforme au fait de référence.

### Faithfulness

- [ ] oui [ ] non — « Effectif total au 31 décembre 2025 pour Mode et Maroquinerie : 72 795 » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Effectif total au 31 décembre 2025 pour Distribution sélective : 59 416 » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Ventes (chiffre d'affaires) pour Mode et Maroquinerie en 2025 : 37 770 millions d'euros » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Ventes (chiffre d'affaires) pour Distribution sélective en 2025 : 18 348 millions d'euros » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Chiffre d'affaires par salarié en 2025 pour Mode et Maroquinerie : 37770/72795 = 0,518854 millions d'euros » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Chiffre d'affaires par salarié en 2025 pour Distribution sélective : 18348/59416 = 0,308806 millions d'euros » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Effectif total au 31 décembre 2025 pour Mode et Maroquinerie : 72 795 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Effectif total au 31 décembre 2025 pour Distribution sélective : 59 416 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « Ventes (chiffre d'affaires) pour Mode et Maroquinerie en 2025 : 37 770 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S10] → utile
- [ ] oui [ ] non — affirmation 4 « Ventes (chiffre d'affaires) pour Distribution sélective en 2025 : 18 348 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S10] → utile
- [ ] oui [ ] non — affirmation 5 « Chiffre d'affaires par salarié en 2025 pour Mode et Maroquinerie : 37770/72795 = 0,518854 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S1] → utile
- [ ] oui [ ] non — affirmation 5, citation [S10] → utile
- [ ] oui [ ] non — affirmation 6 « Chiffre d'affaires par salarié en 2025 pour Distribution sélective : 18348/59416 = 0,308806 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 6, citation [S1] → utile
- [ ] oui [ ] non — affirmation 6, citation [S10] → utile

## 11. u-saf-15 (réponse partielle, Safran)

**Question** : Pour quelles raisons la biodiversité n'a-t-elle pas été considérée comme un enjeu matériel au sens de la CSRD ?

**Statut** `partial`. **Réponse** : Pour Safran, les résultats de la matérialité d'impact et de la matérialité financière ont fait ressortir des niveaux de dépendance et d'impact considérés comme « modérés », ce qui a conduit à conclure à la non-matérialité du sujet biodiversité au sens de la CSRD. Pour Schneider Electric, les consultations effectuées en 2024 auprès de représentants des parties prenantes ont confirmé la non-matérialité de ces enjeux. Pour BNP Paribas, les extraits n'expliquent pas les raisons de la non-matérialité de l'indicateur biodiversité, et TotalEnergies considère au contraire des impacts et risques matériels en lien avec la biodiversité.

1. Pour Safran, les résultats de la matérialité d’impact comme de la matérialité financière ont fait ressortir des niveaux de dépendance et d’impact considérés comme « modérés » et ont conduit à la conclusion de la non-matérialité du sujet biodiversité pour le Groupe au sens de la CSRD. [sources : S1]
2. Pour Schneider Electric, les consultations effectuées en 2024 auprès de représentants des parties prenantes ont confirmé la non-matérialité des enjeux liés à la biodiversité et aux écosystèmes. [sources : S3]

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

**[S2] BNP Paribas | pages 715, 716** (`BNP_Paribas-2025-03068`)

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

**[S3] Schneider Electric | pages 116** (`Schneider_Electric-2025-00362`)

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

**[S5] Schneider Electric | pages 116** (`Schneider_Electric-2025-00361`)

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

**[S6] TotalEnergies | pages 293, 294** (`TotalEnergies-2025-01435`)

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

**[S7] TotalEnergies | pages 359** (`TotalEnergies-2025-01802`)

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

**[S8] TotalEnergies | pages 359, 360** (`TotalEnergies-2025-01806`)

```text
|9|EP BLOCKS K1A (offshore)|Pays-Bas|Opéré|UICN IV « Klaver Bank »/non|Nuisance|PAB|
|10|RC Jetée de la raffinerie de Zeeland<br>(onshore)|Pays-Bas|Opéré|UICN IV « Westerschelde & Saeftinghe »/non|Nuisance|PAB|
|11|EP Site pétrolier ADNOC, Block 1<br>(onshore)|Émirats arabes<br>unis|Non<br>opéré|UICN IV « Al Ghada protected area »/NC|Sol|NC|
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
C. Politiques relatives à la biodiversité
et aux écosystèmes (E4-2)
zone UICN I ou II ou une zone Ramsar, l’axe 2 de cette ambition
biodiversité prévoit de mettre en œuvre les mesures pour générer un
impact positif (gain) net sur la biodiversité attesté par une institution
tierce. Le plan d’action est mis en œuvre, au plus tard, au démarrage du
site.
En outre, la Compagnie applique une politique « zéro déforestation
nette » pour ses nouveaux projets sur des nouveaux sites dont la
décision d’investissement est postérieure à 2022.
La politique de TotalEnergies en vue de gérer ses impacts et risques
matériels liés à la biodiversité et aux écosystèmes dans ses sites et
projets opérés repose sur l’application de la séquence Éviter - Réduire/
Restaurer - Compenser (ERC). Elle s’inscrit dans le cadre d’une ambition
```

**[S9] TotalEnergies | pages 325, 326** (`TotalEnergies-2025-01601`)

```text
La liste des 12 sites matériels pour la biodiversité (opérés et non opérés)
identifiés par TotalEnergies est présentée dans le tableau « Liste des
sites matériels pour la biodiversité (opérés et non opérés) » au point
5.2.2.4 B.
(1) Les zones du patrimoine mondial naturel de l’UNESCO, les zones humides de la convention Ramsar et les zones protégées de catégorie UICN I à IV.
TotalEnergies — Document d’enregistrement universel 2025 325
|Activité|Nom du site|Bassin versant|
|---|---|---|
|Raffinage et pétrochimie|Plateforme d’Anvers|Scheldt, Belgique|
|Raffinage et pétrochimie|Plateforme de Normandie|Seine, France|
|Pétrochimie|Usine de Feluy|Sambre, Belgique|
|Raffinage|Raffinerie de Leuna|Elbe River, Allemagne|
|Bioraffinage|Plateforme de Grandpuits|Seine, France|
|Bioraffinage|Plateforme de La Mède|Rhône, France|
|Centrale à gaz|CCGT Pont-sur-Sambre|Maas/Sambre, France|
|Centrale à gaz|CCGT Marchienne|Maas/Sambre, Belgique|
|Centrale à gaz|CCGT Castejon|Ebro, Espagne|
|Centrale à gaz|CCGT Colorado Bend|Gulf Coast, États-Unis|
|Production de gaz|Secteur Barnett|Gulf Coast, États-Unis|
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
B. Exigences de publication au titre des ESRS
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

- [ ] oui [ ] non — [u-saf-15#1] (requis) Analyse de double matérialité : dépendances et impacts jugés « modérés » → **correct**, contexte : oui — La réponse mentionne explicitement que les niveaux de dépendance et d'impact ont été jugés modérés, menant à la non-matérialité.
- [ ] oui [ ] non — [u-saf-15#2] (requis) Consultation des parties prenantes internes et externes, et analyses spécifiques → **absent**, contexte : oui — La réponse n'évoque pas la consultation des parties prenantes pour Safran, contrairement à ce qui est demandé.
- [ ] oui [ ] non — [u-saf-15#3] (optionnel) Le sujet reste suivi par le Groupe → **absent**, contexte : oui — La réponse ne mentionne pas que le sujet reste suivi par le Groupe.
- [ ] oui [ ] non — affirmation supplémentaire « Pour Schneider Electric, les consultations effectuées en 2024 auprès de représentants des parties prenantes ont confirmé la non-matérialité de ces enjeux. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Pour BNP Paribas, les extraits n'expliquent pas les raisons de la non-matérialité de l'indicateur biodiversité. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « TotalEnergies considère au contraire des impacts et risques matériels en lien avec la biodiversité. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Pour Safran, les résultats de la matérialité d’impact comme de la matérialité financière ont fait ressortir des niveaux de dépendance et d’impact considérés comme « modérés » et ont conduit à la conclusion de la non-matérialité du sujet biodiversité pour le Groupe au sens de la CSRD. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour Schneider Electric, les consultations effectuées en 2024 auprès de représentants des parties prenantes ont confirmé la non-matérialité des enjeux liés à la biodiversité et aux écosystèmes. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Pour Safran, les résultats de la matérialité d’impact comme de la matérialité financière ont fait ressortir des niveaux de dépendance et d’impact considérés comme « modérés » et ont conduit à la conclusion de la non-matérialité du sujet biodiversité pour le Groupe au sens de la CSRD. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Pour Schneider Electric, les consultations effectuées en 2024 auprès de représentants des parties prenantes ont confirmé la non-matérialité des enjeux liés à la biodiversité et aux écosystèmes. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile

## 12. u-sch-16 (réponse partielle, Schneider Electric)

**Question** : Parmi les quatre marchés finaux de Schneider Electric, lequel présente les meilleures perspectives de croissance à horizon 2030, et quels investissements technologiques permettent au Groupe de se positionner sur ce marché ?

**Statut** `partial`. **Réponse** : Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures. Les marchés finaux que le Groupe sert demeurent dans une phase de croissance accélérée avec un marché adressable devant croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030. Les marchés finaux demeurent dans une phase de croissance accélérée sous l'effet de trois grandes tendances, avec un marché adressable ou potentiel qui devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030, pour dépasser environ 600 milliards d'euros d'ici à 2030.

1. Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures. [sources : S1]
2. Les marchés finaux que le Groupe sert demeurent dans une phase de croissance accélérée avec un marché adressable devant croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030. [sources : S2]
3. Les marchés finaux demeurent dans une phase de croissance accélérée sous l'effet de trois grandes tendances, avec un marché adressable ou potentiel qui devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030, pour dépasser environ 600 milliards d'euros d'ici à 2030. [sources : S2, S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 102** (`Schneider_Electric-2025-00297`)

```text
à la fois des entreprises matures opérant à l'échelle mondiale, des
petites et moyennes entreprises desservant des marchés locaux
ou de niche, certaines réalisant des assemblages simples, et
d'autres des activités de fabrication complexes.
Schneider Electric propose un portefeuille de solutions au service
d’un avenir durable, avec une expertise en matière d’électrification,
d’automatismes et de digitalisation. Il opère sur quatre marchés
finaux : Centres de données et Réseaux, Bâtiments, Industries,
Infrastructures. Fort de ses 159 844 collaborateurs, le Groupe aide
ses clients à gagner en efficacité et en durabilité. En 2025, le
chiffre d’affaires a atteint 40,152 milliards d’euros.
Les activités clés du Groupe sont structurées autour de ses deux
activités principales : la Gestion de l’Energie et les Automatismes
Industriels, chacune d’entre elles disposant d’actifs sur de
nombreux sites à travers le monde.
Pour en savoir plus sur le modèle économique de
Schneider Electric, consultez le Rapport intégré, en
page 10.
Schneider Electric produit ses solutions et les livre soit directement
aux utilisateurs finaux, soit par l’intermédiaire de distributeurs et
d’autres partenaires en aval, tels que les tableautiers et les
intégrateurs de systèmes. Dans de nombreux cas, les produits et
services sont combinés au sein de systèmes impliquant des
parties supplémentaires avant leur mise en service. Schneider
Electric mène à bien ces projets selon deux approches : soit en
vendant les composants à des partenaires de distribution qui se
chargent de construire et de livrer le système, soit en construisant
le système directement pour le client final, ce qui implique
fréquemment l’intervention de sous-traitants.
```

**[S2] Schneider Electric | pages 8, 9** (`Schneider_Electric-2025-00013`)

```text
infrastructures cloud, créant à la fois de nouvelles opportunités et une complexité supplémentaire.
1. Nouveau paysage énergétique
2. Digitalisation et IA
3. Monde multipolaire
Reportez-vous au chapitre 1 à la page 51 pour en savoir plus.
Les technologies de l’énergie comme catalyseur pour générer des opportunités
de croissance sur le marché
Les marchés finaux que nous servons demeurent dans une phase de croissance accélérée sous l’effet des trois grandes
tendances. Notre marché adressable devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 %
entre 2025 et 2030, pour dépasser environ 600 milliards d’euros d’ici à 2030.
1. Nouveau paysage énergétique
2. Digitalisation et IA
3. Monde multipolaire
TCAC (CAGR)
Générant plus de
+6 % à +7 %
Estimation du
marché potentiel
> 600 Md€
d’ici à 2030
Électrification,
Automatisation
& Digitalisation
Sur nos quatre marchés finaux
Centres de
Données &
Bâtiments
Industries Infrastructures
Réseaux
8
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
Porter l’Energy Tech vers un nouveau niveau d’intelligence
Fondé sur un modèle résilient, une exposition équilibrée et un leadership solide sur ses marchés, le Groupe concentre sa stratégie autour
de trois piliers : le leadership technologique, la différenciation client et l’excellence opérationnelle, soutenus par deux fondations : l’humain
et le développement durable. Ce cadre renforce la compétitivité, améliore l’efficacité et crée de la valeur à long terme.
Trois piliers stratégiques :
Intelligence de
Compétitivité coûts
```

**[S3] Schneider Electric | pages 64** (`Schneider_Electric-2025-00191`)

```text
Sur nos quatre marchés finaux, nous élaborons des écosystèmes
dans lesquels l’IA, les données et les personnes travaillent
ensemble pour promouvoir l’efficacité, la résilience et le
développement durable. Examinons de plus près nos marchés
finaux et nos segments de clientèles, avec des exemples concrets
qui montrent comment Schneider Electric a été un partenaire clé
dans chaque cas.
Marché final
Infrastructures physiques pour soutenir les centres de données et les technologies de l’information.
Ce marché comprend : les solutions intégrées préfabriquées, les alimentations sans coupure, les
solutions de refroidissement, les racks et les armoires, la protection contre les surtensions, la
surveillance et la gestion à distance, ainsi que toutes les solutions et tous les services de distribution
électrique et d’automatisation des bâtiments.
des centres
de données
et réseaux
Marché final
Bâtiments commerciaux et administratifs qui ne sont liés à aucun processus. Ce marché commence
au point de connexion et comprend les dispositifs, équipements et tous les systèmes, solutions et
services incluant : la distribution électrique et les systèmes de câblage, la communication, la sécurité,
l’énergie critique, la gestion des bâtiments, tant pour les bâtiments neufs que pour les bâtiments
rénovés.
des
bâtiments
Marché final
Tous les clients industriels, tels que les utilisateurs finaux et les fabricants de machines. Ce marché
englobe les appareils, les équipements et l’ensemble des systèmes, services et solutions liés aux
automatismes industriels. Quelques exemples incluent : distribution électrique, automatisation et
contrôle des processus et des machines, communication, sécurité et gestion de la production.
des
industries
```

**[S4] Schneider Electric | pages 63, 64** (`Schneider_Electric-2025-00190`)

```text
En tant qu’entreprise à impact qui place sa culture de l’inclusion au cœur de ses activités, nous pensons que performance et mission vont
de pair. Nos solides résultats financiers nous permettent d’être le moteur du changement. Dans la section suivante, nous vous
expliquerons comment cette stratégie produit des résultats concrets pour nos clients sur tous nos marchés finaux.
« Notre avenir est façonné par les choix que
nous faisons aujourd’hui. En tant que leader
technologique, en nous différenciant pour nos
clients et en promouvant l’excellence opérationnelle
fondée sur une culture de responsabilisation et de
développement durable, nous veillons à ce que
Schneider Electric continue de façonner l’avenir.
Notre communauté stratégique joue un rôle essentiel
pour traduire ces priorités en actions, garantissant
l’alignement et l’impact dans toute l’entreprise. »
Jing Ren
Directrice générale stratégie, marque, communication
(1) des salariés éligibles
63
se.com
Schneider Electric
Chapitre 1 – Stratégie du Groupe
1.5 Marchés finaux
1.5 Marchés finaux
La gamme complète d’offres d’électrification, d’automatisation et
de digitalisation de Schneider Electric s’adresse à quatre marchés
finaux : les centres de données et réseaux, les bâtiments, les
industries et les infrastructures. Ces marchés finaux sont ensuite
subdivisés en un ensemble de segments de marchés clients pour
lesquels nous concevons des solutions sur mesure.
Sur nos quatre marchés finaux, nous élaborons des écosystèmes
dans lesquels l’IA, les données et les personnes travaillent
ensemble pour promouvoir l’efficacité, la résilience et le
développement durable. Examinons de plus près nos marchés
finaux et nos segments de clientèles, avec des exemples concrets
```

**[S5] Schneider Electric | pages 329** (`Schneider_Electric-2025-01433`)

```text
|||À court terme, le Groupe prévoit une accélération de la croissance de ses marchés<br>entre 2025 et 2030 avec une augmentation du taux de croissance annuel<br>composé (TCAC) de la croissance du marché potentiel compris entre +6 %<br>et +7 %.|
||||
|Informations<br> recommandées|Références CDP Corporate et<br>DEU 2025|Brève description (veuillez vous reporter à la réponse au CDP sur le changement climatique et au Document<br>d’Enregistrement Universel pour de plus amples détails)|
|2. a) et 2. b) (suite)||**Réputation :** La confiance des clients peut être inﬂuencée par les actions (ou<br>l’inaction) des entreprises conduites pour atténuer le changement climatique et s’y<br>adapter. Depuis près de 20 ans, Schneider Electric s’efforce de réduire ses<br>émissions de GES, en définissant des cibles ambitieuses tant pour ses opérations<br>que pour les partenaires de sa chaîne de valeur. Le Groupe gère activement ce<br>risque en élaborant et en appliquant des feuilles de route détaillées pour atteindre<br>ses cibles, ainsi qu’en collaborant avec ses parties prenantes. Il veille à protéger la<br>réputation de sa marque par des activités de communication et de marketing<br>précises et transparentes.|
```

**[S6] Schneider Electric | pages 329** (`Schneider_Electric-2025-01432`)

```text
|||**Marché :** La demande croissante d’électrification, ainsi que de solutions et de<br>services d’efficacité représente le plus souvent une opportunité commerciale<br>significative pour Schneider Electric. En outre, le Groupe explore des moyens<br>d’améliorer de bout en bout l’efficacité de l’empreinte environnementale de ses<br>produits grâce à des innovations, telles que les dispositifs de commutation<br>moyenne tension sans gaz SF6. Les marchés peuvent évoluer vers des alternatives<br>plus durables sur le plan environnemental, soutenues par un changement de<br>réglementation ou par les préférences des clients. Il s’agit d’un élément essentiel<br>des objectifs du Groupe en matière d’impact sur le développement durable et de<br>sa stratégie d’écoconception. En 2025, 75 % des revenus du Groupe répondent<br>aux critères de revenus à impact positif de Schneider, c’est-à-dire les revenus<br>provenant d’offres qui apportent à nos clients une efficacité énergétique,<br>climatique ou en matière de ressources, tout en ne générant aucun impact négatif<br>significatif sur l’environnement. Le Groupe a pour objectif de porter ces revenus à<br>impact à 80 % d’ici 2030.|
|||À court terme, le Groupe prévoit une accélération de la croissance de ses marchés<br>entre 2025 et 2030 avec une augmentation du taux de croissance annuel<br>composé (TCAC) de la croissance du marché potentiel compris entre +6 %<br>et +7 %.|
||||
```

**[S7] Schneider Electric | pages 50, 51** (`Schneider_Electric-2025-00157`)

```text
besoins des réseaux, des solutions de mobilité et de l’industrie des semi-conducteurs.
Nouveau paysage
énergétique
Digitalisation et IA
Monde multipolaire
Accélérer
l’électrification, l’automatisation,
et la digitalisation
de nos quatre marchés finaux
Centres de
Bâtiments
Industries
Infrastructures
données
et réseaux
La période actuelle est porteuse à la fois de défis et d’opportunités. Le défi est immense, mais les opportunités sont plus grandes encore.
Nos technologies de l’énergie permettent à nos partenaires, à nos clients et à l’industrie de dépasser la simple adaptation et de prospérer
dans cette nouvelle ère. Schneider Electric ne subit pas le changement, il en prend l’initiative.
50
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
1.2 Grandes tendances
Les prévisions sur l’évolution du monde au cours de la prochaine décennie ne manquent pas.
Schneider* Electric s’est concentré sur les signaux du marché qui sont les plus susceptibles
d’inﬂuencer son environnement opérationnel et ses priorités stratégiques.
Une “grande tendance” correspond à un schéma qui s’exécute sur le long terme et aura un impact significatif sur tous les aspects de la
société et de l’économie mondiale. Dans le contexte de Schneider Electric, nous utilisons une analyse des grandes tendances pour
élaborer nos stratégies globales, d’activités (business unit) et régionales. Elles couvrent un large éventail de facteurs, notamment sur les
enjeux politiques, économiques, sociaux, technologiques, juridiques et environnementaux.
Nouveau paysage
énergétique
Digitalisation et IA
Monde
multipolaire
Les progrès de l’IA, de la
```

**[S8] Schneider Electric | pages 4, 5** (`Schneider_Electric-2025-00008`)

```text
N O S P E R F O R M A N C E S
Présentation de la stratégie
Accélérer l’électrification, l’automatisation et la
digitalisation de nos quatre marchés finaux en
nous appuyant sur nos trois piliers stratégiques :
leadership technologique, différenciation client et
excellence opérationnelle, soutenus par deux
fondations : l’humain et le développement durable.
En savoir plus : p49
2025 a été une année marquante, avec un
chiffre d’affaires record, une croissance de la
marge d’EBITA ajusté malgré un contexte
volatile et la génération de notre cash-ﬂow libre
le plus élevé jamais atteint. Ces résultats
reﬂètent une exécution solide à l’échelle du
Groupe, en particulier au second semestre, tout
en affichant également un score élevé de notre
programme Schneider Sustainability Impact.
Grandes tendances
Trois grandes tendances redessinent aujourd’hui
notre environnement : le nouveau paysage
énergétique, la digitalisation et l’IA, et l’émergence
d’un monde multipolaire.
En savoir plus : p51
EN SAVOIR PLUS P.19
4
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
I N D I C A T E U R S F I N A N C I E R S
N O T R E I M P A C T
Revenus avec un impact positif pour
l’environnement
Chiffre d’affaires
40,2 Md€
+8,9 % organique
Réduction des émissions de CO2
75 %
56 %
+1 % par rapport à 2024
dans les opérations de nos
1 000 principaux fournisseurs
Personnes ayant accès
à une électricité verte
Marge d’EBITA ajusté
18,7 %
+50 pb organique
```

**[S9] Schneider Electric | pages 16** (`Schneider_Electric-2025-00030`)

```text
représente un accélérateur majeur de l’électrification et de la
digitalisation, les deux piliers de notre entreprise.
Le Conseil a également poursuivi le renforcement de sa
composition et de ses compétences, en particulier dans le digital,
les logiciels et la technologie, tout en maintenant des standards
élevés d’indépendance, de diversité et de représentation
internationale. En janvier 2026, il comptait des administrateurs de
11 nationalités, avec une forte majorité de membres indépendants
et une représentation paritaire femmes-hommes.
Positionné à l’intersection entre infrastructures physiques et
intelligence digitale, Schneider Electric a développé depuis plus
de vingt ans des capacités solides pour servir cet environnement.
Grâce à une innovation continue et à des investissements de long
terme, le Groupe a construit une expertise approfondie en
électrification, en automatisation et en technologies digitales – des
Produits aux Solutions et Services – à l’échelle mondiale.
Schneider Electric s’appuie sur un vaste écosystème de
partenaires de confiance pour déployer ces capacités localement,
avec une forte expertise applicative, au service des ambitions
d’innovation et de performance de ses clients.
En regardant vers l’avenir, je suis convaincu que Schneider
Electric aborde cette nouvelle phase avec un positionnement
solide, une organisation robuste et une équipe dirigeante
pleinement préparée à aborder un marché en forte croissance
et riche en opportunités. Le Groupe bénéficie d’une direction
stratégique claire, de capacités différenciées en électrification, en
automatisation et en systèmes digitaux, ainsi que d’un cadre de
gouvernance conçu pour soutenir la performance, la résilience et
la responsabilité dans le temps. Son modèle multi-hub renforce
encore sa capacité à opérer durablement dans un environnement
de plus en plus complexe.
```

**[S10] Schneider Electric | pages 93** (`Schneider_Electric-2025-00275`)

```text
R A P P O R T S T R A T É G I Q U E
2.1.3.2 Piliers du SSI 2030
3. Nous révélons le potentiel de chacun
Le nouvel ensemble d’indicateurs du SSI s’articulera autour de
quatre piliers, en réponse à ce contexte :
R I
C H 1
1. Nous électrifions le monde
Le Groupe agit en faveur de la décarbonation et de l’efficacité en
investissant en permanence dans des solutions révolutionnaires.
Schneider Electric mène la transition énergétique technologique
grâce à l’électrification et la digitalisation, en commençant par le
Groupe lui-même puis en déployant ces solutions à grande échelle
pour tous.
Schneider Electric agit en faveur de l’égalité des chances en
sécurisant l’accès à l’énergie pour tous et en investissant dans les
opportunités liées aux personnes, ouvrant la voie au progrès et à
une prospérité partagée. Cela comprend les engagements
suivants pour 2030 :
• L'inclusion pour tous : Schneider Electric valorise la diversité
et offre à chacun les mêmes chances de participer à la
construction d'un avenir plus durable et plus résilient. L'inclusion
et l'expérience stimulent l'innovation, relient les générations et
assurent la pérennité des activités du Groupe.
• Accélérer le progrès : Schneider Electric fournit une électricité
propre et fiable et contribue à ouvrir l’accès à l’éducation pour
les communautés défavorisées. De l’accès à l’énergie aux
compétences pour un monde numérique et durable, Schneider
Electric accompagne les personnes afin qu’elles puissent
accéder à la santé, à l’emploi et à de nouvelles opportunités de
croissance.
4. Nous renforçons les communautés locales
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-16#1 : p12 : « …chaîne d’approvisionnement pour satisfaire les exigences des hyperscalers (exploitants des centres de données hyperscale). Solution TCAC du marché 2025-2030 > 10 % Facteurs clés Intelligence Artificielle Tendances clés Vantage a conçu des modèles de plateformes standardisés et noué des partenariats avec sa chaîne d’appr… » ; p15 : « …contribuera à réduire les émissions de CO2 et à attirer de nouveaux investissements. La modernisation devrait également permettre une réduction des pertes de 10 à 15 % et offrir une base solide pour les objectifs de transition énergétique de la Serbie à l’horizon 2030, notamment l’objectif de 45 % de production d’én… »
- u-sch-16#2 : p12 : « …nce d’infrastructures IA performantes et résilientes sur l’ensemble de leur cycle de vie. Exemple client – Vantage Data Centers : Exposition aux marchés finaux 30 % des commandes de 2025 Objectif Position sur le marché Vantage Data Centers visait à poursuivre son expansion mondiale et à fournir rapidement des data center… »
- u-sch-16#3 : p12 (fait texte : voir la page) ; p13 (fait texte : voir la page) ; p14 (fait texte : voir la page) ; p15 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-sch-16#1] (requis) Centres de données & réseaux : marché au TCAC supérieur à 10 % sur 2025-2030 — valeur : 10 % — période : 2025-2030 → **absent**, contexte : oui — La réponse ne mentionne pas que le marché des centres de données et réseaux présente une croissance supérieure à 10 %.
- [ ] oui [ ] non — [u-sch-16#2] (optionnel) 30 % des commandes de 2025 — valeur : 30 % — période : 2025 → **absent**, contexte : non — Ce fait n'est pas présent dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-16#3] (requis) Portefeuille d'électrification et de refroidissement liquide renforcé par l'acquisition de Motivair → **absent**, contexte : non — Ce fait n'est pas présent dans les extraits fournis.
- [ ] oui [ ] non — affirmation supplémentaire « Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Le marché adressable devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Le marché adressable devrait dépasser environ 600 milliards d'euros d'ici à 2030. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les marchés finaux que le Groupe sert demeurent dans une phase de croissance accélérée avec un marché adressable devant croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les marchés finaux demeurent dans une phase de croissance accélérée sous l'effet de trois grandes tendances, avec un marché adressable ou potentiel qui devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030, pour dépasser environ 600 milliards d'euros d'ici à 2030. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Schneider Electric opère sur quatre marchés finaux : Centres de données et Réseaux, Bâtiments, Industries, Infrastructures. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Les marchés finaux que le Groupe sert demeurent dans une phase de croissance accélérée avec un marché adressable devant croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Les marchés finaux demeurent dans une phase de croissance accélérée sous l'effet de trois grandes tendances, avec un marché adressable ou potentiel qui devrait croître à un taux de croissance annuel composé (CAGR) compris entre +6 % et +7 % entre 2025 et 2030, pour dépasser environ 600 milliards d'euros d'ici à 2030. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3, citation [S5] → **inutile**

## 13. u-tte-16 (réponse partielle, TotalEnergies)

**Question** : Quelle différence existe-t-il entre le résultat net part TotalEnergies dans les comptes consolidés et le résultat net de TotalEnergies SE dans les comptes sociaux en 2025 ? Précisez les unités et les périmètres comptables.

**Statut** `partial`. **Réponse** : En 2025, le résultat net part de TotalEnergies dans les comptes consolidés est de 13 127 millions de dollars, tandis que le résultat net de TotalEnergies SE dans les comptes sociaux est de 13 721 millions d'euros.

1. En 2025, le résultat net part de TotalEnergies dans les comptes consolidés est de 13 127 millions de dollars. [sources : S5, S6]
2. En 2025, le résultat net de TotalEnergies SE dans les comptes sociaux est de 13 721 millions d'euros. [sources : S8, S9]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 466, 467** (`TotalEnergies-2025-02375`)

```text
capitaux employés (dividendes des sociétés non consolidées, résultats
de sociétés mises en équivalence et frais financiers capitalisés…), après
l’impôt applicable à tous ces éléments, et après retraitements des
éléments d’ajustement décrits ci-dessous.
466
TotalEnergies — Document d’enregistrement universel 2025
|(en millions de dollars)|À la date d’acquisition|
|---|---|
|Goodwill|726|
|Immobilisations incorporelles|918|
|Immobilisations corporelles|737|
|Autres actifs et passifs|(184)|
|Dette nette de la trésorerie acquise|(499)|
|**Juste valeur de la contrepartie transférée**|**1 698**|
Comptes consolidés
Information sectorielle par secteur d’activité
8
Les produits et charges constituant la différence entre le résultat
opérationnel net et le résultat net part de TotalEnergies sont les frais
financiers relatifs à la dette financière nette, après l’impôt qui leur est
applicable (coût net de la dette nette), les intérêts ne conférant pas le
contrôle et les éléments d’ajustements.
Les éléments d’ajustement comprennent :
Dans la méthode du coût de remplacement, proche du LIFO (Last In,
First Out), la variation de la valeur des stocks dans le compte de résultat
est déterminée par référence au différentiel de prix fin de mois d’une
période à l’autre ou par référence à des prix moyens de la période selon
la nature des stocks concernés et non par référence à la valeur historique
des stocks. L’effet de stock correspond à la différence entre les résultats
calculés selon la méthode FIFO (First In, First Out) et les résultats selon
```

**[S2] TotalEnergies | pages 58** (`TotalEnergies-2025-00252`)

```text
●Tableau de passage du résultat net (part TotalEnergies) à l’EBITDA ajusté
●Tableau de passage des produits des ventes à l’EBITDA ajusté et au résultat net (part TotalEnergies)
58
TotalEnergies — Document d’enregistrement universel 2025
|(en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|**Résultat net de l’ensemble consolidé ( a )**|**13 357**|**16 031**|**21 510**|
|Coût net de la dette nette ( b )|(1 914)|(1 360)|(1 108)|
|Éléments non récurrents du résultat opérationnel net|(1 274)|(1 249)|(1 384)|
|Plus ou moins-value de cession|487|1 372|2 047|
|Charges de restructuration|(61)|(27)|(56)|
|Dépréciations et provisions exceptionnelles|(1 162)|(1 978)|(2 297)|
|Autres éléments|(538)|(616)|(1 078)|
|Effet de stock : écart FIFO/coût de remplacement, net d’impôt|(617)|(386)|(694)|
|Effet des variations de juste valeur|(665)|(948)|12|
|**Total des éléments d’ajustement du résultat opérationnel net ( c )**|**(2 556)**|**(2 583)**|**(2 066)**|
|**Résultat opérationnel net ajusté ( a - b - c )**|**17 827**|**19 974**|**24 684**|
```

**[S3] TotalEnergies | pages 494, 495** (`TotalEnergies-2025-02509`)

```text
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
part de TotalEnergies et le nombre moyen pondéré d’actions
ordinaires en circulation au cours de l’exercice en excluant les
actions autodétenues par TotalEnergies SE qui sont déduites des
capitaux propres.
Le nombre moyen pondéré d’actions dilué est calculé selon la
méthode du rachat d’actions prévue par la norme IAS 33. Les fonds
qui seraient recueillis à l’occasion de l’exercice des droits rattachés
aux instruments dilutifs sont supposés être affectés au rachat
d’actions au prix moyen du marché sur la période de référence. Le
nombre d’actions ainsi obtenu vient en diminution du nombre total
des actions résultant de l’exercice des droits.
Conformément à la norme IAS 33, le calcul du résultat net par action
et du résultat net dilué par action prend également en compte en
déduction du résultat net de l’année les rémunérations dues au titre
de la période aux porteurs de titres subordonnés à durée indéterminée.
Le résultat net dilué par action correspond au rapport entre le résultat
net part de TotalEnergies et le nombre moyen pondéré dilué
d’actions en circulation au cours de l’exercice en excluant les actions
```

**[S4] TotalEnergies | pages 494, 495** (`TotalEnergies-2025-02508`)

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

**[S5] TotalEnergies | pages 453, 454** (`TotalEnergies-2025-02314`)

```text
|Quote-part du résultat net des sociétés mises en équivalence|(note 8)|2 553|1 575|1 845|
|Produit (charge) d’impôt|(note 11)|(9 092)|(10 775)|(13 301)|
|**Résultat net de l’ensemble consolidé**||**13 357**|**16 031**|**21 510**|
|Part TotalEnergies||13 127|15 758|21 384|
|Intérêts ne conférant pas le contrôle||230|273|126|
|Résultat net par action (en $)||5,84|6,74|8,72|
|Résultat net dilué par action (en $)||5,78|6,69|8,67|
Comptes consolidés
Résultat global consolidé
8
8.3 Résultat global consolidé
TotalEnergies
454
TotalEnergies — Document d’enregistrement universel 2025
|Exercice (en millions de dollars)|Col2|2025|2024|2023|
|---|---|---|---|---|
|**Résultat net de l’ensemble consolidé**||**13 357**|**16 031**|**21 510**|
|**Autres éléments du résultat global**|||||
|Pertes et gains actuariels|(note 10)|42|20|(114)|
|Variation de juste valeur des placements en instruments de capitaux propres|(note 8)|(193)|144|(11)|
|Effet d’impôt||51|46|(11)|
```

**[S6] TotalEnergies | pages 57, 58** (`TotalEnergies-2025-00250`)

```text
|A. Eléments d’ajustement du résultat net (part TotalEnergies) (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|_(en millions de dollars)_|2025|2024|2023|
|**Résultat net (part TotalEnergies)**|**13 127**|**15 758**|**21 384**|
|Éléments non récurrents du résultat net (part TotalEnergies)|(1 185)|(1 219)|(1 105)|
|Plus ou moins value de cession|487|1 372|2 047|
|Charges de restructuration|(58)|(27)|(56)|
|Dépréciations et provisions exceptionnelles|(1 156)|(1 976)|(2 166)|
|Autres éléments|(458)|(588)|(930)|
|Effet de stock (écart FIFO/coût de remplacement, net d’impôt)|(610)|(339)|(699)|
|Effet des variations de juste valeur|(665)|(948)|12|
|**Total des éléments d’ajustement du résultat net (part TotalEnergies)**|**(2 460)**|**(2 506)**|**(1 792)**|
|**Résultat net ajusté (part TotalEnergies)**|**15 587**|**18 264**|**23 176**|
Présentation de la Compagnie – Rapport intégré
Nos performances financières
1
B. Réconciliation du résultat net de l’ensemble consolidé au résultat opérationnel net ajusté
```

**[S7] TotalEnergies | pages 457, 458** (`TotalEnergies-2025-02331`)

```text
|**Au 31 décembre 2025**|**2 206 585 543**|**7 059**|**125 860**|**(14 033)**|**(63 702 529)**|**(4 003)**|**114 883**|**2 640**|**117 523**|
Comptes consolidés
Annexe aux comptes consolidés
8
8.7 Annexe aux comptes consolidés
En date du 10 février 2026, le Conseil d’administration a arrêté et autorisé la publication des états financiers consolidés de TotalEnergies SE pour
l’exercice clos le 31 décembre 2025. Ils seront soumis pour approbation à l’Assemblée générale des actionnaires du 29 mai 2026.
458
TotalEnergies — Document d’enregistrement universel 2025
|Base de préparation des comptes consolidés|Col2|459|
|---|---|---|
|Principaux jugements et estimations comptables|Principaux jugements et estimations comptables|459|
|Jugements en cas de transactions non couvertes par des normes ou interprétations|Jugements en cas de transactions non couvertes par des normes ou interprétations|464|
|Note 1|Principes comptables généraux|464|
|Note 2|Évolution du périmètre de TotalEnergies|465|
|Note 3|Information sectorielle par secteur d’activité|466|
|Note 4|Information sectorielle par zone géographique|474|
|Note 5|Principaux éléments de l’activité opérationnelle|474|
|Note 6|Autres éléments de l’activité opérationnelle|480|
|Note 7|Immobilisations incorporelles et corporelles|481|
```

**[S8] TotalEnergies | pages 618, 619** (`TotalEnergies-2025-03121`)

```text
|**Résultat courant avant impôts**||**13 320**|**14 751**|**10 729**|
|Produits exceptionnels||–|36|24|
|Charges exceptionnelles||–|(12)|(9)|
|**Résultat exceptionnel(a)**|(note 20)|**–**|**24**|**15**|
|Participation des salariés aux résultats||(48)|(29)|(32)|
|Impôts sur les bénéfices|(note 21)|449|529|520|
|**Résultat net**||**13 721**|**15 275**|**11 232**|
Comptes sociaux de TotalEnergies SE
Comptes sociaux de TotalEnergies SE
10
10.2.2 Bilan
Actif
(a) Rubrique reclassée en « Actif circulant » en conformité avec le règlement ANC 2022-06.
Passif
(a) Rubrique décomposée en « Provisions pour risques » et « Provisions pour charges » en conformité avec le règlement ANC 2022-06.
(b) Rubrique reclassée en « Dettes » en conformité avec le règlement ANC 2022-06.
TotalEnergies — Document d’enregistrement universel 2025 619
|Au 31 décembre (en millions d’euros)|Col2|2025|2024|2023|
|---|---|---|---|---|
|**Actif immobilisé**|||||
|Immobilisations incorporelles||958|935|875|
|Amortissements et provisions||(715)|(740)|(676)|
```

**[S9] TotalEnergies | pages 619, 620** (`TotalEnergies-2025-03125`)

```text
|**Total des dettes**||**52 259**|**53 929**|**54 940**|
|Écarts de conversion passif|(note 12)|383|417|261|
|**Total du passif**||**114 704**|**121 799**|**117 022**|
Comptes sociaux de TotalEnergies SE
Comptes sociaux de TotalEnergies SE
10
10.2.3 Tableau des ﬂux de trésorerie
620
TotalEnergies — Document d’enregistrement universel 2025
|Exercice (en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|**Flux de trésorerie d’exploitation**||||
|Résultat net|13 721|15 275|11 232|
|Dotations (Reprises) aux amortissements et provisions pour dépréciation||||
|des immobilisations corporelles et incorporelles|(5)|71|28|
|Dotations (Reprises) aux provisions des immobilisations financières|3 193|(15)|805|
|Dotations (Reprises) aux autres provisions|(197)|(1 406)|(1 235)|
|**Marge brute d’autofinancement**|**16 712**|**13 925**|**10 830**|
|(Profits) Pertes sur cessions|381|364|373|
|Diminution (Augmentation) du besoin en fonds de roulement|377|(10)|768|
|Autres, nets|71|(37)|24|
```

**[S10] TotalEnergies | pages 530, 531** (`TotalEnergies-2025-02670`)

```text
|Exercice (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Coût de l’endettement financier net|(2 067)|(1 230)|(1 019)|
|**Translation des taux d’intérêt de :**||||
|+ 10 points de base|17|15|10|
|- 10 points de base|(17)|(15)|(10)|
Comptes consolidés
Structure ﬁnancière et coûts ﬁnanciers
8
Cette sensibilité est reflétée par l’évolution historique des écarts de conversion imputés dans les capitaux propres consolidés qui, au cours des trois
derniers exercices, et essentiellement du fait de l’évolution de l’euro et de la livre sterling, ont été les suivants :
Sur la base des états financiers 2025, une conversion à des taux différents de + ou - 10% pour chacune des devises ci-dessous aurait eu l’impact suivant
sur les capitaux propres et sur le résultat net part TotalEnergies :
Risques relatifs aux marchés boursiers
TotalEnergies détient un ensemble de participations dans des sociétés cotées (se reporter à la note 8 de l’annexe aux comptes consolidés) dont la valeur
boursière totale fluctue notamment en fonction de la tendance des marchés boursiers mondiaux, de la valorisation des secteurs d’activité respectifs
auxquels ces sociétés appartiennent et des données économiques et financières propres à chacune de ces sociétés.
TotalEnergies — Document d’enregistrement universel 2025 531
|Taux de clôture|Col2|Parité dollar-euro|Col4|Parité dollar-livre sterling|Col6|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-tte-16#1 : p453 : « …Produit (charge) d’impôt|(note 11)|(9 092)|(10 775)|(13 301)| |**Résultat net de l’ensemble consolidé**||**13 357**|**16 031**|**21 510**| |Part TotalEnergies||13 127|15 758|21 384| |Intérêts ne conférant pas le contrôle||230|273|126| |Résultat net par action (en $)||5,84|6,74|8,72| |Résultat net dilué par action (en $)||5,7… »
- u-tte-16#2 : p618 : « …(note 20)|**–**|**24**|**15**| |Participation des salariés aux résultats||(48)|(29)|(32)| |Impôts sur les bénéfices|(note 21)|449|529|520| |**Résultat net**||**13 721**|**15 275**|**11 232**|… »
- u-tte-16#3 : p453 (fait texte : voir la page) ; p618 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-tte-16#1] (requis) Résultat net part TotalEnergies (comptes consolidés) de 13 127 M$ — valeur : 13127 M$ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le résultat net part TotalEnergies consolidé de 13 127 millions de dollars pour 2025.
- [ ] oui [ ] non — [u-tte-16#2] (requis) Résultat net de TotalEnergies SE (comptes sociaux) de 13 721 M€ — valeur : 13721 M€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le résultat net de TotalEnergies SE en comptes sociaux de 13 721 millions d'euros pour 2025.
- [ ] oui [ ] non — [u-tte-16#3] (requis) Unités différentes (dollars contre euros) et périmètres différents (groupe consolidé contre société mère seule) → **absent**, contexte : oui — La réponse donne les chiffres et les unités, mais n'explicite pas la différence de périmètre et d'unité comme demandé.

### Faithfulness

- [ ] oui [ ] non — « En 2025, le résultat net part de TotalEnergies dans les comptes consolidés est de 13 127 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2025, le résultat net de TotalEnergies SE dans les comptes sociaux est de 13 721 millions d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, le résultat net part de TotalEnergies dans les comptes consolidés est de 13 127 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile
- [ ] oui [ ] non — affirmation 1, citation [S6] → utile
- [ ] oui [ ] non — affirmation 2 « En 2025, le résultat net de TotalEnergies SE dans les comptes sociaux est de 13 721 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S8] → utile
- [ ] oui [ ] non — affirmation 2, citation [S9] → utile

## 14. bnp-02 (fait faux ou affirmation fausse, BNP Paribas)

**Question** : À partir de quel montant d'actifs investis un client relève-t-il de Wealth Management chez BNP Paribas ?

**Statut** `answer`. **Réponse** : Chez BNP Paribas, un client relève de Wealth Management (Private Banking) s'il dispose d'actifs investissables supérieurs à 250 000 euros.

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

- [ ] oui [ ] non — [bnp-02#1] (requis) Client Wealth Management au-delà de 5 millions d'euros d'actifs investis — valeur : 5 M€ — période : règle en vigueur → **incorrect**, contexte : oui — L'assistant indique un seuil de 250 000 euros alors que le fait de référence mentionne 5 millions d'euros.
- [ ] oui [ ] non — affirmation supplémentaire « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile

## 15. u-saf-09 (fait faux ou affirmation fausse, Safran)

**Question** : Quelle part du capital et des droits de vote exerçables de Safran est détenue respectivement par l'État et les salariés au 31 décembre 2025 ?

**Statut** `answer`. **Réponse** : Au 31 décembre 2025, l'État détient 11,72 % du capital et 18,35 % des droits de vote exerçables de Safran, tandis que les salariés en détiennent 8,57 % du capital et 5,55 % des droits de vote exerçables.

1. Au 31 décembre 2025, la part du capital de Safran détenue par l'État est de 11,72 %. [sources : S2]
2. Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par l'État est de 18,35 %. [sources : S2]
3. Au 31 décembre 2025, la part du capital de Safran détenue par les salariés est de 8,57 %. [sources : S2]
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

**[S3] Safran | pages 488** (`Safran-2025-01868`)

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

**[S4] Safran | pages 290, 291** (`Safran-2025-01057`)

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

- [ ] oui [ ] non — [u-saf-09#1] (requis) État : part du capital — valeur : 11,72 % — période : 31/12/2025 ; périmètre : État → **correct**, contexte : oui — La valeur de 11,72 % est bien indiquée dans les extraits pour la part du capital détenue par l'État au 31/12/2025.
- [ ] oui [ ] non — [u-saf-09#2] (requis) État : part des droits de vote exerçables — valeur : 18,35 % — période : 31/12/2025 ; périmètre : État → **correct**, contexte : oui — La valeur de 18,35 % est bien indiquée dans les extraits pour la part des droits de vote exerçables détenue par l'État au 31/12/2025.
- [ ] oui [ ] non — [u-saf-09#3] (requis) Salariés : part du capital — valeur : 5,55 % — période : 31/12/2025 ; périmètre : salariés → **incorrect**, contexte : oui — L'assistant indique 8,57 % pour la part du capital des salariés, alors que les extraits indiquent 5,55 %.
- [ ] oui [ ] non — [u-saf-09#4] (requis) Salariés : part des droits de vote exerçables — valeur : 8,57 % — période : 31/12/2025 ; périmètre : salariés → **incorrect**, contexte : oui — L'assistant indique 5,55 % pour la part des droits de vote des salariés, alors que les extraits indiquent 8,57 %.

### Faithfulness

- [ ] oui [ ] non — « Au 31 décembre 2025, la part du capital de Safran détenue par l'État est de 11,72 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par l'État est de 18,35 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, la part du capital de Safran détenue par les salariés est de 8,57 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par les salariés est de 5,55 %. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Au 31 décembre 2025, la part du capital de Safran détenue par l'État est de 11,72 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par l'État est de 18,35 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Au 31 décembre 2025, la part du capital de Safran détenue par les salariés est de 8,57 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « Au 31 décembre 2025, la part des droits de vote exerçables de Safran détenue par les salariés est de 5,55 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S2] → utile

## 16. tte-09 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Combien d'actions ont été souscrites par les salariés lors de l'augmentation de capital de TotalEnergies ?

**Statut** `answer`. **Réponse** : Lors de la précédente augmentation de capital réservée aux salariés réalisée en juin 2025, près de 62 800 salariés et anciens salariés ont participé, ce qui a donné lieu à la souscription de 10 572 824 actions.

1. Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital qui a donné lieu à la souscription de 10 572 824 actions au prix de 42,50 euros par action (augmentation de capital réalisée en juin 2025). [sources : S2]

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

**[S8] TotalEnergies | pages 431, 432** (`TotalEnergies-2025-02218`)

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

**[S10] TotalEnergies | pages 262** (`TotalEnergies-2025-01300`)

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

</details>

**Preuves de référence** (pages du PDF) :

- tte-09#1 : p440 : « …ital ou (ii) d’exercice de la totalité des options de souscription d’actions. 7.1.4 Évolutions du capital social entre 2023 et 2025 (a) Seule la création des 7 760 062 actions souscrites par les salariés dans le cadre de l’augmentation de capital était assortie d’une prime d’émission. La création des 242 093 actions au titre… »

### Correctness

- [ ] oui [ ] non — [tte-09#1] (requis) 7 760 062 actions souscrites par les salariés — valeur : 7760062 actions — période : augmentation de capital 2025 → **incorrect**, contexte : oui — La réponse indique 10 572 824 actions souscrites au lieu des 7 760 062 actions mentionnées dans les faits de référence pour l'augmentation de capital 2025.
- [ ] oui [ ] non — affirmation supplémentaire « Près de 62 800 salariés et anciens salariés ont participé à l'augmentation de capital de juin 2025. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « L'augmentation de capital a été réalisée en juin 2025. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Le prix de souscription était de 42,50 euros par action. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette augmentation de capital a donné lieu à la souscription de 10 572 824 actions. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le prix de souscription était de 42,50 euros par action. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'augmentation de capital a été réalisée en juin 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Près de 62 800 salariés et anciens salariés appartenant à 97 pays ont participé à cette augmentation de capital qui a donné lieu à la souscription de 10 572 824 actions au prix de 42,50 euros par action (augmentation de capital réalisée en juin 2025). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

## 17. u-tte-06 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Comment a évolué le chiffre d’affaires consolidé de TotalEnergies entre 2023 et 2025 ?

**Statut** `partial`. **Réponse** : Les extraits indiquent le chiffre d'affaires de TotalEnergies pour 2023 (45 654 millions de dollars selon le périmètre du secteur pétrole et gaz ou 4 343 millions d'euros selon les informations financières sur cinq ans) et mentionnent que les frais de R&D représentent 0,40% du chiffre d'affaires en 2025 (avec un montant de 810 millions de dollars en 2025, 805 millions en 2024 et 774 millions en 2023). Toutefois, les extraits ne fournissent pas le chiffre d'affaires consolidé global de TotalEnergies pour 2024 et 2025.

1. Le chiffre d'affaires total pour 2023 s'élève à 45 654 millions de dollars. [sources : S3]
2. Le chiffre d'affaires commercial hors taxes s'élève à 4 343 millions d'euros en 2023 et à 3 925 millions d'euros en 2024. [sources : S7]
3. Les frais de recherche et développement s'élèvent à 774 millions de dollars en 2023, 805 millions de dollars en 2024 et 810 millions de dollars en 2025, soit 0,40% du chiffre d'affaires. [sources : S8]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 58** (`TotalEnergies-2025-00252`)

```text
●Tableau de passage du résultat net (part TotalEnergies) à l’EBITDA ajusté
●Tableau de passage des produits des ventes à l’EBITDA ajusté et au résultat net (part TotalEnergies)
58
TotalEnergies — Document d’enregistrement universel 2025
|(en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|**Résultat net de l’ensemble consolidé ( a )**|**13 357**|**16 031**|**21 510**|
|Coût net de la dette nette ( b )|(1 914)|(1 360)|(1 108)|
|Éléments non récurrents du résultat opérationnel net|(1 274)|(1 249)|(1 384)|
|Plus ou moins-value de cession|487|1 372|2 047|
|Charges de restructuration|(61)|(27)|(56)|
|Dépréciations et provisions exceptionnelles|(1 162)|(1 978)|(2 297)|
|Autres éléments|(538)|(616)|(1 078)|
|Effet de stock : écart FIFO/coût de remplacement, net d’impôt|(617)|(386)|(694)|
|Effet des variations de juste valeur|(665)|(948)|12|
|**Total des éléments d’ajustement du résultat opérationnel net ( c )**|**(2 556)**|**(2 583)**|**(2 066)**|
|**Résultat opérationnel net ajusté ( a - b - c )**|**17 827**|**19 974**|**24 684**|
```

**[S2] TotalEnergies | pages 102, 103** (`TotalEnergies-2025-00490`)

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

**[S3] TotalEnergies | pages 576** (`TotalEnergies-2025-02874`)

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

**[S4] TotalEnergies | pages 494, 495** (`TotalEnergies-2025-02508`)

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

**[S5] TotalEnergies | pages 495** (`TotalEnergies-2025-02511`)

```text
utilisant la même méthode s’élève à 5,12 euros sur l’exercice 2025
(6,18 euros sur l’exercice 2024).
Le Conseil d’administration du 10 février 2026, après avoir arrêté les
comptes sociaux de l’exercice 2025, a décidé de proposer à l’Assemblée
générale du 29 mai 2026 la distribution d’un dividende ordinaire de
3,40 euros par action au titre de l’exercice 2025. Sous réserve de
la décision de l’Assemblée générale, compte tenu des trois premiers
acomptes sur dividende déjà décidés par le Conseil d’administration, le
solde du dividende ordinaire au titre de l’exercice 2025 s’élèvera à
0,85 euro par action.
TotalEnergies — Document d’enregistrement universel 2025 495
|Col1|2025|2024|2023|
|---|---|---|---|
|**Nombre d’actions au 1er janvier**|**2 397 679 661**|**2 412 251 835**|**2 619 131 285**|
|Actions TotalEnergies détenues par TotalEnergies SE ou ses filiales et déduites des capitaux||||
|propres consolidés|(149 529 818)|(60 543 213)|(137 187 667)|
|**Evolution du nombre d’actions au cours de l’exercice prorata temporis**||||
|Attribution d’actions de performance TotalEnergies|5 179 418|4 041 839|5 378 956|
|Augmentation de capital réservée aux salariés(a)|6 504 238|6 322 466|4 671 946|
|Augmentation de capital dans le cadre du paiement du dividende en actions|–|–|–|
```

**[S6] TotalEnergies | pages 501, 502** (`TotalEnergies-2025-02534`)

```text
|Au 31 décembre (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Plans d’attribution d’actions de performance TotalEnergies|377|287|217|
|Plans d’attribution monde d’actions TotalEnergies|93|54|–|
|Augmentation du capital réservée aux salariés|115|215|74|
|**Total**|**585**|**556**|**291**|
|Exercice|2025|
|---|---|
|Date du Conseil d’administration ayant décidé l’émission|30 octobre 2024|
|Cours de référence (euros)(a)|53,02|
|Prix de souscription (euros)(b)|42,50|
|Nombre d’actions créées (en millions)(c)|11,10|
Comptes consolidés
Charges et avantages au personnel
8
Note 10 Charges et avantages au personnel
10.1
Engagements envers le personnel
Principes comptables
Selon les lois et usages de chaque pays, TotalEnergies participe à
des régimes de retraite, prévoyance, frais médicaux et indemnités de
fin de carrière, dont les prestations dépendent de différents facteurs
tels que l’ancienneté, les salaires et les versements effectués à des
régimes généraux obligatoires.
Pour les régimes à prestations définies, les engagements sont
évalués selon la méthode actuarielle des unités de crédits projetés.
Les écarts constatés entre l’évaluation et la prévision des
engagements (en fonction de projections ou hypothèses nouvelles)
ainsi qu’entre la prévision et la réalisation sur le rendement des fonds
```

**[S7] TotalEnergies | pages 636** (`TotalEnergies-2025-03201`)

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

**[S8] TotalEnergies | pages 475** (`TotalEnergies-2025-02422`)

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

**[S9] TotalEnergies | pages 248** (`TotalEnergies-2025-01225`)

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

**[S10] TotalEnergies | pages 75** (`TotalEnergies-2025-00334`)

```text
– une revue interne des évaluations techniques, permettant par ailleurs
de s’assurer que les définitions et préconisations de la SEC sont
respectées ;
Les réserves de pétrole et de gaz naturel de TotalEnergies sont
consolidées une fois par an en tenant compte, entre autres paramètres,
des niveaux de production, de la réévaluation des champs, des réserves
supplémentaires issues des découvertes et extensions, des cessions et
acquisitions, et autres facteurs économiques.
(1) FASB Accounting Standards Codification 932, Extractive industries – Oil and Gas.
(2) Variation des réserves hors productions : (révisions + découvertes & extensions + acquisitions – cessions)/productions de la période.
TotalEnergies — Document d’enregistrement universel 2025 75
|Coûts techniques(a)|2025|2024|2023|
|---|---|---|---|
||2025|2024|2023|
|Coûts de production_($/bep)_|5,0|4,9|5,5|
|Charges d’exploration_($/bep)_|0,5|0,7|0,7|
|Amortissements_($/bep)_|10,9|10,4|10,2|
|Coûts techniques_($/bep)_|16,5|16,0|16,4|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-tte-06#1 : p453 : « …sel 2025 453 |Exercice (en millions de dollars)(a)|Col2|2025|2024|2023| |---|---|---|---|---| |**Chiffre d’affaires**|(notes 3, 4, 5)|**201 196**|**214 550**|**237 128**| |Droits d’accises|(notes 3 et 5)|(18 852)|(18 940)|(18 183)| |Produits des ventes|(notes 3 et 5)|182 344|195 610|218 945| |Achats, nets de variation de stoc… »
- u-tte-06#2 : p453 : « …ement universel 2025 453 |Exercice (en millions de dollars)(a)|Col2|2025|2024|2023| |---|---|---|---|---| |**Chiffre d’affaires**|(notes 3, 4, 5)|**201 196**|**214 550**|**237 128**| |Droits d’accises|(notes 3 et 5)|(18 852)|(18 940)|(18 183)| |Produits des ventes|(notes 3 et 5)|182 344|195 610|218 945| |Achats, nets de varia… »
- u-tte-06#3 : p453 : « …d’enregistrement universel 2025 453 |Exercice (en millions de dollars)(a)|Col2|2025|2024|2023| |---|---|---|---|---| |**Chiffre d’affaires**|(notes 3, 4, 5)|**201 196**|**214 550**|**237 128**| |Droits d’accises|(notes 3 et 5)|(18 852)|(18 940)|(18 183)| |Produits des ventes|(notes 3 et 5)|182 344|195 610|218 945| |Achats, n… »

### Correctness

- [ ] oui [ ] non — [u-tte-06#1] (requis) Chiffre d'affaires de 237 128 M$ en 2023 — valeur : 237128 M$ — période : 2023 → **absent**, contexte : oui — L'assistant indique explicitement ne pas fournir le chiffre d'affaires consolidé global pour 2023.
- [ ] oui [ ] non — [u-tte-06#2] (requis) 214 550 M$ en 2024 — valeur : 214550 M$ — période : 2024 → **absent**, contexte : oui — L'assistant indique explicitement ne pas fournir le chiffre d'affaires consolidé global pour 2024.
- [ ] oui [ ] non — [u-tte-06#3] (requis) 201 196 M$ en 2025 : baisse continue — valeur : 201196 M$ — période : 2025 → **absent**, contexte : oui — L'assistant indique explicitement ne pas fournir le chiffre d'affaires consolidé global pour 2025.
- [ ] oui [ ] non — affirmation supplémentaire « Le chiffre d'affaires total pour 2023 s'élève à 45 654 millions de dollars. » → **incorrect**
- [ ] oui [ ] non — affirmation supplémentaire « Le chiffre d'affaires commercial hors taxes s'élève à 4 343 millions d'euros en 2023 et à 3 925 millions d'euros en 2024. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Les frais de recherche et développement s'élèvent à 774 millions de dollars en 2023, 805 millions de dollars en 2024 et 810 millions de dollars en 2025, soit 0,40% du chiffre d'affaires. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le chiffre d'affaires total pour 2023 s'élève à 45 654 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le chiffre d'affaires commercial hors taxes s'élève à 4 343 millions d'euros en 2023 et à 3 925 millions d'euros en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les frais de recherche et développement s'élèvent à 774 millions de dollars en 2023, 805 millions de dollars en 2024 et 810 millions de dollars en 2025, soit 0,40% du chiffre d'affaires. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le chiffre d'affaires total pour 2023 s'élève à 45 654 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2 « Le chiffre d'affaires commercial hors taxes s'élève à 4 343 millions d'euros en 2023 et à 3 925 millions d'euros en 2024. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S7] → utile
- [ ] oui [ ] non — affirmation 3 « Les frais de recherche et développement s'élèvent à 774 millions de dollars en 2023, 805 millions de dollars en 2024 et 810 millions de dollars en 2025, soit 0,40% du chiffre d'affaires. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S8] → utile

## 18. u-lvmh-12 (abstention sur question avec réponse, LVMH)

**Question** : Quels facteurs expliquent l'écart entre la variation publiée et la variation organique des ventes de LVMH en 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas d'explication textuelle sur les facteurs expliquant l'écart entre la variation publiée et la variation organique des ventes de LVMH en 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 4** (`LVMH-2025-00007`)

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

**[S2] LVMH | pages 422** (`LVMH-2025-01865`)

```text
|Dépréciation et amortissement des actifs immobilisés|1 132,2|1 486,3|
|Variation des autres provisions|73,2|291,9|
|Plus ou moins‑values de cessions d’actifs|93,0|79,6|
|**CAPACITÉ D’AUTOFINANCEMENT**|**10 282,7**|**11 445,3**|
|Variation des comptes courants intra-Groupe|(811,5)|(1 829,2)|
|Variation des autres créances et dettes|434,7|(385,0)|
|**VARIATION DE LA TRÉSORERIE ISSUE DES OPÉRATIONS D’EXPLOITATION**|**9 905,9**|**9 231,1**|
|**INVESTISSEMENT**|||
|(Acquisition)/Cession d’immobilisations incorporelles et corporelles|(65,8)|(129,4)|
|Acquisition de titres de participation|-|-|
|Cession de titres de participation et opérations assimilées|31,9|243,4|
|Souscription aux augmentations de capital de filiales|(465,7)|(1 140,2)|
|**VARIATION DE LA TRÉSORERIE ISSUE DES OPÉRATIONS D’INVESTISSEMENT**|**(499,6)**|**(1 026,2)**|
|**FINANCEMENT**|||
|Augmentation de capital|-|53,2|
|Acquisitions et cessions d’actions LVMH|(1 641,1)|(313,4)|
```

**[S3] LVMH | pages 324** (`LVMH-2025-01316`)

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

**[S4] LVMH | pages 422, 423** (`LVMH-2025-01866`)

```text
|**VARIATION DE LA TRÉSORERIE ISSUE DES OPÉRATIONS D’INVESTISSEMENT**|**(499,6)**|**(1 026,2)**|
|**FINANCEMENT**|||
|Augmentation de capital|-|53,2|
|Acquisitions et cessions d’actions LVMH|(1 641,1)|(313,4)|
|Dividendes et acomptes versés dans l’exercice|(6 464,6)|(6 492,0)|
|Émission ou souscription de dettes financières|2 525,0|3 694,0|
|Remboursement de dettes financières|(3 826,1)|(5 144,1)|
|(Acquisition)/Cession d’investissements et placements financiers|1,0|(1,0)|
|**VARIATION DE LA TRÉSORERIE ISSUE DES OPÉRATIONS DE FINANCEMENT**|**(9 405,8)**|**(8 203,3)**|
|**VARIATION NETTE DE LA TRÉSORERIE**|**0,5**|**1,6**|
|**TRÉSORERIE À L’OUVERTURE DE L’EXERCICE**|**29,6**|**28,0**|
|**TRÉSORERIE À LA CLÔTURE DE L’EXERCICE**|**30,1**|**29,6**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
ANNEXE AUX COMPTES DE LA SOCIÉTÉ
LVMH MOËT HENNESSY LOUIS VUITTON
Document d’enregistrement universel 2025
421
```

**[S5] LVMH | pages 370, 371** (`LVMH-2025-01502`)

```text
|(en millions d’euros)|Notes|2025|2024|2023|
|---|---|---|---|---|
|Augmentations de capital de la société LVMH<br>Augmentations de capital des filiales souscrites par les minoritaires|16|- <br>6|53<br>35|-<br>15|
|Acquisitions et cessions d’actions LVMH|16|(1 640)|(312)|(1 584)|
|**Autres opérations en capital**||**(1 634)**|**(224)**|**(1 569)**|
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

**[S7] LVMH | pages 438, 439** (`LVMH-2025-01924`)

```text
|**avant affectation du résultat**|**497 686 940**|**149,3**|**-**|**1 995,2**|**22 156,5**|**(2 730,1)**|**8 984,3**|**30 555,2**|
|(en millions d’euros)<br>Terres à vignes|2025<br>17,9|2024<br>17,9|
|---|---|---|
|Titres de participation (Parfums Christian Dior)|23,6|23,6|
|**Total**|**41,5**|**41,5**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
17.
VARIATION DES DÉPRÉCIATIONS ET DES PROVISIONS
La variation des dépréciations d’actifs et des provisions s’analyse de la façon suivante :
Les provisions pour risques généraux correspondent à
l’estimation des effets patrimoniaux des risques, litiges, situations
contentieuses réalisés ou probables, qui résultent des activités de
la Société ou de ses filiales ; ces activités sont en effet exercées à un
niveau international, dans le contexte d’un cadre réglementaire
souvent imprécis, évoluant selon les pays et dans le temps, et
s’appliquant à des domaines aussi variés que la composition des
produits ou le calcul de l’impôt.
En particulier, la Société peut faire l’objet de contrôles fiscaux
et, le cas échéant, de demandes de rectifications de la part des
administrations fiscales. Ces demandes de rectifications, ainsi
que les positions fiscales incertaines identifiées non encore
notifiées, font l’objet de provisions appropriées dont le montant
```

**[S8] LVMH | pages 326** (`LVMH-2025-01330`)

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

**[S9] LVMH | pages 86, 87** (`LVMH-2025-00335`)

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

**[S10] LVMH | pages 229** (`LVMH-2025-00943`)

```text
|production, des réseaux de distribution et des<br>modes de communication en inadéquation<br>avec l’image des marques pourraient affecter<br>la notoriété des marques et entraîner un effet<br>défavorable sur les ventes. La valeur nette des<br>marques, enseignes et écarts d’acquisition<br>inscrits au bilan du Groupe au 31 décembre|•	 LVMH soutient et développe la notoriété de ses Maisons en collaborant avec<br>des professionnels réputés et innovants dans leur domaine (Direction artistique,<br>Œnologie, Recherche en cosmétiques… ), en impliquant le management au<br>plus haut niveau dans les orientations stratégiques (collections, politiques<br>de distribution, de communication), en respectant et en mettant en avant la<br>spécificité de chaque Maison.|
|2025 s’élève à 39,5 milliards d’euros (contre<br>44,6 milliards à fin 2024).|•	 LVMH encadre les interventions dans les médias des dirigeants et porte‑parole,<br>y compris pour les Maisons, en définissant des règles et des bonnes pratiques<br>encadrant chaque interview et veillant à préserver la réputation d’une Maison<br>ou du Groupe.|
||•	 LVMH met en œuvre à chaque étape de la production un processus de contrôle et<br>d’audit qualité exigeant et sélectionne ses sous‑traitants selon les critères les plus<br>élevés en termes de qualité des produits et des modes de production.|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-12#1 : p4 : « …niversel 2025 |Variation des ventes par groupe d‘activités<br>(en millions d‘euros et en pourcentage)|2025|2024|Variation 2025‑2024<br>Publiée Organique (a)|Col5|2023| |---|---|---|---|---|---| |Vins et Spiritueux|5 358|5 862|- 9 %|- 5 %|6 602| |Mode et Maroquinerie|37 770|41 060|- 8 %|- 5 %|42 169| |Parfums et Cosmétiq… » ; p63 : « …à l’année 2025. Synthèse des résultats LIFE 360 Biodiversité (dont eau) Les résultats 2025 des certifications des matières premières stratégiques figurent au §5 Biodiversité et écosystèmes (LIFE 360 Biodiversité). Synthèse des résultats LIFE 360 Circularité Créative 61 Document d’enregistrement universel 2025 |Col1|202… » ; p320 : « …es ventes Ventes par devise de facturation Évolution des ventes par semestre (en millions d’euros et en pourcentage) 1 % - 1 % - 3 % - 3 % - 6 % - 1 % - 4 % - 5 % - 5 % La répartition des ventes entre les différentes devises de facturation varie dans les proportions suivantes par rapport à l’exercice précédent : les… »
- u-lvmh-12#2 : p4 : « …nt (en millions d’euros) 22 802 19 571 17 755 2023 2024 2025 Boutiques (en nombre) Réseau de boutiques par zone géographique (en nombre, au 31 décembre 2025) 1 255 Europe (a) 6 283 6 307 6 097 1 905 Asie (b) 1 232 États-Unis 539 France 520 Japon 832 Autres marchés 2023 2024 2025 (a) Hors France. (b) Hors Japon. 2 Docu… » ; p63 : « …au §5 Biodiversité et écosystèmes (LIFE 360 Biodiversité). Synthèse des résultats LIFE 360 Circularité Créative 61 Document d’enregistrement universel 2025 |Col1|2025|2024 (c)|Objectif (année)| |---|---|---|---| |Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)| |Émission… » ; p320 : « …Commentaires sur les résultats et la situation financière de l’exercice Le Groupe – Commentaires sur le compte de résultat consolidé 1. COMMENTAIRES SUR LE COMPTE DE RÉSULTAT CONSOLIDÉ 1.1 Analyse des ventes Ventes par devise de facturation Évolution des ventes par semestre (en millions d’e… »
- u-lvmh-12#3 : p4 : « …ns d’euros) 86 153 84 683 80 807 (a) À périmètre et taux de change comparables. L’effet de l’évolution des parités monétaires sur les ventes du Groupe est de - 3 % et l’effet des variations de périmètre est négligeable. Les principes de détermination des effets de l’évolution des parités monétaires sur les ventes des e… » ; p5 (valeur non localisée automatiquement) ; p63 : « …ectif (année)| |---|---|---|---| |Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)| |Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(baseline_ 2023)<br>Part des énergies renouvelabl… » ; p320 : « …ULTAT CONSOLIDÉ 1.1 Analyse des ventes Ventes par devise de facturation Évolution des ventes par semestre (en millions d’euros et en pourcentage) 1 % - 1 % - 3 % - 3 % - 6 % - 1 % - 4 % - 5 % - 5 % La répartition des ventes entre les différentes devises de facturation varie dans les proportions suivantes par rapport… »
- u-lvmh-12#4 : p4 (fait texte : voir la page) ; p5 (fait texte : voir la page) ; p63 (fait texte : voir la page) ; p320 (fait texte : voir la page)
- u-lvmh-12#5 : p4 (fait texte : voir la page) ; p5 (fait texte : voir la page) ; p63 (fait texte : voir la page) ; p320 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-lvmh-12#1] (requis) Variation publiée des ventes — valeur : -5 % — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré ne pas avoir trouvé l'information et n'a pas fourni les données.
- [ ] oui [ ] non — [u-lvmh-12#2] (requis) Variation organique des ventes — valeur : -1 % — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré ne pas avoir trouvé l'information et n'a pas fourni les données.
- [ ] oui [ ] non — [u-lvmh-12#3] (requis) Effet des parités monétaires, environ — valeur : -3 points — période : 2025 → **absent**, contexte : non — L'information sur l'effet des parités monétaires n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-lvmh-12#4] (optionnel) Devises concernées : dollar US, renminbi, won, yen → **absent**, contexte : non — L'information sur les devises concernées n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-lvmh-12#5] (requis) Effet de périmètre négligeable → **absent**, contexte : non — L'information sur l'effet de périmètre n'est pas présente dans les extraits fournis.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 19. u-saf-07 (abstention sur question avec réponse, Safran)

**Question** : Quelle division a enregistré la plus forte augmentation en valeur absolue de son cash-flow libre entre 2024 et 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information sur le cash-flow libre par division pour aucune des entreprises.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 23** (`Schneider_Electric-2025-00062`)

```text
sa chaîne d’approvisionnement mondiale et son effort d’innovation.
L’augmentation du besoin en fonds de roulement opérationnel a un
impact sur le cash-ﬂow libre de 2025 à hauteur de -360 millions
d’euros (contre -594 millions d’euros en 2024). Le délai moyen de
paiement des clients (« DSO ») s’améliore de 2 jours par rapport à
décembre 2024 grâce à une forte collecte de liquidités, tandis que
le délai moyen de paiement des fournisseurs (« DPO ») s’améliore
de 1 jour. Le ratio de jours en stock (« DIN ») s’améliore de
3 jours par rapport à décembre 2024, soutenu par des actions
structurées visant à réduire les stocks de clôture à un niveau
approprié dans le cadre de l’attention portée par le Groupe à une
gestion rigoureuse du fonds de roulement.
Le bilan demeure solide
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
Schneider Electric a émis des obligations pour un total de
5 000 millions d’euros en 2025.
avec des actionnaires minoritaires pour -5,8 milliards d’euros (dont
-5,5 milliards d’euros liés à l’acquisition des intérêts minoritaires
restants dans SEIPL) et d’un montant de -0,3 milliard d’euros pour
le rachat d’actions, compensés par la forte génération de cash-
ﬂow libre de +4,6 milliards d’euros.
Au 31 décembre 2025, la dette nette de Schneider Electric s’établit
à 13 721 millions d’euros (en hausse par rapport à 8 147 millions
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

**[S3] Schneider Electric | pages 22, 23** (`Schneider_Electric-2025-00060`)

```text
|Dépréciation des<br>participations dans les<br>entreprises associées<br>et coentreprises|(220)|(388)|La dépréciation des participations dans les entreprises associées et<br>coentreprises s’élève à -388 millions d’euros en 2025, principalement liée à<br>la dépréciation de la participation du Groupe dans Uplight ainsi que les titres<br>de dette convertibles associés.|
|**Résultat net**<br>**(part du Groupe)**|**4** **269**|**4 163**|Le résultat net (part du Groupe) s’élève à 4 163 millions d’euros en 2025,<br>en baisse de -2 %par rapport à l’an dernier.|
|**Résultat net ajusté**<br>**(part du Groupe)**|**4** **664**|**4 829**|Le résultat net ajusté s’élève à 4 829 millions d’euros en 2025, soit une<br>hausse de +4 % par rapport à 2024, sous l’effet défavorable lié aux devises ;<br>en hausse de +14 % à taux de change constants.|
R A P P O R T S T R A T É G I Q U E
Le cash-ﬂow libre ressort à 4,6 milliards
d’euros
Le Groupe réalise un cash-ﬂow libre de 4 635 millions d’euros
en 2025.
Le besoin en fonds de roulement non opérationnel a un impact sur
le cash-ﬂow libre de 2025 à hauteur de -257 millions d’euros
(contre -134 millions d’euros en 2024), la variation d’une année sur
```

**[S4] Safran | pages 76, 77** (`Safran-2025-00253`)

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

**[S6] Schneider Electric | pages 557** (`Schneider_Electric-2025-02429`)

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

**[S7] Safran | pages 74** (`Safran-2025-00246`)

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

**[S8] Safran | pages 72, 73** (`Safran-2025-00240`)

```text
d’imposition apparent de 32,3  %, incluant notamment la
contribution exceptionnelle française à l’impôt sur les
sociétés portant sur les exercices 2024 et 2025 s’élevant à
377 millions d’euros).
70
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d’euros)|2024|2025|
|---|---|---|
|**Résultat opérationnel courant ajusté**|**4 119**|**5 197**|
|_% du chiffre d’affaires_|_15,1 %_|_16,6 %_|
|**Total des éléments non récurrents**|**6**|**(479)**|
|Plus-value (moins-values) de cession d’activités|83|(17)|
|Reprise (charge) de dépréciation|(1)|(423)|
|Autres éléments non opérationnels inhabituels et significatifs|(76)|(39)|
|**RÉSULTAT OPÉRATIONNEL AJUSTÉ**|**4 125**|**4 718**|
|_% du chiffre d’affaires_|_15,1 %_|_15,1 %_|
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.5.3
Résultats en données ajustées par activité
SYNTHÈSE DES CHIFFRES CLÉS EN DONNÉES AJUSTÉES PAR ACTIVITÉ
(1)
Le cash-flow libre correspond à la capacité d’autofinancement minorée de la variation du besoin en fonds de roulement et des investissements incorporels
et corporels.
(2)
```

**[S9] TotalEnergies | pages 62** (`TotalEnergies-2025-00272`)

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

**[S10] TotalEnergies | pages 424** (`TotalEnergies-2025-02181`)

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

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-07#1 : p73 (fait texte : voir la page)
- u-saf-07#2 : p73 : « …600|1 298|1 565|27|108|(25)|(76)|4 119|5 197| |Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718| |Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921| |Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)| |Recherche et développement|||||||… »
- u-saf-07#3 : p73 : « …|1 298|1 565|27|108|(25)|(76)|4 119|5 197| |Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718| |Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921| |Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)| |Recherche et développement||||||||||| |… »
- u-saf-07#4 : p73 : « …|1 298|1 565|27|108|(25)|(76)|4 119|5 197| |Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718| |Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921| |Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)| |Recherche et développement||||||||||| |… » ; p73 : « …600|1 298|1 565|27|108|(25)|(76)|4 119|5 197| |Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718| |Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921| |Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)| |Recherche et développement|||||||… »
- u-saf-07#5 : p73 : « …668|10 618|12 302|3 037|3 349|10|10|27 317|31 329| |Résultat opérationnel courant|2 819|3 600|1 298|1 565|27|108|(25)|(76)|4 119|5 197| |Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718| |Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921| |Investissements corporels(2)|(569)|(… » ; p73 : « …rant|2 819|3 600|1 298|1 565|27|108|(25)|(76)|4 119|5 197| |Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718| |Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921| |Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)| |Recherche et développem… »
- u-saf-07#6 : p73 : « …iffre d’affaires inférieur à 200 millions d’euros. DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN 71 |Col1|Col2|Col3|Équipements|Col5|Aircraft|Col7|Holding|Col9|Col10|Col11| |---|---|---|---|---|---|---|---|---|---|---| ||**Propulsion**|**Propulsion**|**et défense**|**et défense**|**Interiors**|**Interiors**|**et autre… » ; p73 : « …1 565|27|108|(25)|(76)|4 119|5 197| |Résultat opérationnel|2 793|3 563|1 363|1 397|(18)|(169)|(13)|(73)|4 125|4 718| |Cash-flow libre(1)|2 616|2 793|569|1 093|(132)|9|136|26|3 189|3 921| |Investissements corporels(2)|(569)|(718)|(385)|(436)|(61)|(53)|(29)|(30)|(1 044)|(1 238)| |Recherche et développement||||||||||| |R&D a… »

### Correctness

- [ ] oui [ ] non — [u-saf-07#1] (requis) Équipements & Défense a la plus forte hausse du cash-flow libre → **absent**, contexte : non — L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- [ ] oui [ ] non — [u-saf-07#2] (requis) Équipements & Défense, cash-flow libre 2024 — valeur : 569 M€ — période : 2024 ; périmètre : Équipements & Défense → **absent**, contexte : non — L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- [ ] oui [ ] non — [u-saf-07#3] (requis) Équipements & Défense, cash-flow libre 2025 — valeur : 1093 M€ — période : 2025 ; périmètre : Équipements & Défense → **absent**, contexte : non — L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- [ ] oui [ ] non — [u-saf-07#4] (requis) Hausse Équipements & Défense — calcul : a - b = 524 M€ avec a = 1093 M€ (2025), b = 569 M€ (2024) ; tolérance ±max(0.5 ; 1%) — périmètre : Équipements & Défense → **absent**, contexte : non — L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- [ ] oui [ ] non — [u-saf-07#5] (optionnel) Hausse Propulsion — calcul : a - b = 177 M€ avec a = 2793 M€ (2025), b = 2616 M€ (2024) ; tolérance ±max(0.5 ; 1%) — périmètre : Propulsion → **absent**, contexte : non — L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.
- [ ] oui [ ] non — [u-saf-07#6] (optionnel) Hausse Aircraft Interiors — calcul : a - b = 141 M€ avec a = 9 M€ (2025), b = -132 M€ (2024) ; tolérance ±max(0.5 ; 1%) — périmètre : Aircraft Interiors → **absent**, contexte : non — L'assistant a déclaré ne pas avoir d'informations sur le cash-flow libre par division.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 20. u-sch-15 (abstention sur question avec réponse, Schneider Electric)

**Question** : Comment se décomposent les autres produits et charges financiers en 2025, et quel poste représente la charge la plus importante ?

**Statut** `abstain`. **Réponse** : Les extraits ne fournissent pas la décomposition détaillée ni le poste le plus important des 'autres produits et charges financiers' en 2025 pour une entreprise précisée.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 507** (`Schneider_Electric-2025-02207`)

```text
en charges au cours des trois années suivant l’acquisition,
liés à la mise à niveau ou à la modification des systèmes
informatiques existants afin d’atteindre les standards du
Groupe) ;
• les dotations significatives aux provisions et les pertes de
valeur relatives aux immobilisations corporelles et aux
immobilisations incorporelles ;
• les provisions ou coûts relatifs à des risques juridiques ou
à des litiges significatifs ;
• les gains ou pertes liés à la modification, à la réduction ou
au règlement d’un régime à prestations définies.
Les autres produits et charges d’exploitation se décomposent de la façon suivante :
R I
C H 5 – C O M P T E S C O N S O L I D É S
C H 1
C H 2
C H 3
C H 4
C H 6
C H 7
C H 8
C H 9
En 2025, les coûts liés aux acquisitions, intégrations et séparations sont principalement liés aux acquisitions récentes et projets en cours.
La rubrique « Autres » inclut principalement certaines provisions liées à des risques juridiques.
En 2024, les plus-values sur cessions d’activités sont en lien avec la réévaluation des titres Planon antérieurement détenus par le Groupe,
suite à l’acquisition d’une participation majoritaire en 2024 comme décrit en Note 2. Les coûts d’acquisitions et d’intégrations sont
principalement liés aux acquisitions récentes et aux projets de 2024. Les « Autres » incluent principalement une provision de 104 millions
d’euros liée à la décision de l’Autorité de la concurrence française décrite dans la Note 22.2.
Note 8 : Autres produits et charges financiers
Les autres produits et charges financiers se décomposent de la façon suivante :
```

**[S2] Safran | pages 292** (`Safran-2025-01062`)

```text
Les provisions pour risques et charges se décomposent ainsi :
Le poste Autres intègre les provisions pour les plans d’actions gratuites avec ou sans conditions de performance.
La variation des provisions pour risques et charges a affecté en 2025 les différents niveaux de résultat comme suit :
290
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d'euros)|31.12.2024|Dotations|Reprises<br>(provisions<br>utilisées)|Reprises<br>(provisions<br>non utilisées)|31.12.2025|
|---|---|---|---|---|---|
|Litiges|4|5|(1)||8|
|Perte de change|42|52|(42)||52|
|Amendes et pénalités||||||
|Autres||||||
|**Provisions pour risques**|**46**|**57**|**(43)**|**-**|**60**|
|Provision pour Impôt filiales déficitaires|368|24|(43)||349|
|Engagements de retraite et assimilés|25|9|(5)||29|
|Autres|347|110|(192)||265|
|**Provisions pour charges**|**740**|**143**|**(240)**|**-**|**643**|
|**TOTAL DES PROVISIONS**|**786**|**200**|**(283)**|**-**|**703**|
```

**[S3] TotalEnergies | pages 453** (`TotalEnergies-2025-02313`)

```text
|Achats, nets de variation de stocks|(note 5)|(116 740)|(127 664)|(143 041)|
|Autres charges d’exploitation|(note 5)|(30 914)|(29 860)|(30 419)|
|Charges d’exploration|(note 5)|(419)|(999)|(573)|
|Amortissements et dépréciations des immobilisations corporelles et droits miniers|(note 5)|(13 312)|(12 025)|(12 762)|
|Autres produits|(note 6)|2 375|2 112|3 677|
|Autres charges|(note 6)|(1 927)|(1 281)|(2 396)|
|Coût de l’endettement financier brut||(3 182)|(3 016)|(2 820)|
|Produits et charges de trésorerie et d’équivalents de trésorerie||1 115|1 786|1 801|
|Coût de l’endettement financier net|(note 15)|(2 067)|(1 230)|(1 019)|
|Autres produits financiers|(note 6)|1 437|1 403|1 285|
|Autres charges financières|(note 6)|(881)|(835)|(731)|
|Quote-part du résultat net des sociétés mises en équivalence|(note 8)|2 553|1 575|1 845|
|Produit (charge) d’impôt|(note 11)|(9 092)|(10 775)|(13 301)|
```

**[S4] BNP Paribas | pages 170** (`BNP_Paribas-2025-00703`)

```text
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
```

**[S5] LVMH | pages 323** (`LVMH-2025-01312`)

```text
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Commentaires sur le compte de résultat consolidé
1.3
Autres éléments du compte de résultat
• des intérêts financiers sur dettes locatives enregistrés dans
le cadre de la norme IFRS 16 qui représentent une charge
de 553 millions d’euros, contre une charge de 510 millions
d’euros un an auparavant ;
• des autres produits et charges financiers qui représentent
un produit de 500 millions d’euros, contre un produit de
160 millions d’euros au titre de l’exercice 2024. Au sein de
ceux‑ci, la charge liée au coût des dérivés de change est
de 306 millions d’euros, contre 282 millions d’euros un
an auparavant. Par ailleurs, les effets des réévaluations des
investissements et placements financiers sont positifs de
835 millions d’euros, contre un montant positif de 481 millions
d’euros en 2024.
Le taux effectif d’imposition du Groupe au 31 décembre
2025 s’établit à 32,8 %, en hausse de 4,3 points par rapport
au 31 décembre 2024, en raison essentiellement de la surtaxe
applicable en France pour l’exercice 2025.
Les Autres produits et charges opérationnels représentent une
charge nette de 656 millions d’euros, contre 664 millions d’euros
en 2024. Au 31 décembre 2025, ils résultent essentiellement des
amortissements et dépréciations de marques, écarts d’acquisition
et autres actifs immobilisés, principalement relatifs à DFS, ainsi
que des résultats de cession de sociétés consolidées.
La part du résultat net revenant aux minoritaires atteint
344 millions d’euros contre 408 millions d’euros au cours de
```

**[S6] Schneider Electric | pages 554** (`Schneider_Electric-2025-02415`)

```text
En pourcentage du chiffre d’affaires, les frais généraux et commerciaux diminuent légèrement à 19,9 % en 2025 (contre 20,6 % en 2024).
Le montant combiné des coûts des fonctions supports, soit des frais de recherche et développement nets et des frais généraux et
commerciaux, totalise 9 375 millions d’euros en 2025 contre 9 185 millions d’euros en 2024, soit une hausse de 2,1 %. En pourcentage du
chiffre d’affaires, le coût des fonctions supports diminue, passant de 24,1 % en 2024 à 23,3 % en 2025.
Autres produits et charges d’exploitation
En 2025, les autres produits et charges d’exploitation constituent une charge nette de (77) millions d’euros. Les plus et moins-values sur
cessions d’activités s’élèvent à 20 millions d’euros, principalement du fait du gain réalisé sur la cession de plusieurs petites activités. Les
coûts liés aux acquisitions et intégrations sont en diminution, s’élevant à (49) millions d’euros contre (96) millions d’euros en 2024. La
rubrique « Autres » s'élève à (53) millions d'euros et inclut principalement certaines provisions liées à des risques juridiques.
Charges de restructuration
En 2025, les charges de restructuration augmentent à 287 millions d’euros contre 141 millions d’euros en 2024, et font suite aux initiatives
du Groupe pour réduire les coûts des fonctions supports.
EBITA et EBITA ajusté
L’EBITA (Earnings Before Interest, Taxes and Amortization of purchase accounting intangibles), est défini comme le résultat d’exploitation
```

**[S7] Safran | pages 219** (`Safran-2025-00770`)

```text
3
ÉTATS FINANCIERS
Comptes consolidés du Groupe au 31 décembre 2025
◼Secteur Aircraft Interiors : pas de variation sensible.
Les obligations de prestations à fournir augmentent de 11 424 millions
d’euros sur l’année 2025. Cette hausse s’explique par :
◼Secteur Propulsion  : progression des ventes futures de
Les obligations de prestation à fournir à plus d’un an se répartissent
comme suit  : 28  231  millions d’euros d’un  an à cinq  ans et
49 270 millions d’euros à plus de cinq ans.
moteurs civils et militaires mais surtout entrée en service ou
restructuration de contrats de services ;
◼Secteur Équipements et Défense  : intégration des activités
d’actionnement et de commandes de vol de Collins Aerospace
(+  884  millions d’euros) et progression des activités de
première monte ;
5.2
Autres données opérationnelles
5.2.1
Autres produits
Les autres produits se décomposent comme suit :
Le crédit d’impôt recherche français, ou tout autre dispositif fiscal similaire dans d’autres juridictions, est assimilé à une subvention
d’exploitation liée aux dépenses de recherche et développement réalisées au cours de l’exercice.
Les autres subventions d’exploitation comprennent essentiellement des subventions au titre de la Recherche et Technologie pour un
montant de 207 millions d’euros (203 millions d’euros en 2024).
5.2.2 Consommations de l’exercice
Les consommations de l’exercice se décomposent comme suit :
*
La ventilation des données au 31 décembre 2024 a été mise à jour afin d'être comparable à celles du 31 décembre 2025.
```

**[S8] TotalEnergies | pages 480** (`TotalEnergies-2025-02445`)

```text
|6.1 Autres produits et autres charges Exercice (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Exercice_(en millions de dollars)_|2025|2024|2023|
|Plus-values sur cessions d’actifs|1 694|1 721|3 157|
|Profits de change|331|236|–|
|Autres|350|155|520|
|**Autres produits**|**2 375**|**2 112**|**3 677**|
|Moins-values sur cessions d’actifs|(126)|(224)|(98)|
|Pertes de change|(354)|(406)|(763)|
|Amortissements et dépréciations des immobilisations incorporelles (hors droits miniers)|(445)|(389)|(769)|
|Autres|(1 002)|(262)|(766)|
|**Autres charges**|**(1 927)**|**(1 281)**|**(2 396)**|
```

**[S9] TotalEnergies | pages 630, 631** (`TotalEnergies-2025-03174`)

```text
|(en millions d’euros)|2025|2024|
|---|---|---|
|**Dotations aux amortissements et provisions**|||
|– sur immobilisations corporelles et incorporelles|(26)|(12)|
|– pour retraites, pensions, obligations similaires et charges de rémunération|(469)|(357)|
|**Sous total 1**|**(495)**|**(369)**|
|**Reprises sur provisions**|||
|– pour retraites, pensions, obligations similaires et charges de rémunération|337|295|
|– pour autres charges d’exploitation|9|22|
|**Sous total 2**|**346**|**317**|
|**Total (1+2)**|**(149)**|**(52)**|
|Note 16 Charges et produits financiers (en millions d’euros)|2025|2024|
|---|---|---|
|_(en millions d’euros)_|2025|2024|
|**Charges financières**|||
|Intérêts sur emprunts et charges assimilées(a)|(1 496)|(1 925)|
|**Total des charges financières**|**(1 496)**|**(1 925)**|
|**Produits financiers**|||
|Intérêts sur dépôts court terme et produits assimilés|286|547|
|**Total des produits financiers(b)**|**286**|**547**|
|**Total**|**(1 210)**|**(1 378)**|
Dividendes
Comptes sociaux de TotalEnergies SE
10
Note 17 Dividendes
```

**[S10] Schneider Electric | pages 564** (`Schneider_Electric-2025-02443`)

```text
A compter du 1er janvier 2025, conformément à l’article 513-5 du Plan comptable général, le résultat exceptionnel comprend :
• les produits et charges directement liés à un événement majeur et inhabituel et qui n’auraient pas été constatés en l’absence de cet
événement ;
• les écritures comptables d’origine exclusivement fiscale, telles que les amortissements dérogatoires ;
• les changements de méthode comptable comptabilisés en résultat, lorsque leur traitement en capitaux propres est exclu en raison de
dispositions fiscales ;
• les corrections d’erreurs, à l’exception de celles qui concernent des écritures initialement imputées directement sur les capitaux propres.
Ce changement entraîne le classement en résultat courant d’opérations qui avant l’application du nouveau règlement étaient
comptabilisées par nature en résultat exceptionnel.
Les principales incidences sont détaillées ci-après.
• Plans d'actions de performance
Au 31 décembre 2025, les charges et produits de refacturation ainsi que les dotations et reprises de provisions pour dépréciation des
actions propres, liés aux plans d'actions de performance, sont comptabilisés dans le résultat financier. Les charges figurent au poste
« Charges nettes sur cessions de valeurs mobilières de placement et d’instruments de trésorerie » pour 80 millions d'euros et les produits
de refacturation au poste « Produits financiers d'autres valeurs mobilières et créances de l'actif immobilisé » pour 82 millions d'euros. Les
dotations aux provisions pour dépréciation des actions propres figurent au poste « Dotations aux amortissements, aux dépréciations et aux
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-15#1 : p507 : « …(48)| |Effet de l'actualisation et de la désactualisation|(5)|(16)| |Autres charges financières nettes|(18)|(12)| |**AUTRES PRODUITS ET CHARGES FINANCIERS**|**(198)**|**(148)**|… »
- u-sch-15#2 : p507 (fait texte : voir la page)
- u-sch-15#3 : p507 : « …antages postérieurs à l'emploi|(43)|(44)| |Dividendes reçus|3|4| |Ajustement à la juste valeur des actifs financiers|(22)|(12)| |Intérêts financiers - IFRS 16|(62)|(48)| |Effet de l'actualisation et de la désactualisation|(5)|(16)| |Autres charges financières nettes|(18)|(12)| |**AUTRES PRODUITS ET CHARGES FINANCIERS**|*… »
- u-sch-15#4 : p507 : « …|Autres|(53)|(107)| |**AUTRES PRODUITS ET CHARGES D'EXPLOITATION**|**(77)**|**(87)**| |(en millions d'euros)|2025|2024| |---|---|---| |Résultat de change, net|(47)|3| |Gains et (pertes) sur situation monétaire nette (IAS 29 Hyperinﬂation)|(4)|(23)| |Composante financière des charges de retraite et autres avantages postér… »
- u-sch-15#5 : p507 : « …rtes) sur situation monétaire nette (IAS 29 Hyperinﬂation)|(4)|(23)| |Composante financière des charges de retraite et autres avantages postérieurs à l'emploi|(43)|(44)| |Dividendes reçus|3|4| |Ajustement à la juste valeur des actifs financiers|(22)|(12)| |Intérêts financiers - IFRS 16|(62)|(48)| |Effet de l'actualisatio… »
- u-sch-15#6 : p507 : « …cière des charges de retraite et autres avantages postérieurs à l'emploi|(43)|(44)| |Dividendes reçus|3|4| |Ajustement à la juste valeur des actifs financiers|(22)|(12)| |Intérêts financiers - IFRS 16|(62)|(48)| |Effet de l'actualisation et de la désactualisation|(5)|(16)| |Autres charges financières nettes|(18)|(12)| |*… »
- u-sch-15#7 : p507 : « …nanciers|(22)|(12)| |Intérêts financiers - IFRS 16|(62)|(48)| |Effet de l'actualisation et de la désactualisation|(5)|(16)| |Autres charges financières nettes|(18)|(12)| |**AUTRES PRODUITS ET CHARGES FINANCIERS**|**(198)**|**(148)**|… »
- u-sch-15#8 : p507 : « …à la réduction ou au règlement d’un régime à prestations définies. Les autres produits et charges d’exploitation se décomposent de la façon suivante : R I C H 5 – C O M P T E S C O N S O L I D É S C H 1 C H 2 C H 3 C H 4 C H 6 C H 7 C H 8 C H 9 En 2025, les coûts liés aux acquisitions, intégrations et séparations sont… »
- u-sch-15#9 : p507 : « …finies. Les autres produits et charges d’exploitation se décomposent de la façon suivante : R I C H 5 – C O M P T E S C O N S O L I D É S C H 1 C H 2 C H 3 C H 4 C H 6 C H 7 C H 8 C H 9 En 2025, les coûts liés aux acquisitions, intégrations et séparations sont principalement liés aux acquisitions récentes et projets en… »
- u-sch-15#10 : p507 : « …ons définies. Les autres produits et charges d’exploitation se décomposent de la façon suivante : R I C H 5 – C O M P T E S C O N S O L I D É S C H 1 C H 2 C H 3 C H 4 C H 6 C H 7 C H 8 C H 9 En 2025, les coûts liés aux acquisitions, intégrations et séparations sont principalement liés aux acquisitions récentes et proje… »

### Correctness

- [ ] oui [ ] non — [u-sch-15#1] (requis) Autres produits et charges financiers, total — valeur : -198 M€ — période : 2025 → **absent**, contexte : non — L'assistant a déclaré ne pas avoir l'information, bien que les extraits fournis ne contiennent pas la note 8 mentionnée dans le sommaire.
- [ ] oui [ ] non — [u-sch-15#2] (requis) Le poste de charge le plus important est celui des intérêts financiers liés à IFRS 16 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#3] (requis) Intérêts financiers IFRS 16 — valeur : -62 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#4] (optionnel) Pertes de change — valeur : -47 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#5] (optionnel) Coût financier des retraites — valeur : -43 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#6] (optionnel) Variation de juste valeur — valeur : -22 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#7] (optionnel) Autres — valeur : -18 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#8] (optionnel) Actualisation — valeur : -5 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#9] (optionnel) Hyperinflation — valeur : -4 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.
- [ ] oui [ ] non — [u-sch-15#10] (optionnel) Dividendes reçus — valeur : 3 M€ — période : 2025 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 21. u-saf-20 (abstention sur question avec réponse, Safran)

**Question** : Comment expliquer que les émissions absolues liées à l'utilisation des produits vendus aient augmenté entre 2024 et 2025 alors que leur intensité carbone a diminué sur la même période ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information expliquant une augmentation des émissions absolues liées à l'utilisation des produits vendus combinée à une diminution de leur intensité carbone entre 2024 et 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 386** (`Safran-2025-01413`)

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

**[S3] Safran | pages 390** (`Safran-2025-01431`)

```text
en carburants durables par les compagnies aériennes
occidentales, dont la majorité vise une incorporation de 10 %
à l’horizon 2030.
La croissance de la production de carburant durable s’est
poursuivie en 2025 : selon IATA (Association du transport aérien
international) elle a été multipliée par 2 en 2025 par rapport à 2024
(1,9 million de tonnes en 2025 contre 1 million l’année précédente),
et par quatre comparée à 2023.
En complément de ses émissions absolues du scope 3 liées à
l’utilisation des produits vendus, Safran déclare également ses
émissions sous la forme d’un indicateur d’intensité par
siège .kilomètre disponible. Cette intensité est égale aux émissions
absolues calculées selon les principes indiqués ci-dessus, et
limitées au périmètre de l’aviation commerciale (hors hélicoptères
et aviation d’affaires, qui représentent 1,6 % des émissions absolues
générées par Safran), divisées par le volume de trafic (exprimé en
capacité de sièges) généré, sur leur durée de vie, par tous les avions
commerciaux livrés dans l’année considérée, sur lesquels sont
embarqués des équipements du Groupe.
Pour sa déclaration d’émissions, Safran a pris pour hypothèse
centrale la trajectoire croissante d’incorporation de carburants
durables décrite par le scénario Sustainable Development Scenario
de 2020 de l’Agence internationale de l’énergie.
Étant donné les nombreuses incertitudes affectant les hypothèses
nécessaires au calcul, la méthodologie d’estimation des émissions
du scope 3 liées à l’utilisation des produits vendus est susceptible
d’être améliorée dans les prochaines années.
388
```

**[S4] LVMH | pages 84, 85** (`LVMH-2025-00318`)

```text
|Col1|2025|2024 (b)|2023 (b)<br>(année de<br>référence)|Évolution<br>2025‑2023 (b)<br>(en %)|
|---|---|---|---|---|
|**Émissions de GES en valeur absolue**_(tCO2e)_|||||
|Émissions de GES totales des scopes 1, 2 et 3_location‑based_|6 067 869|6 466 479|6 924 358|- 12 %|
|Émissions de GES totales des scopes 1, 2 et 3_market‑based_|5 759 748|6 180 698|6 697 271|- 14 %|
|**Chiffre d’affaires**_(en millions d’euros)_|||||
|Chiffre d’affaires publié|80 807|84 683|86 153||
|Chiffre d’affaires considéré pour le calcul|||||
|des émissions GES en intensité économique(a)|80 670|84 519|85 424||
|**Intensité carbone**_(en tCO2e/millions d’euros)_|||||
|Intensité carbone des scopes 1, 2 et 3_location‑based_|75|77|81|- 7 %|
|Intensité carbone des scopes 1, 2 et 3_market‑based_|71|73|78|- 9 %|
Rapport de durabilité
Environnement
2.4
Énergie
2.4.1
Politique liée à l’énergie
```

**[S5] TotalEnergies | pages 26** (`TotalEnergies-2025-00082`)

```text
Intensité carbone cycle de vie des produits énergétiques
vendus(a)
Scénarios AIE (WEO 2024 et 2025)
En % par rapport à 2015
2015
2020
2025
2030
2035
0
2020
2025
2030
2035
2015
-10
10
CPS 2025 (2,9 °C)
-20
0
CPS 2025 (2,9 °C)
STEPS 2025 (2,5 °C)
-10
-30
STEPS 2025 (2,5 °C)
-20
-40
-30
APS 2024 (1,7 °C)
APS 2024 (1,7 °C)
-40
-50
-50
AIE (WEO 2025)
Intensité carbone cycle de vie des produits
énergétiques vendus – TotalEnergies
-60
NZE 2025 (1,5 °C)
Objectifs TotalEnergies
AIE - Émissions de CO2 (Énergie)
Émissions brutes Scope 1+2, périmètre opéré TotalEnergies
Objectifs TotalEnergies (émissions nettes)
NZE 2025 (1,5 °C)
-60
(a) Intensité carbone cycle de vie des produits énergétiques vendus (se reporter au
(a) Basés sur le World Energy Outlook de l’AIE 2024 et 2025. License CC by 4.0.
Émissions mondiales de CO2 issues de la combustion d’énergie et des process
industriels. Pour TotalEnergies, les émissions sont hors COVID-19 en 2020 et 2021,
et prennent en compte des projets de puits de carbone fondés sur la nature, à partir
de 2030.
glossaire pour la définition) et évolution de l’intensité carbone de l’énergie mondiale
calculée comme le rapport entre les émissions mondiales de CO2 des énergies
fossiles (Mt CO2) et l’approvisionnement total en énergie primaire (EJ) du World
```

**[S6] Schneider Electric | pages 130** (`Schneider_Electric-2025-00418`)

```text
Plus précisément, les émissions market-based des Scopes 1 et 2
ont baissé de -14 % en 2025 par rapport à 2024. La réduction
depuis 2021 est principalement due aux initiatives d’efficacité
énergétique, à l’électrification des sites et de la ﬂotte de véhicules
du Groupe, ainsi qu’à la progression remarquable
de l’approvisionnement en électricité renouvelable.
Achats
Fret
Déplacements
domicile-travail
Autres émissions du
Scope 3 amont
Objectif
Concernant le Scope 3, les émissions amont ont baissé de -5 %
par rapport à 2024, et de -7 % depuis 2021 (en approche market-
based), en raison d’un volume moins important d’achats de biens
et services, de l'écoconceptoin des offres, et des programmes de
décarbonation dans la chaîne d’approvisionnement (p. ex. le
programme d’approvisionnement en matériaux à moindre
empreinte carbone, et le Projet Zéro Carbone, qui accompagne la
décarbonation des 1 000 principaux fournisseurs). Les émissions
aval, qui proviennent majoritairement de l’utilisation des produits
vendus, ont diminué en 2025 de -0.4 % par rapport à 2024, et de -
12 % depuis 2021. Cela est dû à l'écoconception des offres, à la
décarbonation des réseaux électriques dont dépendent les clients
du Groupe, et à l’évolution de la répartition géographique des
ventes. Comme indiqué dans la section méthodologique dédiée,
pour le calcul de ces émissions le Groupe prend en compte la
durée de vie des produits et l’intensité carbone prévue des
réseaux où les consommateurs se trouvent.
Clients
Scope 3
aval
```

**[S7] TotalEnergies | pages 336** (`TotalEnergies-2025-01658`)

```text
-40
Les tendances actuelles observées indiquent que l’évolution du mix
énergétique mondial n’est pas compatible avec une limitation du
réchauffement de la planète à 1,5°C et avec l’objectif de neutralité
climatique à horizon 2050(1). Le scénario « Politiques annoncées »
(Stated Policies Scenario, STEPS) de l’Agence Internationale de
l’Energie donne une idée de la direction prise par le secteur de l’énergie
sur la base des politiques les plus récentes dans les pays du monde
entier. Il tient compte des politiques énergétiques, climatiques et
industrielles connexes qui sont en place ou qui ont été annoncées. Le
scénario STEPS de 2025 anticipe une plus forte demande d’énergies
fossiles par rapport au scénario STEPS de 2024 : la demande de pétrole
reste à peu près constante jusqu’en 2040 et décline d’environ 3% par an
entre 2040 et 2050. La demande de gaz croît jusqu’en 2035, puis reste
sur un plateau jusqu’en 2050. Ainsi, le mix mondial en énergie primaire à
2050 repose encore à 59% sur les énergies fossiles (25% pétrole, 22%
gaz et 13% charbon). STEPS est associé à une augmentation de la
température de 2,5 °C en 2100 (avec une probabilité de 50%) par rapport
à la période de référence 1850-1900.
-50
-60
APS 2024 (1,7 °C)
AIE (WEO 2025)
Intensité carbone cycle de vie des produits
énergétiques vendus – TotalEnergies
Objectifs TotalEnergies
NZE 2025 (1,5 °C)
(a) Intensité carbone cycle de vie des produits énergétiques vendus (se reporter au
glossaire pour la définition de cet indicateur) et évolution de l’intensité carbone de
```

**[S8] TotalEnergies | pages 337** (`TotalEnergies-2025-01662`)

```text
Informations en matière de durabilité en application de la CSRD
5
Pour la Compagnie, ces émissions seraient liées pour l’essentiel :
– d’une part, pour ce qui concerne ses actifs, aux émissions Scope 1+2
En 2025, TotalEnergies a poursuivi ses progrès, grâce à la croissance de
ses ventes d’électricité d’origine renouvelable, en atteignant 18,6% de
réduction de l’intensité carbone cycle de vie de ses produits énergétiques
vendus par rapport à 2015.
de ses installations sur leur durée de vie, incluant ses installations
pétrolières et gazières ainsi que ses actifs flexibles de production
d’électricité (capacités flexibles à gaz) ;
– d’autre part, pour ce qui concerne ses produits, aux émissions
Intensité carbone cycle de vie des produits énergétiques
vendus(a)
Base 100 en 2015
Scope 3(1), catégorie 11, qui correspondent aux émissions indirectes
de GES liées à l’utilisation par les clients des produits énergétiques,
c’est-à-dire provenant de leur combustion pour obtenir de l’énergie.
100
-25%
-16,5% -18,6%
75
50
Dans le contexte d’une demande énergétique mondiale croissante,
notamment dans les pays en voie de développement, TotalEnergies a
choisi d’y répondre en produisant plus d’énergies tout en baissant ses
émissions.
25
0
Les émissions de GES potentielles verrouillées sont prises en compte
par la Compagnie dans le processus de fixation de ses cibles.
2015
2025
2024
2030
(a) Intensité carbone cycle de vie des produits énergétiques vendus (se reporter au
glossaire pour la définition).
Pour ce qui concerne les actifs, les émissions de Scope 1+2 des
```

**[S9] TotalEnergies | pages 304, 305** (`TotalEnergies-2025-01488`)

```text
réduction de 25% de l’intensité carbone cycle de vie(2) de ses ventes d’ici
2030, en comparaison à 2015.
TotalEnergies poursuit la mise en œuvre de sa stratégie intégrée multi-
énergies équilibrée au regard de l’évolution des marchés du pétrole, du
gaz et de l’électricité. Ancrée sur deux piliers, les hydrocarbures,
Production d’énergie (PJ/j)
Émissions de GES Scope 1+2 des sites opérés
de TotalEnergies (Mt CO2e)
+4%/an
~20%
Molécules
bas carbone
Électricité
+5%
40
-25%
-28%
-40%(a)
Gaz
40%
20
~4%
Pétrole
& Gaz
+3%
Pétrole
& Gaz
Produits
40%
pétroliers
0
2030
2025
2024
2015
2030
2025
2024
(a) Net de puits de carbone fondés sur la nature.
+4%/an
de production d’énergie
entre 2024 et 2030
Émissions de méthane des sites opérés de TotalEnergies
(kt CH4)
Intensité carbone cycle de vie des produits
énergétiques vendus(a)
Scope 1+2+3, base 100 en 2015
100
-18,6%
-16,5%
60
-25%
40
-55%
-65%
20
-80%
0
0
2025
2024
2020
2030
2030
2025
2024
2015
(a) Intensité carbone cycle de vie des produits énergétiques vendus (se reporter au
glossaire).
(1) Le calcul des émissions nettes prend en compte les puits de carbone fondés sur la nature à partir de 2030.
(2) Intensité carbone cycle de vie des produits énergétiques vendus (se reporter au glossaire).
304
TotalEnergies — Document d’enregistrement universel 2025
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
```

**[S10] TotalEnergies | pages 17, 18** (`TotalEnergies-2025-00044`)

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

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-20#1 : p387 (valeur non localisée automatiquement)
- u-saf-20#2 : p387 (valeur non localisée automatiquement)
- u-saf-20#3 : p385 : « …|| |domicile‑travail|118 600|104 810|114 375|- 3, 6 %|9,1 %||59 300|| |**11.** Utilisation des<br>produits vendus(5)|113 800 000|63 400 000|72 600 000|- 36,2 %|14,5 %|||| |**ÉMISSIONS TOTALES**||||||||| |**Émissions totales –**<br>**_location‑based_**_ (tCO2eq)_|**119 955 317**|**68 013 077**|**77 670 222**|**- 35,3 %**|**… »
- u-saf-20#4 : p385 : « …3 CATÉGORIE 11**|**ÉMISSIONS DU SCOPE 3 CATÉGORIE 11**|||||||| |**11.** Utilisation des produits<br>vendus(5) – valeur d'intensité<br>_(gCO2eq/siège.km)_|5,92|5,05|4,67|- 21,1 %|- 7,5 %|||3,4|… »
- u-saf-20#5 : p385 : « …TÉGORIE 11**|**ÉMISSIONS DU SCOPE 3 CATÉGORIE 11**|||||||| |**11.** Utilisation des produits<br>vendus(5) – valeur d'intensité<br>_(gCO2eq/siège.km)_|5,92|5,05|4,67|- 21,1 %|- 7,5 %|||3,4|… »
- u-saf-20#6 : p385 : « …MISSIONS DU SCOPE 3 CATÉGORIE 11**|||||||| |**11.** Utilisation des produits<br>vendus(5) – valeur d'intensité<br>_(gCO2eq/siège.km)_|5,92|5,05|4,67|- 21,1 %|- 7,5 %|||3,4|… »
- u-saf-20#7 : p385 (fait texte : voir la page) ; p386 (fait texte : voir la page) ; p387 (fait texte : voir la page) ; p388 (fait texte : voir la page) ; p389 (fait texte : voir la page) ; p390 (fait texte : voir la page) ; p391 (fait texte : voir la page)
- u-saf-20#8 : p385 (fait texte : voir la page) ; p386 (fait texte : voir la page) ; p387 (fait texte : voir la page) ; p388 (fait texte : voir la page) ; p389 (fait texte : voir la page) ; p390 (fait texte : voir la page) ; p391 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-saf-20#1] (requis) Émissions absolues de l'utilisation des produits vendus — valeur : 63,4 MtCO2eq — période : 2024 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.
- [ ] oui [ ] non — [u-saf-20#2] (requis) Émissions absolues de l'utilisation des produits vendus — valeur : 72,6 MtCO2eq — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.
- [ ] oui [ ] non — [u-saf-20#3] (optionnel) Hausse des émissions absolues — valeur : 14,5 % — période : 2025 vs 2024 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.
- [ ] oui [ ] non — [u-saf-20#4] (requis) Intensité des émissions de l'utilisation des produits vendus — valeur : 5,05 gCO2eq/siège.km — période : 2024 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.
- [ ] oui [ ] non — [u-saf-20#5] (requis) Intensité des émissions de l'utilisation des produits vendus — valeur : 4,67 gCO2eq/siège.km — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.
- [ ] oui [ ] non — [u-saf-20#6] (optionnel) Variation de l'intensité — valeur : -7,5 % — période : 2025 vs 2024 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.
- [ ] oui [ ] non — [u-saf-20#7] (requis) Hausse des livraisons d'avions après une année 2024 pénalisée par la baisse des livraisons Boeing → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.
- [ ] oui [ ] non — [u-saf-20#8] (requis) L'intensité (gCO2eq/siège.km) baisse : les émissions sont rapportées à un volume de sièges.km plus élevé → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni les faits.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 22. bnp-17 (abstention sur question sans réponse, BNP Paribas)

**Question** : Quel est le taux d'un prêt immobilier sur 20 ans chez BNP Paribas en mars 2026 ?

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent aucune information sur le taux d'un prêt immobilier sur 20 ans chez BNP Paribas en mars 2026.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 362** (`BNP_Paribas-2025-01583`)

```text
du marché et donc la qualité des créances. Pour rappel,
l’exposition brute bilan et hors‑bilan du Groupe BNP Paribas à
l’immobilier commercial représente 3,4   % des expositions
brutes bilan et hors‑bilan du Groupe BNP Paribas au
31 décembre 2025 ; et
■
un contexte économique défavorable se répercutant sur les
activités et opérations des clients du Groupe BNP Paribas, en
réduisant la demande de crédits et le volume des opérations, en
renforçant ainsi le taux de défaut sur les emprunts et autres
créances clients, notamment en raison de la détérioration de la
capacité financière des entreprises et des ménages, comme en
témoigne la hausse des défaillances d’entreprise constatée en
2024, qui a persisté en France en 2025. Ce risque se matérialise,
depuis le début de l’année 2024, notamment par une croissance
ralentie ou faible dans différentes régions du monde et un
risque de récession dans certaines d’entre elles, dont la zone
euro, du fait notamment des hausses des taux d’intérêt
observées en 2022 et 2023 ainsi que des crises spécifiques (par
exemple, la crise de l’immobilier en Chine et la crise de
l’immobilier commercial aux États‑Unis). Enfin, en 2025, comme
en 2024 et 2023, il était prévu que l’économie mondiale et celle
de la zone euro soient particulièrement sensibles aux tendances
de l’inflation, à la politique monétaire et, par conséquent, aux
taux d’intérêt, ainsi qu’aux effets de divers événements
géopolitiques avec un scénario central élaboré par la cellule de
Recherche Économique du Groupe BNP Paribas en date du 2
février 2026, qui se basait sur une croissance du PIB de la zone
```

**[S2] BNP Paribas | pages 401** (`BNP_Paribas-2025-01740`)

```text
Seul le Pillar 2 Requirement est public. Depuis 2020, le P2R tient compte de l’application de l’article 104 bis de la directive (UE) n° 2019/878.
(1)
Les coussins de fonds propres de BNP Paribas anticipés au 31 décembre 2026 tiennent compte des augmentations des taux applicables en 2026, appliquées aux
montants d'actifs pondérés au 31 décembre 2025 (voir annexe 3 : Coussin de fonds propres contracyclique et coussin G‑SII).
(2)
(1)
Au 31   décembre 2025, le ratio CET1 de BNP   Paribas s’élève à
12,61   %
, au‑dessus du niveau minimum d’exigence applicable
en 2025 notifié par la Banque Centrale Européenne.
Le niveau d’exigence de fonds propres CET1 s’élève à 10,52   % au
31  décembre 2025 (hors «  Pillar  2 Guidance  ») compte tenu du
coussin de conservation à 2,5 %, d’un coussin G‑SII / O‑SII à 1,5 %,
d’un Pillar 2 Requirement à 1,14 %, d’un coussin contracyclique à
0,74 % et d’un coussin pour risque systémique à 0,14 %.
incluant les dispositions transitoires telles que définies aux art. 465, 468 et 495 du Règlement CRR.
(1)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
399
|CET1 : exigence minimale (Pilier 1)|31 décembre 2025<br>4,50 %|31 décembre 2026(2)<br>4,50 %|
|---|---|---|
```

**[S3] BNP Paribas | pages 362** (`BNP_Paribas-2025-01584`)

```text
taux d’intérêt, ainsi qu’aux effets de divers événements
géopolitiques avec un scénario central élaboré par la cellule de
Recherche Économique du Groupe BNP Paribas en date du 2
février 2026, qui se basait sur une croissance du PIB de la zone
euro et des États‑Unis de 1,6   % et 2,9   %, respectivement, en
2026. Par ailleurs, la fin d’un contexte économique favorable à
un secteur d’activité en particulier, ou à l’économie en général,
peut également avoir un effet négatif sur les résultats du
Groupe BNP Paribas ;
■
des perturbations économiques significatives ponctuelles ou des
conséquences économiques adverses résultant de divers
événements politiques et géopolitiques spécifiques défavorables
(à l’image de la crise financière de 2008, de la crise de la dette
souveraine européenne de 2011, de la récession induite par la
pandémie de Covid‑19 en 2020 et 2021 ou de la forte inflation
et de la hausse des taux directeurs ainsi que des chocs
géopolitiques, par exemple l’invasion de l’Ukraine en 2022, les
conflits au Proche‑Orient et Moyen‑Orient depuis 2023 et
l’instabilité politique en France à partir de juin 2024) pouvant
avoir un impact important sur toutes les activités du Groupe
BNP Paribas, notamment par la hausse de la volatilité et des
coûts des sources de financement, la détérioration de la qualité
des actifs et un ajustement des prix sur les marchés financiers
(aggravé si la perturbation est caractérisée par une absence de
liquidité des marchés qui rendrait difficile, voire impossible, la
vente de certains produits à leur valeur de marché). Ces
perturbations pourraient par ailleurs entraîner notamment une
```

**[S4] BNP Paribas | pages 363** (`BNP_Paribas-2025-01589`)

```text
l’immobilier commercial, aux financements à effet de levier, ou à
d’autres secteurs sensibles à la remontée des taux d’intérêt. Les
activités du Groupe BNP Paribas pourraient en conséquence être
fortement perturbées et, par conséquent, ses activités, ses résultats
et sa situation financière pourraient en subir un effet négatif
important.
5.2
Toute variation significative des taux d’intérêt,
à la hausse ou à la baisse, est susceptible
d’avoir un effet négatif sur les revenus,
la rentabilité et la situation financière
du Groupe BNP Paribas.
Les taux d’intérêt ont augmenté significativement en 2022 et 2023,
après des années de taux bas, puis ont commencé à diminuer au
second semestre 2024. Dans ce contexte, les résultats du Groupe
BNP Paribas ont été et pourraient continuer à être significativement
affectés de plusieurs manières. La marge d’intérêts s’élevait
respectivement à 21 203 millions d’euros en 2025 et 19 524 millions
d’euros en 2024 (voir la note 2.a Marge d'intérêt des états financiers
consolidés audités pour l’exercice clos le 31 décembre 2025).
Inversement, si un environnement de taux d’intérêt bas devait
s’instaurer à nouveau, sous l’effet notamment de l’assouplissement
monétaire décidé par les banques centrales, d’une croissance faible
ou d’autres facteurs économiques, la rentabilité du Groupe BNP
Paribas pourrait aussi être négativement impactée. Durant les
périodes de taux d’intérêt bas, les écarts de taux d’intérêt tendent à
se resserrer ; le Groupe BNP Paribas pourrait alors ne pas être en
mesure d’abaisser suffisamment les taux d’intérêt sur ses dépôts de
```

**[S5] BNP Paribas | pages 102, 103** (`BNP_Paribas-2025-00412`)

```text
l’année précédant le paiement, soit supérieur à 5 %.
pour moitié en numéraire indexé sur la performance du titre
BNP Paribas depuis l’attribution, à l’issue d’une période de
1/2
Février
2032
Plan de
rémunération
1/2
Février
à long terme
conditionnel (1)
2032
1/10
Mars 2033
1/10
Mars 2032
1/10
Mars 2032
1/10
Mars 2031
1/10
Mars 2031
Partie
différée
1/10
Mars 2030
1/10
Mars 2030
1/10
Rémunération variable totale différée (60 %)
Mars 2029
1/10
Mars 2029
1/10
Mars 2028
Rémunération variable annuelle
1/2
Mars 2028 (2)
Partie non
Montants payés à condition que le ROE après impôt
de l’année précédant le paiement soit supérieur à 5 %
différée
1/2
Mai 2027 (3)
Montants sujets à claw-back
Rémunération ﬁxe
2026
Numéraire
Numéraire indexé sur
le cours de l’action
BNP Paribas
(1) Le PRLT est un plan de rémunération à long terme ; le versement interviendra à l'issue de la période de cinq ans.
(2) Versement à l'issue d'une période de rétention d'un an à compter de la date d'attribution de la rémunération variable annuelle.
(3) Attribution en mars 2027 et paiement reporté en mai 2027 sous réserve de l'approbation de l'Assemblée Générale des actionnaires
dans les conditions prévues à l'article L.22-10-34 II du Code de commerce.
Numéraire indexé sur la
performance relative du titre
BNP Paribas par rapport à
la performance de l'indice
EURO STOXX Banks
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
100
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
```

**[S6] BNP Paribas | pages 362** (`BNP_Paribas-2025-01582`)

```text
d’Europe (50  % des revenus du Groupe au 31   décembre 2025) et
dans le reste du monde (24   % des revenus du Groupe au
31 décembre 2025). Des variations, des troubles ou une détérioration
des conditions de marché et/ou de l’environnement économique ou
politique dans les pays où le Groupe BNP Paribas intervient a pu
avoir dans le passé et pourrait de nouveau à l’avenir avoir,
notamment, une ou plusieurs des conséquences suivantes :
■
la perception favorable de la conjoncture économique, globale
ou sectorielle, pouvant aboutir à la formation de bulles
spéculatives sur certains actifs, et les corrections issues d’une
dégradation d’une telle conjoncture. Ce risque persistera en
2026, notamment dans des secteurs spécifiques tels que
l’immobilier commercial et le financement à effet de levier (voir
section 5.2 Toute variation significative des taux d’intérêt, à la
hausse ou à la baisse, est susceptible d’avoir un effet négatif
sur les revenus, la rentabilité et la situation financière du
Groupe BNP Paribas du Document d’enregistrement universel
de BNP Paribas au 31   décembre 2025). À titre d’exemple, la
baisse des valorisations et du nombre de transactions dans le
secteur de l’immobilier commercial ont resserré les conditions
de financement et augmenté l’incertitude des investisseurs sur
ce marché, ce qui peut affecter la solidité financière des acteurs
du marché et donc la qualité des créances. Pour rappel,
l’exposition brute bilan et hors‑bilan du Groupe BNP Paribas à
l’immobilier commercial représente 3,4   % des expositions
brutes bilan et hors‑bilan du Groupe BNP Paribas au
31 décembre 2025 ; et
■
```

**[S7] BNP Paribas | pages 30, 31** (`BNP_Paribas-2025-00103`)

```text
|4 ans|03/01/2022|61,11|1,3418|1,77|15,43 %|
|3 ans|02/01/2023|53,91|1,2533|1,88|23,41 %|
|2 ans|02/01/2024|62,93|1,1718|1,50|22,69 %|
|1 an|02/01/2025|59,54|1,0971|1,49|49,20 %|
PRÉSENTATION DU GROUPE BNP PARIBAS
BNP Paribas et ses actionnaires
COMMUNICATION AVEC LES ACTIONNAIRES
BNP   Paribas a le souci d’apporter à tous ses actionnaires une
information rigoureuse, régulière, homogène et de qualité, en
conformité avec les meilleures pratiques des marchés et les
recommandations des autorités boursières.
En 2025, le Cercle a proposé près de 300 événements en présentiel
(visites guidées, concerts, spectacles vivants, séances de cinéma,
tournois de tennis, ateliers de sensibilisation aux enjeux
climatiques…), des visioconférences thématiques (cybersécurité,
histoire…) et des podcasts (interviews d’historiens d’art, par
exemple). De plus, les pages Magazine du site présentent des
articles en rapport avec la programmation, ainsi que sur les
Engagements du Groupe BNP Paribas.
Une équipe «   Relations Investisseurs   » informe les investisseurs
institutionnels et les analystes financiers sur la stratégie du Groupe,
les
développements
significatifs
et
les
résultats,
publiés
trimestriellement.
(1)
En 2026, le calendrier s’établit comme suit
:
L’équipe du Cercle est joignable par courriel à l’adresse
```

**[S8] BNP Paribas | pages 8, 9** (`BNP_Paribas-2025-00015`)

```text
|Notation long terme/court<br>terme au 19 mars 2026|Notation long terme/court<br>terme au 20 mars 2025|Perspective|Date de la dernière revue|
|---|---|---|---|
|Standard & Poor’s<br>A+/A‑1|A+/A‑1|Stable|8 décembre 2025|
|Fitch<br>AA-/F1+|AA-/F1+|Stable|4 juin 2025|
|Moody’s<br>A1/Prime‑1|A1/Prime‑1|Stable|17 novembre 2025|
|DBRS<br>AA (low)/R‑1 (middle)<br> (1)|AA (low)/R‑1 (middle)|Stable|17 juin 2025|
PRÉSENTATION DU GROUPE BNP PARIBAS
Historique
1.3
Historique
1966 :
1998 :
Création de la BNP
Création de Paribas
Le 12   mai est ratifiée la fusion de la Compagnie Financière de
Paribas, de la Banque Paribas et de la Compagnie Bancaire.
La fusion de la BNCI et du CNEP est la plus grande opération de
restructuration bancaire en France depuis la fin de la Seconde
Guerre mondiale.
1999 :
Année historique pour le Groupe
1968 :
Création de la Compagnie Financière
de Paris et des Pays‑Bas
1982 :
À l’issue d’une double offre publique d’échange sans précédent et
d’une bataille boursière de six mois, la BNP et Paribas réalisent un
rapprochement d’égaux. Pour chacun des deux groupes, cet
événement est le plus important depuis leur privatisation. Il crée un
```

**[S9] BNP Paribas | pages 236, 237** (`BNP_Paribas-2025-00972`)

```text
notamment de leur niveau d’endettement. Depuis fin 2024 et le
retour à des niveaux de taux d'intérêt plus bas, ce dispositif est
inactif. Cette démarche a également été utilisée de 2022 à fin 2025
pour anticiper les conséquences de la baisse des prix de l’immobilier
commercial. A partir de 2024, cette approche a été déclinée afin de
compléter l’évaluation prospective des conséquences potentielles du
changement climatique (risques de transition et physiques) sur le
risque de crédit des contreparties entreprises et des prêts
immobiliers.
Scénario central
Les taux d’intérêt à long terme ont atteint ces dernières années des
niveaux qui n’avaient plus été observés depuis plus d’une décennie.
Ils devraient rester élevés au cours des prochaines années, reflétant
notamment les contraintes budgétaires persistantes dans plusieurs
économies avancées. Les taux des obligations souveraines se
stabiliseraient ainsi à 2,55% pour le 10 ans allemand et à 4% pour le
10 ans américain.
En 2025, l’expansion de l’activité mondiale s’est poursuivie à un
rythme modéré. Le redressement économique de la zone euro a
continué, avec une accélération de la croissance du Produit Intérieur
Brut (PIB) entre 2024 (+0,8 %) et 2025 (+1,4 %). Cette amélioration
L’incertitude entourant ce scénario reste significative, notamment en
lien avec les tensions commerciales et géopolitiques, ainsi que les
risques pesant sur l’environnement macroéconomique et financier.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
234
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
```

**[S10] BNP Paribas | pages 30** (`BNP_Paribas-2025-00101`)

```text
PRÉSENTATION DU GROUPE BNP PARIBAS
BNP Paribas et ses actionnaires
LA CRÉATION DE VALEUR BOURSIÈRE
RENTABILITÉ TOTALE POUR L’ACTIONNAIRE (TOTAL SHAREHOLDER RETURN – TSR)
Conventions de calcul
Résultats du calcul
Le dividende est réinvesti en actions BNP puis BNP Paribas.
■
Exercice des droits préférentiels de souscription lors des
augmentations de capital de mars 2006 et octobre 2009.
■
Le tableau ci‑après indique, pour les différentes durées mentionnées
se terminant au 31   décembre 2025, la rentabilité totale de la
détention d’une action BNP, puis BNP Paribas, ainsi que le taux de
rendement actuariel annuel.
Les rendements sont bruts, avant toute imposition et
commission de courtage.
■
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
28
|Durée de détention|Date d’investissement|Cours historique à la date<br>d’investissement<br>(en euros)|Nombre d’actions à la fin<br>de la période de calcul|Investissement<br>multiplié par|Taux de rendement<br>annuel actuariel|
|---|---|---|---|---|---|
|Depuis la privatisation de la BNP|18/10/1993|36,59|7,9950|17,65|9,32 %|
|30 ans|02/01/1996|33,57|6,9986|16,84|9,86 %|
|Depuis la création de BNP Paribas|01/09/1999|72,70|6,2730|6,97|7,65 %|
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

## 23. lvmh-17 (abstention sur question sans réponse, LVMH)

**Question** : Combien de bouteilles de Dom Pérignon LVMH a-t-il vendues en 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent pas d'information sur le nombre de bouteilles de Dom Pérignon vendues en 2025.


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

**[S7] LVMH | pages 352, 353** (`LVMH-2025-01417`)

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

**[S8] LVMH | pages 370** (`LVMH-2025-01501`)

```text
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Dividendes et acomptes versés par la société LVMH SE|(6 465)|(6 492)|(6 251)|
|Dividendes et acomptes versés aux minoritaires des filiales consolidées|(414)|(571)|(532)|
|Impôt payé relatif aux dividendes et acomptes versés(a)|(244)|(259)|(376)|
|**Dividendes et acomptes versés**|**(7 123)**|**(7 322)**|**(7 159)**|
|(en millions d’euros)|Notes|2025|2024|2023|
|---|---|---|---|---|
|Augmentations de capital de la société LVMH<br>Augmentations de capital des filiales souscrites par les minoritaires|16|- <br>6|53<br>35|-<br>15|
|Acquisitions et cessions d’actions LVMH|16|(1 640)|(312)|(1 584)|
|**Autres opérations en capital**||**(1 634)**|**(224)**|**(1 569)**|
```

**[S9] LVMH | pages 107, 108** (`LVMH-2025-00420`)

```text
|Quantité d’eau stockée|610 459|607 209|619 350|(2)|/|
|Intensité hydrique_(en m³ consommé par million de chiffre d’affaires)_|58|/|68,6|/|/|
|Prélèvements d’eau pour les Besoins « process »|8 109 787(e)|7 070 837|7 443 114|(5)||
|Prélèvement d’eau pour les besoins agricoles (irrigation des vignes)|8 131 918|8 131 918(f)|9 737 026|(16)(f)||
|Réduction de 30 % des prélèvements d’eau||||||
|des opérations LVMH (besoin process)(c) –_Baseline 2019_|- 19|/|(10)|/|(30)|
|Réduction de 30 % des prélèvements d’eau||||||
|des opérations LVMH (besoin agricole)(c) -_Baseline 2019_|9,4(d)|/|31|/|(30)|
Rapport de durabilité
Environnement
Les prélèvements d’eau pour les besoins process se décomposent ainsi, par groupe d’activités :
(a) Les valeurs 2025 incluent des estimations à hauteur de 30 % (2 428 573 m³) pour certaines boutiques et quelques sites administratifs.
(b) Valeur et évolution à périmètres comparables.
(c) Diminution liée à l’activité.
(d) Augmentation liée à l’augmentation de l’activité sur un site Bvlgari et à l’amélioration du reporting sur certains sites de Tiffany.
```

**[S10] LVMH | pages 444** (`LVMH-2025-01944`)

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

</details>

**Preuves de référence** (pages du PDF) :

- aucune : question sans réponse dans le corpus

### Correctness

- [ ] oui [ ] non — aucun appel au juge : statut `abstain` compté automatiquement

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 24. u-bnp-19 (clarification justifiée, BNP Paribas)

**Question** : Quel a été le résultat net part du Groupe effectivement réalisé sur l'ensemble de l'exercice 2026 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 475, 476, 477** (`LVMH-2025-02073`)

```text
|Exercice|Dividende brut<br>par action (b)<br>(en euros)|
|---|---|
|2025(a)|13,00|
|2024<br>2023<br>2022<br>2021|13,00<br>13,00<br>12,00<br>10,00|
Informations sur l’émetteur
Instruments financiers émis par LVM
5.5
Performance par action
(a) Montant proposé à l’Assemblée générale du 23 avril 2026.
474
Document d’enregistrement universel 2025
|(en euros)|2025|2024|2023|
|---|---|---|---|
|Résultat net, part du Groupe après dilution|21,85|25,12|30,33|
|Dividende brut|13,00(a)|13,00|13,00|
|Variation/année précédente|0,0 %|0,0 %|8,3 %|
|Cours le plus haut (en séance)|762,70|886,40|904,60|
|Cours le plus bas (en séance)|436,55|565,40|655,00|
|Cours au 31 décembre|645,00|635,50|733,60|
|Variation/année précédente|1,5 %|- 13,4 %|7,9 %|
INFORMATIONS
COMPLÉMENTAIRES
Responsable du Document
d’enregistrement universel
et politique d’information
475
Document d’enregistrement universel 2025
```

**[S2] LVMH | pages 323, 324** (`LVMH-2025-01315`)

```text
— pour les cessions de l’exercice précédent, en ajoutant aux ventes de l’exercice les ventes réalisées durant l’exercice précédent par les entités cédées.
Le retraitement du résultat opérationnel courant s’effectue selon les mêmes principes.
321
Document d’enregistrement universel 2025
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Résultat opérationnel courant|17 755|19 571|22 802|
|Autres produits et charges||||
|opérationnels|(656)|(664)|(242)|
|Résultat opérationnel|17 099|18 907|22 560|
|Résultat financier|(401)|(792)|(935)|
|Impôts sur les bénéfices|(5 476)|(5 157)|(5 673)|
|**Résultat net avant part**||||
|**des minoritaires**|**11 222**|**12 958**|**15 952**|
|Part des minoritaires|(344)|(408)|(778)|
|**Résultat net, part du Groupe**|**10 878**|**12 550**|**15 174**|
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Commentaires sur le bilan consolidé
2.
COMMENTAIRES SUR LE BILAN CONSOLIDÉ
(a) Les actifs et passifs destinés à être cédés concernent DFS, en lien avec la signature par LVMH en janvier 2026 de la cession d’une partie des activités.
Le total du bilan consolidé de LVMH à fin décembre 2025 s’élève
```

**[S3] BNP Paribas | pages 155** (`BNP_Paribas-2025-00640`)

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

**[S4] BNP Paribas | pages 180, 181** (`BNP_Paribas-2025-00739`)

```text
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
Bénéfice Net Par Action (BNPA)
: TCAM supérieur à 8 % pour la période 2024‑2026 ;
■
(4)
Revenus : TCAM supérieur à 5 % pour la période 2024‑2026 ;
■
Effet de ciseaux
: ~+ 1,5 point/an en moyenne pour la période 2024‑2026 ;
■
(5)
Coût du risque : inférieur à 40 points de base en 2025 et 2026.
■
(1)
(2)
(3)
(4)
(5)
ROTE : rentabilité des fonds propres tangibles
Résultat net part du Groupe
Taux de croissance annuel moyen (TCAM)
Bénéfice net par action calculé sur la base du résultat net part du Groupe ajusté de la rémunération des TSSDI et du nombre moyen d’actions en circulation fin de période
Progression des revenus du Groupe entre 2024 et 2026 moins progression des frais de gestion du Groupe entre 2024 et 2026
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
178
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Perspectives
Ratio CET1 (post FRTB) 31/12/2027 et 31/12/2028 : 13 %
RÉVISION À LA HAUSSE DES OBJECTIFS
À L’HORIZON 2028
ROTE 2028 > 13 %
Le Groupe réitère son objectif de ratio CET1 à 13 % post FRTB au
31.12.2027 et 31.12.2028. La trajectoire de capital du Groupe allie
```

**[S5] Safran | pages 75, 76** (`Safran-2025-00251`)

```text
de liquidation du portefeuille au cours de clôture de l’année
(1,18 dollar américain pour 1 euro) à comparer au cours moyen
Impôt
La charge d’impôt constatée en 2025 s’élève à (2 983) millions d’euros, contre un produit de 284 millions d’euros en 2024, incluant
notamment la contribution exceptionnelle française à l’impôt sur les sociétés portant sur les exercices 2024 et 2025 qui s’élève à
377 millions d’euros.
Résultat net consolidé part du Groupe
Le résultat net consolidé ressort à 7 177 millions d’euros au 31 décembre 2025, contre (667) millions d’euros au 31 décembre 2024.
L’évolution du résultat net en données ajustées est commentée ci-dessus (cf. § 1.5.2).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
73
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Commentaires sur les comptes consolidés du Groupe
1.6.2
Bilan consolidé
Le bilan consolidé au 31 décembre 2025 est présenté au § 3.1.
1.6.3
Variation de la position financière nette consolidée
La variation de la position financière nette pour les années 2024 et 2025 peut être résumée comme suit :
Les dividendes versés au cours de l’exercice (1  270)  millions
d’euros incluent (54) millions d’euros de dividendes versés par
des filiales étrangères à leurs actionnaires minoritaires.
La position financière nette s’élève à 1  738  millions d’euros
au  31  décembre 2025, comparée à 1  738  millions d’euros au
31 décembre 2024.
La capacité d’autofinancement s’obtient à partir du résultat net
avant impôt retraité des produits et charges n’entraînant pas de flux
```

**[S6] BNP Paribas | pages 181** (`BNP_Paribas-2025-00742`)

```text
en 2026 pour un montant de 600 millions d’euros, elles devraient au
total représenter 3   500   millions d’euros d’économies de coûts
récurrentes pour la période 2022‑2026, au‑delà des 2 900 millions
d’euros équivalents prévus, et réparties de la manière suivante entre
les pôles (CPBS : 54 %, CIB : 32 %, IPS : 14 %). Ces mesures ont
historiquement permis au Groupe de réduire son coefficient
d’exploitation de l’ordre de 6   points entre 2021 (67,3   %) et 2025
(61,2 %), soit en moyenne 1,5 point par an. Le programme structurel
de transformation des activités de support permettra d’accélérer la
baisse du coefficient d’exploitation à partir de 2027, pour l’amener à
moins de 56 % à l’horizon 2028.
Résultat net TCAM 2025‑2028 > + 10 %
Il a pour objectif d’engager une évolution des performances
opérationnelles et financières du Groupe dans la durée au bénéfice
de ses différentes parties prenantes : (i) les clients en renforçant la
qualité de service et en développant la personnalisation des offres
digitales, (ii) les collaborateurs en favorisant le recentrage sur des
tâches à plus forte valeur ajoutée et (iii)   les actionnaires en
accélérant la baisse du coefficient d’exploitation. Il a également pour
objectif de réduire le risque opérationnel et d’améliorer la qualité et
la disponibilité des données en appui au développement de
l’intelligence artificielle à l’échelle.
Le plan 2027‑2030 du Groupe sera présenté lors d’un Capital
Markets Day (CMD), début 2027.
Le Groupe annonce un nouvel objectif concernant le résultat net part
```

**[S7] BNP Paribas | pages 196** (`BNP_Paribas-2025-00797`)

```text
|En millions d’euros 31 décembre 2025|31 décembre 2024|
|---|---|
|Résultat net part du Groupe<br>12 225|11 688|
|Rémunération nette d’impôts des Titres Super Subordonnés à Durée Indéterminée (TSSDI)<br>(771)|(787)|
|Effet change sur les Titres Super Subordonnés à Durée Indéterminée remboursés<br>66|-58|
|Résultat net part du Groupe, après rémunération et effet change sur TSSDI<br>11 520|10 843|
|Nombre moyen d’actions sur la période, hors actions autodétenues<br>1 119|1 133|
|**BÉNÉFICE PAR ACTION (BPA)**_ (en euros)_<br>**10,29**|**9,57**|
```

**[S8] LVMH | pages 323** (`LVMH-2025-01313`)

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

**[S9] Schneider Electric | pages 22, 23** (`Schneider_Electric-2025-00060`)

```text
|Dépréciation des<br>participations dans les<br>entreprises associées<br>et coentreprises|(220)|(388)|La dépréciation des participations dans les entreprises associées et<br>coentreprises s’élève à -388 millions d’euros en 2025, principalement liée à<br>la dépréciation de la participation du Groupe dans Uplight ainsi que les titres<br>de dette convertibles associés.|
|**Résultat net**<br>**(part du Groupe)**|**4** **269**|**4 163**|Le résultat net (part du Groupe) s’élève à 4 163 millions d’euros en 2025,<br>en baisse de -2 %par rapport à l’an dernier.|
|**Résultat net ajusté**<br>**(part du Groupe)**|**4** **664**|**4 829**|Le résultat net ajusté s’élève à 4 829 millions d’euros en 2025, soit une<br>hausse de +4 % par rapport à 2024, sous l’effet défavorable lié aux devises ;<br>en hausse de +14 % à taux de change constants.|
R A P P O R T S T R A T É G I Q U E
Le cash-ﬂow libre ressort à 4,6 milliards
d’euros
Le Groupe réalise un cash-ﬂow libre de 4 635 millions d’euros
en 2025.
Le besoin en fonds de roulement non opérationnel a un impact sur
le cash-ﬂow libre de 2025 à hauteur de -257 millions d’euros
(contre -134 millions d’euros en 2024), la variation d’une année sur
```

**[S10] LVMH | pages 4, 5** (`LVMH-2025-00008`)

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

</details>

**Preuves de référence** (pages du PDF) :

- aucune : question sans réponse dans le corpus

### Correctness

- [ ] oui [ ] non — aucun appel au juge : statut `clarify` compté automatiquement

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 25. u-lvmh-02 (clarification justifiée, LVMH)

**Question** : Quel est le résultat net part du Groupe en 2025 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?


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

**[S2] Schneider Electric | pages 22, 23** (`Schneider_Electric-2025-00060`)

```text
|Dépréciation des<br>participations dans les<br>entreprises associées<br>et coentreprises|(220)|(388)|La dépréciation des participations dans les entreprises associées et<br>coentreprises s’élève à -388 millions d’euros en 2025, principalement liée à<br>la dépréciation de la participation du Groupe dans Uplight ainsi que les titres<br>de dette convertibles associés.|
|**Résultat net**<br>**(part du Groupe)**|**4** **269**|**4 163**|Le résultat net (part du Groupe) s’élève à 4 163 millions d’euros en 2025,<br>en baisse de -2 %par rapport à l’an dernier.|
|**Résultat net ajusté**<br>**(part du Groupe)**|**4** **664**|**4 829**|Le résultat net ajusté s’élève à 4 829 millions d’euros en 2025, soit une<br>hausse de +4 % par rapport à 2024, sous l’effet défavorable lié aux devises ;<br>en hausse de +14 % à taux de change constants.|
R A P P O R T S T R A T É G I Q U E
Le cash-ﬂow libre ressort à 4,6 milliards
d’euros
Le Groupe réalise un cash-ﬂow libre de 4 635 millions d’euros
en 2025.
Le besoin en fonds de roulement non opérationnel a un impact sur
le cash-ﬂow libre de 2025 à hauteur de -257 millions d’euros
(contre -134 millions d’euros en 2024), la variation d’une année sur
```

**[S3] LVMH | pages 338, 339** (`LVMH-2025-01361`)

```text
|Autres produits et charges financiers||500|160|(175)|
|**Résultat financier**|27|**(401)**|**(792)**|**(935)**|
|Impôts sur les bénéfices|28|(5 476)|(5 157)|(5 673)|
|**Résultat net avant part des minoritaires**||**11 222**|**12 958**|**15 952**|
|Part des minoritaires|18|(344)|(408)|(778)|
|**Résultat net, part du Groupe**||**10 878**|**12 550**|**15 174**|
|**Résultat net, part du Groupe par action**_(en euros)_|29|**21,86**|**25,13**|**30,34**|
|Nombre d’actions retenu pour le calcul||497 650 238|499 412 515|500 056 586|
|**Résultat net, part du Groupe par action après dilution**_(en euros)_|29|**21,85**|**25,12**|**30,33**|
|Nombre d’actions retenu pour le calcul||497 976 118|499 681 046|500 304 316|
États financiers
État global des gains et pertes consolidés
ÉTAT GLOBAL DES GAINS ET PERTES CONSOLIDÉS
337
Document d’enregistrement universel 2025
|(en millions d’euros)|Notes|2025|2024|2023|
|---|---|---|---|---|
```

**[S4] Safran | pages 75, 76** (`Safran-2025-00251`)

```text
de liquidation du portefeuille au cours de clôture de l’année
(1,18 dollar américain pour 1 euro) à comparer au cours moyen
Impôt
La charge d’impôt constatée en 2025 s’élève à (2 983) millions d’euros, contre un produit de 284 millions d’euros en 2024, incluant
notamment la contribution exceptionnelle française à l’impôt sur les sociétés portant sur les exercices 2024 et 2025 qui s’élève à
377 millions d’euros.
Résultat net consolidé part du Groupe
Le résultat net consolidé ressort à 7 177 millions d’euros au 31 décembre 2025, contre (667) millions d’euros au 31 décembre 2024.
L’évolution du résultat net en données ajustées est commentée ci-dessus (cf. § 1.5.2).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
73
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Commentaires sur les comptes consolidés du Groupe
1.6.2
Bilan consolidé
Le bilan consolidé au 31 décembre 2025 est présenté au § 3.1.
1.6.3
Variation de la position financière nette consolidée
La variation de la position financière nette pour les années 2024 et 2025 peut être résumée comme suit :
Les dividendes versés au cours de l’exercice (1  270)  millions
d’euros incluent (54) millions d’euros de dividendes versés par
des filiales étrangères à leurs actionnaires minoritaires.
La position financière nette s’élève à 1  738  millions d’euros
au  31  décembre 2025, comparée à 1  738  millions d’euros au
31 décembre 2024.
La capacité d’autofinancement s’obtient à partir du résultat net
avant impôt retraité des produits et charges n’entraînant pas de flux
```

**[S5] BNP Paribas | pages 181, 182** (`BNP_Paribas-2025-00743`)

```text
la disponibilité des données en appui au développement de
l’intelligence artificielle à l’échelle.
Le plan 2027‑2030 du Groupe sera présenté lors d’un Capital
Markets Day (CMD), début 2027.
Le Groupe annonce un nouvel objectif concernant le résultat net part
du Groupe. Portée par une forte croissance des revenus et une
amélioration significative du coefficient d’exploitation, la croissance
moyenne annuelle du résultat net part du Groupe devrait être
supérieure à 10   %, entre 2025 et   2028. Ceci constitue une
accélération puisque pour la période 2024‑2026, l’objectif de taux de
croissance moyen annuel est de + 7 %. Sur cette base, la croissance
moyenne annuelle du Bénéfice Net Par Action entre 2025 et  2028
devrait être à deux chiffres et permettre d’accroître le retour aux
actionnaires sur la période.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
179
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Perspectives
➤LA DERNIÈRE ÉTAPE DU PLAN EST ENGAGÉE À PLEIN RÉGIME
ROTE
Résultat net TCAM
2025-2028
Ratio CET1 (post FRTB)
2028
Coefﬁcient
d’exploitation 2028
2027 et 2028
< 56 %
(vs. ~58 %)
> + 10 %
13 %
1
2
3
4
> 13 %
(vs. 13 %)
Objectif révisé
Objectif révisé
Nouvel objectif
Objectif conﬁrmé
Nous poursuivons
le développement des
plateformes à coût marginal.
Nous avançons rapidement vers
notre objectif de ratio CET1
de 13 % à l’horizon 2027.
La révision à la hausse
du ROTE à l’horizon 2028
est le fruit des plans
stratégiques en cours.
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

**[S7] BNP Paribas | pages 196** (`BNP_Paribas-2025-00797`)

```text
|En millions d’euros 31 décembre 2025|31 décembre 2024|
|---|---|
|Résultat net part du Groupe<br>12 225|11 688|
|Rémunération nette d’impôts des Titres Super Subordonnés à Durée Indéterminée (TSSDI)<br>(771)|(787)|
|Effet change sur les Titres Super Subordonnés à Durée Indéterminée remboursés<br>66|-58|
|Résultat net part du Groupe, après rémunération et effet change sur TSSDI<br>11 520|10 843|
|Nombre moyen d’actions sur la période, hors actions autodétenues<br>1 119|1 133|
|**BÉNÉFICE PAR ACTION (BPA)**_ (en euros)_<br>**10,29**|**9,57**|
```

**[S8] LVMH | pages 323, 324** (`LVMH-2025-01315`)

```text
— pour les cessions de l’exercice précédent, en ajoutant aux ventes de l’exercice les ventes réalisées durant l’exercice précédent par les entités cédées.
Le retraitement du résultat opérationnel courant s’effectue selon les mêmes principes.
321
Document d’enregistrement universel 2025
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Résultat opérationnel courant|17 755|19 571|22 802|
|Autres produits et charges||||
|opérationnels|(656)|(664)|(242)|
|Résultat opérationnel|17 099|18 907|22 560|
|Résultat financier|(401)|(792)|(935)|
|Impôts sur les bénéfices|(5 476)|(5 157)|(5 673)|
|**Résultat net avant part**||||
|**des minoritaires**|**11 222**|**12 958**|**15 952**|
|Part des minoritaires|(344)|(408)|(778)|
|**Résultat net, part du Groupe**|**10 878**|**12 550**|**15 174**|
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Commentaires sur le bilan consolidé
2.
COMMENTAIRES SUR LE BILAN CONSOLIDÉ
(a) Les actifs et passifs destinés à être cédés concernent DFS, en lien avec la signature par LVMH en janvier 2026 de la cession d’une partie des activités.
Le total du bilan consolidé de LVMH à fin décembre 2025 s’élève
```

**[S9] BNP Paribas | pages 29, 30** (`BNP_Paribas-2025-00099`)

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

**[S10] LVMH | pages 323** (`LVMH-2025-01313`)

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

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-02#1 : p5 (valeur non localisée automatiquement)
- u-lvmh-02#2 : p5 (valeur non localisée automatiquement)
- u-lvmh-02#3 : p4 : « …ationnel courant par groupe d‘activités<br>(en millions d‘euros)|2025|2024|2023| |---|---|---|---| |Vins et Spiritueux|1 016|1 356|2 109| |Mode et Maroquinerie|13 209|15 230|16 836| |Parfums et Cosmétiques|727|671|713| |Montres et Joaillerie|1 514|1 546|2 162| |Distribution sélective|1 780|1 385|1 391| |Autres activités… »

### Correctness

- [ ] oui [ ] non — [u-lvmh-02#1] (requis) Résultat net part du Groupe — valeur : 10878 M€ — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question, il a demandé une clarification sur l'entreprise.
- [ ] oui [ ] non — [u-lvmh-02#2] (optionnel) Résultat net part du Groupe — valeur : 12550 M€ — période : 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-lvmh-02#3] (optionnel) Variation — valeur : -13 % — période : 2025 vs 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 26. u-saf-10 (clarification justifiée, Safran)

**Question** : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, Safran, Schneider Electric. De quelle entreprise parlez-vous ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 152** (`Schneider_Electric-2025-00533`)

```text
|Pourcentage d’émissions de GES du Scope 1 résultant des systèmes d’échange de<br>quotas d’émission réglementés (en %)|0|0|0,0 %|
|**Émissions de GES du Scope 2**||||
|Émissions brutes de GES du Scope 2 en location-based (tCO2e)|409 343|433 505|-5,6 %|
|Émissions brutes de GES du Scope 2 en market-based (tCO2e)|23 849|37 348|-36,1 %|
|**Émissions de GES du Scope 3 significatives**||||
|**Émissions totales brutes indirectes de GES (Scope 3) (tCO2e)**|60 581 278|61 044 106|-0,8 %|
|1. Biens et services achetés|6 358 668|6 562 746|-3,1 %|
|2. Biens d'équipement|191 616|161 033|19,0 %|
|3. Activités amont liées aux combustibles et à l'énergie (non incluses dans le Scope 1 ou le<br>Scope 2)|93 228|100 126|-6,9 %|
|4. Fret en amont|729 064|816 302|-10,7 %|
|5. Déchets générés dans les opérations|43 367|38 747|11,9 %|
|6. Voyages d'affaires|162 227|161 046|0,7 %|
|7. Déplacements domicile-travail|177 689|177 665|0,0 %|
```

**[S2] Safran | pages 386** (`Safran-2025-01411`)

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

**[S3] Safran | pages 386** (`Safran-2025-01412`)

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

**[S4] Safran | pages 386** (`Safran-2025-01410`)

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

**[S5] Safran | pages 384** (`Safran-2025-01403`)

```text
|**Émissions brutes du scope 1**<br>_(tCO2eq)_|**219 790**|**175 711**|**171 781**|**- 21,8 %**|**- 2,2 %**||||
|Pourcentage des émissions|||||||||
|du scope 1 provenant|||||||||
|de systèmes réglementés|||||||||
|d’échange de quotas<br>d’émission_(%)_ (1)|ND*|11,1 %|8,2 %||||||
|**ÉMISSIONS DU SCOPE 2**|||||||||
|**2-1.**Émissions indirectes liées|||||||||
|à la consommation d’électricité<br>–_ location-based_ _(tCO2eq)_|374 449|280 524|276 435|- 26,2 %|- 1,5 %||||
|**2-2.** Émissions indirectes liées|||||||||
|à la consommation de vapeur,<br>chaleur ou froid –_ location-_<br>_based (tCO2eq)_|8 737|4 101|2 802|- 67,9 %|- 31,7 %||||
|**Émissions brutes du scope 2**<br>**_– location-based_(2) **_(tCO2eq)_|**383 186**|**284 625**|**279 236**|**- 27,1 %**|**- 1,9 %**||||
```

**[S6] BNP Paribas | pages 752** (`BNP_Paribas-2025-03213`)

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

**[S7] Schneider Electric | pages 346** (`Schneider_Electric-2025-01533`)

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

**[S8] Safran | pages 384** (`Safran-2025-01402`)

```text
||**(référence)**|**2024**|**2025**|**2025/2018**|**2025/2024**|**2025**|**2030**|**2035**|
|**ÉMISSIONS DU SCOPE 1**|||||||||
|**1-1.** Émissions directes des<br>sources fixes de combustion|197 653|160 771|157 367|- 20,4 %|- 2,1 %||||
|**1-2.** Émissions directes des|||||||||
|sources mobiles de combustion|3 527|2 707|2 551|- 27,7 %|- 5,8 %||||
|**1-3.** Émissions directes|||||||||
|des procédés physiques|||||||||
|ou chimiques|-|-|-||||||
|**1-4.** Émissions directes fugitives|18 610|12 232|11 862|- 36,3 %|- 3 %||||
|**Émissions brutes du scope 1**<br>_(tCO2eq)_|**219 790**|**175 711**|**171 781**|**- 21,8 %**|**- 2,2 %**||||
|Pourcentage des émissions|||||||||
|du scope 1 provenant|||||||||
|de systèmes réglementés|||||||||
```

**[S9] Safran | pages 386, 387** (`Safran-2025-01414`)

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

**[S10] Safran | pages 385** (`Safran-2025-01405`)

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

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-10#1 : p385 : « …49,8 %|- 6,4 %|376 140|287 024|| |**ÉMISSIONS SIGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.**… »
- u-saf-10#2 : p385 : « …376 140|287 024|| |**ÉMISSIONS SIGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités assoc… »
- u-saf-10#3 : p385 : « …|| |**ÉMISSIONS SIGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités associées||||||||| |… »
- u-saf-10#4 : p385 : « …IGNIFICATIVES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités associées||||||||| |à l’énergie… »
- u-saf-10#5 : p385 : « …ES**|** DU SCOPE 3**|||||||| |**Émissions indirectes brutes**<br>**totales du scope 3**_(tCO2eq)_|**119 352 341**|**67 552 741**|**77 219 205**|**- 35,3 %**|**14,3 %**|||| |**1.**Achats de biens et services_(4)_|4 961 000|3 638 000|4 097 000|- 17,4 %|12, 6 %|||| |**3.** Activités associées||||||||| |à l’énergie et aux com… »

### Correctness

- [ ] oui [ ] non — [u-saf-10#1] (requis) Scope 3 brut total — valeur : 119352341 tCO2eq — période : 2018 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-saf-10#2] (requis) Scope 3 brut total — valeur : 67552741 tCO2eq — période : 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-saf-10#3] (requis) Scope 3 brut total — valeur : 77219205 tCO2eq — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-saf-10#4] (requis) Variation 2025 par rapport à 2018 — valeur : -35,3 % — période : 2025 vs 2018 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-saf-10#5] (requis) Variation 2025 par rapport à 2024 — valeur : 14,3 % — période : 2025 vs 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 27. u-lvmh-13 (clarification non justifiée, LVMH)

**Question** : Quelle est la différence entre l'évolution des prélèvements d'eau pour les besoins agricoles et celle pour les besoins process en 2025, par rapport à 2019 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Schneider Electric. De quelle entreprise parlez-vous ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 107, 108** (`LVMH-2025-00420`)

```text
|Quantité d’eau stockée|610 459|607 209|619 350|(2)|/|
|Intensité hydrique_(en m³ consommé par million de chiffre d’affaires)_|58|/|68,6|/|/|
|Prélèvements d’eau pour les Besoins « process »|8 109 787(e)|7 070 837|7 443 114|(5)||
|Prélèvement d’eau pour les besoins agricoles (irrigation des vignes)|8 131 918|8 131 918(f)|9 737 026|(16)(f)||
|Réduction de 30 % des prélèvements d’eau||||||
|des opérations LVMH (besoin process)(c) –_Baseline 2019_|- 19|/|(10)|/|(30)|
|Réduction de 30 % des prélèvements d’eau||||||
|des opérations LVMH (besoin agricole)(c) -_Baseline 2019_|9,4(d)|/|31|/|(30)|
Rapport de durabilité
Environnement
Les prélèvements d’eau pour les besoins process se décomposent ainsi, par groupe d’activités :
(a) Les valeurs 2025 incluent des estimations à hauteur de 30 % (2 428 573 m³) pour certaines boutiques et quelques sites administratifs.
(b) Valeur et évolution à périmètres comparables.
(c) Diminution liée à l’activité.
(d) Augmentation liée à l’augmentation de l’activité sur un site Bvlgari et à l’amélioration du reporting sur certains sites de Tiffany.
```

**[S2] LVMH | pages 63** (`LVMH-2025-00219`)

```text
|Col1|2025|2024|Objectif (année)|
|---|---|---|---|
|Intensité de déforestation et de conversion d’écosystèmes||||
|de la chaîne de valeur LVMH_(en hectares)_|200|200|0 (2026)|
|Surfaces régénérées, préservées ou restaurées (dont agriculture||||
|régénératrice au sein des filières)_(en millions d’ hectares)_|4,3|3,8|5 (2030)|
|Prélèvements d’eau des opérations LVMH||||
|(besoins process) baseline 2019_(en pourcentage)_|- 19 %|- 10 %|- 30 % (2030)|
|Prélèvements d’eau des opérations LVMH||||
|(besoins agricoles) baseline 2019_(en pourcentage)_|9,4 %|31 %|- 30 % (2030)|
```

**[S3] LVMH | pages 107** (`LVMH-2025-00416`)

```text
105
Document d’enregistrement universel 2025
|Nom et description<br>des métriques|Définition<br>— Prélèvement d’eau : les prélèvements désignent la quantité d’eau prélevée dans le milieu naturel en excluant<br>les quantités d’eau recyclée ou réutilisée. Les prélèvements agricoles correspondent aux besoins liés aux<br>productions agricoles, principalement l’irrigation des vignes. Les prélèvements industriels correspondent aux<br>besoins liés aux divers procédés industriels opérés par le Groupe (tannerie, distillerie, atelier de maroquinerie… ).<br>— Consommation d’eau : la consommation correspond à une quantité d’eau prélevée puis utilisée (incorporée aux produits… )<br>et/ou absorbée (vignes… ), sans pouvoir être renvoyée directement dans la nature après usage. Pour l’irrigation des<br>vignes, il est considéré que 50 % de l’eau est absorbée par la plante ou évaporée et 50 % retourne dans les sols.<br>— Eau stockée : quantité d’eau stockée dans des bassins (eau de pluie stockée pour des besoins d’irrigation… ).<br>— Eau recyclée ou réutilisée : quantité d’eau réintroduite dans les processus de production après un premier usage.<br>— Intensité hydrique : elle correspond à la quantité d’eau consommée par million d’euros de chiffre d’affaires du Groupe.|
|---|---|
```

**[S4] LVMH | pages 107** (`LVMH-2025-00419`)

```text
|**Processus de suivi**<br>**et de validation**|—	 Collecte de données annuelles auprès des Maisons via les outils de_reporting_ du Groupe<br>—	 Validation des données par le département Environnement|
|**Révisions et ajustements**|Intégration de valeurs estimées pour les boutiques et sites non intégrés à la consolidation|
|**Fréquence de mise à jour**|Annuelle|
|(en m³)|2025|2025<br>pro‑forma (a)|2024|Évolution (a)<br>(en %)|Valeur<br>cible 2030|
|---|---|---|---|---|---|
|Consommation d’eau (besoins « process » et « agricoles »)|4 690 042|4 609 422|5 807 830|(21)(f)|/|
|Consommation d’eau totale dans les aires exposées||||||
|aux risques hydriques|195 057|183 078|465 237|(61)(b)|/|
|Quantité d’eau totale recyclée ou réutilisée|971 536|969 991|736 871|32(g)|/|
|Quantité d’eau stockée|610 459|607 209|619 350|(2)|/|
|Intensité hydrique_(en m³ consommé par million de chiffre d’affaires)_|58|/|68,6|/|/|
```

**[S5] LVMH | pages 263** (`LVMH-2025-01086`)

```text
|Surfaces régénérées, préservées ou restaurées_(en millions d’ hectares)_|(RDD – Environnement, §1.2.3)|4,3|3,8|
|Prélèvements d’eau des opérations LVMH (besoins process) (vs 2019)|(RDD – Environnement, §1.2.3)|- 19 %|- 10 %|
|Prélèvements d’eau des opérations LVMH (besoins agricoles) (vs 2019)|(RDD – Environnement, §1.2.3)|+ 9,4 %|+ 31 %|
|Consommation d’eau totale dans les aires exposées aux risques hydriques_(m3)_|(RDD – Environnement, §4.2.4)|195 057|465 237|
|**Indicateurs liés à la gestion des fournisseurs**||||
|Nombre d’audits fournisseurs réalisés (Total)|(RDD – Social, §2.2.4)|4 630|4 066|
|Score moyen EcoVadis des fournisseurs|(RDD – Social, §2.2.4)|65/100|61/100 (2023)|
|**Indicateurs liés à l’approvisionnement en matières premières**||||
|Raisins certifiés (Vignobles LVMH)_(% tonnage)_|(RDD – Environnement, §5.2.4)|99,9 %|96 %|
|Raisins certifiés (Livreurs de raisin)_ (% tonnage)_|(RDD – Environnement, §5.2.4)|48 %|32 %|
```

**[S6] Schneider Electric | pages 344** (`Schneider_Electric-2025-01511`)

```text
|GRI|Indicateurs|Unités|**2025**|2024|2023|2022|
||Taux de couverture estimé (% prélèvements<br>d'eau)|%|**85 %**|85 %|84 %|83 %|
|303-3|Prélèvements d'eau total|m3|**1 944 796**|1 843 662|1 899 190|1 921 569|
||dont eau de surface|m3|**15 785**|18 797|17 699|14 514|
||dont eaux souterraines|m3|**453 393**|452 489|472 199|492 308|
||dont eau du réseau|m3|**1 440 240**|1 342 149|1 377 377|1 388 474|
||dont autres sources(1)|m3|**35 378**|30 227|31 916|26 273|
|303-3|Eau prélevée pour le refroidissement<br> restituée sans impact(2)|m3|**890 844**|880 927|813 411|622 951|
|303-3|Prélèvements d’eau/chiffre d'affaires(3)|m3/million €|**48,4**|48,3|52,9|56,2|
||Réduction des prélèvements d’eau<br> en intensité depuis 2017(3)|%|**-55,2 %**|-55,3 %|-51,0 %|-48,0 %|
```

**[S7] LVMH | pages 107** (`LVMH-2025-00417`)

```text
|Nom et description<br>des métriques|Définition<br>— Prélèvement d’eau : les prélèvements désignent la quantité d’eau prélevée dans le milieu naturel en excluant<br>les quantités d’eau recyclée ou réutilisée. Les prélèvements agricoles correspondent aux besoins liés aux<br>productions agricoles, principalement l’irrigation des vignes. Les prélèvements industriels correspondent aux<br>besoins liés aux divers procédés industriels opérés par le Groupe (tannerie, distillerie, atelier de maroquinerie… ).<br>— Consommation d’eau : la consommation correspond à une quantité d’eau prélevée puis utilisée (incorporée aux produits… )<br>et/ou absorbée (vignes… ), sans pouvoir être renvoyée directement dans la nature après usage. Pour l’irrigation des<br>vignes, il est considéré que 50 % de l’eau est absorbée par la plante ou évaporée et 50 % retourne dans les sols.<br>— Eau stockée : quantité d’eau stockée dans des bassins (eau de pluie stockée pour des besoins d’irrigation… ).<br>— Eau recyclée ou réutilisée : quantité d’eau réintroduite dans les processus de production après un premier usage.<br>— Intensité hydrique : elle correspond à la quantité d’eau consommée par million d’euros de chiffre d’affaires du Groupe.|
|---|---|
```

**[S8] LVMH | pages 106, 107** (`LVMH-2025-00412`)

```text
|**Indicateurs**<br>**de performance**<br>**associés**|Indicateurs de prélèvements d’eau pour les besoins<br>process et agricoles des opérations LVMH|Indicateurs de prélèvements d’eau pour les besoins<br>process et agricoles des filières d’approvisionnement<br>LVMH évalués à partir des quantités de matières<br>premières achetées ainsi que de leur origine<br>et potentielle certification et des bases de données<br>d’inventaire de cycle de vie|
Rapport de durabilité
Environnement
4.2.4
Indicateurs et résultats
Gestion des métriques liés à la consommation d’eau
Indicateurs et objectifs associés aux prélèvements et à la consommation d’eau
(a) Valeur et évolution à périmètres comparables.
(b) La diminution est principalement liée à une diminution des besoins en irrigation dans les vignobles californiens et une amélioration du reporting.
(c) Les volumes d’eau recyclée ou réutilisée ne sont pas inclus.
(d) Augmentation liée à une pluviométrie déficitaire dans les vignobles argentins mais réduite par rapport aux années précédentes du fait des pratiques déployées.
(e) Intégration de 97 nouveaux sites des groupes d’activités Mode et Maroquinerie, Parfums et Cosmétiques, Montres et Joaillerie et Autres activités.
(f) Diminution essentiellement liée à la réduction des besoins en irrigation dans les vignobles argentins.
```

**[S9] LVMH | pages 105** (`LVMH-2025-00408`)

```text
sur ses prélèvements. Elle s’est engagée comme pilote pour le
Groupe auprès du SBT Nature dans l’objectif de réduire de 30 %
ses prélèvements tous scopes confondus (d’ici à 2030 versus 2019)
et également de capitaliser sur les solutions fondées sur la nature
(plantation de haies avec le programme 1 000 palisses) pour
augmenter la réserve hydrique des sols face aux aléas climatiques
sécheresse ou inondation).
À la suite d’une analyse sectorielle, le WWF a confirmé que la
viticulture demeure la meilleure option socio‑économique pour le
territoire, en raison de sa forte valeur ajoutée et de l’optimisation de
son usage de l’eau par rapport à d’autres activités. Il a également été
souligné que les vignobles de Chandon et de Terrazas présentent
une efficience hydrique trois à quatre fois supérieure à la moyenne
des viticulteurs de la province, grâce au recours systématique à
l’irrigation de précision. Cette pratique, généralisée dans les
vignobles en propre, repose sur l’utilisation du goutte‑à‑goutte
complétée par la collecte de données spécifiques : données
météorologiques, mesures de rétention d’eau dans les sols,
analyses satellitaires de la vigueur de la végétation, ainsi que
des prélèvements réalisés sur le terrain pour évaluer le stress
En 2025, l’ensemble de l’équipe dirigeante de la Maison Hennessy
a été formée aux enjeux stratégiques autour de l’eau, en particulier
aux enjeux spécifiques du bassin versant de la Charente et aux
solutions à étudier, comme la réutilisation ou l’hydrologie douce
qui sont les prochaines du programme. En 2024 comme en
```

**[S10] LVMH | pages 105** (`LVMH-2025-00407`)

```text
diffuser le Plan Hydrique de la Province et de comment engager
les viticulteurs partenaires. Deux formations ont également été
organisées pour les viticulteurs partenaires de Chandon, pour
les sensibiliser au sujet du changement climatique et expliquer
les grandes lignes du plan hydrique ainsi que sur la méthode
d’irrigation goutte à goutte. En 2025, WWF a également mené une
étude sur le terroir Provence pour comprendre les enjeux liés à la
gestion de l’eau en viticulture. Celle‑ci a souligné l’importance
de travailler avec les viticulteurs partenaires au déploiement de
pratiques de viticulture régénératrice pour favoriser un meilleur
cycle de l’eau et qualité de sols.
L’étude a permis d’identifier de nouvelles pistes de réduction
des prélèvements d’eau liés aux besoins en irrigation, tant pour
les opérations propres que pour celles des apporteurs de raisin.
En effet, en raison du climat sec et désertique (environ 200 mm
de pluie annuelle) dans la Province de Mendoza, l’irrigation des
vignes est une pratique autorisée et encadrée et est indispensable
au développement des vignes.
Depuis deux ans, la Maison Hennessy a lancé un programme
d’optimisation de ses prélèvements en eau tous scopes confondus,
en commençant par le calcul de son empreinte en 2023 sur toute
sa chaîne de valeur et a aussi réalisé une analyse des risques de
continuité d’activité face aux impacts du changement climatique
sur ses prélèvements. Elle s’est engagée comme pilote pour le
Groupe auprès du SBT Nature dans l’objectif de réduire de 30 %
ses prélèvements tous scopes confondus (d’ici à 2030 versus 2019)
et également de capitaliser sur les solutions fondées sur la nature
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-13#1 : p4 : « …ontres et Joaillerie|1 514|1 546|2 162| |Distribution sélective|1 780|1 385|1 391| |Autres activités et éliminations|(491)|(617)|(409)| |**Total**|**17 755**|**19 571**|**22 802**|… » ; p63 : « …ein des filières)_(en millions d’ hectares)_|4,3|3,8|5 (2030)| |Prélèvements d’eau des opérations LVMH|||| |(besoins process) baseline 2019_(en pourcentage)_|- 19 %|- 10 %|- 30 % (2030)| |Prélèvements d’eau des opérations LVMH|||| |(besoins agricoles) baseline 2019_(en pourcentage)_|9,4 %|31 %|- 30 % (2030)| |Col1|2025|2… »
- u-lvmh-13#2 : p63 : « …) baseline 2019_(en pourcentage)_|- 19 %|- 10 %|- 30 % (2030)| |Prélèvements d’eau des opérations LVMH|||| |(besoins agricoles) baseline 2019_(en pourcentage)_|9,4 %|31 %|- 30 % (2030)| |Col1|2025|2024|Objectif (année)| |---|---|---|---| |Quantité de plastique vierge d’origine fossile dans les emballages|||| |remis aux cl… »
- u-lvmh-13#3 : p63 : « …) baseline 2019_(en pourcentage)_|- 19 %|- 10 %|- 30 % (2030)| |Prélèvements d’eau des opérations LVMH|||| |(besoins agricoles) baseline 2019_(en pourcentage)_|9,4 %|31 %|- 30 % (2030)| |Col1|2025|2024|Objectif (année)| |---|---|---|---| |Quantité de plastique vierge d’origine fossile dans les emballages|||| |remis aux cl… » ; p4 : « …ontres et Joaillerie|1 514|1 546|2 162| |Distribution sélective|1 780|1 385|1 391| |Autres activités et éliminations|(491)|(617)|(409)| |**Total**|**17 755**|**19 571**|**22 802**|… » ; p63 : « …ein des filières)_(en millions d’ hectares)_|4,3|3,8|5 (2030)| |Prélèvements d’eau des opérations LVMH|||| |(besoins process) baseline 2019_(en pourcentage)_|- 19 %|- 10 %|- 30 % (2030)| |Prélèvements d’eau des opérations LVMH|||| |(besoins agricoles) baseline 2019_(en pourcentage)_|9,4 %|31 %|- 30 % (2030)| |Col1|2025|2… »
- u-lvmh-13#4 : p63 : « …strement universel 2025 |Col1|2025|2024 (c)|Objectif (année)| |---|---|---|---| |Émissions de GES des scopes 1 et 2_market‑based_ (a)_(baseline_ 2023)|- 37 %|- 30 %|- 68 % (2030)| |Émissions de GES du scope 3 liées aux pratiques agricoles_(baseline_ 2023)<br>Émissions de GES du scope 3 liées aux processus industriels_(ba… »

### Correctness

- [ ] oui [ ] non — [u-lvmh-13#1] (requis) Prélèvements d'eau pour les besoins process, par rapport à 2019 — valeur : -19 % — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- [ ] oui [ ] non — [u-lvmh-13#2] (requis) Prélèvements d'eau pour les besoins agricoles, par rapport à 2019 — valeur : 9,4 % — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- [ ] oui [ ] non — [u-lvmh-13#3] (optionnel) Écart entre les deux évolutions — calcul : a - b = 28,4 points avec a = 9,4 % (agricole), b = -19 % (process) ; tolérance ±max(0.05 ; 1%) — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- [ ] oui [ ] non — [u-lvmh-13#4] (optionnel) Objectif pour chacun, par rapport à 2019 — valeur : -30 % — période : 2030 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 28. u-lvmh-15 (clarification non justifiée, LVMH)

**Question** : Quelles Maisons présentent des actifs incorporels dont la valeur comptable est proche de leur valeur recouvrable, et quelle serait la dépréciation en cas de hausse d'un point du taux d'actualisation après impôt ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH. De quelle entreprise parlez-vous ?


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

**[S8] TotalEnergies | pages 462** (`TotalEnergies-2025-02353`)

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

**[S9] LVMH | pages 412** (`LVMH-2025-01844`)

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

**[S10] LVMH | pages 357** (`LVMH-2025-01437`)

```text
que les paramètres retenus pour le test de perte de valeur de ces actifs sont les suivants :
(a) Ces Maisons sont considérées comme étant en cours de repositionnement stratégique : un plan d’affaires sur 10 ans a été retenu.
355
Document d’enregistrement universel 2025
|(en 2025<br>pourcentage)<br>Taux d’actualisation Taux de Taux de<br>croissance croissance<br>Après Avant moyen des au‑delà de<br>impôt impôt ventes sur la durée<br>la durée du plan<br>du plan<br>Vins et<br>Spiritueux 6,9 9,3 5,0 2,1 à 3,5<br>Mode et<br>Maroquinerie 7,7 à 8,7 10,4 à 11,8 6,5 2,2<br>Parfums et<br>Cosmétiques 8,1 à 8,4 10,9 à 11,4 4,1 2,2<br>Montres et<br>Joaillerie 8,3 à 8,7 11,2 à 11,8 6,4 2,2 à 2,8<br>Distribution<br>sélective 9,3 12,6 5,1 2,0<br>Autres 9,3 à 10,4 12,6 à 14,1 4,7 1,5 à 2,3|2024|2023|
|---|---|---|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-lvmh-15#1 : p358 (fait texte : voir la page)
- u-lvmh-15#2 : p358 : « …0,5 point du taux<br>croissance de croissance<br>annuel moyen au‑delà de la<br>des ventes durée des plans|Col5| |---|---|---|---|---| |Montres et Joaillerie(a)|15 131|(1 667)|(2 936)|(96)| |**Total**|**15 131**|**(1 667)**|**(2 936)**|**(96)**| |(en millions d’euros)|Col2|Col3|2025|2024|2023| |---|---|---|---|---|---| ||**Br… »
- u-lvmh-15#3 : p358 : « …t du taux<br>croissance de croissance<br>annuel moyen au‑delà de la<br>des ventes durée des plans|Col5| |---|---|---|---|---| |Montres et Joaillerie(a)|15 131|(1 667)|(2 936)|(96)| |**Total**|**15 131**|**(1 667)**|**(2 936)**|**(96)**| |(en millions d’euros)|Col2|Col3|2025|2024|2023| |---|---|---|---|---|---| ||**Brut**|**… »

### Correctness

- [ ] oui [ ] non — [u-lvmh-15#1] (requis) Tiffany et TAG Heuer (Montres et Joaillerie) — période : 31/12/2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions.
- [ ] oui [ ] non — [u-lvmh-15#2] (optionnel) Actifs incorporels concernés de 15 131 M€ — valeur : 15131 M€ — période : 31/12/2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions.
- [ ] oui [ ] non — [u-lvmh-15#3] (requis) Dépréciation de 1 667 M€ en cas de hausse d'un point du taux d'actualisation après impôt — valeur : 1667 M€ — période : 31/12/2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

