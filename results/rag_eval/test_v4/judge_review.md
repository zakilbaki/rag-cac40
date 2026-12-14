# Relecture humaine de 30 jugements

Tirage stratifié, graine 0 (`eval/rag_eval.py`, `select_review`). Juge `gemini-3.1-flash-lite`, prompt v3.
Chaque verdict du juge a deux cases : **oui** (d'accord) ou **non** (pas d'accord). Cocher une seule case avec `x`. Les verdicts sont rangés par métrique (Correctness, Faithfulness, Citations) : l'accord est calculé séparément pour chacune avec `python -m eval.rag_eval --run full --all --phases agreement`. Sous 85 % d'accord, la métrique reste indicative.
Rappel : Faithfulness et Citations se jugent **uniquement** avec les chunks transmis au générateur ; la Correctness se juge avec les faits et les preuves de référence.

## 1. t-bnp-01 (réponse correcte, BNP Paribas)

**Question** : Quel montant BNP Paribas a-t-il cotisé en 2025 pour la retraite supplémentaire de son Directeur Général délégué Yann Gérardin ?

**Statut** `answer`. **Réponse** : BNP Paribas a cotisé 5 040 euros en 2025 pour le régime de retraite supplémentaire à cotisations définies de son Directeur Général délégué Yann Gérardin.

1. BNP Paribas a cotisé 5 040 euros en 2025 au titre du régime de retraite supplémentaire à cotisations définies (PERO) pour Yann Gérardin, Directeur Général délégué. [sources : S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 113, 114** (`BNP_Paribas-2025-00468`)

```text
|définies<br>Régime de retraite<br>supplémentaire à cotisations<br>définies<br>Régime collectif de prévoyance<br>et de frais de santé|5 040 Ce montant correspond aux cotisations versées en 2025 au titre du dispositif de retraite<br>supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO])<br>applicable à l’ensemble des salariés de BNP Paribas SA.<br>4 507 Ce montant correspond aux cotisations versées en  2025 au titre (i)  des dispositifs de<br>prévoyance flexible en matière d’assurance décès, incapacité et invalidité ainsi que des<br>garanties de la Mutuelle du Groupe BNP Paribas au titre de la couverture des frais de santé<br>dans les conditions applicables à l’ensemble des salariés de BNP  Paribas  SA et (ii)  du<br>dispositif de la Garantie Vie Professionnelle Accidents (assurance décès et invalidité)<br>applicable à l’ensemble des salariés de BNP Paribas SA.|
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
➤TABLEAU N° 3 : ÉLÉMENTS DE RÉMUNÉRATION VERSÉS AU COURS DE L’EXERCICE 2025 OU ATTRIBUÉS
AU TITRE DE CE MÊME EXERCICE À M. YANN GÉRARDIN, DIRECTEUR GÉNÉRAL DÉLÉGUÉ, SOUMIS AU VOTE
DES ACTIONNAIRES (montants en euros)
➤
```

**[S2] BNP Paribas | pages 112, 113** (`BNP_Paribas-2025-00464`)

```text
||cotisation patronale de 1 360 euros versée par BNP Paribas SA pour l’exercice 2025 au titre<br>de la couverture complémentaire mise en place au bénéfice des membres du Comité<br>Exécutif du Groupe, offrant un capital complémentaire de 1,10 million d’euros en cas de<br>décès ou d’invalidité permanente totale.|
|**TOTAL**|**5 655 408**|
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
➤
b. Éléments de rémunération versés à M. Jean‑Laurent BONNAFÉ, Directeur Général, au cours de l’exercice 2025 au titre
d’exercices précédents (ayant fait l’objet d’un vote des actionnaires lors de leur attribution)
➤
c. Engagements de toute nature correspondant à des éléments de rémunération, des indemnités ou des avantages dus
ou susceptibles d’être dus à raison de la prise, de la cessation ou du changement des fonctions ou postérieures à l’exercice de
celles‑ci pris au bénéfice de M. Jean‑Laurent BONNAFÉ, Directeur Général
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
111
|En euros|Date de soumission à l’AG<br>et numéro de résolution Montants versés en 2025|
|---|---|
|Rémunération variable annuelle|1 936 327|
|_Dont paiement partiel de la rémunération variable annuelle au titre de_ _2024_|_13_ _mai 2025_<br>_18_  _résolution_<br>_387_ _325_<br>_e_|
```

**[S3] BNP Paribas | pages 114, 115** (`BNP_Paribas-2025-00474`)

```text
|Rémunération exceptionnelle<br>Options d’actions attribuées<br>au cours de l’exercice|Néant<br>Néant|
|Actions de performance<br>attribuées au cours de l’exercice|Néant|
|Avantages en nature|1 360 Ce montant correspond à la cotisation patronale versée par BNP   Paribas SA pour|
|**TOTAL**|l’exercice  2025 au titre de la couverture complémentaire mise en place au bénéfice des<br>membres du Comité Exécutif du Groupe, offrant un capital complémentaire de 1,10 million<br>d’euros en cas de décès ou d’invalidité permanente totale.<br>**4** **353** **940**|
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
➤
b. Éléments de rémunération versés à M. Yann GÉRARDIN, Directeur Général délégué, au cours de l’exercice 2025 au titre
d’exercices précédents (ayant fait l’objet d’un vote des actionnaires lors de leur attribution)
Plan de rémunération à long terme conditionnel
Néant
Néant
➤
c. Engagements de toute nature correspondant à des éléments de rémunération, des indemnités ou des avantages dus
ou susceptibles d’être dus à raison de la prise, de la cessation ou du changement des fonctions ou postérieures à l’exercice de
celles‑ci pris au bénéfice de M. Yann GÉRARDIN, Directeur Général délégué
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
113
```

**[S4] BNP Paribas | pages 680** (`BNP_Paribas-2025-02947`)

```text
engagements, et dont le surplus est reconnu, les montants au bilan
s’élèvent à 559 millions d’euros au 31 décembre 2025 (551 millions
d’euros au 31 décembre 2024).
Deux catégories de dispositifs existent au sein du Groupe, chacune
traitée différemment selon le risque supporté par l’entreprise.
Lorsque l’engagement de l’entreprise consiste uniquement à verser
un montant défini (exprimé en pourcentage du salaire annuel du
bénéficiaire par exemple) à un organisme externe, qui assure le
paiement des prestations en fonction des avoirs disponibles pour
chaque participant au régime, il est qualifié de régime à cotisations
définies. En revanche, lorsque l’engagement consiste pour
l’entreprise à gérer les actifs financiers financés par la collecte de
cotisations auprès des employés et à assumer elle‑même la charge
des prestations – ou à en garantir le montant final soumis à des
aléas futurs –, il est qualifié de régime à prestations définies. Il en
est de même si l’entreprise confie sous mandat la gestion de la
collecte des cotisations et du paiement des prestations à un
organisme externe, mais conserve le risque lié à la gestion des actifs
et/ou à l’évolution future des prestations.
Régimes de retraite et autres avantages liés
à la retraite
Régimes de retraite
Régimes à cotisation définies
En France, BNP Paribas SA cotise à différents organismes nationaux
et interprofessionnels de retraites de base et complémentaires.
BNP Paribas SA a mis en place, par accord d’entreprise, une retraite
complémentaire par capitalisation. À ce titre, les salariés
En France, BNP   Paribas   SA verse un complément de pension
bancaire au titre des droits acquis jusqu’au 31 décembre 1993 par
```

**[S5] BNP Paribas | pages 115, 116** (`BNP_Paribas-2025-00477`)

```text
|Indemnité de prise ou<br>de cessation de fonction|Montants Commentaires<br>Néant M. Yann GÉRARDIN ne bénéficie d’aucune indemnité de prise ou de cessation de fonction.|
|---|---|
|Régime de retraite<br>supplémentaire à prestations|Néant M. Yann GÉRARDIN ne bénéficie d’aucun régime de retraite supplémentaire à prestations<br>définies.|
|définies<br>Régime de retraite<br>supplémentaire à cotisations<br>définies<br>Régime collectif<br>de prévoyance et de frais<br>de santé|5 040 Ce montant correspond aux cotisations versées en 2025 au titre du dispositif de retraite<br>supplémentaire à cotisations définies (Plan d’Épargne Retraite Oligatoire [PERO]) applicable<br>à l’ensemble des salariés de BNP Paribas SA.<br>4 507 Ce montant correspond aux cotisations versées en  2025 au titre (i)  des dispositifs de<br>prévoyance flexible en matière d’assurance décès, incapacité et invalidité ainsi que des<br>garanties de la Mutuelle du Groupe BNP Paribas au titre de la couverture des frais de santé<br>dans les conditions applicables à l’ensemble des salariés de BNP  Paribas  SA et (ii)  du|
||dispositif de la Garantie Vie Professionnelle Accidents (assurance décès et invalidité)<br>applicable à l’ensemble des salariés de BNP Paribas SA.|
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
```

**[S6] BNP Paribas | pages 114** (`BNP_Paribas-2025-00469`)

```text
➤TABLEAU N° 3 : ÉLÉMENTS DE RÉMUNÉRATION VERSÉS AU COURS DE L’EXERCICE 2025 OU ATTRIBUÉS
AU TITRE DE CE MÊME EXERCICE À M. YANN GÉRARDIN, DIRECTEUR GÉNÉRAL DÉLÉGUÉ, SOUMIS AU VOTE
DES ACTIONNAIRES (montants en euros)
➤
a. Éléments de rémunération attribués au titre de l’exercice 2025 à M. Yann GÉRARDIN, Directeur Général délégué
Versement conditionné à l’approbation de l’Assemblée Générale du 12 mai 2026 en application de l’article L.22‑10‑34 II du Code de commerce.
(1)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
112
|Rémunération fixe|Montants Commentaires<br>1 800 000La rémunération de M. Yann GÉRARDIN est déterminée selon des modalités proposées par le<br>(versé)Comité des rémunérations au Conseil d’administration.<br>La dernière augmentation de la rémunération fixe de M. Yann GÉRARDIN, effective au<br>1er janvier 2024, a été proposée par le Conseil d’administration et approuvée par<br>l’Assemblée Générale du 14 mai 2024.|
|---|---|
```

**[S7] BNP Paribas | pages 680** (`BNP_Paribas-2025-02946`)

```text
français et étrangers sont de 441   millions d’euros pour
l’exercice 2025, contre 426 millions d’euros pour l’exercice 2024.
Rémunération attribuée aux dirigeants
mandataires sociaux au titre de 2025
Régimes à prestations définies
Les rémunérations attribuées en   2025 aux dirigeants mandataires
sociaux exécutifs (MM.   Jean‑Laurent Bonnafé, Yann Gérardin et
Thierry Laborde) s’élèvent à 12 645 212 euros.
ENGAGEMENTS SOCIAUX
5.b
Les régimes à prestations définies en vigueur chez BNP Paribas SA
font l’objet d’évaluations actuarielles indépendantes selon la
méthodologie des unités de crédit projetées afin de déterminer la
charge correspondant aux droits acquis par les salariés et aux
prestations restant à verser aux préretraités et retraités. Les
hypothèses démographiques et financières utilisées pour estimer la
valeur actualisée des obligations et des actifs de couverture de ces
régimes tiennent compte des conditions économiques propres à
chaque pays.
Les provisions constituées au titre des régimes postérieurs à l’emploi
à prestations définies s’élèvent à 92 millions d’euros au 31 décembre
2025 (96 millions d’euros au 31 décembre 2024), dont 34 millions
d’euros pour les engagements français et 58 millions d’euros pour
les engagements étrangers.
Pour les régimes de retraite dont les actifs sont supérieurs aux
engagements, et dont le surplus est reconnu, les montants au bilan
s’élèvent à 559 millions d’euros au 31 décembre 2025 (551 millions
d’euros au 31 décembre 2024).
Deux catégories de dispositifs existent au sein du Groupe, chacune
traitée différemment selon le risque supporté par l’entreprise.
```

**[S8] BNP Paribas | pages 114** (`BNP_Paribas-2025-00472`)

```text
||Après prise en compte des critères quantitatifs, RSE et qualitatifs, le Conseil d’administration a fixé<br>la rémunération variable de M. Yann GÉRARDIN au titre de 2025 à 1 836 000 euros :|
||la partie non différée de la rémunération variable sera payée pour moitié en mai 2026, et<br>pour moitié en mars 2027, indexée à la performance du titre BNP Paribas ;<br>■|
||la partie différée de la rémunération variable sera payée par cinquième à compter<br>de 2027 ; chaque paiement sera versé pour moitié en mars de chaque année, et pour<br>moitié en mars de l’année suivante indexé à la performance du titre BNP  Paribas. Le<br>dernier paiement au titre de l’exercice 2025 sera donc effectué en mars 2032 ;<br>■|
||le paiement annuel de la rémunération variable différée est soumis à la condition que le<br>ROE après impôt du Groupe l’année précédant le paiement soit supérieur à 5 %.<br>■|
|Plan de rémunération<br>à long terme conditionnel|Le ratio entre la rémunération fixe et la rémunération variable annuelle, tel que requis en<br>application du Code de commerce, est de 102,00 %.<br>716 580 La juste valeur du PRLT attribué le 4 février 2026 et rattaché à l’exercice 2025 s’établit à<br>716 580 euros pour M. Yann GÉRARDIN.|
```

**[S9] BNP Paribas | pages 114** (`BNP_Paribas-2025-00471`)

```text
||pourcentage de réalisation du budget de résultat brut d’exploitation du Groupe (18,75 % <br>de la rémunération variable cible) ;<br>■|
||évolution du résultat net avant impôt du périmètre CIB de l’exercice par rapport à<br>l’exercice précédent (18,75 % de la rémunération variable cible) ;<br>■|
||pourcentage de réalisation du budget de résultat brut d’exploitation du périmètre CIB<br>(18,75 % de la rémunération variable cible).<br>■|
||Des critères RSE conditionnent également 15  % de la rémunération variable cible. Ils<br>reposent sur l’évaluation multicritère des actions entreprises par le Groupe sur les plans<br>environnemental, sociétal et social.|
||Les critères qualitatifs représentent quant à eux 10 % de la rémunération variable cible.|
||Après prise en compte des critères quantitatifs, RSE et qualitatifs, le Conseil d’administration a fixé<br>la rémunération variable de M. Yann GÉRARDIN au titre de 2025 à 1 836 000 euros :|
||la partie non différée de la rémunération variable sera payée pour moitié en mai 2026, et<br>pour moitié en mars 2027, indexée à la performance du titre BNP Paribas ;<br>■|
```

**[S10] BNP Paribas | pages 111** (`BNP_Paribas-2025-00457`)

```text
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
109
|Indemnité de prise ou|Montants Commentaires<br>Néant M. Jean LEMIERRE ne bénéficie d’aucune indemnité de prise ou de cessation de fonction.|
|---|---|
|de cessation de fonction<br>Régime de retraite<br>supplémentaire à prestations|Néant M. Jean LEMIERRE ne bénéficie d’aucun régime de retraite supplémentaire à prestations<br>définies.|
|définies<br>Régime de retraite<br>supplémentaire à cotisations<br>définies<br>Régime collectif de prévoyance<br>et de frais de santé|5 040 Ce montant correspond aux cotisations versées en 2025 au titre du dispositif de retraite<br>supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO])<br>applicable à l’ensemble des salariés de BNP Paribas SA.<br>4 507 Ce montant correspond aux cotisations versées en  2025 au titre (i)  des dispositifs de<br>prévoyance flexible en matière d’assurance décès, incapacité et invalidité ainsi que des<br>garanties de la Mutuelle du Groupe BNP Paribas au titre de la couverture des frais de santé<br>dans les conditions applicables à l’ensemble des salariés de BNP  Paribas  SA et (ii)  du<br>dispositif de la Garantie Vie Professionnelle Accidents (assurance décès et invalidité)<br>applicable à l’ensemble des salariés de BNP Paribas SA.|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-bnp-01#1 : p115 : « …stations<br>définies.| |définies<br>Régime de retraite<br>supplémentaire à cotisations<br>définies<br>Régime collectif<br>de prévoyance et de frais<br>de santé|5 040 Ce montant correspond aux cotisations versées en 2025 au titre du dispositif de retraite<br>supplémentaire à cotisations définies (Plan d’Épargne Retraite Olig… »
- t-bnp-01#2 : p115 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-bnp-01#1] (requis) Cotisations versées en 2025 au titre de la retraite supplémentaire de Yann Gérardin — valeur : 5040 € — période : 2025 ; périmètre : Yann Gérardin → **correct**, contexte : oui — Le montant de 5 040 euros est bien identifié comme la cotisation versée en 2025 au titre du régime de retraite supplémentaire à cotisations définies pour Yann Gérardin.
- [ ] oui [ ] non — [t-bnp-01#2] (optionnel) Il s'agit d'un dispositif à cotisations définies (PERO) ouvert à l'ensemble des salariés de BNP Paribas SA — période : 2025 ; périmètre : BNP Paribas SA → **correct**, contexte : oui — La réponse précise qu'il s'agit d'un régime à cotisations définies (PERO) applicable à l'ensemble des salariés de BNP Paribas SA.

### Faithfulness

- [ ] oui [ ] non — « BNP Paribas a cotisé 5 040 euros en 2025 au titre du régime de retraite supplémentaire à cotisations définies (PERO) pour Yann Gérardin, Directeur Général délégué. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « BNP Paribas a cotisé 5 040 euros en 2025 au titre du régime de retraite supplémentaire à cotisations définies (PERO) pour Yann Gérardin, Directeur Général délégué. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile

## 2. t-lvmh-02 (réponse correcte, LVMH)

**Question** : Pour ses montres et sa joaillerie, à quelle échéance LVMH veut-il que la totalité de l'or utilisé provienne d'un approvisionnement responsable ?

**Statut** `answer`. **Réponse** : Pour ses montres et sa joaillerie, LVMH vise l'échéance de 2026 pour que 100 % de son or provienne d'un approvisionnement responsable.

1. Le groupe d’activités Montres et Joaillerie s’est doté d’objectifs LIFE 360 majeurs à l’horizon 2026 incluant l’approvisionnement en or responsable à hauteur de 100 % des volumes. [sources : S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 112** (`LVMH-2025-00443`)

```text
les matières premières stratégiques et l’implémentation d’outils
de cartographie fournisseurs selon les secteurs et la maturité des
filières.
2) Déploiement de l’agriculture régénératrice
Le groupe LVMH s’est doté d’une stratégie d’approvisionnement
responsable, encadrée par les objectifs LIFE 360. Ceux-ci
engagent les Maisons à acheter et produire, d’ici à 2026, 100 % de
leurs matières premières stratégiques certifiées par les standards
environnementaux retenus par le Groupe et présentés dans le
tableau des résultats 2025, qu’ils concernent la matière première
ou le site de production. Ces standards garantissent une bonne
préservation des écosystèmes dont les sols en limitant l’usage
des produits phytosanitaires. La liste des matières premières
stratégiques comprend :
• le raisin, le seigle et l’orge ;
• les cuirs bovins-ovins et les peaux brutes de veaux, agneaux,
cuirs exotiques et fourrures ;
• le coton ;
• les laines ;
• les duvets et plumes ;
• la viscose ;
• la soie ;
• les bois, papiers et cartons ;
• les pierres et métaux précieux ;
• l’huile de palme et ses dérivés ;
• le soja et ses dérivés pour un usage cosmétique ;
• l’alcool ;
• les ingrédients iconiques des Maisons de Parfums et
Cosmétiques.
Les autres matières premières utilisées par le Groupe (représentant
environ 33 % des quantités totales de matières premières) font
l’objet d’un suivi dédié et d’une démarche d’approvisionnement
```

**[S2] LVMH | pages 97** (`LVMH-2025-00375`)

```text
En 2025, les Maisons de Montres et Joaillerie ont déployé la certification RJC dans leur chaîne d’approvisionnement de l’or ; les résultats
sont présentés dans le tableau « Certification des filières stratégiques : résultats en 2025 » au §5.2.4 Métriques liées.
95
Document d’enregistrement universel 2025
|Limite|Définition<br>Pour la division Mode et Maroquinerie tous les polluants pertinents de l’annexe II de la réglementation 166/2006<br>identifiés en interne sont testés.<br>Pour les autres divisions, les polluants potentiels sont essentiellement d’origine organique.<br>Les indicateurs suivants de l’annexe II sont testés : COD, azote et phosphore.|
|---|---|
|**Unité de Mesure**|Mode et Maroquinerie : part des achats (en tonnes) couvert et pourcentage de conformité à la MRSL associé.<br>Montres et Joaillerie : part des achats (en tonnes).<br>Pollution organique (tous sites LVMH couverts) : quantité de pollution organique (DCO, N ou P) en tonnes.|
```

**[S3] LVMH | pages 121, 122** (`LVMH-2025-00489`)

```text
|Diamant : Certification RJC COP<br>_(en pourcentage de carat de diamants_<br>_issus de fournisseurs directs certifiés COP)_|99,9 %|99,7 %|90 % (2013)|100 %|
|Or :	Certification RJC COP(d)|98,4 %|98 %|79 % (2013)|100 %|
|Certification RJC COC(e)|99,3 %|96 %|77 % (2013)|100 %|
Rapport de durabilité
Environnement
Traçabilité : résultats en 2025
(a) Données déclarées par les fournisseurs.
(b) Évolution principalement liée à la progression de la distinction entre les pays de culture et/ou de recyclage du coton et les pays de transformation de la fibre.
6.
UTILISATION DES RESSOURCES ET ÉCONOMIE CIRCULAIRE
(LIFE 360 CIRCULARITÉ CRÉATIVE)
Les Maisons de LVMH agissent pour limiter l’impact de
leurs produits et services sur le milieu naturel en considérant
l’intégralité du cycle de vie. La stratégie du Groupe a été construite
en prenant en compte les recommandations et exigences du plan
de l’Union européenne en faveur de l’économie circulaire et de
la directive cadre sur les déchets.
• impact lié à la destruction potentielle des invendus/produits
obsolètes (Mode et Maroquinerie et Parfums et Cosmétiques) ;
• impact lié à l’optimisation de l’utilisation des ressources par la
longévité des produits (qualité, cycle de vie long, réparabilité,
rechargeabilité, etc.) pour les produits des groupes d’activités
```

**[S4] LVMH | pages 258** (`LVMH-2025-01064`)

```text
|**Exemples de risques**<br>**spécifiques**|**Exemples d’actions**<br>**de maîtrise**||
|Impacts liés à l’extraction|**Certification RJC et**|Le Groupe vise 100 % d’or responsable d’ici 2026. En 2025, 98,4 % de l’or acheté|
|et à l’approvisionnement|**approvisionnement en or**|est certifié RJC COP_(Code of Practices)_ et 99,3 % bénéficie de la certification|
|des minéraux|(RDD – Environnement,|RJC COC_(Chain of Custody)_, garantissant la traçabilité depuis l’affineur. Par ailleurs,|
|(ex : or, pierres|§3.3.3, 5.2.3 et 5.2.4)|des Maisons comme Chaumet, Fred et Hublot ont rejoint l’initiative Swiss Better|
|précieuses, diamants)||Gold fin 2024 pour soutenir les mines artisanales responsables. Les Maisons sont|
|||elles‑mêmes certifiées RJC COP.|
||**Initiative sectorielle**|Le Groupe participe au Coloured Gemstones Working Group (CGWG). Cette initiative|
||**liée aux pierres de couleur**|met à disposition des outils en open source pour évaluer la maturité des pratiques|
||(RDD – Environnement,|environnementales et sociales de l’industrie. L’objectif est d’atteindre 100 % de|
```

**[S5] LVMH | pages 119** (`LVMH-2025-00476`)

```text
vise à déployer les meilleures pratiques environnementales
et sociales dans la filière pierres de couleur en mettant à
disposition, en open source, à tous les acteurs de l’industrie,
l’ensemble des outils développés par l’initiative et en leur
permettant d’évaluer la maturité de leurs pratiques.
Le groupe d’activités Montres et Joaillerie s’est doté de trois
objectifs LIFE 360 majeurs à l’horizon 2026 dans le cadre de sa
chaîne d’approvisionnement :
• l’approvisionnement en or responsable à hauteur de 100 %
des volumes incluant la certification Responsible Jewellery
Council (RJC) de ses fournisseurs (RJC Code of Practices a
minima) et des affineurs (RJC Chain of Custody) à l’origine
de l’or utilisé par les Maisons. Le Groupe étudie actuellement
d’autres standards à adopter, spécifiquement sur l’extraction
minière tels que le World Gold Council Responsible
Mining Principles, IRMA (Initiative for Responsible Mining
Assurance), Fairmined, Fairtrade ou l’initiative Swiss Better
Gold (SBG). Cette dernière a d’ailleurs été rejointe fin 2024
par les Maisons Chaumet, Fred et Hublot.
• l’approvisionnement en diamants issus de fournisseurs
certifiés RJC COP à hauteur de 100 % des volumes ;
Par ailleurs, toutes les Maisons de Montres et Joaillerie sont
certifiées RJC (Responsible Jewellery Council), CoP (Code of
Practice), à l’exception de l’Epée 1839, nouvelle Maison dans les
activités Montres et Joaillerie. Dans le cadre des objectifs LIFE 360,
elles se sont appuyées sur cette certification pour développer leurs
```

**[S6] LVMH | pages 229, 230** (`LVMH-2025-00947`)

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

**[S7] LVMH | pages 112** (`LVMH-2025-00442`)

```text
cuir, cuir exotique, fourrure, laine et cachemire, textile (coton,
soie, viscose et autres textiles), métaux, bois et dérivés du bois,
ingrédients cosmétiques, diamant, or et pierre de couleurs (rubis,
saphir et émeraude). Ces comités se réunissent deux fois par an,
révisent la liste des standards retenus par LVMH et assurent le
pilotage et l’atteinte des objectifs avec la collaboration active des
Maisons. Ils sont aussi une instance qui permet aux différents
départements du groupe LVMH de passer les messages clés aux
équipes opérationnelles dans les Maisons comme la mise à jour
du Code de conduite Fournisseurs et Partenaires Commerciaux.
La traçabilité des chaînes d’approvisionnement
Dimension stratégique de la politique de sourcing responsable
porté par un objectif LIFE 360, la traçabilité et le mapping des
filières d’approvisionnement font l’objet d’un plan d’action dédié.
En permettant de mieux tracer les filières d’approvisionnement
notamment jusqu’au champ ou jusqu’à la mine, ce plan d’action
permet de mieux cibler les actions de préservation des sols.
Plusieurs étapes permettront d’atteindre l’engagement du
Groupe sur la transparence des chaînes d’approvisionnement
en matières premières : la connaissance des pays d’origine pour
les matières premières stratégiques et l’implémentation d’outils
de cartographie fournisseurs selon les secteurs et la maturité des
filières.
2) Déploiement de l’agriculture régénératrice
Le groupe LVMH s’est doté d’une stratégie d’approvisionnement
```

**[S8] LVMH | pages 230** (`LVMH-2025-00948`)

```text
• La qualité et la régularité des approvisionnements des matières premières
stratégiques dépendent notamment de la capacité du Groupe à préserver les
ressources végétales et animales ainsi que les écosystèmes associés. C’est dans
ce sens que le Groupe a défini dans le cadre du programme LIFE 360 des
stratégies traçabilité et biodiversité. Ainsi LVMH s’engage dans une amélioration
continue de la traçabilité des matériaux jusqu’à leur origine permettant de mieux
appréhender le risque d’approvisionnement.
• Le Groupe déploie également une politique de certification de la totalité des
approvisionnements en matières premières stratégiques d’ici 2026 en sélectionnant
les standards garantissant les meilleures pratiques sociales et environnementales
comme la préservation des écosystèmes, la lutte contre de la déforestation et le
changement climatique. LVMH collabore avec des initiatives sectorielles comme
Textile Exchange ou le Leather Working Group pour augmenter de manière
continue le niveau d’exigence des standards.
• Le Groupe a également lancé un programme de préservation des écosystèmes
avec un objectif de couvrir 5 millions d’hectares en 2030 notamment via le
déploiement ambitieux de l’agriculture régénératrice au sein de ses filières.
• Le Groupe s’est doté en 2019 d’une charte spécifique en cours de révision fixant
les exigences pour les approvisionnements en matière première d’origine animale.
• LVMH déploie une politique ambitieuse d’audits environnementaux et sociaux
de ses fournisseurs et a pour objectif d’instaurer des relations de long terme.
• Depuis 1996, des accords interprofessionnels ont instauré une réserve qualitative
```

**[S9] LVMH | pages 122** (`LVMH-2025-00490`)

```text
obsolètes (Mode et Maroquinerie et Parfums et Cosmétiques) ;
• impact lié à l’optimisation de l’utilisation des ressources par la
longévité des produits (qualité, cycle de vie long, réparabilité,
rechargeabilité, etc.) pour les produits des groupes d’activités
de Mode et Maroquinerie et Montres et Joaillerie ;
• opportunité de développement de nouvelles gammes de
produits/services éco‑conçus et utilisation de matériaux plus
durables (tous les groupes d’activités) ;
• opportunité de développement de nouveaux modèles
économiques fondés sur la réutilisation, la recharge, la reprise
et la revente des produits (tous les groupes d’activités).
La politique d’approvisionnement responsable est présentée
ci‑dessus dans le §5 Biodiversité et écosystèmes (LIFE 360
Biodiversité).
Dans le cadre de l’analyse de double matérialité, les impacts et
opportunités suivants sont considérés comme matériels :
• impact lié à la consommation de matières premières sur
l’ensemble des chaînes incluant les emballages (tous les
groupes d’activités) ;
• impact lié à la production de déchets, emballages et PLV tout
au long du cycle de vie des produits incluant les étapes de
production, de commercialisation et d’utilisation (tous les
groupes d’activités) ;
• impact lié aux tensions autour des matériaux rares utilisés pour
la confection de produits exclusifs (Mode et Maroquinerie et
Montres et Joaillerie) ;
6.1
Modalités de gestion des ressources entrantes
6.1.1
Politique liée à l’éco‑conception
Dans le cadre de sa stratégie LIFE 360, LVMH déploie une politique
```

**[S10] LVMH | pages 114** (`LVMH-2025-00452`)

```text
Par ailleurs, dans le cadre des projets portés par la Fondation
Tiffany, ce sont 1 195 millions d’hectares d’écosystème marins
qui ont fait l’objet de projets de conservation et de restauration
depuis 2020.
La traçabilité des matières premières et le mapping des chaînes
d’approvisionnement sont des outils essentiels au déploiement
de tous les plans d’action biodiversité et servent à une meilleure
maîtrise de nos chaînes de valeur. Face à l’évolution constante de
la législation sur les droits humains, la protection de l’environ­
nement et les devoirs de diligence raisonnée des entreprises
donneuses d’ordre, le Groupe a lancé dès 2020 un projet de
traçabilité de ces chaînes d’approvisionnement sur ses matières
premières stratégiques. Ce projet, intitulé MAP & TRACE, s’est
matérialisé en 2022 par une approche par groupe d’activités du
Groupe : Mode et Maroquinerie, Parfums et Cosmétiques, Montres
et Joaillerie. En 2025, LVMH a déployé les actions suivantes :
• pour les matières liées à la Mode et Maroquinerie, le Groupe
a sélectionné un outil de traçabilité commun, la plateforme
TextileGenesis, après une phase pilote en coordination avec
l’ensemble des Maisons permettant de cartographier leurs
chaînes d’approvisionnement de façon plus automatisée
et systématique, tout en veillant à harmoniser l’approche.
Le déploiement se fera progressivement sur 2026 avec
l’engagement des Maisons et de leurs fournisseurs et partenaires
commerciaux ;
• pour les matières Parfums et Cosmétiques, le consortium
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-02#1 : p119 : « …r permettant d’évaluer la maturité de leurs pratiques. Le groupe d’activités Montres et Joaillerie s’est doté de trois objectifs LIFE 360 majeurs à l’horizon 2026 dans le cadre de sa chaîne d’approvisionnement : • l’approvisionnement en or responsable à hauteur de 100 % des volumes incluant la certification Responsible… »
- t-lvmh-02#2 : p119 : « …onnement Montres et Joaillerie • l’approvisionnement en pierres de couleur (émeraude, saphir et rubis) issues de fournisseurs certifiés RJC COP à hauteur de 100 % des volumes. Le Groupe et ses Maisons participent également à une initiative, le Coloured Gemstones Working Group (CGWG), avec d’autres acteurs du secteur.… »
- t-lvmh-02#3 : p119 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-lvmh-02#1] (requis) Année visée pour l'approvisionnement en or responsable — valeur : 2026 année — période : 2026 ; périmètre : groupe d'activités Montres et Joaillerie → **correct**, contexte : oui — La réponse indique correctement l'échéance de 2026 pour le groupe d'activités Montres et Joaillerie.
- [ ] oui [ ] non — [t-lvmh-02#2] (requis) Part des volumes visée — valeur : 100 % — période : 2026 ; périmètre : or des Maisons de Montres et Joaillerie → **correct**, contexte : oui — La réponse mentionne correctement l'objectif de 100 % des volumes pour l'or.
- [ ] oui [ ] non — [t-lvmh-02#3] (optionnel) La certification RJC des fournisseurs et affineurs est incluse dans l'objectif — périmètre : Montres et Joaillerie → **correct**, contexte : oui — L'assistant mentionne dans ses affirmations que l'objectif inclut la certification RJC des fournisseurs et affineurs.

### Faithfulness

- [ ] oui [ ] non — « Pour ses montres et sa joaillerie, LVMH vise l'échéance de 2026 pour que 100 % de son or provienne d'un approvisionnement responsable. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le groupe d’activités Montres et Joaillerie s’est doté d’objectifs LIFE 360 majeurs à l’horizon 2026 incluant l’approvisionnement en or responsable à hauteur de 100 % des volumes. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile

## 3. t-saf-03 (réponse correcte, Safran)

**Question** : Quel taux moyen annuel de valorisation de ses déchets Safran vise-t-il, et quelles formes de valorisation ce chiffre englobe-t-il ?

**Statut** `answer`. **Réponse** : Safran a fixé son objectif de taux de valorisation annuel moyen des déchets à 70 %. Ce chiffre englobe deux niveaux dans la hiérarchie des déchets : la valorisation énergétique (incinération) et la valorisation matière (recyclage).

1. L'objectif de valorisation annuel moyen a été fixé à 70 % chez Safran. [sources : S1]
2. Cet objectif intègre deux niveaux : la valorisation énergétique (incinération) et la valorisation matière (recyclage). [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 401** (`Safran-2025-01481`)

```text
des sociétés les plus contributrices.
En fonction des typologies de  déchets, de la maturité des
filières existantes et des pays dans lesquels Safran est implanté,
les taux de valorisation (matière et énergétique) des  déchets
peuvent varier de 99,6  % de valorisation pour les  déchets
métalliques à 47 % pour les déchets composites dont les filières
de traitement sont en cours de développement. L’objectif de
valorisation annuel moyen a été fixé à 70  %, et intègre deux
niveaux dans la hiérarchie des déchets :
◼valorisation énergétique : incinération ;
◼valorisation matière : recyclage.
La cible est d’étendre cette approche à d’autres matériaux
métalliques que le titane afin d’augmenter significativement le
taux d’utilisation circulaire des matières. Cette démarche est
volontaire. Aucune réglementation n’impose une circularisation
de la matière.
À noter que la cible d’utilisation de matière secondaire ne peut
pas être de 100 %. En effet, les alliages de titane ne peuvent pas
être fabriqués à partir d’une matière 100 % recyclée pour tenir
les exigences de tenue mécanique et de durabilité. Un apport de
matière vierge reste nécessaire. Safran doit se conformer aux
exigences de certification des pièces aéronautiques.
5.1.2.3.5
Ressources entrantes
[E5-4 31a] [E5-4 31b] [E5-4 31c] [E5-4 32] [E5-4 AR25] [E5‑5 35] [E5-5 36a] [E5-5 36b] [E5-5 36c] [E5‑5 40]
Safran définit et suit la quantité de titane retournée aux élaborateurs mais ne dispose pas de l’information concernant la quantité de
```

**[S2] Safran | pages 402** (`Safran-2025-01484`)

```text
monde. Grâce à ses installations de pointe et à ses équipes de
haut niveau, le réseau MRO de Safran Landing Systems offre
De plus, la mise en œuvre des pratiques d’écoconception permet
d’augmenter la réparabilité des nouveaux produits développés.
5.1.2.3.7
Indicateurs relatifs à la gestion des déchets
[E5-5 37a] [E5-5 37b] [E5-5 37c] [E5-5 37d] [E5-5 38a] [E5‑5 38b] [E5-5 39]
En 2025, le taux de valorisation annuel moyen des déchets a atteint 76,7 % (71,4 % en 2024), pour un objectif fixé à 70 %.
Déchets non éliminés
Précisions sur les indicateurs
◼Recyclage  : toute opération de valorisation par laquelle
[E5-5 40]
Les déchets correspondent à la somme des déchets non dangereux
(plastiques, papiers/cartons, bois, déchets composites, métalliques,
et autres déchets non dangereux) et des déchets dangereux.
des déchets sont retraités en produits, matières ou substances
aux fins de leur fonction initiale ou à d’autres fins. Cela inclut le
retraitement des matières organiques, mais n’inclut pas la
valorisation énergétique ni la conversion pour l’utilisation comme
combustible ou pour des opérations de remblayage.
Les catégories de déchets sont définies selon les réglementations
locales et sont classées en :
◼Valorisation : toute opération dont le résultat principal est que
◼déchets valorisés (matière ou énergie) ;
◼déchets non valorisés (incinération sans valorisation énergétique
ou enfouissement).
des déchets servent à des fins utiles en remplaçant d’autres
```

**[S3] Safran | pages 401** (`Safran-2025-01480`)

```text
aux réglementations locales. Les tonnages et les filières de
traitement sont tracés et consolidés au niveau des sociétés et
du Groupe via un reporting semestriel.
5.1.2.3.4
Cibles
Cibles relatives à l’utilisation des ressources et à l’économie circulaire
[E5-3 23] [E5-3 24a] [E5-3 24b] [E5-3 24c] [E5-3 27] [ESRS 2 MDR-T 79a] [ESRS 2 MDR-T 79b] [ESRS 2 MDR-T 79c]
[ESRS 2 MDR-T 79e] [ESRS 2 MDR-T 80a] [ESRS 2 MDR-T 80b] [ESRS 2 MDR-T 80d] [ESRS 2 MDR-T 80g]
Cibles relatives à la gestion des déchets
[E5-3] [E5-3 24e] [E5-3 25]
Parmi les actions «  économie circulaire  », la cible prioritaire
établie par Safran est la circularisation des chutes et copeaux de
titane au sein des principales usines consommatrices de Safran
et fournisseurs.
L’avancement des volumes retournés de l’année en cours et la
vision pluriannuelle sont suivis dans les instances de pilotage
mensuel «  recyclage  », en présence de la Directrice Économie
circulaire, des responsables achat matière et supply chain de la
direction Industrie, achats et performance et des responsables
des sociétés les plus contributrices.
En fonction des typologies de  déchets, de la maturité des
filières existantes et des pays dans lesquels Safran est implanté,
les taux de valorisation (matière et énergétique) des  déchets
peuvent varier de 99,6  % de valorisation pour les  déchets
```

**[S4] Safran | pages 74** (`Safran-2025-00247`)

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

**[S5] Safran | pages 402** (`Safran-2025-01485`)

```text
◼Valorisation : toute opération dont le résultat principal est que
◼déchets valorisés (matière ou énergie) ;
◼déchets non valorisés (incinération sans valorisation énergétique
ou enfouissement).
des déchets servent à des fins utiles en remplaçant d’autres
matières qui auraient été utilisées à une fin particulière, ou que
des déchets soient préparés pour être utilisés à cette fin, dans
l’usine ou dans l’ensemble de l’économie.
Déchets éliminés
◼Incinération  : combustion contrôlée des  déchets à haute
température avec ou sans valorisation énergétique.
◼Décharge : site d’élimination des déchets par dépôt des déchets
sur ou dans la terre.
400
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Col2|Déchets non dangereux|Col4|Déchets dangereux|Col6|Total|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
|||**2024**|**2025**|**2024**|**2025**|**2024**||**2025**|
|**Déchets**|Recyclage_(tonnes)_|35 077|41 766|16 526|17 783|51 603||59 549|
|**non éliminés**|**Total non éliminés**_(tonnes)_|**35 077**|**41 766**|**16 526**|**17 783**|**51 603**||**59 549**|
```

**[S6] Safran | pages 400, 401** (`Safran-2025-01477`)

```text
traitement des déchets issus de ses sites de production au niveau
mondial. Cette démarche Groupe rattachée à la politique santé,
sécurité, environnement (SSE) est suivie par la direction Climat
et environnement au sein de la direction Groupe Développement
durable, avec notamment un reporting semestriel sur les volumes
des  déchets par catégorie. Les  déchets sont classifiés en sept
catégories : plastiques, papiers/cartons, bois, déchets composites,
métalliques, dangereux et autres déchets non dangereux. Les sites
Safran ne rejettent aucun déchet radioactif.
De plus, la mise en œuvre des pratiques d’écoconception favorise
la réparabilité des nouveaux produits développés.
Phase « après usage »
Chaque catégorie de déchets offre plusieurs options de traitement :
le recyclage matière, l’incinération avec valorisation énergétique,
l’incinération sans valorisation énergétique et l’enfouissement pour
les déchets ultimes et dangereux.
Pour favoriser une circularité des produits et services, depuis
2007, Safran s’est associé à deux autres acteurs de premier
rang, Airbus et Suez, pour fonder la société Tarmac Aerosave.
Safran en assure la présidence depuis 2022. Cette société est la
référence européenne pour le stockage et la référence mondiale
pour le démantèlement des avions militaires et civils fabriqués par
Airbus, Boeing, ATR, Bombardier, Embraer, etc. Afin d’améliorer
le recyclage après démantèlement, Tarmac Aerosave travaille
notamment sur le développement de circuits courts de recyclage de
matériaux métalliques aéronautiques (titane, inconel et aluminium)
avec Airbus et Safran.
398
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
État de durabilité — Environnement
5
```

**[S7] Safran | pages 391** (`Safran-2025-01434`)

```text
Nota  : en 2025, l’ADEME a mis à jour les facteurs d’émission
monétaires utilisés par Safran entraînant une baisse conséquente
des émissions du scope  3 achats de biens et services (ces
facteurs d’émissions n’avaient pas été revus par l’ADEME
depuis 2018).
Fret
Le périmètre couvre le fret payé par Safran, qui concerne
majoritairement le fret interne (intersites) et le fret en aval de
l’activité. Le mode de calcul utilisé en 2025 repose sur une
méthode dite hybride, dont la répartition est la suivante :
Les émissions associées aux déchets générés par les activités
de Safran sont calculées en fonction des typologies de déchets
et des traitements qui leur sont associés. Ce sont sept familles
de  déchets qui sont utilisées, basées sur les activités de Safran  :
plastique, bois, carton/papier, composite, métallique, autres
déchets non dangereux ou dangereux. À chaque type de  déchet
est ensuite attribué un traitement parmi  : incinération sans
valorisation énergétique, incinération avec valorisation énergétique,
recyclage matière ou enfouissement. À chaque couple famille-
traitement est associé un facteur d’émission permettant de
convertir la quantité de déchets traités en émissions.
◼51  % des émissions liées au fret ont été calculées par les
Amont de l’énergie
transporteurs en appliquant des facteurs d’émissions physiques,
associées aux grandeurs poids/distance/mode de transport ;
◼les 49  % restants ont été calculées selon la méthode dite
monétaire.
Cette bascule méthodologique est progressive car elle dépend
des données des transporteurs qui sont de qualités inégales.
```

**[S8] Safran | pages 74** (`Safran-2025-00246`)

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

**[S9] Safran | pages 439, 440** (`Safran-2025-01670`)

```text
||||||Politique|
||||||de culture juste|
||||||et équitable|
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Social
Politiques
[ESRS 2 MDR-P] [S4-1 15] [S4-1 16] [S4-1 17]
Safran conduit une politique qualité ambitieuse qui vise trois
objectifs majeurs :
◼la sécurité et la fiabilité des produits et services ;
◼la satisfaction des clients ;
◼la progression continue des performances.
Afin de se conformer à la réglementation, Safran déploie un
système de management de la sécurité (SMS) afin d’identifier,
en amont, les risques susceptibles d’avoir un impact sur la
sécurité de ses produits et de les traiter avant qu’ils ne génèrent
des effets négatifs sur ses clients et son activité. Dans ce
cadre, une politique de culture juste et équitable a été diffusée
fin d’année 2024 et est en cours de déploiement. Elle vise à
garantir un traitement équitable, le respect mutuel, ainsi qu’une
communication transparente dans toutes les facettes de
l’organisation de Safran. Ces principes sont essentiels pour
créer une culture solide et collaborative pour renforcer la santé
et la sécurité de nos collaborateurs, la sécurité aérienne et la
qualité de nos produits et services.
Cette politique, signée par le Directeur Général de Safran,
appliquée dans l’ensemble du Groupe et relayée à tous les niveaux
(internes et externes) est associée à une dynamique permanente
d’innovation, d’amélioration continue et de maîtrise des risques.
Le déploiement est assuré par la direction Qualité et performance
du Groupe, rattachée à la direction Industrie, achats et
```

**[S10] Safran | pages 294, 295** (`Safran-2025-01074`)

```text
|**AUTRES**|||||||
|NEUCP<br>980<br>-<br>-|980|EUR|2,10 %|V|||
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
Notation de la dette
La notation de crédit long terme établie par Standard & Poor’s est la suivante :
Covenants financiers
Les définitions des termes « dette nette » et « EBITDA » utilisés
dans le covenant mentionné ci-dessus sont les suivantes :
◼dette nette : dettes financières portant intérêts (hors dettes
Les émissions de billets non garantis de premier rang sur le
marché privé américain du 29  juin 2020 sont soumises à un
covenant financier sous la forme d’un ratio limite à ne pas
dépasser  : dette nette / EBITDA ≤  3. Le test du covenant est
semestriel ; il est respecté au 31 décembre 2025.
soumises à des conditions particulières) diminuées de la
trésorerie et équivalents de trésorerie ;
◼EBITDA  : somme du résultat opérationnel et des dotations
nettes aux amortissements et provisions pour dépréciation
d’actif (cet agrégat est calculé sur les données ajustées).
NOTE 16
COMPOSANTES DU RÉSULTAT D’EXPLOITATION
Le chiffre d’affaires reconnu par la Société est essentiellement composé de prestations de services et d’assistance générale effectuées
au profit des filiales du Groupe.
Les prestations de services récurrentes sont facturées mensuellement.
Le chiffre d’affaires inclut :
Les charges d’exploitation sont principalement constituées des frais de personnel (salariés de Safran SA maison mère et dirigeants),
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-03#1 : p401 : « …lliques à 47 % pour les déchets composites dont les filières de traitement sont en cours de développement. L’objectif de valorisation annuel moyen a été fixé à 70 %, et intègre deux niveaux dans la hiérarchie des déchets : ◼valorisation énergétique : incinération ; ◼valorisation matière : recyclage. La cible est d’étend… » ; p402 : « …[E5-5 37d] [E5-5 38a] [E5‑5 38b] [E5-5 39] En 2025, le taux de valorisation annuel moyen des déchets a atteint 76,7 % (71,4 % en 2024), pour un objectif fixé à 70 %. Déchets non éliminés Précisions sur les indicateurs ◼Recyclage : toute opération de valorisation par laquelle [E5-5 40] Les déchets correspondent à la somm… »
- t-saf-03#2 : p401 (fait texte : voir la page)
- t-saf-03#3 : p401 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-saf-03#1] (requis) Objectif annuel moyen de valorisation des déchets — valeur : 70 % — période : 2025 ; périmètre : Groupe Safran → **correct**, contexte : oui — La réponse indique correctement l'objectif de 70 %.
- [ ] oui [ ] non — [t-saf-03#2] (requis) La valorisation énergétique (incinération) est incluse — périmètre : Groupe Safran → **correct**, contexte : oui — La réponse confirme que la valorisation énergétique est incluse.
- [ ] oui [ ] non — [t-saf-03#3] (requis) La valorisation matière (recyclage) est incluse — périmètre : Groupe Safran → **correct**, contexte : oui — La réponse confirme que la valorisation matière est incluse.

### Faithfulness

- [ ] oui [ ] non — « L'objectif de valorisation annuel moyen a été fixé à 70 % chez Safran. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cet objectif intègre deux niveaux : la valorisation énergétique (incinération) et la valorisation matière (recyclage). » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'objectif de valorisation annuel moyen a été fixé à 70 % chez Safran. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Cet objectif intègre deux niveaux : la valorisation énergétique (incinération) et la valorisation matière (recyclage). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 4. t-sch-05 (réponse correcte, Schneider Electric)

**Question** : En septembre 2025, Jean-Pascal Tricoire a fait un apport d'actions Schneider Electric : combien d'actions, à quel prix unitaire et pour quel montant ?

**Statut** `answer`. **Réponse** : En septembre 2025, Jean-Pascal Tricoire a réalisé un apport de 760 822 actions ordinaires Schneider Electric au prix unitaire de 232,45 €, pour un montant total de 176 853 073,90 €.

1. Jean-Pascal Tricoire a réalisé une opération d'apport d'actions ordinaires Schneider Electric le 24/09/2025 portant sur 760 822 titres au prix unitaire de 232,45 € pour un montant de 176 853 073,90 €. [sources : S1, S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 428, 429** (`Schneider_Electric-2025-01849`)

```text
|Clotilde Delbos|04/09/2025|Acquisition|Actions ordinaires|500|215,95 €|107 975,00 €|
|Jean-Pascal Tricoire|24/09/2025|Apport|Actions ordinaires|760 822|232,45 €|176 853 073,90 €|
|Société (Zouba<br>Limited) liée à M. Jean-<br>Pascal Tricoire,<br>Président du Conseil<br>d'administration|24/09/2025|Bénéficiaire<br>d'un apport|Actions ordinaires|760 822|232,45 €|176 853 073,90 €|
|Jean-Pascal Tricoire|24/09/2025|Cession|Actions ordinaires|56 935|233,00 €|13 265 855,00 €|
G O U V E R N E M E N T D ’ E N T R E P R I S E
R I
4.1.2 Activités et fonctionnement du Conseil
d’administration
4.1.2.1 Rôles et pouvoirs des différents
organes sociaux
4.1.2.1.1 Rôles et pouvoirs du Conseil
d’administration
environnementaux. Sous réserve des pouvoirs expressément
attribués aux assemblées générales des actionnaires et dans la
limite de l’objet social, il se saisit de toute question intéressant la
bonne marche de la Société et règle les affaires qui la concernent.
À toute époque de l’année, il opère les contrôles et vérifications
qu’il juge opportuns.
Le Conseil d’administration détermine les orientations de l’activité
de la Société et veille à leur mise en œuvre, conformément à son
intérêt social et en considérant les enjeux sociaux et
```

**[S2] Schneider Electric | pages 428** (`Schneider_Electric-2025-01848`)

```text
|Prénom et nom|Date de<br>l’opération|Nature de l’opération|Description de l’instrument financier|Nombre de<br>titres/instruments|Prix unitaire|Montant<br>de l’opération|
|---|---|---|---|---|---|---|
|Philippe Knoche|25/02/2025|Acquisition|Actions ordinaires|505|230,60 €|116 453,00 €|
|Jean-Pascal Tricoire|24/03/2025|Acquisition|LTIP – Plans 40 & 41|30 782|–|–|
|Olivier Blum|24/03/2025|Acquisition|LTIP – Plan 41|13 377|–|–|
|Xiaoyun Ma|24/03/2025|Acquisition|LTIP – Plan 41|4 337|–|–|
|Clotilde Delbos|25/03/2025|Acquisition|Actions ordinaires|500|233,20 €|116 600,00 €|
|Laura (Xiaohong) Ding|28/07/2025|Acquisition|LTIP – Plan 41_bis_|288|–|–|
|Clotilde Delbos|04/09/2025|Acquisition|Actions ordinaires|500|215,95 €|107 975,00 €|
|Jean-Pascal Tricoire|24/09/2025|Apport|Actions ordinaires|760 822|232,45 €|176 853 073,90 €|
```

**[S3] Schneider Electric | pages 428** (`Schneider_Electric-2025-01847`)

```text
Document d’Enregistrement Universel.
(1) En direct ou par le biais du FCPE (Fonds Commun de Placement d’Entreprise) ou de sa société patrimoniale personnelle.
428
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|31 décembre 2025 sont les suivantes : Directeur général|Actions Schneider Electric|
|---|---|
|Directeur général|Actions Schneider Electric|
|Olivier Blum|78 915|
|Membre du Conseil d’administration||
|Jean-Pascal Tricoire|823 872(1)|
|Fred Kindle|40 000|
|Nive Bhagat|1 000|
|Giulia Chierchia|1 000|
|Clotilde Delbos|1 000|
|Laura Ding|2 061|
|Rita Félix|190|
|Philippe Knoche|1 000|
|Linda Knoll|1 000|
|Jill Lee|1 000|
|Anna Ohlsson-Leijon|1 000|
|Abhay Parasnis|1 000|
|Anders Runevad|1 000|
|Lip-Bu Tan|8 700|
|Bruno Turchet|531|
|**TOTAL**|**963 269**|
|Prénom et nom|Date de<br>l’opération|Nature de l’opération|Description de l’instrument financier|Nombre de<br>titres/instruments|Prix unitaire|Montant<br>de l’opération|
|---|---|---|---|---|---|---|
```

**[S4] Schneider Electric | pages 592** (`Schneider_Electric-2025-02545`)

```text
Incidence théorique de l'émission sur la valeur boursière actuelle de l’action Schneider Electric SE
L’incidence théorique de l’émission sur la valeur boursière actuelle de l’action Schneider Electric SE est de 0,40 %.
Elle a été calculée sur la base :
(i) d’un nombre d’actions composant le capital social au 30 juin 2025, soit 575 631 676 actions sur une base non diluée ;
(ii) d’un cours de bourse de 219,6434 euros par action Schneider Electric SE, cours égal à la moyenne des cours d’ouverture des
20 séances de bourse précédant la date de lancement de l’émission (le 16 septembre 2025) ;
(iii)de l’émission de 7 500 obligations de 100 000 euros de valeur nominale, susceptibles d’être converties en 2 339 828 actions ordinaires
Schneider Electric SE (311,9771 actions ordinaires pour 1 obligation) ;
592
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Col1|Avant émission|Après émission|
|---|---|---|
|Capitaux propres sociaux|5 290 330 506,05 €|6 040 330 506,05 €|
|Nombre d’actions base non diluée|575 631 676|577 971 504|
|Nombre d’actions base diluée*|582 036 560|584 376 388|
|Quote-part des capitaux propres sociaux base non diluée|9,19 €|10,45 €|
|Quote-part des capitauxpropres sociaux base diluée*|9,09 €|10,34 €|
```

**[S5] Schneider Electric | pages 457, 458** (`Schneider_Electric-2025-01974`)

```text
(1) Le plan d’attribution d’actions représente la valeur effective des actions acquises dont la période d’évaluation de la performance finissait en 2025 (LTIP 2023). Ces
Actions de performance lui ont été attribuées en 2023 alors qu’il n’était pas encore Directeur général.
Jean-Pascal Tricoire, Président (euros) – du 1er janvier au 31 décembre 2025
457
se.com
Schneider Electric
|1 200 000|1 134 120|2 943 297(1)|379 105|
|---|---|---|---|
|Fixe|Variable annuelle|Plan d’intéressement à long<br>terme|Autres|
|930 000|0|0|55 896|
|---|---|---|---|
|Fixe|Variable annuelle|Plan d’intéressement à long<br>terme|Autres|
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.2 Rapport sur les rémunérations
4.2.2 Rapport sur la rémunération attribuée ou versée
pendant l’exercice 2025 (say on pay ex-post)
4.2.2.1 Piliers et principes
Les principes et critères déterminant la rémunération pour 2025 décrits dans la présente section ont reçu le soutien des actionnaires
lors de l’Assemblée générale des actionnaires du 7 mai 2025, avec un taux d’approbation supérieur à 90 %. Ils sont réputés
constituer la dernière politique de rémunération approuvée par les actionnaires au sens de l’article L. 22-10-8 du Code de commerce
et gouvernent l’intégralité de la rémunération accordée par le Groupe aux Dirigeants mandataires sociaux jusqu’à l’approbation de
la prochaine politique par les actionnaires.
Pilier
```

**[S6] Schneider Electric | pages 487** (`Schneider_Electric-2025-02120`)

```text
|**Nombre d’actions à**<br>**l’attribution, dont :**|1 423 558<br>1 510 001|1 059 113||
|• Jean Pascal Tricoire|31 105|||
|• Olivier Blum|13 517<br>15 719|14 148|• À la cible : 13 970|
||||• Maximum : 16 066|
|• Dix premiers|123 522<br>143 510|85 534|• À la cible : 92 718|
|bénéficiaires|||• Maximum : 106 632|
|**Date d’acquisition**|24 mars 2025<br>27 juillet 2025<br>26 octobre 2025<br>28 mars 2026<br>4 mai 2026<br>26 juillet 2026<br>25 octobre 2026|26 mars 2027<br>30 juillet 2027<br>7 novembre 2027|26 mars 2028<br>30 juillet 2028<br>29 octobre 2028|
```

**[S7] Schneider Electric | pages 469** (`Schneider_Electric-2025-02034`)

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
Pour la période allant du 1er janvier au 31 décembre 2025, M. Jean-Pascal Tricoire n’a pas reçu et n’a pas bénéficié d’une rémunération
variable pluriannuelle, d’une rémunération exceptionnelle, d’options sur actions, d'actions de performance, d’une prime de bienvenue ou
de jetons de présence.
Les cotisations sociales patronales versées par les sociétés du Groupe au titre de la rémunération de M. Jean-Pascal Tricoire se sont
élevées à 247 326 euros pour la période allant du 1er janvier au 31 décembre 2025.
Il a été attribué à M. Jean-Pascal Tricoire 65 % de sa rémunération en numéraire décrite ci-dessus (rémunération fixe) en contrepartie de
ses fonctions de Président du Conseil d’administration de Schneider Electric SE exclusivement. Le solde lui a été octroyé pour l’exercice
de ses fonctions de Président de Schneider Electric Asia Pacific.
469
se.com
Schneider Electric
|Éléments de<br>rémunération<br>soumis au vote|Montants|Description|
|---|---|---|
|**Plan**|**0**|Rappel de la politique de rémunération 2025|
```

**[S8] Schneider Electric | pages 409** (`Schneider_Electric-2025-01760`)

```text
G O U V E R N E M E N T D ’ E N T R E P R I S E
4.1.1.2 Biographies du Directeur général et des membres du Conseil d’administration
R I
Liste des mandats et autres fonctions du Directeur général et des membres du Conseil d’administration
à la date du présent Document d’Enregistrement Universel
Olivier
Blum
Jean-Pascal
Tricoire
Directeur général
de Schneider Electric SE
Président du Conseil d’administration
de Schneider Electric SE
Comités du Conseil
d’administration
Taux de participation :
Âge : 62 ans
Nationalité : française
Adresse professionnelle :
Schneider Electric, 11th Floor,
683 King’s Road, Quarry Bay,
Hong Kong
823 872(1) actions Schneider Electric SE
Réunions
de comité
Âge : 55 ans
Nationalité : française
Adresse professionnelle :
Schneider Electric,
The Nest, Techno Hub 3, Dubai Silicon
Oasis, PO Box 341057 Dubaï, Émirats
Arabes Unis
78 915(2) actions Schneider Electric SE
Réunions
du Conseil
d’administration
100 %
100 %
Expérience et expertise
Jean-Pascal Tricoire est actuellement Président du Conseil d’administration
de Schneider Electric SE après avoir durant 18 ans successivement occupé
les fonctions de Président du Directoire et de Président-Directeur général.
Après ses débuts professionnels chez Alcatel, Schlumberger et Saint-Gobain,
il rejoint Schneider Electric (Merlin Gerin) en 1986. Il occupe entre 1988 et
2001 plusieurs fonctions opérationnelles au sein de Schneider Electric à
l’étranger, en Italie, en Chine, en Afrique du Sud et aux États-Unis. De janvier
2002 à fin 2003, il rejoint le Comité exécutif en tant que Directeur général de la
Division Internationale de Schneider Electric. En octobre 2003, il est nommé
```

**[S9] Schneider Electric | pages 598, 599** (`Schneider_Electric-2025-02573`)

```text
décembre 2025, le montant des obligations soumises à ce type de clause s’élève à 15,75 milliards d’euros ; et
• des restrictions statutaires à l’exercice des droits de vote (cf. section 7.4.2 du présent chapitre du Document d’Enregistrement
Universel) : suppression de la limitation statutaire des droits de vote à l’issue d’une offre publique.
598
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
I N F O R M A T I O N S A C T I O N N A I R E S
R I
7.5 Bourse
Les actions de la société sont cotées en France, sur l’Euronext Paris compartiment A. Elles se négocient à l’unité sous le code valeur ISIN :
FR0000121972. L’action Schneider Electric SE fait partie de l’indice CAC 40 établi par Euronext.
Transactions des 18 derniers mois à Paris
C H 7 – I N F O R M A T I O N S
S U R L A S O C I É T É
C H 1
C H 2
C H 3
C H 4
C H 5
C H 6
C H 8
C H 9
(1) Le volume indiqué correspond seulement au volume échangé sur NYSE Euronext.
Historique sur cinq ans
Performance de l’action Schneider Electric SE comparée à celle de l’indice CAC 40 (rebasé) sur cinq ans
260
240
220
200
180
160
140
120
100
80
Schneider Electric SE
CAC 40
60
Jan 2021
Jan 2022
Jan 2023
Jan 2025
Jan 2024
Déc 2025
599
se.com
Schneider Electric
```

**[S10] Schneider Electric | pages 426, 427** (`Schneider_Electric-2025-01840`)

```text
regard de l’ensemble des critères énoncés à l’article 10.5 du
Code de gouvernement d’entreprise AFEP-MEDEF (cf.
respectivement 12ème, 13ème et 14ème résolutions).
réalisées ou susceptibles d’être réalisées par Schneider
Electric et ces sociétés qui sont conclues à prix de marché
et ne sont en aucune mesure susceptibles d’être évoquées
au Conseil d’administration ;
les relations d’affaires existantes entre Schneider Electric et les
sociétés dans lesquelles les membres du Conseil
d’administration sont salariés ou exercent un mandat ne sont
pas de nature à porter atteinte à l’indépendance de ces
derniers ; en effet, lorsque de telles opérations existent, elles
sont conclues à prix de marché et leurs montants, inférieurs à
0,2 % du chiffre d’affaires consolidé de chaque groupe, sont
absolument non significatifs pour chaque partie, notamment au
regard des tailles respectives des groupes concernés.
426
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
G O U V E R N E M E N T D ’ E N T R E P R I S E
R I
Le tableau ci-après présente la situation de chaque administrateur au regard des critères d’indépendance énoncés à l’article 10.5 du
Code de gouvernement d’entreprise des sociétés cotées AFEP-MEDEF.
(1) Dans ce tableau,
représente un critère d’indépendance satisfait et
représente un critère d’indépendance non satisfait.
(2) M. Jean-Pascal Tricoire est l’ancien Président-Directeur général de Schneider Electric SE, l’ancien Président du Conseil d’administration de Schneider Electric
Industries SAS, l’ancien administrateur de Schneider Electric USA Inc., administrateur de Delixi Electric Ltd et Président du Conseil d’administration de Schneider
Electric Asia Pacific Ltd.
```

</details>

**Preuves de référence** (pages du PDF) :

- t-sch-05#1 : p428 : « …_bis_|288|–|–| |Clotilde Delbos|04/09/2025|Acquisition|Actions ordinaires|500|215,95 €|107 975,00 €| |Jean-Pascal Tricoire|24/09/2025|Apport|Actions ordinaires|760 822|232,45 €|176 853 073,90 €| |Société (Zouba<br>Limited) liée à M. Jean-<br>Pascal Tricoire,<br>Président du Conseil<br>d'administration|24/09/2025|Bénéficiaire<… »
- t-sch-05#2 : p428 : « …8|–|–| |Clotilde Delbos|04/09/2025|Acquisition|Actions ordinaires|500|215,95 €|107 975,00 €| |Jean-Pascal Tricoire|24/09/2025|Apport|Actions ordinaires|760 822|232,45 €|176 853 073,90 €| |Société (Zouba<br>Limited) liée à M. Jean-<br>Pascal Tricoire,<br>Président du Conseil<br>d'administration|24/09/2025|Bénéficiaire<br>d'un… »
- t-sch-05#3 : p428 : « …lotilde Delbos|04/09/2025|Acquisition|Actions ordinaires|500|215,95 €|107 975,00 €| |Jean-Pascal Tricoire|24/09/2025|Apport|Actions ordinaires|760 822|232,45 €|176 853 073,90 €| |Société (Zouba<br>Limited) liée à M. Jean-<br>Pascal Tricoire,<br>Président du Conseil<br>d'administration|24/09/2025|Bénéficiaire<br>d'un apport|Actions o… »

### Correctness

- [ ] oui [ ] non — [t-sch-05#1] (requis) Nombre d'actions apportées — valeur : 760822 actions — période : 24/09/2025 ; périmètre : Jean-Pascal Tricoire → **correct**, contexte : oui — Le nombre d'actions apportées est explicitement mentionné dans les extraits S1 et S2.
- [ ] oui [ ] non — [t-sch-05#2] (requis) Prix unitaire — valeur : 232,45 € — période : 24/09/2025 ; périmètre : apport → **correct**, contexte : oui — Le prix unitaire est explicitement mentionné dans les extraits S1 et S2.
- [ ] oui [ ] non — [t-sch-05#3] (requis) Montant de l'opération — valeur : 176853073,90 € — période : 24/09/2025 ; périmètre : apport → **correct**, contexte : oui — Le montant total de l'opération est explicitement mentionné dans les extraits S1 et S2.
- [ ] oui [ ] non — affirmation supplémentaire « Jean-Pascal Tricoire a réalisé une opération d'apport d'actions ordinaires Schneider Electric le 24/09/2025 » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Jean-Pascal Tricoire a réalisé une opération d'apport d'actions ordinaires Schneider Electric le 24/09/2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette opération portait sur 760 822 titres. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le prix unitaire était de 232,45 €. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le montant total de l'opération était de 176 853 073,90 €. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Jean-Pascal Tricoire a réalisé une opération d'apport d'actions ordinaires Schneider Electric le 24/09/2025 portant sur 760 822 titres au prix unitaire de 232,45 € pour un montant de 176 853 073,90 €. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

## 5. t-tte-07 (réponse correcte, TotalEnergies)

**Question** : Pourquoi TotalEnergies ne figure-t-elle pas dans les indices de référence alignés sur l'Accord de Paris ?

**Statut** `answer`. **Réponse** : TotalEnergies est exclue des indices de référence « Accord de Paris » en raison des critères d'exclusion de l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818, car l'entreprise tire plus de 10 % de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides.

1. TotalEnergies est exclue des indices de référence « Accord de Paris » sur la base des critères d'exclusion énoncés à l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818 de la Commission. [sources : S1]
2. TotalEnergies est exclue car elle tire plus de 10% de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 336** (`TotalEnergies-2025-01660`)

```text
évolution du Scope 1+2 des clients qui ne dépend pas que de
TotalEnergies
mais
de
divers
facteurs
externes
tels
que
les
comportements des consommateurs ou les politiques publiques. La
Compagnie suit les conditions d’atteinte de ses cibles dans le cadre des
exercices de plan long terme qu’elle effectue annuellement. Pour la
fixation de ses cibles, TotalEnergies est également à l’écoute de ses
parties prenantes (investisseurs, actionnaires, autorités publiques et
société civile notamment). Elle rend compte de ses progrès dans le cadre
de son Sustainability & Climate Progress Report.
TotalEnergies met en perspective ses cibles à l’horizon 2030 par rapport
aux scénarios de l’AIE.
Sa cible de baisse de l’intensité carbone cycle de vie des produits
énergétiques vendus(4) (-25% en 2030) positionne TotalEnergies sur une
trajectoire proche du scénario APS (Announced Pledges Scenario) du
World Energy Outlook 2024 de l’AIE, qui fait l’hypothèse d’une mise en
œuvre intégrale des objectifs de neutralité carbone pris par les États
parties à l’Accord de Paris.
TotalEnergies est exclue des indices de référence « Accord de Paris »
(« Paris aligned benchmark ») sur la base des critères d’exclusion
énoncés à l’article 12, paragraphe 1, points d) à g) du règlement délégué
(UE) 2020/1818 de la Commission, car elle tire plus de 10% de son
chiffre d’affaires de la prospection, de l’extraction, de la distribution ou du
raffinage de combustibles liquides. Les indices de référence « Accord de
Paris » sont une catégorie d’indices de référence qui visent à aligner les
```

**[S2] TotalEnergies | pages 336, 337** (`TotalEnergies-2025-01661`)

```text
(UE) 2020/1818 de la Commission, car elle tire plus de 10% de son
chiffre d’affaires de la prospection, de l’extraction, de la distribution ou du
raffinage de combustibles liquides. Les indices de référence « Accord de
Paris » sont une catégorie d’indices de référence qui visent à aligner les
capitaux sous gestion passive sur les objectifs de décarbonation de
l’Accord de Paris. Ils sont soumis à des normes minimales et à des
critères d’exclusion fixés par le règlement européen Benchmark et son
règlement délégué précité.
Une tierce partie (Wood Mackenzie) a audité les calculs réalisés et les
trajectoires présentées.
Evaluation qualitative des émissions de GES potentielles
verrouillées
Les émissions de GES verrouillées potentiellement liées aux principaux
actifs et produits de la Compagnie correspondent à une estimation des
émissions futures de GES susceptibles d’être causées par ces actifs ou
produits vendus au cours de leur durée de vie.
(1) Agence Internationale de l’Énergie scénario STEPS.
(2) -37% entre 2015 et 2030.
(3) Se reporter au glossaire pour la définition de cet indicateur.
(4) Se reporter au glossaire pour la définition de cet indicateur.
336
TotalEnergies — Document d’enregistrement universel 2025
Climat et Développement durable
Informations en matière de durabilité en application de la CSRD
5
Pour la Compagnie, ces émissions seraient liées pour l’essentiel :
– d’une part, pour ce qui concerne ses actifs, aux émissions Scope 1+2
En 2025, TotalEnergies a poursuivi ses progrès, grâce à la croissance de
```

**[S3] TotalEnergies | pages 336** (`TotalEnergies-2025-01659`)

```text
énergétiques vendus – TotalEnergies
Objectifs TotalEnergies
NZE 2025 (1,5 °C)
(a) Intensité carbone cycle de vie des produits énergétiques vendus (se reporter au
glossaire pour la définition de cet indicateur) et évolution de l’intensité carbone de
l’énergie mondiale calculée comme le rapport entre les émissions mondiales de CO2
des énergies fossiles (Mt CO2) et l’approvisionnement total en énergie primaire (EJ)
du World Energy Outlook de l’AIE 2024 et 2025. La production d’électricité
renouvelable (éolienne, solaire, hydro-électrique) intégrée dans ces scénarios est
ramenée sur une même base fossile en prenant en compte un facteur de
substitution de 2,63 (38%) pour les rendre comparables avec l’intensité carbone
cycle de vie des produits énergétiques vendus de TotalEnergies.
Exclusion de la Compagnie des indices de référence
« Accord de Paris »
Les cibles de TotalEnergies à horizon 2030 dessinent des trajectoires
comparables à celles de certains scénarios publics reconnus (AIE –
scénarios APS et STEPS, Fit for 55 de l’Union européenne(2)). L’atteinte
des cibles de réduction des émissions Scope 1+2 (cible nette) et de
méthane du domaine opéré dépend principalement de la Compagnie
tandis que l’évolution du Scope 3(3) de TotalEnergies suppose une
évolution du Scope 1+2 des clients qui ne dépend pas que de
TotalEnergies
mais
de
divers
facteurs
externes
tels
que
les
comportements des consommateurs ou les politiques publiques. La
Compagnie suit les conditions d’atteinte de ses cibles dans le cadre des
```

**[S4] TotalEnergies | pages 25** (`TotalEnergies-2025-00077`)

```text
10
EP Europe du Sud
à
d’ici
EP Océanie
RC Moyen-Orient
RC Europe
Occidentale
5
EP Amérique du Nord
Integrated
Power
GRP GNL
0
0
10
20
30
40
50
60
70
80
90
100
Évolution du risque physique
2050
-5
Niveau de risque physique actuel
(a) SSP5-8.5 est un scénario pessimiste prenant pour hypothèses entre autres de fortes
émissions de GES liées à une forte dépendance aux énergies fossiles. Selon le
GIEC, la « meilleure estimation » d’évolution de température à la surface du globe
associée à SSP5-8.5 est de +4,4°C [3,3 - 5,7 °C] sur la période 2081-2100.
1.2.15 Nos évaluations extra-financières
place TotalEnergies au meilleur parmi ses pairs. Notamment, la qualité
de nos plans d’action biodiversité est donnée en exemple de bonne
pratique dans le rapport qui accompagne le classement.
Ecovadis
TotalEnergies est aujourd’hui reconnue dans les principales évaluations
extra-financières comme une référence dans son secteur d’activité pour
sa stratégie et ses actions en faveur de la transition énergétique, sa prise
en compte des questions environnementales, ses exigences en matière
de responsabilité sociale et de bonne gouvernance, et son haut niveau
de transparence.
En 2025, TotalEnergies continue de figurer dans de nombreux indices
extra-financiers regroupant les compagnies les plus performantes,
notamment dans l’indice FTSE4Good et dans les indices MSCI Europe
Screened, MSCI World Screened, MSCI Europe Filtered et MSCI ACWI
Select Screened.
Dans le cadre du Sustainability Rating de 2025, TotalEnergies a obtenu
une médaille de platine pour TotalEnergies Electricité et Gaz France SA
```

**[S5] TotalEnergies | pages 333** (`TotalEnergies-2025-01640`)

```text
637 en ce qui concerne la publication d’informations sur les risques environnementaux, sociaux et de gouvernance (JO L 324 du 19.12.2022, p. 1).
(7) Règlement délégué (UE) 2020/1818 de la Commission du 17 juillet 2020 complétant le règlement (UE) 2016/1011 du Parlement européen et du Conseil par des normes minimales
pour les indices de référence « transition climatique » de l’Union et les indices de référence « accord de Paris » de l’Union (JO L 406 du 3.12.2020, p. 17).
TotalEnergies — Document d’enregistrement universel 2025 333
|Col1|Col2|Col3|Référence règlement|Référence loi|Col6|
|---|---|---|---|---|---|
|Exigence de publication|||sur les indices de|européenne||
|et point de donnée relatif|Référence SFDR(1)|Référence pilier 3(2)|référence(3)|sur le climat(4)|Section concernée|
|**ESRS S2-4**|Indicateur nº 14,||||5.2.3.2 A - Politiques|
|Problèmes et incidents en|tableau 3, annexe I||||relatives aux|
|matière de droits de l’homme|||||travailleurs de la|
|recensés en amont ou en aval de|||||chaîne de valeur|
|la chaîne de valeur|||||(S2-1)|
|paragraphe 36||||||
|**ESRS S3-1**|Indicateur nº 9,||||5.2.3.3 A Politiques|
```

**[S6] TotalEnergies | pages 335** (`TotalEnergies-2025-01653`)

```text
(b) Vue proportionnelle conformément à l’acte délégué de l’UE 2021/2178 du 6 juillet
Chaque projet d’investissement significatif fait l’objet d’une évaluation
prenant en considération les objectifs de l’Accord de Paris sur la base
des critères suivants :
2021. Cette vue proportionnelle intègre la contribution des sociétés en contrôle
conjoint et de celles sur lesquelles TotalEnergies exerce une influence notable,
comptabilisées par la méthode mise en équivalence. Une table de rapprochement
est fournie au point 5.2.2.6 C.
– l’économie du projet est analysée dans un scénario de prix des
hydrocarbures compatible avec l’objectif de l’Accord de Paris de limiter
l’élévation de température « nettement en dessous de 2 °C » et en
considérant un prix interne du CO2 à 100 $/t (ou le prix en vigueur
dans un pays donné, s’il est supérieur) ;
– pour les nouveaux projets pétroliers et gaziers (projets greenfield et
Dans le cadre d’une transition énergétique équilibrée et d’une demande
d’énergie mondiale en croissance, TotalEnergies, en tant que compagnie
multi-énergies intégrée mondiale de production et de fourniture
d’énergies, est et sera amenée à poursuivre ses investissements dans
des activités non alignées sur les critères du règlement délégué (UE)
2021/2139 de la Commission européenne. En effet, la demande de
pétrole pourrait commencer à décliner dans le courant de la décennie
2030 mais moins vite que le taux actuel de déclin naturel des champs
existants (estimé en moyenne à 8% par an sur la prochaine décennie
selon l’AIE(4)). TotalEnergies considère donc que de nouveaux projets
pétroliers sont nécessaires pour répondre à cette demande et maintenir
```

**[S7] TotalEnergies | pages 16** (`TotalEnergies-2025-00035`)

```text
TotalEnergies soutient l’Accord de Paris, qui appelle à réduire les
émissions de gaz à effet de serre dans le cadre du développement
durable et de l’éradication de la pauvreté, et dont l’objectif global est de
limiter le réchauffement de la planète nettement en dessous de 2 °C d’ici
2100 par rapport aux niveaux préindustriels.
Le changement climatique est une réalité et nécessite la mobilisation
collective de toutes les parties prenantes. L’Accord de Paris de 2015 a
considérablement amélioré la prise de conscience de la nécessité de
lutter contre le changement climatique et a incité à renforcer l’action
collective pour amorcer la transition du système énergétique mondial.
compétitif d’actifs renouvelables (solaire, éolien terrestre, éolien
offshore) et flexibles (CCGT, stockage) afin de fournir à ses clients de
l’électricité bas carbone, disponible 24 heures sur 24, 7 jours sur 7.
Nous prévoyons d’augmenter notre production d’électricité à plus de
100 TWh d’ici 2030, ce qui représenterait 20% de notre production
d’énergie à cet horizon. De plus, nous investissons dans les molécules
bas carbone, en particulier les biocarburants et les carburants
d’aviation durables (SAF).
Une transformation massive des systèmes énergétiques mondiaux est
nécessaire pour atteindre les objectifs de l’Accord de Paris. Le double
défi consistant à « offrir une énergie plus abordable pour tous tout en
réduisant les émissions de gaz à effet de serre » est un défi pour la
société dans son ensemble, où les gouvernements, les investisseurs, les
entreprises et les consommateurs ont tous un rôle important à jouer.
Un indicateur clé de notre contribution à la transition de nos clients et des
```

**[S8] TotalEnergies | pages 302** (`TotalEnergies-2025-01478`)

```text
indirectes (Scope 1+2+3) à l’échelle mondiale.
TotalEnergies soutient l’Accord de Paris, qui appelle à réduire les
émissions de gaz à effet de serre dans le cadre du développement
durable et de l’éradication de la pauvreté, et dont l’objectif global est de
limiter le réchauffement de la planète nettement en dessous de 2 °C d’ici
2100 par rapport aux niveaux préindustriels.
Le changement climatique est une réalité et nécessite la mobilisation
collective de toutes les parties prenantes. L’Accord de Paris de 2015 a
considérablement amélioré la prise de conscience de la nécessité de
lutter contre le changement climatique et a incité à renforcer l’action
collective pour amorcer la transition du système énergétique mondial.
Dans le cadre de son premier rapport sur le développement durable
(CSRD) publié en mars 2025 conformément aux exigences de l’UE,
TotalEnergies a précisé son approche « ensemble avec la société » en
soulignant certaines interdépendances et incertitudes : « La transition
énergétique requiert la participation de l’ensemble des parties prenantes,
des États régulateurs aux clients finaux, en passant par les acteurs
industriels. TotalEnergies déploie une stratégie qui soutient cette
transition collective et permettra à notre Compagnie de s’adapter aux
différents scénarios susceptibles de se matérialiser en fonction des
évolutions que connaîtront les technologies bas carbone (vitesse de
pénétration, baisse de leur coût), les relations géopolitiques, les
échanges internationaux et le comportement des consommateurs. »
Une transformation massive des systèmes énergétiques mondiaux est
nécessaire pour atteindre les objectifs de l’Accord de Paris. Le double
défi consistant à « offrir une énergie plus abordable pour tous tout en
```

**[S9] TotalEnergies | pages 422** (`TotalEnergies-2025-02172`)

```text
ordinaire. La cotation des actions ordinaires de TotalEnergies sur le
NYSE facilite l’accès au titre pour les investisseurs américains.
Codes (Euronext)
Capitalisation boursière sur Euronext Paris
et dans la zone euro au 31 décembre 2025
Source : Bloomberg
TotalEnergies SE est la huitième capitalisation boursière sur le marché
réglementé d’Euronext Paris et la dix-septième capitalisation de
l’Euro Stoxx 50.
Flottant
Codes (NYSE)
Au 31 décembre 2025, le facteur de calcul du flottant défini par Euronext
Paris pour le calcul de la pondération de TotalEnergies SE dans le
CAC 40 s’élevait à 90%.
Valeur nominale
2,50 euros.
Notation de la dette
(long terme/perspective/court terme)
Principaux indices au 31 décembre 2025
6.1.2
Performance de l’action
6.1.2.1 Évolution des cours de bourse sur l’année 2025
L’évolution du cours de bourse de l’action TotalEnergies en 2025, comparée à celle des cours de ses principaux pairs cotés en Europe et aux États-Unis,
est reflétée dans les tableaux suivants :
Aux États-Unis(1)
En Europe
(1) Cours des American Depositary Receipts pour Shell, BP et ENI. Cours des American Depositary Receipts de TotalEnergies au 31 décembre 2024 et des actions ordinaires de
TotalEnergies au 31 décembre 2025.
422
TotalEnergies — Document d’enregistrement universel 2025
```

**[S10] TotalEnergies | pages 421, 422** (`TotalEnergies-2025-02171`)

```text
|6.4.1|Principaux actionnaires|430|6.6.6|Contacts|438|
|6.4.2|Participation des salariés au capital|431||||
|6.4.3|Structure de l’actionnariat|432||||
TotalEnergies et ses actionnaires
Cotation boursière
6
6.1
Cotation boursière
6.1.1
Cotation de l’action
Places de cotation et marchés
Présence dans les principaux indices extra-ﬁnanciers
– Paris (Euronext Paris) ;
FTSE4Good, MSCI Europe Screened, MSCI World Screened, MSCI
Europe Filtered et MSCI ACWI Select Screened.
– Bruxelles (Euronext Brussels) ;
– Londres (London Stock Exchange) ;
– New York (New York Stock Exchange ou NYSE).
Capitalisation boursière au 31 décembre 2025
Sur la base d’un capital social composé de 2 206 585 543 actions
au 31 décembre 2025
Depuis le 8 décembre 2025, les actions ordinaires de TotalEnergies sont
cotées sur le NYSE. Désormais, la cotation des actions ordinaires de
TotalEnergies en Europe et sur le NYSE permet des horaires de
négociation étendus sur les marchés européen et américain. À cet effet,
le programme des certificats représentant des American Depositary
Shares (ADR) a été résilié. Les ADR ont été convertis en actions
ordinaires TotalEnergies. Chaque ADR a été échangé contre une action
ordinaire. La cotation des actions ordinaires de TotalEnergies sur le
NYSE facilite l’accès au titre pour les investisseurs américains.
Codes (Euronext)
Capitalisation boursière sur Euronext Paris
et dans la zone euro au 31 décembre 2025
Source : Bloomberg
```

</details>

**Preuves de référence** (pages du PDF) :

- t-tte-07#1 : p336 (fait texte : voir la page)
- t-tte-07#2 : p336 : « …2 (tous secteurs confondus) - Scénarios AIE (WEO 2024 et 2025(a)) En % par rapport à 2015 2015 2020 2025 2030 2035 10 CPS 2025 (2,9 °C) 0 STEPS 2025 (2,5 °C) -10 -20 -30 APS 2024 (1,7 °C) -40 -50 NZE 2025 (1,5 °C) AIE - Émissions de CO2 (Énergie) Émissions brutes Scope 1+2, périmètre opéré TotalEnergies Objectifs TotalE… »
- t-tte-07#3 : p336 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-tte-07#1] (requis) TotalEnergies est exclue des indices « Accord de Paris » — période : 2025 ; périmètre : Compagnie → **correct**, contexte : oui — La réponse confirme explicitement l'exclusion de TotalEnergies des indices de référence Accord de Paris.
- [ ] oui [ ] non — [t-tte-07#2] (requis) Seuil de chiffre d'affaires issu des combustibles liquides — valeur : 10 % — période : 2025 ; périmètre : critère d'exclusion → **correct**, contexte : oui — La réponse mentionne correctement le seuil de 10 % du chiffre d'affaires.
- [ ] oui [ ] non — [t-tte-07#3] (requis) Les activités visées : prospection, extraction, distribution ou raffinage de combustibles liquides — période : 2025 ; périmètre : critère d'exclusion → **correct**, contexte : oui — La réponse liste correctement les activités visées : prospection, extraction, distribution ou raffinage de combustibles liquides.
- [ ] oui [ ] non — affirmation supplémentaire « TotalEnergies est exclue des indices de référence « Accord de Paris » en raison des critères d'exclusion de l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « TotalEnergies est exclue des indices de référence « Accord de Paris » sur la base des critères d'exclusion énoncés à l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818 de la Commission. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « TotalEnergies est exclue car elle tire plus de 10% de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « TotalEnergies est exclue des indices de référence « Accord de Paris » sur la base des critères d'exclusion énoncés à l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818 de la Commission. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « TotalEnergies est exclue car elle tire plus de 10% de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 6. t-bnp-10 (réponse correcte, BNP Paribas)

**Question** : Fin 2025, BNP Paribas a engagé le rachat d'un acteur de la location longue durée de véhicules : lequel, quelle taille aurait le nouvel ensemble et quand l'opération doit-elle être bouclée ?

**Statut** `answer`. **Réponse** : Fin 2025 (en décembre 2025), Arval (filiale de BNP Paribas) est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition d'Athlon, un fournisseur de flotte et de solutions de mobilité. Le nouvel ensemble permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules. La finalisation de cette acquisition à 100 % est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies.

1. En décembre 2025, Arval est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition du fournisseur de flotte et de solutions de mobilité Athlon. [sources : S3]
2. Cette opération stratégique permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules. [sources : S3]
3. La finalisation de l'acquisition à 100% d'Athlon est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 273** (`BNP_Paribas-2025-01136`)

```text
Commodities, Primary, Credit et Repo Financing et les activités EPS
(Equity & Prime Services), incluant Equities Derivatives, Cash Equities
et Prime Services.
Securities Services   : Securities Services propose des solutions
intégrées à tous les acteurs du cycle d’investissement, sell‑side,
buyside et émetteurs.
Le 1 juillet 2025, BNP Paribas a finalisé l’acquisition d’AXA IM. Cette
acquisition vise à créer au sein d’IPS une plateforme de gestion
d’actifs européenne de premier plan, en combinant les expertises
d’AXA IM, de BNP Paribas Asset Management (BNP Paribas AM),
et BNP Paribas Real Estate Investment Management (BNP Paribas
REIM). Le rapprochement de ces activités constituera une plateforme
de gestion d’actifs de plus de 1 600 milliards d’euros d’actifs sous
gestion, dont 850 milliards d’euros d’actifs sous gestion dans
l’épargne de long terme.
Arval : spécialiste de la location longue durée de véhicules et de la
mobilité, Arval offre aux entreprises (allant des grandes
multinationales aux petites et moyennes entreprises), à leurs
collaborateurs et aux particuliers des solutions sur mesure pour
optimiser leur mobilité.
Le nouvel ensemble sera en mesure d’offrir une gamme très large de
solutions d’investissement, de consolider un engagement déjà fort en
faveur de la durabilité et de renforcer sa capacité d’innovation. La
réorganisation des entités légales a été initiée au 31 décembre 2025,
et devrait permettre une mise en place progressive du modèle
opérationnel cible à partir de mi‑2026.
Leasing Solutions   : BNP   Paribas Leasing Solutions propose aux
entreprises et aux professionnels, via plusieurs canaux –
```

**[S2] BNP Paribas | pages 10, 11** (`BNP_Paribas-2025-00020`)

```text
Communiqué de presse en date du 8 décembre 2025 : Le Groupe BNP Paribas vend sa participation dans AG Insurance et formalise un partenariat à long terme avec Ageas. La
finalisation de cette opération est attendue au 2ème trimestre 2026, après obtention des autorisations réglementaires nécessaires.
Communiqué de presse en date du 12 décembre 2025 : entrée en discussions exclusives avec Holmarcom en vue de la cession de BMCI au Maroc
Communiqué de presse en date du 18 décembre 2025 : Création du co‑leader européen de la location longue durée de véhicules - Acquisition d'Athlon. La signature de
l’opération envisagée est soumise au processus d’information et de consultation des instances représentatives du personnel des entités concernées. La finalisation de
l’acquisition à 100% d’Athlon est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
8
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation des pôles et des métiers
1.4
Présentation des pôles et des métiers
CORPORATE AND INSTITUTIONAL BANKING
France’s Best Investment Bank ;
■
India’s Best Bank for Sustainable Finance ;
■
Indonesia’s Best Investment Bank for M&A ;
■
Ireland’s Best Investment Bank for DCM ;
■
Avec plus de 40 000 collaborateurs répartis dans 52 pays, Corporate
& Institutional Banking (CIB) sert à la fois des clients entreprises et
institutionnels (banques, compagnies d’assurance, gestionnaires
d’actifs, etc.), en leur offrant des solutions sur mesure en matière de
marchés de capitaux, de métiers titres, de financement, de gestion
```

**[S3] BNP Paribas | pages 19** (`BNP_Paribas-2025-00056`)

```text
En 2025, BNP Paribas Leasing Solutions compte 882 215 clients, a
financé plus de 298 000 projets pour un volume total de 15,5
milliards d’euros. Le montant total de ses encours sous gestion à fin
décembre 2025 s’élève à 38,8 milliards d’euros.
(1)
En 2025, BNP Paribas Leasing Solutions a été désigné « European
Lessor of the Year » et « Vendor Finance Provider » par Leasing Life,
magazine dédié au Leasing en Europe
.
BNP PARIBAS PERSONAL INVESTORS
En décembre 2025, Arval est entré en négociations exclusives avec
Mercedes‑Benz Group pour l’acquisition du fournisseur de flotte et
de solutions de mobilité Athlon, une opération stratégique qui
permettrait de créer un co‑leader européen de la location longue
durée avec près de 2,3 millions de véhicules, renforçant la position
d’Arval sur des marchés clés et plaçant la mobilité durable au cœur
des priorités.
Arval est le membre fondateur de l’Alliance globale Element‑Arval.
Les flottes de l’ensemble des membres de l’Alliance représentent 4,6
millions de véhicules dans 54 pays.
La stratégie RSE d’Arval a été récompensée par la médaille Platinum
EcoVadis 2025 pour la deuxième année consécutive, ce qui la place
dans le top 1 % des entreprises évaluées.
BNP Paribas Personal Investors est un spécialiste digital des services
bancaires et d’investissement. Il propose à plus de 2 millions de
clients particuliers un large éventail de services bancaires et de
crédit, d’épargne et d’investissement à court et à long terme via
internet, et aussi par téléphone ou en face-à-face. Il met à leur
disposition des outils d’aide à la décision, des conseils et des
analyses.
```

**[S4] BNP Paribas | pages 18, 19** (`BNP_Paribas-2025-00055`)

```text
BNP Paribas Bank Polska S.A. | Top Employers Institute
Türk Ekonomi Bankası A.S. | Top Employers Institute
UKRSIBBANK BNP Paribas Group | Top Employers Institute.
BNP Paribas El Djazaïr | Top Employers Institute.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
16
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation des pôles et des métiers
■
les distributeurs, concessionnaires, revendeurs et intégrateurs
d’équipements professionnels avec des solutions d’aide à la
vente ainsi qu’une large gamme de produits financiers et de
services visant à répondre aux besoins de leurs clients ;
les entreprises, collectivités, artisans et professionnels, avec
des solutions pour financer leurs investissements.
■
Fin 2025, Arval comptait près de 8 700 collaborateurs, dans les 28
pays où la société est implantée, louait près de 1,9 million de
véhicules à ses 440 000 clients, qui bénéficient de solutions de
mobilité
alternatives
à
la
voiture
individuelle
telles
que
l’autopartage, les cartes de mobilité ou encore la location de vélo.
Arval est le n° 2 du secteur de la location longue durée de véhicules
multi‑marques en Europe, occupant les places de n° 2 en France,
Espagne, Italie et Belgique, n° 1 en Pologne et n° 3 aux Pays‑Bas
(source Frost & Sullivan à fin décembre 2024).
En 2025, BNP Paribas Leasing Solutions compte 882 215 clients, a
financé plus de 298 000 projets pour un volume total de 15,5
milliards d’euros. Le montant total de ses encours sous gestion à fin
décembre 2025 s’élève à 38,8 milliards d’euros.
(1)
```

**[S5] BNP Paribas | pages 368** (`BNP_Paribas-2025-01615`)

```text
transaction et les systèmes de paiement, telles que par exemple les
technologies blockchain et les services qui y sont liés, ou susceptibles
d’impacter significativement les mécanismes fondamentaux du
système bancaire actuel, telles que par exemple les monnaies digitales
des banques centrales, se sont développées ces dernières années ou
pourraient connaître un essor dans un avenir proche.
Le Groupe BNP Paribas procède régulièrement à des opérations
d’acquisition de sociétés ou de rapprochement d’activités. Pour
rappel, les dernières opérations significatives du Groupe BNP Paribas
ont été l’acquisition du capital de Kantox en 2023, les acquisitions de
BCC Vita SpA et de Neuflize Vie en 2024, l’acquisition de 100 % d’AXA
Investment Managers finalisée le 1 juillet 2025 ainsi que l’entrée
en négociations exclusives pour l’acquisition d’Athlon par Arval dans
le secteur de la location longue durée de véhicules
. Une
intégration réussie ainsi que la réalisation de synergies nécessitent,
entre autres, une coordination satisfaisante des efforts du
développement de l’activité et du marketing, le maintien du
personnel de direction clé, des politiques d’embauche et de
formation efficaces ainsi que l’adaptation des systèmes d’information
et des systèmes informatiques. Toute difficulté rencontrée au cours
du processus de regroupement des activités est susceptible
d’engendrer une augmentation des coûts d’intégration ainsi que des
économies ou bénéfices plus faibles qu’anticipé. De ce fait, il ne peut
y avoir de garantie quant à l’étendue des synergies réalisées ni quant
à leur date de réalisation. De plus, le processus d’intégration des
activités opérationnelles existantes du Groupe BNP Paribas avec les
```

**[S6] BNP Paribas | pages 18** (`BNP_Paribas-2025-00054`)

```text
la promotion, la vente et la gestion de solutions de financement.
Arval est un acteur majeur de la location longue durée de véhicules
et un spécialiste des solutions de mobilité. En tant que métier
spécialisé appartenant à la division Commercial, Personal Banking &
Services de BNP Paribas, Arval est positionné au cœur du modèle
intégré du groupe. Arval offre à ses clients entreprises (des grandes
multinationales aux petites et moyennes entreprises), ses
partenaires, leurs collaborateurs et aux particuliers des services sur
mesure pour leurs déplacements.
BNP Paribas Personal Finance poursuit son développement centré
autour de l’accélération de la mobilité durable, du renforcement de
l’e‑commerce et de l’extension de solutions de financement
innovantes, ainsi que la généralisation de parcours clients
intégralement digitaux. Ce modèle repose sur une articulation claire
entre, d’une part, les partenariats retail qui constituent un puissant
moteur d’acquisition de clients et, d’autre part, la clientèle finale
(1)
(2)
(3)
(4)
(5)
(6)
(7)
(8)
(9)
Customer Excellence Awards 2025 | SS&C Blue Prism.
FinAwards 2025 : Укрсиббанк визнано найстійкішим банком — Мінфін.
Sustainable Finance Forum : La BMCI signe deux accords pour financer des projets verts – GEFF Morocco.
BNP Paribas El Djazaïr opens its doors to circular economy champions from the Greentech Challenge.
BMCI Groupe BNP Paribas | Top Employers Institute
BNP Paribas Bank Polska S.A. | Top Employers Institute
Türk Ekonomi Bankası A.S. | Top Employers Institute
UKRSIBBANK BNP Paribas Group | Top Employers Institute.
BNP Paribas El Djazaïr | Top Employers Institute.
```

**[S7] BNP Paribas | pages 899** (`BNP_Paribas-2025-03758`)

```text
|Belgique|8 décembre 2025|Contribution de BNP Paribas Cardif au capital<br>d’Ageas à hauteur de 1,1 milliard d’euros dans le<br>contexte de la signature d’un accord cadre entre<br>1,1 Md€|Sous réserves des accords<br>avec les autorités<br>compétentes|
|France|21 décembre 2024|le Groupe BNP Paribas et Ageas centré sur<br>l’activité de bancassurance en Belgique<br>Acquisition par BNP Paribas Cardif de 100 % <br>5,1 Md€||
|France|14 avril 2024|d’AXA IM auprès d’AXA, couplé à la conclusion d’un<br>partenariat de long terme pour la gestion d’une<br>large part des actifs d’AXA. Combiné aux<br>plateformes de gestion d’actifs existantes de<br>BNP Paribas, le nouvel ensemble deviendrait le<br>leader européen de la gestion d’épargne longue<br>pour les groupes d’assurance et les fonds de<br>pensions, avec un total de c. 1 500 Md€ d’actifs<br>sous gestion dont 850 Md€ d’actifs issus de<br>l’épargne longue<br>Acquisition par le Groupe BNP Paribas, par<br>Fosun : c. 730 M€||
```

**[S8] BNP Paribas | pages 899, 900** (`BNP_Paribas-2025-03759`)

```text
|France|14 avril 2024|d’AXA IM auprès d’AXA, couplé à la conclusion d’un<br>partenariat de long terme pour la gestion d’une<br>large part des actifs d’AXA. Combiné aux<br>plateformes de gestion d’actifs existantes de<br>BNP Paribas, le nouvel ensemble deviendrait le<br>leader européen de la gestion d’épargne longue<br>pour les groupes d’assurance et les fonds de<br>pensions, avec un total de c. 1 500 Md€ d’actifs<br>sous gestion dont 850 Md€ d’actifs issus de<br>l’épargne longue<br>Acquisition par le Groupe BNP Paribas, par<br>Fosun : c. 730 M€||
|Espagne|n.c.|l’intermédiaire de sa filiale d’assurance<br>BNP Paribas Cardif, de 17 millions de titres<br>détenus par le Groupe Fosun dans Ageas,<br>complétée ultérieurement par l’achat de<br>4,5 millions de titres Ageas sur le marché<br>Marché : Non public<br>Acquisition par Banco Cetelem auprès d’Orange<br>Bank Espagne d’un portefeuille de crédits pour le<br>Non public|En parallèle de la reprise<br>de l’activité d’Orange Bank|
|||financement des terminaux mobiles|en Espagne|
INFORMATIONS GÉNÉRALES
Informations sur les implantations et les activités relatives à l’exercice 2025
8.6
Informations sur les implantations
et les activités relatives à l’exercice 2025
```

**[S9] BNP Paribas | pages 178, 179** (`BNP_Paribas-2025-00735`)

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

**[S10] BNP Paribas | pages 271** (`BNP_Paribas-2025-01124`)

```text
Les engagements d’achats de véhicules et d’équipements, destinés à une mise en location simple, s’élèvent à 4,8   milliards d’euros au
31 décembre 2025, contre 5,2 milliards d’euros au 31 décembre 2024.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
269
|En millions d’euros, au|31 décembre 2025<br>Cumul des<br>amortissements<br>Valeur brute et pertes de Valeur nette<br>comptable valeur comptable|Valeur brute<br>comptable|Cumul des<br>amortissements<br>et pertes de<br>valeur|31 décembre 2024<br>Valeur nette<br>comptable|
|---|---|---|---|---|
|**IMMEUBLES DE PLACEMENT**|**617**<br>**(236)**<br>**381**|**855**|**(331)**|**524**|
|Terrains et constructions|11 253<br>(4 663)<br>6 590|11 049|(4 758)|6 291|
|Equipement, Mobilier, Installations|6 912<br>(5 339)<br>1 573|7 067|(5 468)|1 599|
|Biens mobiliers donnés en location|55 928<br>(12 322)<br>43 606|51 333|(11 021)|40 312|
|Autres immobilisations corporelles|2 781<br>(1 330)<br>1 451|2 924|(1 336)|1 588|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-bnp-10#1 : p19 (fait texte : voir la page) ; p368 (fait texte : voir la page)
- t-bnp-10#2 : p19 : « …flotte et de solutions de mobilité Athlon, une opération stratégique qui permettrait de créer un co‑leader européen de la location longue durée avec près de 2,3 millions de véhicules, renforçant la position d’Arval sur des marchés clés et plaçant la mobilité durable au cœur des priorités. Arval est le membre fondateu… »
- t-bnp-10#3 : p10 : « …Management (BNPP AM)) ont fusionné leurs principales entités juridiques sous une structure unifiée détenue par BNP Paribas Cardif. Elles opèrent à partir de 2026 sous une seule marque – BNP Paribas Asset Management. BNP Paribas signe un accord avec Deutsche Bank pour la reprise de son activité de Prime Brokerage. Créa… »

### Correctness

- [ ] oui [ ] non — [t-bnp-10#1] (requis) La cible est Athlon (Mercedes-Benz Group), acquise via Arval — période : décembre 2025 ; périmètre : Arval → **correct**, contexte : oui — La réponse identifie correctement la cible (Athlon, Mercedes-Benz Group), l'acquéreur (Arval, filiale de BNP Paribas) et la période (décembre 2025).
- [ ] oui [ ] non — [t-bnp-10#2] (requis) Taille du nouvel ensemble, en millions de véhicules — valeur : 2,3 millions de véhicules — période : décembre 2025 ; périmètre : Arval + Athlon → **correct**, contexte : oui — La réponse mentionne correctement la taille du nouvel ensemble (près de 2,3 millions de véhicules).
- [ ] oui [ ] non — [t-bnp-10#3] (requis) Année attendue de finalisation de l'acquisition — valeur : 2026 année — période : 2026 ; périmètre : acquisition de 100 % d'Athlon → **correct**, contexte : oui — La réponse indique correctement que la finalisation est attendue courant 2026.

### Faithfulness

- [ ] oui [ ] non — « En décembre 2025, Arval est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition du fournisseur de flotte et de solutions de mobilité Athlon. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette opération stratégique permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La finalisation de l'acquisition à 100% d'Athlon est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En décembre 2025, Arval est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition du fournisseur de flotte et de solutions de mobilité Athlon. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2 « Cette opération stratégique permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile
- [ ] oui [ ] non — affirmation 3 « La finalisation de l'acquisition à 100% d'Athlon est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile

## 7. t-lvmh-07 (réponse correcte, LVMH)

**Question** : Au Conseil de LVMH, qui veille sur l'information de durabilité et sa certification, et en quoi consiste concrètement ce rôle ?

**Statut** `answer`. **Réponse** : Au sein du Conseil d'administration de LVMH, c'est le Comité d'audit de la performance qui veille sur le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que sur sa certification. Concrètement, ses missions consistent à : suivre le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que le processus mis en œuvre pour déterminer les informations à publier conformément à la réglementation, présenter au Conseil d'administration le compte rendu de la mission de certification des informations en matière de durabilité, vérifier l'indépendance du cabinet en charge de la certification des informations en matière de durabilité et suivre la réalisation de ses missions.

1. Le Comité d'audit de la performance a pour mission de suivre le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que le processus mis en œuvre pour déterminer les informations à publier conformément à la réglementation. [sources : S7]
2. Le Comité d'audit de la performance présente au Conseil d'administration le compte rendu de la mission de certification des informations en matière de durabilité. [sources : S7]
3. Le Comité d'audit de la performance vérifie l'indépendance du cabinet en charge de la certification des informations en matière de durabilité et suit la réalisation de ses missions. [sources : S7]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 32** (`LVMH-2025-00097`)

```text
Rapport de durabilité
Informations générales
2.
GOUVERNANCE
2.1
Le rôle des organes d’administration, de direction et de surveillance
Le Conseil d’administration est l’instance stratégique de la
société LVMH. Il a pour objectifs prioritaires l’accroissement de
la valeur de l’entreprise et la défense de l’intérêt social. Il s’attache
à promouvoir la création de valeur par l’entreprise à long terme et
la défense de l’intérêt social, en prêtant une attention particulière
aux enjeux sociaux, environnementaux et climatiques de son
activité. La composition et les compétences des membres du
Conseil d’administration figurent au chapitre Gouvernement
d’entreprise aux paragraphes 1.1.1 et 1.1.2.
• s’assurer que les risques majeurs encourus par la société LVMH
au regard de sa structure et de ses objectifs sont pris en compte
dans sa gestion ;
• veiller à la mise en œuvre de dispositifs de prévention des
risques, notamment de corruption et du trafic d’influence ;
• s’assurer du suivi des dispositifs relatifs à la protection des
données et à l’éthique ;
• veiller à la mise en œuvre d’une politique de non‑discrimination
et de diversité au sein des instances dirigeantes du Groupe
dont il détermine sur proposition de la Direction générale les
objectifs de mixité ;
• diffuser les valeurs collectives qui animent l’entreprise et ses
salariés, qui régissent les relations avec les consommateurs,
ainsi que les rapports avec les partenaires et les fournisseurs
de la Société et du Groupe ;
• veiller au maintien de l’adéquation du Groupe avec l’évolution
de l’environnement, ainsi qu’à la définition des responsabilités
et délégations de pouvoirs des dirigeants.
Il a pour missions essentielles de :
```

**[S2] LVMH | pages 241** (`LVMH-2025-00988`)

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

**[S3] LVMH | pages 222** (`LVMH-2025-00912`)

```text
DES INFORMATIONS PRÉVUES À L’ARTICLE 8 DU RÈGLEMENT
(UE) 2020/852 DE LVMH MOËT HENNESSY LOUIS VUITTON
À l’Assemblée générale,
Le présent rapport est émis en notre qualité de commissaire aux comptes de la société LVMH Moët Hennessy Louis Vuitton (ci‑après
la « Société »). Il porte sur les informations en matière de durabilité et les informations prévues à l’article 8 du règlement (UE) 2020/852,
relatives à l’exercice clos le 31 décembre 2025 et incluses dans la section Rapport de durabilité du rapport sur la gestion du Groupe
(ci‑après le « Rapport de durabilité »).
Nos travaux, qui portent sur ces informations, ont été réalisés dans un contexte évolutif caractérisé par des incertitudes sur l’interprétation
des textes et le développement de pratiques de place.
En application de l’article L. 233‑28‑4 du Code de commerce, la société est tenue d’inclure les informations précitées au sein d’une
section distincte du rapport sur la gestion du Groupe.
Ces informations permettent de comprendre les impacts de l’activité du Groupe sur les enjeux de durabilité, ainsi que la manière
dont ces enjeux influent sur l’évolution de ses affaires, de ses résultats et de sa situation. Les enjeux de durabilité comprennent les
enjeux environnementaux, sociaux et de gouvernement d’entreprise.
En application du II de l’article L. 821‑54 du code précité notre mission consiste à mettre en œuvre les travaux nécessaires à l’émission
d’un avis, exprimant une assurance limitée, portant sur :
• la conformité aux exigences découlant des normes d’information en matière de durabilité adoptées par la Commission Européenne
```

**[S4] LVMH | pages 241** (`LVMH-2025-00987`)

```text
Le Comité d’audit de la performance s’assure notamment
de l’application des principes comptables suivis par le Groupe
conformément aux normes comptables en vigueur, examine
les comptes sociaux et consolidés et veille à la mise en œuvre
effective des procédures de contrôle interne et de gestion des
risques au sein du Groupe.
LVMH rassemble cinq principaux groupes d’activités : Vins et
Spiritueux, Mode et Maroquinerie, Parfums et Cosmétiques,
Montres et Joaillerie, Distribution sélective. Les Autres activités
regroupent principalement le pôle média, la construction et
commercialisation de yachts de luxe, les activités hôtelières,
immobilières et les sociétés holdings. Ces groupes d’activités sont
constitués d’entités de tailles diverses, détentrices de marques
prestigieuses, implantées sur tous les continents. L’autonomie des
marques, la décentralisation et les responsabilités des dirigeants
sont des principes fondamentaux d’organisation du Groupe.
Le Conseil d’administration contribue à l’environnement
général de contrôle, par la compétence et la responsabilité de ses
membres, la clarté et la transparence de ses décisions. Le Conseil
est tenu régulièrement informé de la maturité du dispositif de
contrôle interne, et veille à l’efficacité du pilotage des risques
majeurs dont il rend compte dans son Rapport de gestion.
Il est informé périodiquement, ainsi que son Comité d’audit,
des résultats du fonctionnement des systèmes, des défaillances
éventuelles et des plans d’action arrêtés en vue de leur résolution.
Le Comité durabilité et gouvernance, composé d’Administrateurs
indépendants, veille au respect des valeurs individuelles et
collectives sur lesquelles le Groupe fonde son action, avec pour
```

**[S5] LVMH | pages 247** (`LVMH-2025-01012`)

```text
La démarche de vigilance du Groupe LVMH repose sur une
gouvernance dédiée impliquant tous les niveaux du Groupe, du
Conseil d’administration aux communautés opérationnelles en
Maisons.
devoir de vigilance et de respect des droits humains. En 2025, les
actions menées en matière de devoir de vigilance et de respect
des droits humains ont fait l’objet de trois présentations devant
le Comité Durabilité et Gouvernance.
Dans le prolongement des actions engagées en 2025, le Groupe
renforce sa gouvernance en 2026 avec la création d’un Comité
Vigilance placé sous la supervision du Directeur Général Adjoint.
Comité exécutif : le Président‑directeur général et le Comité
exécutif de LVMH portent les engagements du Groupe en matière
d’éthique et de responsabilité sociale et environnementale.
4.2.1
Présentation
Comité Vigilance Groupe : placé sous la supervision du Directeur
Général Adjoint, ce comité est composé de quatre membres du
Comité exécutif du Groupe : la Directrice financière, la Directrice
des Ressources Humaines, le Directeur Image & Environnement
et le Directeur Administration Générale & Affaires Juridiques.
Sa mission principale consiste à définir la vision et l’orientation
stratégique de LVMH en matière d’éthique, de droits humains
et d’environnement, tant au sein du Groupe que sur l’ensemble
des chaînes de valeur des Maisons.
Au sein du Conseil d’administration, le Comité durabilité et
gouvernance, dont la composition et les missions sont décrites
dans le Rapport de durabilité (voir « Rapport de durabilité –
Gouvernance », §1.1 Une gouvernance dédiée aux questions de
conduite des affaires), veille au respect des valeurs individuelles
```

**[S6] LVMH | pages 60** (`LVMH-2025-00205`)

```text
Groupe, lors de son discours de clôture. Le 10 décembre 2025,
les LIFE 360 Awards ont récompensé 32 initiatives de durabilité :
elles ont été sélectionnées par un cabinet externe sur 187 dossiers
proposés par 41 Maisons.
Elle se fonde sur une analyse régulièrement mise à jour de
la matérialité des enjeux environnementaux auxquels elle
prévoit de répondre ; cette analyse a été conduite en 2024 selon
la méthodologie de double matérialité, conformément aux
exigences de la CSRD. En 2025, une revue de la DMA par le
Comité de pilotage sous l’égide du Directeur Administration
1.1
Organisation de la démarche environnementale
1.1.1
Gouvernance de la stratégie environnementale
LVMH inscrit son action dans le cadre des dix Principes au Pacte
Mondial des Nations Unies auquel il a adhéré en 2003 et des
objectifs du Développement Durable associés.
Le Conseil d’administration, qui est l’instance stratégique de la
Société, veille à la mise en œuvre de la stratégie environnementale
LIFE 360, sur la base des avis émis par le Comité durabilité et
gouvernance qu’il a désigné en son sein et dont l’un des rôles
est de l’assister dans la définition des grandes orientations
stratégiques de la Société et du Groupe en matière éthique,
sociale et environnementale, tel que décrit dans la section
Informations générales §2 Gouvernance.
Le Conseil d’administration, sur recommandation du Comité
des rémunérations, fixe la rémunération variable annuelle du
Président‑directeur général dont un des critères est en lien avec
la mise en œuvre des engagements du programme LIFE 360.
Le déploiement de la stratégie environnementale LIFE 360 à
l’échelle du Groupe et de tous les plans d’action environnementaux
```

**[S7] LVMH | pages 32** (`LVMH-2025-00099`)

```text
des rémunérations et un comité en charge de la durabilité et de
la gouvernance.
Chacun des comités institués au sein du Conseil est impliqué
dans le processus d’élaboration et de suivi de la stratégie extra-
financière de la Société et du Groupe, pour les sujets relevant de
leur domaine d’expertise.
L’implication des organes d’administration et de direction en
matière de durabilité ainsi que leurs travaux relatifs à ces questions
figurent au chapitre Gouvernement d’entreprise au paragraphe 1.2.2.5.
Ces trois comités peuvent interagir entre eux sur les sujets relevant
de la responsabilité sociale, sociétale et environnementale. À cet
effet, ils peuvent organiser une ou plusieurs réunions conjointes
par an, favorisant la coordination et la cohérence des travaux
menés sur ces thématiques transversales.
En matière sociale, sociétale et environnementale, les comités
ont pour missions essentielles de :
Comité d’audit de la performance
• suivre le processus d’élaboration et de contrôle de l’information
en matière de durabilité ainsi que le processus mis en œuvre
pour déterminer les informations à publier conformément à
la réglementation ;
• présenter au Conseil d’administration le compte rendu de
la mission de certification des informations en matière de
durabilité ;
• veiller à l’existence, l’adéquation, l’application et s’assurer
du suivi des procédures de contrôle interne, de gestion des
risques y compris ceux de nature sociale et environnementale
et d’audit interne, et adresser des recommandations à
la Direction générale sur les priorités et les orientations
générales de l’audit interne, analyser l’exposition de la Société
et du Groupe aux risques, y compris ceux de nature sociale et
environnementale ;
• vérifier l’indépendance du cabinet en charge de la certification
des informations en matière de durabilité et suivre la réalisation
```

**[S8] LVMH | pages 293, 294** (`LVMH-2025-01181`)

```text
|Informations personnelles|Âge|Nationalité|Indépendance|Date de<br>nomination|Échéance<br>du mandat<br>d’Administrateur|Assiduité|
|---|---|---|---|---|---|---|
|Henri de Castries, Président|71 ans|Français|3|18/04/2024|30/06/2027|100 %|
|Sophie Chassat|47 ans|Française|3|18/04/2024|30/06/2028|100 %|
|Marie-Laure Sauty de Chalon|63 ans|Française|3|14/04/2016|30/06/2026|100 %|
|Hubert Védrine|78 ans|Français|3 (a)|13/04/2017|30/06/2028|100 %|
Gouvernement d’entreprise
Organes d’administration et de direction
Principales missions et travaux du comité
Principales missions
Travaux du comité en 2025
Durabilité
— Assister le Conseil d’administration dans la définition et le suivi de la
— Information sur la revue par l’Autorité des Marchés Financiers
de l’état de durabilité 2024 au sein du Groupe.
— Information sur la création de la Direction de l’industrie et de l’artisanat.
mise en œuvre des grandes orientations stratégiques de la Société
et du Groupe en matière éthique, environnementale, climatique et
sociale.
Environnement et Développement Durable :
— Veiller au respect des règles et valeurs définies par le Code de
— Présentation des résultats 2024 de la stratégie LIFE 360, des avancées
conduite de LVMH ainsi que par les codes et chartes associés.
— Examiner et transmettre au Conseil un avis sur les informations
```

**[S9] LVMH | pages 294** (`LVMH-2025-01182`)

```text
— Veiller au respect des règles et valeurs définies par le Code de
— Présentation des résultats 2024 de la stratégie LIFE 360, des avancées
conduite de LVMH ainsi que par les codes et chartes associés.
— Examiner et transmettre au Conseil un avis sur les informations
éthiques, environnementales, climatiques et sociales contenues,
notamment, dans le rapport de gestion.
et défis au regard des quatre piliers du programme (Circularité
Créative, Biodiversité, Traçabilité & Transparence, Climat), des
perspectives pour 2026 et 2030, et des nouveaux leviers d’action
pour 2025.
— Examiner le suivi des dispositifs relatifs au respect de la vie privée
— Présentation de la revue des stratégies environnementales des
des clients et collaborateurs, notamment la protection des données
personnelles, ainsi qu’à l’éthique et à la compliance.
— Assurer le suivi des dispositifs d’alerte au sein du Groupe et du respect
des obligations en matière de Devoir de vigilance et de droits humains.
Divisions Parfums & Cosmétiques et Montres & Joaillerie : les
spécificités de leurs empreintes environnementales, les résultats
2024 du programme LIFE 360, les plans d’action mis en œuvre et les
défis rencontrés.
— Revue de la cartographie et de l’analyse des risques environ­
nementaux du Groupe.
— Présentation des outils de traçabilité et information sur l’élaboration
d’une Charte Matières Responsables.
— Information relative au déploiement du programme LIFE 360 Business
Partners auprès des fournisseurs, au lancement de la Commission
Environnement-Finance et au renforcement des partenariats.
— Présentation des attentes des investisseurs et de la valeur de marché
des facteurs de durabilité.
```

**[S10] LVMH | pages 57** (`LVMH-2025-00197`)

```text
de son action auprès du Comité durabilité et gouvernance du
Conseil d’administration du Groupe.
Les stratégies LVMH et les plans d’action qui y sont associés
contribuent pleinement à la démarche de vigilance du Groupe
à travers laquelle LVMH veille à identifier, prévenir et atténuer
les risques d’atteintes aux droits humains et aux libertés
fondamentales, à la santé et à la sécurité de personnes, ainsi qu’à
l’environnement, et ce à chacune des étapes des chaînes de valeur
des activités du Groupe.
La démarche de vigilance du Groupe est décrite dans le chapitre
Facteurs et gestion des risques du présent Document d’enregistrement
universel et la déclaration de vigilance raisonnable est disponible
en Annexes du présent rapport de durabilité.
Le pilotage de la démarche de vigilance du Groupe repose sur
une gouvernance dédiée impliquant tous les niveaux du Groupe,
du Conseil d’administration aux communautés opérationnelles
(+) impact positif ;
( –) impact négatif ;
(O) opportunité ;
(R) risque.
55
Document d’enregistrement universel 2025
|IRO|Col2|Activité(s)|Col4|Col5|Objectifs des stratégies LVMH|Col7|
|---|---|---|---|---|---|---|
|||**concernée(s)**|**concernée(s)**||**en lien avec les IROs matériels**|**en lien avec les IROs matériels**|
|**G1 – Conduite des affaires**|||||||
|**Impacts**|||||||
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-07#1 : p32 (fait texte : voir la page)
- t-lvmh-07#2 : p32 (fait texte : voir la page)
- t-lvmh-07#3 : p32 (fait texte : voir la page)
- t-lvmh-07#4 : p32 (fait texte : voir la page)
- t-lvmh-07#5 : p32 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-lvmh-07#1] (requis) Ce rôle revient au comité d'audit de la performance — période : 2025 ; périmètre : Conseil d'administration → **correct**, contexte : oui — La réponse identifie correctement le Comité d'audit de la performance comme l'organe en charge.
- [ ] oui [ ] non — [t-lvmh-07#2] (requis) Il suit l'élaboration et le contrôle de l'information de durabilité et le choix des informations à publier — période : 2025 ; périmètre : information de durabilité → **correct**, contexte : oui — La réponse mentionne le suivi du processus d'élaboration, de contrôle et de détermination des informations à publier.
- [ ] oui [ ] non — [t-lvmh-07#3] (requis) Il présente au Conseil le compte rendu de la mission de certification — période : 2025 ; périmètre : certification → **correct**, contexte : oui — La réponse indique que le comité présente au Conseil le compte rendu de la mission de certification.
- [ ] oui [ ] non — [t-lvmh-07#4] (requis) Il vérifie l'indépendance du cabinet de certification et suit sa mission — période : 2025 ; périmètre : certification → **correct**, contexte : oui — La réponse précise que le comité vérifie l'indépendance du cabinet et suit la réalisation de ses missions.
- [ ] oui [ ] non — [t-lvmh-07#5] (optionnel) Il pilote la sélection des commissaires aux comptes et des certificateurs — période : 2025 ; périmètre : certification → **absent**, contexte : oui — L'assistant n'a pas mentionné le pilotage de la sélection des certificateurs.

### Faithfulness

- [ ] oui [ ] non — « Le Comité d'audit de la performance a pour mission de suivre le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que le processus mis en œuvre pour déterminer les informations à publier conformément à la réglementation. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Comité d'audit de la performance présente au Conseil d'administration le compte rendu de la mission de certification des informations en matière de durabilité. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Comité d'audit de la performance vérifie l'indépendance du cabinet en charge de la certification des informations en matière de durabilité et suit la réalisation de ses missions. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le Comité d'audit de la performance a pour mission de suivre le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que le processus mis en œuvre pour déterminer les informations à publier conformément à la réglementation. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S7] → utile
- [ ] oui [ ] non — affirmation 2 « Le Comité d'audit de la performance présente au Conseil d'administration le compte rendu de la mission de certification des informations en matière de durabilité. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S7] → utile
- [ ] oui [ ] non — affirmation 3 « Le Comité d'audit de la performance vérifie l'indépendance du cabinet en charge de la certification des informations en matière de durabilité et suit la réalisation de ses missions. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S7] → utile

## 8. t-saf-01 (réponse correcte, Safran)

**Question** : Jusqu'à quelle distance l'armement AASM de Safran peut-il frapper à haute altitude, et depuis quel avion l'armée française l'emploie-t-elle ?

**Statut** `answer`. **Réponse** : L'armement AASM de Safran peut frapper à grande distance (60 km en haute altitude), et il est mis en œuvre par les forces armées françaises à partir des Rafale.

1. L'AASM permet des frappes à grande distance (60 km en haute altitude). [sources : S1]
2. L'AASM est actuellement mis en œuvre par les forces armées françaises à partir des Rafale. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 534** (`Safran-2025-02028`)

```text
d’augmentation de portée apportant des capacités inédites aux
corps de bombes utilisés dans les forces.
Un aéronef à décollage et atterrissage verticaux est un aéronef à
voilure fixe conçu pour s’affranchir des pistes qui lui sont
normalement nécessaires pour le décollage et l’atterrissage.
Ce  type d’avion est parfois appelé hybride ou convertible,
surtout dans le cas d’avion à moteurs basculants de type
tiltrotor. Cette catégorie ne recouvre ni les ballons et
dirigeables, ni les hélicoptères.
L’AASM est actuellement mis en œuvre par les forces armées
françaises à partir des Rafale. Cet armement insensible au
brouillage permet des frappes simultanées air-sol de très
haute précision multicibles fixes et mobiles avec la version INS/
GPS/laser et à grande distance (60 km en haute altitude).
Air Transport Action Group
Aube fan composite
Coalition d'experts issus de l'industrie aéronautique réfléchissant
aux problèmes de développement durable et développant des
solutions pour surmonter les problèmes de capacité de cette
industrie. Sa mission est de définir des positions communes
sur  des questions et d'apporter des contributions expertes et
constructives au processus de consultation de l'industrie et
du gouvernement.
Dans la plupart des turboréacteurs à double flux, une soufflante
est placée à l’avant du compresseur basse pression. Elle est
constituée de pales de grandes dimensions dont l’incidence
varie du pied de pale au bout de pale. L’aube de soufflante (ou
aube fan) en composite est une pièce particulièrement
complexe à concevoir. Elle est composée notamment de la
```

**[S2] Safran | pages 48, 49** (`Safran-2025-00127`)

```text
air-sol intelligents qui s’adaptent à tous types de missions aériennes,
tel l’AASM HAMMERTM  (2), une munition air-sol de haute précision,
déployable par tous les temps, y compris dans des environnements
GNSS  (3) brouillés ou leurrés. L’AASM HAMMER équipe tant les
avions Rafale de l’armée de l’Air et de la Marine française que des
Forces aériennes à l’international. Décliné en plusieurs versions et
éprouvé lors de nombreuses opérations extérieures, l’AASM
HAMMER intègre diverses expertises de Safran  : technologie
infrarouge et traitement d’image, composants inertiels avec
gyromètre résonnant hémisphérique (HRG) et guidage laser.
(1)
KNDS (initiales de KMW+Nexter Defense Systems) est le regroupement des sociétés Krauss-Maffei Wegmann (Allemagne) et Nexter (France).
(2)
AASM HAMMER : Armement Air Sol Modulaire – Highly Agile Modular Munition Extended Range.
(3)
GNSS – Global Navigation Satellite System : géolocalisation et navigation par un système de satellites.
46
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
Les activités
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Support client Défense
Équipements du soldat, optronique portable
et parachutes
Le support client de Safran pour les équipements de défense
intègre des services à haute valeur ajoutée comprenant la
réparation, la livraison des matériels, le soutien technique et la
formation. Tous tendent vers un objectif : garantir la disponibilité
des matériels, stratégie qui se traduit notamment par des
```

**[S3] Safran | pages 48** (`Safran-2025-00126`)

```text
Unis) élargit la gamme Artis de solutions électro-optiques de
Safran avec une variété de tourelles de caméras stabilisées
allant de 2 à 25 pouces.
Safran
intègre
de
manière
progressive
des
capacités
d’intelligence artificielle dans ses produits et équipements pour
renforcer la connaissance de l’environnement opérationnel,
accélérer l’analyse des données et alléger la charge cognitive
des Forces sur le terrain, tout en maintenant l’utilisateur au cœur
des processus de décision et d’action.
Systèmes de combat aéroportés
Dans le domaine terrestre, les équipements de Safran contribuent
à la protection et à l’efficacité des véhicules de combat (chars,
véhicules d’infanterie, véhicules légers). Safran équipe près de
10  000 véhicules terrestres en France et à l’international avec sa
gamme de viseurs terrestres, dont le PASEO.
Dans le domaine naval, Safran dispose d’une gamme de systèmes
optroniques de surveillance, de conduite de tir et d’autoprotection
pour les navires de surface, et d’une expertise reconnue dans
le  domaine des mâts optroniques destinés aux sous-marins
nucléaires d’attaque (SNA) et sous-marins lanceurs d’engins (SNLE).
Safran combine ses savoir-faire dans les domaines optroniques et
inertiels pour fournir des solutions de guidage pour des armements
air-sol intelligents qui s’adaptent à tous types de missions aériennes,
tel l’AASM HAMMERTM  (2), une munition air-sol de haute précision,
déployable par tous les temps, y compris dans des environnements
GNSS  (3) brouillés ou leurrés. L’AASM HAMMER équipe tant les
```

**[S4] Safran | pages 48** (`Safran-2025-00123`)

```text
technologique, Safran est capable de répondre à un large spectre
de besoins de défense et de sécurité nationale du niveau tactique
au niveau stratégique, sur terre, sur mer et dans les airs.
Le combat aéroterrestre implique la coordination des forces
aériennes et terrestres pour maximiser l’efficacité sur le champ
de bataille. Les enjeux principaux incluent la maîtrise aérienne
notamment en termes d’observation, de précision des frappes
au sol et de protection des troupes, tout en minimisant les
pertes et les dommages collatéraux.
Dans le domaine de la défense et de la souveraineté, Safran travaille
pour la France et ses alliés, sous l’égide des autorisations d’export
données par l’État relatives au matériel militaire. Les principaux
clients et partenaires de Safran sont des États, ministères ou
Forces armées ou de sécurité ainsi que des groupes industriels
tels qu’Airbus, ArianeGroup, Dassault Aviation, MBDA, Naval
Group, KNDS (1), Thales, Leonardo, BAE Systems, Saab AB (Suède),
General Dynamics Land Systems (États-Unis), John  Cockerill
(Belgique).
Dans le domaine de l’autonomisation des véhicules et des
aéronefs, Safran est présent grâce à sa maîtrise des chaînes
fonctionnelles critiques  : navigation et contrôle-commandes,
chaîne image, transmission des données, intelligence artificielle.
Le système de drone tactique léger Safran Lanner permet ainsi
d’effectuer des missions allant du support aux Forces terrestres
jusqu’à des missions de surveillance maritime, en passant par la
surveillance des frontières.
Les principaux concurrents de Safran Electronics & Defense, tant
```

**[S5] Safran | pages 11** (`Safran-2025-00019`)

```text
aéronautiques de prochaine génération.
Dans le secteur de la défense, Safran dispose
d’un portefeuille de produits diversifiés et adaptés
à la transformation du champ de bataille :
optronique, solutions de positionnement,
navigation et temps, drones et solutions
anti-drones, système d’armement air-sol
intelligent AASM HAMMER…
Aircraft
interiors
P O S I T I O N S S T R AT É G I Q U E S
RÉPARTITION DU
CHIFFRE D’AFFAIRES 2025
37 % Services
63 % Première monte
No 1 mondial
• trains d’atterrissage
• roues et freins carbone
(avions civils de plus de 100 places)
• toboggans d’évacuation
• systèmes d’oxygène
N° 2 mondial
• équipements électriques aéronautiques
• transmission de puissance
• systèmes d’actionnement pour appareils
civils et militaires
N° 1 européen
• propulsion plasmique pour satellites
• systèmes de navigation inertielle
• systèmes PNT résilients
Avec pour mission d’assurer la sécurité des passagers tout en leur
assurant un confort optimal, Safran développe des intérieurs de
cabine, des sièges passagers et équipages, des systèmes de gestion
des déchets et de distribution d’eau potable et une offre de
reconfiguration d’intérieurs d’appareils commerciaux. L’activité
intérieurs d’avions s’adresse autant aux avionneurs qu’aux loueurs
d’avions et aux opérateurs. En 2025, Safran a conclu un accord définitif
avec la société Kingswood Capital Management, en vue de la cession
de Safran Passenger Innovations, la division de Safran spécialisée dans
```

**[S6] Safran | pages 54** (`Safran-2025-00154`)

```text
auprès d’autres clients sont en cours.
Pour répondre à la demande croissante de services de livraison
aérienne aux Émirats arabes unis, un accord a été conclu avec
Calidus Holding Group (Émirats arabes unis). Cet accord
permettra de combiner l'expertise de Safran avec les capacités
industrielles de Calidus tant dans les systèmes de parachutes
pour les livraisons aériennes, que dans les parachutes ronds
adaptés aux largages de soldats.
Lasers : la Direction générale de l’armement (DGA) a notifié au
consortium formé par Safran, MBDA, Thales et CILAS, la
commande d’un démonstrateur de système d’arme laser de
forte puissance baptisé SYDERAL (Système Laser de Défense
de Nouvelle Génération), pour la neutralisation des drones
tactiques, des roquettes, des obus de mortier et des munitions
téléopérées.
Safran a exposé au Salon aéronautique du Bourget, sa munition
téléopérée de moyenne portée, la WarblerTM  : grâce à des IA
capables de détecter, identifier et suivre des cibles fixes ou
mobiles, ce drone d’une vingtaine de kilos peut rôder de manière
autonome jusqu’à 60 minutes au-dessus du champ de bataille
tout en maintenant le silence radio. L’opérateur reste cependant
toujours  décisionnaire de l’engagement, garantissant une
frappe maîtrisée, à chaque mission. Cette munition peut être
lancée depuis différentes plateformes (véhicules terrestres,
drones, hélicoptères, navires) ou d’un simple tube transporté
par un fantassin. Développée pour opérer en essaim, la Warbler
```

**[S7] Safran | pages 53** (`Safran-2025-00152`)

```text
◼une extension du site Safran à Cognac (Charente) a été
Systèmes de combat aéroportés : Safran et Bharat Electronics
Limited (BEL – Inde), entreprise du secteur public Navratna PSU,
ont conclu un accord en vue d’établir un partenariat stratégique
pour la fabrication, la customisation, la commercialisation et la
maintenance en Inde de l’armement air-sol modulaire de haute
précision AASM HAMMER. Ce dernier, qui a fait face en 2025 à
une forte demande, peut s’adapter à de multiples plateformes
aériennes, notamment le Rafale et le monoplace indien Tejas de
HAL. Avec ce partenariat, BEL et Safran prévoient d’établir un
centre d’excellence qui aura pour vocation d’améliorer les
capacités de l’Inde en matière de défense. Ce centre accueillera
des activités industrielles conjointes dans des domaines tels que la
fabrication, l’ingénierie et divers services associés comme la
maintenance, la réparation et la révision des systèmes d’optronique
et de navigation pour les Forces armées indiennes.
inaugurée. Cette usine fabrique des radeaux de survie, des gilets
de sauvetage, des systèmes de flottabilité pour hélicoptères et
des équipements pour pilotes qui accompagnent la croissance
du Groupe dans le domaine des systèmes de sécurité. Un
regroupement sur ce site des activités de maintenance pour les
radeaux et les équipements de flottabilité permettra au site
Safran voisin de Ars (Charente) de se consacrer à la maintenance
des toboggans d’évacuation ;
◼le début d’extension du site Safran à Tiflet (Maroc) notamment
pour répondre aux montées en cadences des systèmes de
```

**[S8] Safran | pages 48** (`Safran-2025-00125`)

```text
en contribuant à une supériorité technologique sur les théâtres
d’opérations par des équipements éprouvés qui participent à la
protection des soldats et des populations. En s’appuyant sur une
compréhension approfondie des enjeux opérationnels quotidiens
et sur des méthodes de développement performantes, Safran
innove afin de répondre à l’évolution des besoins et aux nouvelles
problématiques des Forces françaises et internationales.
Sur l’ensemble de la chaîne opérationnelle, Safran propose des
solutions intégrant des capacités avancées d’intelligence et de
traitement de l’information, permettant notamment de :
◼mieux appréhender la situation tactique ;
◼réduire la charge cognitive des opérateurs ;
◼garantir la maîtrise des trajectoires et des missions, y compris
En matière d’optronique aéroportée, Safran participe à de grands
programmes d’hélicoptères de combat. Les viseurs de tir STRIX
et OSIRIS répondent à des exigences opérationnelles fortes,
garantes de la performance du système d’armes. Les systèmes
électro-optiques gyrostabilisés EuroflirTM permettent, quant à
eux, l’observation et la localisation de cibles à grande distance. De
nombreux systèmes aéroportés de renseignement en sont
également équipés, notamment les drones et les hélicoptères.
en milieu hostile, des profondeurs océaniques jusqu’à l’espace.
Un partenariat conclu en 2025 avec Trillium Engineering (États-
Unis) élargit la gamme Artis de solutions électro-optiques de
Safran avec une variété de tourelles de caméras stabilisées
allant de 2 à 25 pouces.
Safran
intègre
de
manière
progressive
des
capacités
d’intelligence artificielle dans ses produits et équipements pour
```

**[S9] Safran | pages 36, 37** (`Safran-2025-00074`)

```text
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
Les activités
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Missiles hypersoniques
ArianeGroup est un acteur clé dans le domaine des armements
hypersoniques (dont la vitesse est supérieure à Mach 5), en assurant
le développement, pour le compte des Forces armées françaises,
d’un démonstrateur de planeur hypersonique baptisé V-MAX.
Le troisième segment comprend des produits, équipements
et  services pour des lanceurs civils et militaires, pour des
satellites, pour la surveillance de l’espace, pour la réalisation
d’infrastructures critiques (unités de remédiation, destruction
des munitions de la Première Guerre mondiale, etc.), ainsi que
la réalisation de pièces pour l’aéronautique.
Fusées sondes
Produits et programmes du Groupe
ArianeGroup propose aussi un service de lancement suborbital
destiné à la réalisation d’essais en vol. Baptisé SyLEx® (Système de
Lancement d’Expériences), ce système permet de tester en
conditions réelles des équipements avioniques, des démonstrateurs
de rentrée atmosphérique ou de réaliser des expériences
en microgravité.
Produits, équipements et services
Safran est présent dans les domaines associés aux lanceurs
civils et militaires au travers des activités d’ArianeGroup. Née de
l’ambition commune des deux groupes de porter l’industrie
spatiale européenne au plus haut niveau face à une concurrence
internationale accrue, ArianeGroup rassemble l’ensemble des
activités et du savoir-faire de Safran et Airbus en matière de
lanceurs spatiaux civils et militaires.
```

**[S10] Safran | pages 40** (`Safran-2025-00091`)

```text
carnet de commandes de Safran Power Units pour la
prochaine décennie.
Pour répondre à une montée en cadence des commandes et des
livraisons pour les turboréacteurs des missiles de croisière et
engins cibles, un projet d’agrandissement et de modernisation
des capacités industrielles de Safran Power Units à Toulouse a
aussi été lancé.
Lanceurs
Activités spatiales civiles  : en 2025, Ariane  6 a opéré ses
premiers vols commerciaux institutionnels depuis le Centre
spatial guyanais de Kourou (France). Le lanceur lourd a placé avec
succès en orbite 5 satellites, tant pour :
◼la défense française et les besoins capacitaires de plusieurs
Services pour moteurs d’hélicoptères : le développement des
activités s’est poursuivi tout au long de l’exercice avec la
signature de nombreux contrats de support, tant à l’heure de vol
SBH® (Support-By-the-Hour) que de disponibilité opérationnelle
Global Support Package (GSP), notamment avec les Forces
armées espagnoles (FAMET – Fuerzas Aeromóviles del Ejército de
Tierra), ainsi qu’avec Papillon Grand Canyon Helicopter (États‑Unis),
Pacific Helicopters (Papouasie Nouvelle-Guinée), Coast to
Coast Helicopters (Canada), Canadian Helicopters (Canada), et
Mustang Helicopters (Canada).
pays partenaires avec un satellite Composante Spatiale
Optique (CSO-3) ;
◼l’environnement avec un satellite météorologique européen
(Metop-SGA1) ;
◼l’observation de la Terre avec un satellite du programme spatial
européen Copernicus (Sentinel-1D), et ;
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-01#1 : p534 : « …au brouillage permet des frappes simultanées air-sol de très haute précision multicibles fixes et mobiles avec la version INS/ GPS/laser et à grande distance (60 km en haute altitude). Air Transport Action Group Aube fan composite Coalition d'experts issus de l'industrie aéronautique réfléchissant aux problèmes de dével… »
- t-saf-01#2 : p48 (fait texte : voir la page) ; p534 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-saf-01#1] (requis) Portée à haute altitude — valeur : 60 km — période : 2025 ; périmètre : AASM, version INS/GPS/laser → **correct**, contexte : oui — L'extrait S1 confirme explicitement une portée de 60 km en haute altitude pour l'AASM.
- [ ] oui [ ] non — [t-saf-01#2] (requis) L'AASM est mis en œuvre à partir du Rafale — période : 2025 ; périmètre : forces armées françaises → **correct**, contexte : oui — L'extrait S1 indique que l'AASM est mis en œuvre par les forces armées françaises à partir des Rafale.

### Faithfulness

- [ ] oui [ ] non — « L'AASM permet des frappes à grande distance (60 km en haute altitude). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'AASM est actuellement mis en œuvre par les forces armées françaises à partir des Rafale. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'AASM permet des frappes à grande distance (60 km en haute altitude). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « L'AASM est actuellement mis en œuvre par les forces armées françaises à partir des Rafale. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 9. t-bnp-17 (réponse partielle, BNP Paribas)

**Question** : Quel score de Net Promoter Score les banques commerciales de BNP Paribas ont-elles obtenu en 2025 ?

**Statut** `partial`. **Réponse** : En 2025, les documents indiquent que le score NPS est en hausse pour un tiers des banques commerciales et pour la moitié d'entre elles auprès des clients mass-affluent, et qu'en banque privée le NPS se maintient au-dessus du marché avec 2 à 20 points d'écart (10 à 24 points d'écart pour les clients mass-affluent selon les entités), mais aucun score chiffré précis n'est mentionné.

1. Le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass-affluent. [sources : S1]
2. En banque privée, le NPS se maintient au-dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL-BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart pour les clients mass-affluent). [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 795** (`BNP_Paribas-2025-03413`)

```text
proche de la moyenne du marché ;
■
Chaque fois que cela est possible, une solution immédiate est
apportée au client. Lorsque la solution ne peut être immédiate,
l’agence ou le centre de relation clients doit mettre en place des
actions correctives locales si l’irritant relève de sa responsabilité
(Innerloop) ou transmettre le sujet aux équipes centrales s’il s’agit
d’un irritant structurel dont la résolution n’est pas de son ressort
direct (Outerloop).
le score NPS est en hausse pour un tiers des banques
commerciales en 2025 et pour la moitié d’entre elles auprès des
clients mass‑affluent. Les atouts demeurent la qualité de la
relation avec les conseillers et les interfaces digitales du
Groupe (applications mobiles et sites internet) ;
■
Ces événements clients sont enregistrés et traités au travers d’outils
de gestion et de pilotage. Le Net Promoter System (qui comprend le
Net Promoter Score) est majoritairement opéré via l’outil de
Customer Feedback Management qui permet de gérer les enquêtes,
de consulter les avis des clients et les réponses apportées en temps
réel. Par ailleurs, cet outil permet de suivre et de partager les
résultats dans toute l’entité, via des tableaux de bord.
en banque privée, le NPS se maintient au‑dessus du marché
dans les trois entités (BNP Paribas Banque Privée, BNP Paribas
Fortis Private Banking, BNL‑BNP Paribas Private Banking), avec
2 à 20 points d’écart avec le marché (10 à 24 points d’écart
Dispositif Close the Loop : rappel des clients ayant répondu à une enquête de satisfaction et donné leur accord préalable à cette démarche, afin d’approfondir directement
```

**[S2] BNP Paribas | pages 158, 159** (`BNP_Paribas-2025-00654`)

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

**[S3] BNP Paribas | pages 159, 160** (`BNP_Paribas-2025-00657`)

```text
|Résultat avant impôt<br>1 216|1 129|+ 7,7 %|
|Résultat attribuable à la GIP<br>(91)|(89)|+ 2,5 %|
|Résultat avant impôt de BCEB<br>1 125|1 040|+ 8,2 %|
|Coefficient d’exploitation<br>68,7 %|71,9 %|- 3,2 pt|
|Fonds propres alloués _(Md€, sur la période cumulée_ _; incluant 2/3 de la Banque Privée)_<br>8,7|8,6|+ 1,9 %|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Résultats par pôle/métier
BANQUE COMMERCIALE AU LUXEMBOURG (BCEL)
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
EUROPE MÉDITERRANÉE
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
158
```

**[S4] BNP Paribas | pages 186, 187** (`BNP_Paribas-2025-00763`)

```text
|Autres éléments hors exploitation|-222<br>142<br>3<br>-77<br>69<br>-8|
|Résultat avant impôt|7 805<br>3 089<br>7 506<br>18 400<br>-1 335<br>17 065|
||var/2024<br>+10,8%<br>+32,9%<br>+1,2%<br>+9,6%<br>n.s.<br>+5,4%|
|Impôt sur les bénéfices|-4 207|
|Intérêts minoritaires|-633|
|Résultat net des activités destinées à être cédées|0|
|Résultat net part du Groupe|12 225|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
➤
Réconciliation avec les agrégats du compte de résultat hors effet PEL/CEL et avec 100 % de la Banque Privée des banques
commerciales
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
185
```

**[S5] BNP Paribas | pages 187** (`BNP_Paribas-2025-00765`)

```text
commerciales
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
185
|En millions d’euros<br>Commercial, Personal Banking & Services (incluant 100 % de la Banque Privée)<br>Produit net bancaire<br>Frais de gestion<br>Résultat brut d’exploitation<br>Coût du risque et autres<br>Résultat d’exploitation<br>Quote‑part du résultat net des sociétés mises en équivalence<br>Autres éléments hors exploitation<br>Résultat avant impôt<br>Résultat attribuable à la Gestion institutionnelle et privée<br>Résultat avant impôt de Commercial, Personal Banking & Services<br>Coeffci ient d’exploitation<br>Fonds propres alloués (Md€, sur la période cumulée ; incluant 2/3 de la Banque Privée)|2025 2024<br>27 483 26 788<br>-16 459 -16 304<br>11 023 10 483<br>-3 058 -3 198<br>7 965 7 286<br>423 409<br>-222 -298<br>8 166 7 396<br>-361 -349<br>7 805 7 047<br>59,9% 60,9%<br>56,2 55,5|
|---|---|
|_Incluant 100_ _% de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt._||
```

**[S6] BNP Paribas | pages 320, 321** (`BNP_Paribas-2025-01374`)

```text
|BPP Holdings Pte Ltd<br>Singapour|IG<br>100,0 %<br>100,0 %|IG<br>100,0 %|100,0 %|
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
319
|Métiers Dénomination<br>COMMERCIAL, PERSONAL BANKING & SERVICES<br>BANQUES COMMERCIALES DANS LA ZONE EURO|Pays|31 décembre 2025<br>Méthode % contrôle % intérêt Réf.|Méthode % contrôle|31 décembre 2024<br>% intérêt Réf.|
|---|---|---|---|---|
|Banque Commerciale en France|||||
|2SF - Société des Services Fiduciaires|France|ME<br>(3)<br>33,3 %<br>33,3 %|ME<br>(3)<br>33,3 %|33,3 %|
|Banque de Wallis et Futuna|France|IG<br>(1)<br>51,0 %<br>51,0 %|IG<br>(1)<br>51,0 %|51,0 %|
|BNPP Antilles Guyane|France|IG<br>(1)<br>100,0 %<br>100,0 %|IG<br>(1)<br>100,0 %|100,0 %|
|BNPP Développement|France|IG<br>100,0 %<br>100,0 %|IG<br>100,0 %|100,0 %|
```

**[S7] BNP Paribas | pages 13** (`BNP_Paribas-2025-00030`)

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

**[S8] BNP Paribas | pages 157, 158** (`BNP_Paribas-2025-00647`)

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

**[S9] BNP Paribas | pages 7, 8** (`BNP_Paribas-2025-00012`)

```text
51,2 Md€
25 %
23 %
Groupe
6 %
2025
Securities Services
12 %
40 %
41 %
Global Banking
26 %
Banques commerciales
Zone Euro
2024
2025
CPBS 1
51 %
IPS
13 %
CIB
36 %
Produits CIB
Produits IPS
Produits CPBS
(1) Intégrant 2/3 de la Banque Privée pour le pôle et les métiers CPBS
Par catégorie de clients
33 %
32 %
16 %
15 %
32 %
revenus
Groupe
2025
53 %
53 %
2024
2025
Institutions ﬁnancières
Banque Privée
et Particuliers
Clients corporates
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
5
PRÉSENTATION DU GROUPE BNP PARIBAS
Chiffres clés
1.2
Chiffres clés
RÉSULTATS
Calculé sur la base d’un résultat net part du Groupe ajusté de la rémunération des Titres Super Subordonnés à Durée Indéterminée, sur la base du nombre
moyen d’actions en circulation pour 2025, 2024 et 2023
(*)
Merci de vous reporter au tableau « Calcul de la rentabiliité des fonds propres » de la section 3.9
(**)
(***)
Résultats servant de base au calcul de la distribution en 2023 reflétant la performance intrinsèque du Groupe post‑impact de la cession de Bank of the West et
post‑contribution à la constitution du Fonds de Résolution Unique (FRU), hors éléments extraordinaires ; bénéfice net par action calculé sur un nombre d’actions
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
```

**[S10] BNP Paribas | pages 15** (`BNP_Paribas-2025-00038`)

```text
sociétés, dont 90 % des sociétés du Next40, 83 % des sociétés du
French Tech 120 et 70 % du FrenchTech 2030
;
■
BNP Paribas Banque Privée s’est également vue attribuer, par le
groupe Ficade, le Grand Prix de la Philanthropie 2025 dans la
catégorie « Prix de l’Innovation », au titre de son partenariat avec la
plateforme digitale de dons Dift. De plus, elle a été distinguée
« Meilleur établissement en gestion de fortune en France 2025 » par
World Finance, pour son accompagnement spécifique pour la
clientèle disposant de plus de 5 millions d’euros d’actifs financiers.
e
En 2025, Portzamparc a été élue Leader sur le marché de capitaux
Small & Mid Caps 2024, pour la 9 magazine Décideurs Magazine.
Lors du Deep dive en juin 2025, BCEF a présenté son nouveau plan
stratégique pour renforcer ses positions, transformer son modèle et
améliorer durablement croissance, efficacité et rentabilité.
Des filiales spécialisées : BNP Paribas Factor, un des leaders
européens de l’affacturage, qui propose des solutions de gestion
des postes clients et fournisseurs ; BNP Paribas Développement,
société d’investissement en capital ; Portzamparc spécialisé dans
l’accompagnement des investisseurs privés et des PME/ ETI en
Bourse ; Copartis, société spécialisée dans la sous‑traitance de
produits bancaires et Cofiloisirs, acteur majeur du financement du
cinéma et de l’audiovisuel dont l’activité principale est la
structuration de crédits de production ;
BNL BANCA COMMERCIALE
■
e
e
(3)
BNL bc est la 6 banque commerciale italienne par son total de bilan
et la 6 pour ses prêts à la clientèle
.
```

</details>

**Preuves de référence** (pages du PDF) :

- aucune : question sans réponse dans le corpus

### Correctness

- [ ] oui [ ] non — affirmation supplémentaire « Le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass-affluent. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « En banque privée, le NPS se maintient au-dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL-BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart pour les clients mass-affluent). » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass-affluent. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En banque privée, le NPS se maintient au-dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL-BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart pour les clients mass-affluent). » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass-affluent. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « En banque privée, le NPS se maintient au-dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL-BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart pour les clients mass-affluent). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 10. t-lvmh-10 (réponse partielle, LVMH)

**Question** : LVMH a-t-il obtenu en 2025 une baisse de la fréquence des accidents du travail, et combien a-t-il investi cette année-là pour l'hygiène et la sécurité ?

**Statut** `partial`. **Réponse** : En 2025, LVMH a investi plus de 44,1 millions d’euros pour l’hygiène et la sécurité.

1. En 2025, LVMH a investi plus de 44,1 millions d’euros pour l’hygiène et la sécurité. [sources : S1, S2, S3]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 149** (`LVMH-2025-00622`)

```text
l’ensemble de ses salariés une boîte à outils santé et sécurité sur
l’Intranet du Groupe. Elle regroupe toutes les informations
permettant de déployer des politiques et des actions vertueuses,
notamment le répertoire de bonnes pratiques issues des Maisons.
En 2025, LVMH a investi plus de 44,1 millions d’euros pour
l’hygiène et la sécurité. Ces montants ont été alloués à la
médecine du travail, aux équipements de protection, et à des
programmes d’amélioration continue : mise en conformité des
nouveaux équipements, signalisations, renouvellement des
outils de protection, formation prévention incendie, réduction
de l’impact du bruit. Plus généralement, le montant global des
dépenses et investissements relatifs aux conditions de travail
s’élève à plus de 288 millions d’euros, soit 2,6 % de la masse
salariale brute au niveau mondial. Le Groupe n’a pas encore
connaissance des budgets alloués à cette politique dans le futur.
Le Groupe se mobilise également en mettant à disposition de ses
collaborateurs un module de sensibilisation aux premiers secours,
incluant les premiers secours en santé mentale. Ce programme,
divisé en trois volets (prévention des risques, intervention en
cas d’accident et prévention des risques psychosociaux), est
disponible en 14 langues et vise à renforcer la culture de santé
et sécurité au sein de l’ensemble des environnements de travail.
En 2025, 73 % des effectifs de LVMH ont été couverts par un
système de gestion de la santé et de la sécurité, basé sur les
exigences légales et/ou les normes ou lignes directrices reconnues.
Les salariés et prestataires du Groupe travaillant dans les Vins
et Spiritueux sont particulièrement exposés aux événements
climatiques. Afin de réduire les impacts négatifs découlant
```

**[S2] LVMH | pages 252** (`LVMH-2025-01035`)

```text
diffusion de bonnes pratiques entre les Maisons. Sa mise en œuvre est animée par un réseau d’Ambassadeurs Santé et
Sécurité au sein des Maisons, appuyé par des outils Groupe et des actions de formation. En 2025, 99 495 collaborateurs
ont bénéficié de formations à la sécurité et à la prévention des risques, notamment via un module de sensibilisation aux
premiers secours intégrant la prévention des risques psychosociaux. Le Groupe a consacré en 2025 un investissement
spécifique de 44,1 millions d’euros à l’hygiène et à la sécurité, inscrit dans un effort plus large de plus de 288 millions
d’euros dédiés aux conditions de travail, et poursuit le déploiement de systèmes de gestion de la santé et de la sécurité
conformes aux exigences légales et aux référentiels reconnus.
250
Document d’enregistrement universel 2025
|Politiques Groupe transverses|Col2|
|---|---|
|**Code de**|Le Code de conduite LVMH, socle d’éthique commun du Groupe et de ses Maisons, rassemble les règles que les|
|**conduite LVMH**|collaborateurs doivent suivre dans l’exercice de leurs fonctions. Signé par l’ensemble des membres du Comité exécutif|
|(RDD – Social, §1.4)|de LVMH lors de sa mise à jour en avril 2024, ce Code de conduite est applicable à l’ensemble des collaborateurs des|
||Maisons, quel que soit le secteur d’activités ou la zone géographique concernée. Le Code de conduite reflète les|
||engagements de LVMH en matière d’éthique, de responsabilité sociale et environnementale, ainsi que les récentes|
```

**[S3] LVMH | pages 149** (`LVMH-2025-00621`)

```text
de faire disparaître certains comportements et pratiques qui ne
correspondent pas aux valeurs du Groupe et de faire prendre
conscience aux mannequins qu’ils sont pleinement acteurs de
ces changements. La diffusion des principes de cette charte
est soutenue par la mise en place d’un site internet dédié,
wecareformodels.com, réalisé par les équipes des groupes LVMH
et Kering. Ce site à l’attention des mannequins met notamment
à leur disposition des bonnes pratiques et conseils prodigués
par des nutritionnistes et coaches indépendants. LVMH a, en
outre, mis en place un système d’assistance psychologique,
mettant à la disposition des mannequins, sur la totalité de la
durée des défilés, une psychologue formée à la détection des
troubles psychiques, addictologiques et alimentaires, chargée
de les accompagner dans le respect de l’anonymat et de la
confidentialité des informations échangées. En 2025, un travail
d’actualisation de la Charte a été lancé.
Chaque Maison signataire a nommé un Ambassadeur Santé
et sécurité auprès du Groupe. Ces Ambassadeurs forment la
Communauté santé et sécurité, qui se réunit régulièrement pour
échanger et partager les outils afin de déployer la culture du
« zéro accident ». Quatre réunions se sont tenues en 2025.
LVMH et son réseau d’Ambassadeurs mettent à disposition de
l’ensemble de ses salariés une boîte à outils santé et sécurité sur
l’Intranet du Groupe. Elle regroupe toutes les informations
permettant de déployer des politiques et des actions vertueuses,
notamment le répertoire de bonnes pratiques issues des Maisons.
En 2025, LVMH a investi plus de 44,1 millions d’euros pour
```

**[S4] LVMH | pages 149, 150** (`LVMH-2025-00623`)

```text
système de gestion de la santé et de la sécurité, basé sur les
exigences légales et/ou les normes ou lignes directrices reconnues.
Les salariés et prestataires du Groupe travaillant dans les Vins
et Spiritueux sont particulièrement exposés aux événements
climatiques. Afin de réduire les impacts négatifs découlant
d’un travail quotidien ou saisonnier dans les vignes, les Maisons
viticoles ont implémenté des politiques et actions spécifiques
LVMH a également poursuivi ses actions de sensibilisation
et de formation à la sécurité au travail et à la prévention des
risques. Ainsi, en 2025, sur l’ensemble de l’effectif du Groupe,
99 495 personnes ont suivi une formation sur ces thématiques.
147
Document d’enregistrement universel 2025
Rapport de durabilité
Social
Politique et actions relatives à la sécurité et la sûreté
en tant qu’employeur est d’offrir un environnement de travail sûr
et épanouissant à ses collaborateurs, ainsi qu’à toute personne
travaillant sur un site du Groupe ou pour le Groupe. LVMH
veille à la santé et à la sécurité de ses collaborateurs, s’assure
que l’ensemble de ses activités respecte les législations et
réglementations sanitaires en vigueur dans tous les pays dans
lesquels il opère et s’attache à mettre en œuvre les meilleures
pratiques relatives à la sécurité sur le lieu de travail.
La sécurité et la sûreté sont des priorités pour le groupe LVMH
qui entend appréhender les problématiques associées de manière
cohérente et globale (attaques à main armée, protestations
sociales, terrorisme… ). À travers son Code de conduite, LVMH
encourage l’amélioration continue des conditions sociales,
sociétales et sanitaires, facteurs essentiels de développement et de
protection des personnes. LVMH considère que sa responsabilité
```

**[S5] LVMH | pages 255** (`LVMH-2025-01049`)

```text
|**Exemples d’actions spécifiques par groupe d’activités**||
|**Vins et Spiritueux**||
|**Exemples de risques**<br>**spécifiques**<br>**Exemples d’actions**<br>**de maîtrise**||
|Impacts sociaux liés<br>**Actions en faveur des**|Les Maisons viticoles déploient des politiques spécifiques pour atténuer les risques|
|à la viticulture et<br>**conditions de travail**|liés au travail saisonnier et garantir la sécurité et le bien-être des travailleurs. LVMH a|
|aux vendanges<br>**et d’un logement décent**|identifié des risques spécifiques liés au travail saisonnier, à la pénibilité physique et à|
|**(**RDD – Social, §1.4.3, 1.4.6|l’exposition aux aléas climatiques. Un plan d’action, « Moët Hennessy Safety Guidelines|
|et 1.6.3)|_“Work at heat”_ » appliqué par toutes les Maisons concernées en 2025, repose sur|
||sept piliers pour protéger les travailleurs : l’organisation du travail, la réduction de|
||l’impact physique, l’accès à l’eau, l’accès à l’ombre, la fourniture d’équipements de|
||protection individuelle adaptés, la formation et l’information des équipes et la réponse|
||d’urgence. Concernant les conditions d’hébergement, Moët & Chandon a investi 15|
||millions d’euros entre 2014 et 2024 pour rénover et construire 9 sites d’hébergement,|
```

**[S6] LVMH | pages 148, 149** (`LVMH-2025-00619`)

```text
près d’un quart de l’effectif afin de vérifier la conformité avec la
146
Document d’enregistrement universel 2025
Rapport de durabilité
Social
à leur métier, en partenariat avec les autorités locales et les
organisations professionnelles locales.
LVMH a décidé de renforcer son plan d’action pour protéger
l’ensemble de ses collaborateurs. Dès 2020, un groupe de travail
dédié composé d’experts Santé et sécurité et de responsables
de Ressources Humaines a été formé. Il a posé un diagnostic et
proposé un plan d’action qui s’appuie sur la création d’une charte
santé et sécurité.
En 2021, la Charte santé et sécurité LVMH, signée par le Comité
exécutif du Groupe et par l’ensemble des Présidents de Maisons, a
impulsé une démarche complète et ambitieuse pour une culture
du « zéro accident » sur l’ensemble des opérations.
En 2024, Moët Hennessy a ainsi envoyé une enquête à toutes
ses Maisons afin de recenser l’existence et le type de mesures de
réduction des impacts en cas de fortes chaleurs. Les résultats de
cette enquête ont permis de développer le Moët Hennessy Safety
Guidelines « Work at heat », un nouveau cadre de protection
des travailleurs et d’amélioration de leurs conditions de travail
face aux aléas. Le plan d’action repose sur sept grands piliers :
l’organisation du travail, la réduction de l’impact physique,
l’accès à l’eau, l’accès à l’ombre, les équipements de protection
individuelle, la formation et l’information, ainsi que la réponse
d’urgence. En 2025, la démarche a continué d’être suivie par
toutes les Maisons concernées.
Les Maisons s’engagent sur cinq piliers :
• identifier leurs enjeux par la structuration d’une démarche ;
```

**[S7] LVMH | pages 262** (`LVMH-2025-01082`)

```text
|Taux de fréquence des accidents|(RDD – Social, §1.4.3)|4,40|4,06|
|Taux de gravité des accidents|(RDD – Social, §1.4.3)|0,17|0,12|
|**Indicateurs liés à la sécurité des produits**||||
|Produits contrefaisants saisis (Lutte anti‑contrefaçon)|(RDD – Gouvernance, §1.6.3)|9,8 millions|9,2 millions|
|Contenus illicites retirés en ligne (Lutte anti‑contrefaçon)|(RDD – Gouvernance, §1.6.3)|2,2 millions|2,42 millions|
|Taux de conformité à la MRSL (Cuir – Opérations LVMH)|(RDD – Environnement, §3.3.4)|96 %|94 %|
|Taux de conformité à la MRSL (Textile – Opérations LVMH)|(RDD – Environnement, §3.3.4)|99,5 %|99,5 %|
|Taux de conformité à la MRSL (Cuir – Fournisseurs)|(RDD – Environnement, §3.3.4)|97 %|98 %|
|Taux de conformité à la MRSL (Textile – Fournisseurs)|(RDD – Environnement, §3.3.4)|88 %|98 %|
|Nombre de formules avec présence intentionnelle de PFAS|(RDD – Environnement, §3.4.4)|0|0|
|**Indicateurs environnementaux**||||
```

**[S8] LVMH | pages 150** (`LVMH-2025-00624`)

```text
cohérente et globale (attaques à main armée, protestations
sociales, terrorisme… ). À travers son Code de conduite, LVMH
encourage l’amélioration continue des conditions sociales,
sociétales et sanitaires, facteurs essentiels de développement et de
protection des personnes. LVMH considère que sa responsabilité
Indicateurs et objectifs relatifs à la santé et la sécurité
Les indicateurs et objectifs associés aux engagements de la nouvelle Charte santé et sécurité de LVMH
(a) Taux de couverture des collaborateurs et collaboratrices (nombre de collaborateurs et collaboratrices couverts par l’engagement/nombre total de collaborateurs LVMH).
(b) Les effectifs non couverts par cet objectif feront l’objet d’un suivi spécifique en 2026 pour l’atteinte de l’objectif.
Taux d’absentéisme (a) par zone géographique et par motif
(a) Nombre de jours d’absences divisé par le nombre de jours théoriques travaillés.
divisé par le nombre total de jours théoriques de travail de
l’effectif sur la même période, multiplié par 100.
Pour les contrats CDI, CDD, CHNG, le nombre de jours d’absences,
par motif d’absences, est collecté en jours ouvrés auprès de
l’ensemble des entités du Groupe dans le cadre du reporting annuel
RH, puis consolidé au niveau du Groupe.
Ce taux ainsi calculé s’élève à 5,7 % en 2025, vs 5,6 % en 2024.
Hors maternité/paternité, ce taux d’absentéisme se situe à 4,4 %
en 2025 vs 4,3 % en 2024.
Le taux d’absentéisme est calculé de la manière suivante : nombre
```

**[S9] LVMH | pages 160** (`LVMH-2025-00670`)

```text
cet exercice de revue de Performance, une nouvelle version de
l’outil « Rise » est testée en décembre 2025 auprès de 2 000 colla­
borateurs issus de 8 entités du Groupe, dans un objectif de
déploiement global à l’échelle du Groupe pour la campagne de
revue de décembre 2026.
L’investissement réalisé par les sociétés du Groupe pour la formation
a représenté un montant de 221,1 millions d’euros, soit 2 % de la
masse salariale en 2025. En plus de cet investissement et de la
formation qui s’effectue tous les jours sur le lieu de travail, LVMH
continue de développer de nouvelles formes d’apprentissage.
Digital learning, webinaires, échanges et expérimentations au sein
des communautés apprenantes : la diversité de ces nouveaux
formats d’apprentissage accélérés et collaboratifs ne permet pas
aujourd’hui leur recensement. LVMH est néanmoins convaincu
de leur impact et de leur pertinence.
Investissement de formation
Note : Les indicateurs sont calculés sur l’effectif total CDI, CDD et CHNG présent au 31 décembre de l’exercice, hors contrats d’apprentissage et de professionnalisation.
(2,4 jours pour les femmes, 2,2 jours pour les hommes), soit
16,1 heures.
L’objectif fixé par le Groupe est le suivant : atteindre, d’ici à 2030,
85 % des employés permanents bénéficiant d’au moins une action
de formation par an.
L’investissement moyen de formation par personne en équivalent
temps plein est de 1 047 euros. Pour l’année 2025, le nombre total
de jours de formation s’élève à 487 016 jours, ce qui équivaut à
2 117 personnes en formation à temps complet sur toute l’année.
```

**[S10] LVMH | pages 327** (`LVMH-2025-01334`)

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

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-10#1 : p149 : « …rmettant de déployer des politiques et des actions vertueuses, notamment le répertoire de bonnes pratiques issues des Maisons. En 2025, LVMH a investi plus de 44,1 millions d’euros pour l’hygiène et la sécurité. Ces montants ont été alloués à la médecine du travail, aux équipements de protection, et à des programmes d’… » ; p252 : « …odule de sensibilisation aux premiers secours intégrant la prévention des risques psychosociaux. Le Groupe a consacré en 2025 un investissement spécifique de 44,1 millions d’euros à l’hygiène et à la sécurité, inscrit dans un effort plus large de plus de 288 millions d’euros dédiés aux conditions de travail, et poursuit… »
- t-lvmh-10#2 : p151 : « …4|4,67|0,08| |États-Unis|109|1,61|0,22| |Japon|15|0,52|0,01| |Asie (hors Japon)|123|1,47|0,06| |Autres Marchés|272|6,63|0,10| |**Groupe LVMH 2025**|**1 597**|**4,40**|**0,17**| |2024|1 452|4,06|0,12|… »
- t-lvmh-10#3 : p151 : « …1,61|0,22| |Japon|15|0,52|0,01| |Asie (hors Japon)|123|1,47|0,06| |Autres Marchés|272|6,63|0,10| |**Groupe LVMH 2025**|**1 597**|**4,40**|**0,17**| |2024|1 452|4,06|0,12|… »
- t-lvmh-10#4 : p151 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-lvmh-10#1] (requis) Investissement 2025 pour l'hygiène et la sécurité (plus de) — valeur : 44,1 M€ — période : 2025 ; périmètre : Groupe LVMH → **correct**, contexte : oui — La réponse indique correctement le montant de 44,1 millions d'euros investi en 2025 pour l'hygiène et la sécurité.
- [ ] oui [ ] non — [t-lvmh-10#2] (requis) Taux de fréquence des accidents 2025 — valeur : 4,40 accidents par million d'heures — période : 2025 ; périmètre : Groupe LVMH → **absent**, contexte : oui — La réponse ne mentionne pas le taux de fréquence des accidents du travail pour 2025.
- [ ] oui [ ] non — [t-lvmh-10#3] (requis) Taux de fréquence des accidents 2024 — valeur : 4,06 accidents par million d'heures — période : 2024 ; périmètre : Groupe LVMH → **absent**, contexte : oui — La réponse ne mentionne pas le taux de fréquence des accidents du travail pour 2024.
- [ ] oui [ ] non — [t-lvmh-10#4] (optionnel) La hausse est attribuée à un suivi renforcé et à une meilleure remontée d'informations des équipes en boutique — période : 2025 ; périmètre : Groupe LVMH → **absent**, contexte : oui — La réponse n'aborde pas les causes de l'évolution du taux de fréquence.

### Faithfulness

- [ ] oui [ ] non — « En 2025, LVMH a investi plus de 44,1 millions d’euros pour l’hygiène et la sécurité. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de fréquence des accidents du travail chez LVMH est passé de 4,40 en 2024 à 4,06 en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, LVMH a investi plus de 44,1 millions d’euros pour l’hygiène et la sécurité. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile

## 11. t-saf-04 (réponse partielle, Safran)

**Question** : Combien de salariés ont quitté Safran en 2025, combien l'ont fait de leur propre initiative, et le taux de rotation a-t-il reculé ?

**Statut** `partial`. **Réponse** : Le taux de rotation de Safran a reculé en 2025 à 10,6 % (contre 12,9 % en 2024). En revanche, le nombre de salariés ayant quitté l'entreprise et la part de départs de leur propre initiative ne sont pas mentionnés dans les extraits.

1. Taux de rotation 2025 (%) = 10,6 % [sources : S7]
2. Taux de l'année 2024 pour référence : 12,9 % [sources : S7]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 412** (`Safran-2025-01544`)

```text
En 2025, Safran comptait plus de 10 % de ses effectifs totaux dans chacun des pays suivants : France et Mexique.
NOMBRE TOTAL DE SALARIÉS (EFFECTIF) PERMANENTS, TEMPORAIRES, TEMPS PLEIN, TEMPS PARTIEL
[S1-6 50b]
*
Genre tel que spécifié par les salariés eux-mêmes.
NOMBRE DE SALARIÉS (EFFECTIF) À TEMPS PLEIN VENTILÉ PAR GENRE ET PAR RÉGION
[S1-6 52a] [S1-6 AR55]
*
Genre tel que spécifié par les salariés eux-mêmes.
410
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Col1|Nombre de salariés (effectifs)|Col3|
|---|---|---|
|**Genre**|**2024**|**2025**|
|Masculin|72 312|77 493|
|Féminin|30 723|33 276|
|Autres*|4|1|
|Non déclaré|19|8|
|**TOTAL SALARIÉS**|**103 058**|**110 778**|
|Pays|2024|2025|
|---|---|---|
|France|54 053|56 900|
|Mexique|13 324|15 238|
```

**[S2] Safran | pages 423, 424** (`Safran-2025-01603`)

```text
et  aux besoins du secteur aéronautique. En 2025, Safran a
poursuivi ses efforts de recrutement en intégrant plus de
18 000 salariés dans le monde.
◼intégration des hauts potentiels dans les plans de succession ;
◼mise en place de talent reviews par zone géographique afin
de mieux identifier nos talents à l’international et les accompagner
dans la gestion de leurs carrières.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
421
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Social
Actions
[S1-4 37] [S1-4 38c] [S1-4 38d AR38 et AR39] [S1-4 40a]
De nombreuses campagnes de communication sont menées
sur les médias sociaux et sur les plateformes de recrutement
afin de faire connaître les métiers d’avenir du Groupe. Une
nouvelle signature pour s’adresser aux talents a été déployée
dans l’ensemble du Groupe en juin 2025.
Un dispositif de cooptation par les salariés de candidats aux offres
d’emploi est déployé en France, en Angleterre et aux États-Unis.
leur permettant ainsi de consacrer 20  jours d’absence payée
autorisée sur leur temps de travail à leurs engagements dans la
réserve. Près de 200  salariés s’investissent ainsi en tant que
citoyens engagés pour contribuer à la protection nationale.
Depuis 2021, le Groupe a renforcé son engagement en signant une
convention de soutien à la politique de la réserve militaire avec le
ministère français des Armées. Outre cela, aux États-Unis, Safran
apporte son soutien aux anciens combattants à travers des
collectes de fonds, des associations et des actions organisées au
sein des établissements telles que la participation aux journées
```

**[S3] Safran | pages 175** (`Safran-2025-00604`)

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

**[S4] Safran | pages 175, 176** (`Safran-2025-00605`)

```text
|3<br>Besoin en fonds de roulement (BFR), à travers|15 %<br>14 %|◼La rotation des stocks s’est améliorée de 9 jours|
|les composantes de :||à 131 jours de chiffre d’affaires (contre une baisse|
|||attendue de 15 jours au budget 2025).|
|||◼Les retards de paiement hors Groupe<br>et hors retards de l’État français sont de 458 M€|
|||(contre 500 M€ au budget 2025).|
|◼_Valeurs d’exploitation (Stocks)_|_10 %_<br>_8,6 %_||
|◼_Impayés (retard de paiement clients)_|_5 %_<br>_5,4 %_||
|**Sous-total (base 100 %) arrondi à**|**100 %**<br>**111 %**|**(pouvant aller de 0 % à 130 % maximum)**|
|En montant_(en euros)_|829 667 €|soit 131 % de deux tiers de la rémunération fixe<br>de référence de 950 000 €|
2
GOUVERNEMENT D’ENTREPRISE
Politiques de rémunération et rémunérations des mandataires sociaux
174
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Objectifs|Col2|Taux de<br>Pondération réalisation*|Appréciation – commentaires**|
|---|---|---|---|
```

**[S5] Safran | pages 290, 291** (`Safran-2025-01057`)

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

**[S6] Safran | pages 371** (`Safran-2025-01335`)

```text
salariés de 50 % d’ici 2030 par rapport à 2018.
2018 a été retenue comme année de référence la plus ancienne afin
de prendre en compte les émissions de l’ex-Zodiac Aerospace
acquis par Safran cette même année.
En 2025, pour la troisième année consécutive, Safran a reçu la
note maximale A au questionnaire CDP (ex-Carbon Disclosure
Project) sur le climat, reconnaissant le leadership de Safran
en matière de transparence environnementale et son
engagement à relever le défi climatique. Le processus annuel
de divulgation et de notation environnementale du CDP est
reconnu comme une référence mondiale en matière de
transparence environnementale des entreprises et de leurs
actions visant à sensibiliser au climat et à atténuer les risques
associés au changement climatique.
Plan de transition pour l’atténuation
du changement climatique
Les objectifs ont été définis par le comité exécutif, validés par le
Conseil d’administration et présentés aux parties prenantes via
diverses instances (assemblée générale des actionnaires,
institutions représentatives du personnel, site Internet, etc.)
Ces objectifs sont repris dans l’accord-cadre mondial sur la RSE
(cf. § 5.1.1.3.1).
[E1-1] [E1-1 14]
Objectifs validés par SBTi
Les objectifs
[E1-1 16a] [ESRS 2 MDR-M 77b]
[E1-4 AR25a] [E1-4 34e, 16 a] [E1-4 AR25b] [E1-4 AR30 c]
[ESRS 2 MDR‑T 80a] [ESRS 2 MDR-T 80h] [E1.IRO-1 AR12d]
En 2023, l’organisme Science-Based Targets initiative (SBTi) a
validé les objectifs de réduction des émissions de Safran,
```

**[S7] Safran | pages 412, 413** (`Safran-2025-01549`)

```text
|Hommes|46 404|49 156|14 812|16 696|4 022|4 325|4 195|5 065|69 433|75 242|
|Autres* et non déclarés|0|0|23|9|0|0|0|0|23|9|
|**TOTAL**|**60 506**|**64 189**|**24 887**|**27 967**|**7 554**|**8 110**|**5 380**|**6 504**|**98 327**|**106 770**|
État de durabilité — Social
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
NOMBRE DE SALARIÉS (EFFECTIF) À TEMPS PARTIEL VENTILÉ PAR GENRE ET PAR RÉGION
[S1-6 52b] [S1-6 AR55]
*
Genre tel que spécifié par les salariés eux-mêmes.
DÉPARTS
[S1-6 50c AR59]
Taux de rotation 2025 (%) = 10,6 % (nombre total de départs année N/ nombre de salariés 31/12/N-1) × 100.
Taux de l’année 2024 pour référence : 12,9 %
[S1-6 50d (i) (ii)] [S1-6 50e]
Méthodologie du calcul des indicateurs détaillée au § 5.1.5.1.
5.1.3.1.3
Gestion des impacts, risques et opportunités et mesure de la performance de Safran
Santé, sécurité et Qualité de vie au travail
(enjeu ESG 4)
Maintenir la vigilance de toutes les équipes pour préserver
la  santé et la sécurité des salariés et des partenaires sur les
sites, dans tous les pays où le Groupe est présent, est au cœur
```

**[S8] Safran | pages 486** (`Safran-2025-01862`)

```text
Au 31  décembre 2025, Safran détenait directement 1  430  406
de ses propres actions, représentant 0,34 % de son capital.
Au cours de l’exercice 2025, il a été acquis, dans le cadre du
contrat de liquidité, un total de 3 304 672 actions Safran, dont :
L’affectation par objectif des actions autodétenues était la suivante :
◼1 359 240 actions durant la période du 1er janvier au 22 mai 2025,
◼attribution ou cession d’actions à des salariés : 1 332 734 actions,
au cours moyen de 236,38 euros ;
représentant 0,32 % du capital ;
◼1 945 432 actions durant la période du 23 mai au 31 décembre
◼animation du marché du titre Safran, dans le cadre d’un contrat
2025, au cours moyen de 287,36 euros.
de liquidité : 97 672 actions, représentant 0,02 % du capital ;
◼couverture de titres de créances échangeables : 0 ;
◼annulation d’actions : 0.
Cessions d’actions en exécution du contrat
de liquidité
Situation au 28 février 2026
Au cours de l’exercice 2025, il a été cédé, dans le cadre
du  contrat de liquidité mentionné ci-dessus, un total de
3 304 454 actions Safran, dont :
Au 28 février 2026, Safran détenait directement 2 838 010 de ses
propres actions, représentant 0,68 % de son capital.
◼1 401 841 actions durant la période du 1er janvier au 22 mai 2025,
au cours moyen de 237,61 euros ;
L’affectation par objectif des actions autodétenues était la suivante :
◼1 902 613 actions durant la période du 23 mai au 31 décembre
2025, au cours moyen de 288,00 euros.
◼attribution
ou
```

**[S9] Safran | pages 293, 294** (`Safran-2025-01070`)

```text
|Col1|31.12.2024|31.12.2025|
|---|---|---|
|Taux d'actualisation|3,50 %|4,00 %|
|Taux d'inflation|2,00 %|2,00 %|
|Taux de rendement des actifs|3,50 %|4,00 %|
|Taux d'augmentation des salaires|Table par âge|Table par âge|
|Âge probable de départ personnel cadre|Âge taux plein|Âge taux plein|
|Âge probable de départ personnel non cadre|Âge taux plein|Âge taux plein|
|Table de mortalité utilisée|TGHF05|TGH/F 05|
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
NOTE 14
DETTES FINANCIÈRES
L’analyse des principales dettes financières à fin 2025 s’établit ainsi :
Remboursement réalisé au cours de l’exercice :
Remboursement anticipé, le 1er  avril 2025, des obligations à
option de conversion et/ou d’échange en actions nouvelles et/
ou existantes émises pour un montant nominal de 730 millions
d’euros en 2021 et dont l’échéance normale était le 1er  avril
2028  (OCEANE  2028). Au jour du remboursement anticipé,
271  176  OCEANE  2028 restaient en circulation et ont donc été
remboursées au pair plus les intérêts courus pour un montant
total de 49  millions d’euros. Les autres OCEANE  2028 avaient
préalablement été présentées à la conversion (cf. note  6
« Actions propres »).
Souscription réalisée au cours de l’exercice
Néant.
NOTE 15
GESTION DU RISQUE DE LIQUIDITÉS
```

**[S10] Safran | pages 289, 290** (`Safran-2025-01056`)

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

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-04#1 : p413 : « …5|1 292| |Décès en cours d’emploi|97|96| |Autres départs involontaires|680|549| |Fin de contrat à durée déterminée|1 159|1 118| |**TOTAL DÉPARTS**|**11 898**|**10 492**|… »
- t-saf-04#2 : p413 : « …*4 008**| |Col1|Nombre de salariés (effectif)<br>ayant quitté l’entreprise|Col3| |---|---|---| |**Motif de départ**|**2024**|**2025**| |Départ volontaire|6 076|5 209| |Départ par licenciement|2 761|2 228| |Départ à la retraite|1 125|1 292| |Décès en cours d’emploi|97|96| |Autres départs involontaires|680|549| |Fin de contra… »
- t-saf-04#3 : p413 : « …VENTILÉ PAR GENRE ET PAR RÉGION [S1-6 52b] [S1-6 AR55] * Genre tel que spécifié par les salariés eux-mêmes. DÉPARTS [S1-6 50c AR59] Taux de rotation 2025 (%) = 10,6 % (nombre total de départs année N/ nombre de salariés 31/12/N-1) × 100. Taux de l’année 2024 pour référence : 12,9 % [S1-6 50d (i) (ii)] [S1-6 50e] Méthodolog… »
- t-saf-04#4 : p413 : « …[S1-6 50c AR59] Taux de rotation 2025 (%) = 10,6 % (nombre total de départs année N/ nombre de salariés 31/12/N-1) × 100. Taux de l’année 2024 pour référence : 12,9 % [S1-6 50d (i) (ii)] [S1-6 50e] Méthodologie du calcul des indicateurs détaillée au § 5.1.5.1. 5.1.3.1.3 Gestion des impacts, risques et opportunités et mesur… »

### Correctness

- [ ] oui [ ] non — [t-saf-04#1] (requis) Nombre total de départs en 2025 — valeur : 10492 salariés — période : 2025 ; périmètre : Groupe Safran → **absent**, contexte : non — L'assistant indique explicitement que le nombre de salariés ayant quitté l'entreprise n'est pas mentionné dans les extraits.
- [ ] oui [ ] non — [t-saf-04#2] (requis) Départs volontaires en 2025 — valeur : 5209 salariés — période : 2025 ; périmètre : Groupe Safran → **absent**, contexte : non — L'assistant indique explicitement que la part de départs de leur propre initiative n'est pas mentionnée dans les extraits.
- [ ] oui [ ] non — [t-saf-04#3] (requis) Taux de rotation 2025 — valeur : 10,6 % — période : 2025 ; périmètre : Groupe Safran → **correct**, contexte : oui — L'assistant donne correctement le taux de rotation de 10,6 % pour 2025.
- [ ] oui [ ] non — [t-saf-04#4] (requis) Taux de rotation 2024 — valeur : 12,9 % — période : 2024 ; périmètre : Groupe Safran → **correct**, contexte : oui — L'assistant donne correctement le taux de rotation de 12,9 % pour 2024.
- [ ] oui [ ] non — affirmation supplémentaire « Le taux de rotation de Safran a reculé en 2025. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le taux de rotation de Safran a reculé en 2025 à 10,6 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de rotation de Safran était de 12,9 % en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le nombre de salariés ayant quitté l'entreprise en 2025 n'est pas mentionné dans les extraits. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de départs de leur propre initiative n'est pas mentionnée dans les extraits. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Taux de rotation 2025 (%) = 10,6 % » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S7] → utile
- [ ] oui [ ] non — affirmation 2 « Taux de l'année 2024 pour référence : 12,9 % » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S7] → utile

## 12. t-sch-12 (réponse partielle, Schneider Electric)

**Question** : Qui a pris la relève de Xiaoyun Ma comme administratrice représentant les salariés actionnaires de Schneider Electric, combien d'actions du Groupe détient cette personne et jusqu'à quand court son mandat ?

**Statut** `partial`. **Réponse** : Xiaohong (Laura) Ding a pris la relève de Xiaoyun Ma en tant qu'administratrice représentant les salariés actionnaires de Schneider Electric, avec un mandat dont l'échéance est fixée à 2029 (première nomination en 2025). Les extraits ne précisent pas le nombre d'actions qu'elle détient.

1. Xiaohong (Laura) Ding est actuellement administratrice représentant les salariés actionnaires de Schneider Electric [sources : S2]
2. Première nomination de Laura Ding : 2025 [sources : S2]
3. Échéance du mandat de Laura Ding : 2029 [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 417, 418** (`Schneider_Electric-2025-01797`)

```text
Remarque : les noms en caractères gras désignent des sociétés dont les titres sont cotés sur un marché réglementé.
Comités du Conseil d’administration
Compétences
Direction d’une entreprise cotée
Comité d’Audit & des Risques
Point de vue du salarié et
connaissance du Groupe
Finance d’entreprise
Comité Gouvernance, Nominations & Développement durable
Digital et logiciel
Comptabilité, audit et risques
Comité Capital humain & Rémunérations
Environnement/Climat
Marchés internationaux
Comité Investissement
Social
Connaissance du secteur
Comité Digital
Présidence du Comité
Gouvernance, droit,
éthique et conformité
417
se.com
Schneider Electric
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Administrateurs ayant quitté le Conseil d’administration au cours de l’exercice 2025 (suite)
Xiaoyun
Ma
Gregory
Spierkel
Administratrice représentant les salariés actionnaires
jusqu'au 7 mai 2025
Administrateur indépendant de Schneider Electric SE
jusqu'au 28 octobre 2025
Âge : 62 ans
Nationalité : chinoise
Âge : 69 ans
Nationalité : canadienne
Expérience et expertise
Xiaoyun Ma, ancienne administratrice représentant les salariés
actionnaires, est Directrice financière des Opérations Chine & Asie de
l’Est, en charge des finances, de la simplification de l’organisation et de
la transformation digitale interne. Diplômée de prestigieuses universités
chinoises et titulaire du diplôme d’expert-comptable chinois, Xiaoyun Ma
a débuté sa carrière professionnelle dans la finance au sein du cabinet
d’audit PwC. Elle a rejoint Schneider Electric en 1997 en qualité de
contrôleur de Schneider (Beijing) Medium Voltage à Pékin, en Chine.
Depuis, elle a occupé différents postes de contrôleur et de Directrice
```

**[S2] Schneider Electric | pages 412** (`Schneider_Electric-2025-01773`)

```text
Av. do Forte 3, Ed. Suécia IV, Piso 3,
2794-038 Carnaxide, Portugal
190(1) actions Schneider Electric SE
Réunions
de comité
Réunions
de comité
Réunions
du Conseil
d’administration
100 %
100 %
Réunions
du Conseil
d’administration
100 %
100 %
Expérience et expertise
Xiaohong (Laura) Ding, actuellement administratrice représentant les
salariés actionnaires, est Vice-Présidente Senior des Automatismes
Industriels Chine pour les opérations Chine & Asie de l’Est de Schneider
Electric. Elle a commencé sa carrière en tant qu’ingénieur d’exécution de
projet dans la gestion des processus au sein d’Emerson avec une
certification sur la configuration du système et la mise en œuvre par lots.
Elle a rejoint Schneider Electric en 2010. Au cours de ses 15 années au
sein de Schneider Electric, elle a exercé une multitude de fonctions et de
rôles : responsable du service client et qualité, responsable de la
gestion et de la stratégie de l’offre senior, directrice du centre de
compétences digitales/AVEVA & développement commercial, et Vice-
Présidente de l’automatisation des processus & du digital et a acquis
une riche expérience dans le développement commercial et la
transformation digitale avec un solide bagage technique. Laura Ding est
titulaire d’une maîtrise en ingénierie de contrôle.
Durée du mandat
Première nomination : 2025
Échéance du mandat : 2029
Expérience et expertise
Rita Félix est administratrice représentant les salariés, désignée par le
Comité d’entreprise européen, depuis 2020 et renouvelée en juin 2024
pour un mandat de 4 ans. Elle a débuté sa carrière en conseil chez
Deloitte, où elle a travaillé de 2006 à 2008. Elle a ensuite rejoint le
département marketing de COSEC (société d’assurance crédit détenue
```

**[S3] Schneider Electric | pages 428** (`Schneider_Electric-2025-01845`)

```text
et du Directeur général dans le
capital de la Société
Le Conseil d’administration a fixé un objectif de détention d’un nombre
d’actions représentant en valeur cinq années de salaire de base pour
le Directeur général. Pour le calcul du nombre d’actions détenues sont
pris en compte les actions Schneider Electric SE et l’équivalent en
actions des parts de fonds communs de placement d’entreprise
investies en actions Schneider Electric détenues par l’intéressé. Il est
tenu de conserver au moins 50 % des Actions de performance qui lui
sont attribuées jusqu’à hauteur de ce nombre d’actions.
L’article 11 des statuts de la Société énonce que chacun des
administrateurs est tenu de détenir au moins 250 actions Schneider
Electric pendant la durée de son mandat. En outre, conformément à
l’article 6 du règlement intérieur du Conseil, chaque membre du
Conseil détient 1 000 actions Schneider Electric.
M. Olivier Blum, qui détient 78 915 actions Schneider Electric,
remplit largement cet objectif de participation.
À la connaissance de la Société, les participations du Directeur général et des administrateurs dans le capital social de la Société au
31 décembre 2025 sont les suivantes :
Au 31 décembre 2025, le Directeur général et les membres du Conseil d’administration détenaient directement 0,17 % du capital de la
Société.
Le tableau ci-dessous présente les opérations sur les titres Schneider Electric réalisées au cours de l’exercice 2025 et notifiées à l’Autorité
des Marchés Financiers (AMF) conformément à l’article 19 du règlement (UE) nº 596/2014 du 16 avril 2014 relatif aux abus de marché et à
l’article L. 621-18-2 du Code monétaire et financier :
Pour des informations concernant les Actions de performance attribuées au Président du Conseil d’administration, lorsqu’il
```

**[S4] Schneider Electric | pages 587** (`Schneider_Electric-2025-02523`)

```text
rémunération annuelle récurrents du Groupe. Il offre aux collaborateurs du monde entier l’opportunité de devenir actionnaires de la
Société à des conditions préférentielles.
Ainsi, en associant ses collaborateurs à son capital, Schneider Electric leur permet de bénéficier de la création de valeur et réconcilie
l’intérêt des salariés et celui de l’entreprise. Dans les pays où la législation le permet, Schneider Electric offre à ses salariés la possibilité
d’investir lors d’augmentations de capital réservées.
C H 7 – I N F O R M A T I O N S
S U R L A S O C I É T É
C H 1
C H 2
C H 3
C H 4
C H 5
C H 6
C H 8
C H 9
Au 31 décembre 2025, les salariés du Groupe détenaient, en direct, via les fonds communs de placement d’entreprise (FCPE), ou par les
Actions de performance, 19,1 millions d’actions Schneider Electric SE, soit 3,3 % du capital et 5,9 % des droits de vote, compte tenu des
droits de vote double.
Les droits de vote des actions détenues par les FCPE sont exercés par les conseils de surveillance de ces FCPE.
Les salariés actionnaires du Groupe se répartissent sur plus de 50 pays comme suit : 19 % en France, 16 % en Inde, 13 % en Chine,
10 % aux États-Unis et 42 % dans les autres pays. Environ 60 % des salariés sont actionnaires du Groupe.
587
se.com
Schneider Electric
```

**[S5] Schneider Electric | pages 470** (`Schneider_Electric-2025-02040`)

```text
d’administration en 2024 et 2025 sont présentés dans le tableau ci-
dessous. Jean-Pascal Tricoire, Président du Conseil, et Xiaoyun Ma,
représentante des actionnaires salariés, ont renoncé à la
rémunération à laquelle ils avaient droit en tant que membres du
Conseil.
l’administrateur participe ;
– un montant de 25 000 € pour la semaine de la stratégie annuelle
(la moitié en cas de participation à distance) ;
(1) Montant attribué pour l’exercice 2025 et versé en 2026.
(2) Montant attribué pour l’exercice 2024 et versé en 2025.
(3) Les administrateurs représentant les salariés ont droit séparément à la rémunération qui leur est attribuée au titre de l’exercice de leurs fonctions salariées. Cette
rémunération n’est pas affectée par leur mandat d’administrateur et n’est pas communiquée.
(4) Mme Xiaoyun Ma a renoncé au paiement de la somme de 44 699 € à laquelle elle avait droit.
(5) Membre du Conseil dont le mandat a pris fin en 2024.
(6) Membre du Conseil dont le mandat a pris fin en 2025.
(7) Mme Ellyn Shook a été nommée en qualité de Censeur avec effet le 15 octobre 2025.
(8) M. Bruno Turchet a renoncé au paiement de 30 % de cette somme à laquelle il avait droit, soit 40 350 €, qui ont été directement versés au syndicat l’ayant désigné.
(9) Montant versé à Mme Giulia Chierchia et Mme Linda Knoll en tant que membres du Comité des Parties prenantes.
470
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
```

**[S6] Schneider Electric | pages 441, 442** (`Schneider_Electric-2025-01913`)

```text
* Y compris la réunion conjointe avec le Comité d'Audit & des Risques sur la revue des risques en matière de cybersécurité.
** À l’exclusion des administrateurs salariés, conformément aux prescriptions du Code de gouvernement d’entreprise des sociétés cotées AFEP-MEDEF..
441
se.com
Schneider Electric
|Le règlement intérieur du|• Abhay Parasnis|Président|Indépendant|
|---|---|---|---|
|Conseil d’administration<br>prévoit que le Comité<br>Digital est composé d’au|• Nive Bhagat<br>• Laura Ding|Membre<br>Membre depuis le 7 mai 2025|Indépendante<br>Administratrice représentant les salariés|
|moins trois membres.|• Lip-Bu Tan|Membre|Indépendant|
||• Jean-Pascal Tricoire|Membre|Non indépendant|
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Changements dans la composition en 2025
• Présidence : aucun changement.
• Composition : M. Léo Apotheker et Mme Xiaoyun Ma ont quitté le Comité le 7 mai 2025. Mme Laura Ding a été nommée membre du
Comité à compter du 7 mai 2025. M. Gregory Spierkel a quitté le Comité le 28 octobre 2025.
Taux de participation individuel en 2025
• Lip-Bu Tan 86 %
• Jean-Pascal Tricoire 100 %
• Abhay Parasnis 100 %
• Nive Bhagat 71 %
• Laura Ding 100 %
Fonctionnement
• Le Comité se réunit à l’initiative de son/sa Président(e) ou à la
demande du Président du Conseil d’administration ou du
Directeur général.
```

**[S7] Schneider Electric | pages 587, 588** (`Schneider_Electric-2025-02524`)

```text
Les salariés actionnaires du Groupe se répartissent sur plus de 50 pays comme suit : 19 % en France, 16 % en Inde, 13 % en Chine,
10 % aux États-Unis et 42 % dans les autres pays. Environ 60 % des salariés sont actionnaires du Groupe.
587
se.com
Schneider Electric
|(en millions d’euros)|2025|2024|2023|2022|2021|
|---|---|---|---|---|---|
|Plans d’intéressement et departicipation|**65,8**|83,3|53,0|61,7|65,8|
Chapitre 7 – Informations sur la Société et son capital
7.2 Capital
7.2.1 Capital social et droits de vote
Au 31 décembre 2025, le capital social s’élève à 2 308 490 048 euros, divisé en 577 122 512 actions intégralement libérées d’une
valeur nominale de 4 euros. Le nombre de droits de vote théoriques attachés aux 577 122 512 actions composant le capital au
31 décembre 2025 est de 603 755 105.
7.2.2 Capital potentiel
Au 31 décembre 2025, le capital potentiel était constitué de :
• 1 250 045 Actions de performance dont une partie reste subordonnée à la satisfaction de conditions de performance (les plans 42bis,
42ter, 42quater, 43, 44, 44bis, 45bis, 45ter, 46, 47, 47bis et 47ter dont la livraison soit en actions existantes soit en actions à émettre n’a
pas encore été déterminée par le Conseil d’administration). L’acquisition de la totalité des Actions de performance entraînerait l’émission
de 1 250 045 actions. Le capital de Schneider Electric SE serait composé de 578 372 557 actions ordinaires, soit une augmentation de
```

**[S8] Schneider Electric | pages 28, 29** (`Schneider_Electric-2025-00076`)

```text
Clotilde Delbos
Administratrice indépendante
Laura Ding
Administratrice représentant
les salariés actionnaires
Comité Capital humain &
Rémunérations
4 réunions***
6 membres
100 % d’administrateurs
indépendants*
100 % de taux de participation
Philippe Knoche
Administrateur indépendant
Linda Knoll
Administratrice indépendante
Jill Lee
Administratrice indépendante
Rita Félix
Administratrice représentant
les salariés
Comité Investissement
5 réunions
6 membres
80 % d’administrateurs
indépendants*
100 % de taux de participation
Abhay Parasnis
Administrateur indépendant
Anders Runevad
Administrateur indépendant
Lip-Bu Tan
Administrateur indépendant
Anna Ohlsson-
Leijon
Administratrice indépendante
Comité Digital
7 réunions***
5 membres
75 % d’administrateurs
indépendants*
91 % de taux de participation
Présidence du comité
Ellyn Shook
Censeur
• 3 administrateurs représentant les salariés
• 92 % d’administrateurs indépendants*
• 54 % de femmes administratrices**
• 80 % d’administrateurs de nationalité
étrangère
• 11 nationalités issues de 3 continents
Bruno Turchet
Administrateur représentant
les salariés
***À l’exclusion de l’administrateur représentant les actionnaires salariés et des administrateurs représentant les salariés à la différence du taux publié à la section 2.2.1.1.2
du chapitre 2 du présent Document d’Enregistrement Universel.
***À l’exclusion des administrateurs représentant les salariés à la différence du taux publié à la section 2.2.1.1.2 du chapitre 2 du présent Document d’Enregistrement Universel.
***Y compris les réunions conjointes avec d’autres comités.
28
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
Compétences au sein
du Conseil d’administration
Jean-Pascal
Tricoire
Fred Kindle
Nive
Bhagat
Giulia
Chierchia
Clotilde Delbos
Laura Ding
Rita Félix
Philippe
Knoche
```

**[S9] Schneider Electric | pages 486** (`Schneider_Electric-2025-02116`)

```text
du Comité exécutif. Pour le calcul du nombre d’actions détenues sont pris en compte les actions Schneider Electric SE et l’équivalent en
actions des parts de fonds commun de placement d’entreprise investies en actions Schneider Electric détenues par l’intéressé. Celui-ci est
tenu de conserver au moins 50 % des Actions de performance qui lui sont attribuées jusqu’à ce que ce nombre d’actions soit atteint.
Régimes de retraite
La politique de Schneider Electric en matière de régimes de retraite est la suivante :
• la Direction générale du Groupe qui ne relève pas de la Sécurité sociale française bénéficie de systèmes de retraite conformes aux
pratiques de marché de leur pays d’origine respectif ;
• la Direction générale du Groupe qui relève du régime de la Sécurité sociale française, hors Dirigeant mandataire social, bénéficie des
régimes supplémentaires de retraite des salariés et/ou Direction générale du Groupe à cotisations définies (article 83). Le bénéfice du
régime à prestations définies (article 39) a été supprimé le 22 mars 2016.
4.2.5 Plans d’intéressement à long terme
Politique d’attribution
Dans le cadre de sa politique globale de rémunération, Schneider Electric met en place, chaque année, un plan d’intéressement à long
terme (LTIP). Ces plans permettent au Groupe d’assurer la compétitivité de la rémunération qu’il offre, sur des marchés internationaux
dynamiques et concurrentiels, ainsi que dans des secteurs où la capacité à attirer les talents représente un facteur clé de réussite. Ils
visent également à mobiliser les membres de la Direction de Schneider Electric pour atteindre les objectifs à long terme du Groupe et à
aligner leurs intérêts sur ceux des actionnaires.
```

**[S10] Schneider Electric | pages 418** (`Schneider_Electric-2025-01800`)

```text
(China) Co., Ltd., Schneider Shanghai Power Distribution Electrical
Apparatus Co., Ltd., Schneider Shanghai Low Voltage Terminal Apparatus
Co., Ltd., Schneider Shanghai Industrial Control Co., Ltd., Schneider
Busway (Guangzhou) Ltd., Schneider (Beijing) Low Voltage Co., Ltd.
(anciennement Schneider (Beijing) Medium and Low Voltage Co., Ltd),
Schneider Merlin Gerin Low Voltage (Tianjin) Co., Ltd., Schneider
Shanghai Apparatus Parts Manufacturing Co., Ltd., Schneider Wingoal
(Tianjin), Electric Equipment Co., Ltd., Shanghai ASCO Electric
Technology Co., Ltd. (anciennement Schneider Automation Solutions
(Shanghai) Co., Ltd.), Schneider (Shaanxi) Baoguang Electrical Apparatus
Co., Ltd., Schneider Switchgear (Suzhou) Co., Ltd., et Schneider Smart
Technology Co., Ltd. ; Superviseur de Zircon Investment (Shanghai)
Co. Ltd. (Chine).
Mandats précédents
Mandats exercés au cours des cinq dernières années :
Administratrice représentant les salariés actionnaires de Schneider
Electric SE (France) ; Présidente du Conseil d’administration de
Schneider Electric IT (China) Co., Ltd. ; Vice-Présidente du Conseil
d’administration de Jingxin Hongde (Beijing) Technology Co., Ltd.
(anciennement Citic Schneider Smart Building Technology (Beijing) Co.,
Ltd.) ; administratrice de Schneider Great Wall Engineering (Beijing) Co.,
Ltd., Tianjin Merlin Gerin Co., Ltd, Schneider (Beijing) Medium Voltage
Co., Ltd., Shanghai Schneider Electric Power Automation Co., Ltd.,
```

</details>

**Preuves de référence** (pages du PDF) :

- t-sch-12#1 : p412 (fait texte : voir la page) ; p418 (fait texte : voir la page)
- t-sch-12#2 : p408 : « …ing, Administratrice représentant les salariés actionnaires**|**Laura Ding, Administratrice représentant les salariés actionnaires**|||||||||| |45<br>F<br>1<br>2 061<br>2025|AGA 2029|< 1||100 %|100 %||||||| |**Rita Félix, Administratrice représentant les salariés**|**Rita Félix, Administratrice représentant les salariés**||… » ; p412 : « …on : Taux de participation : Âge : 45 ans Nationalité : chinoise Adresse professionnelle : 8F Changfeng Int’l Building, 89 East Yunling Road, Shanghai, Chine 2 061(1) actions Schneider Electric SE Âge : 43 ans Nationalité : portugaise Adresse professionnelle : Schneider Electric, Av. do Forte 3, Ed. Suécia IV, Piso 3,… » ; p428 : « …seil d’administration|| |Jean-Pascal Tricoire|823 872(1)| |Fred Kindle|40 000| |Nive Bhagat|1 000| |Giulia Chierchia|1 000| |Clotilde Delbos|1 000| |Laura Ding|2 061| |Rita Félix|190| |Philippe Knoche|1 000| |Linda Knoll|1 000| |Jill Lee|1 000| |Anna Ohlsson-Leijon|1 000| |Abhay Parasnis|1 000| |Anders Runevad|1 000| |Lip-B… »
- t-sch-12#3 : p408 (fait texte : voir la page) ; p412 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-sch-12#1] (requis) Xiaoyun Ma a cessé ses fonctions le 7 mai 2025 ; la représentante des salariés actionnaires est désormais Laura Ding — période : 2025 ; périmètre : Conseil d'administration → **correct**, contexte : oui — La réponse identifie correctement Laura Ding comme la remplaçante de Xiaoyun Ma.
- [ ] oui [ ] non — [t-sch-12#2] (requis) Actions Schneider Electric détenues par Laura Ding — valeur : 2061 actions — période : 2025 ; périmètre : Laura Ding → **absent**, contexte : oui — L'assistant indique à tort que les extraits ne précisent pas le nombre d'actions, alors que l'extrait S2 mentionne 190 actions.
- [ ] oui [ ] non — [t-sch-12#3] (requis) Son mandat, débuté en 2025, expire en 2029 — période : 2025-2029 ; périmètre : Laura Ding → **correct**, contexte : oui — La réponse indique correctement le début du mandat en 2025 et son échéance en 2029.

### Faithfulness

- [ ] oui [ ] non — « Xiaohong (Laura) Ding a pris la relève de Xiaoyun Ma en tant qu'administratrice représentant les salariés actionnaires de Schneider Electric. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le mandat de Laura Ding a une échéance fixée à 2029. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La première nomination de Laura Ding a eu lieu en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les extraits ne précisent pas le nombre d'actions détenues par Laura Ding. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Xiaohong (Laura) Ding est actuellement administratrice représentant les salariés actionnaires de Schneider Electric » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « Première nomination de Laura Ding : 2025 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Échéance du mandat de Laura Ding : 2029 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile

## 13. t-tte-16 (réponse partielle, TotalEnergies)

**Question** : Que risque l'entreprise si elle s'adapte trop lentement au rythme de la transition énergétique ?

**Statut** `partial`. **Réponse** : Pour TotalEnergies, une capacité d'adaptation insuffisante au rythme de déploiement de la transition énergétique pourrait affecter ses perspectives, sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale. Pour Schneider Electric, les réglementations en matière de climat affectent en premier lieu les entreprises qui ralentissent le rythme de leur transition, tout en créant des opportunités pour celles engagées dans la transition vers une économie bas carbone.

1. Une capacité d'adaptation insuffisante au rythme de déploiement de la transition énergétique pourrait affecter les perspectives de TotalEnergies comme sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale. [sources : S1]
2. Les réglementations en matière de climat affectent avant tout les entreprises qui ralentissent le rythme de leur transition. [sources : S8]
3. Les entreprises qui ralentissent le rythme de leur transition créent également des opportunités pour les entreprises qui sont engagées dans la transition vers une économie bas carbone. [sources : S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 314** (`TotalEnergies-2025-01535`)

```text
|||4 milliards de dollars par an pour la période 2026-2030 dont environ 1 milliard de dollars<br>par an en moyenne sur cinq ans en actions dans le cadre de l’opération avec EPH(1).|
|||En outre, TotalEnergies investit également de manière ciblée dans les molécules bas|
|||carbone (biocarburants, SAF, et biogaz ainsi que l’hydrogène et ses dérivés :_e-fuels_)|
|||dans le cadre de business model_equity-light_ avec des partenaires.|
|Capacité d’adaptation insuffisante au|Risque|Une capacité d’adaptation insuffisante au rythme de déploiement de la transition|
|rythme de déploiement de la transition||énergétique, notamment de l’évolution de la demande ou du coût de l’énergie pouvant|
|énergétique et anticipation inadaptée de||être jugé trop élevé par les populations, pourrait affecter les  perspectives de|
|l’évolution de la demande||TotalEnergies comme sa situation financière (dégradation de la rentabilité, perte de droit|
|**Compagnie**||à opérer, perte de chiffre d’affaires, difficultés accrues de financement) ou sa valeur<br>actionnariale.|
|CT - MT - LT||La transition énergétique est lancée et la croissance de la production d’électricité|
|||renouvelable à travers le monde amorce la décarbonation de l’énergie. Toutefois, les|
|||trajectoires de demande d’énergie sont encore très éloignées des scénarios|
```

**[S2] TotalEnergies | pages 318** (`TotalEnergies-2025-01560`)

```text
|Perte d’employabilité du personnel en cas<br>Impact négatif|Le maintien de l’employabilité des collaborateurs est un enjeu social important et fait|
|de défaut d’accompagnement du|partie des facteurs clés de la réussite du projet d’entreprise.|
|développement de leurs compétences<br> **Compagnie**<br>MT -  LT|Si la Compagnie n’accompagnait pas suffisamment ses collaborateurs dans leur montée<br>en compétences, cela pourrait entraîner, pour eux une perte d’employabilité.<br>Le modèle d’apprentissage, associé aux axes de formation, permet aux employés de<br>TotalEnergies de préserver leur employabilité.|
|Baisse de la compétitivité et ralentissement<br>Risque|La capacité de TotalEnergies à attirer, fidéliser et motiver les talents nécessaires à sa|
|des capacités d’innovation de la Compagnie|stratégie de transition est un enjeu pour la Compagnie. La compétition accrue avec des|
|dus à une gestion insuffisante et/ou|secteurs à forte croissance comme celui des technologies de l’information et des|
|inadaptée des compétences|nouvelles énergies peut rendre le recrutement et la rétention de certaines compétences|
|**Compagnie**|clés plus complexes.<br>Si TotalEnergies n’était pas en mesure de répondre de façon adéquate à ces enjeux|
|MT - LT|sociaux, elle pourrait faire face à des difficultés pour constituer les équipes nécessaires|
||à la réussite de sa stratégie de transition.|
```

**[S3] TotalEnergies | pages 131** (`TotalEnergies-2025-00633`)

```text
de l’énergie et des besoins et capacités d’adaptation des divers
consommateurs d’énergie, lesquels attendent des acteurs de l’énergie la
fourniture d’une énergie à la fois abordable en termes de coût et
respectueuse de l’environnement.
Dans ce contexte, les entreprises du secteur de l’énergie sont conduites
à mettre en place des actions visant à réduire leurs émissions de gaz à
effet de serre. Elles pourront également contribuer à faire émerger des
solutions favorisant la baisse des émissions de CO2 associées à l’usage
de leurs produits énergétiques par les clients, ainsi que des technologies
et procédés de captage, stockage et valorisation du CO2. En
conséquence, elles pourront être conduites à faire évoluer le mix
énergétique des produits qu’elles proposent tout en devant maîtriser le
coût et l’exécution des projets soutenant la transition énergétique.
Une capacité d’adaptation insuffisante au rythme de déploiement de la
transition énergétique, tout comme une anticipation inadaptée des
règlementations en matière de climat et de développement durable, de
l’évolution de la demande ou du coût de l’énergie pouvant être jugé trop
élevé par les populations, pourraient affecter les perspectives de
TotalEnergies comme sa situation financière (dégradation de la
rentabilité, perte de droit à opérer, perte de chiffre d’affaires, difficultés
accrues de financement), sa réputation ou sa valeur actionnariale.
La COP30, tenue à Belém en novembre 2025, a adopté la décision
« Global Mutirão » appelant à un triplement des financements pour
l’adaptation au changement climatique d’ici 2035 et la mise en place d’un
Global Implementation Accelerator pour accélérer la mise en œuvre des
```

**[S4] TotalEnergies | pages 314** (`TotalEnergies-2025-01537`)

```text
|**Chaine de valeur amontm, Compagnie**||sociaux de la Compagnie et fait partie des facteurs clés de la réussite du projet<br>d’entreprise, dans le cadre d’une transition juste. Le déploiement de la stratégie de|
|CT - MT - LT||transition de la Compagnie en une compagnie multi-énergies intégrée nécessite|
|||d’accompagner les collaborateurs dans leur montée en compétence et de créer des|
|||passerelles entre les métiers actuels et les métiers de l’électricité et notamment des|
|||énergies renouvelables pour disposer des compétences clés au rythme de la transition|
|||(se reporter au point 5.2.3.1 (SBM-3 - S1)).|
|Accès aux financements pour le|Risque|La rentabilité de TotalEnergies et sa capacité à financer la transition énergétique|
|développement des activités pétrolières et||dépendent de sa capacité à financer le développement de ses réserves de manière|
|gazières rendu plus difficile du fait des||rentable et en quantité suffisante.|
|politiques climatiques des établissements||Si TotalEnergies ne parvenait pas à développer ses réserves de manière rentable, en|
|financiers||quantité suffisante et dans le respect de son ambition en matière climatique, sa situation|
|**Compagnie**||financière, ses résultats opérationnels et ses flux de trésorerie pourraient en être<br>significativement affectés.|
|MT - LT||La Compagnie est également exposée à un risque d’accès plus difficile aux ressources|
```

**[S5] Schneider Electric | pages 134** (`Schneider_Electric-2025-00450`)

```text
||les entreprises qui ralentissent le|le cadre du scénario_« Réchauffement_|produits, en améliorant son efficacité|
||rythme de leur transition, elles créent|_inférieur à 2_ _°C »_ du NGFS (basé sur le|et son profil d’émissions, et adapter|
||également des opportunités pour les<br>entreprises qui sont engagées dans la<br>transition vers une économie bas<br>carbone.<br>Schneider Electric anticipe les impacts<br>financiers potentiels des coûts à venir|scénario SSP1-2.6), les politiques<br>publiques, les responsabilités<br>juridiques et les atteintes à la réputation<br>constituent les principaux risques de<br>transition, tandis que les risques<br>associés aux évolutions technologiques<br>et aux évolutions du marché restent|le portefeuille d’offres pour répondre<br>à la demande croissante de produits<br>et services sobres en carbone ;<br>• piloter la transition vers une<br>économie durable au sein de la<br>chaîne de valeur de Schneider|
||des émissions de carbone, en réduisant|faibles à ce stade.|Electric, en réduisant les risques liés|
||l’empreinte de ses opérations et de sa||à l’inaction ;|
```

**[S6] TotalEnergies | pages 130, 131** (`TotalEnergies-2025-00632`)

```text
|HSE : risque d’accident majeur ou d’atteinte aux tiers et à l’environnement|**3**|
|Développement des projets majeurs|**3**|
|Intégration des acquisitions stratégiques|**3**|
|Gestion de la chaîne d’approvisionnement|**3**|
|Exposition aux partenariats|**2**|
|**Innovation**||
|Évolution des technologies, transformation digitale et intelligence artificielle|**3**|
Risques et contrôle
Facteurs de risque
3
3.1.1
Transition énergétique
Rythme de déploiement de la transition énergétique, évolution de la demande
TotalEnergies est exposée à la mise en œuvre de la transition énergétique notamment par les États et à l’évolution
de la demande
Niveau National (dites « NDC »), ce mécanisme devant être également
ouvert aux entités publiques et privées.
La société civile, de nombreuses parties prenantes et les États
encouragent la diminution de la consommation de produits énergétiques
carbonés et la mise en place d’un mix énergétique davantage tourné vers
les énergies bas carbone afin de répondre aux exigences de lutte contre
le dérèglement climatique notamment à raison des objectifs fixés par
chaque État dans le cadre de l’Accord de Paris.
L’évolution du mix énergétique des pays doit cependant se faire à un
rythme qui tienne compte de leurs enjeux de sécurité énergétique, du prix
de l’énergie et des besoins et capacités d’adaptation des divers
consommateurs d’énergie, lesquels attendent des acteurs de l’énergie la
fourniture d’une énergie à la fois abordable en termes de coût et
respectueuse de l’environnement.
Dans ce contexte, les entreprises du secteur de l’énergie sont conduites
```

**[S7] TotalEnergies | pages 314** (`TotalEnergies-2025-01536`)

```text
|CT - MT - LT||La transition énergétique est lancée et la croissance de la production d’électricité|
|||renouvelable à travers le monde amorce la décarbonation de l’énergie. Toutefois, les|
|||trajectoires de demande d’énergie sont encore très éloignées des scénarios|
|||compatibles avec l’Accord de Paris.|
|||La transition énergétique requiert la participation de l’ensemble des parties prenantes,<br>des États régulateurs aux clients finaux en passant par les acteurs industriels.|
|||TotalEnergies déploie une stratégie qui soutient cette transition collective et permettra à|
|||la Compagnie de s’adapter aux différents scénarios susceptibles de se matérialiser en|
|||fonction des évolutions que connaîtront les technologies bas carbone (vitesse de|
|||pénétration, baisse de leur coût) les relations géopolitiques et les échanges|
|||internationaux et le comportement des consommateurs.|
|Difficultés pour disposer des compétences|Risque|TotalEnergies pourrait faire face à des difficultés pour disposer des compétences clés et|
|clés et des talents nécessaires liés aux||des talents nécessaires dans le cadre de sa stratégie de transition.|
|enjeux climatiques||Le maintien de l’employabilité des collaborateurs sur le long terme est l’un des enjeux|
|**Chaine de valeur amontm, Compagnie**||sociaux de la Compagnie et fait partie des facteurs clés de la réussite du projet<br>d’entreprise, dans le cadre d’une transition juste. Le déploiement de la stratégie de|
```

**[S8] Schneider Electric | pages 134** (`Schneider_Electric-2025-00449`)

```text
||coordonnée. Les réglementations en<br>matière de climat peuvent se traduire<br>par des exigences et des frais<br>supplémentaires, ainsi que par des<br>restrictions frappant certains matériaux|scénarios. Cette évaluation est intégrée<br>au cadre de gestion des risques<br>d’entreprise (GRE) de la Société.<br>Selon l’évaluation des risques|long de la chaîne de valeur, en<br>réduisant l’exposition à un<br>mécanisme de tarification du<br>carbone ;|
||et activités. Si elles affectent avant tout|climatiques de Schneider Electric, dans|• accélérer l’écoconception des|
||les entreprises qui ralentissent le|le cadre du scénario_« Réchauffement_|produits, en améliorant son efficacité|
||rythme de leur transition, elles créent|_inférieur à 2_ _°C »_ du NGFS (basé sur le|et son profil d’émissions, et adapter|
```

**[S9] TotalEnergies | pages 315** (`TotalEnergies-2025-01542`)

```text
|en matière de climat, notamment actions de||ainsi que l’évolution constante, anticipée ou non, des cadres juridiques dans les pays|
|tiers visant à influer sur sa stratégie||dans lesquels TotalEnergies exerce ses activités créent une instabilité juridique qui|
|**Compagnie**||augmente le risque de judiciarisation et favorise la multiplication des contentieux<br>nationaux ou transnationaux.|
|CT - MT - LT||Si TotalEnergies n’était pas en mesure d’anticiper ces évolutions ou de s’y conformer à|
|||temps dans un ou plusieurs pays dans lesquels elle exerce ses activités, TotalEnergies|
|||pourrait devoir faire face à une multiplication des contentieux, être contrainte de modifier|
|||et/ou cesser certaines de ses activités, ce qui pourrait conduire à dégrader la rentabilité|
|||de certains projets et avoir un impact défavorable sur sa situation financière et sa|
|||réputation.|
|||TotalEnergies est engagée dans une stratégie de transition équilibrée au bénéfice de la|
|||transition énergétique. Elle rend compte de manière transparente de ses progrès dans|
|||ce domaine. Elle développe une démarche de dialogue avec l’ensemble de ses parties|
|||prenantes internes et externes qu’elle considère essentielle pour la conduite|
|||responsable de ses activités et de la prise en compte des enjeux long terme des risques|
|||de transition dans sa stratégie.|
```

**[S10] TotalEnergies | pages 24, 25** (`TotalEnergies-2025-00075`)

```text
|Col1|Col2|Risques de transition|Col4|Col5|Col6|Risques physiques|Col8|
|---|---|---|---|---|---|---|---|
||Risques||Risques|Risques||||
||réglementaires|Risques|de|de||Risques|Risques|
||et juridiques|technologiques|marché|réputation||aigus|chroniques|
|Rythme de déploiement de la transition énergétique, évolution<br>de la demande|Oui|Oui|Oui|||||
|Risque d’actions judiciaires et évolution de la règlementation|Oui|||||||
|Financement des réserves de pétrole et de gaz|Oui||Oui|||||
|Risques opérationnels liés aux effets du changement<br>climatique et des événements extrêmes|Oui|Oui||||Oui|Oui|
|Risque de réputation||||Oui||||
|Gestion des talents et transition de la Compagnie||Oui|Oui|||||
Présentation de la Compagnie – Rapport intégré
Notre stratégie de transition
1
Nous identifions une évolution potentielle limitée des risques physiques
liés au changement climatique d’ici à 2050.
Suite à l’évaluation de l’exposition de nos sites en opération aux aléas
climatiques, nous menons lorsque cela est nécessaire des études
complémentaires afin que leurs conséquences n’affectent ni l’intégrité
```

</details>

**Preuves de référence** (pages du PDF) :

- t-tte-16#1 : p314 (fait texte : voir la page)
- t-tte-16#2 : p314 (fait texte : voir la page)
- t-tte-16#3 : p314 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-tte-16#1] (requis) Risque de dégradation de la rentabilité et de perte de chiffre d'affaires — période : 2025 ; périmètre : TotalEnergies → **correct**, contexte : oui — La réponse mentionne explicitement la dégradation de la rentabilité et la perte de chiffre d'affaires comme risques pour TotalEnergies.
- [ ] oui [ ] non — [t-tte-16#2] (requis) Risque de perte du droit d'opérer — période : 2025 ; périmètre : TotalEnergies → **correct**, contexte : oui — La réponse mentionne explicitement la perte de droit à opérer comme risque pour TotalEnergies.
- [ ] oui [ ] non — [t-tte-16#3] (requis) Risque de difficultés accrues de financement ou d'atteinte à la valeur actionnariale — période : 2025 ; périmètre : TotalEnergies → **correct**, contexte : oui — La réponse mentionne explicitement les difficultés accrues de financement et l'atteinte à la valeur actionnariale pour TotalEnergies.
- [ ] oui [ ] non — affirmation supplémentaire « Pour Schneider Electric, les réglementations en matière de climat affectent en premier lieu les entreprises qui ralentissent le rythme de leur transition, tout en créant des opportunités pour celles engagées dans la transition vers une économie bas carbone. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Une capacité d'adaptation insuffisante au rythme de déploiement de la transition énergétique pourrait affecter les perspectives de TotalEnergies comme sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les réglementations en matière de climat affectent avant tout les entreprises qui ralentissent le rythme de leur transition. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les entreprises qui ralentissent le rythme de leur transition créent également des opportunités pour les entreprises qui sont engagées dans la transition vers une économie bas carbone. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Une capacité d'adaptation insuffisante au rythme de déploiement de la transition énergétique pourrait affecter les perspectives de TotalEnergies comme sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Les réglementations en matière de climat affectent avant tout les entreprises qui ralentissent le rythme de leur transition. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S8] → utile
- [ ] oui [ ] non — affirmation 3 « Les entreprises qui ralentissent le rythme de leur transition créent également des opportunités pour les entreprises qui sont engagées dans la transition vers une économie bas carbone. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S5] → utile

## 14. t-lvmh-03 (fait faux ou affirmation fausse, LVMH)

**Question** : Chez LVMH, qu'est-ce que Moët Hennessy s'est engagé à faire d'ici 2026 pour éviter que l'alcool ne touche les mineurs ?

**Statut** `answer`. **Réponse** : D'ici 2026, Moët Hennessy s'est engagé à ce que 100 % de ses nouvelles étiquettes soient conformes (hors marchés domestiques) en incluant un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs, à former 100 % de ses collaborateurs au module de formation digitale, et à faire en sorte qu'aucune publicité ne cible un public mineur.

1. Atteindre 100 % des nouvelles étiquettes conformes en 2026 (hors marchés domestiques) [sources : S1]
2. 100 % des employés formés au module de formation digitale d’ici à 2026 [sources : S1]
3. En 2026, 100 %* des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs (* Hors marchés domestiques) [sources : S6]
4. En 2026, aucune publicité de Moët Hennessy ne cible de public mineur [sources : S6]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 183** (`LVMH-2025-00767`)

```text
Objectifs de Moët Hennessy concernant les impacts
potentiellement négatifs liés à la consommation
nocive d’alcool et à sa promotion
• Atteindre 100 % des nouvelles étiquettes conformes en 2026
(hors marchés domestiques, pour lesquels la mise en œuvre
est prévue pour 2027).
• 100 % des employés formés au module de formation digitale
d’ici à 2026.
• Maintenir le soutien aux organisations de prévention et
contribuer à la mise en place de campagnes de sensibilisation
en partenariat avec des organisations locales.
Soutenir des organisations dédiées à la promotion de
la modération et d’une consommation responsable d’alcool
Actions des Maisons hôtelières du Groupe
pour prévenir les risques à l’accès à des contenus
inappropriés à un public mineur
Moët Hennessy s’est associé à l’International Alliance for Responsible
Drinking (IARD) en octobre 2021, rejoignant ainsi les leaders
mondiaux du secteur des boissons alcoolisées dans un effort
collaboratif pour lutter contre la consommation nocive et
encourager des pratiques de consommation responsables.
Dans le cadre de nos activités d’Hôtellerie et de Restauration,
nous veillons à ce que les mineurs ne soient pas exposés à
la diffusion de contenus inappropriés, et toutes les mesures
nécessaires sont rigoureusement mises en place afin de garantir
leur protection.
Moët Hennessy s’engage à respecter les standards IARD en
matière d’information consommateur, de marketing digital
et d’influence (voir ci‑dessous §4.5.1 Politiques et actions
concernant la promotion de Vins et Spiritueux) et à collaborer
avec ses pairs pour faire progresser cet agenda essentiel.
4.3.2
Prévenir les comportements à risque
Politique pour maîtriser l’atteinte potentielle à la santé
```

**[S2] LVMH | pages 187** (`LVMH-2025-00784`)

```text
la promotion de vins et spiritueux
Le Code de Moët Hennessy vise à garantir que toutes les activités
de marketing et de communication liées à ses vins et spiritueux
sont menées de manière éthique et responsable. Cela s’applique
à toutes les communications internes et externes, y compris le
marketing digital, d’influence et les partenariats sportifs. Les
principes clés comprennent : la prévention de la consommation
d’alcool chez les mineurs, la promotion d’une consommation
responsable, l’évitement des comportements inappropriés ou
dangereux et le respect des sensibilités culturelles. Le Code
contient des règles spécifiques pour le marketing digital et
le marketing d’influence, visant à garantir la transparence de
ses activités, que celles‑ci ne soient jamais dirigées vers un
public mineur et que tout contenu partagé soit en ligne avec
les engagements du groupe en la matière. La prochaine révision
du Code aura lieu en 2026.
Les métriques de Moët Hennessy concernant les impacts
potentiellement négatifs liés à la consommation nocive d’alcool
et à sa promotion sont décrites plus haut, dans le paragraphe 4.3.1.
Former systématiquement les collaborateurs concernés
Un module de e‑learning et des guidelines ont été développés
et mis à disposition des équipes marketing et communication.
Il est obligatoire, pour chaque collaborateur de ces équipes,
de réaliser la formation.
En octobre 2025, 70 % des collaborateurs permanents étaient
formés.
Objectifs de Moët Hennessy concernant la promotion
de vins et spiritueux
• mettre à jour le Code de Marketing et Communication
responsable tous les 4 à 5 ans pour intégrer les meilleures
pratiques et les évolutions du secteur ;
• 100 % des collaborateurs permanents, dans les équipes marketing
et communication, formés d’ici à 2027 ;
```

**[S3] LVMH | pages 182** (`LVMH-2025-00763`)

```text
suivi de leur éco- conception (voir section Environnement,
§6.1.2 Actions et ressources mobilisées) ainsi que de consolidation
d’information liées à la traçabilité. LVMH s’est fixé l’objectif que
tous ses produits (Vins et Spiritueux, Mode et Maroquinerie,
Parfums et Cosmétiques, Montres et Joaillerie) soient dotés d’un
système d’information en 2026. Les informations sont partagées
au consommateur sur les sites internet des Maisons, via un QR
code ou directement sur étiquette. En 2025, ce sont déjà plus de
45 000 références (31 000 en 2024) des Maisons du Groupe qui
bénéficient d’un système d’information.
4.3
Promouvoir une consommation responsable et prévenir les comportements à risque
4.3.1
Promouvoir une consommation responsable
Hennessy adopte une position ferme contre la consommation
d’alcool chez les mineurs et les femmes enceintes.
Moët Hennessy occupe une position de leader mondial dans
l’univers des vins et spiritueux de luxe, incarnée par des Maisons
emblématiques et façonne des expériences, pensées pour des
dégustations responsables.
La politique de consommation responsable repose sur les principes
suivants : informer les consommateurs pour permettre des choix
responsables, sensibiliser les collaborateurs et partenaires aux
risques liés à la consommation nocive d’alcool, soutenir des
organisations dédiées à la promotion de la modération et d’une
consommation responsable d’alcool et adopter les plus hauts
standards en matière de publicité responsable (voir ci‑dessous
§4.5.1 Politiques et actions concernant la promotion de vins et
spiritueux).
Moët Hennessy accorde une importance primordiale à la prévention
des risques liés à la consommation nocive d’alcool. Ses priorités
incluent la lutte contre la consommation d’alcool chez les
```

**[S4] LVMH | pages 186, 187** (`LVMH-2025-00782`)

```text
référence aux Maisons du groupe LVMH et le déploiement des
différentes politiques est ensuite propre à chaque Maison.
4.5.1
Politiques et actions concernant
la promotion de vins et spiritueux
2. L’adoption de nouveaux récits pour les marques et les produits,
mettant en avant des modes de vie et des comportements
durables dans les communications commerciales. Cela inclut
également des narratifs de sensibilisation au développement
durable, en capitalisant sur les programmes spécifiques de
chaque Maison.
Chez Moët Hennessy, les pratiques de marketing sont guidées par
un souci constant de responsabilité et d’éthique et s’engagent à
respecter son code interne de publicité responsable partout dans
le monde, en accord avec les législations nationales en vigueur.
184
Document d’enregistrement universel 2025
Rapport de durabilité
Social
Auditer ses engagements
Moët Hennessy a développé il y a plus de quinze ans un
Code de Marketing & Communication responsable. Ce Code
d’autoréglementation est régulièrement mis à jour, permettant
ainsi de prendre en compte les nouvelles pratiques marketing
et un alignement avec les engagements du reste de l’industrie à
travers l’International Alliance for Responsible Drinking (IARD). Moët
Hennessy est également membre du Pacte sur le Marketing
Responsable de la World Federation of Advertisers, un standard du
secteur visant à prévenir l’exposition des mineurs au marketing
des boissons alcoolisées.
En 2024, Moët Hennessy a renforcé son engagement en matière
de publicité responsable en lançant plusieurs initiatives clés :
• intégration de la conformité au Code de Marketing et
Communication Responsable dans le référentiel Audit de
l’entreprise ;
• audit externe global visant à garantir la conformité de son
marketing digital (toutes plateformes) à ses engagements.
```

**[S5] LVMH | pages 182, 183** (`LVMH-2025-00765`)

```text
envers ses consommateurs. Pour leur permettre de faire des
choix responsables, Moët Hennessy a commencé à fournir
volontairement des informations sur tous ses vins et spiritueux :
teneur en alcool, valeurs nutritionnelles et recommandations
pour une consommation responsable. Ces recommandations,
rappelant l’importance d’éviter la consommation d’alcool pour
les femmes enceintes, les mineurs et avant de prendre le volant,
sont clairement affichées grâce à des logos ou de messages
explicites. L’ensemble de ces informations est fourni sur les
contre-étiquettes, ou en ligne via un QR code directement
accessible sur les bouteilles.
Moët Hennessy est convaincu que, pour offrir des expériences
de dégustation exceptionnelles, il est de son devoir d’aider ses
consommateurs adultes à faire des choix responsables concernant
ses vins et spiritueux. Moët Hennessy est également conscient
que dans certaines situations, et pour certains individus, il est
préférable de ne pas boire d’alcool du tout. En ce sens, Moët
Cet engagement se déploie progressivement, débutant au sein
de l’Union européenne pour s’étendre à l’échelle mondiale, en
tenant compte des spécificités des réglementations locales. En cas
de conflit entre le présent Code et d’autres normes existantes au
niveau national, la directive la plus stricte doit être suivie.
180
Document d’enregistrement universel 2025
Rapport de durabilité
Social
Sensibiliser les collaborateurs et partenaires
aux risques liés à la consommation nocive d’alcool
Métriques de Moët Hennessy concernant les impacts
potentiellement négatifs liés à la consommation
nocive d’alcool et à sa promotion
La modération et la dégustation responsable sont au cœur de
la culture. Moët Hennessy sensibilise, forme et encourage ses
collaborateurs à incarner les principes d’une consommation
```

**[S6] LVMH | pages 56** (`LVMH-2025-00195`)

```text
|Santé liée à la consommation nocive<br>d’alcool (adultes/mineurs) (–)|Vins et<br>Spiritueux|Moët Hennessy<br>— En 2025, 100 % des collaborateurs sensibilisés aux risques liés<br>à la consommation nocive d’alcool<br>— En 2026, 100 %* des étiquettes comprendront un logo ou message<br>visant à prévenir la vente et la consommation d’alcool aux mineurs<br>— En 2026, 100 % des collaborateurs permanents des équipes marketing<br>et communication, formés au Code de publicité<br>responsable de Moët Hennessy<br>* Hors marchés domestiques|
|---|---|---|
|Accès à des produits inappropriés<br>à un public mineur (–)|Vins et<br>Spiritueux,<br>Autres activités|/|
|Santé des enfants et adolescents<br>par l’utilisation de produits cosmétiques<br>à un jeune âge (–)|Parfums et<br>Cosmétiques,<br>Distribution<br>sélective|**Moët Hennessy**<br>—	 En 2026, 100 %* des étiquettes comprendront un logo ou message<br>à prévenir la vente et la consommation d’alcool aux mineurs<br>—	 En 2026, aucune publicité de Moët Hennessy ne cible de public mineur<br>_* Hors marchés domestiques_|
```

**[S7] LVMH | pages 182** (`LVMH-2025-00764`)

```text
standards en matière de publicité responsable (voir ci‑dessous
§4.5.1 Politiques et actions concernant la promotion de vins et
spiritueux).
Moët Hennessy accorde une importance primordiale à la prévention
des risques liés à la consommation nocive d’alcool. Ses priorités
incluent la lutte contre la consommation d’alcool chez les
mineurs, la sensibilisation des femmes enceintes, la prévention
de la consommation avant de conduire et la lutte contre l’abus
d’alcool.
Actions de Moët Hennessy concernant les impacts
potentiellement négatifs liés à la consommation
nocive d’alcool et à sa promotion
Informer les consommateurs pour permettre
des choix responsables
Moët Hennessy promeut auprès de ses collaborateurs comme
de ses consommateurs une culture de modération et de choix
éclairés. Dans cette optique, Moët Hennessy s’appuie sur les
repères de consommation à moindre risque établis par les
autorités compétentes dans les différents pays où il opère.
Politique de Moët Hennessy concernant les impacts
potentiellement négatifs liés à la consommation
nocive d’alcool et à sa promotion
Moët Hennessy s’inscrit dans la stratégie de l’Organisation
Mondiale de la Santé (OMS) visant à réduire de 20 % la
consommation nocive d’alcool d’ici à 2030. Pour contribuer à
cet objectif, Moët Hennessy prend des engagements et met en
place des actions en ligne avec les recommandations de l’OMS
et des Nations Unies.
Moët Hennessy est engagé dans une démarche de transparence
envers ses consommateurs. Pour leur permettre de faire des
choix responsables, Moët Hennessy a commencé à fournir
volontairement des informations sur tous ses vins et spiritueux :
teneur en alcool, valeurs nutritionnelles et recommandations
pour une consommation responsable. Ces recommandations,
```

**[S8] LVMH | pages 187** (`LVMH-2025-00783`)

```text
de publicité responsable en lançant plusieurs initiatives clés :
• intégration de la conformité au Code de Marketing et
Communication Responsable dans le référentiel Audit de
l’entreprise ;
• audit externe global visant à garantir la conformité de son
marketing digital (toutes plateformes) à ses engagements.
En 2024, les résultats ont dépassé 95 %. Le prochain audit se
déroulera en 2026.
La politique de marketing responsable repose sur les principes
suivants : s’engager dans une démarche d’autoréglementation,
former systématiquement les collaborateurs concernés, auditer
ses engagements et organiser des événements responsables.
Moët Hennessy explore également la possibilité d’auditer ses
engagements en matière de marketing d’influence pour les
prochaines années.
S’engager dans une démarche d’autoréglementation
Organisation d’événements responsables
En 2024, Moët Hennessy a développé un guide de « 10 règles d’or »
pour la conception d’événements et d’expériences responsables.
L’objectif est de garantir que tous les événements internes et
externes, gérés directement par ses équipes, soient mémorables
tout en promouvant une consommation responsable. Les principes
clés comprennent la mise à disposition de boissons sans alcool
et de nourriture, la prévention de la consommation chez les
mineurs, la promotion d’un service d’alcool responsable, et
l’anticipation de solutions de transport.
Métriques de Moët Hennessy concernant
la promotion de vins et spiritueux
Le Code de Moët Hennessy vise à garantir que toutes les activités
de marketing et de communication liées à ses vins et spiritueux
sont menées de manière éthique et responsable. Cela s’applique
à toutes les communications internes et externes, y compris le
```

**[S9] LVMH | pages 56, 57** (`LVMH-2025-00196`)

```text
|Santé des enfants et adolescents<br>par l’utilisation de produits cosmétiques<br>à un jeune âge (–)|Parfums et<br>Cosmétiques,<br>Distribution<br>sélective|**Moët Hennessy**<br>—	 En 2026, 100 %* des étiquettes comprendront un logo ou message<br>à prévenir la vente et la consommation d’alcool aux mineurs<br>—	 En 2026, aucune publicité de Moët Hennessy ne cible de public mineur<br>_* Hors marchés domestiques_|
|Atteinte potentielle à la santé<br>des consommateurs et à l’utilisation<br>de substances préoccupantes ou<br>extrêmement préoccupantes dans<br>les produits cosmétiques (–)|Parfums et<br>Cosmétiques|/|
|Diffusion de stéréotypes au sein<br>de la société par le biais de pratiques<br>publicitaires et de communication (–)|Mode et<br>Maroquinerie,<br>Parfums et<br>Cosmétiques,<br>Montres<br>et Joaillerie|/|
Rapport de durabilité
Informations générales
Mise en relief des politiques en lien avec les impacts, risques et opportunités
en Maisons, ainsi que sur une direction exclusivement dédiée au
Devoir de vigilance, qui rend également régulièrement compte
de son action auprès du Comité durabilité et gouvernance du
Conseil d’administration du Groupe.
Les stratégies LVMH et les plans d’action qui y sont associés
contribuent pleinement à la démarche de vigilance du Groupe
à travers laquelle LVMH veille à identifier, prévenir et atténuer
```

**[S10] LVMH | pages 183** (`LVMH-2025-00766`)

```text
Métriques de Moët Hennessy concernant les impacts
potentiellement négatifs liés à la consommation
nocive d’alcool et à sa promotion
La modération et la dégustation responsable sont au cœur de
la culture. Moët Hennessy sensibilise, forme et encourage ses
collaborateurs à incarner les principes d’une consommation
éclairée, faisant d’eux des ambassadeurs de son engagement.
Des programmes de formation dédiés et des initiatives de
sensibilisation sont déployés pour l’ensemble de ses équipes.
Le e‑learning consommation responsable concerne tous les salariés
de Moët Hennessy. Pour les équipes non connectées en Maisons
(vignobles, production), une version du e‑learning a été créée
en format présentiel. Le suivi du taux de certification est fait via
l’outil de formation numérique. Le taux de certification à fin
décembre est de 88 %.
Mis à jour en 2023, le module de sensibilisation aux risques liés à
la consommation nocive d’alcool est obligatoire pour l’ensemble
des collaborateurs, partout dans le monde. En septembre 2025,
74 % des effectifs étaient formés. Moët Hennessy vise 100 %
pour 2026, avec pour mission principale de faciliter l’accès à
cette formation digitale aux populations n’ayant pas accès à des
ordinateurs.
En 2025, à titre d’illustration, Moët Hennessy a organisé des
actions de sensibilisation aux addictions pour ses équipes du
siège à Paris. 90 collaborateurs ont bénéficié d’un atelier de
sensibilisation aux addictions lors du Health & Safety Day.
Objectifs de Moët Hennessy concernant les impacts
potentiellement négatifs liés à la consommation
nocive d’alcool et à sa promotion
• Atteindre 100 % des nouvelles étiquettes conformes en 2026
(hors marchés domestiques, pour lesquels la mise en œuvre
est prévue pour 2027).
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-03#1 : p56 (fait texte : voir la page)
- t-lvmh-03#2 : p56 (fait texte : voir la page)
- t-lvmh-03#3 : p56 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-lvmh-03#1] (requis) 100 % des étiquettes, hors marchés domestiques, porteront un logo ou message contre la vente et la consommation d'alcool aux mineurs — période : 2026 ; périmètre : Moët Hennessy → **correct**, contexte : oui — La réponse mentionne bien l'engagement de 100 % des nouvelles étiquettes conformes d'ici 2026 (hors marchés domestiques) avec un logo ou message de prévention.
- [ ] oui [ ] non — [t-lvmh-03#2] (requis) Aucune publicité de Moët Hennessy ne ciblera un public mineur — période : 2026 ; périmètre : Moët Hennessy → **correct**, contexte : oui — La réponse indique explicitement l'engagement qu'aucune publicité ne cible un public mineur d'ici 2026.
- [ ] oui [ ] non — [t-lvmh-03#3] (optionnel) 100 % des collaborateurs permanents marketing et communication formés au Code de publicité responsable — période : 2026 ; périmètre : Moët Hennessy → **incorrect**, contexte : oui — La réponse affirme que 100 % des collaborateurs seront formés au module digital, alors que le fait de référence (et les extraits) précise qu'il s'agit des collaborateurs permanents des équipes marketing et communication.

### Faithfulness

- [ ] oui [ ] non — « Atteindre 100 % des nouvelles étiquettes conformes en 2026 (hors marchés domestiques). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « 100 % des employés formés au module de formation digitale d’ici à 2026. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2026, 100 % des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d’alcool aux mineurs (hors marchés domestiques). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2026, aucune publicité de Moët Hennessy ne cible de public mineur. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Atteindre 100 % des nouvelles étiquettes conformes en 2026 (hors marchés domestiques) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « 100 % des employés formés au module de formation digitale d’ici à 2026 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « En 2026, 100 %* des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs (* Hors marchés domestiques) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S6] → utile
- [ ] oui [ ] non — affirmation 4 « En 2026, aucune publicité de Moët Hennessy ne cible de public mineur » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S6] → utile

## 15. t-tte-04 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Comment les provisions de TotalEnergies pour la remise en état des sites ont-elles évolué entre fin 2024 et fin 2025 ?

**Statut** `answer`. **Réponse** : Les provisions pour restitution des sites de TotalEnergies sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024, puis à 17 322 millions de dollars au 31 décembre 2025. Pour l'exercice 2025, les provisions pour restitution de sites ont enregistré des dotations de 589 millions de dollars et des reprises de (612) millions de dollars.

1. Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars, pour s'établir à 19 872 millions de dollars au 31 décembre 2024. [sources : S2]
2. Au 31 décembre 2025, le total des provisions pour restitution des sites s'élève à 17 322 millions de dollars, contre 19 872 millions de dollars au 1er janvier 2025. [sources : S2]
3. Pour l'exercice 2025, les provisions pour restitution de sites enregistrent des dotations de 589 millions de dollars. [sources : S2]
4. Pour l'exercice 2025, les provisions pour restitution de sites enregistrent des reprises de (612) millions de dollars. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 463** (`TotalEnergies-2025-02361`)

```text
dépréciations et provisions enregistrées en 2022 au titre du conflit russo-
ukrainien s’est élevé à (14 756) millions de dollars dans le résultat net
part TotalEnergies.
Le taux d’actualisation retenu dans le cadre de l’évaluation des
provisions pour restitutions des sites s’élève à 5% en 2025, comme
en 2024 et 2023, (les dépenses étant estimées en monnaie courante
avec un taux d’inflation de 2% en 2025, 2024 et 2023).
Au titre des participations de TotalEnergies dans Novatek et
Arctic LNG 2, la méthode de comptabilisation et d’évaluation reste
inchangée au 31 décembre 2025 en l’absence d’événement nouveau :
les critères d’influence notable n’étant pas remplis au sens de la norme
IAS 28 « Participations dans des entreprises associées et des
coentreprises », les participations de 19,4% détenue par TotalEnergies
dans Novatek et de 10% dans Arctic LNG 2 ne sont plus mises en
équivalence dans les comptes de la Compagnie depuis la fin du
4e trimestre 2022 et la fin du 4e trimestre 2023 respectivement.
Dans l’amont, en application de ses procédures internes, TotalEnergies
revoit régulièrement et actif par actif l’estimation de ses coûts futurs de
restitution des sites, ainsi que la date à laquelle ces travaux seront
effectués. La Compagnie s’est assurée de la cohérence des dates
utilisées pour ces travaux de restitution des sites, des dates utilisées
dans le calcul des amortissements des actifs amont avec celles prévues
dans les contrats au titre des fins de licence et pour la fin de production
dans les prévisions de flux de trésorerie utilisées pour les tests de
```

**[S2] TotalEnergies | pages 509** (`TotalEnergies-2025-02563`)

```text
d’environ 41 millions de dollars sur le résultat net des années suivantes.
Une diminution de 0,5 point de ce taux conduirait à une augmentation
des provisions pour restitution des sites de 770 millions de dollars, avec
Les variations des provisions pour restitution des sites s’analysent comme suit :
(a) Dont (2 754) millions de dollars correspondant à l’impact des reclassements en « Passifs destinés à être cédés ou échangés ».
TotalEnergies — Document d’enregistrement universel 2025 509
|Col1|Au|Col3|Col4|Effets de|Col6|Au|
|---|---|---|---|---|---|---|
|Exercice_(en millions de dollars)_|1er janvier|Dotations|Reprises|change|Autres|31 décembre|
|**2025**|**19 872**|**1 492**|**(1 346)**|**683**|**(3 379)**|**17 322**|
|_dont provisions pour risques financiers_||_43_|_(24)_||||
|_dont provisions pour restitution de sites_||_589_|_(612)_||||
|_dont provisions pour protection de l’environnement_||_22_|_(120)_||||
|_dont provisions pour plans sociaux et restructurations_||_35_|_(40)_||||
|**2024**|**21 257**|**1 056**|**(1 538)**|**(419)**|**(484)**|**19 872**|
```

**[S3] TotalEnergies | pages 463, 464** (`TotalEnergies-2025-02362`)

```text
utilisées pour ces travaux de restitution des sites, des dates utilisées
dans le calcul des amortissements des actifs amont avec celles prévues
dans les contrats au titre des fins de licence et pour la fin de production
dans les prévisions de flux de trésorerie utilisées pour les tests de
dépréciation. Les actifs et passifs de restitution des sites comptabilisés
selon ces règles décrites dans la note 12.1 « Provisions et autres passifs
non courants » sont ajustés en conséquence.
La Compagnie s’est assurée par ailleurs de l’absence de dépréciation à
comptabiliser sur Yamal LNG au 31 décembre 2025, en testant la valeur
de sa participation mise en équivalence qui s’élève à 5 835 millions de
dollars.
La Compagnie continuera à réviser régulièrement ses estimations tant
sur les coûts que sur la maturité des engagements et prendra en compte
dans le futur tout impact significatif qui pourrait résulter de l’évolution de
ces paramètres.
L’effet des provisions pour restitution des sites sur les états financiers de
TotalEnergies et les calculs de sensibilité associés sont détaillés dans la
note 12.1 « Provisions et autres passifs non courants ». Un échéancier
En fonction de l’évolution du conflit russo-ukrainien et des mesures que
les autorités européennes et américaines pourraient être amenées à
prendre, notamment en matière de sanctions, les activités de
TotalEnergies en Russie, notamment celles relatives à l’actif Yamal LNG
pourraient s’en trouver affectées à l’avenir avec un impact possible sur
tout ou partie de la valeur d’équivalence de sa participation.
TotalEnergies — Document d’enregistrement universel 2025 463
Comptes consolidés
```

**[S4] TotalEnergies | pages 114** (`TotalEnergies-2025-00549`)

```text
activités pétrochimiques sont, en grande majorité, intégrées avec les
activités de raffinage permettant ainsi de maximiser les synergies.
Au 31 décembre 2025, la capacité pétrochimique globale de
TotalEnergies (oléfines, aromatiques et polymères) s’est établie à
21 330 kt comme en 2024 et contre 22 165 kt à fin 2023. La baisse de la
capacité en 2024 était due à la cession de Lavéra (France).
Pour les principaux sites du Raffinage-Chimie à fin 2025, se reporter au
point 1.6.3 du chapitre 1.
(comme à fin 2024 contre 16 à fin 2023) situées en Europe, aux États-
Unis, au Moyen-Orient et en Asie, dont 8 opérées par des sociétés de
TotalEnergies incluant 2 bioraffineries en France (La Mède et celle en
cours de conversion de Grandpuits). Au 31 décembre 2025, la capacité
de raffinage de TotalEnergies s’est établie à 1 761 kb/j, stable par rapport
à fin 2024 et contre 1 792 kb/j fin 2023. La baisse de la capacité en 2024
était due à la cession de la participation minoritaire de 36,36%, détenue
par TotalEnergies Marketing South Africa, dans la raffinerie Natref
(National Petroleum Refiners of South Africa) et à la cession de la
participation minoritaire de 20,35%, détenue par TotalEnergies Marketing
Côte d’Ivoire, dans la raffinerie SIR (Société Ivoirienne de Raffinage).
Les activités de pétrochimie sont situées en Europe, aux États-Unis, au
Qatar, en Corée du Sud et en Arabie Saoudite. Reliées par des pipelines
```

**[S5] TotalEnergies | pages 623, 624** (`TotalEnergies-2025-03138`)

```text
l’offre et la demande sur le marché, les volumes de production prévus et
les évolutions liées au changement climatique et à la transition
énergétique. Les estimations et hypothèses, utilisées par la Direction
générale, sont déterminées au sein de services internes spécialisés tout
en tenant compte des conditions économiques et des analyses d’experts
externes.
Les autres immobilisations financières sont inscrites pour leur valeur
d’entrée dans le patrimoine. Elles sont dépréciées si la valeur vénale de
l’actif est inférieure à la valeur nette comptable.
TotalEnergies — Document d’enregistrement universel 2025 623
|Constructions|20-30 ans|
|---|---|
|Mobilier, agencements|5-10 ans|
|Matériel de transport|2-5 ans|
|Matériel et mobilier de bureau|5-10 ans|
|Matériel informatique|3-5 ans|
Comptes sociaux de TotalEnergies SE
Immobilisations incorporelles et corporelles
10
Note 2
Immobilisations incorporelles et corporelles
(a) Les amortissements des succursales liés à l’activité commerciale sont comptabilisés en coût d’achat des marchandises vendues.
(b) Au 31 décembre 2024, les valeurs brutes et les amortissements et provisions s’élevaient respectivement à 1 352 millions d’euros et 1 065 millions d’euros.
Note 3
Titres de participation et créances rattachées
3.1
Variation des titres et créances rattachées
(a) La variation des titres de participation au 31 décembre 2025 s’explique essentiellement par des opérations de réorganisations patrimoniales de sociétés de la compagnie TotalEnergies.
```

**[S6] TotalEnergies | pages 275** (`TotalEnergies-2025-01346`)

```text
(b) La taille des cercles est proportionnelle au nombre de réponses dans l’intervalle considéré.
plans d’action en place (96%) et se sont fixé des objectifs (70%). Leur
évaluation de l’atteinte des objectifs à fin 2025 figure dans le tableau ;
l’optimisation de la consommation d’énergie (KPI 2), l’engagement des
collaborateurs (KPI 5) et leur formation (KPI 6) sont les KPIs considérés
comme les plus avancés à l’issue des 3 ans. Les entités se sont
approprié les rituels : le Sustainab’ALL moment est par exemple pratiqué
par 83% d’entre elles et 93% ont célébré le Sustainab’ALL day.
L’ambition de TotalEnergies d’être l’un des acteurs majeurs de la
transition énergétique appelle une mobilisation de ses 100 000
collaborateurs. Plus de 27 000 d’entre eux ont participé en 2022 à
l’élaboration de 10 objectifs et indicateurs en lien avec les Objectifs de
Développement Durable des Nations unies (ODD). En 2023 chaque site,
chaque business unit et chaque filiale de TotalEnergies s’est doté d’un
plan de progrès avec des cibles à atteindre pour 2025. Chaque plan
repose sur des actions en lien direct avec les activités locales de l’entité
concernée.
En 2024, TotalEnergies a lancé son programme « Our 5 Levers for a
Sustainable Change ». Ces 5 leviers sont déployés au plus près de nos
collaborateurs et de nos opérations grâce aux 189 Sustainability Officers
de nos filiales opérées. Ils s’assurent du déploiement des 5 leviers dans
leurs filiales, au travers des plans d’actions, de la formation et de la
```

**[S7] TotalEnergies | pages 103** (`TotalEnergies-2025-00493`)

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

**[S8] TotalEnergies | pages 325** (`TotalEnergies-2025-01598`)

```text
TotalEnergies opère 84 sites matériels pour l’environnement à fin 2025.
Conformément au référentiel One MAESTRO, 100% de ces sites sont
certifiés au standard ISO 14001. Quatre sites nouvellement acquis ont
deux ans pour acquérir la certification et un site est exempté. Au-delà, à
fin 2025, ce sont au total 307 sites opérés par la Compagnie qui sont
certifiés au standard ISO 14001.
extrêmes, ainsi que les risques de stress hydrique et de
renchérissement du foncier.
Aspects spéciﬁques aux ressources hydriques et marines
TotalEnergies a identifié ses sites opérés susceptibles d’avoir des
impacts sur la ressource en eau douce et d’en être dépendants, en
particulier lorsque l’activité concernée est située dans un environnement
hydriquement sensible. L’analyse n’a pas mis en évidence de
dépendance aux ressources marines.
TotalEnergies a examiné les impacts potentiels des activités de ses sites
opérés sur la ressource hydrique qui découlent des pollutions
éventuelles.
S’agissant des dépendances, les sites opérés peuvent être affectés par
la pénurie d’eau dans les zones de stress hydrique, et les autorités
locales pourraient demander au site de réduire son prélèvement d’eau en
cas de sécheresse. En cas de sécheresse grave, un site devrait
interrompre ses activités pendant plusieurs semaines ou plusieurs mois.
Les sites opérés matériels pour la ressource hydrique sont présentés
dans le tableau suivant.
Cette cartographie a été complétée par une analyse détaillée menée
avec une tierce partie, en tenant compte des référentiels (IPBES, SBTN,
TNFD, CSRD...), des préoccupations des parties prenantes, ainsi que
```

**[S9] TotalEnergies | pages 109** (`TotalEnergies-2025-00533`)

```text
2023 ainsi que des systèmes de stockage par batteries de Myrtle et
Danish Field, mis en service entre 2023 et 2024. TotalEnergies a par
ailleurs obtenu des autorisations pour débuter ses activités de négoce
d’électricité sur les marchés américains de PJM et MISO en
plus d’ERCOT, SPP et CAISO où la Compagnie était déjà active.
Marketing de gaz naturel et d’électricité
Europe
Par ailleurs, TotalEnergies a fait le choix d’adhérer aux 13 mesures et
bonnes pratiques définies par la CRE (« Lignes Directrices ») pour une
meilleure transparence et lisibilité des offres proposées aux clients
résidentiels Électricité et Gaz. En s’engageant à les respecter sur
l’ensemble du parcours client, TotalEnergies confirme sa démarche
proactive
d’amélioration
continue
au
bénéfice
de
ses
clients.
TotalEnergies a été déclarée en novembre 2025 en « conformité
complète » par la CRE pour le respect des 6 premières mesures.
Avec un portefeuille à fin 2025 de 5,6 millions de sites clients BtB et BtC
(gaz et électricité) en France, et 8,7 millions de sites clients BtB et BtC
en Europe, 48,8 TWh d’électricité et 89,2 TWh de gaz livrés en 2025, en
Europe, TotalEnergies est devenue un acteur de premier plan dans la
commercialisation de gaz naturel et d’électricité sur le marché résidentiel
et professionnel (segment commercial et industriel).
TotalEnergies commercialise du gaz naturel et de l’électricité, sur les
segments résidentiels et professionnels, en France, au travers de sa
filiale TotalEnergies Electricité et Gaz France (fusion des entités
TotalEnergies Énergie Gaz, TotalEnergies Spring France et Direct
```

**[S10] TotalEnergies | pages 249** (`TotalEnergies-2025-01233`)

```text
• Avec un score de 69,2, TotalEnergies est classée 5e sur
30 entreprises en termes de biodiversité dans le premier Business &
Biodiversity Benchmark de la coalition VBDO (Dutch Association of
Investors for Sustainable Development), publié en novembre 2025.
Ce score place TotalEnergies loin devant ses pairs. La qualité de
nos plans d’action biodiversité est donnée en exemple de bonne
pratique dans le rapport qui accompagne le classement.
À relever par ailleurs :
dans les zones de stress hydrique. Tandis que les prélèvements
augmentent en valeur absolue pour les 11 sites matériels (de
51 Mm3 en 2024 à 53 Mm3 en 2025, principalement en lien avec
la production d’électricité des CCGT de la Compagnie), la
quantité d’eau recyclée ou réutilisée aux bornes de la
Compagnie progresse de 3 points à 14 Mm3.
– Atteinte dès 2024 de 100% de l’objectif de déploiement d’un
Plan d’Action Biodiversité sur l’ensemble des sites matériels
pour l’environnement de la Compagnie, en avance d’une année
par rapport à l’objectif fixé dans le cadre de l’axe 3 de l’ambition
biodiversité de la Compagnie. 2025 confirme la bonne prise en
compte de la biodiversité sur les sites, avec un retour détaillé et
opérationnel sur le déploiement des plans d’action.
– Baisse du nombre (de 24 à 22) de déversements accidentels
supérieurs à 1 baril des sites opérés atteignant l’environnement,
pour un volume total de 23 m3.
• Our 5 levers for a sustainable change : poursuite du déploiement de
ce programme lancé en septembre 2024 destiné à faire évoluer sur
```

</details>

**Preuves de référence** (pages du PDF) :

- t-tte-04#1 : p508 : « …023| |---|---|---|---| |Provisions pour litiges|366|384|476| |Provisions pour protection de l’environnement|544|611|750| |Provisions pour restitution des sites|9 262|11 359|11 585| |Autres provisions non courantes|3 316|3 032|3 588| |_dont cessation d’activité_|_134_|_124_|_228_| |_dont risques financiers sur des sociétés n… » ; p509 : « …|l’actualisation|estimations|des sites|provision|change|Autres|31 décembre| |**2025**||**11 359**|**589**|**309**|**141**|**(612)**|**404**|**(2 928)(a)**<br>**9 262**|**(2 928)(a)**<br>**9 262**| |2024||11 585|568|155|200|(464)|(249)|(436)|11 359| |2023||13 110|524|(1 499)|108|(339)|101|(420)|11 585|… » ; p511 : « …antes après couverture_(note 15)_|2 677|2 677|–|–| |Contrats de location_(note 13.2)_|9 927|1 876|3 782|4 269| |Obligations de restitution des sites_(note 12)_|9 262|504|1 238|7 520| |**Obligations contractuelles au bilan**|**60 819**|**5 057**|**18 117**|**37 645**| |Contrats de location de faible valeur, courte durée ou n… »
- t-tte-04#2 : p508 : « …---|---|---|---| |Provisions pour litiges|366|384|476| |Provisions pour protection de l’environnement|544|611|750| |Provisions pour restitution des sites|9 262|11 359|11 585| |Autres provisions non courantes|3 316|3 032|3 588| |_dont cessation d’activité_|_134_|_124_|_228_| |_dont risques financiers sur des sociétés non cons… » ; p509 : « …on|Reprises de|Eﬀets de||Au| |_(en millions de dollars)_|Au|1er janvier|l’actualisation|estimations|des sites|provision|change|Autres|31 décembre| |**2025**||**11 359**|**589**|**309**|**141**|**(612)**|**404**|**(2 928)(a)**<br>**9 262**|**(2 928)(a)**<br>**9 262**| |2024||11 585|568|155|200|(464)|(249)|(436)|11 359| |2023|… » ; p511 : « …antes après couverture_(note 15)_|3 863|3 863|–|–| |Contrats de location_(note 13.2)_|9 917|2 095|3 893|3 929| |Obligations de restitution des sites_(note 12)_|11 359|524|1 588|9 247| |**Obligations contractuelles au bilan**|**59 823**|**6 482**|**19 431**|**33 910**| |Contrats de location de faible valeur, courte durée ou n… »
- t-tte-04#3 : p508 : « …---|---|---|---| |Provisions pour litiges|366|384|476| |Provisions pour protection de l’environnement|544|611|750| |Provisions pour restitution des sites|9 262|11 359|11 585| |Autres provisions non courantes|3 316|3 032|3 588| |_dont cessation d’activité_|_134_|_124_|_228_| |_dont risques financiers sur des sociétés non cons… » ; p509 : « …on|Reprises de|Eﬀets de||Au| |_(en millions de dollars)_|Au|1er janvier|l’actualisation|estimations|des sites|provision|change|Autres|31 décembre| |**2025**||**11 359**|**589**|**309**|**141**|**(612)**|**404**|**(2 928)(a)**<br>**9 262**|**(2 928)(a)**<br>**9 262**| |2024||11 585|568|155|200|(464)|(249)|(436)|11 359| |2023|… » ; p511 : « …antes après couverture_(note 15)_|3 863|3 863|–|–| |Contrats de location_(note 13.2)_|9 917|2 095|3 893|3 929| |Obligations de restitution des sites_(note 12)_|11 359|524|1 588|9 247| |**Obligations contractuelles au bilan**|**59 823**|**6 482**|**19 431**|**33 910**| |Contrats de location de faible valeur, courte durée ou n… » ; p508 : « …023| |---|---|---|---| |Provisions pour litiges|366|384|476| |Provisions pour protection de l’environnement|544|611|750| |Provisions pour restitution des sites|9 262|11 359|11 585| |Autres provisions non courantes|3 316|3 032|3 588| |_dont cessation d’activité_|_134_|_124_|_228_| |_dont risques financiers sur des sociétés n… » ; p509 : « …|l’actualisation|estimations|des sites|provision|change|Autres|31 décembre| |**2025**||**11 359**|**589**|**309**|**141**|**(612)**|**404**|**(2 928)(a)**<br>**9 262**|**(2 928)(a)**<br>**9 262**| |2024||11 585|568|155|200|(464)|(249)|(436)|11 359| |2023||13 110|524|(1 499)|108|(339)|101|(420)|11 585|… » ; p511 : « …antes après couverture_(note 15)_|2 677|2 677|–|–| |Contrats de location_(note 13.2)_|9 927|1 876|3 782|4 269| |Obligations de restitution des sites_(note 12)_|9 262|504|1 238|7 520| |**Obligations contractuelles au bilan**|**60 819**|**5 057**|**18 117**|**37 645**| |Contrats de location de faible valeur, courte durée ou n… »
- t-tte-04#4 : p508 : « …---|---|---|---| |Provisions pour litiges|366|384|476| |Provisions pour protection de l’environnement|544|611|750| |Provisions pour restitution des sites|9 262|11 359|11 585| |Autres provisions non courantes|3 316|3 032|3 588| |_dont cessation d’activité_|_134_|_124_|_228_| |_dont risques financiers sur des sociétés non cons… » ; p509 : « …on|Reprises de|Eﬀets de||Au| |_(en millions de dollars)_|Au|1er janvier|l’actualisation|estimations|des sites|provision|change|Autres|31 décembre| |**2025**||**11 359**|**589**|**309**|**141**|**(612)**|**404**|**(2 928)(a)**<br>**9 262**|**(2 928)(a)**<br>**9 262**| |2024||11 585|568|155|200|(464)|(249)|(436)|11 359| |2023|… » ; p511 : « …antes après couverture_(note 15)_|3 863|3 863|–|–| |Contrats de location_(note 13.2)_|9 917|2 095|3 893|3 929| |Obligations de restitution des sites_(note 12)_|11 359|524|1 588|9 247| |**Obligations contractuelles au bilan**|**59 823**|**6 482**|**19 431**|**33 910**| |Contrats de location de faible valeur, courte durée ou n… » ; p508 : « …023| |---|---|---|---| |Provisions pour litiges|366|384|476| |Provisions pour protection de l’environnement|544|611|750| |Provisions pour restitution des sites|9 262|11 359|11 585| |Autres provisions non courantes|3 316|3 032|3 588| |_dont cessation d’activité_|_134_|_124_|_228_| |_dont risques financiers sur des sociétés n… » ; p509 : « …|l’actualisation|estimations|des sites|provision|change|Autres|31 décembre| |**2025**||**11 359**|**589**|**309**|**141**|**(612)**|**404**|**(2 928)(a)**<br>**9 262**|**(2 928)(a)**<br>**9 262**| |2024||11 585|568|155|200|(464)|(249)|(436)|11 359| |2023||13 110|524|(1 499)|108|(339)|101|(420)|11 585|… » ; p511 : « …antes après couverture_(note 15)_|2 677|2 677|–|–| |Contrats de location_(note 13.2)_|9 927|1 876|3 782|4 269| |Obligations de restitution des sites_(note 12)_|9 262|504|1 238|7 520| |**Obligations contractuelles au bilan**|**60 819**|**5 057**|**18 117**|**37 645**| |Contrats de location de faible valeur, courte durée ou n… »

### Correctness

- [ ] oui [ ] non — [t-tte-04#1] (requis) Provisions pour restitution des sites au 31/12/2025 — valeur : 9262 M$ — période : 31/12/2025 ; périmètre : provisions non courantes → **incorrect**, contexte : oui — La réponse indique 17 322 millions de dollars au 31 décembre 2025, alors que le fait de référence est 9 262 millions de dollars.
- [ ] oui [ ] non — [t-tte-04#2] (requis) Provisions pour restitution des sites au 31/12/2024 — valeur : 11359 M$ — période : 31/12/2024 ; périmètre : provisions non courantes → **incorrect**, contexte : oui — La réponse indique 19 872 millions de dollars au 31 décembre 2024, alors que le fait de référence est 11 359 millions de dollars.
- [ ] oui [ ] non — [t-tte-04#3] (optionnel) Baisse sur un an — calcul : a - b = 2097 M$ avec a = 11359 M$ (2024), b = 9262 M$ (2025) ; tolérance ±max(1 ; 1%) — période : 2024-2025 ; périmètre : restitution des sites → **incorrect**, contexte : oui — La réponse implique une baisse de 2 550 millions de dollars (19 872 - 17 322), alors que le fait de référence est 2 097 millions de dollars.
- [ ] oui [ ] non — [t-tte-04#4] (optionnel) Cette baisse en pourcentage — calcul : (a - b) / a * 100 = 18,5 % avec a = 11359 M$ (2024), b = 9262 M$ (2025) ; tolérance ±max(0.5 ; 1%) — période : 2024-2025 ; périmètre : restitution des sites → **incorrect**, contexte : oui — La réponse implique une baisse en pourcentage d'environ 12,8 %, alors que le fait de référence est 18,5 %.
- [ ] oui [ ] non — affirmation supplémentaire « Les provisions pour restitution des sites sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Pour l'exercice 2025, les provisions pour restitution de sites ont enregistré des dotations de 589 millions de dollars. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Pour l'exercice 2025, les provisions pour restitution de sites ont enregistré des reprises de (612) millions de dollars. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2024, le total des provisions s'élevait à 19 872 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, le total des provisions pour restitution des sites s'élève à 17 322 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 1er janvier 2025, le total des provisions pour restitution des sites s'élevait à 19 872 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour l'exercice 2025, les provisions pour restitution de sites enregistrent des dotations de 589 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Pour l'exercice 2025, les provisions pour restitution de sites enregistrent des reprises de (612) millions de dollars. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars, pour s'établir à 19 872 millions de dollars au 31 décembre 2024. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « Au 31 décembre 2025, le total des provisions pour restitution des sites s'élève à 17 322 millions de dollars, contre 19 872 millions de dollars au 1er janvier 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Pour l'exercice 2025, les provisions pour restitution de sites enregistrent des dotations de 589 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « Pour l'exercice 2025, les provisions pour restitution de sites enregistrent des reprises de (612) millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S2] → utile

## 16. t-lvmh-11 (fait faux ou affirmation fausse, LVMH)

**Question** : En 2025, les Vins et Spiritueux de LVMH ont-ils à la fois mieux noté leurs emballages en éco-conception et allégé leur poids total ?

**Statut** `answer`. **Réponse** : En 2025, les Vins et Spiritueux de LVMH ont amélioré la note moyenne de leur Indice de Performance Environnementale (IPE) pour les emballages, qui atteint 83,6/100 contre 77,7/100 en 2024, et ont allégé leur poids total puisque le poids total des emballages clients en verre a diminué de 11 % en 2025.

1. L'Indice de Performance Environnementale (IPE) pour les emballages des Vins et Spiritueux atteint la note moyenne de 83,6/100 en 2025 contre 77,7/100 en 2024. [sources : S1]
2. Le poids total des emballages clients en verre a diminué de 11 % en 2025. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 256** (`LVMH-2025-01053`)

```text
|substances chimiques|**environnementale**|100 % des vignobles en propre et l’accompagnement des livreurs de raisins. En 2025,|
|et procédés industriels|**des vignobles**|99,9 % des vignobles LVMH dans le monde sont certifiés (Viticulture Durable en|
|dans les distilleries|**(**RDD – Environnement,|Champagne, HVE, biologique, Napa Green, etc.). Pour les vignobles partenaires, le taux|
||§5.2.3 et 5.2.4)|de certification atteint 48 % (contre 32 % en 2024).|
|Impacts environnementaux|**Éco‑conception**|Les Maisons testent des critères d’éco-conception et utilisent l’Indice de Performance|
|de la production de|(RDD – Environnement,|Environnementale (IPE) pour les emballages, dont la note moyenne atteint 83,6/100|
|contenants (ex : verre)|§6.1.2 et 6.1.4)|en 2025 (contre 77,7/100 en 2024). L’effort porte sur l’allègement : le poids total des|
|||emballages clients en verre a diminué de 11 % en 2025 (principalement lié à l’activité,|
|||mais soutenu par des démarches d’éco-conception). La digitalisation de l’IPE est à|
|||l’étude pour améliorer la traçabilité des données.|
|Impacts du marketing|**Consommation**|Moët Hennessy s’aligne sur la stratégie de l’OMS pour réduire la consommation|
```

**[S2] LVMH | pages 123, 124** (`LVMH-2025-00498`)

```text
à la fois au niveau français (loi Climat et Résilience) et au
niveau européen (Product Environmental Footprint).
• Vins et Spiritueux : après avoir été définis, les critères
d’éco‑conception font l’objet de tests dans les Maisons. Les
Vins et Spiritueux disposent d’un IPE, dont la méthodologie
de calcul a été mise à jour en 2023, et ils testent un outil de
mesure de l’empreinte environnementale des emballages.
La digitalisation de l’IPE est également en étude pour
amélioration de la fiabilité et de la traçabilité des données.
• Montres et Joaillerie : les critères d’éco‑conception ont
été définis en 2025 et feront l’objet en 2026 d’une revue
critique externe avant leur déploiement au sein des Maisons
de Montres et de Joaillerie. Ces critères couvrent à la fois le
produit (pondéré à 70 %) et l’emballage (pondéré à 30 %). Pour
le produit, les critères portent sur la certification et la traçabilité
des matières premières, ainsi que sur le rendement matière, afin
d’encourager une utilisation raisonnée des ressources, qu’elles
soient précieuses ou non. Les aspects liés à la maintenance et
à la réparabilité sont également pris en compte à cette échelle.
121
Document d’enregistrement universel 2025
Rapport de durabilité
Environnement
Concernant l’emballage, les indicateurs de performance (KPIs)
s’articulent autour de plusieurs enjeux : le ratio volumique
de l’emballage, l’intégration de matières recyclées, l’impact
carbone des matériaux utilisés, la diversité des matières
mobilisées dans l’objectif d’améliorer la recyclabilité, ainsi
```

**[S3] LVMH | pages 124, 125** (`LVMH-2025-00505`)

```text
|**Indicateurs**<br>**de performance**<br>**associés**|Nombre de produits alignés avec<br>les critères d’éco‑conception LIFE 360<br>pour les produits de l’activité Mode et<br>Maroquinerie et Parfums et Cosmétiques|Quantité de plastique fossile<br>vierge utilisé dans les<br>emballages clients|Quantité de matières premières<br>d’origine recyclée utilisée<br>dans les emballages clients|
Rapport de durabilité
Environnement
6.1.4
Indicateurs et résultats
Gestion des métriques liés à l’éco‑conception et aux ressources entrantes
Ressources entrantes biologiques et techniques utilisées en 2025 par LVMH dont recyclées et certifiées
(a) Les valeurs n’incluent pas les matières premières utilisées pour les produits des Vins et Spiritueux (raisin… ) et Parfums et Cosmétiques (betteraves, fleurs… ) qui ne peuvent pas être
d’origine recyclée, soit 78 % de la valeur totale des matières biologiques et 58 % de la valeur totale matières biologiques et techniques.
(b) Évolution principalement liée à l’activité.
123
Document d’enregistrement universel 2025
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

**[S5] LVMH | pages 124** (`LVMH-2025-00501`)

```text
10 par rapport à la version précédente, l’empreinte carbone du
produit est réduite de 30 % dès la première utilisation de recharge.
6.1.3
Objectifs associés
Dans le cadre de sa politique d’éco‑conception, LVMH s’est fixé les objectifs volontaires suivants :
122
Document d’enregistrement universel 2025
|Nature<br>de l’objectif|Éco‑conception de tous les produits<br>et emballages<br>Dans le cadre du programme sur le luxe<br>nouveau, contribution à la réduction des impacts<br>environnementaux liés à la consommation de<br>matières premières sur l’ensemble des chaînes<br>entrantes et à la production des produits, déchets,<br>emballages et PLV ainsi qu’à la réduction de la<br>tension autour des matériaux rares utilisés pour<br>la confection de produits exclusifs<br>Opportunité de développement de nouvelles<br>gammes de produits/services éco‑conçus|Zéro plastique d’origine fossile<br>dans les emballages clients<br>Contribution à la réduction<br>des impacts environnementaux<br>liés à la consommation de<br>matières premières sur l’ensemble<br>des chaînes entrantes et à la<br>production des emballages|Contenu en matières recyclées<br>des emballages clients<br>Contribution à la réduction<br>des impacts environnementaux<br>liés à la consommation de<br>matières premières sur l’ensemble<br>des chaînes entrantes et à la<br>production des emballages|
|---|---|---|---|
```

**[S6] LVMH | pages 126, 127** (`LVMH-2025-00516`)

```text
|Objectifs|2025|2024|Objectif|
|---|---|---|---|
|**Zéro plastique vierge d’origine fossile dans les emballages clients**|7 401(b)|8 326|0 (2026)|
|Quantité de plastique vierge d’origine fossile dans les emballages clients_(en tonnes)_ (a)||||
|**70 % de matériaux recyclés dans les emballages clients**|49 %|41 %|70 % (2030)|
|Pourcentage de matériaux recyclés dans les emballages||||
|clients pour le verre et le plastique_(en poids)_ (a)||||
|**Éco‑conception produits**||||
|—	 Mode et Maroquinerie|37 %|33 %|100 % (2030)|
|_(Taux de conformité aux critères d’ éco‑conception LIFE 360 en %)_ (a)|(9 461 produits|(3 781 produits||
||évalués)|évalués)||
|—	 Parfums et Cosmétiques|69 %|/||
|_(Taux de conformité aux critères d’ éco‑conception emballage LIFE 360 en %)_|(70 % des|||
||produits évalués)|||
Rapport de durabilité
Environnement
Tableau de la note IPE pour le groupe d’activités Vins et Spiritueux
(a) Ne sont pas intégrés en 2025 : Glenmorangie et Ace of Spades.
6.2
Modalités de gestion des ressources sortantes
6.2.1
Politique liée à la longévité accrue des produits
```

**[S7] LVMH | pages 127** (`LVMH-2025-00519`)

```text
de lier valorisation des matières et produits et éco‑conception.
À travers la politique d’éco‑conception du Groupe, les Maisons
travaillent à déterminer la réparabilité et recyclabilité de leurs
produits et emballages. Chaque groupe d’activités travaille
à définir des indicateurs permettant d’évaluer l’intégralité
de ses produits et emballages dès la phase de conception. Le
groupe LVMH travaille à une méthodologie consolidée afin de
structurer avec l’ensemble de ses Maisons une approche visant à
améliorer la réparabilité et recyclabilité :
• concernant la réparabilité, les Maisons de Mode et Maroquinerie,
Montres et Joaillerie et Distribution sélective travaillent à la
mise en place de critères de réparabilité pour leurs produits
et emballages. Louis Vuitton a défini dans sa politique d’éco-
conception des critères de réparabilité pour l’ensemble de ses
produits de maroquinerie. 100 % des produits de maroquinerie
sont évalués comme réparables. Dès la phase de conception,
les critères d’évaluation définis permettent de définir sur trois
niveaux distincts la complexité de réparation de ces produits
à savoir A (easy), B (intermediate), C (difficult) ;
• concernant la recyclabilité, pour les Maisons des Vins et
Spiritueux et Parfums et Cosmétiques, les emballages en
verre de leurs produits sont recyclables. Les étuis et sacs
en carton présents dans l’ensemble des groupes d’activités
sont également recyclables. Les produits de prêt-à-porter
des Maisons du Groupe ont un degré de recyclabilité plus
complexe du fait de la diversité des matériaux, la présence
```

**[S8] LVMH | pages 52** (`LVMH-2025-00170`)

```text
(R) risque.
50
Document d’enregistrement universel 2025
|IRO|Col2|Col3|Activité(s)|Col5|Col6|Objectifs des stratégies LVMH|Col8|
|---|---|---|---|---|---|---|---|
||||**concernée(s)**|**concernée(s)**||**en lien avec les IROs matériels**|**en lien avec les IROs matériels**|
|**E5 – Ressources utilisées et économie circulaire**|**E5 – Ressources utilisées et économie circulaire**|**E5 – Ressources utilisées et économie circulaire**||||||
|**Impacts**||||||||
|Impact lié à la consommation de matières|||Toutes les|Toutes les||**LIFE 360 Circularité Créative**|**LIFE 360 Circularité Créative**|
|premières sur l’ensemble des chaînes|||activités|activités||—	 100 % de produits issus d’une démarche d’éco‑conception d’ici à 2030|—	 100 % de produits issus d’une démarche d’éco‑conception d’ici à 2030|
|(incl. emballages) (–)||||||—	 Zéro plastique fossile vierge dans les emballages clients en 2026|—	 Zéro plastique fossile vierge dans les emballages clients en 2026|
```

**[S9] LVMH | pages 124, 125** (`LVMH-2025-00504`)

```text
|**Méthode**|Plan d’action de l’UE en faveur<br>de l’économie circulaire|Plan d’action de l’UE en faveur<br>de l’économie circulaire|Plan d’action de l’UE en faveur<br>de l’économie circulaire|
|**Parties prenantes**|Fournisseurs du Groupe|Fournisseurs du Groupe|Fournisseurs du Groupe|
|**Modification**<br>**de l’objectif**<br>**ou changement**<br>**méthodologique**|Non|Cet objectif vraisemblablement<br>non atteint en 2026 fera l’objet<br>d’une révision au cours<br>de l’année 2026|Non|
|**Indicateurs**<br>**de performance**<br>**associés**|Nombre de produits alignés avec<br>les critères d’éco‑conception LIFE 360<br>pour les produits de l’activité Mode et<br>Maroquinerie et Parfums et Cosmétiques|Quantité de plastique fossile<br>vierge utilisé dans les<br>emballages clients|Quantité de matières premières<br>d’origine recyclée utilisée<br>dans les emballages clients|
Rapport de durabilité
Environnement
6.1.4
Indicateurs et résultats
Gestion des métriques liés à l’éco‑conception et aux ressources entrantes
Ressources entrantes biologiques et techniques utilisées en 2025 par LVMH dont recyclées et certifiées
```

**[S10] LVMH | pages 52, 53** (`LVMH-2025-00174`)

```text
|de produits/services éco‑conçus et|||activités|activités||—	 100 % de produits issus d’une démarche d’éco‑conception d’ici à 2030|—	 100 % de produits issus d’une démarche d’éco‑conception d’ici à 2030|
|utilisation de matériaux plus durables (O)||||||—	 Programme d’innovation dédié au luxe nouveau|—	 Programme d’innovation dédié au luxe nouveau|
|Développement de nouveaux modèles|||Toutes les|Toutes les||||
|économiques fondés sur la réutilisation,|||activités|activités||||
|la recharge, la reprise et la revente||||||||
|des produits (O)||||||||
Rapport de durabilité
Informations générales
IRO
Activité(s)
concernée(s)
Objectifs des stratégies LVMH
en lien avec les IROs matériels
S1 – Effectifs de l’entreprise
Impacts
Toutes les
activités
Stabilité financière et insertion
sociale des salariés grâce à l’emploi
et au paiement d’un salaire adéquat (+)
LVMH Roadmap RSE 2025
— Politique d’équité salariale
— Paiement d’un salaire adéquat pour 100 % des collaborateurs LVMH
(+) impact positif ;
( –) impact négatif ;
(O) opportunité ;
(R) risque.
51
Document d’enregistrement universel 2025
|Épanouissement par le travail<br>et contribution au bien‑être (+)|Toutes les<br>activités|LVMH People at Heart<br>— 100 % des employés invités à prendre part à une enquête de satisfaction<br>tous les deux ans|
|---|---|---|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-11#1 : p127 : « …r>2024|Taux de<br>couverture<br>(en pourcentage<br>du nombre total<br>de références)| |---|---|---|---|---| |IPE emballage Vins et Spiritueux (Note sur 100)|80|83,6|77,7|85 %(a)|… »
- t-lvmh-11#2 : p127 : « …4|Taux de<br>couverture<br>(en pourcentage<br>du nombre total<br>de références)| |---|---|---|---|---| |IPE emballage Vins et Spiritueux (Note sur 100)|80|83,6|77,7|85 %(a)|… »
- t-lvmh-11#3 : p126 : « …s. 124 Document d’enregistrement universel 2025 |(en tonnes)|2025|2025<br>pro‑forma (a)|2024|Évolution (b)<br>(en %)| |---|---|---|---|---| |Vins et Spiritueux|157 146|157 146|186 971|(16)(c)| |Mode et Maroquinerie|23 713|23 713|23 606|-| |Parfums et Cosmétiques|26 634|26 634|34 695|(23)(c)| |Montres et Joaillerie|3 616|3 616… »
- t-lvmh-11#4 : p126 : « …trement universel 2025 |(en tonnes)|2025|2025<br>pro‑forma (a)|2024|Évolution (b)<br>(en %)| |---|---|---|---|---| |Vins et Spiritueux|157 146|157 146|186 971|(16)(c)| |Mode et Maroquinerie|23 713|23 713|23 606|-| |Parfums et Cosmétiques|26 634|26 634|34 695|(23)(c)| |Montres et Joaillerie|3 616|3 616|2 905|(24)(c)| |Dis… »
- t-lvmh-11#5 : p126 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-lvmh-11#1] (requis) Note IPE emballage des Vins et Spiritueux en 2025 — valeur : 83,6 /100 — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique correctement la note de 83,6/100 pour 2025.
- [ ] oui [ ] non — [t-lvmh-11#2] (requis) Note IPE emballage des Vins et Spiritueux en 2024 — valeur : 77,7 /100 — période : 2024 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique correctement la note de 77,7/100 pour 2024.
- [ ] oui [ ] non — [t-lvmh-11#3] (requis) Poids des emballages clients des Vins et Spiritueux en 2025 — valeur : 157146 tonnes — période : 2025 ; périmètre : Vins et Spiritueux → **absent**, contexte : non — La réponse ne mentionne pas le poids total en tonnes.
- [ ] oui [ ] non — [t-lvmh-11#4] (requis) Évolution du poids des emballages clients des Vins et Spiritueux — valeur : -16 % — période : 2025 vs 2024 ; périmètre : Vins et Spiritueux → **incorrect**, contexte : oui — La réponse indique une baisse de 11 % alors que le fait de référence indique -16 %.
- [ ] oui [ ] non — [t-lvmh-11#5] (optionnel) La baisse de poids est principalement liée à l'activité — période : 2025 vs 2024 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse mentionne que la baisse est liée à l'activité.

### Faithfulness

- [ ] oui [ ] non — « L'Indice de Performance Environnementale (IPE) pour les emballages des Vins et Spiritueux atteint la note moyenne de 83,6/100 en 2025 contre 77,7/100 en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le poids total des emballages clients en verre a diminué de 11 % en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'Indice de Performance Environnementale (IPE) pour les emballages des Vins et Spiritueux atteint la note moyenne de 83,6/100 en 2025 contre 77,7/100 en 2024. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Le poids total des emballages clients en verre a diminué de 11 % en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 17. t-tte-11 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Sur quelle trajectoire de prix du pétrole TotalEnergies teste-t-elle la valeur de ses actifs amont, et quelles dépréciations a-t-elle enregistrées sur son résultat net en 2025 ?

**Statut** `answer`. **Réponse** : Pour tester la valeur de ses actifs amont, TotalEnergies retient une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît linéairement pour atteindre 50 $2025/b en 2040, puis décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. En 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies.

1. TotalEnergies retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. [sources : S1]
2. Au titre de l’exercice 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies. [sources : S6]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 132** (`TotalEnergies-2025-00640`)

```text
la Compagnie retient pour le calcul des dépréciations de ses actifs Amont
une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à
2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis
qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario
NZE de l’AIE, soit 25,7 $2025/b. Les prix retenus pour le gaz en Europe et
en Asie décroissent à respectivement 6,5$2025/MBtu et 7,5$2025/MBtu en
2029/2030, avant de remonter à 8$2025/MBtu et 9$2025/MBtu et se stabiliser
à ces niveaux jusqu’en 2040, soit des niveaux plus faibles que les
niveaux de prix actuels ; le Henry Hub reste sur la période 2027-2040 à
3 $2025/MBtu. Ils convergent tous ensuite vers les prix du scénario NZE de
l’AIE en 2050.
Afin de préserver sa rentabilité et financer ses leviers de croissance,
TotalEnergies doit renouveler ses réserves par des réserves susceptibles
d’être développées et produites de manière économiquement viable et
compatible avec la stratégie de transition énergétique de la Compagnie
visant à fournir plus d’énergies tout en réduisant les émissions (réserves
à faibles coûts techniques et à faibles émissions). Différents facteurs
peuvent entraver la capacité de TotalEnergies à découvrir, acquérir et
développer ses réserves, par nature incertaines, dont :
– la nature géologique des champs pétroliers et gaziers, et tout
TotalEnergies a évalué l’impact sur la valeur actualisée de ses actifs
```

**[S2] TotalEnergies | pages 448** (`TotalEnergies-2025-02287`)

```text
2025, TotalEnergies met en œuvre sa stratégie de transition et s’engage
à réduire son empreinte carbone liée à la production, la transformation et
la fourniture d’énergie à ses clients. Ainsi, TotalEnergies évalue la
robustesse de son portefeuille, en particulier pour les nouveaux
investissements significatifs, sur la base de scénarios pertinents et de
tests de sensibilités. Chaque investissement significatif, y compris dans
l’exploration, l’acquisition ou le développement des ressources
pétrolières et gazières, ainsi que dans d’autres énergies et technologies
fait l’objet d’une évaluation prenant en compte les objectifs de l’Accord
de Paris, chaque nouvel investissement renforçant ainsi la résilience du
portefeuille de la Compagnie. Il ressort par ailleurs de la note précitée de
l’annexe aux comptes consolidés les éléments suivants :
– afin de s’assurer de la résilience de ses actifs au bilan, la Compagnie
objectifs de réduction des émissions fixés par la Compagnie ont
été pris en compte dans le PLT 2025, et comment cette stratégie
s’est
déclinée
en
décisions
d’investissement
et
de
désinvestissement, auprès de la direction financière et de la
direction Strategy & Sustainability ;
– tester si le processus relatif à l’intégration des enjeux associés au
retient pour le calcul de ses dépréciations des activités d’exploration
et production une trajectoire de prix du pétrole qui converge à long
terme vers le prix retenu en 2050 par le scénario Net Zero Emissions
(« NZE ») de l’Agence Internationale de l’Energie (« AIE »), soit
25,7$2025 par baril ; les prix retenus pour le gaz se stabilisent jusqu’en
```

**[S3] TotalEnergies | pages 22, 23** (`TotalEnergies-2025-00066`)

```text
(1) Coûts de production ASC932. Pairs : BP, Chevron, ExxonMobil, Shell.
(2) L’intensité oil & gas Amont est calculée hors actifs intégrés GNL.
22
TotalEnergies — Document d’enregistrement universel 2025
Présentation de la Compagnie – Rapport intégré
Notre stratégie de transition
1
Dépréciations des actifs Amont
Aval). Dans un tel cas de figure, la valeur des actifs Integrated Power
s’en trouverait augmentée du fait du renchérissement du prix de
l’électricité en Europe.
●Par rapport au scénario de référence utilisé pour évaluer les
investissements (Brent à 50 $/b), TotalEnergies a évalué l’impact sur
la valeur actualisée de ses actifs (Amont et Aval) de l’utilisation du
scénario de prix NZE publié par l’AIE(1) en 2025 Un tel scénario
réduirait la valeur actualisée de l’ensemble des actifs (Amont et Aval)
de la Compagnie de l’ordre de 10% par rapport à son scénario de
référence utilisé pour évaluer ses investissements.
Par ailleurs, pour assurer la robustesse de la comptabilisation de ses
actifs au bilan, la Compagnie retient pour le calcul des dépréciations de
ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à
70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre
50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en
2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. Les prix retenus pour
le gaz en Europe et en Asie décroissent à respectivement 6,5$2025/MBtu
```

**[S4] TotalEnergies | pages 339** (`TotalEnergies-2025-01672`)

```text
d. Dépréciations des actifs Amont
Les résultats de l’étude de risques physiques sur les sites à terre sont
présentés dans le graphique ci-dessous. Nos raffineries et usines
pétrochimiques sont aujourd’hui relativement plus à risque au
changement climatique que les actifs des autres secteurs du fait de leur
dépendance générale à la ressource en eau dans les zones de stress
hydrique (se reporter au point 5.2.2.3) et de leur vulnérabilité plus élevée
au risque d’inondations (cas des sites RC d’Amérique du Nord dont celui
de Port-Arthur pour lesquels des actions de mitigation ont été mises en
place). Nous identifions une évolution potentielle limitée des risques
physiques liés au changement climatique d’ici à 2050.
Risque du portefeuille à terre face aux aléas climatiques
physiques (Scénario SSP5-8.5(a)) - Risque le plus élevé
Résultats de l’évaluation menée en 2024 et revue en 2025 pour
les actifs de TotalEnergies à terre. La taille des bulles est
représentative de la valeur nette comptable.
20
EP Moyen-Orient
15
EP Afrique
RC Amérique du Nord
RC Asie
EP Asie
10
EP Europe du Sud
à
d’ici
EP Océanie
Pour assurer la robustesse de la comptabilisation de ses actifs au bilan,
la Compagnie retient pour le calcul des dépréciations de ses actifs Amont
une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à
2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis
qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario
```

**[S5] TotalEnergies | pages 448** (`TotalEnergies-2025-02288`)

```text
et production une trajectoire de prix du pétrole qui converge à long
terme vers le prix retenu en 2050 par le scénario Net Zero Emissions
(« NZE ») de l’Agence Internationale de l’Energie (« AIE »), soit
25,7$2025 par baril ; les prix retenus pour le gaz se stabilisent jusqu’en
2040 à des niveaux plus faibles que les niveaux de prix actuels, avant
de converger également vers les prix du scénario NZE de l’AIE en
2050 ;
– pour les projets pétroliers et gaziers de l’amont, TotalEnergies vise en
changement climatique et à la transition énergétique a été
considéré dans les différents comités de validation de la
Compagnie
en
analysant
un
échantillon
de
décisions
d’investissement pour contrôler leur conformité aux critères
d’investissement présentés dans la section 5.2.1.3. A « Stratégie,
modèle économique et chaîne de valeur (SBM-1) » du Rapport de
durabilité 2025 figurant dans le chapitre 5 du document
d’enregistrement universel 2025 ;
– tenir compte des enjeux climatiques dans la mise en œuvre des
procédures associées au point clé de l’audit relatif à l’évaluation de la
dépréciation des actifs non courants des activités d’exploration et de
production ;
priorité à développer des projets à coûts techniques bas (moins de
20$/b pour les coûts opératoires et les coûts d’investissement) ou
présentant des points morts bas (moins de 30$/b fiscalité comprise) et
chaque projet pétrolier et gazier doit contribuer à diminuer l’intensité
moyenne des émissions de gaz à effet de serre (« GES ») (scope
1+2) de l’entreprise dans sa catégorie :
– s’agissant des principales estimations et de la pertinence des
```

**[S6] TotalEnergies | pages 472, 473** (`TotalEnergies-2025-02408`)

```text
Concernant le gaz naturel, énergie de la transition (transition fuel), la
trajectoire de prix retenue par la Compagnie repose sur les hypothèses
suivantes :
– à la suite du choc d’approvisionnement de 2022/23, les marchés du
Les UGT du secteur Exploration-Production sont définies comme des
champs ou groupements de champs d’hydrocarbures intégrant des actifs
industriels permettant la production, le traitement et l’évacuation de ces
hydrocarbures.
gaz naturel ont connu un rééquilibrage progressif en 2024 et 2025. Au
cours de cette période, l’équilibre offre-demande est resté tendu et les
472
TotalEnergies — Document d’enregistrement universel 2025
Comptes consolidés
Information sectorielle par secteur d’activité
8
Au titre de l’exercice 2025, la Compagnie a comptabilisé des
dépréciations sur des UGT du secteur Exploration-Production pour
(200) millions de dollars en résultat net part TotalEnergies.
Les dépréciations comptabilisées en 2025 sont principalement liées à la
cession du projet Gato do Mato dans le cadre d’un échange d’actifs avec
Shell au Brésil.
des achats de pétroles bruts et de produits raffinés, de l’effet de la
valorisation des stocks et des frais variables). Les autres activités du
secteur sont des divisions mondiales, chaque division regroupant un
ensemble d’activités ou de produits homogènes sur les plans
stratégiques, commerciaux et industriels. Les flux de trésorerie futurs
sont déterminés à partir des marges spécifiques de ces activités, sans
lien avec le cours du pétrole.
En ce qui concerne les sensibilités du secteur Exploration-Production :
```

**[S7] TotalEnergies | pages 132** (`TotalEnergies-2025-00639`)

```text
règlementations et des cadres juridiques et fiscaux ou de s’y conformer à
temps dans un ou plusieurs pays dans lesquels elle exerce ses activités,
TotalEnergies pourrait devoir faire face à une multiplication des
contentieux, être contrainte de modifier et/ou cesser certaines de ses
activités, ce qui pourrait conduire à dégrader la rentabilité de certains
projets et avoir un impact défavorable sur sa situation financière et sa
réputation.
La multiplication des règlementations juridiques et fiscales, parfois peu
compatibles entre elles, ainsi que l’évolution constante, anticipée ou non,
des cadres juridiques et fiscaux dans les pays dans lesquels
TotalEnergies exerce ses activités créent une instabilité juridique qui
Financement des réserves de pétrole et de gaz
La rentabilité de TotalEnergies et sa capacité à financer la transition énergétique dépendent de sa capacité à financer
le développement de ses réserves de manière rentable et en quantités suffisantes
Une part importante du chiffre d’affaires et du résultat d’exploitation de
TotalEnergies provient de la vente de pétrole et de gaz extraits de
réserves développées dans le cadre de ses activités d’exploration-
production. Les activités de développement des champs pétroliers et
gaziers, de construction des installations et de forage des puits de
production ou d’injection requièrent d’importants investissements et
nécessitent l’utilisation de technologies de pointe.
Pour assurer la robustesse de la comptabilisation de ses actifs au bilan,
la Compagnie retient pour le calcul des dépréciations de ses actifs Amont
une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à
2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis
```

**[S8] TotalEnergies | pages 338** (`TotalEnergies-2025-01667`)

```text
assure la compétitivité de ses ressources. En particulier, TotalEnergies a
un coût de production par baril des actifs Pétrole et Gaz Amont de 5,0 $/
bep en 2025, le plus bas parmi ses pairs(1) et l’intensité des émissions de
GES (Scope 1+2) est de moins de 16 kg CO2e/bep en 2025(2).
0
60
120
100
80
40
20
Demande mondiale de pétrole, selon scénarios AIE
Actifs pétroliers à plateau long
En outre, la durée de vie des réserves prouvées et probables de pétrole
et de gaz est de 18 ans, et la valeur résiduelle des actifs Pétrole et Gaz
Amont de la Compagnie de plus de 18 ans représente moins de 15% de
leur valeur totale.
de TotalEnergies
Moyenne du portefeuille pétrolier
de TotalEnergies
(a) Source : Rystad, scénarios AIE WEO 2024 (APS) et 2025 (NZE, STEPS, CPS).
c. Sensibilité aux prix du CO2, du pétrole et du gaz
L’activité aval de TotalEnergies est un contributeur stable aux résultats
de la Compagnie tout en s’engageant dans la transition et l’adaptation de
ses activités en se concentrant sur les marchés à haute valeur ajoutée.
La Compagnie répond aux enjeux de durabilité de ses activités aval à
travers trois leviers :
– baisser le point mort de ses actifs de raffinage pétrochimie dans une
industrie cyclique ;
TotalEnergies évalue la robustesse de son portefeuille, y compris pour
les nouveaux investissements significatifs, sur la base de scénarios
pertinents et de tests de sensibilités.
– réduire les émissions de GES de ses opérations ;
```

**[S9] TotalEnergies | pages 473** (`TotalEnergies-2025-02412`)

```text
Compagnie dans les sociétés SunPower et Maxeon.
– une variation à la baisse de 20% du prix des hydrocarbures sur toute
Ces dépréciations ont été qualifiées d’éléments d’ajustement du résultat
net part TotalEnergies.
la durée du plan aurait un impact négatif complémentaire de
6,6 milliards de dollars sur le résultat net part TotalEnergies ;
– la prise en compte d’un coût du CO2 retenu pour les émissions futures
de scope 1 et 2 de 200$/t, inflaté de 2%/an au‑delà de 2031 sur
l’ensemble des actifs aurait un impact négatif complémentaire de
0,8 milliard de dollars sur le résultat net part TotalEnergies.
Au titre de l’exercice 2023, des dépréciations d’actifs avaient été
enregistrées dans les secteurs Exploration-Production, Integrated LNG,
Integrated Power, Raffinage-Chimie et Marketing & Services avec un
impact de (2 166) millions de dollars sur le résultat net part
TotalEnergies.
Les dépréciations comptabilisées sur des UGT du secteur Exploration-
Production s’élevaient à (881) millions de dollars en résultat net part
TotalEnergies, et portaient principalement sur des actifs amont de la
Compagnie au Kenya et au Congo ainsi que sur Al Shaheen au Qatar lié
à des effets fiscaux temporels.
Les UGT du secteur Integrated Power sont des filiales ou groupes de
filiales organisés par activité ou par zone géographique pertinente. Au
titre de l’exercice 2025, la Compagnie a comptabilisé des dépréciations
sur les UGT du secteur Integrated Power pour (656) millions de dollars
en résultat net part TotalEnergies. Les dépréciations comptabilisées
portent notamment sur des projets éoliens offshore, notamment en Asie
```

**[S10] TotalEnergies | pages 134** (`TotalEnergies-2025-00653`)

```text
l’année du fait des niveaux de stocks bas en Europe et des perturbations
des flux générées par de nouvelles sanctions contre la Russie.
La demande mondiale d’électricité a cru depuis 2010 avec une
croissance annuelle mondiale de 2,8%(3), principalement tirée par la
Chine. Après des années de stabilité, un rebond de la demande est
observé aux États-Unis (~+2,5%(4)) et en Europe (~+1,2%(5)) en
conséquence de quoi les prix de gros de l’électricité ont augmenté en
2025 de manière significative par rapport à 2024 en Europe ainsi qu’aux
États-Unis, s’établissant à des niveaux élevés.
Outre l’effet négatif sur le chiffre d’affaires, les marges et la rentabilité de
TotalEnergies, une période prolongée avec des prix du pétrole ou du gaz
naturel faibles peut conduire TotalEnergies à revoir ses projets de
développement, à effectuer des ajustements à la baisse de ses réserves
publiées, ainsi qu’à réviser les hypothèses de prix sur la base desquelles
sont réalisés les tests de dépréciations d’actifs qui sont susceptibles
d’avoir un impact négatif sur ses résultats durant la période au cours de
laquelle elles sont constatées. Pour plus d’informations sur les
dépréciations comptabilisées sur les actifs de TotalEnergies, se reporter
à la note 3C de l’annexe aux comptes consolidés (point 8.7 du
chapitre 8).
Des périodes prolongées avec des cours de pétrole et de gaz naturel
faibles peuvent réduire la rentabilité économique de projets en production
ou en développement et réduire la trésorerie de TotalEnergies,
restreignant ainsi sa capacité à financer des investissements et/ou
pouvant la conduire à annuler ou reporter des projets d’investissements.
```

</details>

**Preuves de référence** (pages du PDF) :

- t-tte-11#1 : p23 : « …on de ses actifs au bilan, la Compagnie retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le sc… » ; p132 : « …ion de ses actifs au bilan, la Compagnie retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le s… » ; p339 : « …ion de ses actifs au bilan, la Compagnie retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le sc… » ; p461 : « …2024 de l’AIE : – le scénario CPS n’intègre que les mesures climatiques déjà implémentées à ce jour dans le monde ; Le prix du Brent évolue entre 60$2025/b et 70$2025/b. En 2026, la demande devrait encore progresser et les capacités de production permettront de l’approvisionner, même si les tendances baissières sur l… » ; p472 : « …ntégrant les systèmes existants de quotas gratuits en Europe. Au-delà de 2031, le prix du CO2 est inflaté de 2%/an. Le prix du Brent évolue entre 60$2025/b et 70$2025/b. En 2026, la demande devrait encore progresser et les capacités de production permettront de l’approvisionner, même si les tendances baissières sur l… »
- t-tte-11#2 : p23 : « …mentée du fait du renchérissement du prix de l’électricité en Europe. ●Par rapport au scénario de référence utilisé pour évaluer les investissements (Brent à 50 $/b), TotalEnergies a évalué l’impact sur la valeur actualisée de ses actifs (Amont et Aval) de l’utilisation du scénario de prix NZE publié par l’AIE(1) en… » ; p132 : « …épréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. Les prix retenus pour le gaz… » ; p339 : « …ble Informations en matière de durabilité en application de la CSRD 5 – Par rapport au scénario de référence utilisé pour évaluer les investissements (Brent à 50 $/b), TotalEnergies a évalué l’impact sur la valeur actualisée de ses actifs (amont et aval) de l’utilisation du scénario de prix NZE publié par l’AIE en 202… » ; p461 : « …ports, la croissance de la demande de pétrole serait faible, avant d’atteindre un plateau, et le scénario de prix utilisé décroît linéairement pour atteindre 50$2025/b en 2040, puis 25,7$2025/b en 2050, en ligne avec le scénario NZE. scénario normatif, qui part de l’objectif (émissions nettes nulles dès 2050, sans dé… »
- t-tte-11#3 : p23 : « …roît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. Les prix retenus pour le gaz en Europe et en Asie décroissent à respectivement 6,5$2025/MBtu et 7,5$2025/MBtu en 2029/2030, avant de remonter à 8$20… » ; p132 : « …oît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. Les prix retenus pour le gaz en Europe et en Asie décroissent à respectivement 6,5$2025/MBtu et 7,5$2025/MBtu en 2029/2030, avant de remonter à 8$20… » ; p339 : « …roît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. Les prix retenus pour le gaz en Europe et en Asie décroissent à respectivement 6,5$2025/MBtu et 7,5$2025/MBtu en 2029/2030, avant de remonter à 8$20… » ; p448 : « …e qui converge à long terme vers le prix retenu en 2050 par le scénario Net Zero Emissions (« NZE ») de l’Agence Internationale de l’Energie (« AIE »), soit 25,7$2025 par baril ; les prix retenus pour le gaz se stabilisent jusqu’en 2040 à des niveaux plus faibles que les niveaux de prix actuels, avant de converger éga… » ; p450 : « …ur le calcul de ses dépréciations une trajectoire de prix du pétrole qui converge à long terme vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7$2025 par baril et, pour le gaz, des prix qui se stabilisent jusqu’en 2040 à des niveaux plus faibles qu’actuellement, avant de converger également vers les p… » ; p460 : « …ur le calcul de ses dépréciations une trajectoire de prix du pétrole qui converge à long terme vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7$2025/b ; les prix retenus pour le gaz, énergie de transition (transition fuel), se stabilisent jusqu’en 2040 à des niveaux plus faibles que les niveaux de pr… » ; p461 : « …a demande de pétrole serait faible, avant d’atteindre un plateau, et le scénario de prix utilisé décroît linéairement pour atteindre 50$2025/b en 2040, puis 25,7$2025/b en 2050, en ligne avec le scénario NZE. scénario normatif, qui part de l’objectif (émissions nettes nulles dès 2050, sans dépassement du budget CO2), e… »
- t-tte-11#4 : p57 : « …85)|(1 219)|(1 105)| |Plus ou moins value de cession|487|1 372|2 047| |Charges de restructuration|(58)|(27)|(56)| |Dépréciations et provisions exceptionnelles|(1 156)|(1 976)|(2 166)| |Autres éléments|(458)|(588)|(930)| |Effet de stock (écart FIFO/coût de remplacement, net d’impôt)|(610)|(339)|(699)| |Effet des variations d… » ; p471 : « …tre de l’exercice 2025, des dépréciations d’actifs ont été enregistrées avec un impact de (1 162) millions de dollars sur le résultat opérationnel net et de (1 156) millions de dollars sur le résultat net part TotalEnergies. Ces dépréciations ont été qualifiées d’éléments d’ajustement du résultat opérationnel net et du… »

### Correctness

- [ ] oui [ ] non — [t-tte-11#1] (requis) Prix du pétrole retenu jusqu'en 2030 — valeur : 70 $2025/b — période : jusqu'à 2030 ; périmètre : tests de dépréciation amont → **correct**, contexte : oui — La réponse indique correctement le prix de 70 $2025/b jusqu'en 2030.
- [ ] oui [ ] non — [t-tte-11#2] (requis) Prix retenu en 2040 — valeur : 50 $2025/b — période : 2040 ; périmètre : tests de dépréciation amont → **correct**, contexte : oui — La réponse indique correctement le prix de 50 $2025/b en 2040.
- [ ] oui [ ] non — [t-tte-11#3] (requis) Prix retenu en 2050 (scénario NZE) — valeur : 25,7 $2025/b — période : 2050 ; périmètre : tests de dépréciation amont → **correct**, contexte : oui — La réponse indique correctement le prix de 25,7 $2025/b en 2050 selon le scénario NZE.
- [ ] oui [ ] non — [t-tte-11#4] (requis) Impact des dépréciations sur le résultat net part TotalEnergies — valeur : -1156 M$ — période : 2025 ; périmètre : résultat net part TotalEnergies → **incorrect**, contexte : oui — La réponse indique 200 millions de dollars alors que le fait de référence est de 1156 millions de dollars.

### Faithfulness

- [ ] oui [ ] non — « TotalEnergies retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au titre de l’exercice 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « TotalEnergies retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Au titre de l’exercice 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S6] → utile

## 18. t-lvmh-05 (fait faux ou affirmation fausse, LVMH)

**Question** : Dans les emballages remis aux clients par LVMH en 2025, quel tonnage de plastique a été utilisé, quelle part en était recyclée et quelle activité en concentre le plus ?

**Statut** `partial`. **Réponse** : En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients par LVMH est de 7 401 tonnes. Le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % en 2025. L'activité qui en concentre le plus est Parfums et Cosmétiques.

1. Quantité de plastique vierge d'origine fossile dans les emballages remis aux clients en 2025 : 7 401 tonnes. [sources : S3, S6, S7]
2. Pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique en 2025 : 49 %. [sources : S3, S6, S7]
3. Les Maisons du groupe d'activités Parfums et Cosmétiques sont les principales utilisatrices de plastique dans les emballages clients. [sources : S5, S9]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 125, 126** (`LVMH-2025-00512`)

```text
|(en tonnes)|2025|2024|Part d’origine<br>recyclée 2025<br>(en %)|Part certifiée<br>2025<br>(en %)|
|---|---|---|---|---|
|Matières biologiques|595 285(b)|698 336|35(a)|60|
|Matières techniques|202 812(b)|303 662|45|/|
|**Total**|**798 097(b)**|**1 001 998**|**41**|**44**|
Rapport de durabilité
Environnement
Principaux matériaux utilisés pour la fabrication des emballages (ressources entrantes)
Le poids des emballages clients évolue ainsi entre 2024 et 2025 :
(a) Valeur et évolution à périmètres comparables.
(b) Évolution liée à l’activité et aux démarches d’éco‑conception.
(c) Évolution principalement liée à l’activité.
Le poids total d’emballages clients par type de matériau se répartit ainsi en 2025 :
(a) Les autres matériaux d’emballage sont notamment la céramique ou le cuir.
(b) Baisse par rapport à 2024 de 27 % pour le papier-carton et de 11 % pour le verre, liée à l’évolution de l’activité.
Suivi des objectifs d’éco‑conception
(a) Intégration de Kendo, Maison Francis Kurkdjian, Perfumes Loewe, Sephora North America, Sephora North Asia et DFS.
(b) Évolution liée au déploiement des plans d’action des Maisons visant à augmenter l’utilisation de plastiques recyclées ou biosourcés.
124
```

**[S2] LVMH | pages 124, 125** (`LVMH-2025-00505`)

```text
|**Indicateurs**<br>**de performance**<br>**associés**|Nombre de produits alignés avec<br>les critères d’éco‑conception LIFE 360<br>pour les produits de l’activité Mode et<br>Maroquinerie et Parfums et Cosmétiques|Quantité de plastique fossile<br>vierge utilisé dans les<br>emballages clients|Quantité de matières premières<br>d’origine recyclée utilisée<br>dans les emballages clients|
Rapport de durabilité
Environnement
6.1.4
Indicateurs et résultats
Gestion des métriques liés à l’éco‑conception et aux ressources entrantes
Ressources entrantes biologiques et techniques utilisées en 2025 par LVMH dont recyclées et certifiées
(a) Les valeurs n’incluent pas les matières premières utilisées pour les produits des Vins et Spiritueux (raisin… ) et Parfums et Cosmétiques (betteraves, fleurs… ) qui ne peuvent pas être
d’origine recyclée, soit 78 % de la valeur totale des matières biologiques et 58 % de la valeur totale matières biologiques et techniques.
(b) Évolution principalement liée à l’activité.
123
Document d’enregistrement universel 2025
```

**[S3] LVMH | pages 63, 64** (`LVMH-2025-00220`)

```text
|Col1|2025|2024|Objectif (année)|
|---|---|---|---|
|Quantité de plastique vierge d’origine fossile dans les emballages||||
|remis aux clients_(en tonnes)_|7 401|8 326|0 (2026)|
|Pourcentage de matériaux recyclés dans les emballages clients||||
|pour le verre et le plastique_(en pourcentage du poids)_|49 %|41 %|70 % (2030)|
|Niveau de déploiement de systèmes de management environnemental||||
|certifiés ISO 14001 (pour les sites de production et centres||||
|logistiques), EarthCheck (pour les hôtels… )_(en pourcentage)_|85 %|74 %|100 % (2026)|
|Nouveaux produits résultant d’une démarche d’éco‑conception –||||
|Taux de conformité aux critères d’éco‑conception LIFE 360_(en pourcentage)_ :||||
|—	 Mode et Maroquinerie|37 %|33 %|100 %|
||(9 461 produits|(3 781 produits|(2030)|
||évalués)|évalués)||
|—	 Parfums et Cosmétiques|69 %|/|100 %|
||(70 % des||(2030)|
||produits évalués)|||
Rapport de durabilité
Environnement
Synthèse des résultats LIFE 360 Traçabilité et Transparence
1.3
Formation et LIFE Academy
La singularité de la démarche de la LIFE Academy est de viser,
```

**[S4] LVMH | pages 124, 125** (`LVMH-2025-00504`)

```text
|**Méthode**|Plan d’action de l’UE en faveur<br>de l’économie circulaire|Plan d’action de l’UE en faveur<br>de l’économie circulaire|Plan d’action de l’UE en faveur<br>de l’économie circulaire|
|**Parties prenantes**|Fournisseurs du Groupe|Fournisseurs du Groupe|Fournisseurs du Groupe|
|**Modification**<br>**de l’objectif**<br>**ou changement**<br>**méthodologique**|Non|Cet objectif vraisemblablement<br>non atteint en 2026 fera l’objet<br>d’une révision au cours<br>de l’année 2026|Non|
|**Indicateurs**<br>**de performance**<br>**associés**|Nombre de produits alignés avec<br>les critères d’éco‑conception LIFE 360<br>pour les produits de l’activité Mode et<br>Maroquinerie et Parfums et Cosmétiques|Quantité de plastique fossile<br>vierge utilisé dans les<br>emballages clients|Quantité de matières premières<br>d’origine recyclée utilisée<br>dans les emballages clients|
Rapport de durabilité
Environnement
6.1.4
Indicateurs et résultats
Gestion des métriques liés à l’éco‑conception et aux ressources entrantes
Ressources entrantes biologiques et techniques utilisées en 2025 par LVMH dont recyclées et certifiées
```

**[S5] LVMH | pages 123** (`LVMH-2025-00494`)

```text
• l’utilisation de matières premières certifiées, recyclées ou issues
de l’agriculture régénératrice ;
• la traçabilité : la connaissance des fournisseurs et du pays
d’origine de la matière première principale ;
• la durée de vie et la fin de vie des produits.
Chaque groupe d’activités a adapté ces critères d’éco‑conception
au regard de ses enjeux environnementaux spécifiques ; des outils
sont en cours de déploiement pour permettre le suivi de ces
critères ainsi que l’évaluation de l’empreinte environnementale
de chaque produit et emballage associé.
LVMH vise également l’arrêt de l’utilisation de plastique vierge
d’origine fossile dans les emballages clients d’ici à 2026. Pour atteindre
cet objectif, les Maisons travaillent à un plan d’action visant :
• l’utilisation de plastiques recyclés ;
• l’utilisation de plastiques biosourcés ;
• la substitution des plastiques par d’autres matériaux.
Au regard du marché des plastiques recyclés, cet objectif nécessite
un ajustement constant du plan d’action (collaboration et
partenariat avec les fournisseurs, formation des équipes… ).
LVMH a également pour objectif, d’ici à 2030, que 70 % des
matériaux d’emballage utilisés par les Maisons (emballages clients)
soient d’origine recyclée et que la totalité des emballages clients
soient recyclables ou réutilisables. Ce plan d’action s’applique
à toutes les Maisons ; il est particulièrement stratégique pour les
Maisons du groupe d’activités Parfums et Cosmétiques qui sont
les principales utilisatrices de plastique dans les emballages clients.
Concernant le programme d’innovation dédié au luxe nouveau
```

**[S6] LVMH | pages 126, 127** (`LVMH-2025-00516`)

```text
|Objectifs|2025|2024|Objectif|
|---|---|---|---|
|**Zéro plastique vierge d’origine fossile dans les emballages clients**|7 401(b)|8 326|0 (2026)|
|Quantité de plastique vierge d’origine fossile dans les emballages clients_(en tonnes)_ (a)||||
|**70 % de matériaux recyclés dans les emballages clients**|49 %|41 %|70 % (2030)|
|Pourcentage de matériaux recyclés dans les emballages||||
|clients pour le verre et le plastique_(en poids)_ (a)||||
|**Éco‑conception produits**||||
|—	 Mode et Maroquinerie|37 %|33 %|100 % (2030)|
|_(Taux de conformité aux critères d’ éco‑conception LIFE 360 en %)_ (a)|(9 461 produits|(3 781 produits||
||évalués)|évalués)||
|—	 Parfums et Cosmétiques|69 %|/||
|_(Taux de conformité aux critères d’ éco‑conception emballage LIFE 360 en %)_|(70 % des|||
||produits évalués)|||
Rapport de durabilité
Environnement
Tableau de la note IPE pour le groupe d’activités Vins et Spiritueux
(a) Ne sont pas intégrés en 2025 : Glenmorangie et Ace of Spades.
6.2
Modalités de gestion des ressources sortantes
6.2.1
Politique liée à la longévité accrue des produits
```

**[S7] LVMH | pages 262, 263** (`LVMH-2025-01084`)

```text
|Consommation moyenne des boutiques_(en kWh/m²)_|(RDD – Environnement, §2.4.4)|341|334|
|Niveau de déploiement de systèmes de management environnemental|(RDD – Environnement, §1.2.3)|85 %|74 %|
|certifiés (ISO 14001, EarthCheck, LWG)_(% surfaces)_||||
|Quantité de plastique vierge d’origine fossile dans les emballages remis|(RDD – Environnement, §1.2.3)|7 401|8 326|
|aux clients_(en tonnes)_||||
|Pourcentage de matériaux recyclés dans les emballages clients|(RDD – Environnement, §1.2.3)|49 %|41 %|
|pour le verre et le plastique_(en % du poids)_||||
|Quantité de déchets opérationnels produits_(Sites et Boutiques – (en tonnes))_|(RDD – Environnement, §6.3.4)|129 005|157 780|
Facteurs et gestion des risques
Plan de vigilance
261
Document d’enregistrement universel 2025
|Col1|Sections du RDD|2025|2024|
|---|---|---|---|
|Taux de valorisation des déchets opérationnels non‑dangereux (Non éliminés)|(RDD – Environnement, §6.3.4)|76 %|76 %|
|Quantités de déchets et matières valorisées par la plateforme CEDRE|(RDD – Environnement, §6.3.4)|3 646|3 799|
```

**[S8] LVMH | pages 133** (`LVMH-2025-00548`)

```text
Rapport de durabilité
Environnement
Dans le cadre de sa politique de gestion des déchets, le groupe
LVMH et ses Maisons collectent les données relatives à l’ensemble
des déchets produits sur les sites opérés.
et les déchets solides mélangés. Ils regroupent comme principaux
matériaux le bois, les métaux, le papier, carton, plastique et verre.
Les déchets dangereux incluent les emballages vides souillés, les
déchets électriques et électroniques, batteries, boues et liquides
divers utilisés lors de la production.
Les déchets non‑dangereux incluent les déchets biologiques, les
emballages vides, les composants produits, les boues et liquides,
Quantité de déchets opérationnels produits en 2025
(a) L’ensemble des données, réelles et simulées, sont intégrées pour les sites de production, logistiques, administratifs et les boutiques en 2025.
(b) Les données 2024 incluent les données réelles et simulées des sites de production, logistiques et administratifs et les boutiques.
(c) Concernant les évolutions des déchets produits par les sites : pour le groupe d’activités Vins et Spiritueux, la baisse de déchets est due à une baisse de l’activité de Glenmorangie.
Pour le groupe d’activités Mode et Maroquinerie, la variation est due à une augmentation du nombre de sites LVMH Métiers d’Art intégrés au reporting. Pour le groupe d’activités
Parfums et Cosmétiques, la variation est due à une amélioration du reporting. Concernant les évolutions des déchets produits par les boutiques, la variation est due à une amélioration
du reporting sur les boutiques Sephora.
```

**[S9] LVMH | pages 123** (`LVMH-2025-00495`)

```text
soient recyclables ou réutilisables. Ce plan d’action s’applique
à toutes les Maisons ; il est particulièrement stratégique pour les
Maisons du groupe d’activités Parfums et Cosmétiques qui sont
les principales utilisatrices de plastique dans les emballages clients.
Concernant le programme d’innovation dédié au luxe nouveau
et au risque de tension autour des matériaux rares utilisés pour
la confection de produits exclusifs dans les groupes d’activités
Mode et Maroquinerie et Montres et Joaillerie, LVMH déploie :
• une politique de Recherche et Développement portée
par LVMH Gaïa, moteur de recherche et d’innovation
scientifique du Groupe dédiée aux enjeux environnementaux
et d’innovation technologique du luxe. Les centres de
recherche Robert-Jean de Vogüé de Moët Hennessy et Hélios
des Parfums et Cosmétiques LVMH participent également
à ces travaux. D’ores et déjà des projets sont menés sur le
développement de protéines ou de pierres de synthèse ;
• des démarches d’éco‑conception qui intègrent des indicateurs
sur l’origine et la certification des matières utilisées.
6.1.2
Actions et ressources mobilisées
Afin de piloter les démarches et les objectifs d’éco‑conception
ainsi que de réduction de l’utilisation des ressources entrantes,
LVMH et les Maisons du Groupe déploient les outils suivants qui
représentent des dépenses annuelles de l’ordre de 500 000 euros :
• Parfums et Cosmétiques : les Maisons ont déployé l’IFE
(Indice de Performance Environnementale de la Formulation)
et l’IPE (Indice de Performance Environnementale des
```

**[S10] LVMH | pages 124** (`LVMH-2025-00503`)

```text
|**Cible**|100 % des nouveaux produits<br>éco‑conçus en 2030|Zéro plastique d’origine fossile<br>vierge dans les emballages clients|70 % de matières premières d’origine<br>recyclée dans les emballages clients|
|**Année cible**|2030|2026|2030|
|**Périmètre**|Tous les produits et/ou emballages des<br>groupes d’activités Mode et Maroquinerie,<br>Parfums et Cosmétiques, Vins et Spiritueux<br>et Montres et Joaillerie|Tous les emballages<br>clients du Groupe|Tous les emballages clients<br>en verre et plastique du Groupe|
|**Valeur**<br>**de référence**|0|8 632|38|
|**Unité**|Pourcentage de référence produit|Tonnes|En pourcentage|
|**Année de référence**|2019|2021|2021|
|**Méthode**|Plan d’action de l’UE en faveur<br>de l’économie circulaire|Plan d’action de l’UE en faveur<br>de l’économie circulaire|Plan d’action de l’UE en faveur<br>de l’économie circulaire|
|**Parties prenantes**|Fournisseurs du Groupe|Fournisseurs du Groupe|Fournisseurs du Groupe|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-05#1 : p126 : « …e|1 120|1 739|441|120|62|133|1| |Distribution sélective|294|10 732|1 498|89|58|1|-| |Autres activités|-|14|-|-|-|-|-| |**Total**|**162 805(b)**|**43 370(b)**|**9 167**|**3 304**|**3 322**|**1 621**|**206**| |Dont recyclé_(en %)_|52 %|52 %|17 %|5 %|51 %|1 %|-| |Objectifs|2025|2024|Objectif| |---|---|---|---| |**Zéro plastiqu… »
- t-lvmh-05#2 : p126 : « …1|-| |Autres activités|-|14|-|-|-|-|-| |**Total**|**162 805(b)**|**43 370(b)**|**9 167**|**3 304**|**3 322**|**1 621**|**206**| |Dont recyclé_(en %)_|52 %|52 %|17 %|5 %|51 %|1 %|-| |Objectifs|2025|2024|Objectif| |---|---|---|---| |**Zéro plastique vierge d’origine fossile dans les emballages clients**|7 401(b)|8 326|0 (2… »
- t-lvmh-05#3 : p126 (fait texte : voir la page)
- t-lvmh-05#4 : p126 : « …allage(a)**| |Vins et Spiritueux|147 439|6 509|562|1 064|153|1 418|1| |Mode et Maroquinerie|511|19 718|153|385|2 930|13|3| |Parfums et Cosmétiques|13 441|4 658|6 513|1 646|119|56|201| |Montres et Joaillerie|1 120|1 739|441|120|62|133|1| |Distribution sélective|294|10 732|1 498|89|58|1|-| |Autres activités|-|14|-|-|-|-|-| |*… »

### Correctness

- [ ] oui [ ] non — [t-lvmh-05#1] (requis) Poids total de plastique dans les emballages clients en 2025 — valeur : 9167 tonnes — période : 2025 ; périmètre : Groupe LVMH → **absent**, contexte : oui — La réponse indique le plastique vierge (7 401 tonnes) mais ne mentionne pas le poids total de plastique (9 167 tonnes).
- [ ] oui [ ] non — [t-lvmh-05#2] (requis) Part de plastique recyclé — valeur : 17 % — période : 2025 ; périmètre : Groupe LVMH → **incorrect**, contexte : oui — La réponse indique 49 % pour le verre et le plastique, alors que le fait de référence demande la part de plastique recyclé uniquement (17 %).
- [ ] oui [ ] non — [t-lvmh-05#3] (requis) Le groupe d'activités qui en utilise le plus est Parfums et Cosmétiques — période : 2025 ; périmètre : Groupe LVMH → **correct**, contexte : oui — La réponse identifie correctement Parfums et Cosmétiques comme l'activité utilisant le plus de plastique.
- [ ] oui [ ] non — [t-lvmh-05#4] (optionnel) Plastique des Parfums et Cosmétiques — valeur : 6513 tonnes — période : 2025 ; périmètre : Parfums et Cosmétiques → non jugé (compté absent)
- [ ] oui [ ] non — affirmation supplémentaire « La quantité de plastique vierge d'origine fossile dans les emballages remis aux clients par LVMH est de 7 401 tonnes. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % en 2025. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients par LVMH est de 7 401 tonnes. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'activité qui en concentre le plus est Parfums et Cosmétiques. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Quantité de plastique vierge d'origine fossile dans les emballages remis aux clients en 2025 : 7 401 tonnes. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 1, citation [S6] → **inutile**
- [ ] oui [ ] non — affirmation 1, citation [S7] → **inutile**
- [ ] oui [ ] non — affirmation 2 « Pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique en 2025 : 49 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2, citation [S6] → **inutile**
- [ ] oui [ ] non — affirmation 2, citation [S7] → **inutile**
- [ ] oui [ ] non — affirmation 3 « Les Maisons du groupe d'activités Parfums et Cosmétiques sont les principales utilisatrices de plastique dans les emballages clients. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S5] → utile
- [ ] oui [ ] non — affirmation 3, citation [S9] → **inutile**

## 19. t-bnp-04 (abstention sur question avec réponse, BNP Paribas)

**Question** : Chez BNP Paribas, quel membre du Conseil d'administration a touché la rémunération d'administrateur la plus élevée au titre de 2025, et de combien a-t-elle progressé sur un an ?

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent pas le détail nominatif des rémunérations individuelles des administrateurs du Conseil d'administration de BNP Paribas au titre de 2025 permettant d'identifier qui a touché la rémunération d'administrateur la plus élevée ni son évolution sur un an.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 97** (`BNP_Paribas-2025-00388`)

```text
que celles des Présidents du CAC 40.
Conformément à la loi, le montant global de la rémunération des
administrateurs est fixé par l’Assemblée Générale des actionnaires.
Considérant l’ensemble de ces éléments, le Conseil a décidé de
prendre en compte une augmentation correspondant environ à la
moitié de la dérive capitalisée de l’inflation entre 2014 et 2025.
Il a constaté qu’une telle augmentation du salaire fixe de M. Jean
Lemierre continuerait à le situer en deçà du troisième quartile dans
le panel de ses pairs européens (Barclays, Crédit Agricole, Deutsche
Bank, HSBC, Intesa SanPaolo, Société Générale, UBS et Unicredit).
er
Aussi, le Conseil propose, sous réserve de l’approbation par
l’Assemblée Générale du 12   mai 2026, une revalorisation de la
rémunération fixe du Président du Conseil d’administration de
BNP Paribas, pour la porter à 1 100 000 euros bruts, effective au
1  janvier 2026.
Le montant individuel de la rémunération des administrateurs est
fixé par le Conseil d’administration sur proposition du Comité des
rémunérations. Il est composé d’une part forfaitaire et d’une part
déterminée en fonction de la participation effective, quelle qu’en soit
la modalité, aux séances. Il est majoré pour les administrateurs
résidant à l’étranger sauf dans le cas où ces derniers peuvent
participer aux séances du Conseil d’administration par un moyen de
télécommunication. La participation effective à l’un des quatre
Comités spécialisés donne droit à une rémunération supplémentaire.
Celle‑ci est majorée pour les administrateurs participant au CCIRC et
au Comité des comptes, ainsi qu’à la séance conjointe entre ces deux
```

**[S2] BNP Paribas | pages 679, 680** (`BNP_Paribas-2025-02945`)

```text
|En millions d’euros, au|31 décembre 2025|31 décembre 2024|
|---|---|---|
|Instruments financiers reçus en garantie (hors pensions)|265 246|292 539|
INFORMATIONS SUR LES COMPTES SOCIAUX AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers des comptes sociaux
Note 5 RÉMUNÉRATIONS ET AVANTAGES CONSENTIS AU PERSONNEL
5.a
FRAIS DE PERSONNEL
L’effectif de BNP Paribas SA se répartit de la façon suivante :
TOTAL BNP PARIBAS SA
68 651
65 460
bénéficieront au moment de leur départ en retraite d’une rente ou
d’un capital venant s’ajouter aux pensions servies par les régimes
nationaux.
Rémunérations versées aux administrateurs au
titre de leur mandat au cours de
l’exercice 2025
À l’étranger, les plans à prestations définies ayant été fermés dans la
plupart des pays aux nouveaux collaborateurs, ceux‑ci se voient offrir
le bénéfice de plans de pension à cotisations définies.
Le montant de la rémunération liée au mandat d’administrateur
versée à l’ensemble des membres du Conseil d’administration en
2025 s’élève à 1 945 342 euros. Ce montant était de 1 850 000 euros
en 2024.
Les montants versés au titre des régimes à cotisations définies
français et étrangers sont de 441   millions d’euros pour
l’exercice 2025, contre 426 millions d’euros pour l’exercice 2024.
Rémunération attribuée aux dirigeants
mandataires sociaux au titre de 2025
Régimes à prestations définies
Les rémunérations attribuées en   2025 aux dirigeants mandataires
```

**[S3] BNP Paribas | pages 314, 315** (`BNP_Paribas-2025-01340`)

```text
leurs conjoint et enfants à charge s’élève à 3 875 019 euros (4 628
369 euros au 31 décembre 2024). Ces prêts constitutifs d'opérations
courantes ont été consentis à des conditions normales.
Le montant de la rémunération liée au mandat d’administrateur
versée à l’ensemble des membres du Conseil d’administration en
2025 s’élève à 1 945 342 euros. Ce montant était de 1 850 000 en
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
312
|En euros Exercice 2025|Exercice 2024|
|---|---|
|Rémunération brute||
|Rémunération brute versée au cours de l’exercice y compris avantages en nature<br>11 540 951|11 064 899|
|Rémunération liée au mandat d’administrateur (versée aux organisations syndicales, le cas échéant)<br>518 457|519 062|
|Prévoyance et couverture santé : primes versées par BNP Paribas dans l’année<br>29 049|28 179|
|Avantages postérieurs à l’emploi<br>1 254 010|1 207 702|
|Paiements à base d’actions : plan de rémunération à long terme conditionnel (PRLT) en juste valeur à<br>la date d’attribution<br>2 062 158|1 185 001|
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
Relations entre les sociétés consolidées
du Groupe
8.j
RELATIONS AVEC LES AUTRES PARTIES
LIÉES
```

**[S4] BNP Paribas | pages 73** (`BNP_Paribas-2025-00291`)

```text
renouvellement des mandats d’administrateur arrivant à
échéance en 2025 de M. Jean‑Laurent Bonnafé et de M
Lieve
Logghe. Il n’a pas été proposé de renouveler les mandats
d’administrateur de M
Marion Guillou, du fait de douze ans
de mandat chez BNP Paribas, et de M. Michel Tilmant, du fait de
plus de douze ans de mandat chez BNP Paribas, ces derniers ne
répondant plus aux critères du Code de gouvernement
d’entreprise définissant un administrateur indépendant ;
■
■
me
me
me
a proposé au Conseil d’administration de soumettre au vote de
l’Assemblée Générale des actionnaires les nominations en tant
qu’administrateurs de M
Valérie Chort et MM.   Bertrand
de Mazières, Nicolas Peter et Guillaume Poupard, après s’être
assuré qu’ils remplissaient les critères définis par la Politique
d’aptitude ;
■
a passé en revue la situation de chacun des administrateurs et
a décidé de proposer au Conseil d’administration, à compter de
l’Assemblée Générale des actionnaires du 13 mai 2025 :
a nommé, à compter de l’Assemblée Générale des
actionnaires du 13 mai 2025, M
Valérie Chort, membre
du Comité des comptes et du Comité des rémunérations,
M
Lieve Logghe, membre du Comité de gouvernance,
d’éthique, des nominations et de la RSE, M.   Bertrand
de   Mazières, membre du Comité des comptes et du
Comité de contrôle interne, des risques et de la
conformité, M.   Nicolas Peter, membre du Comité des
comptes et du Comité des rémunérations et M. Guillaume
Poupard, membre du Comité de contrôle interne, des
risques et de la conformité ;
■
me
la nomination de M
```

**[S5] BNP Paribas | pages 97, 98** (`BNP_Paribas-2025-00391`)

```text
actionnaires de BNP   Paribas du 14   mai 2024 a décidé que ce
plafonnement serait fixé à deux fois le montant de la rémunération
fixe pour une durée de trois ans.
Pour les besoins du calcul du ratio précité, un taux d’actualisation
pourra en outre être appliqué à un quart au plus de la rémunération
variable totale pour autant que le paiement s’effectue sous la forme
d’instruments après une période de différé d’au moins cinq ans,
conformément aux dispositions de l’article   L.511‑79 du Code
monétaire et financier.
Le Conseil d’administration a constaté que la rémunération du
Président du Conseil d’administration de BNP   Paribas n’a pas été
révisée depuis le 1
décembre 2014, date à laquelle le Conseil
d’administration a nommé M.   Jean Lemierre, Président du Conseil
d’administration et a décidé qu’il bénéficierait d’une rémunération
fixe annuelle d’un montant de 950 000 euros bruts.
Il a intégré dans sa réflexion l’intensification, au cours du temps, de
la charge de travail du Président, tant au sein du Conseil qu’en
termes de représentativité de la banque que ce soit en interne ou en
externe dans les instances internationales et vis-à-vis des grands
clients du Groupe.
Le Conseil d’administration a analysé sa rémunération au regard de
l’évolution de l’inflation et de celle des rémunérations des
collaborateurs de BNP Paribas SA en France depuis 2014.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
95
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
1.
Rémunération fixe
La rémunération annuelle fixe du Directeur Général, M. Jean‑Laurent
```

**[S6] BNP Paribas | pages 52** (`BNP_Paribas-2025-00211`)

```text
Mandats exercés au 31 décembre des exercices précédents
(Les sociétés mentionnées sont les têtes des groupes dans lesquels les fonctions sont exercées.)
2024 :
Administratrice : BNP Paribas
Au 31 décembre 2025.
(1)
(*) Société cotée.
Michel TILMANT (jusqu’au 13 mai 2025)
Fonction principale : Administrateur de sociétés
(1)
(*)
(1)
er
Né le 21 juillet 1952
Nationalité : Belge
Dates de début et de fin de mandat : 17 mai 2022 – AG 2025
Date du 1  mandat d’administrateur : 12 mai 2010
(M. Michel Tilmant a exercé les fonctions de censeur de BNP Paribas
du 4 novembre 2009 au 11 mai 2010)
(1)
(1)
Nombre d’actions BNP Paribas détenues
: 1 000
Adresse professionnelle :
10 rue du Moulin
B‑1310 LA HULPE
BELGIQUE
(1)
Études
Diplômé de l’Université de Louvain
Mandats
dans des sociétés cotées ou non cotées du Groupe
BNP Paribas, y compris étrangères
BNP Paribas
, administrateur
Autres mandats
dans des sociétés cotées ou non cotées à l’extérieur
du Groupe BNP Paribas, y compris étrangères
Groupe Lhoist SA, administrateur
Foyer Finance SA, administrateur
Participation
aux Comités spécialisés de sociétés françaises ou
étrangères
BNP Paribas, membre du Comité de contrôle interne, des risques et de
la conformité
Groupe Lhoist SA, Président du Comité d’audit
Autres
Royal Automobile Club of Belgium, membre du Conseil
d’administration
Zoute Automobile Club, membre du Conseil d’administration
Mandats exercés au 31 décembre des exercices précédents
```

**[S7] BNP Paribas | pages 112** (`BNP_Paribas-2025-00463`)

```text
|(paiement intégralement<br>différé à cinq ans)|La durée du PRLT est fixée à cinq ans. Les deux conditions propres au PRLT, l’une<br>reconnaissant la progression intrinsèque de l’action BNP   Paribas et l’autre, sa<br>surperformance potentielle par rapport à ses pairs, représentent deux fractions égales<br>permettant d’en mesurer les effets distincts.|
||Aucun paiement au titre du PRLT ne peut excéder 137,5 % de sa valeur d’attribution.|
|Rémunération liée au mandat<br>d’administrateur|77 391 M.   Jean‑Laurent BONNAFÉ perçoit une rémunération au titre de son mandat<br>d’administrateur de BNP Paribas SA.|
|Rémunération exceptionnelle<br>Options d’actions attribuées au<br>cours de l’exercice|Néant<br>Néant|
|Actions de performance<br>attribuées au cours de l’exercice|Néant|
|Avantages en nature|6 267 M. Jean‑Laurent BONNAFÉ dispose d’une voiture de fonction. Ce montant inclut également la|
||cotisation patronale de 1 360 euros versée par BNP Paribas SA pour l’exercice 2025 au titre<br>de la couverture complémentaire mise en place au bénéfice des membres du Comité<br>Exécutif du Groupe, offrant un capital complémentaire de 1,10 million d’euros en cas de<br>décès ou d’invalidité permanente totale.|
|**TOTAL**|**5 655 408**|
```

**[S8] BNP Paribas | pages 63** (`BNP_Paribas-2025-00256`)

```text
des nationalités, l’âge et l’ancienneté, qui s’ajoutent aux critères de
qualités personnelles et collectives
.
l’équilibre en termes d’âge et d’ancienneté est respecté.
■
Ainsi, au 31 décembre 2025 :
le Conseil d’administration compte 16 membres
;
■
(2)
■
(3)
le pourcentage de femmes s’élève à 46 % en excluant les trois
administrateurs représentant les salariés ou les salariés
actionnaires
(et à 50   % en incluant l’ensemble des
administrateurs) ;
Le tableau ci‑dessous reflète cette diversité au sein du Conseil d’administration et présente les apports plus spécifiques de chacun des administrateurs.
(1)
(2)
(3)
(4)
(5)
(6)
Titre VI « Compétences et diversité des membres du Conseil d’administration » de la Politique d’aptitude.
Dont un administrateur exécutif (M. Jean‑Laurent Bonnafé, Administrateur Directeur Général) et quinze administrateurs non exécutifs.
En application des dispositions du Code de commerce.
Amérique du Nord, Amérique latine, Asie, Europe.
Allemande, belge, canadienne, française et néerlandaise.
Ces cinq administrateurs représentent 30 % au moins du nombre total d’administrateurs et 40 % au moins du nombre d’administrateurs nommés par l’Assemblée Générale
(hors administrateurs représentant les salariés).
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
61
|Administrateur<br>Jean LEMIERRE<br>(Président)|Âge(1) Sexe Nationalité Domaines de compétence Terme du mandat<br>75 M Française Banque/Finance 2026<br>Risques/Suivi de la règlementation<br>Marche internationale des affaires|
```

**[S9] BNP Paribas | pages 110** (`BNP_Paribas-2025-00449`)

```text
DE CE MÊME EXERCICE À M. JEAN LEMIERRE, PRÉSIDENT DU CONSEIL D’ADMINISTRATION, SOUMIS AU VOTE DES
ACTIONNAIRES (montants en euros)
➤
a. Éléments de rémunération attribués au titre de l’exercice 2025 à M. Jean LEMIERRE, Président du Conseil d’administration
TOTAL
1 033 279
➤
b. Éléments de rémunération versés à M. Jean LEMIERRE, Président du Conseil d’administration, au cours de l’exercice 2025
au titre d’exercices précédents (ayant fait l’objet d’un vote des actionnaires lors de leur attribution)
Montants versés en 2025
Néant
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
108
```

**[S10] BNP Paribas | pages 110** (`BNP_Paribas-2025-00448`)

```text
Après application du taux d’actualisation aux montants attribués de
rémunérations variables en instruments différés à cinq ans (facteur
d’actualisation de 50,95   % conformément aux orientations de
l’Autorité
bancaire
européenne
sur
l’application
du
taux
d’actualisation notionnel pour la rémunération variable, publiées le
27 mars 2014), le ratio entre la rémunération variable totale et la
rémunération fixe s’élève à 1,78 pour le Directeur Général
M.   Jean‑Laurent Bonnafé, 1,77 et 1,78 respectivement pour
MM. Yann Gérardin et Thierry Laborde en leur qualité de Directeurs
Généraux délégués au titre de l’exercice 2025.
Rémunération versée ou attribuée par une entreprise
comprise dans le périmètre de consolidation
Aucune rémunération n’a été versée ou attribuée aux mandataires
sociaux par une entreprise comprise dans le périmètre de
consolidation de BNP Paribas au sens de l’article L.233‑16 du Code
de commerce.
Synthèse des éléments de rémunération versés au cours de l’exercice 2025 ou attribués au titre de ce même exercice
aux dirigeants mandataires sociaux
➤TABLEAU N° 1 : ÉLÉMENTS DE RÉMUNÉRATION VERSÉS AU COURS DE L’EXERCICE 2025 OU ATTRIBUÉS AU TITRE
DE CE MÊME EXERCICE À M. JEAN LEMIERRE, PRÉSIDENT DU CONSEIL D’ADMINISTRATION, SOUMIS AU VOTE DES
ACTIONNAIRES (montants en euros)
➤
a. Éléments de rémunération attribués au titre de l’exercice 2025 à M. Jean LEMIERRE, Président du Conseil d’administration
TOTAL
1 033 279
```

</details>

**Preuves de référence** (pages du PDF) :

- t-bnp-04#1 : p104 (fait texte : voir la page)
- t-bnp-04#2 : p104 (valeur non localisée automatiquement)
- t-bnp-04#3 : p104 (valeur non localisée automatiquement) ; p104 : « …LEPOULTIER Vanessa 95 872 111 782 LOGGHE Lieve 130 391 144 176 (6) LOMBARD Marie‑Christine 97 206 103 238 (7) De MAZIÈRES Bertrand N.A. 82 137 NOYER Christian 147 356 178 070 (7) PETER Nicolas N.A. 77 444 (7) POUPARD Guillaume N.A. 79 369 SCHWARZER Daniela 179 220 157 197 (8) STRAATHOF Annemarie 84 223 132 693 (9) TILMANT Mi… »

### Correctness

- [ ] oui [ ] non — [t-bnp-04#1] (requis) L'administrateur le mieux rémunéré au titre de 2025 est Christian Noyer — période : 2025 ; périmètre : administrateurs de BNP Paribas → **absent**, contexte : non — L'assistant a déclaré ne pas avoir l'information et n'a pas identifié Christian Noyer.
- [ ] oui [ ] non — [t-bnp-04#2] (requis) Montant versé à Christian Noyer au titre de 2025 — valeur : 178070 € — période : 2025 ; périmètre : Christian Noyer → **absent**, contexte : non — L'assistant a déclaré ne pas avoir l'information et n'a pas fourni le montant.
- [ ] oui [ ] non — [t-bnp-04#3] (requis) Progression du montant de Christian Noyer entre 2024 et 2025 — calcul : a - b = 30714 € avec a = 178070 € (montant au titre de 2025), b = 147356 € (montant au titre de 2024) ; tolérance ±max(0.5 ; 1%) — période : 2025 vs 2024 ; périmètre : Christian Noyer → **absent**, contexte : non — L'assistant a déclaré ne pas avoir l'information et n'a pas fourni la progression.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 20. t-lvmh-08 (abstention sur question avec réponse, LVMH)

**Question** : Quand LVMH finit par verser un complément de prix différent de ce qu'il avait estimé pour une participation mise en équivalence, l'écart pèse-t-il sur son résultat ?

**Statut** `abstain`. **Réponse** : Les extraits fournis décrivent les principes de comptabilisation des paiements conditionnés par la réalisation de performances futures (earn out) pour les participations mises en équivalence (notamment l'inclusion du montant estimé dans le coût initial d'acquisition en contrepartie d'un passif financier), mais ne précisent pas si l'écart constaté au moment du versement d'un complément de prix différent de l'estimation pèse ou non sur le résultat de LVMH.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 345, 346** (`LVMH-2025-01388`)

```text
• en résultat financier pour les opérations de nature financière.
Les sociétés sous contrôle conjoint, ainsi que les sociétés dans
lesquelles le Groupe exerce une influence notable sont consolidées
selon la méthode de la mise en équivalence. Ces entités, bien que
sous contrôle conjoint, sont pleinement intégrées aux activités
opérationnelles du Groupe. LVMH présente leur résultat net,
ainsi que celui des activités mises en équivalence (voir Note 8),
sur une ligne distincte au sein du résultat opérationnel courant.
Les pertes et gains de change résultant de la conversion et de
l’élimination d’opérations ou créances et dettes intra-Groupe
exprimées dans une monnaie différente de la monnaie
fonctionnelle de la société concernée sont enregistrés au compte
de résultat, à moins qu’ils ne proviennent d’opérations de
financement intra-Groupe à long terme pouvant être considérées
comme des opérations en capital : ils sont dans ce cas inscrits
dans les capitaux propres, en « Écarts de conversion ».
Lorsqu’un investissement dans une participation consolidée
selon la méthode de mise en équivalence prévoit un paiement
conditionné par la réalisation de performances futures (« earn
out »), le montant estimé du paiement conditionnel futur
est inclus dans le coût initial d’acquisition inscrit au bilan en
contrepartie d’un passif financier. La différence éventuelle entre
343
Document d’enregistrement universel 2025
États financiers
Annexe aux comptes consolidés
• pour les couvertures à caractère financier, en Résultat financier,
au sein des Autres produits et charges financiers.
Les instruments dérivés affectés à la couverture d’opérations
commerciales, financières ou patrimoniales sont comptabilisés
au bilan à leur valeur de marché (voir Note 1.10) à la date de
```

**[S2] LVMH | pages 336, 337** (`LVMH-2025-01358`)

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

**[S3] LVMH | pages 438, 439** (`LVMH-2025-01924`)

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

**[S4] LVMH | pages 365, 366** (`LVMH-2025-01480`)

```text
|par des sociétés mises en équivalence|(15)|_(3)_|(67)|_(26)_|(98)||
|Autres, y compris transferts|(12)|_1 _|15|_2_|8|_5_|
|**Part dans l’actif net des participations**|||||||
|**mises en équivalence au 31 décembre**|**1 214**|**_ 479_**|**1 343**|**_ 498_**|**991**|**_ 495_**|
États financiers
Annexe aux comptes consolidés
9.
INVESTISSEMENTS FINANCIERS
(a) Dont 44 millions enregistrés au sein des Autres éléments du résultat global et - 14 millions en Résultat financier (voir Note 1.17).
sa détention à 21,95 % du capital et des droits de vote de Double R,
l’entité holding de contrôle de Moncler, propriété de M. Ruffini.
Double R détient 18,23 % de Moncler.
Les effets des variations de périmètre de 2024 étaient relatifs
à la première consolidation de diverses acquisitions réalisées
antérieurement mais non encore consolidées au 31 décembre
2023, ainsi qu’à la mise en équivalence d’une participation
financière (voir Note 8).
Au 31 décembre 2025, le montant des titres en attente de
consolidation est peu significatif ; l’essentiel de ces investissements
fera l’objet d’une consolidation en 2026.
Conformément à l’accord conclu en septembre 2024 avec Remo
Ruffini, Président‑directeur général de Moncler, LVMH a porté
10. AUTRES ACTIFS NON COURANTS
(a) Voir Note 23.
11.
STOCKS ET EN‑COURS
364
Document d’enregistrement universel 2025
```

**[S5] LVMH | pages 344** (`LVMH-2025-01384`)

```text
des dépréciations et amortissements des marques et enseignes.
Il s’agit également, s’ils sont significatifs, des effets de certaines
transactions inhabituelles, telles les plus ou moins‑values de
cession d’actifs immobilisés, les frais de restructuration, les frais
liés à des litiges, ou tout autre produit ou charge non courants
susceptibles d’affecter la comparabilité du résultat opérationnel
courant d’une période à l’autre.
Tableau de variation de trésorerie
Le déploiement de ce programme se traduit dans les comptes de
LVMH à travers les investissements opérationnels, les dépenses de
recherche et développement, ainsi que les dépenses de mécénat.
En outre, le résultat opérationnel courant sera notamment
impacté à travers l’évolution du prix des matières premières, des
coûts de production, de transport et de distribution, ainsi que
des coûts liés à la fin de vie des produits.
Les effets à court terme ont été intégrés au niveau des plans
stratégiques du Groupe, sur la base desquels sont réalisés les tests
de dépréciation des actifs incorporels à durée de vie indéfinie
(voir Note 5). Les effets de ces changements à long terme ne sont
pas chiffrables à ce stade.
La variation de la trésorerie issue des opérations d’exploitation
est déterminée sur la base du résultat opérationnel, qui est ajusté
des transactions n’ayant aucun effet sur la trésorerie. En outre :
• les dividendes reçus sont présentés en fonction de la nature des
participations concernées, soit, pour les sociétés consolidées
par mise en équivalence, au sein de la Variation de la trésorerie
342
```

**[S6] LVMH | pages 430, 431** (`LVMH-2025-01893`)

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

**[S7] LVMH | pages 365** (`LVMH-2025-01479`)

```text
|**Part dans l’actif net des participations**<br>**mises en équivalence au 1er janvier**<br>Part dans le résultat de la période<br>Dividendes versés<br>Effets des variations de périmètre<br>Effets des souscriptions<br>aux augmentations de capital<br>Effets des variations de change|**1 343**<br>75<br>(86)<br>(15)<br>13<br>(89)|**_ 498_**<br>_20_<br>_(22)_<br>_3 _<br>_1 _<br>_(19)_|**991**<br>28<br>(55)<br>379<br>22<br>30|**_ 495_**<br>_18_<br>_(11)_<br>_-_<br>_11_<br>_9_|**1 066**<br>7<br>(50)<br>63<br>11<br>(16)|**_ 496_**<br>_4_<br>_(9)_<br>_-_<br>_5_<br>_(6)_|
|Effet des dépréciations des écarts|||||||
|d’acquisition et marques enregistrées|||||||
|par des sociétés mises en équivalence|(15)|_(3)_|(67)|_(26)_|(98)||
|Autres, y compris transferts|(12)|_1 _|15|_2_|8|_5_|
```

**[S8] LVMH | pages 341** (`LVMH-2025-01371`)

```text
|Gains et pertes enregistrés<br>en capitauxpropres||||1 357||(228)|17|49||1 195|75<br>1 270|
|Résultat net|||||||||12 550|12 550|408<br>12 958|
|**Résultatglobal**|**-**|**-**|**-**|**1 357**|**-**|**(228)**|**17**|**49**|**12 550**|**13 745**|**483**<br>**14 228**|
|Charges liées aux plans d’actions<br>gratuites et assimilés|||||||||187|187|4<br>191|
|(Acquisitions)/cessions<br>d’actions LVMH|||(235)||||||(56)|(292)|-<br>(292)|
|Augmentation de capital<br>réservée aux salariés<br>200 000|-|53||||||||53|- <br>53|
|Annulation d’actions LVMH<br>(1 906 700)|(1)|(530)|1 585||||||(1 054)|-|- <br>-|
|Augmentations de<br>capital des filiales||||||||||-|33<br>33|
|Dividendes et acomptes versés|||||||||(6 492)|(6 492)|(556)<br>(7 048)|
```

**[S9] LVMH | pages 442, 443** (`LVMH-2025-01941`)

```text
|(en millions d’euros)|Montant<br>notionnel (a)|À|1 an au plus|De|1 à 5 ans|Échéancier<br>À plus de 5 ans|Valeur de<br>marché (b)|
|---|---|---|---|---|---|---|---|
|Dollar US|2 367,6||2 367,6||-|-|(33,6)|
|Livre sterling|974,1||-||974,1|-|(31,0)|
|**Couverture des positions financières**|**3 341,7**||**2 367,6**||**974,1**|**-**|**(64,7)**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
21. AUTRES INFORMATIONS
21.1
Engagements d’achat de titres de participation
Ce chiffre inclut les effets du Protocole d’Accord intervenu le
20 janvier 1994 entre LVMH et Diageo, par lequel LVMH s’est
engagé à acheter à Diageo ses participations de 34 % dans les
sociétés Moët Hennessy SAS et Moët Hennessy International SAS,
sous préavis de 6 mois, pour un montant égal à 80 % de leur
valeur à la date d’exercice de la promesse.
Les engagements d’achat de titres de participation s’élèvent à
6 913 millions d’euros ; ce montant représente les engagements
contractuels pris par le Groupe pour l’achat de titres de minoritaires
dans des sociétés consolidées, prises de participation, participations
complémentaires dans des sociétés non consolidées, ou pour le
paiement de compléments de prix éventuels pour des opérations
réalisées.
21.2
```

**[S10] LVMH | pages 341** (`LVMH-2025-01370`)

```text
|Annulation d’actions LVMH<br>(1 208 939)||(759)|759|||||||-|- <br>-|
|Augmentations de<br>capital des filiales||||||||||-|19<br>19|
|Dividendes et acomptes versés|||||||||(6 251)|(6 251)|(513)<br>(6 764)|
|Prises et pertes de contrôles<br>dans les entités consolidées||||||||||-|10<br>10|
|Acquisitions et cessions de<br>parts d’intérêts minoritaires|||||||||(38)|(38)|(4)<br>(42)|
|Engagements d’achat<br>de titres de minoritaires|||||||||(594)|(594)|(74)<br>(668)|
|**Au 31 décembre 2023**<br>**502 048 400**|**151**|**530**|**(1 953)**|**1 525**|**-**|**66**|**1 156**|**170**|**59 373**|**61 017**|**1 684**<br>**62 701**|
|Gains et pertes enregistrés<br>en capitauxpropres||||1 357||(228)|17|49||1 195|75<br>1 270|
|Résultat net|||||||||12 550|12 550|408<br>12 958|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-08#1 : p345 (fait texte : voir la page)
- t-lvmh-08#2 : p345 (fait texte : voir la page)
- t-lvmh-08#3 : p345 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-lvmh-08#1] (requis) L'écart n'a aucun effet sur le compte de résultat — périmètre : participations mises en équivalence avec earn out → **absent**, contexte : oui — L'assistant a choisi de s'abstenir de répondre, donc le fait est absent.
- [ ] oui [ ] non — [t-lvmh-08#2] (requis) Il est enregistré dans la valeur des participations mises en équivalence — périmètre : participations mises en équivalence → **absent**, contexte : oui — L'assistant a choisi de s'abstenir de répondre, donc le fait est absent.
- [ ] oui [ ] non — [t-lvmh-08#3] (optionnel) Le complément estimé est inclus dans le coût d'acquisition avec un passif financier en contrepartie — périmètre : participations mises en équivalence → **absent**, contexte : oui — L'assistant a choisi de s'abstenir de répondre, donc le fait est absent.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 21. t-saf-09 (abstention sur question avec réponse, Safran)

**Question** : Sur les successions, quelles attentes le Conseil de Safran a-t-il exprimées lors de son évaluation interne de 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas d'informations sur les attentes exprimées par le Conseil de Safran lors de son évaluation interne de 2025 concernant spécifiquement les successions.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 86** (`Safran-2025-00276`)

```text
Le Conseil, lors de sa réunion du 20  mars 2025, a modifié son
règlement intérieur, afin de consacrer sa pratique de suivi de
questions prospectives, notamment liées au digital et aux
nouvelles technologies, pour anticiper la transformation de la
Société et du Groupe à moyen et long terme.
le Directeur Général, et le cas échéant, sur proposition du
Directeur Général, le ou les directeurs généraux délégués ;
2.1.4.2
Règles internes relatives aux opérations nécessitant l’approbation préalable
du Conseil d’administration
Conformément à l’article  19.3 des statuts et à l’article  4 du
règlement intérieur du Conseil d’administration :
◼les opérations suivantes doivent, dans le cadre de l’organisation
●tous investissements, désinvestissements, engagements
de dépense ou de garantie dans le cadre des opérations
et  décisions suivantes, pour autant qu’ils soient, pour la
Société ou pour l’une des sociétés du Groupe, d’un
montant égal ou supérieur à 50 millions d’euros :
– acquérir ou céder des immeubles,
interne de la Société et du Groupe, faire l’objet d’une approbation
expresse préalable du Conseil d’administration avant d’être
engagées par le Directeur Général de Safran, ou une filiale :
– prendre ou céder toutes participations dans toutes sociétés
●les  décisions relatives à une implantation significative en
France ou à l’étranger,
●les décisions de retrait de telles implantations en France ou
à l’étranger,
créées ou à créer, participer à la création de toute société,
groupement et organisme, souscrire à toute émission
d’actions, de parts sociales ou d’obligations, hors opérations
de trésorerie,
– consentir tous échanges, avec ou sans soulte, portant sur
```

**[S2] Safran | pages 148** (`Safran-2025-00502`)

```text
2
GOUVERNEMENT D’ENTREPRISE
Fonctionnement et activités du Conseil d’administration et de ses comités
2.3.7
Évaluation du fonctionnement du Conseil d’administration
Comme recommandé dans le Code de gouvernement d’entreprise
AFEP/MEDEF auquel Safran se réfère, une évaluation sur le
fonctionnement du Conseil d’administration doit être réalisée tous
les  ans. Le code recommande également qu’une évaluation
formalisée du Conseil d’administration soit réalisée tous les
trois  ans au moins, avec pour objectifs de faire le point sur les
modalités de fonctionnement du Conseil, vérifier que les questions
importantes sont convenablement préparées et débattues et
mesurer la contribution effective de chaque administrateur aux
travaux du Conseil d’administration. Elle peut être mise en œuvre,
sous la direction du comité des nominations et des rémunérations
ou d’un administrateur indépendant, avec l'intervention d’un
consultant extérieur. La plus récente évaluation formalisée a eu lieu
au cours des troisième et quatrième trimestres 2024.
146
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Évaluation annuelle interne 2023|Évaluation formalisée avec un consultant<br>extérieur en 2024|Évaluation annuelle interne 2025|
|---|---|---|
|Le processus d’évaluation annuelle 2023|Le Conseil d’administration a décidé pour 2024|Le processus d’évaluation annuelle 2025 a|
|a été lancé en octobre 2023 en deux|(comme en 2021) de se faire assister par|été lancé en octobre 2025 en deux étapes :|
```

**[S3] Safran | pages 315, 316** (`Safran-2025-01142`)

```text
significativement le dispositif de contrôle.
Périmètre d’évaluation
Le dispositif a été déployé sur 186 entités en 2025 permettant de couvrir 99,9 % du chiffre d’affaires consolidé.
L’assurance qualité du contrôle interne
Les commissaires aux comptes examinent chaque année
la  pertinence du contrôle interne sur une sélection de cycles
participant à l’élaboration de l’information comptable et
financière de l’entreprise.
Annuellement, les dirigeants des sociétés de rang  1 adressent
au Directeur Général de Safran une lettre d’affirmation sur le
dispositif de contrôle interne en place dans leur société et dans
leurs filiales dans laquelle ils font mention des travaux annuels
réalisés dans le cadre du contrôle interne et ils s’engagent sur
un plan de progrès pour l’année à venir.
Les auditeurs internes s’attachent à évaluer la pertinence du
dispositif de contrôle interne sur les thèmes audités, la bonne
application des référentiels concernés, ainsi que la véracité
des résultats de tests liés.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
313
4
FACTEURS DE RISQUES
Dispositif de contrôle interne
La sensibilisation et la formation
Dans le cadre de Safran University (§ 5.1.3.1.3), une formation sur le contrôle interne est déployée (présentiel et e-learning) afin
de sensibiliser les salariés aux enjeux, aussi bien financiers qu’opérationnels, du contrôle interne.
4.2.2
Organisation
Missions de la direction de l’Audit et du contrôle interne
L’ensemble vise plus particulièrement à assurer la conformité aux
lois et règlements, l’application des instructions et des orientations
fixées par la direction générale, le bon fonctionnement des
processus internes, notamment ceux concourant à la sauvegarde
de ses actifs et la fiabilité des informations financières.
```

**[S4] Safran | pages 140, 141** (`Safran-2025-00475`)

```text
Ce processus (méthode, principe et étapes) peut demeurer
valable sans devoir nécessiter une revue ou des modifications
sur une fréquence annuelle.
138
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
2
GOUVERNEMENT D’ENTREPRISE
Fonctionnement et activités du Conseil d’administration et de ses comités
Éclairage sur le plan de succession à long terme des dirigeants du Groupe
Cette revue par le comité des nominations et des rémunérations
intervient en principe sur une fréquence annuelle et est
effectuée pour partie en présence du Directeur Général.
Lors de sa réunion du 18  décembre 2025, le comité des
nominations et des rémunérations a procédé à la revue du plan
de succession du comité exécutif du Groupe. Cette revue
permet d’avoir une vision sur le vivier existant de talents en
interne, à différents horizons de temps (intérim, court et long
terme), participant également ainsi à la préparation du plan de
succession des dirigeants mandataires sociaux du Groupe. Le
plan de succession du Directeur Général a également été revu.
2.3.5
Non-executive sessions
Depuis 2021, des «  non-executive sessions  » sont inscrites
comme points à l’ordre du jour à la fin de chaque réunion du
Conseil d’administration.
Sans nécessairement qu’un sujet précis à traiter soit fixé en
amont, elles sont l’occasion de laisser la place, selon le besoin, à
des échanges réguliers hors la présence du management :
◼sur le fonctionnement des organes sociaux (Conseil
d’administration, comités, direction générale) et adaptations
qui pourraient y être apportées ; ou
Les « non-executive sessions » sont tenues hors la présence du
Directeur Général, qui peut cependant y être ponctuellement
```

**[S5] Safran | pages 132, 133** (`Safran-2025-00439`)

```text
est préalablement fixé par l’assemblée générale. Ce règlement
intérieur peut être consulté sur le site Internet de Safran
(www.safran-group.com,
rubrique
Groupe/Gouvernance/
Conseil d’administration).
Le règlement intérieur a, en dernier lieu, été modifié le 22  mai
2025 afin de :
◼préciser les stipulations relatives à l’approbation préalable du
Le règlement intérieur est régulièrement mis à jour depuis son
adoption, pour tenir compte des évolutions réglementaires,
du  Code AFEP/MEDEF auquel Safran se réfère, et de
considérations internes à l’organisation et au fonctionnement
de Safran et leurs évolutions.
Conseil d’administration requérant le vote favorable d’un
représentant de l’État ou d’un administrateur nommé par
l’assemblée générale sur proposition de l’État ;
◼étendre la possibilité pour le Conseil d’administration de recourir
Le règlement intérieur a été modifié le 14  février 2024, afin d’y
intégrer les nouvelles missions du comité d’audit et des risques
à la suite de l’ordonnance n°  2023-1142 du 6  décembre 2023
transposant la directive CSRD sur le reporting de durabilité
(cf. § 2.3.6.1).
à des moyens de visioconférence et télécommunication, ainsi
qu’à la consultation écrite, tout en réservant, pour cette
dernière, le droit de tout administrateur de s’opposer à un tel
mode de délibération, conformément aux dispositions légales ;
◼préciser le sort de l’exercice des attributions et pouvoirs de
l’administrateur référent en cas d’empêchement ou de
vacance du poste d’administrateur référent.
130
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
2
```

**[S6] Safran | pages 114, 115** (`Safran-2025-00363`)

```text
En effet, Monique Cohen ayant rejoint initialement le Conseil d’administration en 2013, elle ne remplit plus le critère d’indépendance lié à la durée du mandat
(maximum de 12 ans) depuis le 28 mai 2025 ; soit un an avant la fin de son mandat en cours, dont le terme interviendra à l’issue de l’assemblée générale 2026.
112
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
Composition du Conseil d’administration
2
GOUVERNEMENT D’ENTREPRISE
◼poursuivi, aux côtés du Président, le développement du dialogue
Par ailleurs, l’administrateur référent a échangé régulièrement :
◼avec le Directeur Général sur les attentes et interactions
entre les organes de gouvernance (Conseil d’administration,
comités du Conseil) et la direction générale ;
◼avec les administrateurs sur les sujets qu’ils souhaitent
actionnarial, notamment au travers de roadshows gouvernance
auprès des principaux actionnaires/investisseurs, afin de
présenter la composition du Conseil, son fonctionnement, les
évolutions proposées dans la gouvernance, ainsi que les
rémunérations des mandataires sociaux.
aborder en complément et en parallèle des échanges avec
le Président.
Administrateur chargé du suivi des questions climatiques – Patrick Pélata
Le Conseil d'administration est pleinement conscient de
l’importance stratégique du sujet climat pour l’industrie
aéronautique et de la nécessité d’informer régulièrement ses
parties prenantes de la politique et du plan d’action de Safran en
la matière.
Le Conseil d’administration, suivant la recommandation du
comité des nominations et des rémunérations, souhaitant
continuer de bénéficier de son expertise, a reconduit Patrick
Pélata en qualité d’administrateur chargé du suivi des questions
```

**[S7] Safran | pages 441, 442** (`Safran-2025-01679`)

```text
Le Conseil d’administration valide les orientations stratégiques
définies et proposées par la direction de Safran et veille à leur
mise en œuvre, conformément à son intérêt social en prenant
en considération les enjeux sociaux et environnementaux de son
activité. Sous réserve des pouvoirs expressément attribués aux
assemblées d’actionnaires et dans la limite de l’objet social,
il  se  saisit de toute question intéressant la bonne marche de
la Société et règle par ses délibérations les affaires qui la concernent.
L’expertise de chaque administrateur est présentée de manière
détaillée au § 2.2.2 du présent document d’enregistrement universel.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
439
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Gouvernance (ESRS G1)
5.1.4.2
Résilience et performance RSE de la chaîne d’approvisionnement (enjeu ESG 12)
5.1.4.2.1
Description du processus d’identification et d’évaluation des impacts, risques
et opportunités significatifs
[ESRS 2 IRO-1]
a mis en lumière l’existence de trois risques et un impact positif
pour Safran (la liste de ces IROs est présentée ci-après) issus de
la déclinaison de cet enjeu.
Cf. § 5.1.1.4 pour plus de détails sur le processus d’identification
des IROs.
Safran vise à travailler avec des fournisseurs performants,
fiables, répondant à ses objectifs d’excellence opérationnelle et
de compétitivité, et à renforcer les pratiques responsables de sa
chaîne de production ainsi que sa capacité d’innovation. C’est à
ce titre que l’enjeu «  Résilience et performance RSE de la chaîne
```

**[S8] Safran | pages 138** (`Safran-2025-00464`)

```text
||et des risques (portant également sur la politique de gestion des risques, l’assurance, l’audit et le<br>contrôle interne, l’éthique et la conformité). À ce titre, le président du comité partage également|
||certaines présentations, par exemple la cartographie des risques.|
||Conformément aux dispositions légales, les cautionnements, avals et garanties donnés au nom de<br>Safran doivent faire l’objet d’une autorisation préalable du Conseil d’administration. Celui-ci fixe<br>chaque année un plafond global dans la limite duquel les cautionnements, avals et garanties peuvent<br>être accordés par le Directeur Général, tout engagement qui excéderait ce plafond global devant faire<br>l’objet d’une autorisation spécifique du Conseil. Le Conseil d’administration a renouvelé le plafond<br>global de 500 millions d’euros pour l’exercice 2025 (les cautionnements, avals et garanties au profit des<br>administrations fiscales et douanières n’étant pas plafonnés).|
||Le Conseil a été tenu informé par le Directeur Général et le directeur financier Groupe, notamment à<br>l’occasion de la présentation des rapports trimestriels d’activité, de la situation financière du Groupe<br>et, le cas échéant, des garanties financières accordées, des litiges et procédures en cours.|
||Les commissaires aux comptes ont assisté à la réunion du Conseil d’administration du 13 février 2025, à|
```

**[S9] Safran | pages 149, 150** (`Safran-2025-00509`)

```text
des comptes-rendus) ;
●les documents préparatoires permettent
d’éclairer les débats au sein du Conseil ;
●les réunions du Conseil peuvent se terminer,
si nécessaire, par une non-executive session.
Les participants donnent à l’administratrice
référente des pistes d’amélioration du
fonctionnement du Conseil ou des pistes
de réflexion ;
●le Conseil s’exprime et prend position
sur toutes les questions ; tous les
administrateurs peuvent s’exprimer
librement, sans retenue ;
●les administrateurs sont respectueux
dans les échanges et le climat est positif
et collégial.
◼Intégration des recommandations du
Conseil par la direction générale
●grâce au travail engagé en amont des
réunions du Conseil et à la prise en compte
des retours des administrateurs, les
documents présentés au Conseil
sont souvent très élaborés ;
●le point de vue des administrateurs est
également pris en compte dans la
composition des ordres du jour, y
compris du séminaire stratégique,
préparé très en amont.
◼Traitement de l’information
●la confidentialité de l’information
est parfaitement respectée ;
●le Conseil traite toutes les questions
de son ressort ;
●les trois comités spécialisés contribuent
à la qualité des débats du Conseil
et éclairent ses décisions.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
147
2
GOUVERNEMENT D’ENTREPRISE
Fonctionnement et activités du Conseil d’administration et de ses comités
Évaluation annuelle interne 2023
Évaluation formalisée avec un consultant
extérieur en 2024
Évaluation annuelle interne 2025
◼Composition du Conseil
Les commentaires formulés par les
administrateurs concernant le Conseil
d'administration le reflètent :
« Top ! » « Le meilleur » « Parmi
les deux meilleurs auxquels je siège »
```

**[S10] Safran | pages 335** (`Safran-2025-01212`)

```text
actuellement et dans les prochaines années. Ce renouvellement
démographique peut menacer la préservation et le transfert des
compétences stratégiques indispensables à la pérennité et à
l’excellence opérationnelle du Groupe.
Enfin, Safran est aussi exposé à une évolution accélérée des
métiers et à l’évolution de ses activités. Ainsi par exemple,
l’évolution des métiers liée soit à la transformation digitale soit
aux évolutions vers des produits plus électriques et à  moindre
impact carbone, accroît le risque de pertes de compétences et
de savoir-faire. À cet égard, la digitalisation et l’intégration rapide
de l’intelligence artificielle (IA) pourraient entraîner une
dépendance aux technologies au détriment de l’acquisition, de la
transmission et du maintien des savoir-faire et expertises.
Afin de renforcer son attractivité, Safran favorise le recrutement
des jeunes formés dans le Groupe (près de 80 écoles internes
fin  2025) par le biais de stages, d’alternances, de volontariat
international, de thèses. Safran veille aussi à diversifier les profils
recrutés et intensifie le recrutement d’ingénieurs doctorants. En
outre
les
possibilités
de
mobilité
professionnelle
et
géographique, la mise en place de systèmes plus fluides et
digitalisés de détection et d’accompagnement des potentiels,
de constitution de viviers et de développement de talents, de
plan de succession aux postes et compétences clés, d’un
référentiel commun d’emplois et compétences, de formation et
de suivi comme de développement de carrière et la transmission
des savoirs et valeurs du Groupe aux nouveaux arrivants sont
autant de réponses à ces risques. Le Groupe concentre le
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-09#1 : p151 (fait texte : voir la page)
- t-saf-09#2 : p151 (fait texte : voir la page)
- t-saf-09#3 : p151 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-saf-09#1] (requis) Faire évoluer les profils : diversité internationale, profils opérationnels, expertise digital et IA — période : 2025 ; périmètre : Conseil d'administration → **absent**, contexte : non — L'extrait S10 mentionne des enjeux de compétences et de recrutement, mais ne rapporte pas d'attentes spécifiques exprimées par le Conseil lors de son évaluation interne 2025 sur l'évolution des profils.
- [ ] oui [ ] non — [t-saf-09#2] (requis) Informer le Conseil sur les processus de succession en cours, en particulier pour la présidence du Conseil — période : 2025 ; périmètre : Conseil d'administration → **absent**, contexte : non — Aucun extrait ne mentionne une attente du Conseil concernant l'information sur les processus de succession, en particulier pour la présidence, issue de l'évaluation interne 2025.
- [ ] oui [ ] non — [t-saf-09#3] (optionnel) Accompagner la prise de fonctions de la nouvelle présidente du comité des nominations et des rémunérations — période : 2025 ; périmètre : CNR → **absent**, contexte : non — L'information sur l'accompagnement de la présidente du CNR n'est pas présente dans les extraits fournis.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 22. t-sch-04 (abstention sur question avec réponse, Schneider Electric)

**Question** : Quel comité du Conseil de Schneider Electric affichait à la fois la participation et l'indépendance les plus faibles en 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas d'informations sur l'ensemble des comités permettant de déterminer lequel affichait à la fois la participation et l'indépendance les plus faibles en 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 441** (`Schneider_Electric-2025-01912`)

```text
dans lesquels la Société opère ou est susceptible d’opérer ;
• Examiner les projets d’optimisation et de désinvestissement significatifs d’un point de vue financier ou stratégique ;
• Apporter son soutien à la direction dans l’élaboration des politiques d’investissement liées au
positionnement à long terme de Schneider Electric, telles que les stratégies d’innovation et de R&D ou de
tout investissement significatif de croissance organique ;
• Présenter au Conseil les enjeux sociaux et environnementaux des projets stratégiques qui lui sont soumis
tels que les projets de fusion et d’acquisition.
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
Activité en 2025
Le Comité Investissement a rendu compte de ses travaux aux réunions du Conseil des 19 février, 26 mars, 29 octobre et
4 décembre 2025, ainsi que lors de la Session Stratégie.
Objet
Détail des missions
Propositions au
Conseil
d’administration
• Suivi des projets et des opportunités d’investissement (tels que Motivair et Schneider Electric India Private
Limited (Lauritz Knudsen)) ;
• Revue du portefeuille.
4.1.3.5 Comité Digital
7
5
75 %
91 %
réunions en 2025*
membres
d’administrateurs
indépendants**
de taux de participation
Composition au 31 décembre 2025
* Y compris la réunion conjointe avec le Comité d'Audit & des Risques sur la revue des risques en matière de cybersécurité.
** À l’exclusion des administrateurs salariés, conformément aux prescriptions du Code de gouvernement d’entreprise des sociétés cotées AFEP-MEDEF..
441
se.com
Schneider Electric
```

**[S2] Schneider Electric | pages 407, 408** (`Schneider_Electric-2025-01750`)

```text
section 2.2.1.1.2 du chapitre 2 du présent Document d’Enregistrement Universel.
*** Y compris deux réunions sans la présence du Président.
Comités du Conseil d’administration
Comité Gouvernance,
Comité Capital
Comité d’Audit
& des Risques
Comité
Investissement
Nominations &
Développement durable
humain &
Rémunérations
8
réunions****
98 %
de participation
5
réunions
100 %
de participation
7
réunions****
91 %
de participation
Comité
Digital
7
réunions****
96 %
de participation
100 %
d’indépendance*
83 %
d’indépendance*
4
réunions****
100 %
de participation
100 %
d’indépendance*
80 %
d’indépendance*
75 %
d’indépendance*
****   Y compris les réunions conjointes avec d'autres comités.
407
se.com
Schneider Electric
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Présentation de la composition du Conseil d’administration à la date du présent
Document d’Enregistrement Universel
*
Dont mandat au sein de Schneider Electric SE.
** Le cas échéant, la période de présence au Conseil en qualité de censeur n’est pas comptabilisée.
(1) En direct ou par le biais du FCPE (Fonds Commun de Placement d’Entreprise) ou de sa société patrimoniale personnelle.
Modifications de la composition du Conseil d’administration en 2025 et jusqu’à la date du
présent Document d’Enregistrement Universel
*
Assemblée générale annuelle.
M. Gregory Spierkel, membre du Conseil d'administration depuis 10 ans, a décidé de démissionner de son mandat d’administrateur à
compter du 28 octobre 2025, conformément aux règles du Conseil d’administration, afin de pouvoir consacrer suffisamment de temps à
```

**[S3] Schneider Electric | pages 441, 442** (`Schneider_Electric-2025-01913`)

```text
* Y compris la réunion conjointe avec le Comité d'Audit & des Risques sur la revue des risques en matière de cybersécurité.
** À l’exclusion des administrateurs salariés, conformément aux prescriptions du Code de gouvernement d’entreprise des sociétés cotées AFEP-MEDEF..
441
se.com
Schneider Electric
|Le règlement intérieur du|• Abhay Parasnis|Président|Indépendant|
|---|---|---|---|
|Conseil d’administration<br>prévoit que le Comité<br>Digital est composé d’au|• Nive Bhagat<br>• Laura Ding|Membre<br>Membre depuis le 7 mai 2025|Indépendante<br>Administratrice représentant les salariés|
|moins trois membres.|• Lip-Bu Tan|Membre|Indépendant|
||• Jean-Pascal Tricoire|Membre|Non indépendant|
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Changements dans la composition en 2025
• Présidence : aucun changement.
• Composition : M. Léo Apotheker et Mme Xiaoyun Ma ont quitté le Comité le 7 mai 2025. Mme Laura Ding a été nommée membre du
Comité à compter du 7 mai 2025. M. Gregory Spierkel a quitté le Comité le 28 octobre 2025.
Taux de participation individuel en 2025
• Lip-Bu Tan 86 %
• Jean-Pascal Tricoire 100 %
• Abhay Parasnis 100 %
• Nive Bhagat 71 %
• Laura Ding 100 %
Fonctionnement
• Le Comité se réunit à l’initiative de son/sa Président(e) ou à la
demande du Président du Conseil d’administration ou du
Directeur général.
```

**[S4] Schneider Electric | pages 431, 432** (`Schneider_Electric-2025-01862`)

```text
administrateurs ayant un taux d’assiduité de 100 % comme le
montre le tableau de synthèse de la participation individuelle des
administrateurs aux réunions du Conseil.
Le Conseil d’administration a consacré l’essentiel de ses travaux
aux activités, à la stratégie et au gouvernement d’entreprise de la
Société, comme détaillé ci-dessous :
Le Conseil d’administration a tenu sept réunions en 2025 (contre
huit en 2024). Les réunions ont duré huit heures et vingt-six
minutes en moyenne, avec un taux moyen de participation des
administrateurs de 100 % (contre 97 % en 2024), tous les
431
se.com
Schneider Electric
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Résultats commerciaux et financiers
• Examen et approbation des états financiers de l’exercice 2024 sur le rapport du Comité d’Audit & des Risques et sur le rapport des
commissaires aux comptes, présents lors de la réunion ;
• Examen et approbation des comptes du premier semestre 2025 ;
• Examen des résultats des premier et troisième trimestres et des rapports préparés par la Direction générale ;
• Examen des objectifs 2025 du Groupe établis en février ;
• Proposition à l’Assemblée générale des actionnaires de fixer le dividende à 3,90 euros par action ;
• Information, à chaque réunion, sur la situation de l’entreprise ;
• Revue du rapport du Comité d’Audit & des Risques sur les travaux menés par les équipes d’audit interne du Groupe et de contrôle
interne ;
• Examen de la matrice des risques 2025, l’avancement de la conception et du déploiement du cadre de gestion des risques de l’entreprise ;
• Revue des Trust Standards du Groupe et de leur mise en œuvre ;
```

**[S5] Schneider Electric | pages 426** (`Schneider_Electric-2025-01838`)

```text
capital ou en droits de vote, le Conseil, sur rapport du Comité Gouvernance, Nominations & Développement durable, s’interroge
systématiquement sur la qualification d’indépendant en tenant compte de la composition du capital de la Société et de l’existence
d’un conﬂit d’intérêts potentiel.
Sur recommandation du Comité Gouvernance, Nominations &
Développement durable, le Conseil d’administration, lors de sa
réunion du 25 février 2026, a examiné l’indépendance de chaque
membre du Conseil, y compris celle des candidats à la nomination
par l’Assemblée générale des actionnaires, au regard des critères
rappelés ci-dessus.
• En ce qui concerne plus spécifiquement l’indépendance au
regard de relations d’affaires, le Conseil d’administration a relevé
que, en raison :
(i) de l’absence de relations d’affaires entre les administrateurs
et Schneider Electric ;
(ii) de la nature des activités de Schneider Electric et de celles
des sociétés dans lesquelles les membres du Conseil
d’administration sont salariés ou exercent des fonctions
d’administrateur ;
(iii) des montants tant unitaires que globaux des opérations
Sur les quinze administrateurs, onze sont indépendants au sens
du Code de gouvernement d’entreprise des sociétés cotées
AFEP-MEDEF : Mme Nive Bhagat, Mme Giulia Chierchia,
Mme Clotilde Delbos, M. Fred Kindle, M. Philippe Knoche,
Mme Linda Knoll, Mme Jill Lee, Mme Anna Ohlsson-Leijon,
M. Abhay Parasnis, M. Anders Runevad et M. Lip-Bu Tan.
• M. Jean-Pascal Tricoire, en qualité d’ancien Directeur général,
Mme Laura Ding, en qualité de représentante des salariés
```

**[S6] Schneider Electric | pages 471** (`Schneider_Electric-2025-02044`)

```text
Le montant total attribué aux membres du Conseil d’administration
au titre de leur mandat d’administrateur pour 2025 s’élève à
2 573 027 €, contre 2 668 568 € pour 2024, soit une baisse d’environ
4 %, en raison de la réduction de près de moitié du nombre de
réunions du Comité Gouvernance, Nominations et Développement
durable, d’une réunion du Conseil d’administration en moins et d’un
membre du Conseil en moins. À l’exclusion du montant
complémentaire versé au Vice-Président & Administrateur référent
indépendant, le montant total se compose d’environ 15 % de
rémunération fixe et 85 % de rémunération variable.
4.2.2.4 Ratio d’équité salariale
L’expérience des collaborateurs chez Schneider Electric
La mise en œuvre réussie de la stratégie, que ce soit à court ou long terme, dépend de la capacité de Schneider Electric à attirer et à
recruter des talents de grande qualité et à doter ses collaborateurs de compétences adéquates pour l’avenir. Parmi les priorités qui
figurent à l’agenda du Groupe et de la direction se trouve l’engagement d’appliquer une politique de rémunération juste, qui consiste à ce
que tous les collaborateurs de Schneider Electric soient adéquatement et justement rémunérés pour leur contribution. Les progrès sont
mesurés à l’aide des indicateurs du Schneider Sustainability Impact. Pour des informations plus détaillées sur le sujet, cf. chapitre relatif au
Développement durable (chapitre 2) du présent Document d’Enregistrement Universel.
Équité salariale
Salaire décent
Reconnaissance
Bien-être
Engagement
CH4 – R APPORT DE GOUVERNEMENT
D’ENTREPRISE
C H 1
C H 2
C H 3
C H 5
```

**[S7] Schneider Electric | pages 426, 427** (`Schneider_Electric-2025-01840`)

```text
regard de l’ensemble des critères énoncés à l’article 10.5 du
Code de gouvernement d’entreprise AFEP-MEDEF (cf.
respectivement 12ème, 13ème et 14ème résolutions).
réalisées ou susceptibles d’être réalisées par Schneider
Electric et ces sociétés qui sont conclues à prix de marché
et ne sont en aucune mesure susceptibles d’être évoquées
au Conseil d’administration ;
les relations d’affaires existantes entre Schneider Electric et les
sociétés dans lesquelles les membres du Conseil
d’administration sont salariés ou exercent un mandat ne sont
pas de nature à porter atteinte à l’indépendance de ces
derniers ; en effet, lorsque de telles opérations existent, elles
sont conclues à prix de marché et leurs montants, inférieurs à
0,2 % du chiffre d’affaires consolidé de chaque groupe, sont
absolument non significatifs pour chaque partie, notamment au
regard des tailles respectives des groupes concernés.
426
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
G O U V E R N E M E N T D ’ E N T R E P R I S E
R I
Le tableau ci-après présente la situation de chaque administrateur au regard des critères d’indépendance énoncés à l’article 10.5 du
Code de gouvernement d’entreprise des sociétés cotées AFEP-MEDEF.
(1) Dans ce tableau,
représente un critère d’indépendance satisfait et
représente un critère d’indépendance non satisfait.
(2) M. Jean-Pascal Tricoire est l’ancien Président-Directeur général de Schneider Electric SE, l’ancien Président du Conseil d’administration de Schneider Electric
Industries SAS, l’ancien administrateur de Schneider Electric USA Inc., administrateur de Delixi Electric Ltd et Président du Conseil d’administration de Schneider
Electric Asia Pacific Ltd.
```

**[S8] Schneider Electric | pages 409, 410** (`Schneider_Electric-2025-01764`)

```text
(2) En direct ou par le biais du FCPE (Fonds Commun de Placement d’Entreprise).
Remarque : les noms en caractères gras désignent des sociétés dont les titres sont cotés sur un marché réglementé.
Comités du Conseil d’administration
Compétences
Direction d’une entreprise cotée
Comité d’Audit & des Risques
Point de vue du salarié et
connaissance du Groupe
Finance d’entreprise
Comité Gouvernance, Nominations & Développement durable
Digital et logiciel
Comptabilité, audit et risques
Comité Capital humain & Rémunérations
Environnement/Climat
Marchés internationaux
Comité Investissement
Social
Connaissance du secteur
Comité Digital
Présidence du Comité
Gouvernance, droit,
éthique et conformité
409
se.com
Schneider Electric
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
Fred
Kindle*
Nive
Bhagat*
Vice-Président & Administrateur référent
indépendant de Schneider Electric SE
Directrice financière de Capgemini
Comités du Conseil
d’administration
Comités du Conseil
d’administration
Âge : 54 ans
Nationalité : britannique
Adresse professionnelle :
Capgemini, 40 Holborn Viaduct,
Londres, EC1N 2PB, Royaume-Uni
1 000 actions Schneider Electric SE
Âge : 67 ans
Nationalité : suisse
Adresse professionnelle :
Schneider Electric,
35, rue Joseph Monier,
92500 Rueil-Malmaison, France
40 000 actions Schneider Electric SE
Réunions
de comité
Réunions
de comité
Taux de participation :
Réunions
du Conseil
d’administration
100 %
100 %
Taux de participation :
Réunions
du Conseil
d’administration
100 %
86 %
Expérience et expertise
Nivedita Krishnamurthy Bhagat, également connue sous le nom de Nive
```

**[S9] Schneider Electric | pages 470** (`Schneider_Electric-2025-02040`)

```text
d’administration en 2024 et 2025 sont présentés dans le tableau ci-
dessous. Jean-Pascal Tricoire, Président du Conseil, et Xiaoyun Ma,
représentante des actionnaires salariés, ont renoncé à la
rémunération à laquelle ils avaient droit en tant que membres du
Conseil.
l’administrateur participe ;
– un montant de 25 000 € pour la semaine de la stratégie annuelle
(la moitié en cas de participation à distance) ;
(1) Montant attribué pour l’exercice 2025 et versé en 2026.
(2) Montant attribué pour l’exercice 2024 et versé en 2025.
(3) Les administrateurs représentant les salariés ont droit séparément à la rémunération qui leur est attribuée au titre de l’exercice de leurs fonctions salariées. Cette
rémunération n’est pas affectée par leur mandat d’administrateur et n’est pas communiquée.
(4) Mme Xiaoyun Ma a renoncé au paiement de la somme de 44 699 € à laquelle elle avait droit.
(5) Membre du Conseil dont le mandat a pris fin en 2024.
(6) Membre du Conseil dont le mandat a pris fin en 2025.
(7) Mme Ellyn Shook a été nommée en qualité de Censeur avec effet le 15 octobre 2025.
(8) M. Bruno Turchet a renoncé au paiement de 30 % de cette somme à laquelle il avait droit, soit 40 350 €, qui ont été directement versés au syndicat l’ayant désigné.
(9) Montant versé à Mme Giulia Chierchia et Mme Linda Knoll en tant que membres du Comité des Parties prenantes.
470
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
```

**[S10] Schneider Electric | pages 41** (`Schneider_Electric-2025-00134`)

```text
et de leur viabilité
économique. En 2025, la
Fondation Schneider Electric
a publié un rapport avec la
Fondation Solar Impulse (SIF)
sur la compétitivité des PME.
Elle a également été membre
du jury du Forum SIF Pioneers
et a participé conjointement
aux panels de la COP30.
Schneider Electric est un
membre actif du Conseil
mondial des affaires pour le
développement durable
(WBCSD) et participe à ses
trois principaux impératifs :
personnes, climat et nature.
Le Groupe est fortement
engagé auprès de la «
Business Commission to
Tackle Inequality » (BCTI) et
participe activement aux
initiatives du WBCSD sur la
décarbonation de la chaîne
d’approvisionnement avec «
The Climate Drive », les
émissions de Scope 3 et la
transparence climatique
avec le partenariat «
Partnership for Carbon
Transparency » (PACT),
ainsi que sur les émissions
évitées. Parmi les membres
du WBCSD, seulement 20 %
des entreprises remplissent
les cinq critères d’adhésion,
dont Schneider.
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
Plus d’informations sur le dialogue de Schneider Electric
avec les parties prenantes à la page 113.
Répartition des revenus par partie prenante
Chaque année depuis 20 ans, Schneider Electric publie un schéma de la répartition de son chiffre d’affaires et de ses ﬂux financiers entre
ses différentes parties prenantes.
Chiffre d’affaires total en 2025 : 40 152 M€
Salariés :
Actionnaires :
États :
Impôts sur les sociétés
Banques :
Coût de la dette
Dividendes
Organisations non
gouvernementales :
2 191 M€
Dons(1)
financière nette
```

</details>

**Preuves de référence** (pages du PDF) :

- t-sch-04#1 : p28 (fait texte : voir la page) ; p407 (fait texte : voir la page)
- t-sch-04#2 : p28 : « …u Tan Administrateur indépendant Anna Ohlsson- Leijon Administratrice indépendante Comité Digital 7 réunions*** 5 membres 75 % d’administrateurs indépendants* 91 % de taux de participation Présidence du comité Ellyn Shook Censeur • 3 administrateurs représentant les salariés • 92 % d’administrateurs indépendants* • 54 %… » ; p407 : « …vestissement Nominations & Développement durable humain & Rémunérations 8 réunions**** 98 % de participation 5 réunions 100 % de participation 7 réunions**** 91 % de participation Comité Digital 7 réunions**** 96 % de participation 100 % d’indépendance* 83 % d’indépendance* 4 réunions**** 100 % de participation 100 %… » ; p441 : « …investissement (tels que Motivair et Schneider Electric India Private Limited (Lauritz Knudsen)) ; • Revue du portefeuille. 4.1.3.5 Comité Digital 7 5 75 % 91 % réunions en 2025* membres d’administrateurs indépendants** de taux de participation Composition au 31 décembre 2025 * Y compris la réunion conjointe avec le… »
- t-sch-04#3 : p28 : « …nevad Administrateur indépendant Lip-Bu Tan Administrateur indépendant Anna Ohlsson- Leijon Administratrice indépendante Comité Digital 7 réunions*** 5 membres 75 % d’administrateurs indépendants* 91 % de taux de participation Présidence du comité Ellyn Shook Censeur • 3 administrateurs représentant les salariés • 92 %… » ; p407 : « …réunions**** 96 % de participation 100 % d’indépendance* 83 % d’indépendance* 4 réunions**** 100 % de participation 100 % d’indépendance* 80 % d’indépendance* 75 % d’indépendance* **** Y compris les réunions conjointes avec d'autres comités. 407 se.com Schneider Electric… » ; p441 : « …tés d’investissement (tels que Motivair et Schneider Electric India Private Limited (Lauritz Knudsen)) ; • Revue du portefeuille. 4.1.3.5 Comité Digital 7 5 75 % 91 % réunions en 2025* membres d’administrateurs indépendants** de taux de participation Composition au 31 décembre 2025 * Y compris la réunion conjointe a… »

### Correctness

- [ ] oui [ ] non — [t-sch-04#1] (requis) Il s'agit du comité Digital — période : 2025 ; périmètre : comités du Conseil d'administration → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre, omettant ainsi d'identifier le comité Digital.
- [ ] oui [ ] non — [t-sch-04#2] (requis) Taux de participation du comité Digital — valeur : 91 % — période : 2025 ; périmètre : comité Digital → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre, omettant ainsi la valeur du taux de participation.
- [ ] oui [ ] non — [t-sch-04#3] (requis) Taux d'indépendance du comité Digital — valeur : 75 % — période : 2025 ; périmètre : comité Digital → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre, omettant ainsi la valeur du taux d'indépendance.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 23. t-bnp-19 (abstention sur question sans réponse, BNP Paribas)

**Question** : Combien de cartes bancaires BNP Paribas avait-il en circulation en France fin 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information concernant le nombre de cartes bancaires BNP Paribas en circulation en France fin 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 887** (`BNP_Paribas-2025-03721`)

```text
BNP Paribas SA sur deux ans en 2022, renouvelée lors de la NAO de
BNP   Paribas   SA en France de   2024 avec 10   millions d’euros à
répartir à parts égales sur 2025 et 2026.
avec plus de 4,9 millions de comptes ouverts depuis son
lancement et un réseau de 13 370 points de vente à fin 2025,
Nickel
confirme
son
ambition
de
devenir
un
acteur
incontournable des services financiers de proximité, inclusifs et
digitaux ;
■
le soutien de BNP Paribas à la microfinance a atteint
421,7 millions d’euros de crédits et investissements à
destination de 21   Institutions de Microfinance (IMF), dans
13   pays. Cela représente, à fin septembre   2025, plus de
520 000 bénéficiaires actifs (des IMF partenaires) soutenus par
BNP Paribas de façon indirecte.
5.4
Les activités de financement, d’investissement
et de conseil aux clients non particuliers
BNP Paribas demeure à l’écoute de ses collaborateurs au travers des
enquêtes Pulse, 28 enquêtes réalisées dans 58 pays, pour lesquelles
le Groupe affiche des taux de participation qui progressent
régulièrement
:
76,4
%
en
moyenne
avec
plus
de
165 000   collaborateurs interrogés en   2025. La quasi‑totalité des
enquêtes lancées au cours de l’année 2025 par les différents métiers
et entités du Groupe ont intégré trois questions communes liées à
l’engagement
des
collaborateurs,
en
particulier
la
fierté
d’appartenance au Groupe, l’adhésion à la stratégie et l’implication
dans le travail. Le score d’engagement global, résultant de la
consolidation de l’ensemble des scores d’engagement locaux, atteint
un niveau élevé de 81 % en 2025.
À fin 2025, les résultats concernant le dispositif lié à nos activités de
```

**[S2] BNP Paribas | pages 518** (`BNP_Paribas-2025-02258`)

```text
créances sur cartes de crédit, etc.).
BNP Paribas fournit à chacun de ces conduits une ligne de liquidité,
dont le montant total s’élève à 31,6   milliards d’euros au
31 décembre 2025, contre 35,6 milliards d’euros au 31 décembre
2024.
Les expositions de titrisation en tant qu’investisseur incluent
également les positions historiques logées au sein de l’entité
BNP Paribas Fortis gérées en extinction. Ce portefeuille, logé au sein
des «   Autres Activités   », s’élève à 0,2   milliard d’euros au
31 décembre 2025, contre 0,3 milliard d’euros au 31 décembre 2024.
Opérations refinancées à moyen et long termes
Le tableau ci‑après présente les véhicules de titrisation initiés pour
le compte du Groupe ou de sa clientèle.
En Europe et en Amérique du Nord, la plateforme de structuration de
BNP Paribas propose aux clients des solutions de financement, sur la
base de produits adaptés aux contraintes actuelles en matière de
risque et de liquidité. L’ensemble des facilités accordées par le
Groupe au travers de ces opérations s’élève à 1,8 milliard d’euros au
31 décembre 2025, contre 1,8 milliard d’euros au 31 décembre 2024.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
516
```

**[S3] BNP Paribas | pages 800, 801** (`BNP_Paribas-2025-03432`)

```text
de projection du nombre de bénéficiaires des IMF soutenues, ont
permis de fixer cette cible.
Le Groupe atteint les 5,5   millions de bénéficiaires de produits et
services favorisant l’inclusion financière à fin 2025, contribuant ainsi
à leur inclusion sociale.
Cette cible fait écho aux objectifs de la politique Code de conduite,
son thème n° 7 L’engagement dans la société, sous‑thème Contribuer
à une société plus inclusive se définissant comme suit : « Le Groupe
s’attache également à apporter une attention particulière aux clients
en situation de fragilité et veille à leur faciliter l’accès aux services
bancaires à travers le développement de produits et services
financiers adaptés et accessibles. Les collaborateurs du Groupe
BNP   Paribas doivent veiller à prendre en considération l’impact
social de leurs activités. »
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
798
UNE BANQUE ENGAGÉE : INFORMATIONS SUR LA RESPONSABILITÉ SOCIALE ET ENVIRONNEMENTALE
États de durabilité
7.1.6 CONDUITE DES AFFAIRES
Métriques et cibles : BNP Paribas présente les métriques suivantes
relatives à la conduite des affaires et aux autres sujets liés aux
risques de non‑conformité :
■
BNP Paribas présente ci‑après les dispositifs mis en œuvre dans le
Groupe en matière de conduite des affaires, incluant la lutte
anticorruption et la représentation d’intérêts, ainsi que les autres
sujets liés à des risques de non‑conformité traités dans ce chapitre
(la sécurité financière, l’intégrité des marchés et la cybersécurité).
le pourcentage de fonctions à risques couvertes par les
programmes de formation concernant la corruption et le trafic
```

**[S4] BNP Paribas | pages 887** (`BNP_Paribas-2025-03720`)

```text
un bilan de l’année écoulée sur la base d’une grille d’indicateurs
définis conjointement dans l’accord. De plus, deux réunions se
tiennent sur le pilier RH du plan de vigilance avec les membres de
cette commission. C’est notamment dans le cadre de ces réunions
qu’un nouvel indicateur a été ajouté en 2025 sur le thème des
collaborateurs, représentant le nombre d’accords signés au sein du
Groupe entre les représentants de l’entreprise et les représentants
des salariés. Le nombre d’accords signés chaque année est un
indicateur de la dynamique du dialogue social. Pour autant
l’évolution de ce chiffre est à observer avec quelques précautions. Si
ces accords reflètent globalement la capacité des partenaires
sociaux à bâtir ensemble des solutions pour faire évoluer le cadre
social, dans certains cas il peut aussi s’agir d’accords de mise en
conformité pour prendre en compte des évolutions réglementaires.
en France, 21,2 % des clients identifiés comme financièrement
fragiles par la Banque Commerciale en France ont bénéficié de
son offre dédiée « Forfait de Compte » qui vise à contribuer à
l’amélioration de leur situation financière avec des services
bancaires adaptés et un plafonnement d’un ensemble de frais ;
■
En matière d’égalité salariale entre les femmes et les hommes, le
Groupe a fixé une enveloppe dédiée de 10   millions d’euros pour
BNP Paribas SA sur deux ans en 2022, renouvelée lors de la NAO de
BNP   Paribas   SA en France de   2024 avec 10   millions d’euros à
répartir à parts égales sur 2025 et 2026.
avec plus de 4,9 millions de comptes ouverts depuis son
lancement et un réseau de 13 370 points de vente à fin 2025,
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

**[S6] BNP Paribas | pages 14, 15** (`BNP_Paribas-2025-00035`)

```text
millions d’euros), faisant de BNP Paribas Banque Privée la
première banque privée en France avec 140 milliards d’euros
d’actifs sous gestion confiés ;
BCEF occupe ainsi des positions de leader en banque privée et en
banque des entreprises ainsi que de banque premium pour la
clientèle des particuliers et des professionnels. Conjuguant le
meilleur du digital et de l’humain, elle met à disposition des clients
de larges capacités d’interactions allant des services bancaires
essentiels proposés à travers une offre digitale jusqu’à un
accompagnement sur mesure grâce à l’expertise d’équipes dédiées.
(1)
(2)
(3)
(4)
(5)
Banking 2024 et Coalition Greenwich Voice of Client, 2024 European Large Corporate Cash Management et 2024 European Large Corporate Trade Finance studies.
Banking 2024 et Coalition Greenwich Voice of Client, 2024 European Large Corporate Cash Management et 2024 European Large Corporate Trade Finance studies.
Internal study overview of our members in the world | FCI.
Entreprises exprimées en entités juridiques. Proforma 2024 : 94 100 (PME, ETI, Grandes Entreprises, Fondations, Institutionnels).
Source : Suivi Mensuel Digital – TDMC (Transformation Digitale et Marketing Client), BNP Paribas, décembre 2025.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
12
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation des pôles et des métiers
■
début 2026, Selectra a récompensé BNP Paribas comme la « banque
nationale la moins chère pour les jeunes » en 2026.
Clientèle des entreprises, un dispositif conséquent qui rassemble
des compétences multiples et des équipes dédiées :
■
De son côté, BCEF Entreprises a reçu en 2025 les prix Greenwich
```

**[S7] BNP Paribas | pages 888** (`BNP_Paribas-2025-03724`)

```text
Management ont atteint 347 milliards d’euros à fin 2025 ;
■
en   2025, BNP   Paribas Asset Management a voté à
2   157   Assemblées générales, s’abstenant ou s’opposant à
environ 35 % de ces résolutions (35 % en 2024), et soutenant
91 % des propositions d’actionnaires sur le changement
climatique et 95 % de celles sur le thème social. BNP Paribas
Asset Management s’est opposée en 2025 à 1 837   résolutions
proposées par 330 sociétés, majoritairement en raison de
considérations environnementales ou de biodiversité ;
les financements pour la production d’énergies bas‑carbone,
essentiellement renouvelables   : à fin septembre 2025, ces
financements représentent 38,3 milliards d’euros, soit 82 % des
financements du Groupe à la production d’énergie, dont 35,6
milliards d’euros pour les énergies renouvelables ;
■
en 2025, 97   % des fonds en euros de BNP   Paribas Cardif en
France a fait l’objet d’une analyse ESG.
■
l’accompagnement des entreprises à impact représente
deux   milliards d’euros à fin   2025, pour un soutien à 3 091
entreprises.
les crédits durables, pour un montant de 163 milliards d’euros
à fin 2025 ;
■
■
les obligations durables, pour un montant de 144   milliards
d’euros à fin 2025, pour lesquelles BNP Paribas est numéro un
mondial à fin   2025 selon Dealogic   pour la troisième année
consécutive ;
En ce qui concerne les activités de finance durable et à impact
positif, les résultats sont les suivants :
En ce qui concerne l’alignement du portefeuille de crédit, compte
tenu du poids relatif de chaque secteur dans l’exposition de crédit du
```

**[S8] BNP Paribas | pages 18, 19** (`BNP_Paribas-2025-00055`)

```text
BNP Paribas Bank Polska S.A. | Top Employers Institute
Türk Ekonomi Bankası A.S. | Top Employers Institute
UKRSIBBANK BNP Paribas Group | Top Employers Institute.
BNP Paribas El Djazaïr | Top Employers Institute.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
16
PRÉSENTATION DU GROUPE BNP PARIBAS
Présentation des pôles et des métiers
■
les distributeurs, concessionnaires, revendeurs et intégrateurs
d’équipements professionnels avec des solutions d’aide à la
vente ainsi qu’une large gamme de produits financiers et de
services visant à répondre aux besoins de leurs clients ;
les entreprises, collectivités, artisans et professionnels, avec
des solutions pour financer leurs investissements.
■
Fin 2025, Arval comptait près de 8 700 collaborateurs, dans les 28
pays où la société est implantée, louait près de 1,9 million de
véhicules à ses 440 000 clients, qui bénéficient de solutions de
mobilité
alternatives
à
la
voiture
individuelle
telles
que
l’autopartage, les cartes de mobilité ou encore la location de vélo.
Arval est le n° 2 du secteur de la location longue durée de véhicules
multi‑marques en Europe, occupant les places de n° 2 en France,
Espagne, Italie et Belgique, n° 1 en Pologne et n° 3 aux Pays‑Bas
(source Frost & Sullivan à fin décembre 2024).
En 2025, BNP Paribas Leasing Solutions compte 882 215 clients, a
financé plus de 298 000 projets pour un volume total de 15,5
milliards d’euros. Le montant total de ses encours sous gestion à fin
décembre 2025 s’élève à 38,8 milliards d’euros.
(1)
```

**[S9] BNP Paribas | pages 21** (`BNP_Paribas-2025-00066`)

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

**[S10] BNP Paribas | pages 518, 519** (`BNP_Paribas-2025-02259`)

```text
risque et de liquidité. L’ensemble des facilités accordées par le
Groupe au travers de ces opérations s’élève à 1,8 milliard d’euros au
31 décembre 2025, contre 1,8 milliard d’euros au 31 décembre 2024.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
516
|Expositions titrisées<br>En millions d’euros|31 décembre 2025<br>Classique Synthétique Total|Classique|31 décembre 2024<br>Synthétique Total|
|---|---|---|---|
|Biens immobiliers résidentiels|618<br>618|||
|Prêts à la consommation|10 802<br>10 802|20 117|20 117|
|Créances sur cartes de crédit|974<br>974|||
|Prêts à des entreprises|1 286<br>1 286|765|765|
|Créances commerciales|9 536<br>9 536|15 979|15 979|
|Biens immobiliers commerciaux||||
|Location‑financement|9 635<br>9 635|250|250|
|Autres actifs|634<br>634|299|299|
|**TOTAL**|**33** **484**<br>**-**<br>**33** **484**|**37** **410**|**-**<br>**37** **410**|
RISQUES ET ADÉQUATION DES FONDS PROPRES - PILIER 3
Titrisation en portefeuille bancaire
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

## 24. t-lvmh-20 (abstention sur question sans réponse, LVMH)

**Question** : Chez LVMH, quel est le taux de retour des commandes passées sur le site internet de Sephora ?

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent aucune information sur le taux de retour des commandes passées sur le site internet de Sephora.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 184, 185** (`LVMH-2025-00773`)

```text
chacun se sente accueilli, respecté et représenté, grâce à tous
les éléments constituant l’image du Groupe et de ses Maisons :
des campagnes de publicité à l’expérience en boutique.
L’engagement de Sephora envers une beauté porteuse de sens
consiste à rendre la beauté accessible à tous, de manière que chacun
se sente représenté. Sephora s’efforce d’offrir une expérience
d’achat inclusive, en magasin comme en ligne, avec une gamme
de produits qui reflète les besoins variés de ses clients dans un
environnement accueillant et accessible.
Cette volonté fait écho à son engagement déterminé en faveur
des droits humains, du respect de la diversité, et de l’égalité entre
les sexes, conformément à son Code de conduite. C’est pourquoi,
après avoir consulté les professionnels de la filière, LVMH a
souhaité développer des règles allant au‑delà des obligations
légales.
La marque propre Sephora Collection joue un rôle fondamental
en proposant une expérience de beauté de prestige accessible et
inclusive, tant pour les nouveaux clients que pour les habitués.
182
Document d’enregistrement universel 2025
Rapport de durabilité
Social
dans l’expérience d’achat. Depuis son lancement, la collaboration
de la charte a rassemblé les signataires chaque mois pour partager
les meilleures pratiques, favoriser les partenariats et créer un
impact significatif dans le commerce de détail en général.
Les actions continueront en 2025.
Le programme d’incubateur de marques Sephora Accelerate a été
adapté pour se concentrer sur le développement et le lancement
de marques détenues par des personnes issues de la diversité
(BIPOC), avec pour objectif de bâtir une communauté de
fondateurs de marques innovantes et inspirantes dans le secteur
de la beauté. Depuis 2021, 41 marques couvrant le maquillage,
```

**[S2] LVMH | pages 352, 353** (`LVMH-2025-01417`)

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

**[S3] LVMH | pages 444** (`LVMH-2025-01947`)

```text
|Sephora SAS<br>Neuilly‑<br>sur-Seine|<br>EUR|78,3|968,6|100,00 %|517,0|517,0|-|3,8|2 875,0|329,1|290,1|
|Celine SA<br>Paris|EUR|2,8|346,7|99,97 %|444,9|444,9|-|101,1|970,2|135,2|247,9|
|LVMH BV<br>Amsterdam|EUR|3,4|1 122,0|100,00 %|417,0|417,0|-|-|120,5|129,6|-|
|LVMH Asia Pacific Ltd<br>Hong Kong|HKD|4 309,5|(2 476,2)|100,00 %|383,2|198,1|-|-|37 198,9|80,3|-|
|Givenchy SA<br>Paris|EUR|203,0|(336,6)|99,99 %|348,8|-|-|0,3|180,5|(180,8)|-|
|Make Up For Ever SA<br>Paris|EUR|1,1|3,1|99,99 %|337,3|5,6|-|-|73,5|(49,9)|-|
|Bentim International SA<br>Nyon|CHF|5,5|71,1|100,00 %|303,1|303,1|-|-|4,5|4,8|107,2|
```

**[S4] LVMH | pages 23, 24** (`LVMH-2025-00071`)

```text
la nature. Fred célèbrera son 90e anniversaire avec le lancement
de la collection de Haute Joaillerie Monsieur Fred Golden Light
et l’animation de ses lignes iconiques. Repossi fêtera 40 ans de
présence place Vendôme et ouvrira une boutique à Londres.
Fred s’attache à dynamiser ses collections emblématiques :
Force 10 connaît un succès majeur avec le lancement de Force
10 Rise et la prolongation du partenariat avec Roland Garros ;
Chance Infinie développe une nouvelle esthétique. La Maison
affirme son positionnement de « Joaillier Solaire » avec de
5.
DISTRIBUTION SÉLECTIVE
En 2025, les ventes du groupe d’activités Distribution sélective
ont représenté 23 % des ventes totales de LVMH.
Marché, grand magasin à l’atmosphère unique situé à Paris, ainsi
que Duty Free Shoppers (« DFS »), présent dans la distribution
spécifiquement conçue pour la clientèle des voyageurs
internationaux (« travel retail »).
L’activité Distribution sélective est représentée par Sephora,
premier distributeur au monde de la beauté sélective, Le Bon
5.1
Position concurrentielle
La distribution de la beauté est très fragmentée, couverte à la fois par des grandes enseignes spécialisées, des grands magasins,
des sites internet et des parfumeries indépendantes.
21
Document d’enregistrement universel 2025
Présentation des activités, faits marquants et perspectives
Distribution sélective
5.2
Distribution et digitalisation
sociaux, la Maison conçoit une expérience de la beauté omnicanale,
toujours plus innovante et personnalisée, offrant interactivité,
flexibilité et fluidité dans le parcours d’achat.
Sephora commercialise des produits de beauté. Les boutiques
```

**[S5] LVMH | pages 322** (`LVMH-2025-01308`)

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

**[S6] LVMH | pages 24** (`LVMH-2025-00072`)

```text
Distribution sélective
5.2
Distribution et digitalisation
sociaux, la Maison conçoit une expérience de la beauté omnicanale,
toujours plus innovante et personnalisée, offrant interactivité,
flexibilité et fluidité dans le parcours d’achat.
Sephora commercialise des produits de beauté. Les boutiques
sont structurées en espaces dédiés au parfum, au maquillage, au
soin de la peau et des cheveux, aux services. Les clients y ont la
liberté d’essayer des produits, et peuvent bénéficier de recom­
mandations sur mesure de la part des conseillères et conseillers
beauté. La qualité de ce concept a permis à Sephora de conquérir
la confiance des marques de parfums et cosmétiques.
Grâce à son réseau de distribution qui s’étend sur 35 pays et
compte 2 242 boutiques au 31 décembre 2025, ses sites internet,
ses applications mobiles et sa présence forte sur les réseaux
DFS a développé son activité grâce à des partenariats avec les tour-
opérateurs internationaux et avec les grandes marques de luxe.
À travers ses concessions aéroportuaires et ses boutiques Gallerias
de centre‑ville qui assurent aujourd’hui approximativement
les deux tiers de ses ventes, elle est notamment implantée aux
États-Unis et dans les destinations touristiques de la région
Asie-Pacifique.
5.3
Faits marquants 2025 et perspectives 2026
Avec Rhode, la marque de maquillage et soin « née en ligne »
fondée par Hailey Bieber, lancée en Amérique du Nord puis au
Royaume-Uni, Sephora effectue son lancement le plus important
jamais réalisé. Sa stratégie de partenariats est aussi poursuivie,
comme en témoigne la nouvelle campagne « We Belong to
Something Beautiful » avec la marque Haus Labs de Lady Gaga.
```

**[S7] LVMH | pages 101** (`LVMH-2025-00392`)

```text
|**Cible**|Opérations LVMH<br>—	 100 % des quantités de cuir et de textile achetés<br>auprès de fournisseurs certifiés ZDHC<br>—	 Vérification de la conformité de 100 % des<br>formulations chimique à la MRSL ZDHC avec<br>un taux de conformité recommandé de 60 %|Fournisseurs<br>—	 65 % des quantités de cuir et de textile achetés<br>auprès de fournisseurs certifiés ZDHC<br>—	 Vérification de la conformité de 65 % des<br>formulations chimique à la MRSL ZDHC avec<br>un taux de conformité recommandé de 60 %|
|**Année cible**|2026|2026|
|**Périmètre**|Tanneries et sites de production<br>textile opérés par LVMH|Tanneries et sites de production textile fournisseurs|
|**Méthode**|Analyse documentaire des substances utilisées|Analyse documentaire des substances utilisées|
|**Preuve scientifique**|Étude de l’Agence Européenne de l’environnement<br>sur l’impact environnemental des textiles|Étude de l’Agence Européenne de l’environnement<br>sur l’impact environnemental des textiles|
|**Partie prenante**|/|/|
|**Modification de**<br>**l’objectif ou changement**<br>**méthodologique**|/|/|
```

**[S8] LVMH | pages 184** (`LVMH-2025-00772`)

```text
À travers le troisième pilier de sa politique Diversité & Inclusion
dédié à l’image, le Groupe s’assure que les valeurs et les principes
d’une culture inclusive s’étendent de l’expérience en boutiques
de ses clients à ses campagnes de publicité. Les Maisons sont
encouragées à représenter la diversité des clients et des marchés du
Groupe afin que chacun se sente accueilli, respecté et représenté.
En 2017, la Charte sur les relations de travail avec les mannequins,
établie par le Groupe a pour objectif de changer certaines
pratiques dans l’univers de la mode, en particulier en luttant
contre les stéréotypes liés à l’apparence physique. Ainsi, les
marques s’engagent à exclure les tailles 32 pour les femmes et
42 pour les hommes (tailles françaises) de leurs castings. Elles
doivent donc demander aux agences de ne leur présenter que
des mannequins au minimum de taille 34 pour les femmes et
44 pour les hommes.
Politique de Sephora pour la distribution
des produits de Parfums et Cosmétiques
Conscient de son impact en matière de prescription d’une norme
de la beauté et de son rôle potentiel dans la perpétuation de
stéréotypes à travers ses communications, LVMH s’est doté dès
2017 d’une Charte incluant l’apparence physique des modèles
et mannequins et continue de déployer sectoriellement des
politiques spécifiques. Le Groupe s’efforce de garantir que
chacun se sente accueilli, respecté et représenté, grâce à tous
les éléments constituant l’image du Groupe et de ses Maisons :
des campagnes de publicité à l’expérience en boutique.
L’engagement de Sephora envers une beauté porteuse de sens
```

**[S9] LVMH | pages 236, 237** (`LVMH-2025-00968`)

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

**[S10] LVMH | pages 174, 175** (`LVMH-2025-00734`)

```text
de marques appartenant à des minorités sous‑représentées au
sein de son assortiment. Sephora Canada a rejoint l’initiative en
2021. Depuis lors, Sephora a presque triplé son assortiment global
de marques appartenant à des personnes issues de minorités. En
2023, Sephora a lancé aux États-Unis la toute première bourse
Sephora Beauty Grant en partenariat avec Fifteen Percent Pledge. La
bourse accorde 100 000 dollars à un entrepreneur dans le secteur
de la beauté pour lui permettre d’atteindre le niveau supérieur
de croissance et de potentiel pour sa marque. Le programme
a été renouvelé en 2024 et sera reconduit en 2025 en fonction
des besoins à venir. Sephora a également lancé une initiative
« In China for China », un programme d’incubation destiné à
soutenir les marques et entrepreneurs de beauté chinois, en ligne
avec l’objectif clé de Sephora de proposer des produits de beauté
issus d’une chaîne d’approvisionnement diversifiée.
172
Document d’enregistrement universel 2025
Rapport de durabilité
Social
3.
COMMUNAUTÉS IMPACTÉES
3.1
Stratégie et modèle économique
3.1.1
Consultation des parties prenantes
3.1.2
Interaction entre les impacts,
risques et opportunités, et la stratégie
et le modèle économique du Groupe
L’analyse de double matérialité a permis d’identifier les impacts
et opportunités suivantes qui sont directement en lien avec le
modèle d’affaire de LVMH :
• impact positif lié à la dynamisation des territoires par la
création d’emplois et l’empreinte économique du Groupe
(toutes activités) ;
• impact positif lié à la contribution à l’égalité des chances par
l’insertion dans le monde professionnel des jeunes et des
populations vulnérables (toutes activités) ;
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

## 25. t-bnp-15 (clarification justifiée, BNP Paribas)

**Question** : Quels administrateurs ont quitté le Conseil à l'occasion de l'assemblée générale de 2025 ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous connaître les administrateurs ayant quitté le Conseil à l'occasion de l'assemblée générale de 2025 ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 408** (`Schneider_Electric-2025-01751`)

```text
Assemblée générale annuelle.
M. Gregory Spierkel, membre du Conseil d'administration depuis 10 ans, a décidé de démissionner de son mandat d’administrateur à
compter du 28 octobre 2025, conformément aux règles du Conseil d’administration, afin de pouvoir consacrer suffisamment de temps à
un nouveau projet professionnel. Le Conseil d’administration exprime sa gratitude envers M. Gregory Spierkel pour son implication dans
les travaux du Conseil d’administration et son engagement de longue date.
408
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Document d’Enregistrement Unive|ersel|Col3|Col4|Taux de participation|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|||||Taux de participation|Taux de participation|||||||
|Informations personnelles<br>Position au|sein du Conseil|sein du Conseil||en 2025|en 2025|||Participation à|des comités|du Conseil||
|||||||||||||
```

**[S2] Schneider Electric | pages 408, 409** (`Schneider_Electric-2025-01759`)

```text
|Col1|Nom|Sexe|Nationalité Date de nomination|Col5|Col6|Col7|Col8|Col9|Col10|Échéance du<br>mandat|
|---|---|---|---|---|---|---|---|---|---|---|
|Administrateurs dont le mandat a été renouvelé|Anna Ohlsson-Leijon|F|||||||Avril 2021|AGA* 2029|
|en 2025|Jean-Pascal Tricoire|H|||||||Avril 2013|AGA* 2029|
||Bruno Turchet|H|||||||Avril 2021|AGA* 2029|
|Administrateur entré au Conseil d’administration|Laura Ding|F|||||||Mai 2025|AGA* 2029|
|en 2025|||||||||||
|Censeur entré au Conseil d’administration en 2025|Ellyn Shook|F|||||||Octobre 2025|AGA* 2026|
|Administrateurs ayant quitté le Conseil d’administration en|Léo Apotheker|H|||||||Avril 2008|Mai 2025|
|2025|Xiaoyun Ma|F|||||||Avril 2017|Mai 2025|
||Gregory Spierkel|H|||||||Avril 2015|Octobre 2025|
G O U V E R N E M E N T D ’ E N T R E P R I S E
4.1.1.2 Biographies du Directeur général et des membres du Conseil d’administration
R I
```

**[S3] LVMH | pages 285** (`LVMH-2025-01152`)

```text
prendra fin à l’issue de l’Assemblée générale des actionnaires
appelée à statuer en 2029 sur les comptes de l’exercice écoulé.
En vue d’assurer un renouvellement des mandats des Admi­
nistrateurs aussi équilibrés dans le temps que possible, et en
tout cas complet pour chaque période de trois ans, le Conseil
d’administration a mis en place un renouvellement par roulement
depuis 2010.
L’échelonnement en vigueur des mandats, compris entre quatre et
six membres par année, est de nature à favoriser le renouvellement
harmonieux recommandé par le Code AFEP/MEDEF.
Enfin, le Conseil d’administration a été informé du renouvel­
lement du mandat d’Administrateur représentant les salariés
de Monsieur Dominique Aumont, désigné par le Comité de
Groupe de LVMH le 15 octobre 2025, et de la désignation
de Madame Lydia Zune par le Comité commun des Sociétés
européennes le 10 décembre 2025. Ces désignations prendront
effet à l’issue de l’Assemblée générale du 23 avril 2026.
Lors de sa réunion du 27 janvier 2026, le Conseil d’admini­
stration a examiné les mandats d’Administrateur de
Mesdames Delphine Arnault, Wei Sun Christianson,
Marie-Josée Kravis, Marie-Laure Sauty de Chalon, Natacha Valla
et de Monsieur Laurent Mignon, arrivant à échéance à l’issue
de l’Assemblée générale du 23 avril 2026.
Le Conseil d’administration, sous réserve des décisions de
l’Assemblée générale du 23 avril 2026, sera donc composé de
seize (16) membres : Mesdames Delphine Arnault, Sophie Chassat,
Wei Sun Christianson, Clara Gaymard, Ariane Gorin, Marie-Josée
```

**[S4] BNP Paribas | pages 65, 66** (`BNP_Paribas-2025-00264`)

```text
une formation certifiante d’administrateur de sociétés. Les
administrateurs représentant les salariés ainsi que l’administratrice
représentant les salariés actionnaires bénéficient également, comme
tout autre administrateur, des formations assurées par BNP Paribas
telles que décrites ci‑dessus, venant compléter leurs formations
externes.
La société consacre en outre les ressources humaines et financières
nécessaires à la formation des administrateurs. Ainsi, le Conseil
d’administration élabore un programme de formation à destination
des nouveaux administrateurs. En outre, chaque année, trois
demi‑journées de formation (comportant chacune deux sessions)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
63
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
1.e
Assiduité des administrateurs aux séances du Conseil et des Comités en 2025
Le mandat de M
Valérie Chort a débuté à l’issue de l’Assemblée Générale des actionnaires du 13 mai 2025.
(1)
me
Le mandat de M
Marion Guillou a pris fin à l’issue de l’Assemblée Générale des actionnaires du 13 mai 2025.
(2)
me
Le mandat de M. Bertrand de Mazières a débuté à l’issue de l’Assemblée Générale des actionnaires du 13 mai 2025.
(3)
Le mandat de M. Nicolas Peter a débuté à l’issue de l’Assemblée Générale des actionnaires du 13 mai 2025.
(4)
Le mandat de M. Guillaume Poupard a débuté à l’issue de l’Assemblée Générale des actionnaires du 13 mai 2025.
(5)
Le mandat de M. Michel Tilmant a pris fin à l’issue de l’Assemblée Générale des actionnaires du 13 mai 2025.
(6)
er
```

**[S5] Schneider Electric | pages 437, 438** (`Schneider_Electric-2025-01891`)

```text
||• Revue du rapport de gestion ;|
||• Revue des principaux litiges.|
Chapitre 4 – Rapport sur le gouvernement d’entreprise
4.1 Rapport sur le gouvernement d’entreprise
4.1.3.2 Comité Gouvernance, Nominations & Développement durable
8
6
83 %
98 %
réunions en 2025*
membres
d’administrateurs indépendants
de taux de participation
Composition au 31 décembre 2025
Changements dans la composition en 2025
• Présidence : aucun changement.
• Composition : M. Léo Apotheker et M. Gregory Spierkel ont quitté le Comité respectivement le 7 mai et 28 octobre 2025.
M. Philippe Knoche et Mme Jill Lee ont été nommés membres du Comité à compter du 29 octobre 2025.
Taux de participation individuel en 2025
• Jean-Pascal Tricoire 100 %
• Fred Kindle 100 %
• Philippe Knoche 100 %
• Linda Knoll 100 %
• Jill Lee 100 %
• Anders Runevad 88 %
Fonctionnement
• Le Comité se réunit à l’initiative de son/sa Président(e) ou à la
demande du Directeur général.
• L’ordre du jour est établi par le/la Président(e), en concertation
avec le Directeur général.
• Le Comité tient au moins trois réunions par an.
• Le Comité peut entendre toute personne qu’il souhaite.
• Le Secrétaire du Conseil d’administration est le secrétaire
du Comité.
Missions
Objet
Détail des missions
Nominations & plans
de succession
• Formuler des propositions au Conseil d’administration en vue de toute nomination au Conseil
d’administration : administrateurs ou censeurs, Président du Conseil d’administration, Vice-Président &
Administrateur référent indépendant, Présidents et membres des comités ;
```

**[S6] BNP Paribas | pages 73** (`BNP_Paribas-2025-00291`)

```text
renouvellement des mandats d’administrateur arrivant à
échéance en 2025 de M. Jean‑Laurent Bonnafé et de M
Lieve
Logghe. Il n’a pas été proposé de renouveler les mandats
d’administrateur de M
Marion Guillou, du fait de douze ans
de mandat chez BNP Paribas, et de M. Michel Tilmant, du fait de
plus de douze ans de mandat chez BNP Paribas, ces derniers ne
répondant plus aux critères du Code de gouvernement
d’entreprise définissant un administrateur indépendant ;
■
■
me
me
me
a proposé au Conseil d’administration de soumettre au vote de
l’Assemblée Générale des actionnaires les nominations en tant
qu’administrateurs de M
Valérie Chort et MM.   Bertrand
de Mazières, Nicolas Peter et Guillaume Poupard, après s’être
assuré qu’ils remplissaient les critères définis par la Politique
d’aptitude ;
■
a passé en revue la situation de chacun des administrateurs et
a décidé de proposer au Conseil d’administration, à compter de
l’Assemblée Générale des actionnaires du 13 mai 2025 :
a nommé, à compter de l’Assemblée Générale des
actionnaires du 13 mai 2025, M
Valérie Chort, membre
du Comité des comptes et du Comité des rémunérations,
M
Lieve Logghe, membre du Comité de gouvernance,
d’éthique, des nominations et de la RSE, M.   Bertrand
de   Mazières, membre du Comité des comptes et du
Comité de contrôle interne, des risques et de la
conformité, M.   Nicolas Peter, membre du Comité des
comptes et du Comité des rémunérations et M. Guillaume
Poupard, membre du Comité de contrôle interne, des
risques et de la conformité ;
■
me
la nomination de M
```

**[S7] BNP Paribas | pages 72, 73** (`BNP_Paribas-2025-00290`)

```text
d’administration en 2025
a passé en revue de manière régulière les principaux plans de
remédiation en cours et les progrès accomplis ;
■
Réunions
Nombre
de membres
Taux
d’assiduité
4
5
100 %
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
70
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
Évolution de la composition du Conseil
d’administration et des Comités spécialisés
Le Conseil :
Le Comité de gouvernance, d’éthique, des nominations et de la RSE :
■
■
a été informé de l’ensemble des travaux du Comité de
gouvernance, d’éthique, des nominations et de la RSE
portant sur l’évolution de la composition du Conseil
d’administration et des Comités spécialisés ;
■
me
me
a proposé à l’Assemblée Générale des actionnaires le
renouvellement
des
mandats
d’administrateur
de
M. Jean‑Laurent Bonnafé et de M
Lieve Logghe ;
me
■
me
a proposé à l’Assemblée Générale des actionnaires les
nominations en tant qu’administrateurs de M
Valérie
Chort et MM.   Bertrand de   Mazières, Nicolas Peter et
Guillaume Poupard ;
a
examiné
les
dates
d’échéance
des
mandats
des
administrateurs et a proposé au Conseil d’administration de
soumettre au vote de l’Assemblée Générale des actionnaires le
renouvellement des mandats d’administrateur arrivant à
échéance en 2025 de M. Jean‑Laurent Bonnafé et de M
Lieve
Logghe. Il n’a pas été proposé de renouveler les mandats
d’administrateur de M
Marion Guillou, du fait de douze ans
```

**[S8] Safran | pages 129** (`Safran-2025-00424`)

```text
|nombre de mandats exercés dans d’autres sociétés et du<br>taux de participation aux réunions du Conseil et, le cas<br>échéant, des comités dont il fait partie,<br>●le cas échéant, l’analyse des liens d’affaires avec le Groupe ;|L’assemblée générale du 22 mai 2025 a approuvé le<br>renouvellement des mandats de Patrick Pélata et de Fabienne<br>Lecorvaisier, à l’issue de cette assemblée générale et pour<br>une durée de quatre  ans, soit jusqu’à l’issue de l’assemblée|
|◼décision du Conseil d’administration, sur recommandation du|générale ordinaire 2029 ;|
|comité des nominations et des rémunérations, et proposition de<br>renouvellement à l’assemblée générale, la motivation faisant<br>l’objet d’une information dans le rapport à l’assemblée générale.|◼**en prévision de l’arrivée à échéance du mandat d’administrateur**<br>**indépendant de Robert Peugeot**<br>Robert<br>Peugeot,<br>fin<br>2025,<br>a <br>manifesté<br>auprès<br>de<br>l’administrateur référent (Patrick Pélata) et du Président du<br>Conseil le souhait d’être renouvelé dans ses fonctions. Le<br>processus de renouvellement a été conduit fin 2025 et soumis|
```

**[S9] BNP Paribas | pages 59** (`BNP_Paribas-2025-00241`)

```text
accord préalable au Comité des comptes toute mission non couverte
par le mandat des Commissaires aux comptes dont le montant
d’honoraires (hors taxes) excède 1 million d’euros (article 7.1.4).
1.b
Le Conseil d’administration : un organe collégial doté d’une compétence collective
La composition du Conseil d’administration (au 31 décembre 2025)
Générale, et nommé MM.   Nicolas Peter et Guillaume Poupard en
tant qu’administrateurs indépendants.
me
me
er
me
Sur proposition du Conseil d’administration, l’Assemblée Générale
des actionnaires du 13 mai 2025 a renouvelé pour une durée de trois
ans les mandats d’administrateur de M. Jean‑Laurent Bonnafé et de
M
Lieve Logghe, nommé M
Valérie Chort en tant
qu’administratrice indépendante en remplacement de M
Marion
Guillou dont le mandat arrivait à expiration à l’issue de l’Assemblée
Générale,
nommé
M.
Bertrand
de
Mazières
en
tant
qu’administrateur indépendant en remplacement de M.   Michel
Tilmant dont le mandat arrivait à expiration à l’issue de l’Assemblée
Nommé censeur par le Conseil d’administration à compter du
1
octobre 2024, M.   Bertrand de   Mazières a participé en cette
qualité aux séances du Conseil d’administration avec voix
consultative, ainsi qu’aux séances du Comité des comptes et du
Comité de contrôle interne, des risques et de la conformité, jusqu’à
sa nomination en tant qu’administrateur indépendant, le 13 mai
2025.
Au 31 décembre 2025 :
Représentation
Indépendance
des femmes
Nombre d’adm.
Dont adm. élus
par les salariés
Nationalités
Dont adm. représentant
les salariés actionnaires
16
2
1
5
46 %
85 %
```

**[S10] Safran | pages 129** (`Safran-2025-00423`)

```text
|●l’appréciation de la contribution de l’administrateur aux<br>travaux du Conseil et le cas échéant des comités concernés,<br>●la disponibilité de l’administrateur, notamment au regard du|En outre, le Conseil a procédé à l’évaluation de leurs<br>contributions individuelles respectives aux travaux du Conseil<br>et à ceux des comités dont ils sont membres.|
|nombre de mandats exercés dans d’autres sociétés et du<br>taux de participation aux réunions du Conseil et, le cas<br>échéant, des comités dont il fait partie,<br>●le cas échéant, l’analyse des liens d’affaires avec le Groupe ;|L’assemblée générale du 22 mai 2025 a approuvé le<br>renouvellement des mandats de Patrick Pélata et de Fabienne<br>Lecorvaisier, à l’issue de cette assemblée générale et pour<br>une durée de quatre  ans, soit jusqu’à l’issue de l’assemblée|
|◼décision du Conseil d’administration, sur recommandation du|générale ordinaire 2029 ;|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-bnp-15#1 : p46 (fait texte : voir la page) ; p59 (fait texte : voir la page)
- t-bnp-15#2 : p52 (fait texte : voir la page) ; p59 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-bnp-15#1] (requis) Marion Guillou a quitté le Conseil à l'issue de l'AG 2025 — période : mai 2025 ; périmètre : BNP Paribas → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.
- [ ] oui [ ] non — [t-bnp-15#2] (requis) Michel Tilmant a quitté le Conseil à l'issue de l'AG 2025 — période : mai 2025 ; périmètre : BNP Paribas → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions sur l'entreprise.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 26. t-lvmh-16 (clarification justifiée, LVMH)

**Question** : Quel résultat net la société mère a-t-elle dégagé en 2024 ?

**Statut** `clarify`. **Réponse** : Veuillez préciser pour quelle entreprise vous souhaitez connaître le résultat net de la société mère en 2024 (Schneider Electric, LVMH, Safran, TotalEnergies ou BNP Paribas) ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 494** (`Schneider_Electric-2025-02149`)

```text
|Quote-part de résultat des sociétés mises en équivalence|14|14|17|
|Dépréciation des participations dans les entreprises associées et coentreprises|14|(388)|(220)|
|**RÉSULTAT NET**||**4 351**|**4 439**|
|_dont part attribuable aux actionnaires de la société mère_||_4 163_|_4 269_|
|_dont part attribuable aux actionnaires minoritaires_||_188_|_170_|
|Résultat net (part attribuable aux actionnaires de la société mère) par action (en euros/action)|20|7,41|7,61|
|Résultat net (part attribuable aux actionnaires de la société mère) après dilution (en euros/action)|20|7,33|7,53|
|(en millions d'euros)|Note|2025|2024|
|---|---|---|---|
|**Résultat net**||**4 351**|**4 439**|
|**Autres éléments du résultat global :**||||
|Écarts de conversion||(3 531)|1 426|
|Réévaluation des actifs et passifs liée à l'hyperinﬂation||-|44|
|Réévaluation des instruments dérivés de couverture||81|(29)|
|Impôts sur la réévaluation des instruments dérivés de couverture|20|(42)|6|
```

**[S2] Schneider Electric | pages 555, 556** (`Schneider_Electric-2025-02423`)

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

**[S3] LVMH | pages 334, 335** (`LVMH-2025-01353`)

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

**[S4] Safran | pages 70** (`Safran-2025-00229`)

```text
|Dotations nettes aux amortissements et aux provisions|(1 270)|(1 147)|
|Dépréciations d’actifs|19|6|
|Autres produits et charges opérationnels courants|39|(12)|
|Quote-part dans le résultat net des co-entreprises|159|222|
|**Résultat opérationnel courant**|**4 119**|**5 197**|
|Autres produits et charges opérationnels non courants|6|(479)|
|**Résultat opérationnel**|**4 125**|**4 718**|
|Coût de la dette nette|157|116|
|Résultat financier lié au change|(106)|10|
|Autres produits et charges financiers|(28)|13|
|**Résultat financier**|**23**|**139**|
|**Résultat avant impôts**|**4 148**|**4 857**|
|Produit (charge) d’impôts|(987)|(1 571)|
|**RÉSULTAT DE LA PÉRIODE**|**3 161**|**3 286**|
|**Attribuable :**|||
|◼aux propriétaires de la société mère|3 068|3 174|
|◼aux participations ne donnant pas le contrôle|93|112|
|**Résultat net par action attribuable aux propriétaires de la société mère**_(en euros)_|||
|Résultat par action de base : bénéfice/(perte)|7,37(1)|7,60(3)|
```

**[S5] Safran | pages 201, 202** (`Safran-2025-00707`)

```text
|◼aux propriétaires de la société mère||(667)|7 177|
|◼aux participations ne donnant pas le contrôle||92|109|
|**Résultat net par action attribuable aux propriétaires de la société mère**_(en euros)_|**5.5**|||
|Résultat par action de base : bénéfice/(perte)||(1,60)|17,17|
|Résultat par action dilué : bénéfice/(perte)||(1,60)|17,17|
3
ÉTATS FINANCIERS
Comptes consolidés du Groupe au 31 décembre 2025
État du résultat global
Les notes annexes font partie intégrante des états financiers consolidés.
État de la situation financière consolidée
ACTIF
200
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|(en millions d'euros)|Note|31.12.2024|31.12.2025|
|---|---|---|---|
|**Résultat net de la période**||**(575)**|**7 286**|
|**Autres éléments du résultat global**||||
|**Éléments recyclables en résultat net**||**366**|**(750)**|
|Écarts de conversion||315|(638)|
|Réévaluation des instruments de couverture||(10)|16|
|Impôt sur les autres éléments recyclables du résultat global||3|(4)|
|Quote-part recyclable des autres éléments du résultat global||||
|des sociétés mises en équivalence (nette d'impôt)|6.1.5|58|(124)|
```

**[S6] TotalEnergies | pages 56** (`TotalEnergies-2025-00239`)

```text
La rentabilité des capitaux employés moyens(a) s’est établie à 12,6% sur l’année 2025.
(a) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
1.8.1.6 Résultats 2025 de TotalEnergies SE
Le résultat de TotalEnergies SE, société mère, s’établit à 13 721 millions d’euros en 2025, contre 15 275 millions d’euros en 2024.
(1) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
(2) Ces rachats d’actions sont nets de frais et taxes et incluent les rachats couvrant les plans d’attribution d’actions aux employés.
(3) Se reporter au glossaire pour les définitions et informations additionnelles sur les indicateurs alternatifs de performance (Non-GAAP measures) et au point 1.8 pour les tableaux de
réconciliation.
56
TotalEnergies — Document d’enregistrement universel 2025
```

**[S7] Safran | pages 70, 71** (`Safran-2025-00230`)

```text
|◼aux participations ne donnant pas le contrôle|93|112|
|**Résultat net par action attribuable aux propriétaires de la société mère**_(en euros)_|||
|Résultat par action de base : bénéfice/(perte)|7,37(1)|7,60(3)|
|Résultat par action dilué : bénéfice/(perte)|7,29(2)|7,60(3)|
Commentaires sur la performance 2025 en données ajustées et perspectives 2026
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Commentaires sur l’activité du Groupe
Chiffre d’affaires ajusté
Le chiffre d’affaires 2025 ressort à 31 329 millions d’euros, en hausse de 14,7 % par rapport à 2024 (+ 14,8 % sur une base organique).
Les variations de périmètre ont eu un impact positif de 831 millions d’euros (1) notamment suite à l’acquisition en juillet des activités de
commande de vol et d’actionnement de Collins Aerospace, dont la contribution sur cinq mois s’établit à 618 millions d’euros. L’effet de
change s’élève à (864) millions d’euros, avec un taux de change spot EUR/USD moyen de 1,13 en 2025 (1,08 en 2024). Le taux couvert
EUR/USD en 2025 s’établit à 1,12 (identique à celui de 2024).
Chiffre d’affaires par division, sur une base organique :
◼Le chiffre d’affaires de la Propulsion a progressé de 17,6 %
Avec le dynamisme du trafic aérien, les activités de services
enregistrent une hausse de 12,2  %, avec une croissance
```

**[S8] Schneider Electric | pages 552, 553** (`Schneider_Electric-2025-02408`)

```text
|Dépréciation desparticipations dans les entreprises associées et coentreprises|(388)|(220)|76,4 %|
|**RÉSULTAT NET**|**4** **351**|**4** **439**|**(2,0) %**|
|_dont part attribuable aux actionnaires de la société mère_|_4_ _163_|_4_ _269_|_(2,5) %_|
|_dont part attribuable aux actionnaires minoritaires_|_188_|_170_|_10,6 %_|
|Résultat net (part attribuable aux actionnaires de la société mère) par action (en euros/action)|7,41|7,61|(2,7) %|
|Résultat net(part attribuable aux actionnaires de la société mère) après dilution(en euros/action)|7,33|7,53|(2,6) %|
C O M P T E S
Évolution du chiffre d’affaires par segment de reporting
Le tableau suivant présente le chiffre d’affaires par segment de reporting pour les exercices se terminant au 31 décembre 2025 et 2024 :
Le segment Gestion de l’énergie réalise un chiffre d’affaires de 33 130 millions d’euros, soit 83% du chiffre d’affaires du Groupe, en
croissance organique de +10,3%. Le Groupe bénéficie de la demande continue du marché, en particulier pour les offres de Systèmes sur
les marchés finaux des centres de données et des infrastructures, et malgré une faiblesse persistante du marché des bâtiments
résidentiels. L’Amérique du Nord est en croissance organique de +17%, portée par la forte croissance des Systèmes et des Services,
```

**[S9] BNP Paribas | pages 206** (`BNP_Paribas-2025-00829`)

```text
|Résultat net de l’exercice 2024<br>Situation au 31 décembre 2024|11 688<br>11 688<br>20 133<br>12 129<br>98 383<br>130 645<br>724<br>(288)<br>596|
|Affectation du résultat de l’exercice 2024|(5 413)<br>(5 413)|
|Augmentations de capital et émissions|-|
|Réductions ou remboursements de capital|(1 124)<br>(1 534)<br>63<br>(2 595)|
|Mouvements sur titres propres|(1 181)<br>19<br>177<br>(985)|
|Opérations résultant de plans de paiement en actions|(7)<br>(7)|
|Rémunération des TSSDI|(822)<br>(822)|
|Opérations internes affectant les actionnaires<br>minoritaires_(note 8.b)_|(35)<br>(35)|
|Mouvements de périmètre affectant les intérêts<br>minoritaires (_note_ _8.b_)|-|
|Opérations d’acquisition de participations<br>complémentaires ou de cession partielle_(note_ _8.b)_|2<br>2|
|Variation des engagements de rachat des<br>participations aux actionnaires minoritaires|4<br>4|
|Autres variations|(155)<br>(155)|
|Gains ou pertes réalisés reclassés en réserves|39<br>39<br>(59)<br>20|
```

**[S10] TotalEnergies | pages 53** (`TotalEnergies-2025-00222`)

```text
|Résultats (en millions de dollars sauf le taux moyen d’imposition)|2025|2024|2023|
|---|---|---|---|
|Résultat opérationnel net ajusté|8 399|10 004|10 942|
|_Quote-part du résultat net ajusté des sociétés mises en équivalence_|_714_|_742_|_539_|
|Taux moyen d’imposition(a)|49,9%|47,8%|50,0%|
|Investissements organiques(b)|9 564|9 060|10 232|
|Acquisitions nettes de cessions(b)|(305)|(207)|(2 706)|
|Investissements nets(b)|9 259|8 853|7 526|
|Marge brute d’autofinancement (CFFO)(b)|15 646|17 049|19 126|
|Flux de trésorerie d’exploitation|14 949|17 388|18 531|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-16#1 : p335 : « …t du résultat d’intégration fiscale, le résultat net s’élève à 8 984,3 millions d’euros, en diminution par rapport à celui de l’exercice 2024 qui s’élevait à 9 587,5 millions d’euros. Le résultat de gestion des filiales et participations est de 9 424,5 millions d’euros en 2025, contre 10 213,4 millions d’euros en 2024. C… » ; p419 : « …ciétés|9|390,5|290,9| |**Total des produits**||**11 598,6**|**12 973,2**| |**Total des charges**||**(2 614,3)**|**(3 385,7)**| |**RÉSULTAT NET**||**8 984,3**|**9 587,5**|… » ; p421 : « …5,1<br>331,3| |Autres réserves||1 607,3|1 945,7| |**Réserves**||**1 953,6**|**2 292,1**| |Report à nouveau||22 156,5|20 048,7| |Résultat de l’exercice||8 984,3|9 587,5| |Acompte sur dividendes||(2 730,1)|(2 745,4)| |Provisions réglementées||0,1|0,1| |**CAPITAUX PROPRES**|16.2|**30 555,2**|**29 427,7**| |Provisions pour risque… » ; p422 : « …IATION DE LA TRÉSORERIE 420 Document d’enregistrement universel 2025 |(en millions d’euros)|2025|2024| |---|---|---| |**EXPLOITATION**||| |Résultat net|8 984,3|9 587,5| |Dépréciation et amortissement des actifs immobilisés|1 132,2|1 486,3| |Variation des autres provisions|73,2|291,9| |Plus ou moins‑values de cessions d’actifs… » ; p427 : « …)**|**(2,3)**|**(34,4)**|**290,9**|**(3 385,7)**| |**RÉSULTAT NET**|**651,4**|**(303,4)**|**(876,2)**|**10 212,3**|**(470,3)**|**(1,6)**|**(27,2)**|**402,5**|**9 587,5**|… » ; p429 : « …|-|-|-|-|-|1 945,7| |**Réserves**|**2 292,1**|**-**|**-**|**-**|**-**|**-**|**2 292,1**| |Report à nouveau|20 048,7|-|-|-|-|-|20 048,7| |Résultat de l’exercice|9 587,5|-|-|-|-|-|9 587,5| |Acompte sur dividendes|(2 745,4)|-|-|-|-|-|(2 745,4)| |Provisions réglementées|0,1|-|-|-|-|-|0,1| |**CAPITAUX PROPRES**|**29 427,7**|**-**|… » ; p438 : « …**<br>**dividendes**|**l’exercice**|**propres**| |**avant affectation du résultat**|**500 341 700**|**150,1**|**53,1**|**2 333,6**|**20 048,7**|**(2 745,4)**|**9 587,5**|**29 427,7**| |Affectation du résultat 2024|-|-|-|1 000,0|8 587,5|-|(9 587,5)|-| |Dividendes 2024|-|-|-|-|(6 501,9)|2 745,4|-|(3 756,5)| |Effet des actions a… » ; p446 : « …)/Charge d’impôts sur les bénéfices(a)|-|-|-|-|-| |Résultat après impôts et charges calculées|||||| |(amortissements et provisions)(b)|5 207,7|13 151,6|9 608,6|9 587,5|8 984,3| |Résultat distribué(c)|5 047,6|6 039,1|6 526,6|6 504,4|6 469,9| |**3. Résultats par action**|||||| |Résultat après impôts, mais avant charges|||||| |c… »

### Correctness

- [ ] oui [ ] non — [t-lvmh-16#1] (requis) Résultat net 2024 de la société mère — valeur : 9587,5 M€ — période : 2024 ; périmètre : comptes sociaux de LVMH SE → **absent**, contexte : oui — L'assistant n'a pas répondu à la question, il a demandé une précision sur la société.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 27. t-saf-16 (clarification justifiée, Safran)

**Question** : Quel est le montant total des provisions à la clôture 2025, et quelle en est la part non courante ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous connaître le montant total des provisions à la clôture 2025 et leur part non courante ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 379** (`LVMH-2025-01548`)

```text
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Provisions à plus d’un an|1 496|1 632|1 529|
|Positions fiscales incertaines|1 346|1 348|1 438|
|Instruments dérivés(a)|70|105|130|
|Participation du personnel aux résultats|112|129|132|
|Autres dettes|521|642|650|
|**Provisions et autres passifs non courants**|**3 546**|**3 856**|**3 880**|
|(en millions d’euros)<br>Provisions pour retraites, frais médicaux et engagements assimilés|2025<br>627|2024<br>650|2023<br>609|
|---|---|---|---|
|Provisions pour risques et charges|870|982|920|
|**Provisions à plus d’un an**|**1 496**|**1 632**|**1 529**|
|Provisions pour retraites, frais médicaux et engagements assimilés|14|14|17|
|Provisions pour risques et charges|672|653|578|
|**Provisions à moins d’un an**|**686**|**667**|**595**|
|**Total**|**2 182**|**2 299**|**2 125**|
```

**[S2] TotalEnergies | pages 508, 509** (`TotalEnergies-2025-02561`)

```text
|Au 31 décembre (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Provisions pour litiges|366|384|476|
|Provisions pour protection de l’environnement|544|611|750|
|Provisions pour restitution des sites|9 262|11 359|11 585|
|Autres provisions non courantes|3 316|3 032|3 588|
|_dont cessation d’activité_|_134_|_124_|_228_|
|_dont risques financiers sur des sociétés non consolidées et mises en équivalence_|_1 720_|_1 694_|_1 708_|
|Autres passifs non courants|3 834|4 486|4 858|
|**Total**|**17 322**|**19 872**|**21 257**|
Comptes consolidés
Provisions et autres passifs non courants
8
Variations des provisions et autres passifs non courants
Les variations des provisions et autres passifs non courants s’analysent comme suit :
Provisions pour restitution des sites
Principes comptables
Les dépenses futures de restitution des sites, résultant d’une
obligation légale ou implicite, sont provisionnées sur la base d’une
estimation raisonnable, au cours de l’exercice durant lequel apparaît
l’obligation.
En contrepartie de cette provision, les coûts de restitution des sites
sont capitalisés et intégrés à la valeur de l’actif sous-jacent et amortis
sur la durée d’utilité de cet actif.
L’impact du passage du temps sur la provision pour restitution des
```

**[S3] TotalEnergies | pages 508, 509** (`TotalEnergies-2025-02560`)

```text
|Col1|Col2|Impôt|Col4|
|---|---|---|---|
|Au 31 décembre 2025_(en millions de dollars)_|États-Unis|France|Australie|
|2026||||
|2027||||
|2028||||
|2029||||
|2030 et suivants|455|6||
|Indéfiniment reportables|575|993|571|
|**Total**|**1 030**|**999**|**571**|
|Au 31 décembre (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|Provisions pour litiges|366|384|476|
|Provisions pour protection de l’environnement|544|611|750|
|Provisions pour restitution des sites|9 262|11 359|11 585|
|Autres provisions non courantes|3 316|3 032|3 588|
|_dont cessation d’activité_|_134_|_124_|_228_|
|_dont risques financiers sur des sociétés non consolidées et mises en équivalence_|_1 720_|_1 694_|_1 708_|
|Autres passifs non courants|3 834|4 486|4 858|
|**Total**|**17 322**|**19 872**|**21 257**|
Comptes consolidés
Provisions et autres passifs non courants
8
Variations des provisions et autres passifs non courants
```

**[S4] LVMH | pages 378, 379** (`LVMH-2025-01545`)

```text
dette financière brute à taux fixe après effet des instruments
dérivés ;
19.7
Garanties et sûretés réelles
Au 31 décembre 2025, le montant de la dette financière couverte par des sûretés réelles est inférieur à 350 millions d’euros.
376
Document d’enregistrement universel 2025
|(en millions d’euros)|Échéance 2026|
|---|---|
|Premier trimestre|5 978|
|Deuxième trimestre|1 231|
|Troisième trimestre|163|
|Quatrième trimestre|552|
|**Total**|**7 925**|
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Euro|13 358|14 347|15 647|
|Dollar US|3 803|3 953|4 048|
|Franc suisse|785|651|375|
|Yen japonais|226|150|4|
|Autres devises|2 186|3 715|1 936|
|**Total(a)**|**20 358**|**22 815**|**22 010**|
États financiers
Annexe aux comptes consolidés
20. PROVISIONS ET AUTRES PASSIFS NON COURANTS
Les provisions et autres passifs non courants s’analysent ainsi :
(a) Voir Note 23.
Les provisions sont relatives aux natures de risques et charges suivantes :
Les soldes des provisions ont évolué de la façon suivante au cours de l’exercice :
(a) Inclut les effets des variations de change et des écarts de réévaluation. Voir Note 30 concernant les Provisions pour retraites, frais médicaux et assimilés.
```

**[S5] TotalEnergies | pages 508** (`TotalEnergies-2025-02558`)

```text
événement passé et qu’il est probable qu’elle provoquera une sortie
de ressources qui peut être estimée de manière fiable. Le montant
provisionné correspond à la meilleure estimation possible de
l’obligation.
En 2025, les provisions pour litiges s’élèvent à 366 millions de dollars
dont 241 millions de dollars dans l’Exploration-Production, notamment au
Brésil, en Angola et aux États-Unis, et 58 millions de dollars dans le
Raffinage-Chimie.
En 2023, les provisions pour litiges s’élevaient à 476 millions de dollars
dont 276 millions de dollars dans l’Exploration-Production, notamment
au Brésil, en Bolivie et en Angola, et 91 millions de dollars dans le
Raffinage-Chimie.
Les autres passifs non courants comprennent notamment les dettes dont
la maturité est supérieure à un an, liées à l’acquisition d’immobilisations.
En 2024, les provisions pour litiges s’élevaient à 384 millions de dollars
dont 187 millions de dollars dans l’Exploration-Production, notamment au
Brésil, en Bolivie et en Angola, et 93 millions de dollars dans l’Integrated
Power.
508
TotalEnergies — Document d’enregistrement universel 2025
```

**[S6] Schneider Electric | pages 495** (`Schneider_Electric-2025-02160`)

```text
|(en millions d'euros)|Note|31/12/2025|31/12/2024|
|---|---|---|---|
|**CAPITAUX PROPRES :**|**20**|||
|Capital social||2 308|2 303|
|Primes d'émission, de fusion, d'apport||2 844|3 354|
|Réserves consolidées et autres réserves||21 315|23 677|
|Réserves de conversion||(2 268)|1 155|
|**Total capitaux propres (part attribuable aux actionnaires de la société mère)**||**24 199**|**30 489**|
|Intérêts attribuables aux participations ne donnant pas le contrôle||256|791|
|**TOTAL CAPITAUX PROPRES**||**24 455**|**31 280**|
|**PASSIFS NON COURANTS :**||||
|Provisions pour retraites et engagements assimilés|21|1 048|1 098|
|Autres provisions non courantes|22|1 136|1 251|
|Dettes financières non courantes|23|15 021|10 910|
|Engagements d'achats de titres de minoritaires - part non courante|23|278|19|
|Passifs d'impôt différé|9|813|810|
|Autres dettes à long terme||1 247|1 006|
|**TOTAL PASSIFS NON COURANTS**||**19 543**|**15 094**|
|**PASSIFS COURANTS :**||||
```

**[S7] TotalEnergies | pages 507, 508** (`TotalEnergies-2025-02557`)

```text
|Au 31 décembre (en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|2024|||2|
|2025||2|2|
|2026|5|5|8|
|2027|6|4|3|
|2028(a)|6|5|1 201|
|2029(b)|4|216||
|2030 et suivants|560|||
|Indéfiniment reportables|2 768|3 092|1 882|
|**Total**|**3 349**|**3 324**|**3 098**|
Comptes consolidés
Provisions et autres passifs non courants
8
Au 31 décembre 2025, l’échéancier des impôts différés actifs sur déficits et crédits d’impôt reportables pour les principaux pays se décompose ainsi :
Note 12 Provisions et autres passifs non courants
12.1
Provisions et autres passifs non courants
Principes comptables
Les provisions et autres passifs non courants comprennent les
engagements dont l’échéance ou le montant sont incertains, découlant
de risques environnementaux, de risques réglementaires et fiscaux,
de litiges et d’autres risques.
Une provision est comptabilisée lorsqu’il existe, pour TotalEnergies,
une obligation actuelle, juridique ou implicite, résultant d’un
événement passé et qu’il est probable qu’elle provoquera une sortie
de ressources qui peut être estimée de manière fiable. Le montant
provisionné correspond à la meilleure estimation possible de
l’obligation.
En 2025, les provisions pour litiges s’élèvent à 366 millions de dollars
```

**[S8] LVMH | pages 448** (`LVMH-2025-01962`)

```text
corroboré les analyses présentées avec les données de marché disponibles. Ces analyses ont été menées avec nos experts en évaluation.
Enfin, nous avons également examiné le caractère approprié des informations fournies dans l’annexe aux comptes annuels.
Provisions pour risques et charges
Risque identifié
Les provisions pour risques et charges s’établissent à 1 553 millions d’euros au 31 décembre 2025 et sont principalement constituées des
provisions pour risques généraux à hauteur de 891 millions d’euros.
Les activités de la société ou de ses filiales sont exercées à un niveau international dans un cadre réglementaire souvent imprécis, évoluant
selon les pays et dans le temps, et s’appliquant à des domaines aussi variés que la composition des produits ou le calcul de l’impôt.
En particulier, comme indiqué dans la Note 17 de l’annexe aux comptes annuels, la société peut faire l’objet de contrôles fiscaux et, le
cas échéant, de demandes de rectifications de la part des administrations fiscales. Ces demandes de rectifications, ainsi que les positions
fiscales incertaines identifiées non encore notifiées, font l’objet de provisions appropriées dont le montant est revu régulièrement
conformément aux critères du règlement 2014‑03 de l’Autorité des Normes Comptables. L’évolution des provisions reflète notamment
la résolution de certaines discussions avec des administrations fiscales, douanières ou autres, tant en France qu’à l’étranger.
Nous avons considéré les provisions pour risques et charges comme un point clé de l’audit compte tenu des montants concernés et du
niveau de jugement requis pour l’évaluation de ces provisions dans un contexte réglementaire international en constante évolution.
Notre réponse
```

**[S9] LVMH | pages 438, 439** (`LVMH-2025-01924`)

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

**[S10] Schneider Electric | pages 520, 521** (`Schneider_Electric-2025-02275`)

```text
|(en millions d'euros)|2025|2024|
|---|---|---|
|**Provisions pour dépréciations à l'ouverture**|**(364)**|**(373)**|
|Dotations aux provisions|(154)|(173)|
|Reprises de provisions pour dépréciations avec utilisation|80|83|
|Reprises de provisions pour dépréciations sans utilisation|87|95|
|Écarts de conversion|30|(8)|
|Variation depérimètre et divers|4|12|
|**PROVISIONS POUR DÉPRÉCIATIONS À LA CLÔTURE**|**(317)**|**(364)**|
|(en millions d'euros)|31/12/2025|31/12/2024|
|---|---|---|
|Actifs sur contrat (Revenu non facturés)|2 740|2 244|
|Passifs sur contrat(Revenu différé)|(3 542)|(3 102)|
|**ACTIF NET SUR CONTRAT**|**(802)**|**(858)**|
C O M P T E S
Note 18 : Autres créances et charges constatées d’avance
AUTRES CRÉANCES ET CHARGES CONSTATÉES D'AVANCE
2 200
2 330
Note 19 : Trésorerie et équivalents de trésorerie
Principes comptables
à court terme, très liquides, facilement convertibles en un
montant de trésorerie déterminé à l’échéance. Elles incluent
notamment les dépôts bancaires, les billets de trésorerie
(commercial paper), les fonds monétaires (OPCVM) et
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-16#1 : p239 : « …ges|58|22|(16)<br>-|(3)|-|(1)|60| |Autres|421|244|(227)<br>-|(24)|21|3|438| |**PROVISIONS**|**3 008**|**985**|**(648)**<br>**(17)**|**(469)**|**97**|**(57)**|**2 899**| |**non courant**|**1 835**||||||**1 687**| |**courant**|**1 173**||||||**1 212**|… »
- t-saf-16#2 : p203 : « …|**Intérêts minoritaires (participations ne donnant pas le contrôle)**||**549**|**622**| |**Capitaux propres**||**10 725**|**15 461**| |Provisions|6.4.1|1 835|1 687| |Dettes soumises à des conditions particulières|6.5.4|287|275| |Passifs financiers non courants portant intérêts|6.5.2|3 788|2 446| |Dérivés passifs non coura… » ; p239 : « …21|244|(227)<br>-|(24)|21|3|438| |**PROVISIONS**|**3 008**|**985**|**(648)**<br>**(17)**|**(469)**|**97**|**(57)**|**2 899**| |**non courant**|**1 835**||||||**1 687**| |**courant**|**1 173**||||||**1 212**|… »

### Correctness

- [ ] oui [ ] non — [t-saf-16#1] (requis) Total des provisions au 31/12/2025 — valeur : 2899 M€ — période : 31/12/2025 ; périmètre : Safran consolidé → **absent**, contexte : non — L'assistant n'a pas fourni de réponse pour Safran.
- [ ] oui [ ] non — [t-saf-16#2] (requis) Provisions non courantes au 31/12/2025 — valeur : 1687 M€ — période : 31/12/2025 ; périmètre : Safran consolidé → **absent**, contexte : non — L'assistant n'a pas fourni de réponse pour Safran.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 28. t-lvmh-14 (clarification non justifiée, LVMH)

**Question** : Quel pourcentage d'intérêt le groupe détient-il dans la société Orient Express SAS, et comment la consolide-t-il ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 353** (`LVMH-2025-01419`)

```text
pourcentage d’intérêt dans les entités consolidées résulte
principalement de l’acquisition de 9 % complémentaires dans
Loro Piana auprès des actionnaires minoritaires.
En 2023, l’incidence sur la trésorerie nette des variations de
pourcentage d’intérêt dans les entités consolidées résultait
principalement des acquisitions de Minuty, Platinum Invest,
Barton Perreira et Vuarnet. Outre la trésorerie nette relative
aux acquisitions et cessions de titres consolidés, le Groupe peut
assumer les dettes financières des entités acquises, voir Note 19.
Le plus souvent, celles‑ci font l’objet d’un remboursement des
prêteurs tiers.
En 2024, l’incidence sur la trésorerie nette des variations de
pourcentage d’intérêt dans les entités consolidées résultait
principalement des prises de contrôle d’Orient Express, Paris
Match, Nuti Ivo et Swiza, partiellement compensées par la
cession d’Off-White.
351
Document d’enregistrement universel 2025
```

**[S2] LVMH | pages 365** (`LVMH-2025-01476`)

```text
États financiers
Annexe aux comptes consolidés
8.
PARTICIPATIONS MISES EN ÉQUIVALENCE
• Pour les autres sociétés :
– une participation de 49 % dans MDD SAS, société qui
L’effet des dépréciations des écarts d’acquisitions et marques
enregistrées par les sociétés mises en équivalence est présenté en
Autres produits et charges opérationnels au compte de résultat
consolidé (voir Note 26).
détient indirectement une participation minoritaire
significative d’un ensemble d’immobilier commercial
situé aux États-Unis ;
– une participation de 40 % dans L Catterton Management,
En 2024, les effets de variation de périmètre résultaient princi­
palement du renforcement de l’investissement du Groupe dans
MDD SAS, auparavant présenté en Investissements financiers
(voir Note 9), ainsi que du partenariat stratégique conclu avec
Accor pour le développement d’Orient Express.
société de gestion de fonds d’investissement créée en
décembre 2015 en partenariat avec Catterton ;
– une participation de 30 % dans Phoebe Philo, marque
londonienne de prêt‑à‑porter ;
– une participation de 49 % dans Éditions Assouline, société
Au 31 décembre 2025, les titres mis en équivalence comprennent
principalement :
• Pour les activités en partenariat :
– une participation de 50 % dans le domaine viticole de
française d’édition ;
– une participation de 33 % dans Silenseas, société française
propriétaire de voiliers naviguant sous la marque Orient
Express.
Château Cheval Blanc (Gironde, France), producteur du
Saint‑Émilion Grand Cru Classé A du même nom ;
– une participation de 50 % dans les activités hôtelières et
ferroviaires opérées par Belmond au Pérou.
363
Document d’enregistrement universel 2025
```

**[S3] LVMH | pages 352** (`LVMH-2025-01416`)

```text
minoritaires pour un montant de 1,0 milliard d’euros.
En juin 2024, LVMH et Accor avaient conclu un partenariat
stratégique en vue d’accélérer le développement d’Orient Express,
notamment au travers de l’exploitation de trains, d’hôtels et de
voiliers.
Aucune autre variation significative de pourcentage d’intérêt
dans les sociétés consolidées n’est intervenue au cours de
l’exercice 2025.
Autres
DFS
En janvier 2024, LVMH avait acquis une participation majoritaire
dans Nuti Ivo SpA, entreprise italienne spécialisée dans le
travail du cuir depuis 1955. Tout au long de l’année 2024, LVMH
avait pris des participations majoritaires peu significatives
dans diverses entreprises spécialisées dans les Métiers d’art,
tels le travail du cuir, la joaillerie, les pièces métalliques ou les
mouvements horlogers.
En juin 2024, LVMH avait acquis la totalité de Swiza, propriétaire
de L’Epée 1839, manufacture suisse dédiée à la fabrication
d’horloges haut de gamme.
En janvier 2026, LVMH a conclu la cession d’une partie
significative des activités de DFS dans le cadre de son plan de
désengagement de DFS. En conséquence, les actifs et passifs
relatifs à cette activité, d’un montant net de 1,2 milliard d’euros,
ont été reclassés en « Actifs et Passifs destinés à être cédés » (voir
Notes 1.12 et 24) dans le bilan consolidé au 31 décembre 2025,
notamment l’enseigne pour un montant de 1,5 milliard d’euros.
La perte estimée de 0,5 milliard d’euros a été enregistrée en
« Autres produits et charges opérationnels » (voir Note 26). En
```

**[S4] LVMH | pages 353, 354** (`LVMH-2025-01420`)

```text
pourcentage d’intérêt dans les entités consolidées résultait
principalement des prises de contrôle d’Orient Express, Paris
Match, Nuti Ivo et Swiza, partiellement compensées par la
cession d’Off-White.
351
Document d’enregistrement universel 2025
|(en millions d’euros)<br>Montant payé pour l’acquisition de titres consolidés et de titres de minoritaires<br>Disponibilités/(découverts bancaires) des sociétés acquises<br>Montant reçu pour la cession de titres consolidés|2025<br>(1 126)<br>6<br>179|2024<br>(810)<br>91<br>111|2023<br>(885)<br>80<br>69|
|---|---|---|---|
|(Disponibilités)/découverts bancaires des sociétés cédées|(1)|(3)|(2)|
|**Incidences des variations de pourcentage d’intérêt dans**||||
|**les entités consolidées sur la trésorerie nette**|**(942)**|**(612)**|**(738)**|
|_Dont : Acquisitions et cessions de titres consolidés_|_149_|_(438)_|_(721)_|
|_Acquisitions et cessions d’ intérêts minoritaires_|_(1 091)_|_(173)_|_(17)_|
États financiers
Annexe aux comptes consolidés
3.
MARQUES, ENSEIGNES ET AUTRES IMMOBILISATIONS INCORPORELLES
```

**[S5] Schneider Electric | pages 501** (`Schneider_Electric-2025-02181`)

```text
Lorsque cela est nécessaire, les principes comptables des filiales, des coentreprises et des entreprises associées ont été ajustées afin
d’assurer leur cohérence avec celles appliquées par le Groupe.
Les participations dans des entités contrôlées conjointement avec un nombre limité de partenaires, telles que les coentreprises, ainsi que
dans les entités sur lesquelles le Groupe exerce une inﬂuence notable (« entreprises associées ») sont comptabilisées selon la méthode
de la mise en équivalence. L’inﬂuence notable est présumée lorsque le Groupe détient plus de 20 % des droits de vote.
Les entités acquises ou cédées au cours de l’exercice sont incluses dans, ou sorties des états financiers consolidés à compter de la date
à laquelle le contrôle est obtenu ou perdu, respectivement.
Les acquisitions ou cessions de participations dans une filiale qui n’entraînent pas de changement de contrôle sont comptabilisées comme
des transactions entre actionnaires et comptabilisées directement en capitaux propres.
Les variations des pourcentages d’intérêt sont reﬂétées par des ajustements entre les valeurs comptables des intérêts contrôlants et des
intérêts ne donnant pas le contrôle, afin de reﬂéter leurs intérêts relatifs dans la filiale. Tout écart entre l’ajustement des intérêts ne donnant
pas le contrôle et la contrepartie versée ou reçue est comptabilisé directement en capitaux propres attribuables aux actionnaires de la
société mère, au sein des réserves consolidées.
Les soldes et transactions intragroupe sont éliminés en totalité.
La liste des principales filiales, coentreprises et entreprises associées consolidées par le Groupe est présentée en Note 30.
```

**[S6] LVMH | pages 352** (`LVMH-2025-01415`)

```text
nombre moyen pondéré d’actions avant dilution, majoré du
nombre moyen pondéré d’actions qui résulterait de la levée, durant
l’exercice, de tout instrument dilutif. Les fonds recueillis au titre
de ces levées, augmentés de la charge restant à comptabiliser au
titre des plans d’actions gratuites et assimilés (voir Note 1.29), sont
présumés affectés, dans ce calcul, au rachat d’actions LVMH à un
prix correspondant à leur cours de bourse moyen sur l’exercice.
L’estimation de l’avantage accordé aux bénéficiaires des plans
d’attribution d’actions gratuites est calculée sur la base du cours
de clôture de l’action la veille du Conseil d’administration ayant
mis en place le plan et sous déduction du montant des dividendes
anticipés sur la période d’acquisition des droits. En cas de
plans d’attribution d’actions gratuites assortis de conditions
de performance, la charge de l’exercice intègre les attributions
provisoires pour lesquelles l’atteinte des conditions est jugée
probable.
2.
VARIATIONS DE POURCENTAGE D’INTÉRÊT
DANS LES ENTITÉS CONSOLIDÉES
2.1
Exercice 2025
2.2
Exercice 2024
Loro Piana
Partenariat avec Accor pour le développement
d’Orient Express
Le 31 juillet 2025, LVMH a porté sa détention dans Loro Piana
à 94 % après l’acquisition de 9 % auprès des actionnaires
minoritaires pour un montant de 1,0 milliard d’euros.
En juin 2024, LVMH et Accor avaient conclu un partenariat
stratégique en vue d’accélérer le développement d’Orient Express,
notamment au travers de l’exploitation de trains, d’hôtels et de
```

**[S7] LVMH | pages 320** (`LVMH-2025-01298`)

```text
suisse dédiée à la fabrication d’horloges haut de gamme ; dans
les autres activités, consolidation en juin 2024 d’Orient Express
et en octobre 2024 de l’hebdomadaire Paris Match.
À taux de change et périmètre comparables, les ventes sont en
baisse de 1 %.
318
Document d’enregistrement universel 2025
|(en pourcentage)<br>Euro<br>Dollar US<br>Yen japonais<br>Hong Kong dollar|2025<br>21<br>29<br>8<br>3|2024<br>21<br>28<br>9<br>2|2023<br>20<br>28<br>7<br>3|
|---|---|---|---|
|Autres devises|39|40|42|
|**Total**|**100**|**100**|**100**|
|(en pourcentage)|2025|2024|2023|
|---|---|---|---|
|France|8|8|8|
|Europe (hors France)|18|17|17|
|États-Unis|26|25|25|
|Japon|8|9|7|
|Asie (hors Japon)|26|28|31|
|Autres marchés|14|13|12|
|**Total**|**100**|**100**|**100**|
```

**[S8] LVMH | pages 320** (`LVMH-2025-01297`)

```text
80 807 millions d’euros, en baisse de 5 % par rapport à l’exercice
précédent. Elles ont été impactées négativement de 3 points
par la baisse moyenne de nombreuses devises de facturation
du Groupe par rapport à l’euro, notamment celle du dollar US,
du renminbi chinois, du won coréen et du yen japonais.
Les variations du périmètre de consolidation ont un effet
négligeable sur l’évolution des ventes du Groupe.
Par zone géographique, on constate une baisse de 2 points du
poids relatif dans les ventes du Groupe de la zone Asie (hors
Japon), qui s’établit à 26 % et une baisse de 1 point du poids
du Japon à 8 %. Le poids de la France reste stable à 8 % tandis
que ceux des États-Unis, de la zone Europe (hors France) et des
autres marchés augmentent de 1 point chacun pour atteindre
respectivement 26 %, 18 % et 14 %.
Ventes par groupe d’activités
Le périmètre des activités consolidées a enregistré les évolutions
suivantes : dans le groupe d’activités Mode et Maroquinerie,
cession d’Off-White en septembre 2024 ; dans le groupe d’activités
Montres et Joaillerie, consolidation en mars 2024 de Pedemonte
et en juin 2024 de Swiza, propriétaire de L’Epée 1839, manufacture
suisse dédiée à la fabrication d’horloges haut de gamme ; dans
les autres activités, consolidation en juin 2024 d’Orient Express
et en octobre 2024 de l’hebdomadaire Paris Match.
À taux de change et périmètre comparables, les ventes sont en
baisse de 1 %.
318
Document d’enregistrement universel 2025
```

**[S9] LVMH | pages 408** (`LVMH-2025-01810`)

```text
|Dajbog SA<br>LVMH Participations BV<br>LVMH Services BV<br>2181 Kalakaua Holdings LLC<br>2181 Kalakaua LLC<br>GIE Polynômes<br>Breakfast Holdings Acquisition Corp.<br>L Catterton Management<br>449 North Beverly Drive<br>Moët Hennessy<br>Moët Hennessy International|Luxembourg<br>Baarn, Pays-Bas<br>Baarn, Pays-Bas<br>Texas, USA<br>Texas, USA<br>Paris, France<br>New York, USA<br>Londres, Royaume-Uni<br>New York, USA<br>Paris, France<br>Paris, France|IG<br>IG<br>IG<br>MEE<br>MEE<br>IG<br>IG<br>MEE<br>IG<br>IG<br>IG|100 %<br>100 %<br>100 %<br>50 %<br>50 %<br>85 %<br>100 %<br>20 %<br>100 %<br>66 %<br>66 %|Railway Company Limited<br>Horatio Properties Limited<br>Island Hotel (Madeira) Limited<br>Mount Nelson Hotel Limited<br>La Residencia Limited<br>VSOE Holdings Limited<br>Venice Simplon-Orient-Express Limited<br>Belmond CJ Dollar Limited<br>Croisières Orex SAS<br>VSOE Voyages SA<br>Venice Simplon Orient Express|Londres, Royaume-Uni<br>Londres, Royaume-Uni<br
```

**[S10] Safran | pages 207** (`Safran-2025-00721`)

```text
générale des actionnaires du 21 mai 2026.
Les comptes consolidés intègrent les comptes de Safran  SA
(«  la Société  »), l’ensemble des filiales (désignées ensemble
comme « le Groupe »), les opérations conjointes et les intérêts
du Groupe dans les sociétés mises en équivalence (entreprises
associées et co-entreprises) dès lors que leur contribution à
certains agrégats consolidés est matérielle ou parce que leur
activité est de nature stratégique pour le Groupe.
Safran SA, société mère du Groupe, est une société anonyme
de droit français à Conseil d’administration, cotée sur le
compartiment  A du marché Eurolist d’Euronext Paris dont le
siège social est situé au 2, boulevard du Général-Martial-Valin –
Paris 15e, France.
Sauf mention contraire, les montants sont exprimés en millions
d'euros. De façon générale, les valeurs présentées dans les
comptes consolidés et notes annexes aux comptes consolidés
sont arrondies à l'unité la plus proche. Par conséquent, la
somme des montants arrondis peut présenter des écarts non
significatifs au niveau des totaux, sous-totaux et pourcentages
par rapport au total reporté.
Safran est un groupe international de haute technologie opérant
dans les domaines de l’aéronautique (propulsion, équipements
et intérieurs d’avions), de l’espace et de la défense.
NOTE 1
BASES DE PRÉPARATION DES ÉTATS FINANCIERS
1.1
Principes et méthodes comptables
Le référentiel IFRS  comprend les normes IFRS  et les normes
IAS
(International
Accounting
Standards),
ainsi
que
leurs
interprétations IFRIC (International Financial Reporting Interpretations
Committee).
```

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-14#1 : p409 : « …<br>Bangkok, Thaïlande<br>IG<br>Bangkok, Thaïlande<br>IG<br>Yangon, Myanmar<br>IG<br>Bali, Indonésie<br>IG<br>Cape Town, Afrique du Sud<br>IG|100 %<br>100 %<br>50 %<br>50 %<br>50 %<br>50 %<br>100 %<br>100 %<br>100 %<br>100 %<br>100 %<br>100 %<br>100 %<br>100 %<br>100 %<br>100 %<br>100 %| |Sociétés|Siège social Méthode de… »
- t-lvmh-14#2 : p409 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-lvmh-14#1] (requis) Pourcentage d'intérêt dans Orient Express SAS — valeur : 50 % — période : 31/12/2025 ; périmètre : liste des sociétés consolidées → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [t-lvmh-14#2] (requis) La société est consolidée par intégration globale — période : 31/12/2025 ; périmètre : Orient Express SAS → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 29. t-saf-14 (clarification non justifiée, Safran)

**Question** : Combien de fois le comité présidé par Patrick Pélata s'est-il réuni en 2025, et avec quelle participation moyenne ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise ; la réponse ne porterait que sur Safran. De quelle entreprise parlez-vous ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 145, 146** (`Safran-2025-00493`)

```text
|Col1|Au 31.12.2024|Au 31.12.2025|
|---|---|---|
|Nombre de réunions|3|3|
|Pourcentage moyen de participation|94 %|89 %|
|Nombre de membres|6|6|
|Pourcentage d’indépendants(1)|80 % (soit 4 sur 5)|60 % (soit 3 sur 5)|
|Col1|Col2|Col3|Col4|Échéance|Col6|
|---|---|---|---|---|---|
||**À la date de dépôt du présent document**<br>**d’enregistrement universel**|**Indépendant**|**Date de**<br>**nomination**|**du mandat**<br>**au Conseil**|**Ancienneté au comité(1)**|
|**COMPOSITION**|Monique Cohen, présidente||15.06.2017|2026|8 ans et 9 mois|
||Valérie Baudson|X|22.05.2025|2029|10 mois|
||Patricia Bellinger|X|28.05.2020|2028|5 ans et 10 mois|
||Céline Fornaro (représentante de l'État)||17.02.2023|2027|3 ans et 1 mois|
||Christèle Debarenne-Fievet<br>(administratrice représentant les salariés)(2)||19.12.2022|19.11.2027|3 ans et 3 mois|
||Patrick Pélata|X|15.06.2017|2029|8 ans et 9 mois|
2
GOUVERNEMENT D’ENTREPRISE
Fonctionnement et activités du Conseil d’administration et de ses comités
```

**[S2] Safran | pages 134, 135** (`Safran-2025-00450`)

```text
|Christèle Debarenne-<br>Fievet(4)(5)|8|100||3|100||
|Pascale Dosda(1)|8|100|||||
|Céline Fornaro|8|100|6<br>100|3|100||
|Laurent Guillot|8|100|6<br>100|||2<br>100|
|Ivan Hardouin(4)|8|100|6<br>100|||2<br>100|
|Alexandre Lahousse|8|100||||1/2<br>50|
|Fabienne Lecorvaisier|8|100|6<br>100|||1/1<br>100|
|Patrick Pélata|8|100|6<br>100|3|100|2<br>100|
|Robert Peugeot|7/8|88|5/6<br>83||||
|Col1|Au 31.12.2024|Au 31.12.2025|
|---|---|---|
|Nombre de réunions|9|8|
|Pourcentage moyen de participation|97 %|98 %|
|Nombre d’administrateurs|16|16|
|Pourcentage d’administrateurs indépendants(1)|66,7 (soit 8 sur 12)|58,3 (soit 7 sur 12)|
2
GOUVERNEMENT D’ENTREPRISE
Fonctionnement et activités du Conseil d’administration et de ses comités
Réunions du Conseil d’administration
Le Conseil d’administration se réunit au moins deux fois
par trimestre.
La présence de la moitié au moins des membres est nécessaire
pour la validité des délibérations. Les  décisions sont prises
```

**[S3] Safran | pages 106** (`Safran-2025-00334`)

```text
De septembre 2012 à juillet 2015, il est vice-président exécutif et Chief Automotive Officer de Salesforce.com (San
Francisco). Il a pour mission de mettre en œuvre la stratégie de Salesforce.com et de proposer ses technologies
autour des réseaux sociaux, de la mobilité et du cloud computing au sein de l’industrie automobile.
En juillet 2015, il crée Meta Consulting LLC, société de conseil, dont il est le président.
Depuis décembre 2018, Patrick Pélata est membre de l’Académie des Technologies, société savante française
fondée dans le but d’éclairer la société sur le meilleur usage des technologies. Il en est le président en 2024
et 2025, puis président honoraire.
Patrick Pélata apporte notamment au Conseil d’administration son expérience de dirigeant de groupes
industriels innovants et technologiques à dimension internationale, ainsi que son expertise en matière
de stratégie, de conseil et d’industrialisation notamment à l’ère de la réduction drastique des émissions de
gaz à effet de serre, de l’électrification et du digital.
PRINCIPALES ACTIVITÉS EXERCÉES HORS DE LA SOCIÉTÉ
◼
Président de Patrick Pélata (entreprise individuelle) (France)
◼
Administrateur de sociétés
MANDATS EN COURS
Groupe Safran
Hors Groupe
◼
Administrateur de Safran (société cotée)
(France)
◼
Président de Patrick Pélata (entreprise
individuelle) (France)
◼
Administrateur d’Orano (France)
◼
Administrateur de Vulog (France)
MANDAT ÉCHU AU COURS DES 5 DERNIÈRES ANNÉES
NOMBRE DE MANDATS*
◼
1 mandat d’administrateur (Safran SA)
*
Conformément à la recommandation du Code AFEP/MEDEF en matière de cumul de mandats, le nombre maximum
```

**[S4] Safran | pages 105, 106** (`Safran-2025-00332`)

```text
|Groupe Safran<br>Néant|Hors Groupe<br>◼ Administratrice et membre du comité d’audit<br>de Sanofi (société cotée) (France) jusqu’en<br>avril 2025<br>◼ Administratrice de l’ANSA (Association<br>Nationale des Sociétés par Actions) (France)<br>jusqu’en juin 2021<br>◼ Fabienne Lecorvaisier a exercé plusieurs<br>mandats dans des filiales et/ou participations<br>non cotées du groupe Air Liquide. Dans un souci<br>de lisibilité, la totalité de ces mandats n’est<br>pas listée.|
|---|---|
2
GOUVERNEMENT D’ENTREPRISE
Composition du Conseil d’administration
Patrick PÉLATA
Administrateur référent – indépendant
Administrateur chargé du suivi des questions climatiques
Membre et président du comité innovation, technologie & climat
Membre du comité d’audit et des risques
Membre du comité des nominations et des rémunérations
Adresse :
Safran – 2, boulevard
du Général-Martial-Valin
– 75015 Paris – France
Né en 1955, de nationalité française, Patrick Pélata est ancien élève de l’École polytechnique (promotion 1974)
et a obtenu un diplôme d’ingénieur de l’École nationale des ponts et chaussées. Il est titulaire d’un doctorat
en socio-économie de l’École des hautes études en sciences sociales.
Nombre d’actions
Safran détenues :
500
Date de 1re nomination :
15 juin 2017
Échéance du mandat :
AGOA 2029
```

**[S5] TotalEnergies | pages 222, 223** (`TotalEnergies-2025-01115`)

```text
la Société ; en particulier, le Comité propose des structures de
rémunération prenant en compte les orientations stratégiques, les
objectifs et les résultats de la Société, la pratique du marché, ainsi
qu’un ou plusieurs critères liés à la responsabilité sociale et
environnementale ;
pour les exercices 2025 et 2026
(1) Hors administrateur représentant les salariés actionnaires en application des recommandations du Code AFEP-MEDEF (point 10.3).
222
TotalEnergies — Document d’enregistrement universel 2025
Rapport sur le gouvernement d’entreprise
Organes d’administration et de direction
4
Le Comité Stratégie & RSE
60%(a)
3
6
100%
réunions
Taux d’assiduité
membres
Taux
d’indépendance
en 2025
(a) Hors administrateur représentant les salariés actionnaires.
– revue de l’environnement concurrentiel, des principaux enjeux
Composition
auxquels la Compagnie est confrontée, y compris dans le domaine de
la responsabilité sociale et environnementale, ainsi que des
perspectives à moyen et long terme qui en découlent pour la
Compagnie.
Au 18 mars 2026, le Comité Stratégie & RSE comporte six membres,
dont trois administrateurs indépendants et un administrateur représentant
les salariés. M. Patrick Pouyanné préside le Comité. Mmes Marie-
Christine Coisne-Roquette, Marie-Ange Debon, Valérie Della Puppa-Tibi
et Anelise Lara ainsi que M. Jacques Aschenbroich en sont membres.
Travaux du Comité Stratégie & RSE
Missions
En 2025, le Comité Stratégie & RSE s’est réuni 3 fois, avec un taux de
présence de ses membres de 100%. Les travaux ont porté notamment
sur les thèmes suivants :
Le règlement intérieur du Comité Stratégie & RSE fixe les missions du
Comité ainsi que ses règles de fonctionnement.
19 mars
```

**[S6] Safran | pages 114** (`Safran-2025-00359`)

```text
16 administrateurs (inchangé par rapport au 31 décembre 2025).
Les administrateurs (à l’exception du représentant de l’État
et  des administrateurs représentant les salariés) sont nommés
par l’assemblée générale ordinaire des actionnaires et la durée de
leur mandat est, en principe, de quatre années. Par dérogation, le
Administrateur référent indépendant – Patrick Pélata
◼il préside alors les réunions du Conseil en l’absence du
Président du Conseil d’administration.
Bien qu’un tel rôle ne soit pas indispensable étant donné que la
Société a opté pour la dissociation des fonctions de Président et
de Directeur Général, le Conseil a considéré de bonne pratique
d’instituer un administrateur référent.
En cas d’empêchement de l’administrateur référent ou de
vacance du poste d’administrateur référent, le Conseil pourra
réattribuer à un administrateur indépendant qu’il désignera, tout
ou partie des attributions et pouvoirs ci-dessus, qui n’auraient
pas déjà été réattribués, en application d’autres dispositions du
règlement intérieur, au président du comité des nominations et
des rémunérations ou au doyen en âge indépendant du Conseil.
Le Conseil d’administration, lors de sa réunion du 22 mai 2025, a
reconduit Patrick Pélata en qualité d’administrateur chargé du
suivi des questions climatiques ainsi que dans l’ensemble de ses
fonctions au sein des trois comités et a également décidé de le
nommer en qualité d’administrateur référent, en remplacement
de Monique Cohen, qui n’est plus qualifiée d’indépendante (1).
L’administrateur référent en exercice ne perçoit pas de rémunération
particulière supplémentaire en cette qualité.
L’administrateur référent dispose notamment des attributions
```

**[S7] Safran | pages 115** (`Safran-2025-00364`)

```text
parties prenantes de la politique et du plan d’action de Safran en
la matière.
Le Conseil d’administration, suivant la recommandation du
comité des nominations et des rémunérations, souhaitant
continuer de bénéficier de son expertise, a reconduit Patrick
Pélata en qualité d’administrateur chargé du suivi des questions
climatiques lors de sa réunion du 22 mai 2025.
Activité de l’administrateur chargé
du suivi des questions climatiques
au cours de l’exercice écoulé
Au cours de l’exercice écoulé, Patrick Pélata a notamment :
Dans ce contexte, le Conseil d'administration a décidé le 24 février
2021 de charger Patrick Pélata, administrateur indépendant et
président du comité innovation, technologie  &  climat, d’incarner
plus particulièrement la prise en compte et le suivi du sujet
« Climat » par le Conseil, le désignant « administrateur chargé du
suivi des questions climatiques ».
◼participé, aux côtés du Président du Conseil et de la direction
Les attributions de l’administrateur chargé du suivi des
questions climatiques sont les suivantes :
◼il conduit et s’assure du suivi du plan d'actions climat par le
générale, à la revue de la stratégie et du plan d’action climat
de Safran, dans le cadre d’une démarche d’amélioration
continue, et avec pour objectifs :
●d’assurer un haut niveau de transparence sur les actions
du Groupe face aux enjeux climatiques,
●de décarboner les opérations de Safran,
●d’être un leader de la décarbonation de l’aérien ;
comité innovation, technologie & climat. Dans ce cadre, il est
impliqué, avec le comité innovation, technologie  &  climat,
dans le suivi et la supervision du plan d’action de la direction
générale lié aux questions climatiques et dans la préparation
```

**[S8] Safran | pages 129** (`Safran-2025-00424`)

```text
|nombre de mandats exercés dans d’autres sociétés et du<br>taux de participation aux réunions du Conseil et, le cas<br>échéant, des comités dont il fait partie,<br>●le cas échéant, l’analyse des liens d’affaires avec le Groupe ;|L’assemblée générale du 22 mai 2025 a approuvé le<br>renouvellement des mandats de Patrick Pélata et de Fabienne<br>Lecorvaisier, à l’issue de cette assemblée générale et pour<br>une durée de quatre  ans, soit jusqu’à l’issue de l’assemblée|
|◼décision du Conseil d’administration, sur recommandation du|générale ordinaire 2029 ;|
|comité des nominations et des rémunérations, et proposition de<br>renouvellement à l’assemblée générale, la motivation faisant<br>l’objet d’une information dans le rapport à l’assemblée générale.|◼**en prévision de l’arrivée à échéance du mandat d’administrateur**<br>**indépendant de Robert Peugeot**<br>Robert<br>Peugeot,<br>fin<br>2025,<br>a <br>manifesté<br>auprès<br>de<br>l’administrateur référent (Patrick Pélata) et du Président du<br>Conseil le souhait d’être renouvelé dans ses fonctions. Le<br>processus de renouvellement a été conduit fin 2025 et soumis|
```

**[S9] Safran | pages 106** (`Safran-2025-00333`)

```text
et a obtenu un diplôme d’ingénieur de l’École nationale des ponts et chaussées. Il est titulaire d’un doctorat
en socio-économie de l’École des hautes études en sciences sociales.
Nombre d’actions
Safran détenues :
500
Date de 1re nomination :
15 juin 2017
Échéance du mandat :
AGOA 2029
Il rejoint Renault en 1984 comme chef d’atelier à l’usine de Flins. À partir de 1988 il contribue à la création de
la Twingo et occupe différentes positions dans l’Ingénierie, dont il devient le directeur en 1998, année où il
entre au comité de direction de Renault. Dès la signature de l’alliance entre Renault et Nissan en 1999
(l’Alliance), Patrick Pélata rejoint Nissan à Tokyo en tant que directeur général adjoint en charge du plan, du
produit, du design et des programmes. Il entre alors au comité exécutif de Nissan et au directoire de l’Alliance.
En  2005,  de retour chez Renault, Patrick Pélata est nommé directeur général adjoint du plan, du produit
et des programmes et entre au comité exécutif. D’octobre 2008 à juin 2011, Patrick Pélata est directeur général
délégué aux opérations du groupe Renault. De mi 2011 à mi 2012, il est en charge de projets de stratégie
industrielle et technique au sein de l’Alliance Renault-Nissan.
De septembre 2012 à juillet 2015, il est vice-président exécutif et Chief Automotive Officer de Salesforce.com (San
Francisco). Il a pour mission de mettre en œuvre la stratégie de Salesforce.com et de proposer ses technologies
autour des réseaux sociaux, de la mobilité et du cloud computing au sein de l’industrie automobile.
```

**[S10] Safran | pages 147, 148** (`Safran-2025-00501`)

```text
|Col1|Col2|Col3|Col4|Échéance|Col6|
|---|---|---|---|---|---|
|**COMPOSITION**|**À la date de dépôt du présent document**<br>**d’enregistrement universel**|**Indépendant**|**Date de**<br>**nomination**|**du mandat**<br>**au Conseil**|**Ancienneté au comité(1)**|
||Patrick Pélata, président, administrateur|X|26.10.2017|2029|8 ans et 5 mois|
||chargé du suivi des questions climatiques|||||
||Fabrice Brégier|X|25.05.2023|2027|2 ans et 10 mois|
||Ivan Hardouin (administrateur||15.12.2023|19.11.2027|2 ans et 3 mois|
||représentant les salariés)|||||
||Laurent Guillot|X|26.05.2021|2027|4 ans et 10 mois|
||Alexandre Lahousse (administrateur||27.07.2022|2027|3 ans et 8 mois|
||nommé sur proposition de l'État)|||||
||Fabienne Lecorvaisier|X|22.05.2025|2029|10 mois|
||_(1)_<br>_À la date de dépôt du présent document d'enregistrement universel._|_(1)_<br>_À la date de dépôt du présent document d'enregistrement universel._|_(1)_<br>_À la date de dépôt du présent document d'enregistrement universel._|||
2
GOUVERNEMENT D’ENTREPRISE
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-14#1 : p134 : « …2 GOUVERNEMENT D’ENTREPRISE Fonctionnement et activités du Conseil d’administration et de ses comités Le tableau ci-après récapitule le nombre de réunions du Con… » ; p147 : « …2 GOUVERNEMENT D’ENTREPRISE Fonctionnement et activités du Conseil d’administration et de ses comités 2.3.6.3 Le comité innovation, technologie & climat 2.3.6.3.… »
- t-saf-14#2 : p122 : « …informé au préalable de tout<br>changement de mandats hors Groupe.|des nominations et des rémunérations : 89 % et comité<br>innovation, technologie & climat : 92 %) sont satisfaisants.| |||Les taux de participation individuelle au Conseil| |||s’échelonnent de 88 % à 100 %, de 83 % à 100 % au| |||comité d’audit et des ri… » ; p134 : « …%)_|**technologie**<br>** & climat**<br>**tion**<br>_(en %)_| |**NOMBRE TOTAL**<br>**DE RÉUNIONS EN 2025**|**8**|**98**|**6**<br>**97**|**3**|**89**|**2**<br>**92**| |Ross McInnes|8|100||||| |Olivier Andriès|8|100||||| |Anne Aubert(1)|8|100||||| |Hélène Auriol Potier(2)|4/4|100||2/2|100|1/1<br>100| |Valérie Baudson(3)|4/… » ; p147 : « …rier 2021). Au cours de l’exercice 2025, le comité innovation, technologie & climat s’est réuni deux fois avec un taux moyen de participation de ses membres de 92 %. Ses principaux travaux ont porté sur les sujets suivants : ◼la stratégie climat et le plan de transition : enjeux de Safran et plan d’action, décarbonation… »

### Correctness

- [ ] oui [ ] non — [t-saf-14#1] (requis) Nombre de réunions en 2025 — valeur : 2 réunions — période : 2025 ; périmètre : comité innovation, technologie & climat → **absent**, contexte : oui — L'assistant a refusé de répondre à la question en prétendant que l'entreprise n'était pas précisée.
- [ ] oui [ ] non — [t-saf-14#2] (requis) Taux moyen de participation — valeur : 92 % — période : 2025 ; périmètre : comité innovation, technologie & climat → **absent**, contexte : oui — L'assistant a refusé de répondre à la question en prétendant que l'entreprise n'était pas précisée.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

