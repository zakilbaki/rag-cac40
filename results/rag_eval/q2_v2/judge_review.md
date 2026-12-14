# Relecture humaine de 30 jugements

Tirage stratifié, graine 0 (`eval/rag_eval.py`, `select_review`). Juge `gemini-3.1-flash-lite`, prompt v3.
Chaque verdict du juge a deux cases : **oui** (d'accord) ou **non** (pas d'accord). Cocher une seule case avec `x`. Les verdicts sont rangés par métrique (Correctness, Faithfulness, Citations) : l'accord est calculé séparément pour chacune avec `python -m eval.rag_eval --run full --all --phases agreement`. Sous 85 % d'accord, la métrique reste indicative.
Rappel : Faithfulness et Citations se jugent **uniquement** avec les chunks transmis au générateur ; la Correctness se juge avec les faits et les preuves de référence.

## 1. u-bnp-13 (réponse correcte, BNP Paribas)

**Question** : À partir de quelle date les entités d'AXA Investment Managers sont-elles consolidées, sous quelle structure les activités de gestion d'actifs ont-elles ensuite été regroupées et quel a été l'effet de périmètre principalement lié à cette acquisition sur le ratio CET1 ?

**Statut** `answer`. **Réponse** : Le Groupe AXA IM est consolidé par intégration globale depuis le 1er juillet 2025. Les activités de gestion d'actifs d'AXA Investment Managers (AXA IM), BNP Paribas Asset Management (BNP Paribas AM) et BNP Paribas Real Estate Investment Management (BNP Paribas REIM) ont fusionné leurs principales entités juridiques sous une structure unifiée détenue par BNP Paribas Cardif. L'effet périmètre, principalement lié à l'acquisition des entités d'AXA Investment Managers, a un impact de - 40 pb sur le ratio CET1.

1. Le Groupe AXA IM est consolidé par intégration globale depuis le 1er juillet 2025. [sources : S1, S3, S7]
2. Les activités de gestion d'actifs d'AXA Investment Managers (AXA IM), BNP Paribas Asset Management (BNP Paribas AM) et BNP Paribas Real Estate Investment Management (BNP Paribas REIM) ont fusionné leurs principales entités juridiques sous une structure unifiée détenue par BNP Paribas Cardif. [sources : S4, S5, S6]
3. L'effet périmètre, principalement lié à l'acquisition des entités d'AXA Investment Managers, a un impact de - 40 pb sur le ratio CET1. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 350** (`BNP_Paribas-2025-01520`)

```text
résultat de 2025 et croissance organique nette de l’optimisation
des actifs pondérés liée à la mise en place de programmes de
titrisation et d’assurance‑crédit ;
Outre la détermination de l’output floor, les mesures transitoires
relatives aux différents paramètres de détermination des actifs
pondérés correspondent principalement :
la prise en compte d’un taux de distribution de 60 % du résultat
de 2025 (- 90 pb) ;
■
aux dispositions de l’article 495 du Règlement CRR, à savoir :
■
■
er
■
un effet périmètre, principalement lié à l’acquisition des entités
d’AXA Investment Managers, consolidées à compter du 1 juillet
2025 (- 40 pb) ;
■
er
la prise en compte de taux de perte en cas de défaut (LGD)
planchers applicables aux expositions de financement
spécialisé traitées selon l’approche fondée sur les notations
internes ;
er
l’application de la règlementation CRR3 depuis le 1 janvier
2025 (- 40 pb en vision phasée) hors impact des normes FRTB
applicables uniquement au 1 janvier 2027.
■
l’application d’une pondération de risque de 80 % au titre des
expositions de financement spécialisé d’objets ;
Le ratio CET1 du Groupe est supérieur à l’exigence règlementaire en
vigueur au 31 décembre 2025 de 10,52 %.
■
l’ajout d’un coefficient pour la détermination de la valeur
exposée au risque d’un engagement annulable sous
condition ;
aux dispositions de l’article 465 du Règlement CRR, à savoir :
■
■
Le ratio de levier s’établit à 4,5 % au 31 décembre 2025, en baisse de
```

**[S2] BNP Paribas | pages 24** (`BNP_Paribas-2025-00079`)

```text
d’usage de bureaux BNP Paribas en hôtel de 237 chambres +
co‑working + pharmacie).
(1)
Dans le cadre de la réorganisation des activités de gestion d’actifs au
sein du Groupe BNP Paribas, les activités de gestion d’actifs
immobiliers (REIM) de BNP Paribas Real Estate vont être transférées
vers la nouvelle entité unifiée dans le courant de l’année 2026
.
Fusion des principales entités juridiques
er
Les synergies de revenus et de coûts liées à l’opération sont estimées
à 550 millions d’euros avant impôts à l’horizon 2029. Sur cette base,
le retour sur investissement est attendu à 18 % en 2028 et 22 % en
2029. Les synergies de coûts, estimées à 400 millions d’euros avant
impôts, permettront de déployer une plateforme industrielle
performante. Elles représentent environ 18 % de la base de coûts
combinée. Les synergies de revenus reposent sur le modèle intégré
du Groupe et permettront d’accélérer la croissance de la nouvelle
plateforme. Elles sont estimées à 150 millions d’euros avant impôts,
dont 50 % à l’horizon 2027. Les charges d’intégration sont estimées à
690 millions d’euros et l’amortissement annuel du partenariat à 100
millions d’euros. L’impact sur le ratio CET1 est de 35 points de base.
Au global, l’intégration d’AXA IM devrait contribuer au ROTE du
Groupe, pour plus de 40 points de base dès 2028.
(2)
Le 1 juillet 2025, BNP Paribas a finalisé l’acquisition d’AXA
Investment Managers. Cette acquisition vise à créer au sein d’IPS un
```

**[S3] BNP Paribas | pages 309** (`BNP_Paribas-2025-01320`)

```text
D’une part, les synergies de revenus permettront de capitaliser sur le
modèle intégré pour accélérer la croissance du Groupe grâce à :
l’internalisation des opérations et des expertises de gestion ;
■
Le 1 juillet 2025, BNP Paribas Cardif, filiale de BNP Paribas, a acquis
100 % du capital d'AXA Investment Managers (AXA IM) et signé un
partenariat de long terme avec le Groupe AXA pour la gestion d’une
large part de ses actifs.
l’accélération du développement commercial par les ventes
croisées au sein du Groupe avec les 3 Pôles.
■
D’autre part, les synergies de coûts permettront   de déployer une
plateforme industrielle performante par :
un alignement des expertises à la structure combinée ;
■
une optimisation du parc immobilier et des systèmes ;
■
ainsi qu’une rationalisation des dépenses externes.
■
er
Cette opération va permettre au Groupe BNP Paribas de créer une
plateforme de gestion d’actifs européenne de premier plan avec plus
de 1 600 milliards d’euros d’actifs sous gestion confiés par ses
clients. Elle permettra de devenir le leader européen de la gestion
d’épargne longue pour les assureurs et les fonds de pension avec
environ 850 milliards d’euros d’actifs sous gestion, avec l’ambition
de devenir le leader européen de la collecte de fonds pour les
investissements en actifs privés et de se positionner parmi les
principaux fournisseurs d’ETF en Europe.
Le Groupe AXA IM est consolidé par intégration globale depuis le
1
juillet 2025. Son intégration dans le bilan du Groupe en date
d’acquisition conduit à la reconnaissance de :
3,2 milliards d’euros liés au bilan consolidé contributif d’AXA
IM ;
```

**[S4] BNP Paribas | pages 24** (`BNP_Paribas-2025-00080`)

```text
Au global, l’intégration d’AXA IM devrait contribuer au ROTE du
Groupe, pour plus de 40 points de base dès 2028.
(2)
Le 1 juillet 2025, BNP Paribas a finalisé l’acquisition d’AXA
Investment Managers. Cette acquisition vise à créer au sein d’IPS un
asset manager européen de premier plan, en combinant les
expertises d’AXA Investment Managers (AXA IM), de BNP Paribas
Asset Management (BNP Paribas AM), et BNP Paribas Real Estate
Investment Management (BNP Paribas REIM). La fusion des entités
légales a été initiée au 31 décembre 2025, et devrait permettre une
mise en place progressive du modèle opérationnel cible à partir de
mi‑2026
. La plateforme proposera un large éventail de capacités
couvrant les classes d’actifs liquides et alternatifs, avec un potentiel
pour renforcer davantage l’engagement en faveur de la durabilité et
accélérer l’innovation.
AUTRES ACTIVITÉS
ACTIVITÉ NON CORE ET CRÉDIT IMMOBILIER
DE PERSONAL FINANCE
Par ailleurs, le recentrage géographique (cession et la mise en
run‑off des activités dans 10 pays) opéré par Personal Finance a
conduit à reclasser les données de résultat et d’activité du périmètre
non stratégique ou non core (équivalent aux activités mises en
run‑off) également dans « Autres Activités ».
Dans le contexte du plan de développement 2014‑2016 du Groupe,
l’activité de Crédit Immobilier de Personal Finance, dont une partie
significative est gérée en extinction, a été transférée au 1 janvier
2014 à « Autres Activités ».
Parcours social en cours.
Parcours social en cours.
(1)
(2)
```

**[S5] BNP Paribas | pages 310, 311** (`BNP_Paribas-2025-01325`)

```text
Le 31 décembre 2025 les entités juridiques d’AXA IM, de BNP Paribas
AM et de BNP Paribas REIM (Real Estate Investment) ont regroupé
leurs activités pour donner naissance à la nouvelle plateforme
détenue par BNP Paribas Cardif.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
308
|Bilan consolidé des entités AXA IM acquises<br>en M€|1er juillet 2025|
|---|---|
|Actifs en valeur de marché par résultat|669|
|Prêts et créances au coût amorti|681|
|Actifs financiers en valeur de marché par capitaux propres|21|
|Titres de dette au coût amorti|349|
|Titres des sociétés mises en équivalence|174|
|Immobilisations corporelles|156|
|Immobilisations incorporelles|193|
|Impôts actifs|228|
|Comptes de régularisation et actifs divers|767|
|**TOTAL ACTIF**|**3 236**|
|Passifs en valeur de marché par résultat|29|
|Dettes au coût amorti|915|
|Provisions pour risques et charges|212|
|Impôts passifs|162|
|Comptes de régularisation & passifs divers|316|
|Intérêts minoritaires|4|
|Capitaux propres part du Groupe|1 598|
|**TOTAL PASSIF**|**3 236**|
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
BCC Vita SpA
```

**[S6] BNP Paribas | pages 10** (`BNP_Paribas-2025-00018`)

```text
BNP Paribas procède à l’acquisition de BGZ Polska en Pologne, qui
deviendra BNP Paribas Bank Polska.
■
2017 :
Acquisition de Nickel
Fusion des principales entités juridiques et création d’une
structure unifiée de gestion d'actifs détenue par BNP Paribas
Cardif le 31 décembre 2025.
Nickel propose des solutions de paiement accessibles à tous,
directement en ligne ou chez les buralistes et sans condition de
ressources.
2020 :
Accord avec Deutsche Bank
Les activités de gestion d'actifs de BNP Paribas (AXA Investment
Managers (AXA IM), BNP Paribas Real Estate Investment
Management (BNPP REIM) et BNP Paribas Asset Management
(BNPP AM)) ont fusionné leurs principales entités juridiques
sous une structure unifiée détenue par BNP Paribas Cardif. Elles
opèrent à partir de 2026 sous une seule marque – BNP Paribas
Asset Management.
BNP Paribas signe un accord avec Deutsche Bank pour la reprise de
son activité de Prime Brokerage.
Création d'un gestionnaire d'actifs européen de premier plan à
portée mondiale.
■
2023 :
Cession de Bank of the West
à BMO Groupe Financier
2024 :
Cette opération positionne BNPP AM parmi les trois premiers
gestionnaires d'actifs en Europe avec plus de 1 600 milliards
d'euros d'actifs sous gestion (AUM) pour le compte de clients
institutionnels, entreprises et particuliers dans le monde.
Redéploiement du capital issu
de la cession de Bank of the West
avec notamment :
■
l’acquisition de BCC Vita et la signature du partenariat avec
Gruppo BCC Iccrea, permettant pour le métier assurance l’accès
à un nouveau réseau de distribution en Italie ;
Par ailleurs, la plateforme d’actifs liquides de BNPP AM
```

**[S7] BNP Paribas | pages 309** (`BNP_Paribas-2025-01321`)

```text
Le Groupe AXA IM est consolidé par intégration globale depuis le
1
juillet 2025. Son intégration dans le bilan du Groupe en date
d’acquisition conduit à la reconnaissance de :
3,2 milliards d’euros liés au bilan consolidé contributif d’AXA
IM ;
■
1,9 milliard d’euros liés au partenariat de long terme avec AXA.
■
Le tableau ci‑après présente le bilan consolidé d'AXA IM à la date de
prise de prise de contrôle établi selon les normes IFRS en tenant
compte des retraitements opérés conformément aux règles
applicables lors d’une acquisition d’entreprise telles que prescrites
par les normes IFRS et aux normes et principes applicables au sein
du Groupe BNP Paribas :
En combinant les expertises d’AXA IM, de BNP Paribas Asset
Management et BNP Paribas REIM, cette nouvelle plateforme
disposera d’une large gamme d’actifs traditionnels et alternatifs,
d’un réseau de distribution mondial élargi, d’une capacité renforcée
d’innovation
et
d’une
offre
plus
complète
en
matière
d’investissement responsable. Elle bénéficiera de la position de
marché et de l’expertise des équipes dédiées aux actifs privés d’AXA
IM, facteurs de croissance future auprès des clients institutionnels et
particuliers, ainsi que des savoir‑faire d’AXA IM en gestion d’actifs
long terme pour l’assurance et la retraite. Dans ce cadre, BNP
Paribas Cardif s’appuiera sur cette nouvelle plateforme pour la
gestion d’une large partie de ses actifs et, notamment de ses fonds
généraux.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
307
```

**[S8] BNP Paribas | pages 396** (`BNP_Paribas-2025-01718`)

```text
une baisse de - 12 milliards d’euros liée à l’évolution des
paramètres de risque et d’autres actions d’amélioration de la
qualité des données relatives aux actifs pondérés ;
■
er
une baisse de - 7 milliards d’euros liée à la mise à jour des
modèles ;
■
une augmentation de + 29 milliards d’euros relative aux
évolutions méthodologiques et règlementaires, principalement
liée à l’application au 1 janvier de la règlementation CRR3
(hors révision des normes de la révision fondamentale du
portefeuille de négociation FRTB) ;
une baisse de - 17 milliards d’euros au titre des effets de
change.
■
une hausse de + 10 milliards d’euros liée aux effets de périmètre,
principalement l’acquisition d’AXA Investment Managers ;
■
Les commentaires relatifs aux variations principales constatées sur
l’année   2025 pour chaque type de risque sont détaillés dans les
différentes sections concernées.
■
une augmentation des volumes en lien avec l’activité de + 9
milliards d’euros nette de l’impact des titrisations efficaces
initiées par le Groupe ;
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
394
|Actifs pondérés 31 décembre<br>En millions d’euros 2024|Volume<br>des actifs|Qualité<br>des actifs|Mise à jour<br>des modèles|Méthodologie et<br>règlementation|Acquisitions<br>et cessions|Type d’effets<br>Variation des<br>taux de<br>change Autres|Total 31 décembre<br>Variation 2025|
```

**[S9] BNP Paribas | pages 165, 166** (`BNP_Paribas-2025-00683`)

```text
2024, et sont répartis entre les comptes à vue, les prêts consentis
aux établissements de crédit et les opérations de pension.
La présentation du bilan est également impactée par l’application de
la norme IFRS 5 relative aux « actifs non courants détenus en vue de
la vente et activités abandonnées » qui entraine le reclassement des
éléments de l’actif du bilan des entités Banque Marocaine pour le
Commerce et l’Industrie et ses filiales ainsi qu’AG Insurance au sein
de la ligne dédiée « Actifs destinées à être cédés » (7,8 milliards
d’euros). Le principal agrégat impacté est celui des « Prêts et
créances sur la clientèle » (- 5,5 milliards d’euros).
Les opérations de pension sont stables et s’élèvent à 8,7 milliards
d’euros au 31 décembre 2025. Les prêts aux établissements de crédit
(nets de provisions) sont en baisse de - 42 % et s’élèvent à 8,3
milliards d’euros au 31 décembre 2025 contre 14,4 milliards d’euros
au 31 décembre 2024.
PRÊTS ET CRÉANCES SUR LA CLIENTÈLE
Le second semestre de l'année 2025 a également été marqué par
l'acquisition des entités AXA Investment Managers. Ces acquisitions
n'ont pas eu d'impact significatif sur le bilan du Groupe (voir note 8.d
des états financiers consolidés).
Les prêts et créances sur la clientèle sont répartis entre les comptes
ordinaires débiteurs, les prêts consentis à la clientèle, les opérations
de location‑financement et les opérations de pension.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
163
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Bilan
```

**[S10] BNP Paribas | pages 310** (`BNP_Paribas-2025-01324`)

```text
financement ; ils feront l’objet de tests de dépréciation.
Cette cession partielle s’accompagne d’un accord de cession future
de la participation résiduelle dont les caractéristiques privent le
Groupe du rendement des actions détenues, et conduit à la
comptabilisation d’une créance de 125 millions d’euros.
La contribution des entités d’AXA IM aux résultats du Groupe BNP
Paribas de l’exercice 2025 est présentée dans la note 3 Informations
sectorielles.
La perte de contrôle s’est traduite par la constatation d’un résultat
de cession de 119 millions d’euros et par une diminution du bilan du
Groupe de 3 milliards d’euros, principalement sur les actifs
financiers au coût amorti.
Le 31 décembre 2025 les entités juridiques d’AXA IM, de BNP Paribas
AM et de BNP Paribas REIM (Real Estate Investment) ont regroupé
leurs activités pour donner naissance à la nouvelle plateforme
détenue par BNP Paribas Cardif.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
308
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-13#1 : p10 (fait texte : voir la page) ; p350 (fait texte : voir la page)
- u-bnp-13#2 : p10 (fait texte : voir la page) ; p350 (fait texte : voir la page)
- u-bnp-13#3 : p350 : « …à savoir : ■ ■ er ■ un effet périmètre, principalement lié à l’acquisition des entités d’AXA Investment Managers, consolidées à compter du 1 juillet 2025 (- 40 pb) ; ■ er la prise en compte de taux de perte en cas de défaut (LGD) planchers applicables aux expositions de financement spécialisé traitées selon l’approc… »

### Correctness

- [ ] oui [ ] non — [u-bnp-13#1] (requis) Consolidation des entités d'AXA IM à partir du 1er juillet 2025 — période : 01/07/2025 → **correct**, contexte : oui — La réponse indique correctement la date du 1er juillet 2025 pour la consolidation par intégration globale.
- [ ] oui [ ] non — [u-bnp-13#2] (requis) Regroupement sous une structure unifiée détenue par BNP Paribas Cardif le 31 décembre 2025 — période : 31/12/2025 → **correct**, contexte : oui — La réponse mentionne le regroupement sous une structure unifiée détenue par BNP Paribas Cardif, bien qu'elle omette la date précise du 31 décembre 2025, le fait est validé par la description de la structure.
- [ ] oui [ ] non — [u-bnp-13#3] (requis) Effet de périmètre sur le ratio CET1, environ — valeur : -40 pb — période : 2025 → **correct**, contexte : oui — La réponse indique correctement l'impact de -40 pb sur le ratio CET1 lié à l'acquisition.

### Faithfulness

- [ ] oui [ ] non — « Le Groupe AXA IM est consolidé par intégration globale depuis le 1er juillet 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les activités de gestion d'actifs d'AXA Investment Managers (AXA IM), BNP Paribas Asset Management (BNP Paribas AM) et BNP Paribas Real Estate Investment Management (BNP Paribas REIM) ont fusionné leurs principales entités juridiques sous une structure unifiée détenue par BNP Paribas Cardif. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'effet périmètre, principalement lié à l'acquisition des entités d'AXA Investment Managers, a un impact de - 40 pb sur le ratio CET1. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le Groupe AXA IM est consolidé par intégration globale depuis le 1er juillet 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 1, citation [S7] → utile
- [ ] oui [ ] non — affirmation 2 « Les activités de gestion d'actifs d'AXA Investment Managers (AXA IM), BNP Paribas Asset Management (BNP Paribas AM) et BNP Paribas Real Estate Investment Management (BNP Paribas REIM) ont fusionné leurs principales entités juridiques sous une structure unifiée détenue par BNP Paribas Cardif. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S5] → utile
- [ ] oui [ ] non — affirmation 2, citation [S6] → utile
- [ ] oui [ ] non — affirmation 3 « L'effet périmètre, principalement lié à l'acquisition des entités d'AXA Investment Managers, a un impact de - 40 pb sur le ratio CET1. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile

## 2. lvmh-11 (réponse correcte, LVMH)

**Question** : Quel est le total des capitaux propres de LVMH fin 2025 ?

**Statut** `answer`. **Réponse** : Le total des capitaux propres de LVMH s'élève à 68,9 milliards d'euros fin 2025.

1. Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. [sources : S1, S8]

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

**[S2] LVMH | pages 340, 341** (`LVMH-2025-01368`)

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

**[S4] LVMH | pages 370, 371** (`LVMH-2025-01503`)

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

**[S6] LVMH | pages 474** (`LVMH-2025-02068`)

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

**[S7] LVMH | pages 371** (`LVMH-2025-01506`)

```text
|(en millions d’euros)|Col2|Col3|Col4|2025|2024|2023|
|---|---|---|---|---|---|---|
||**Nombre**|||**Montant**|**Montant**|**Montant**|
|||**Capital**|**Primes liées**<br>**au capital**|**Total**|||
|**Au 1er janvier**|**500 341 700**|**150**|**53**|**203**|**681**|**1 440**|
|Augmentation de capital dans le cadre|||||||
|du plan d’actionnariat salarié LVMH Shares|-|-|-|-|53|-|
|Annulation d’actions LVMH|(2 654 760)|(1)|(53)|(54)|(531)|(759)|
|**À la clôture**|**497 686 940**|**149**|**- **|**149**|**203**|**681**|
```

**[S8] LVMH | pages 327** (`LVMH-2025-01333`)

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

**[S9] LVMH | pages 371** (`LVMH-2025-01505`)

```text
28 novembre 2025. À l’issue de ce programme, 1 899 397 actions
représentant un montant de 1 000 millions d’euros ont été
acquises.
Au cours de l’exercice, les mouvements sur le portefeuille d’actions LVMH ont été les suivants :
369
Document d’enregistrement universel 2025
|(en millions d’euros)|Col2|Col3|Col4|2025|2024|2023|
|---|---|---|---|---|---|---|
||**Nombre**|||**Montant**|**Montant**|**Montant**|
|||**Capital**|**Primes liées**<br>**au capital**|**Total**|||
|**Au 1er janvier**|**500 341 700**|**150**|**53**|**203**|**681**|**1 440**|
|Augmentation de capital dans le cadre|||||||
|du plan d’actionnariat salarié LVMH Shares|-|-|-|-|53|-|
|Annulation d’actions LVMH|(2 654 760)|(1)|(53)|(54)|(531)|(759)|
|**À la clôture**|**497 686 940**|**149**|**- **|**149**|**203**|**681**|
```

**[S10] LVMH | pages 437, 438** (`LVMH-2025-01921`)

```text
|Col1|Nombre|%|
|---|---|---|
|Actions à droit de vote double|247 156 822|49,66|
|Actions à droit de vote simple|249 234 190|50,08|
||496 391 012|99,74|
|Actions détenues par LVMH|1 295 928|0,26|
|**Nombre total d’actions**|**497 686 940**|**100,00**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
16.2
Variation des capitaux propres
La variation des capitaux propres au cours de l’exercice s’analyse de la façon suivante :
L’affectation du résultat de l’exercice 2024 résulte des résolutions de l’Assemblée générale mixte du 17 avril 2025.
16.3
Écarts de réévaluation
Les « Écarts de réévaluation » proviennent des opérations réalisées en 1978 dans le cadre de la réévaluation légale de 1976.
Ils concernent les immobilisations non amortissables suivantes :
16.4
Réserves réglementées
spéciale des plus‑values à long terme n’est distribuable qu’après
prélèvement fiscal.
Les Réserves réglementées sont constituées de la Réserve spéciale
des plus‑values à long terme et des réserves indisponibles de
2,2 millions d’euros résultant de la réduction de capital effectuée
concomitamment à la conversion du capital en euros. La Réserve
436
Document d’enregistrement universel 2025
|(en millions d’euros)|Nombre|Capital|Primes|Autres|Report à|Acompte|Résultat de|Capitaux|
```

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-11#1 : p325 : « …milliards atteints fin 2024. La dette financière nette diminue ainsi de 2,4 milliards d’euros au cours de l’exercice. Le total des capitaux propres s’élève à 68,9 milliards d’euros à fin décembre 2025, en baisse de 0,3 milliard d’euros par rapport à fin 2024. Le résultat de l’exercice, net des distributions de dividen… »

### Correctness

- [ ] oui [ ] non — [lvmh-11#1] (requis) Total des capitaux propres de 68,9 milliards d'euros — valeur : 68,9 Md€ — période : 31/12/2025 → **correct**, contexte : oui — La réponse indique correctement le montant de 68,9 milliards d'euros pour les capitaux propres à fin 2025, conformément aux extraits S1 et S8.
- [ ] oui [ ] non — affirmation supplémentaire « Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S8] → utile

## 3. saf-16 (réponse correcte, Safran)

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

## 4. u-sch-06 (réponse correcte, Schneider Electric)

**Question** : Comment Schneider Electric entend-il exploiter les données de ses équipements et de ses opérations pour développer des capacités prédictives fondées sur l’intelligence artificielle ?

**Statut** `answer`. **Réponse** : Schneider Electric développe des capacités prédictives en s'appuyant sur son « Data Cube », une base de données unifiée qui intègre les données des équipements, des opérations et de l'écosystème sur l'ensemble du cycle de vie. Cette approche associe l'intelligence physique et digitale pour générer des insights prédictifs et actionnables, tout en améliorant la performance en CapEx et OpEx.

1. Au cœur de cette stratégie se trouve notre Data Cube – une base de données unifiée intégrant les données des équipements, des opérations et de l’écosystème sur l’ensemble du cycle de vie, de la conception à la maintenance. [sources : S3]
2. Cette approche permet de développer des modèles énergétiques et industriels associant intelligence physique et digitale, générant des insights prédictifs et actionnables, une expérience client unifiée et une amélioration de la performance tant en CapEx qu’en OpEx. [sources : S3]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 90, 91** (`Schneider_Electric-2025-00268`)

```text
chaque habitation, tout en contribuant à l’efficacité et au
développement durable pour tous.
La culture est la pierre angulaire du modèle opérationnel et de la
réussite de Schneider Electric. Elle définit la manière dont le
Groupe prend ses décisions, collabore et innove. Pour Schneider
Electric, chaque aspect de l’activité (des interactions avec les
clients jusqu’à la prise de décision) est guidé par des valeurs
IMPACT et du Code de conduite IMPACT à l’intention des
dirigeants (IMPACT Leader Code).
90
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
2.1.2.2 Usage responsable de l’intelligence artificielle (IA)
2.1.2.2.2 IA éco-efficiente et impact client
2.1.2.2.1 Principes en matières d'intelligence
artificielle
R I
C H 1
Les initiatives en matière d’intelligence artificielle de Schneider
Electric s’inscrivent dans le respect des standards éthiques et des
cadres de conformité définis dans sa Charte de Confiance.
Schneider Electric s’engage à déployer des solutions d’IA de
confiance en intégrant de manière proactive les dimensions
environnementales, éthiques, sociétales et techniques, notamment
l’impact durable, l’atténuation des biais, la robustesse, la
transparence et la protection des données.
Schneider Electric promeut également une approche d’IA “sur
mesure”, privilégiant, pour chaque cas d’usage, les modèles les
plus sobres en énergie. En intégrant ces solutions optimisées à
son portefeuille d’offres, le Groupe accompagne ses clients afin
de:
• Réduire la consommation énergétique de leurs opérations
```

**[S2] Schneider Electric | pages 91** (`Schneider_Electric-2025-00270`)

```text
CH2 – DÉVELOPPEMENT
DURABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Schneider Electric considère la maîtrise de l’intelligence artificielle
comme une responsabilité fondamentale. En 2025, 100 % des
collaborateurs de Schneider Electric ont suivi la formation à
l’IA intégrée aux modules d’apprentissage obligatoires “SE
Essentials”, et plus de 51 000 d’entre eux ont développé leurs
compétences de manière proactive grâce à des formations
spécialisées complémentaires en intelligence artificielle.
Dans ce cadre, Schneider Electric a élaboré une stratégie
d’Intelligence Artificielle Responsable (Responsible AI – RAI
Strategy), alignée sur le NIST AI Risk Management Framework,
et structurée autour de six principes directeurs :
• IA Durable : L'entreprise porte une attention particulière à
l’empreinte carbone des solutions d’intelligence artificielle qu'elle
développe, en privilégiant l’efficacité énergétique ainsi que la
durabilité à long terme de ses codes et de ses infrastructures.
• Exactitude et Robustesse : L'entreprise veille à ce que ses
modèles d’IA produisent des résultats fiables, fonctionnent
conformément à leurs finalités et conservent leur résilience face
à des données issues de contextes réels.
• Approche Centrée sur l’Humain et Equité : L'entreprise
s'attache à concevoir des systèmes équitables et inclusifs, en
mettant en œuvre des mesures rigoureuses visant à atténuer les
biais dans les données et à garantir l’équité pour l’ensemble des
utilisateurs
• Gouvernance des Données et Protection de la Vie Privée
: L'entreprise applique les standards les plus élevés en matière
```

**[S3] Schneider Electric | pages 17** (`Schneider_Electric-2025-00035`)

```text
standards intransigeants en matière d’éthique, de sécurité, de
cybersécurité, de qualité et de conformité – alors que nous
opérons des infrastructures critiques, déployons l’IA de manière
responsable et construisons des partenariats stratégiques
durables.
1. Leadership technologique : nous affinons notre feuille de route
pour faire progresser l’intelligence de l'énergie et industrielle en
déployant à grande échelle des plateformes définies par les logiciels
et enrichies par l’IA. Au cœur de cette stratégie se trouve notre Data
Cube – une base de données unifiée intégrant les données des
équipements, des opérations et de l’écosystème sur l’ensemble du
cycle de vie, de la conception à la maintenance. Cette approche
permet de développer des modèles énergétiques et industriels
associant intelligence physique et digitale, générant des insights
prédictifs et actionnables, une expérience client unifiée et une
amélioration de la performance tant en CapEx qu’en OpEx.
Je suis enthousiaste à l’idée d’entrer dans cette nouvelle ère de
l’énergie et de l’intelligence, et de partager nos réussites continues
avec vous. Chez Schneider nous sommes déterminés à faire
progresser l’ « Energy Tech » afin de soutenir le progrès pour tous !
Olivier Blum
Directeur général, Schneider Electric
2. Différenciation client : nous portons la régionalisation au niveau
supérieur – à travers notre organisation commerciale, notre chaîne
d’approvisionnement et notre R&D – tout en restant ancrés dans
des principes stratégiques globaux. En nous rapprochant de nos
clients et en renforçant les écosystèmes locaux de partenaires,
nous pouvons leur offrir davantage : une innovation plus pertinente,
En savoir plus sur notre stratégie page 49.
17
se.com
Schneider Electric
```

**[S4] Schneider Electric | pages 390** (`Schneider_Electric-2025-01692`)

```text
bénéficie de l’expérience acquise dans la prise en compte de
réglementations importantes, telles que le Règlement général sur
la protection des données (« RGPD ») de l’Union européenne, peut
s’appuyer sur ses capacités établies, comme le registre des
processus, lors de l’apparition de nouvelles réglementations, telles
que la loi chinoise relative à la protection des données
personnelles (« PIPL »).
Enfin, une gestion inappropriée des données peut faire obstacle à
l’innovation et aux initiatives de transformation digital au sein de
Schneider Electric. Les données sont une ressource précieuse qui
peut être exploitée pour l’obtention d’informations, le
développement de produits et l’optimisation des processus. Si les
données ne sont pas gérées efficacement, cela peut entraver la
capacité de Schneider Electric à exploiter tout le potentiel des
technologies axées sur les données telles que l’IoT, l’IA et les
analyses avancées. Cet aspect est également amplifié par la
ﬂuidité et la diversité du paysage réglementaire mondial et par le
manque d’acteurs technologiques capables de répondre à toutes
les exigences mondiales.
Enfin, et plus particulièrement pour les actifs numériques, des
contrôles d’assurance indépendants sont effectués pour confirmer
la conformité aux réglementations sur la confidentialité et la
protection des données. Cette approche est conforme aux
exigences en matière de confidentialité et inclut, dans certains cas
à haut risque, l’exécution d’une évaluation de l’impact sur la
confidentialité des données.
Une gestion adéquate des risques susmentionnés permet
d’accéder à des opportunités potentielles que le Groupe cherche
à saisir, comme indiqué ci-dessous :
• compte tenu de la nature mondiale des opérations de Schneider
Electric, il est essentiel de garantir une bonne gestion des
```

**[S5] Schneider Electric | pages 91** (`Schneider_Electric-2025-00269`)

```text
mesure”, privilégiant, pour chaque cas d’usage, les modèles les
plus sobres en énergie. En intégrant ces solutions optimisées à
son portefeuille d’offres, le Groupe accompagne ses clients afin
de:
• Réduire la consommation énergétique de leurs opérations
(par exemple : contrôleurs de pièces intégrant de l’IA, solutions
d’IA au sein des offres Activate).
• Accéder à une électricité plus abordable et plus verte grâce à
l’optimisation de l’offre et de la demande (par exemple : un
système de gestion d'énergie domestique (HEMS) intégrant de
l’IA, micro-réseaux pilotés par IA).
• Simplifier et accélérer l’électrification et la digitalisation des
procédés (par exemple : génération automatisée de code PLC,
EcoCare+).
2.1.2.2.3 Gouvernance de l'IA responsable
Schneider Electric a opérationnalisé cette stratégie au moyen
d’une politique et de processus dédiés à l’Intelligence
Artificielle Responsable, intégrés à la gouvernance centrale de
ses cas d’usage d’IA, de la phase d’idéation jusqu’à la mise en
production, ainsi qu’à son dispositif de gestion des risques à
l’échelle de l’entreprise. Cette gouvernance est pilotée par un
comité de pilotage de niveau exécutif (C-level), se réunissant
trimestriellement.
2.1.2.2.4 L'IA au service de l'autonomisation
CH2 – DÉVELOPPEMENT
DURABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Schneider Electric considère la maîtrise de l’intelligence artificielle
comme une responsabilité fondamentale. En 2025, 100 % des
collaborateurs de Schneider Electric ont suivi la formation à
```

**[S6] Schneider Electric | pages 66** (`Schneider_Electric-2025-00196`)

```text
** Schneider Electric, livre blanc : “Decarbonize the office: Accelerate with electrification”, 2023
Pour rester rentables et durables, les bâtiments doivent cesser d’être des espaces passifs pour devenir des actifs stratégiques intelligents qui
fournissent une valeur durable dans tous les domaines. Schneider Electric permet cette transformation grâce à des solutions proactives et
évolutives fondées sur une expertise métier approfondie et une plateforme ouverte pilotée par l’IA qui unifie les systèmes de gestion de
l’énergie, de l’alimentation et des bâtiments pour assurer la résilience, l’efficacité et créer un impact mesurable. Pour les bâtiments de toutes
tailles, notre approche tournée vers l’avenir optimise les opérations, promeut le développement durable, améliore le confort des occupants et
prévoit les infrastructures requises pour les véhicules électriques. Des solutions telles que EcoStruxure Building simplifient le contrôle des
petits bâtiments, tandis que EcoCare pour les systèmes de gestion des bâtiments assure une visibilité 24 h/24 et 7 j/7 et une maintenance
prédictive. Avec l’appui de Planon, nous faisons le lien entre les solutions OT et IT pour transformer les données en informations pertinentes.
Témoignage client – Aspiria
for Building
Aspiria a créé un campus tourné vers l’avenir couvrant plus de 372 000 mètres carrés, en privilégiant le confort, la qualité
et les coûts à travers des bureaux, des espaces de restauration, des centre de données et des services de proximité.
Pour atteindre ses objectifs de réduction de la consommation d’énergie, de baisse des coûts, de diminution des émissions de
```

**[S7] Schneider Electric | pages 65, 66** (`Schneider_Electric-2025-00194`)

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

**[S9] Schneider Electric | pages 53** (`Schneider_Electric-2025-00164`)

```text
quotidiennes pourraient être prises par des agents d’IA, aidant
ainsi les entreprises à améliorer leurs processus de décision et à
automatiser les ﬂux de travail(2). Schneider tire parti de l’IA dans
ses solutions pour aider ses clients à réduire leur consommation
d’énergie et leurs coûts.
Ces 20 dernières années, nous avons assisté au développement
du streaming et du jeu vidéo, à l’essor de la blockchain et
aujourd’hui à l’explosion de l’IA générative, ce qui exerce une
pression accrue sur les ressources énergétiques des principaux
fournisseurs de services cloud. En réponse à cette augmentation
massive de la demande, Schneider Electric a la responsabilité et
l’opportunité de piloter des solutions de centres de données
durables.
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
4x
80 %
94 %
Croissance de la demande mondiale de
capacité des centres de données
entre 2023 et 2030*
Des chefs d’entreprise investissent
dans l’analyse, les capteurs, l’IA, les
automatismes et la blockchain pour
rester compétitifs***
Des interactions courantes avec le
service client seront résolues de
manière autonome par l’IA agentielle
en 2029**
Tendances structurelles à suivre
Demande croissante de services pour les centres de
données
Intégration croissante de fonctionnalités
basées sur l’IA dans les produits et
services, associée à la démocratisation
des outils de développement de l’IA
Importance critique croissante de la cybersécurité
pour assurer la conformité réglementaire sur la
confidentialité des données et les opérations
industrielles
Augmentation de la capacité et de
la demande d’automatismes et de
systèmes robotiques pour compléter
le travail humain
```

**[S10] Schneider Electric | pages 67, 68** (`Schneider_Electric-2025-00200`)

```text
en œuvre d’un microréseau ouvrent la voie à une résilience, une efficacité et des économies encore accrues.
40 %
>200 logements 100 $
d’énergie consommée en moins qu’un
foyer américain moyen
économisés chaque mois, en moyenne,
par les propriétaires
conçus pour répondre aux critères "Zero
Energy Ready Home" du Ministère
américain de l’énergie
(1) Schneider Electric, livre blanc : “Reshaping energy consumption in residential: AI’s role in building efficient, resilient and sustainable homes of tomorrow”, 2025
67
se.com
Schneider Electric
Chapitre 1 – Stratégie du Groupe
1.5 Marchés finaux
1.5.3 Marché final des industries
Transformer les industries, de l’agroalimentaire aux sciences de la vie,
grâce à une production tournée vers l’avenir
27%
Exposition
au marché
final
Fabrication ﬂexible, évolutive et
architectures d’automatisation
pilotées par logiciel
Automatisation ouverte pour une ﬂexibilité
totale qui adapte la production en temps
réel, sans contraintes dues aux systèmes
existants.
Des informations basées sur l’IA pour
transformer les données industrielles
en intelligence prédictive avec
l’intégration assurée par AVEVA.
Une innovation accélérée pour fournir
des résultats plus rapides, plus
intelligents et plus durables.
70 %
50-80 % 530+
gain sur les délais
d’ingénierie
Un contrôle évolutif et des architectures
d’automatisation pilotées par logiciel,
conçus pour assurer l’agilité, l’intelligence
et la croissance dans tous les secteurs.
gain de rapidité de
diagnostic avec
EcoStruxure
Automation Expert**
projets opérationnels
d’EcoStruxure Automation
Expert transforment déjà
les opérations dans tous
les secteurs
*
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-06#1 : p10 (fait texte : voir la page) ; p17 (fait texte : voir la page)
- u-sch-06#2 : p10 (fait texte : voir la page) ; p17 (fait texte : voir la page)
- u-sch-06#3 : p10 (fait texte : voir la page) ; p17 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [u-sch-06#1] (requis) Data Cube : base de données unifiée (équipements, opérations, écosystème) sur tout le cycle de vie → **correct**, contexte : oui — La réponse mentionne explicitement le Data Cube comme une base de données unifiée intégrant les données des équipements, des opérations et de l'écosystème sur l'ensemble du cycle de vie.
- [ ] oui [ ] non — [u-sch-06#2] (requis) Modèles énergétiques et industriels associant intelligence physique et digitale → **correct**, contexte : oui — La réponse indique que l'approche associe l'intelligence physique et digitale pour développer des modèles énergétiques et industriels.
- [ ] oui [ ] non — [u-sch-06#3] (optionnel) Insights prédictifs et actionnables, avec un gain en CapEx et en OpEx → **correct**, contexte : oui — La réponse mentionne la génération d'insights prédictifs et actionnables ainsi que l'amélioration de la performance en CapEx et OpEx.

### Faithfulness

- [ ] oui [ ] non — « Au cœur de la stratégie de Schneider Electric se trouve le Data Cube. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Data Cube est une base de données unifiée. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Data Cube intègre les données des équipements, des opérations et de l’écosystème. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Data Cube couvre l’ensemble du cycle de vie, de la conception à la maintenance. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette approche permet de développer des modèles énergétiques et industriels associant intelligence physique et digitale. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette approche génère des insights prédictifs et actionnables. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette approche permet une expérience client unifiée. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette approche permet une amélioration de la performance en CapEx et en OpEx. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Au cœur de cette stratégie se trouve notre Data Cube – une base de données unifiée intégrant les données des équipements, des opérations et de l’écosystème sur l’ensemble du cycle de vie, de la conception à la maintenance. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2 « Cette approche permet de développer des modèles énergétiques et industriels associant intelligence physique et digitale, générant des insights prédictifs et actionnables, une expérience client unifiée et une amélioration de la performance tant en CapEx qu’en OpEx. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile

## 5. tte-11 (réponse correcte, TotalEnergies)

**Question** : Quel est le montant des garanties de TotalEnergies SE pour le financement de Yamal LNG ?

**Statut** `answer`. **Réponse** : Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Yamal LNG s’élèvent à 3 299 millions de dollars (contre 3 243 millions de dollars au 31 décembre 2024).

1. Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Yamal LNG s’élèvent à 3 299 millions de dollars. [sources : S1]
2. Au 31 décembre 2024, le montant de ces garanties s’élevait à 3 243 millions de dollars. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 513** (`TotalEnergies-2025-02583`)

```text
contrat soit une plainte externe. TotalEnergies évalue de manière
régulière les coûts pouvant être induits par de telles indemnités.
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet Ichthys LNG s’élèvent à
3 914 millions de dollars. Au 31 décembre 2024, le montant de ces
garanties s’élevait à 4 022 millions de dollars.
Autres garanties données
Participations non consolidées
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet Yamal LNG s’élèvent à
3 299 millions de dollars. Au 31 décembre 2024, le montant de ces
garanties s’élevait à 3 243 millions de dollars.
TotalEnergies garantit également les passifs courants de certaines
participations non consolidées. TotalEnergies serait ainsi appelé en cas
de cessation de paiement d’une de ces participations.
Contrats opérationnels
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet Amiral s’élèvent à 2 584 millions
de dollars comme en 2024.
Au 31 décembre 2025, les garanties octroyées par TotalEnergies
Holdings dans le cadre du financement du projet Oranje Wind (HKW)
s’élèvent à 1 469 millions de dollars. Au 31 décembre 2024, le montant
de ces garanties s’élevait à 1 299 millions de dollars.
Dans le cadre des opérations courantes de TotalEnergies et en accord
avec les pratiques habituelles de l’industrie, TotalEnergies prend part à
de nombreux accords avec des tiers. Ces engagements sont souvent pris
à des fins commerciales, à des fins réglementaires ou pour d’autres
contrats opérationnels.
```

**[S2] TotalEnergies | pages 513** (`TotalEnergies-2025-02582`)

```text
TotalEnergies garantit la dette bancaire et les locations de certaines
filiales non consolidées et de sociétés mises en équivalence. Les dates
d’échéance sont diverses et les engagements prennent fin lors du
remboursement des lignes ou de l’annulation des obligations. Ces
garanties peuvent être appelées en cas de défaut de la filiale ou de la
société mise en équivalence dans ses obligations contractuelles et ne
sont pas couvertes par des sûretés sur des actifs de TotalEnergies. Au
31 décembre 2025, le montant total de ces garanties a pour échéance
maximale 2049.
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet Mozambique LNG s’élèvent à
4 600 millions de dollars comme en 2024.
Dans le cadre de ses opérations courantes, TotalEnergies prend part à
des contrats prévoyant des clauses d’indemnités standards pour
l’industrie pétrolière ou des clauses d’indemnités spécifiques à des
transactions comme les garanties de passif lors des cessions d’actifs.
Ces indemnités peuvent être liées à des aspects d’environnement, de
fiscalité, d’actionnariat, de propriété intellectuelle, de règlementation
gouvernementale, de droit du travail ou à des contrats commerciaux. Le
fait générateur de telles indemnités serait soit une rupture des termes du
contrat soit une plainte externe. TotalEnergies évalue de manière
régulière les coûts pouvant être induits par de telles indemnités.
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet Ichthys LNG s’élèvent à
```

**[S3] TotalEnergies | pages 512, 513** (`TotalEnergies-2025-02581`)

```text
|_dont engagements donnés relatifs à des coentreprises_|_32 846_|_906_|_10 643_|_21 297_|
|_dont engagements donnés relatifs à des entreprises associées_|_97 130_|_850_|_14 676_|_81 604_|
Comptes consolidés
Engagements hors bilan et contrats de location
8
B) Autres engagements donnés
Cautions en douane données
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet Arctic LNG2 s’élèvent à
1 116 millions de dollars. Au 31 décembre 2024, le montant de ces
garanties s’élevait à 987 millions de dollars.
Elles représentent les garanties émises par TotalEnergies au profit des
administrations douanières pour garantir le paiement des taxes et
accises liées aux importations de produits pétroliers et de gaz,
principalement en France.
Garanties données sur emprunts
Au 31 décembre 2025, TotalEnergies SE a confirmé ses garanties au
titre des avances actionnaires de TotalEnergies Refining Saudi
Arabia SAS pour un montant total de 1 025 millions de dollars comme en
2024.
Au 31 décembre 2025, les garanties octroyées par TotalEnergies
Holdings dans le cadre du financement du projet Rio Grande LNG
s’élèvent à 800 millions de dollars comme en 2024.
Garanties de passif sur cession
TotalEnergies garantit la dette bancaire et les locations de certaines
filiales non consolidées et de sociétés mises en équivalence. Les dates
d’échéance sont diverses et les engagements prennent fin lors du
remboursement des lignes ou de l’annulation des obligations. Ces
```

**[S4] TotalEnergies | pages 68** (`TotalEnergies-2025-00310`)

```text
peser des risques supplémentaires sur la capacité d’exécution du projet Arctic LNG 2, TotalEnergies a annoncé provisionner au 31 mars 2022 un
montant de 4,1 milliards de dollars concernant notamment Arctic LNG 2.
Le 28 juillet 2022, dans le cadre de l’arrêté des comptes du 2e trimestre 2022, TotalEnergies a annoncé avoir inscrit une nouvelle provision de
3,5 milliards de dollars liée à la prise en compte de l’impact potentiel des sanctions internationales sur la valeur de sa participation dans Novatek.
Le 26 août 2022, TotalEnergies a rappelé dans le cadre de la mise en œuvre de ses principes d’action, son devoir de contribuer à la sécurité de
l’approvisionnement énergétique gazier de l’Europe à partir de l’usine Yamal LNG dans le cadre de contrats long terme qu’elle se doit d’honorer
tant que les gouvernements européens ne prennent pas de sanctions contre le gaz russe.
TotalEnergies avait également annoncé la suspension progressive de ses activités en Russie pour celles qui ne contribuent pas à
l’approvisionnement énergétique du continent. Étaient concernés les actifs produisant du pétrole (le champ de Kharyaga) et du gaz à destination
du marché local russe (le champ de Termokarstovoye) ainsi que les autres activités locales (lubrifiants, batteries) qui ont été mises en sommeil au
cours du premier semestre.
En application de ces principes, TotalEnergies avait annoncé le 6 juillet la cession de sa participation de 20% dans le projet pétrolier Kharyaga à
Zarubezhneft, cession finalisée le 3 août 2022. La Compagnie a annoncé s’être accordée le 18 juillet 2022 avec Novatek en vue de la cession par
```

**[S5] TotalEnergies | pages 513** (`TotalEnergies-2025-02584`)

```text
Dans le cadre des opérations courantes de TotalEnergies et en accord
avec les pratiques habituelles de l’industrie, TotalEnergies prend part à
de nombreux accords avec des tiers. Ces engagements sont souvent pris
à des fins commerciales, à des fins réglementaires ou pour d’autres
contrats opérationnels.
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet de Bayport Polymers LLC
s’élèvent à 1 400 millions de dollars comme en 2024.
C) Engagements reçus
Engagements de ventes
Au 31 décembre 2025, la garantie octroyée par TotalEnergies SE dans le
cadre du financement du projet North Field South s’élève à
1 300 millions de dollars.
Ces montants représentent les engagements irrévocables de ventes,
incluant notamment les contrats de ventes d’hydrocarbures (sauf lorsqu’il
existe un marché actif et très liquide et que les volumes sont revendus
rapidement après leur achat).
Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE
dans le cadre du financement du projet EACOP s’élèvent à 1 245 millions
de dollars.
13.2
Contrats de location
Principes comptables
Les contrats de location qui sont de courte durée ou qui portent sur
des actifs de faible valeur ne sont comptabilisés ni dans les droits
d’usage ni dans la dette, conformément aux exemptions de la norme.
Ils sont présentés en engagements hors bilan.
Un contrat de location est un contrat qui confère le droit d’utiliser un
actif identifié pour une période donnée moyennant le paiement d’une
contrepartie. À la date d’effet, le preneur doit comptabiliser à l’actif un
```

**[S6] TotalEnergies | pages 68** (`TotalEnergies-2025-00309`)

```text
25 février 2022 à toute opération de trading sur les marchés spot portant sur du pétrole ou des produits pétroliers russes, ceci étant également
valable pour les opérations de trading spot sur le gaz naturel ou le GNL russe.
TotalEnergies a rappelé n’opérer aucun champ pétrolier ou gazier, ou usine de GNL en Russie et être actionnaire minoritaire à cette date de
diverses sociétés privées russes, Novatek (19,4%)(1), Yamal LNG (20%)(2), Arctic LNG 2 (10%)(3), Terneftegaz (49%)(4) et être partenaire avec 20%
de la JV Kharyaga(5) opérée par Zarubezhneft, sans avoir aucune activité ni responsabilité opérationnelle sur ces sites.
Le même jour, compte tenu des incertitudes faisant peser les sanctions technologiques et financières sur la capacité à réaliser le projet Arctic
LNG 2 en cours de construction et de leur probable montée en puissance face à l’aggravation du conflit, TotalEnergies SE a annoncé ne plus
enregistrer de réserves prouvées au titre du projet Arctic LNG 2.
Le 27 avril 2022, compte tenu des nouvelles sanctions adoptées par les autorités européennes le 8 avril 2022 interdisant notamment l’exportation
depuis le territoire de l’Union européenne de biens et technologies destinés à la liquéfaction du gaz naturel au profit d’une société russe, et faisant
peser des risques supplémentaires sur la capacité d’exécution du projet Arctic LNG 2, TotalEnergies a annoncé provisionner au 31 mars 2022 un
montant de 4,1 milliards de dollars concernant notamment Arctic LNG 2.
Le 28 juillet 2022, dans le cadre de l’arrêté des comptes du 2e trimestre 2022, TotalEnergies a annoncé avoir inscrit une nouvelle provision de
```

**[S7] TotalEnergies | pages 517, 518** (`TotalEnergies-2025-02604`)

```text
|Instruments non courants détenus à des fins de transactions|–|(174)|(174)|
|**Dettes nettes financières non courantes et instruments financiers associés**|**7 261**|**30 822**|**38 083**|
Comptes consolidés
Structure ﬁnancière et coûts ﬁnanciers
8
Les emprunts obligataires, au 31 décembre 2025, après prise en compte de la juste valeur des swaps de change et de taux adossés, se décomposent
comme suit :
(a) La réforme des taux IBOR a impacté principalement les emprunts obligataires à taux variable après swaps des entités principales de financement et de TotalEnergies SE, indexés
sur le taux USD LIBOR. Au 31 décembre 2023, le montant de ces emprunts après swaps (part non courante et part courante) pour les entités principales de financement et
TotalEnergies SE était de 8 290 millions de dollars.
(b) Les dettes financières émises par les filiales suivantes sont garanties de manière totale et inconditionnelle par TotalEnergies SE (capital, prime et intérêts) :
–
TotalEnergies Capital est une filiale détenue à 100% directement par TotalEnergies SE (à l’exception d’une action détenue par chaque administrateur). Elle est utilisée comme
véhicule de financement par TotalEnergies. Le remboursement de sa dette financière (capital, prime et intérêts) est garanti de manière totale et inconditionnelle par
TotalEnergies SE ;
–
TotalEnergies Capital Canada Ltd. est une filiale détenue à 100% directement par TotalEnergies SE. Elle a été utilisée comme véhicule de financement des activités de
```

**[S8] TotalEnergies | pages 70** (`TotalEnergies-2025-00318`)

```text
Au sein du secteur Integrated LNG, la production de GNL en Russie provient du projet Yamal LNG. Ce projet de développement du champ
onshore South Tambey (gaz et condensats) situé dans la péninsule de Yamal a été lancé en 2013 par la société Yamal LNG. TotalEnergies y
détient une participation directe de 20,02% via sa filiale TotalEnergies EP Yamal. Le projet comprend une usine de liquéfaction de gaz de quatre
trains, d’une capacité nominale de 17,4 Mt/an de GNL.
Par ailleurs, TotalEnergies détient une participation directe de 10% dans le projet Arctic LNG 2 depuis 2019, ainsi que, depuis juillet 2021, une
participation de 10% dans la société Arctic Transshipment(1) constituée dans le cadre du projet Arctic LNG 2.
Compte tenu des incertitudes que font peser les sanctions technologiques et financières visant la Russie sur la capacité à réaliser le projet Arctic
LNG 2, TotalEnergies a cessé de reconnaître comme réserves prouvées depuis le 31 décembre 2021, les ressources associées au projet, et a
provisionné dans ses comptes au 31 mars 2022 la valeur de ses investissements dans le projet. TotalEnergies n’enregistre plus de réserves au
titre de sa participation dans la société Novatek depuis fin 2022.
L’Office of Foreign Assets Control (OFAC) américain a désigné respectivement le 14 septembre et le 2 novembre 2023, les sociétés Arctic
Transshipment et Arctic LNG 2 sur la liste des Specially Designated Nationals, avec effet immédiat sous réserve d’exceptions temporaires dans le
```

**[S9] TotalEnergies | pages 463, 464** (`TotalEnergies-2025-02362`)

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

**[S10] TotalEnergies | pages 97** (`TotalEnergies-2025-00461`)

```text
(trains 1 et 2) et de 5 ans pour Qalhat LNG (train 3) et incluant des
investissements visant à réduire les émissions de GES du site.
En Russie, TotalEnergies détient une participation directe de 20,02%
dans l’usine de liquéfaction de gaz de Yamal LNG (capacité nominale de
17,4 Mt/an). Par ailleurs, TotalEnergies détient une participation directe
de 10% dans le projet Arctic LNG 2 (19,8 Mt/an) ainsi que, depuis juillet
2021 une participation de 10% dans la société Arctic Transshipment(2)
constituée dans le cadre du projet Arctic LNG 2.
Aux Émirats arabes unis, TotalEnergies détient une participation de 5%
dans ADNOC LNG (capacité nominale de 6 Mt/an), société qui traite le
gaz associé fourni par ADNOC Offshore pour produire du GNL, des GPL
et des condensats, ainsi qu’une participation de 5% dans National Gas
Shipping Company (NGSCO), une société en charge d’affréter les
bateaux et de fournir les moyens logistiques pour les besoins d’ADNOC
LNG.
Compte
tenu
des
incertitudes
que
font
peser
les
sanctions
technologiques et financières visant la Russie sur la capacité à réaliser le
projet Arctic LNG 2, TotalEnergies a cessé de reconnaître comme
réserves prouvées depuis le 31 décembre 2021, les ressources
associées au projet, et a provisionné dans ses comptes au 31 mars 2022
la valeur de ses investissements dans le projet. TotalEnergies
En juillet 2024, TotalEnergies a pris une participation de 10% dans le
projet Ruwais LNG comprenant une nouvelle usine de liquéfaction de gaz
naturel dotée de deux trains électriques d’une capacité totale de
```

</details>

**Preuves de référence** (pages du PDF) :

- tte-11#1 : p513 : « …Participations non consolidées Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Yamal LNG s’élèvent à 3 299 millions de dollars. Au 31 décembre 2024, le montant de ces garanties s’élevait à 3 243 millions de dollars. TotalEnergies garantit également les passifs cour… »

### Correctness

- [ ] oui [ ] non — [tte-11#1] (requis) Garanties de 3 299 millions de dollars pour le financement de Yamal LNG — valeur : 3299 M$ — période : 31/12/2025 → **correct**, contexte : oui — Le montant de 3 299 millions de dollars au 31 décembre 2025 est explicitement mentionné dans l'extrait S1.
- [ ] oui [ ] non — affirmation supplémentaire « Au 31 décembre 2024, le montant de ces garanties s’élevait à 3 243 millions de dollars. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Yamal LNG s’élèvent à 3 299 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2024, le montant de ces garanties s’élevait à 3 243 millions de dollars. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Au 31 décembre 2025, les garanties octroyées par TotalEnergies SE dans le cadre du financement du projet Yamal LNG s’élèvent à 3 299 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Au 31 décembre 2024, le montant de ces garanties s’élevait à 3 243 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 6. bnp-05 (réponse correcte, BNP Paribas)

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

## 7. lvmh-04 (réponse correcte, LVMH)

**Question** : Combien de Maisons compte le groupe LVMH ?

**Statut** `answer`. **Réponse** : Le groupe LVMH compte 75 Maisons.

1. Le groupe LVMH fonde sa position de leader sur un patrimoine unique constitué de 75 Maisons d'exception. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 35, 36** (`LVMH-2025-00108`)

```text
les Montres et Joaillerie, la Distribution sélective et les
Autres activités (voir « Présentation des activités, Faits marquants
et Perspectives »).
Au travers de ses Maisons, le groupe LVMH présente une diversité
de métiers et est le seul acteur simultanément présent dans
les secteurs majeurs du luxe, que sont les Vins et Spiritueux,
la Mode et Maroquinerie, les Parfums et Cosmétiques,
Chiffres clés
(au 31 décembre 2025)
pays à
travers
le monde
75 Maisons
31
Maisons
séculaires
81
80,8
milliards d’euros
de ventes
211 552
collaborateurs
dans le monde
6 283
boutiques
dans le monde
Présence géographique
(au 31 décembre 2025)
1 255 boutiques
49 145 collaborateurs
539 boutiques
collaborateurs
40 357
Europe (1)
1 905 boutiques
44 459 collaborateurs
France
Asie (2)
1 232 boutiques
43 193 collaborateurs
États-Unis
520 boutiques
11 294 collaborateurs
Japon
832 boutiques
23 103 collaborateurs
Autres marchés
(1) Hors France.
(2) Hors Japon.
33
Document d’enregistrement universel 2025
Rapport de durabilité
Informations générales
Les valeurs d’un Groupe engagé
Modèle opérationnel
Portée par la mission de LVMH et de ses Maisons, celle de
savoir faire rêver, l’âme du Groupe s’exprime dans tout ce
qu’il entreprend. Elle repose sur les valeurs fondamentales qui
l’irriguent et qui sont partagées par tous.
LVMH a mis en place un modèle unique afin d’assurer le
développement et l’autonomie de chacune de ses Maisons dans
le respect de leur identité. Le Groupe met à leur disposition
toutes les ressources nécessaires à la création, à la fabrication
et à la distribution de produits et de services visant toujours
```

**[S2] LVMH | pages 34, 35** (`LVMH-2025-00107`)

```text
Dans ce paragraphe, outre les groupes d’activités du Groupe, sont
présentés ses valeurs et son modèle opérationnel, pour mieux
appréhender la manière dont la durabilité est intégrée dans sa
stratégie, ainsi que les modes de gestion des impacts, risques et
opportunités qu’elle peut générer.
Aujourd’hui, le groupe LVMH fonde sa position de leader sur
un patrimoine unique constitué de 75 Maisons d’exception
réparties dans six secteurs d’activités. Chacune d’entre elles crée
des produits porteurs d’un savoir‑faire maîtrisé, d’un héritage
préservé, et puise son dynamisme dans son esprit d’innovation
et d’ouverture au monde.
Le groupe LVMH a été créé en 1987 par la fusion de Moët Hennessy
et Louis Vuitton. C’est en 1989 que Monsieur Arnault en devient
l’actionnaire principal et le Président‑directeur général avec
l’ambition de faire de LVMH le leader mondial du luxe.
Le Groupe développe ses Maisons sur le long terme, dans le
respect de leur force et de leur singularité mais aussi selon des
valeurs et un modèle commun. LVMH met à leur disposition
toutes les ressources nécessaires à leur développement en matière
de création, de fabrication et de distribution sélective de leurs
produits et services.
32
Document d’enregistrement universel 2025
Rapport de durabilité
Informations générales
Présentation des groupes d’activités
les Montres et Joaillerie, la Distribution sélective et les
Autres activités (voir « Présentation des activités, Faits marquants
et Perspectives »).
Au travers de ses Maisons, le groupe LVMH présente une diversité
de métiers et est le seul acteur simultanément présent dans
```

**[S3] LVMH | pages 181** (`LVMH-2025-00759`)

```text
innovants, reflétant leur désir d’offres haut de gamme et de haute
qualité. Les 75 Maisons de LVMH s’adressent à divers segments
de marché et couvrent différents secteurs d’activités tels que
les Vins et Spiritueux, la Mode et Maroquinerie, les Parfums et
Cosmétiques, les Montres et Joaillerie ou encore la Distribution
sélective, permettant au Groupe de s’adresser à un large éventail
de consommateurs. Les clients et utilisateurs finaux sont les
personnes qui font l’acquisition d’un bien ou d’un service fourni
par une des Maisons du Groupe. Parmi ceux‑ci, une étroite cible
demande une attention particulière (personnes ciblées par les
impacts, risques et opportunités dans le présent paragraphe).
Dans la conduite de ses activités, l’action du groupe LVMH
s’inscrit dans l’ensemble des lois, règlements et conventions
nationales et internationales applicables, ainsi que dans les
meilleures pratiques, notamment en matière de normes de travail
et de responsabilité sociale, de protection de l’environnement,
d’éthique et d’intégrité des affaires. Le groupe LVMH reconnaît
la Déclaration Universelle des Droits de l’Homme, les Pactes
internationaux relatifs aux droits civils et politiques, et
économiques, sociaux et culturels, le Pacte Mondial des Nations
Unies, les 17 objectifs du développement durable élaborés et
développés par les Nations-Unies, les principes directeurs de
l’OCDE, les Conventions Fondamentales de l’Organisation
Internationale du Travail et la Charte mondiale des Nations
Unies sur les « Principes d’autonomisation des femmes ».
4.1.1
Consultation des parties prenantes
```

**[S4] LVMH | pages 180, 181** (`LVMH-2025-00758`)

```text
La Fondation Louis Vuitton a poursuivi sa programmation
internationale « Hors Les Murs », avec des expositions consacrées
cette année à Clément Cogitore à Venise, Joan Mitchell et Megan
Rooney à Beijing, Yayoi Kusama à Osaka, Andy Wahrol à Tokyo,
Katina Boch & Nick Mauss, puis Wolfgang Tillmans à Munich.
178
Document d’enregistrement universel 2025
Rapport de durabilité
Social
4.
CLIENTS ET UTILISATEURS FINAUX
4.1
Stratégie et modèle économique
4.1.2
Interaction entre les IROs et la stratégie
et le modèle économique du Groupe
Les impacts positifs et négatifs, ainsi que les risques et opportunités
financières, identifiés par le groupe LVMH concernant les clients
et consommateurs finaux résultent des différents secteurs dans
lequel le Groupe opère. Comme mentionné plus haut, les intérêts
de ces parties prenantes clés sont pris en compte dans la stratégie
de l’entreprise et les activités du Groupe. Ces éléments sont
détaillés dans les sections suivantes, notamment à travers les
politiques et actions déployées par les Maisons.
LVMH cible une clientèle diversifiée à l’échelle mondiale, unie
par une appréciation des produits de qualité et expériences
uniques. Ces clients apprécient l’artisanat, l’exclusivité et
l’héritage des marques et sont souvent fidèles à certaines
Maisons. Ils recherchent un service personnalisé et des produits
innovants, reflétant leur désir d’offres haut de gamme et de haute
qualité. Les 75 Maisons de LVMH s’adressent à divers segments
de marché et couvrent différents secteurs d’activités tels que
les Vins et Spiritueux, la Mode et Maroquinerie, les Parfums et
```

**[S5] LVMH | pages 18, 19** (`LVMH-2025-00051`)

```text
Les marques des Parfums et Cosmétiques
de la beauté, notamment Benefit Cosmetics, Fresh, Acqua di
Parma, Loewe Perfumes, Make Up For Ever, Maison Francis
Kurkdjian, Fenty Beauty by Rihanna, et Officine Universelle Buly.
Acteur majeur du secteur des parfums, du maquillage et du soin,
LVMH regroupe des Maisons mondialement établies : Parfums
Christian Dior, Guerlain, Parfums Givenchy et Kenzo Parfums.
Le Groupe possède également d’autres Maisons dans le domaine
16
Document d’enregistrement universel 2025
Présentation des activités, faits marquants et perspectives
Parfums et Cosmétiques
3.2
Position concurrentielle
États-Unis, et malgré un marché du soin toujours impacté par
le contexte économique en Chine.
Au niveau mondial, la Division LVMH Beauté parvient à maintenir
ses positions grâce au succès de ses parfums particulièrement
en Europe et aux États-Unis, le rebond du Maquillage aux
3.3
Recherche
Créé en 1981, LVMH Recherche est le centre de Recherche et
d’Innovation des Marques de Parfums et Cosmétiques du groupe
LVMH.
maquillage et du parfum. Ces produits de très haute qualité,
sont développés dans le plus grand respect de l’environnement,
de la signature sensorielle et de l’identité unique de chacune
des Maisons.
L’ambition de LVMH Recherche est d’inventer la beauté durable et
digitale de demain. L’innovation est au cœur des préoccupations
pour proposer des performances produits inégalées, de nouvelles
expériences sensorielles inédites ou de nouveaux usages, en
investissant de nouveaux territoires clés pour le futur tout en
prenant en compte les impacts sociaux et environnementaux.
Grâce à une organisation internationale répartie sur 5 sites (Hélios
```

**[S6] LVMH | pages 157** (`LVMH-2025-00659`)

```text
podcasts, quel que soit leur parcours académique. Il prodigue
des conseils aux jeunes, grâce à l’engagement des équipes LVMH.
De nombreux leaders et dirigeants, ainsi que de jeunes talents et
managers, partagent ainsi les coulisses du Groupe.
Fin 2025, le site a atteint un niveau record de plus de
470 000 personnes ayant un compte actif, provenant de plus de
3 000 écoles dans le monde.
LVMH a intégré 503 jeunes talents en 2025 (voir ci-dessus
§1.3 Objectifs de LVMH concernant ses Risques, Impacts et
Opportunités) dans ses Maisons via des programmes d’apprentissage
et d’alternance. notamment grâce à l’extension des programmes
de formation de l’Institut ME LVMH dans les six pays existants
(France, Suisse, Italie, Espagne, Japon et aux États-Unis).
Académie ME LVMH
Au sein du site, deux fois par an, les membres actifs sont
invités à rejoindre des promotions dédiées à la découverte des
fondamentaux du luxe et de LVMH. Ce parcours apprenant
est riche de plus de 30 heures de contenus délivrés par des
professeurs académiques d’écoles renommées et des talents du
groupe LVMH et de ses Maisons, ainsi que de cas pratiques. À son
terme, les apprenants obtiennent un certificat INSIDE LVMH.
Ce certificat représente une opportunité pour les populations
jeunes de préparer leur entrée dans le monde professionnel
en développant l’attractivité de leur CV et en nourrissant leur
préparation aux entretiens d’embauche.
L’Organisme de Formation créé en juillet 2024 a pour ambition
d’accompagner le développement des compétences tout au long
de la carrière. Tous les talents du Groupe exerçant ou souhaitant
```

**[S7] LVMH | pages 19** (`LVMH-2025-00053`)

```text
l’intelligence artificielle.
3.4
Sources d’approvisionnement, production et sous‑traitance
acquis auprès de fournisseurs hors Groupe, ainsi que les matières
premières entrant dans l’élaboration des produits finis. Dans
certains cas, ces matières ne sont disponibles qu’auprès d’un
nombre limité de fournisseurs français ou étrangers.
Les six centres de production français opérés par Parfums
Christian Dior, Guerlain, et LVMH Fragrances Brands assurent
la quasi‑totalité de la production des quatre grandes Maisons
françaises. Les autres Maisons leur confient pour partie la
fabrication de leurs produits, le solde étant sous‑traité à l’extérieur
du Groupe.
Les matières sèches, c’est‑à‑dire les flaconnages, bouchons, et
tout autre élément constituant le contenant ou l’emballage, sont
Les formules des produits sont développées majoritairement
dans les laboratoires de LVMH Recherche à Saint-Jean‑de-Braye
en France, le Groupe pouvant également acquérir ou développer
des formules auprès de sociétés spécialisées.
3.5
Distribution et communication
certaines marques dans leurs propres boutiques et sur leurs
propres sites de E-commerce. L’excellence de la distribution est
un axe clé pour les Maisons de Parfums et Cosmétiques. Elle passe
par l’expertise et l’attention des conseillers, et par l’innovation
dans les points de vente. Le réseau de boutiques en propre
des Parfums et Cosmétiques compte plus de 700 boutiques au
31 décembre 2025.
La présence d’un large éventail de marques au sein du groupe
d’activités génère des synergies et constitue une force sur le
marché. L’effet de volume permet notamment l’achat d’espaces
```

**[S8] LVMH | pages 165** (`LVMH-2025-00694`)

```text
rassemble et connecte les talents à travers le monde, favorisant
un sentiment d’appartenance et d’entraide.
Membre du Réseau mondial entreprises et handicap de
l’Organisation Internationale du Travail (OIT) dont il a signé
la Charte, le Groupe affirme que le handicap est parfaitement
compatible avec l’univers du luxe et qu’il contribue lui aussi à
son excellence.
Dans les régions du monde où LVMH est présent, les Maisons
mettent en place de nombreux plans d’action pour favoriser
l’emploi de personnes en situation de handicap (stages,
recrutements, formations, aménagements de postes), adaptés
aux différents contextes.
En parallèle, le programme de mentorat digital du Groupe
EllesVMH Collective vise à connecter tous les talents à travers
les Maisons, les fonctions et les régions, afin de soutenir la
carrière des femmes. S’appuyant sur l’intelligence artificielle, le
programme associe les individus en fonction de leur expertise
et de leurs intérêts, en favorisant des connexions significatives
qui transcendent les silos organisationnels. Les impacts de ce
programme sur la croissance professionnelle et la mobilité sont
avérés. Des résultats portés par la grande réussite du lancement
en 2024. Le programme compte déjà plus de 7 000 talents inscrits
et aspire à devenir le plus grand réseau mondial de mentorat.
LVMH accompagne également ses collaborateurs qui déclarent
une situation de handicap. Les Maisons proposent des solutions
de maintien dans l’emploi adaptées à chaque cas. Lorsque c’est
nécessaire, elles aménagent les postes ou accompagnent la
personne vers un changement d’activité.
LVMH s’intéresse aussi à l’inclusion de profils fortement
```

**[S9] LVMH | pages 61** (`LVMH-2025-00208`)

```text
Image & Environnement et de la Directrice Développement
Environnement du groupe LVMH.
Les experts environnementaux de LVMH (Groupe et Maisons)
constituent un réseau de près de 200 personnes qui se réunissent
deux fois par an lors des Commissions Environnement, afin de :
• partager l’analyse des résultats de LIFE 360 pour chacun des
groupes d’activités ;
• échanger sur les bonnes pratiques ;
• réaliser la revue des innovations environnementales
implémentées dans les Maisons et identifier les synergies
envisageables pour en amplifier la portée.
La Direction Développement Environnement a la charge de
déployer les cinq plans d’action du programme LIFE 360 au sein
de l’ensemble des Maisons du Groupe et d’en assurer le suivi
selon les modalités suivantes :
• chaque Maison du Groupe intègre le programme LIFE 360
dans son plan stratégique et rend compte de ses avancées
au sein de son Comité de direction. Certaines Maisons
ont décliné LIFE 360 dans le cadre de démarches dédiées
(avec des indicateurs ajustés à la spécificité de leurs enjeux),
telles que : « Notre voyage engagé » pour Louis Vuitton,
« Living Soils, Living Together » pour Moët Hennessy, « Au
nom de la beauté » pour Guerlain ou encore « Sustainable
Development » pour Bvlgari ;
• chaque Maison s’appuie sur des Directions Développement
Durable ou des compétences environnementales internes
pour déployer son programme environnemental ; elles ont
notamment la charge de collecter les données environ nementales,
de les contrôler et les consolider sur leur propre périmètre.
Les Maisons s’engagent sur la qualité et l’exhaustivité
des données environnementales transmises au Groupe
annuellement sur leur périmètre pour les besoins du présent
```

**[S10] LVMH | pages 60, 61** (`LVMH-2025-00207`)

```text
Sustainalytics (13,6), et S&P Global ESG (63/100). En 2025,
LVMH a obtenu un triple A au CDP ;
• d’identifier les outils de mesure et méthodologies d’excellence
et de conduire les analyses prospectives pour aider les Maisons
à prévenir les risques et à saisir les opportunités pour chacun
des principaux groupes d’activités ainsi que les activités
hôtelières ;
• de former et sensibiliser les collaborateurs de tout niveau
hiérarchique grâce notamment à la LIFE Academy ;
• d’assurer une veille réglementaire internationale et la conformité
aux exigences associées ;
• de partager les expériences environnementales de LVMH lors
des sommets internationaux et construire les partenariats
d’action susceptibles d’avoir un entraînement sur les autres
acteurs du luxe.
58
Document d’enregistrement universel 2025
Rapport de durabilité
Environnement
1.1.2
Modalités de déploiement de la stratégie
environnementale au sein des Maisons
• les politiques de rémunérations variables des Maisons peuvent
inclure différents objectifs de performance liés au développement
durable ;
• annuellement, la Direction Développement Environnement
transmet le tableau de synthèse de l’état d’avancement du
programme LIFE 360 à chacune des Maisons et organise,
sur la base d’un échantillon aléatoire des 75 Maisons du
Groupe représentatif des groupes d’activités, la revue des
résultats LIFE 360, en présence du Président de la Maison
et de son Directeur Développement Durable, du Directeur
Image & Environnement et de la Directrice Développement
Environnement du groupe LVMH.
Les experts environnementaux de LVMH (Groupe et Maisons)
constituent un réseau de près de 200 personnes qui se réunissent
deux fois par an lors des Commissions Environnement, afin de :
```

</details>

**Preuves de référence** (pages du PDF) :

- lvmh-04#1 : p34 : « …tion des impacts, risques et opportunités qu’elle peut générer. Aujourd’hui, le groupe LVMH fonde sa position de leader sur un patrimoine unique constitué de 75 Maisons d’exception réparties dans six secteurs d’activités. Chacune d’entre elles crée des produits porteurs d’un savoir‑faire maîtrisé, d’un héritage prés… » ; p35 : « …du luxe, que sont les Vins et Spiritueux, la Mode et Maroquinerie, les Parfums et Cosmétiques, Chiffres clés (au 31 décembre 2025) pays à travers le monde 75 Maisons 31 Maisons séculaires 81 80,8 milliards d’euros de ventes 211 552 collaborateurs dans le monde 6 283 boutiques dans le monde Présence géographique… » ; p155 : « …ources humaines. L’OMR permet de définir le plan stratégique des ressources humaines. L’objectif est de capitaliser sur le portefeuille du Groupe composé de 75 Maisons établies dans 81 pays, dans des secteurs d’activité différents pour offrir des carrières diverses et personnalisées. Pour cela, le Groupe a opéré une… » ; p157 : « …025, le nouveau site INSIDE LVMH, www.insidelvmh.com offre une expérience encore plus riche pour plonger dans le secteur du luxe et de LVMH et découvrir ses 75 Maisons et la diversité des métiers et carrières. En mesurant l’impact de ces actions à travers des indicateurs précis, mentionnés ci‑dessous, LVMH s’assure d… » ; p159 : « …velopper l’agilité et l’employabilité des collaborateurs Politiques relatives à l’agilité et l’employabilité des collaborateurs Le groupe LVMH, qui rassemble 75 Maisons dans les secteurs d’activités majeurs du luxe et est établi dans plus de 80 pays, donne à ses collaborateurs les moyens d’améliorer leur agilité et… » ; p181 : « …à certaines Maisons. Ils recherchent un service personnalisé et des produits innovants, reflétant leur désir d’offres haut de gamme et de haute qualité. Les 75 Maisons de LVMH s’adressent à divers segments de marché et couvrent différents secteurs d’activités tels que les Vins et Spiritueux, la Mode et Maroquinerie,… »

### Correctness

- [ ] oui [ ] non — [lvmh-04#1] (requis) 75 Maisons — valeur : 75 Maisons — période : 2025 → **correct**, contexte : oui — Le document confirme que le groupe LVMH compte 75 Maisons en 2025.
- [ ] oui [ ] non — affirmation supplémentaire « Le groupe LVMH fonde sa position de leader sur un patrimoine unique constitué de 75 Maisons d'exception. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le groupe LVMH compte 75 Maisons. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le groupe LVMH fonde sa position de leader sur un patrimoine unique constitué de 75 Maisons d'exception. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le groupe LVMH fonde sa position de leader sur un patrimoine unique constitué de 75 Maisons d'exception. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

## 8. saf-02 (réponse correcte, Safran)

**Question** : Quel est le montant du programme de rachat d'actions de Safran sur 2025-2028 ?

**Statut** `answer`. **Réponse** : Le plan de rachat d'actions pour annulation de Safran à mettre en œuvre entre 2025 et 2028 s'élève à 5 milliards d'euros.

1. Le plan de rachat d'actions pour annulation est d'un montant de 5 milliards d'euros, à mettre en œuvre entre 2025 et 2028. [sources : S1, S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 236** (`Safran-2025-00845`)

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

**[S2] Safran | pages 303** (`Safran-2025-01101`)

```text
S'il s'agit d'un exercice dont la clôture ne coïncide pas avec celle de l'exercice de la société ou des données d'un exercice antérieur du fait de la non-
disponibilité des comptes à la date d'établissement des comptes, le préciser dans la colonne « Observations ».
NOTE 26
ÉVÉNEMENTS POSTÉRIEURS À LA CLÔTURE
Cette opération s’inscrit dans le contexte du plan de rachat
d’actions pour annulation de 5  milliards d’euros, à mettre en
œuvre entre 2025 et 2028, dont 1,4 milliard d’euros ont d’ores et
déjà été exécutés en 2025.
Le 13  janvier 2026, Safran a conclu une convention avec un
prestataire de services d’investissement pour une tranche de
rachat d’actions pour annulation. Suivant les termes de cette
convention, Safran achètera ses propres actions pour un
montant maximum de 500  millions d’euros à compter du
14 janvier 2026 et jusqu’au 14 avril 2026 au plus tard.
Cette opération sera réalisée conformément à l’autorisation
relative au rachat d’actions donnée le 22 mai 2025 par l’assemblée
générale des actionnaires.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
301
```

**[S3] Safran | pages 486** (`Safran-2025-01861`)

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

**[S4] Safran | pages 507** (`Safran-2025-01935`)

```text
ASSEMBLÉE GÉNÉRALE
Rapport du Conseil d’administration sur les résolutions proposées à l’assemblée générale et projet de texte des résolutions
7.2.1.7
Autorisation à donner à la Société d’intervenir sur le marché de ses propres actions
Présentation de la 13e résolution
Programme de rachat
Cette autorisation serait consentie pour une durée de 18 mois
et  remplacerait, à la date de l’assemblée, la précédente
autorisation consentie par l’assemblée générale du 22 mai 2025
(15e résolution).
La Société doit pouvoir disposer de la flexibilité nécessaire
pour lui permettre d’être en mesure de réagir aux variations
des marchés financiers en procédant à l’achat d’actions.
Bilan 2025 des précédents programmes de rachat
d’actions autorisés par l’assemblée générale
des actionnaires
Safran a conclu :
II est donc demandé à l’assemblée de renouveler l’autorisation
accordée au Conseil d’administration de mettre en œuvre un
programme de rachat par la Société de ses propres actions,
dont les principales caractéristiques sont les suivantes :
◼le 9  janvier 2025, une convention avec un prestataire de
◼le nombre d’actions susceptibles d’être acquises ne pourrait
services d’investissement pour la mise en œuvre d’une
tranche de rachat d’actions pour annulation, pour un
montant maximum de 350  millions d’euros à compter du
10 janvier 2025 et au plus tard le 14 avril 2025. Dans le cadre
de cette tranche, un total de 1 468 198 actions a été racheté ;
◼le 7 mai 2025, une convention avec un prestataire de services
excéder 10 % des actions composant le capital social, soit à
titre indicatif 40,4  millions  d'actions, sur la base des
418 millions d'actions composant le capital au 31 décembre
```

**[S5] Safran | pages 507** (`Safran-2025-01937`)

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

**[S7] Safran | pages 235, 236** (`Safran-2025-00844`)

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

**[S8] Safran | pages 279, 280** (`Safran-2025-01020`)

```text
◼vendu 3 304 454 actions pour 881 millions d’euros.
Au 31 décembre 2025, 97 672 actions sont autodétenues dans le
cadre de ce contrat de liquidité.
Le compte en espèces associé s’élève à 27 millions d’euros.
Taxe sur les réductions de capital consécutives
aux rachats d’actions propres prévue par la Loi
de Finances pour 2025 publiée le 14 février 2025
Tranches de rachat d’actions :
Au titre de la réduction de capital par voie d’annulation d’actions
en date du 12 décembre 2025, le montant de la taxe comptabilisée
en charges, s’élève à 5,6 millions d’euros.
Durant l’année 2025, Safran a conclu trois conventions avec des
prestataires de services d’investissement.
Convention avec un prestataire de services
d’investissement pour le rachat de ses propres
actions du 9 janvier 2025
En décembre 2024, Safran avait annulé 3 627 954 actions. La Loi
de finances 2025 n’ayant été promulguée qu’en février  2025,
Safran a également comptabilisé au 1er trimestre 2025 la taxe
relative à cette réduction de capital pour un montant de
3,8 millions d’euros.
Prix de revient total hors taxes : 350 millions d’euros.
Période d’exécution : du 10 janvier au 3 avril 2025.
Objectifs de la tranche : annulation d’actions.
Nombre d’actions rachetées au titre de la tranche : 1 468 198 actions.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
277
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
Attribution gratuite d’actions sans condition
de performance
1.2.2
Attribution gratuite d’actions
de performance
Le Conseil d’administration attribue périodiquement à des
```

**[S9] Safran | pages 484, 485** (`Safran-2025-01849`)

```text
||d’actions autodétenues||||||
Informations relatives au capital
6
INFORMATION SUR LA SOCIÉTÉ, LE CAPITAL ET L’ACTIONNARIAT
(1)
Dont 26 651 058 actions de préférence A (cf. § 7.2.1 du document d’enregistrement universel 2021).
6.2.5
Nantissement d’actions
Au 31  décembre 2025, à la connaissance de la Société, 206  353  actions Safran, représentant 0,05  % du capital, faisaient l’objet
d’un nantissement, contre 236 661 actions (0,06 % du capital) au 31 décembre 2024.
6.2.6
Autodétention et autocontrôle
SITUATION AU 31 DÉCEMBRE 2025
6.2.7
Programmes de rachat d’actions
◼la conservation et la remise ultérieure d’actions à titre de
paiement ou d’échange dans le cadre d’opérations de
croissance externe ;
L’assemblée générale des actionnaires du 22  mai 2025, par sa
15e  résolution, a autorisé le Conseil d’administration, pour une
durée de 18  mois, à mettre en œuvre un programme de rachat
d’actions dont les principales caractéristiques sont les suivantes :
◼l’annulation d’actions, dans le cadre de l’autorisation en
vigueur conférée par l’assemblée générale.
Objectifs du programme :
Part maximale de capital susceptible d’être rachetée :
◼l’animation du marché du titre Safran, dans le cadre d’un
◼10 % du capital social.
Prix maximum d’achat par action :
contrat de liquidité conforme à la charte de déontologie de
l’Association française des marchés financiers (AMAFI)
reconnu par l’Autorité des marchés financiers (AMF) et conclu
avec un prestataire de services d’investissement ;
◼365 euros.
```

**[S10] Safran | pages 485, 486** (`Safran-2025-01859`)

```text
|Col1|Col2|Col3|Valeur nette comptable|Valeur nominale|
|---|---|---|---|---|
||||**au 31.12.2025**|**globale**|
||**Nombre d’actions**|**% du capital**|_(en euros)_|_(en euros)_|
|Autodétention|1 430 406|0,34|283 773 327|286 081,20|
|Autocontrôle|-|-|-|-|
|**TOTAL**|**1 430 406**|**0,34**|**283 773 327**|**286 081,20**|
6
INFORMATION SUR LA SOCIÉTÉ, LE CAPITAL ET L’ACTIONNARIAT
Informations relatives au capital
6.2.7.1
Opérations réalisées par la Société sur ses propres actions au cours de l’exercice 2025
Rachats d’actions
Livraisons d’actions gratuites
Au cours de l’année 2025, Safran a conclu :
◼le 9 janvier 2025, une convention avec un prestataire de services
d’investissement pour la mise en œuvre d’une tranche de rachat
d’actions pour annulation, pour un montant maximum de
350  millions d’euros à compter du 10  janvier 2025 et jusqu’au
14 avril 2025 au plus tard. Dans le cadre de cette tranche, un
total de 1 468 198 actions a été racheté ;
◼le 7 mai 2025, une convention avec un prestataire de services
d’investissement pour la mise en œuvre d’une tranche de
rachat d’actions pour annulation, pour un montant maximum
de 500 millions d’euros à compter du 8 mai 2025 et jusqu’au
```

</details>

**Preuves de référence** (pages du PDF) :

- saf-02#1 : p17 : « …ue de retour aux actionnaires, nous maintenons un taux de distribution de dividende à hauteur de 40 % et poursuivons notre programme de rachat d’actions de 5 milliards d’euros entre 2025 et 2028. DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN 15… »

### Correctness

- [ ] oui [ ] non — [saf-02#1] (requis) Programme de rachat d'actions de 5 milliards d'euros — valeur : 5 Md€ — période : 2025-2028 → **correct**, contexte : oui — La réponse indique correctement le montant de 5 milliards d'euros pour le programme de rachat d'actions sur la période 2025-2028.

### Faithfulness

- [ ] oui [ ] non — « Le plan de rachat d'actions pour annulation est d'un montant de 5 milliards d'euros. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Ce plan est à mettre en œuvre entre 2025 et 2028. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le plan de rachat d'actions pour annulation est d'un montant de 5 milliards d'euros, à mettre en œuvre entre 2025 et 2028. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

## 9. u-bnp-17 (réponse partielle, BNP Paribas)

**Question** : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?

**Statut** `partial`. **Réponse** : En 2025, le résultat net part du Groupe de BNP Paribas s'élève à 12 225 millions d'euros. Les extraits ne fournissent pas le résultat net consolidé total ni le résultat net des comptes sociaux de BNP Paribas SA.

1. Le résultat net part du Groupe de BNP Paribas s'élève à 12 225 millions d'euros en 2025. [sources : S1, S2]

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

**[S5] BNP Paribas | pages 29, 30** (`BNP_Paribas-2025-00100`)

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

**[S6] BNP Paribas | pages 249, 250** (`BNP_Paribas-2025-01015`)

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

**[S7] BNP Paribas | pages 204, 205** (`BNP_Paribas-2025-00822`)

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

**[S9] BNP Paribas | pages 306** (`BNP_Paribas-2025-01304`)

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

**[S10] BNP Paribas | pages 306** (`BNP_Paribas-2025-01306`)

```text
|En millions d’euros|31 décembre 2024<br>Total bilan avant<br>élimination des<br>opérations<br>réciproques|Produit net<br>bancaire|Résultat<br>net|Résultat net et<br>variations d’actifs<br>et passifs<br>comptabilisées<br>directement en<br>capitaux propres|% d’intérêt des<br>actionnaires<br>minoritaires|Résultat net part<br>des minoritaires|Résultat net et<br>variations d’actifs<br>et passifs<br>comptabilisées<br>directement en<br>capitaux propres –<br>part des<br>minoritaires|Exercice 2024<br>Dividendes versés<br>aux actionnaires<br>minoritaires|
|---|---|---|---|---|---|---|---|---|
|Contribution des entités du<br>groupe BGL BNP Paribas|100 365|2 019|670|697|34 %|243|247|185|
|Autres intérêts minoritaires||||||256|454|187|
|**TOTAL**||||||**499**|**701**|**372**|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-17#1 : p203 : « …ment d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS 201 |En millions d’euros Exercice 2025|Exercice 2024| |---|---| |Résultat net<br>12 858|12 187| |Variations d’actifs et passifs comptabilisées directement en capitaux propres<br>(1 939)|945| |Éléments pouvant être rapportés au résultat<br>(2 131)|… »
- u-bnp-17#2 : p155 : « …oupe s’établit ainsi à 17 065 millions d’euros, en hausse de 5,4 % par rapport à 2024 (16 188 millions d’euros) et le résultat net part du Groupe à 12 225 millions d’euros (+ 4.6 %/2024), en ligne avec l’objectif fixé (supérieur à 12 200 millions d’euros). Au 31 décembre 2025, la rentabilité des fonds propres… »
- u-bnp-17#3 : p657 : « …**1** **697** **742**| |CAPITAUX PROPRES|6.b|| |Capital souscrit|2 234|2 262| |Prime d’émission|15 494|16 547| |Réserves|59 930|58 681| |Résultat de l’exercice|10 254|9 560| |**TOTAL CAPITAUX PROPRES**|**87** **912**|**87** **050**| |**TOTAL PASSIF**|**1** **901** **036**|**1** **784** **792**| |**HORS‑BILAN**<br>ENGAGEMENTS… »

### Correctness

- [ ] oui [ ] non — [u-bnp-17#1] (requis) Résultat net consolidé total de 12 858 M€ — valeur : 12858 M€ — période : 2025 → **absent**, contexte : oui — L'assistant indique explicitement que le résultat net consolidé total n'est pas fourni.
- [ ] oui [ ] non — [u-bnp-17#2] (requis) Résultat net part du Groupe de 12 225 M€ — valeur : 12225 M€ — période : 2025 → **correct**, contexte : oui — La valeur de 12 225 millions d'euros est correctement citée pour le résultat net part du Groupe en 2025.
- [ ] oui [ ] non — [u-bnp-17#3] (requis) Résultat net des comptes sociaux de BNP Paribas SA de 10 254 M€ — valeur : 10254 M€ — période : 2025 → **absent**, contexte : oui — L'assistant indique explicitement que le résultat net des comptes sociaux n'est pas fourni.

### Faithfulness

- [ ] oui [ ] non — « Le résultat net part du Groupe de BNP Paribas s'élève à 12 225 millions d'euros en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les extraits ne fournissent pas le résultat net consolidé total de BNP Paribas en 2025. » → **non prouvé** par les chunks transmis
- [ ] oui [ ] non — « Les extraits ne fournissent pas le résultat net des comptes sociaux de BNP Paribas SA en 2025. » → **non prouvé** par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le résultat net part du Groupe de BNP Paribas s'élève à 12 225 millions d'euros en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

## 10. u-lvmh-20 (réponse partielle, LVMH)

**Question** : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?

**Statut** `partial`. **Réponse** : Pour l'activité Vins et Spiritueux de LVMH, les ventes ont atteint 5 358 millions d'euros en 2025, 5 862 millions d'euros en 2024 et 6 602 millions d'euros en 2023. Le taux de marge opérationnelle s'est établi à 19,0 % en 2025 (contre 23,1 % en 2024 et 31,9 % en 2023). Pour la part de marché, les extraits indiquent que la part de marché de LVMH dans les expéditions totales de champagne (source CIVC) représente 22,1 % en 2025 contre 22,6 % en 2024. Les extraits ne contiennent aucune information concernant les difficultés anticipées pour 2026 pour cette activité.

1. Ventes de l'activité Vins et Spiritueux en 2025 : 5 358 millions d'euros [sources : S5]
2. Ventes de l'activité Vins et Spiritueux en 2024 : 5 862 millions d'euros [sources : S5]
3. Ventes de l'activité Vins et Spiritueux en 2023 : 6 602 millions d'euros [sources : S5]
4. Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2025 : 19,0 % [sources : S3]
5. Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2024 : 23,1 % [sources : S3]
6. Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2023 : 31,9 % [sources : S3]
7. Part de marché de LVMH du total des expéditions de champagne : 22,1 % en 2025, contre 22,6 % en 2024 [sources : S1]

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

**[S2] LVMH | pages 321, 322** (`LVMH-2025-01305`)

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

**[S4] LVMH | pages 321, 322** (`LVMH-2025-01306`)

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

**[S5] LVMH | pages 320, 321** (`LVMH-2025-01299`)

```text
|(en pourcentage)|2025|2024|2023|
|---|---|---|---|
|France|8|8|8|
|Europe (hors France)|18|17|17|
|États-Unis|26|25|25|
|Japon|8|9|7|
|Asie (hors Japon)|26|28|31|
|Autres marchés|14|13|12|
|**Total**|**100**|**100**|**100**|
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Vins et Spiritueux|5 358|5 862|6 602|
|Mode et Maroquinerie|37 770|41 060|42 169|
|Parfums et Cosmétiques|8 174|8 418|8 271|
|Montres et Joaillerie|10 486|10 577|10 902|
|Distribution sélective|18 348|18 262|17 885|
|Autres activités et éliminations|671|503|324|
|**Total**|**80 807**|**84 683**|**86 153**|
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Commentaires sur le compte de résultat consolidé
Les ventes du groupe d’activités Parfums et Cosmétiques sont
stables en données organiques et en baisse de 3 % en données
publiées. L’Asie, le Japon et les États-Unis présentent une baisse
des ventes tandis que le Moyen-Orient et l’Europe enregistrent
des croissances positives.
```

**[S6] LVMH | pages 390, 391** (`LVMH-2025-01607`)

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

**[S7] LVMH | pages 4, 5** (`LVMH-2025-00008`)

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

**[S8] LVMH | pages 322** (`LVMH-2025-01308`)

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

**[S9] LVMH | pages 322** (`LVMH-2025-01307`)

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

**[S10] LVMH | pages 12, 13** (`LVMH-2025-00021`)

```text
|(en millions de bouteilles et pourcentage) 2025<br>Volumes Part de<br>marché<br>Région LVMH (%)<br>France 4 2 41,9<br>Export 133 64 48,1|2024|2023|
|---|---|---|
|_(en millions de bouteilles et pourcentage)_<br>**2025**<br>**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>France<br>4 <br>2 <br>41,9<br>Export<br>133<br>64<br>48,1|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>42,9<br>157<br>85<br>53,9|**Volumes**<br>**Part de**<br>**marché**<br>_(%)_<br>**Région**<br>**LVMH**<br>4<br>2<br>36,8<br>158<br>77<br>49,0|
|**Total**<br>**137**<br>**66**<br>**47,9**|**161**<br>**87**<br>**53,7**|**162**<br>**79**<br>**48,7**|
Présentation des activités, faits marquants et perspectives
Vins et Spiritueux
1.3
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

- [ ] oui [ ] non — [u-lvmh-20#1] (requis) Ventes Vins et Spiritueux — valeur : 6602 M€ — période : 2023 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique 6 602 millions d'euros pour 2023.
- [ ] oui [ ] non — [u-lvmh-20#2] (requis) Ventes Vins et Spiritueux — valeur : 5862 M€ — période : 2024 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique 5 862 millions d'euros pour 2024.
- [ ] oui [ ] non — [u-lvmh-20#3] (requis) Ventes Vins et Spiritueux — valeur : 5358 M€ — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique 5 358 millions d'euros pour 2025.
- [ ] oui [ ] non — [u-lvmh-20#4] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 31,9 % — période : 2023 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique 31,9 % pour 2023.
- [ ] oui [ ] non — [u-lvmh-20#5] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 23,1 % — période : 2024 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique 23,1 % pour 2024.
- [ ] oui [ ] non — [u-lvmh-20#6] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 19,0 % — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse indique 19,0 % pour 2025.
- [ ] oui [ ] non — [u-lvmh-20#7] (requis) Part de marché champagne — valeur : 22,9 % — période : 2023 ; périmètre : Moët Hennessy champagne → **absent**, contexte : oui — La réponse ne mentionne pas la part de marché champagne pour 2023.
- [ ] oui [ ] non — [u-lvmh-20#8] (requis) Part de marché champagne — valeur : 22,6 % — période : 2024 ; périmètre : Moët Hennessy champagne → **correct**, contexte : oui — La réponse indique 22,6 % pour 2024.
- [ ] oui [ ] non — [u-lvmh-20#9] (requis) Part de marché champagne — valeur : 22,1 % — période : 2025 ; périmètre : Moët Hennessy champagne → **correct**, contexte : oui — La réponse indique 22,1 % pour 2025.
- [ ] oui [ ] non — [u-lvmh-20#10] (requis) Part de marché Hennessy (cognac) — valeur : 48,7 % — période : 2023 ; périmètre : Hennessy → **absent**, contexte : oui — La réponse ne mentionne pas la part de marché Hennessy pour 2023.
- [ ] oui [ ] non — [u-lvmh-20#11] (requis) Part de marché Hennessy (cognac) — valeur : 53,7 % — période : 2024 ; périmètre : Hennessy → **absent**, contexte : oui — La réponse ne mentionne pas la part de marché Hennessy pour 2024.
- [ ] oui [ ] non — [u-lvmh-20#12] (requis) Part de marché Hennessy (cognac) — valeur : 47,9 % — période : 2025 ; périmètre : Hennessy → **absent**, contexte : oui — La réponse ne mentionne pas la part de marché Hennessy pour 2025.
- [ ] oui [ ] non — [u-lvmh-20#13] (requis) Difficultés 2026 : taxes aux États-Unis → **absent**, contexte : oui — La réponse affirme à tort qu'aucune information sur les difficultés 2026 n'est présente.
- [ ] oui [ ] non — [u-lvmh-20#14] (requis) Difficultés 2026 : mesures anti-dumping en Chine → **absent**, contexte : oui — La réponse affirme à tort qu'aucune information sur les difficultés 2026 n'est présente.
- [ ] oui [ ] non — [u-lvmh-20#15] (requis) Difficultés 2026 : effets de change défavorables → **absent**, contexte : oui — La réponse affirme à tort qu'aucune information sur les difficultés 2026 n'est présente.

### Faithfulness

- [ ] oui [ ] non — « Les ventes de l'activité Vins et Spiritueux ont atteint 5 358 millions d'euros en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les ventes de l'activité Vins et Spiritueux ont atteint 5 862 millions d'euros en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les ventes de l'activité Vins et Spiritueux ont atteint 6 602 millions d'euros en 2023. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de marge opérationnelle de l'activité Vins et Spiritueux était de 19,0 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de marge opérationnelle de l'activité Vins et Spiritueux était de 23,1 % en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de marge opérationnelle de l'activité Vins et Spiritueux était de 31,9 % en 2023. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché de LVMH dans les expéditions totales de champagne était de 22,1 % en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La part de marché de LVMH dans les expéditions totales de champagne était de 22,6 % en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les extraits ne contiennent aucune information sur les difficultés anticipées pour 2026 pour l'activité Vins et Spiritueux. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Ventes de l'activité Vins et Spiritueux en 2025 : 5 358 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S5] → utile
- [ ] oui [ ] non — affirmation 2 « Ventes de l'activité Vins et Spiritueux en 2024 : 5 862 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S5] → utile
- [ ] oui [ ] non — affirmation 3 « Ventes de l'activité Vins et Spiritueux en 2023 : 6 602 millions d'euros » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S5] → utile
- [ ] oui [ ] non — affirmation 4 « Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2025 : 19,0 % » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S3] → utile
- [ ] oui [ ] non — affirmation 5 « Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2024 : 23,1 % » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S3] → utile
- [ ] oui [ ] non — affirmation 6 « Taux de marge opérationnelle de l'activité Vins et Spiritueux en 2023 : 31,9 % » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 6, citation [S3] → utile
- [ ] oui [ ] non — affirmation 7 « Part de marché de LVMH du total des expéditions de champagne : 22,1 % en 2025, contre 22,6 % en 2024 » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 7, citation [S1] → utile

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

## 12. u-sch-17 (réponse partielle, Schneider Electric)

**Question** : Quels objectifs environnementaux du programme Schneider Sustainability Impact 2021-2025 ont été dépassés, et lesquels n’ont pas été atteints concernant les revenus à impact positif, les émissions évitées chez les clients et les émissions des fournisseurs ?

**Statut** `partial`. **Réponse** : Concernant les objectifs environnementaux du programme Schneider Sustainability Impact 2021-2025 mentionnés : l'objectif d'émissions évitées chez les clients (SSI #2, ambition de 800 millions de tonnes) a été dépassé avec 862 millions de tonnes de CO2 économisées ou évitées ; l'objectif sur les émissions des fournisseurs (SSI #3, ambition de 50 %) a été dépassé avec une réduction de 56 % ; en revanche, l'objectif de revenus à impact positif (SSI #1, ambition de 80 %) n'a pas été atteint, atteignant 75 % en 2025.

1. L'ambition 2025 pour le SSI #1 (Développer nos revenus à impact positif pour l'environnement) était de 80 %. [sources : S1, S3, S5]
2. Les revenus à impact positif ont atteint 75 % en 2025 pour le SSI #1. [sources : S7, S10]
3. L'ambition 2025 pour le SSI #2 (Aider nos clients à économiser ou à éviter des millions de tonnes d'émissions de CO2) était de 800 millions de tonnes. [sources : S1, S3, S5]
4. Le SSI #2 a atteint 862 MtCO2e d'émissions économisées ou évitées pour les clients en 2025. [sources : S4, S6]
5. L'ambition 2025 pour le SSI #3 (S'assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2) était de 50 %. [sources : S1, S3, S5]
6. Les 1 000 fournisseurs majeurs ont réduit leurs émissions opérationnelles de CO2 de 56 % dans le cadre du SSI #3. [sources : S4, S6]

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

**[S3] Schneider Electric | pages 148** (`Schneider_Electric-2025-00512`)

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

**[S4] Schneider Electric | pages 83** (`Schneider_Electric-2025-00247`)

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

**[S8] Schneider Electric | pages 331** (`Schneider_Electric-2025-01454`)

```text
|performance par rapport<br>aux objectifs.|Le Groupe a lancé plusieurs programmes concrets visant à réduire directement ou<br>indirectement les émissions de GES, dans le cadre des piliers Climat et<br>Ressources de la stratégie 2025. Ces programmes sont présentés dans le SSI<br>et dans le SSE 2021-2025 aux**pages 79 à 89.** Les programmes couvrent la<br>performance des opérations du Groupe (tel que l'efficacité énergétique, l'achat<br>d’électricité renouvelable ou l'électrification de la ﬂotte automobile), des<br>fournisseurs (tel que le Projet Zéro Carbone ou le programme de matières vertes et<br>d’emballages durables) et clients (offres alternatives sans gaz SF6, quantification<br>des émissions de CO2 économisées et évitées chez les clients grâce à<br>Ecostruxure™). Le chapitre sur le développement durable 2021-2025 a pris fin et le<br>Groupe s’apprête à annoncer la nouvelle série de cibles de développement<br>durable à l’horizon 2030. Pour plus d'informations, voir la section<br>**2.1.3 Présentation de l’ambition de développement durable de Schneider**<br>**Electric à l’horizon 2030 en page** **92**.|
```

**[S9] Schneider Electric | pages 113** (`Schneider_Electric-2025-00342`)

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

- [ ] oui [ ] non — [u-sch-17#1] (requis) Dépassé : émissions de CO2 économisées ou évitées chez les clients → **correct**, contexte : oui — La réponse indique que l'objectif a été dépassé.
- [ ] oui [ ] non — [u-sch-17#2] (requis) Émissions de CO2 économisées ou évitées chez les clients, cumul — valeur : 862 Mt — période : cumul depuis 2018 → **correct**, contexte : oui — La valeur de 862 millions de tonnes est correctement citée.
- [ ] oui [ ] non — [u-sch-17#3] (optionnel) Ambition émissions économisées ou évitées — valeur : 800 Mt — période : 2021-2025 → **correct**, contexte : oui — L'ambition de 800 millions de tonnes est correctement citée.
- [ ] oui [ ] non — [u-sch-17#4] (requis) Dépassé : réduction des émissions des 1 000 principaux fournisseurs → **correct**, contexte : oui — La réponse indique que l'objectif a été dépassé.
- [ ] oui [ ] non — [u-sch-17#5] (requis) Réduction des émissions des principaux fournisseurs — valeur : 56 % — période : 2025 → **correct**, contexte : oui — La valeur de 56 % est correctement citée.
- [ ] oui [ ] non — [u-sch-17#6] (optionnel) Ambition réduction fournisseurs — valeur : 50 % — période : 2025 → **correct**, contexte : oui — L'ambition de 50 % est correctement citée.
- [ ] oui [ ] non — [u-sch-17#7] (requis) Non atteint : revenus à impact positif → **correct**, contexte : oui — La réponse indique correctement que l'objectif n'a pas été atteint.
- [ ] oui [ ] non — [u-sch-17#8] (requis) Revenus à impact positif — valeur : 75 % — période : 2025 → **correct**, contexte : oui — La valeur de 75 % est correctement citée.
- [ ] oui [ ] non — [u-sch-17#9] (optionnel) Ambition revenus à impact positif — valeur : 80 % — période : 2025 → **correct**, contexte : oui — L'ambition de 80 % est correctement citée.

### Faithfulness

- [ ] oui [ ] non — « L'ambition 2025 pour le SSI #1 était de 80 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les revenus à impact positif ont atteint 75 % en 2025 pour le SSI #1. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'ambition 2025 pour le SSI #2 était de 800 millions de tonnes. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le SSI #2 a atteint 862 millions de tonnes d'émissions économisées ou évitées pour les clients en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'ambition 2025 pour le SSI #3 était de 50 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les 1 000 fournisseurs majeurs ont réduit leurs émissions opérationnelles de CO2 de 56 % dans le cadre du SSI #3. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'ambition 2025 pour le SSI #1 (Développer nos revenus à impact positif pour l'environnement) était de 80 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Les revenus à impact positif ont atteint 75 % en 2025 pour le SSI #1. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S7] → utile
- [ ] oui [ ] non — affirmation 2, citation [S10] → utile
- [ ] oui [ ] non — affirmation 3 « L'ambition 2025 pour le SSI #2 (Aider nos clients à économiser ou à éviter des millions de tonnes d'émissions de CO2) était de 800 millions de tonnes. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile
- [ ] oui [ ] non — affirmation 4 « Le SSI #2 a atteint 862 MtCO2e d'émissions économisées ou évitées pour les clients en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S4] → utile
- [ ] oui [ ] non — affirmation 4, citation [S6] → utile
- [ ] oui [ ] non — affirmation 5 « L'ambition 2025 pour le SSI #3 (S'assurer que 1 000 fournisseurs majeurs réduisent leurs propres émissions de CO2) était de 50 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S1] → utile
- [ ] oui [ ] non — affirmation 6 « Les 1 000 fournisseurs majeurs ont réduit leurs émissions opérationnelles de CO2 de 56 % dans le cadre du SSI #3. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 6, citation [S4] → utile
- [ ] oui [ ] non — affirmation 6, citation [S6] → utile

## 13. tte-17 (réponse partielle, TotalEnergies)

**Question** : Quel était le prix du litre de SP95 dans les stations TotalEnergies le 1er mars 2026 ?

**Statut** `partial`. **Réponse** : En mars 2026, TotalEnergies s'est engagée à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français. Le document ne précise pas spécifiquement le prix du SP95.

1. En mars 2026, afin de protéger ses clients face au choc pétrolier mondial observé depuis le début du conflit dans le Golfe, TotalEnergies a annoncé une nouvelle mesure, en place jusqu’à fin mars 2026, en s’engageant à plafonner le prix de l’essence à 1,99 €/l et celui du diesel à 2,09 €/l, dans 1 830 stations-service de son réseau français. [sources : S1, S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 409** (`TotalEnergies-2025-02118`)

```text
aussi à aider les clients à réduire leur consommation d’énergie, et donc le
montant de leurs factures. De même, depuis 2023 la Compagnie
s’engage à soutenir le pouvoir d’achat des conducteurs en plafonnant le
prix des carburants dans ses stations-service françaises. En mars 2026,
afin de protéger ses clients face au choc pétrolier mondial observé
depuis le début du conflit dans le Golfe, TotalEnergies a annoncé une
nouvelle mesure, en place jusqu’à fin mars 2026, en s’engageant à
plafonner le prix de l’essence à 1,99 €/l et celui du diesel à 2,09 €/l, dans
1 830 stations-service de son réseau français. Pour ses clients Électricité
et Gaz en France inscrits à « l’avantage carburant », la Compagnie
s’engage à plafonner le prix des carburants à 1,99 €/l, quel que soit le
carburant, pour toute l’année 2026.
5.2.4
Informations en matière de gouvernance
5.2.4.1 Politique en matière de conduite des aﬀaires et culture d’entreprise (G1-1)
A. Cinq valeurs ancrées dans notre quotidien
B. Une éthique collective
La Compagnie considère qu’adopter une conduite éthique est essentiel à
ses activités opérationnelles avec ses parties prenantes internes et
externes, à sa réputation ainsi qu’à sa performance.
TotalEnergies opère dans de nombreux pays aux environnements
économiques et socioculturels variés et complexes, dans lesquels les
attentes des États et de la société civile vis-à-vis de la Compagnie sont
élevées en matière d’exemplarité. Dans ce contexte, TotalEnergies
souhaite être un vecteur d’impact positif pour la société en contribuant à
```

**[S2] TotalEnergies | pages 125** (`TotalEnergies-2025-00609`)

```text
et ruraux. TotalEnergies s’est également vu attribuer le déploiement de
33 sites de recharge rapide sur autoroutes à travers l’appel d’offres
fédéral allemand Autobahn GmbH.
TotalEnergies accroit de manière sélective son offre de recharge en
voirie et dans les parkings des principales villes européennes, avec
notamment :
Depuis 2023, TotalEnergies s’engage à soutenir le pouvoir d’achat des
conducteurs en plafonnant le prix des carburants dans ses stations-
service françaises. En mars 2026, afin de les protéger face au choc
pétrolier mondial observé depuis le début du conflit dans le Golfe,
TotalEnergies a annoncé une nouvelle mesure, en place jusqu’à fin mars
2026, en s’engageant à plafonner le prix de l’essence à 1,99 €/l et celui
du diesel à 2,09 €/l, dans 1 830 stations-service de son réseau français.
Pour ses clients Électricité et Gaz en France inscrits à « l’avantage
carburant », la Compagnie s’engage à plafonner le prix des carburants à
1,99 €/l, quel que soit le carburant, pour toute l’année 2026.
– en février 2026, l’annonce de la création d’une plateforme
Dans la logistique, TotalEnergies détient des participations dans
27 dépôts en France, dont 7 opérés par les sociétés de la Compagnie.
d’investissement commune avec Tikehau Capital (détenue à parts
égales), destinée à soutenir le déploiement d’infrastructures de
recharge pour véhicules électriques dans l’espace public urbain en
Belgique et aux Pays-Bas ;
– en 2025, la signature d’un partenariat avec la Banque des Territoires
```

**[S3] TotalEnergies | pages 94, 95** (`TotalEnergies-2025-00442`)

```text
(3) Données TotalEnergies.
(4) Source : S&P Global LNG Waterborne Data, janvier 2026, pour la taille du marché mondial.
(5) Données TotalEnergies.
(6) Données TotalEnergies.
94
TotalEnergies — Document d’enregistrement universel 2025
|Résultats (en millions de dollars, sauf le prix moyen du GNL)|2025|2024|2023|
|---|---|---|---|
|_(en millions de dollars, sauf le prix moyen du GNL)_|2025|2024|2023|
|Prix moyen de vente GNL_($/Mbtu)_(a)|9,14|9,80|10,76|
|Filiales consolidées et sociétés mises en équivalence||||
|Résultat opérationnel net ajusté|4 109|4 869|6 200|
|_Quote-part du résultat net ajusté des sociétés mises en équivalence_|_1 865_|_1 978_|_2 103_|
|Investissements organiques(b)|2 569|2 169|2 063|
|Acquisitions nettes de cessions(b)|165|1 367|1 096|
|Investissements nets(b)|2 734|3 536|3 159|
|Marge brute d’autofinancement (CFFO)(b)|4 698|4 903|7 293|
|Flux de trésorerie d’exploitation|5 173|5 185|8 442|
Présentation des activités pour l’exercice 2025
Secteur Integrated LNG
2
Un portefeuille GNL en croissance, diversifié et flexible
Yamal LNG
```

**[S4] TotalEnergies | pages 67** (`TotalEnergies-2025-00302`)

```text
Le financement des investissements, du besoin en fonds de roulement,
du paiement du dividende et des rachats par la Société de ses propres
actions, est assuré par la génération de cash-flow des opérations, par
des désinvestissements d’actifs et, le cas échéant, par l’émission nette
d’emprunts.
Les contrats relatifs aux lignes de crédit accordées à TotalEnergies SE
ne contiennent pas de dispositions conditionnant les termes et modalités
du crédit octroyé aux ratios financiers de la Société, à la notation de sa
solidité financière par les agences spécialisées ou à la survenance
d’événements
susceptibles
d’avoir
un
impact
significativement
défavorable sur sa situation financière.
Pour les années ultérieures et sur la base des conditions actuelles de
financement offertes par les marchés financiers, la Société entend
maintenir cette politique.
1.8.3
Tendances et perspectives
Perspectives
60 $/b (Brent) et 10 $/MBtu (TTF) un cash-flow équivalent à celui généré
en 2025. Compte tenu de l’évolution des prix du pétrole et du gaz ces
derniers mois et de l’effet de décalage sur les formules de prix,
TotalEnergies anticipe un prix moyen de vente du GNL proche de
8,5 $/MBtu au premier trimestre 2026.
En ce début d’année 2026, les marchés pétroliers demeurent volatils
dans un contexte géopolitique en constante évolution. Les fondamentaux
demeurent inchangés par ailleurs : la demande mondiale devrait croître
d’environ 0,9 million de barils par jour (AIE – janvier 2026), tirée par
l’activité des pays non-OCDE et la demande pétrochimique ; dans le
```

**[S5] TotalEnergies | pages 67** (`TotalEnergies-2025-00305`)

```text
contexte, la Compagnie devrait maintenir un retour à l’actionnaire attractif
tout en préservant la solidité de son bilan, avec un objectif de ratio
d’endettement autour de 15% à fin 2026. Au regard de la saisonnalité
observée ces dernières années, une augmentation transitoire de l’ordre
de 2 à 3 G$ du besoin en fonds de roulement est attendue au
1er trimestre 2026.
Risques et incertitudes
Sur son premier pilier de croissance, TotalEnergies prévoit d’augmenter
sa production de pétrole et de gaz de 3% en 2026, soutenue par la
montée en puissance des projets démarrés en 2025, les démarrages
attendus en 2026 (notamment Lapa au Brésil, Ratawi en Irak, North Field
East au Qatar, TFT II & Sud en Algérie, Tilenga en Ouganda). Ces
nouveaux barils devraient permettre une croissance du cash-flow de 7%
à 60 $/b, plus élevée que la croissance de la production. La Compagnie
entend conserver son avantage compétitif en maintenant ses coûts de
production sous les 5 $/b grâce à une forte discipline dans ses
opérations. Au premier trimestre 2026, la production d’hydrocarbures est
attendue au-dessus de 2,6 Mbep/j.
En ce début d’année, les marges de raffinage s’établissent autour de 5$/
b, dans un contexte de prix du brut volatil. La Compagnie prévoit de
bénéficier de l’amélioration de la disponibilité de certaines plateformes
qui ont sous-performé en 2025 et prévoit ainsi une augmentation du taux
d’utilisation des raffineries autour de 88% au premier trimestre 2026, en
l’absence de grands arrêts.
```

**[S6] TotalEnergies | pages 141, 142** (`TotalEnergies-2025-00698`)

```text
jusqu’au 28 février 2027.
(1) Convertis sur la base du taux de change moyen pour l’année 2025, tel que publié par la Banque centrale d’Iran.
TotalEnergies — Document d’enregistrement universel 2025 141
Risques et contrôle
Procédures de contrôle interne et de gestion des risques
3
TotalEnergies à l’ambassade d’Iran à Dakar située au Sénégal. Cette
activité a généré un chiffre d’affaires brut d’environ 2 210 (hors
taxes) euros et un bénéfice net d’environ 45 euros en 2025.
TotalEnergies Marketing Sénégal envisage de poursuivre cette activité
en 2026.
La part de IOC dans les charges opérationnelles aux termes du Bruce
Rhum Agreement a été payée à TEP UK en 2025 par RMC. En 2025, sur
la base de la participation de 1% de TEP UK dans le Joint venture du
champ de Bruce et des revenus tirés de l’accord sur le partage des flux
de trésorerie nets avec Serica, le chiffre d’affaires brut de TEP UK
provenant de la part de IOC UK dans le champ de Rhum au titre du
Bruce Rhum Agreement s’est établi à environ 380 000 livres sterling.
Cette somme a servi à compenser les charges opérationnelles sur le
champ de Bruce, ne générant ainsi aucun bénéfice net pour TEP UK.
TEP UK envisage de poursuivre cette activité en 2026.
En 2025, TotalEnergies Marketing Burkina, filiale détenue à 100%, a
arrêté de fournir des cartes carburants utilisables dans les stations-
service de TotalEnergies à l’ambassade d’Iran à Ouagadougou située au
Burkina Faso. TotalEnergies Marketing Burkina n’envisage pas de
reprendre cette activité en 2026.
Marques
```

**[S7] TotalEnergies | pages 124** (`TotalEnergies-2025-00602`)

```text
(a) TotalEnergies (dont TotalEnergies Contact), Access, Elf, Elan et AS24, y compris les stations-service détenues par des tiers et les stations-service en cours de conversion. La
Turquie est ici attachée au Moyen-Orient.
(b) Hors réseau AS24.
(c) Dont les îles de l’océan Indien.
2.6.4 Répartition des points de charge opérés et supervisés pour véhicules
électriques
(1) Services (restauration, lavage, commerces). Produits (lubrifiants, bitumes, gaz de pétrole liquéfié pour la cuisson...).
(2) La Compagnie a finalisé la cession de ses participations minoritaires dans la raffinerie Natref (National Petroleum Refiners of South Africa) et dans la raffinerie SIR (Société
Ivoirienne de Raffinage) respectivement en décembre 2024 et en juillet 2024.
124
TotalEnergies — Document d’enregistrement universel 2025
|(en kb/j)|2025|2024|2023|
|---|---|---|---|
|Europe|743|752|776|
|_France_|_398_|_401_|_410_|
|_Europe hors France_|_345_|_351_|_366_|
|Afrique|327|351|357|
|Moyen-Orient(b)|49|48|46|
|Asie-Pacifique(c)|89|108|111|
|Amériques|68|83|85|
|**Total**|**1 276**|**1 342**|**1 375**|
```

**[S8] TotalEnergies | pages 57** (`TotalEnergies-2025-00246`)

```text
d’investissement disciplinée ainsi qu’à une croissance anticipée du
free cash-flow(2) d’environ 10 milliards de dollars à l’horizon 2030 (par
rapport à 2024 à même environnement de prix), le Conseil
d’administration avait réaffirmé la priorité donnée à la garantie et à la
croissance du dividende au travers des cycles et avait confirmé un retour
à l’actionnaire de plus de 40% du cash-flow quel que soit le prix de
l’énergie. Le Conseil d’administration du 24 septembre avait aussi décidé
que le niveau des rachats d’actions au cours du quatrième trimestre
serait de 1,5 G$ pour un montant de 7,5 G$ sur l’année 2025 et que
sa guidance des rachats d’actions pour 2026 se situerait entre 0,75 G$ et
1,5 G$ par trimestre pour un prix du brut entre 60 et 70 $/b et un taux de
change autour de 1,20 $/€.
1.8.1.8 Sensibilités sur l’année 2026*
*
Sensibilités mises à jour une fois par an, à l’occasion de la publication des résultats du quatrième trimestre de l’année précédente. Les sensibilités indiquées sont des estimations
préparées sur la base de la vision actuelle de TotalEnergies de son portefeuille 2026. Les résultats réels peuvent varier significativement des estimations qui résulteraient de
l’application de ces sensibilités. L’impact de la sensibilité $/€ sur le résultat opérationnel net ajusté est attribuable pour l’essentiel au Raffinage-Chimie.
**
Environnement Brent à 60-70 $/b.
1.8.1.9 Indicateurs alternatifs de performance (Non-GAAP measures)
A. Eléments d’ajustement du résultat net (part TotalEnergies)
```

**[S9] TotalEnergies | pages 67, 68** (`TotalEnergies-2025-00307`)

```text
GNL de plus de 44 Mt sur l’année 2026, devrait compenser la baisse
attendue des prix du GNL et ainsi permettre au secteur de générer à
TotalEnergies — Document d’enregistrement universel 2025 67
Présentation de la Compagnie – Rapport intégré
Nos performances financières
1
Russie : Situation de la Compagnie au 27 mars 2026
La Compagnie présente dans l’encart ci-après un point sur la situation depuis l’invasion de l’Ukraine par la Russie le 24 février 2022 et l’impact sur
ses activités déployées en lien avec la Russie.
Principales activités de TotalEnergies en lien avec la Russie et principes d’action
Le 1er mars 2022, TotalEnergies a annoncé condamner l’agression militaire de la Russie envers l’Ukraine, approuver l’étendue et la force des
sanctions mises en place par l’Europe et mises en œuvre par la Compagnie quelles qu’en soient les conséquences sur la gestion de ses actifs, et
ne plus apporter de capital à de nouveaux projets en Russie.
Le 22 mars 2022, face à l’aggravation du conflit, TotalEnergies a réaffirmé sa condamnation la plus ferme de l’agression militaire de la Russie
contre l’Ukraine qui a des conséquences tragiques pour la population ukrainienne et menace la paix en Europe. Afin d’agir de manière
responsable, en tant qu’entreprise européenne et dans le respect de ses valeurs, la Société a défini des principes d’action clairs pour gérer ses
activités en relation avec la Russie :
– Assurer le strict respect des sanctions européennes, actuelles et futures, quelles que soient les conséquences pour la gestion de ses actifs en
```

**[S10] TotalEnergies | pages 496** (`TotalEnergies-2025-02515`)

```text
Récapitulatif des titres subordonnés à durée indéterminée de TotalEnergies SE :
Émissions des titres subordonnés à durée
indéterminée émis par TotalEnergies SE
Nominal résiduel en M€ au
496
TotalEnergies — Document d’enregistrement universel 2025
|Dividende 2025|Premier acompte|Deuxième acompte|Troisième acompte|Solde|
|---|---|---|---|---|
|Montant EUR (action Euronext)|0,85 €|0,85 €|0,85 €|0,85 €|
|Montant USD (action NYSE)|–|0,987785 $|Fixé le 16 avril 2026|Fixé le 15 juillet 2026|
|Date de fixation|29 avril 2025|23 juillet 2025|29 octobre 2025|10 février 2026|
|Date de détachement Euronext et NYSE|1er octobre 2025|31 décembre 2025|31 mars 2026|30 juin 2026|
|(à partir du 2e acompte)|||||
|Date de paiement Euronext|3 octobre 2025|5 janvier 2026|2 avril 2026|2 juillet 2026|
|Date de paiement NYSE|–|23 janvier 2026|23 avril 2026|22 juillet 2026|
|Émissions des titres subordonnés à durée indéterminée émis par TotalEnergies SE|Col2|Col3|Col4|Nominal résiduel en M€ au|Col6|
|---|---|---|---|---|---|
```

</details>

**Preuves de référence** (pages du PDF) :

- aucune : question sans réponse dans le corpus

### Correctness

- [ ] oui [ ] non — affirmation supplémentaire « En mars 2026, TotalEnergies s'est engagée à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Le document ne précise pas spécifiquement le prix du SP95. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « En mars 2026, TotalEnergies s'est engagée à plafonner le prix de l'essence à 1,99 €/l dans 1 830 stations-service de son réseau français. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le document ne précise pas spécifiquement le prix du SP95. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En mars 2026, afin de protéger ses clients face au choc pétrolier mondial observé depuis le début du conflit dans le Golfe, TotalEnergies a annoncé une nouvelle mesure, en place jusqu’à fin mars 2026, en s’engageant à plafonner le prix de l’essence à 1,99 €/l et celui du diesel à 2,09 €/l, dans 1 830 stations-service de son réseau français. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile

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

## 18. u-bnp-10 (abstention sur question avec réponse, BNP Paribas)

**Question** : Quel est le résultat avant impôt de Global Banking en 2025 et quelle est son évolution par rapport à 2024 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas les informations permettant de déterminer le résultat avant impôt de Global Banking en 2025 ni son évolution par rapport à 2024.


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

**[S2] BNP Paribas | pages 162** (`BNP_Paribas-2025-00672`)

```text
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

**[S3] BNP Paribas | pages 157, 158** (`BNP_Paribas-2025-00647`)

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

**[S4] BNP Paribas | pages 246** (`BNP_Paribas-2025-01006`)

```text
|Produit net dont Revenus<br>En millions d’euros bancaire d’intérêts(1)|Frais de gestion|Coût du risque(2)|Quote‑part du<br>résultat net des<br>Résultat sociétés mises en<br>d’exploitation équivalence|Autres éléments<br>hors exploitation|Exercice 2024<br>Résultat avant<br>impôt|
|---|---|---|---|---|---|
|Corporate & Institutional Banking<br>17 993|(10 731)|143|7 405<br>17|(4)|7 418|
|Global Banking<br>6 276<br>4 317|(2 921)|171|3 526<br>6||3 532|
|Global Markets<br>8 770|(5 649)|(28)|3 093<br>2|(1)|3 095|
|Securities Services<br>2 946<br>1 496|(2 161)||785<br>9|(3)|791|
|Commercial, Personal Banking &<br>Services<br>26 050|(15 912)|(3 201)|6 937<br>409|(298)|7 047|
|Banques Commerciales dans la<br>zone euro<br>13 202<br>8 008|(9 046)|(1 033)|3 124<br>80||3 205|
|Banque Commerciale en France<br>6 258<br>3 252<br>(3)|(4 420)|(670)|1 169|(2)|1 167|
```

**[S5] BNP Paribas | pages 186, 187** (`BNP_Paribas-2025-00763`)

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

**[S6] BNP Paribas | pages 197, 198** (`BNP_Paribas-2025-00803`)

```text
|Éléments exceptionnels (en M€) 2025|2024|
|---|---|
|Réévaluation de titres de participation (Global Markets, FICC)<br>-|78|
|Total Produit Net Bancaire (a)<br>-|78|
|Coûts de restructuration et coûts d’adaptation (« Autres Activités »)<br>-286|-230|
|Coûts de renforcement IT (« Autres Activités »)<br>-314|-341|
|Total Frais de gestion (b)<br>-600|-571|
|Reconsolidation des activités en Ukraine (« Autres Activités »)|226|
|Plus‑value de cession des activités de Personal Finance au Mexique (« Personal Finance »)|119|
|Réévaluation de titres de participation (« Assurance » et « BNL »)<br>238|-|
|Total Autres résultats hors exploitation (c)<br>238|345|
|Total des éléments exceptionnels (avant impôts) (a) + (b) +(c)<br>-362|-148|
|Total des éléments exceptionnels (après impôts)<br>-205|-17|
|Effets induits par la situation d’hyperinflation en Turquie(1)||
|Impact sur le RBE<br>+15|+33|
|Impact sur le résultat avant impôt<br>-312|-281|
|Impact sur le RNPG<br>-258|-249|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
```

**[S7] BNP Paribas | pages 160** (`BNP_Paribas-2025-00663`)

```text
|En millions d’euros 2025|2024|2025/2024|
|---|---|---|
|Produit net bancaire<br>681|629|+ 8,3 %|
|_incl. Revenus d’intérêts_<br>_582_|_530_|_+_ _9,7_ _%_|
|_incl. Commissions_<br>_99_|_98_|_+_ _1,0_ _%_|
|Frais de gestion<br>(323)|(304)|+ 6,0 %|
|Résultat brut d’exploitation<br>358|324|+ 10,5 %|
|Coût du risque & autres<br>(21)|(4)|n.s.|
|Résultat d’exploitation<br>337|320|+ 5,4 %|
|QP du résultat net des sociétés mises en équivalence<br>(1)|0|n.s.|
|Autres éléments hors exploitation<br>11|0|n.s.|
|Résultat avant impôt<br>348|320|+ 8,8 %|
|Résultat attribuable à la GIP<br>(10)|(9)|+ 17,3 %|
|Résultat avant impôt de BCEL<br>338|311|+ 8,5 %|
|Coefficient d’exploitation<br>47,4 %|48,4 %|- 1,1 pt|
|Fonds propres alloués_ (Md€, sur la période cumulée_ _; incluant 2/3 de la Banque Privée)_<br>1,2|1,0|+ 17,4 %|
```

**[S8] BNP Paribas | pages 187, 188** (`BNP_Paribas-2025-00767`)

```text
|En millions d’euros|2025|2024|
|---|---|---|
|Commercial, Personal Banking & Services (incluant 2/3 de la Banque Privée)|||
|Produit net bancaire|26 717|26 050|
|Frais de gestion|-16 053|-15 912|
|Résultat brut d’exploitation|10 663|10 137|
|Coût du risque et autres|-3 059|-3 201|
|Résultat d’exploitation|7 604|6 937|
|Quote‑part du résultat net des sociétés mises en équivalence|423|409|
|Autres éléments hors exploitation|-222|-298|
|Résultat avant impôt|7 805|7 047|
|Coefficient d’exploitation|60,1%|61,1%|
|Fonds propres alloués_ (Md€, sur la période cumulée)_|56,2|55,5|
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Indicateurs alternatifs de performance – Article 223‑1 du Règlement Général de l’AMF
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Incluant 100 % de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt.
Rappel sur la provision PEL/CEL : cette provision, prise en compte dans le Produit net bancaire de BCEF, tient compte du risque généré par les
Plans Épargne Logement (PEL) et Comptes Épargne Logement (CEL) pendant toute leur vie.
```

**[S9] LVMH | pages 394, 395** (`LVMH-2025-01623`)

```text
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Résultat avant impôt|16 698|18 115|21 625|
|Charge totale d’impôt|(5 476)|(5 157)|(5 673)|
|**Taux d’imposition effectif**|**32,8 %**|**28,5 %**|**26,2 %**|
|(en pourcentage du résultat avant impôt)|2025|2024|2023|
|---|---|---|---|
|**Taux d’imposition en France**|**25,8**|**25,8**|**25,8**|
|Changements de taux d’impôt<br>Effet de la surtaxe française<br>Différences entre les taux d’imposition étrangers et français|- <br>3,9<br>(0,8)|-<br>(1,2)|-<br>(2,0)|
|Résultats et reports déficitaires, et autres variations d’impôts différés|0,9|0,4|0,2|
|Différences entre les résultats consolidés et imposables,||||
|et résultats imposables à un taux réduit|1,5|1,9|0,5|
|Impôts de distribution(a)|1,5|1,5|1,8|
|**Taux d’imposition effectif du Groupe**|**32,8**|**28,5**|**26,2**|
États financiers
Annexe aux comptes consolidés
Le taux effectif d’imposition du Groupe est de 32,8 % en 2025,
```

**[S10] LVMH | pages 339** (`LVMH-2025-01362`)

```text
État global des gains et pertes consolidés
ÉTAT GLOBAL DES GAINS ET PERTES CONSOLIDÉS
337
Document d’enregistrement universel 2025
|(en millions d’euros)|Notes|2025|2024|2023|
|---|---|---|---|---|
|**Résultat net avant part des minoritaires**||**11 222**|**12 958**|**15 952**|
|Variation du montant des écarts de conversion||(3 489)|1 470|(1 091)|
|Montants transférés en résultat||6|(25)|(21)|
|Effets d’impôt||-|-|-|
||16.5, 18|**(3 483)**|**1 445**|**(1 112)**|
|Variation de valeur des couvertures de flux de trésorerie futurs en devises||789|11|477|
|Montants transférés en résultat||(298)|(230)|(523)|
|Effets d’impôt||(120)|50|13|
|||**371**|**(169)**|**(33)**|
|Variation de valeur des parts inefficaces des instruments|||||
|de couverture (dont coût des couvertures)||(62)|(357)|(237)|
|Montants transférés en résultat||194|253|362|
|Effets d’impôt||(32)|26|(29)|
|||**101**|**(78)**|**96**|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-10#1 : p156 : « …ion|3 096|3 526|- 12,2 %| |QP du résultat net des sociétés mises en équivalence|6|6|- 3,0 %| |Autres éléments hors exploitation|1|0|n.s.| |Résultat avant impôt|3 102|3 532|- 12,2 %| |Coefficient d’exploitation|46,8 %|46,5 %|+ 0,3 pt| |Fonds propres alloués_(Md€, sur la période cumulée)_|17,4|18,0|- 3,4 %|… »
- u-bnp-10#2 : p156 : « …ion|(2 919)|(2 921)|- 0,1 %| |Résultat brut d’exploitation|3 324|3 355|- 0,9 %| |Coût du risque & autres|(229)|171|n.s.| |Résultat d’exploitation|3 096|3 526|- 12,2 %| |QP du résultat net des sociétés mises en équivalence|6|6|- 3,0 %| |Autres éléments hors exploitation|1|0|n.s.| |Résultat avant impôt|3 102|3 532|- 12,2 %|… »

### Correctness

- [ ] oui [ ] non — [u-bnp-10#1] (requis) Résultat avant impôt de Global Banking de 3 102 millions d'euros — valeur : 3102 M€ — période : 2025 → **absent**, contexte : non — Les extraits fournis ne contiennent pas de ligne spécifique pour le résultat avant impôt de Global Banking en 2025.
- [ ] oui [ ] non — [u-bnp-10#2] (requis) En baisse de 12,2 % par rapport à 2024 — valeur : 12,2 % — période : 2025 vs 2024 → **absent**, contexte : non — L'information n'est pas présente dans les extraits fournis.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 19. u-lvmh-12 (abstention sur question avec réponse, LVMH)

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

## 20. u-saf-20 (abstention sur question avec réponse, Safran)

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

## 21. u-sch-18 (abstention sur question avec réponse, Schneider Electric)

**Question** : Comment expliquer l’écart entre l’EBITA ajusté et le résultat d’exploitation consolidé de Schneider Electric en 2025 ? Détailler les différents ajustements comptables.

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent pas le montant du résultat d'exploitation consolidé de Schneider Electric en 2025, ce qui ne permet pas d'expliquer l'écart avec l'EBITA ajusté ni de détailler les ajustements comptables menant du premier au second.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 494** (`Schneider_Electric-2025-02147`)

```text
EBITA ajusté (Earnings Before Interest, Taxes, Amortization of Purchase Accounting Intangibles) : Résultat d’exploitation avant amortissements et dépréciations des
incorporels issus d’acquisitions, avant dépréciations des goodwill, avant les autres produits et charges d’exploitation, et avant charges de restructuration.
** EBITA (Earnings Before Interest, Taxes and Amortization of Purchase Accounting Intangibles) : Résultat d’exploitation avant amortissements et dépréciations des
incorporels issus d’acquisitions, avant dépréciations des goodwill.
Autres éléments du résultat global
L’annexe fait partie intégrante des comptes consolidés.
494
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|(en millions d'euros à l'exception du résultat par action)|Note|2025|2024|
|---|---|---|---|
|**Chiffre d'affaires**|**3, 4**|**40 152**|**38 153**|
|Coûts des ventes||(23 257)|(21 885)|
|**Marge brute**||**16 895**|**16 268**|
|Recherche et développement|5|(1 365)|(1 308)|
|Frais généraux et commerciaux||(8 010)|(7 877)|
|**EBITA ajusté ***|**4**|**7 520**|**7 083**|
|Autres produits et charges d'exploitation|7|(77)|(87)|
|Charges de restructuration||(287)|(141)|
```

**[S2] Schneider Electric | pages 554** (`Schneider_Electric-2025-02416`)

```text
En 2025, les charges de restructuration augmentent à 287 millions d’euros contre 141 millions d’euros en 2024, et font suite aux initiatives
du Groupe pour réduire les coûts des fonctions supports.
EBITA et EBITA ajusté
L’EBITA (Earnings Before Interest, Taxes and Amortization of purchase accounting intangibles), est défini comme le résultat d’exploitation
avant amortissements et dépréciations des incorporels issus d’acquisitions et avant dépréciations des goodwill. L’EBITA ajusté (Earnings
Before Interest, Taxes, Amortization of purchase accounting intangibles) est défini comme l’EBITA avant les autres produits et charges
d’exploitation, et avant les charges de restructuration.
L’EBITA ajusté en 2025 s’élève à 7 520 millions d’euros, contre 7 083 millions d’euros en 2024, soit une croissance organique de 12,3 %.
tandis que la marge d’EBITA ajusté progresse de +50 points de base en organique pour s’établir à 18,7 % en raison d’une bonne maîtrise
des coûts discrétionnaires du Groupe, et malgré l’évolution défavorable de la marge brute. Les coûts des fonctions support (« SFC »)
diminuent en pourcentage du chiffre d’affaires de +80points de base pour s’établir à 23,3%.
L’EBITA augmente à 7 156 millions d’euros en 2025, contre 6 855 millions d’euros en 2024. En pourcentage du chiffre d’affaires, l’EBITA
diminue à 17,8 % en 2025 (contre 18,0 % en 2024).
EBITA ajusté par segment de reporting
```

**[S3] Schneider Electric | pages 21, 22** (`Schneider_Electric-2025-00056`)

```text
|**Impact des devises(2)**||**-482**|La variation des devises diminue l’EBITA ajusté de -482 millions d’euros,<br>soit environ -50points de base de la marge d’EBITA ajusté en 2025.|
|**Changements de périmètre**<br>**et autres effets**||**-145**|Les effets de changements de périmètre et autres effets sont de<br>-145 millions d’euros en 2025, les impacts nets liés aux changements de<br>périmètre représentant un effet favorable de +10 points de base sur la<br>marge d’EBITA ajusté. Les autres impacts incluent divers éléments<br>mineurs.|
|**EBITA ajusté 2025**|**7 520**|||
Rapport intégré
Résultat net en baisse de -2 %
Résultat net (part du Groupe)
(en millions d’euros)
Bénéfice par action
ajusté (en euros)
Dividende proposé par
actions (en euros)(1)
4 163 M€
8,59 €
4,20 €
dividende progressif pour
la 16e année consécutive
(1) Sous réserve de l’approbation des actionnaires le 7 mai 2026.
22
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|En millions d’euros|2024|2025|Commentaires|
|---|---|---|---|
|**EBITA ajusté**|**7** **083**|**7 520**||
```

**[S4] Schneider Electric | pages 552** (`Schneider_Electric-2025-02404`)

```text
EBITA ajusté (Earnings Before Interest, Taxes, Amortization of Purchase Accounting Intangibles) : Résultat d’exploitation avant amortissements et dépréciations des
incorporels issus d’acquisitions, avant dépréciations des goodwill, avant les autres produits et charges d’exploitation, et avant charges de restructuration.
** EBITA (Earnings Before Interest, Taxes and Amortization of Purchase Accounting Intangibles) : Résultat d’exploitation avant amortissements et dépréciations des
incorporels issus d’acquisitions, avant dépréciations des goodwill.
Chiffre d’affaires
Au 31 décembre 2025, le chiffre d’affaires consolidé de Schneider Electric s’élève à 40 152 millions d’euros sur l’exercice clos le 31
décembre 2025, en croissance organique de +8,9% et en hausse de +5,2% en données publiées. La croissance organique est portée par
la forte performance des offres Systèmes du Groupe, notamment sur les marchés finaux des centres de données et des infrastructures. Le
Groupe enregistre également une forte croissance des Services liés aux offres digitales ainsi qu’aux tendances de rénovation et de
modernisation. Les actifs logiciels agnostiques du Groupe poursuivent leur transition vers un modèle d’abonnement, impactant
mécaniquement la croissance organique comme attendu, tout en affichant une bonne dynamique sous-jacente. Les Produits contribuent
positivement à la croissance du chiffre d’affaires, avec une progression des ventes de produits de distribution électrique sur de nombreux
marchés finaux et segments, tandis que les ventes à destination du marché des bâtiments résidentiels reculent. La reprise progressive
```

**[S5] Schneider Electric | pages 18, 19** (`Schneider_Electric-2025-00040`)

```text
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
R A P P O R T S T R A T É G I Q U E
Points principaux de la performance financière
2025 est une année marquante, avec un chiffre d’affaires record, une croissance de la marge d’EBITA
ajusté malgré la volatilité, et une génération de cash-ﬂow libre à un niveau historiquement élevé. Ces
résultats reﬂètent une exécution solide, en particulier au second semestre.
Performance du chiffre d’affaires
L’impact des effets de change est de -4,1 %, principalement dû à
l’affaiblissement du dollar américain, de la roupie indienne et du
yuan chinois par rapport à l’euro. Les acquisitions nettes des
cessions ont un impact positif de +0,8 %, principalement lié aux
acquisitions de Planon et de Motivair, partiellement compensées
par quelques cessions mineures.
Chiffre d’affaires (en milliard d’euros)
40,2 Md€
Au 31 décembre 2025, le chiffre d’affaires consolidé de Schneider
Electric s’élève à 40 152 millions d’euros, en croissance organique
de +8,9 % et en hausse de +5,2 % en données publiées. La
croissance organique est portée par la forte performance des
offres Systèmes du Groupe, notamment sur les marchés finaux des
centres de données et des infrastructures. Le Groupe enregistre
également une forte croissance des Services liés aux offres
digitales ainsi qu’aux tendances de rénovation et de
modernisation. Les actifs logiciels agnostiques du Groupe
poursuivent leur transition vers un modèle d’abonnement,
impactant mécaniquement la croissance organique comme
attendu, tout en affichant une bonne dynamique sous-jacente. Les
```

**[S6] Schneider Electric | pages 22** (`Schneider_Electric-2025-00057`)

```text
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|En millions d’euros|2024|2025|Commentaires|
|---|---|---|---|
|**EBITA ajusté**|**7** **083**|**7 520**||
|Autres produits et charges<br>d’exploitation|(87)|(77)|Les autres produits et charges d’exploitation s’élèvent à -77 millions d’euros<br>en 2025, comprenant principalement des coûts de fusion & acquisition et<br>d’intégration ainsi que des provisions juridiques. L’exercice 2024 inclut des<br>éléments de nature similaire.|
|Charges de restructuration|(141)|(287)|Les charges de restructuration s’élèvent à -287 millions d’euros en 2025, soit<br>146 millions d’euros de plus qu’en 2024, en ligne avec les attentes définies<br>lors de la Journée Investisseurs 2025 du Groupe, afin de renforcer<br>l’excellence opérationnelle.|
|Amortissements et<br>dépréciations des<br>incorporels liés aux<br>acquisitions|(406)|(457)|L’amortissement et la dépréciation des actifs incorporels liés aux acquisitions<br>s’établissent à -457 millions d’euros en 2025, soit 51 millions d’euros de plus<br>qu’en 2024, en raison de l’amortissement des actifs incorporels associés aux<br>récentes acquisitions de Planon et Motivair ainsiqu’à la coentreprise eStar.|
```

**[S7] Schneider Electric | pages 582, 583** (`Schneider_Electric-2025-02509`)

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

**[S8] Schneider Electric | pages 18** (`Schneider_Electric-2025-00038`)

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

**[S9] Schneider Electric | pages 462** (`Schneider_Electric-2025-01995`)

```text
de 72,7 %, reﬂétant les niveaux en demi-teinte pour le chiffre d’affaires et l’EBITA ajusté, mais
aussi le bon niveau du ﬂux de trésorerie disponible atteint par Schneider Electric en 2025.
Atteinte détaillée de chaque critère :
• Croissance organique du chiffre d’affaires : le Groupe a enregistré une croissance
organique du chiffre d’affaires de +8,9 %, conforme à l’objectif communiqué au marché en
février de +7 % à +10 %, se traduisant par un taux de réalisation de ce critère de 19 % sur
une échelle de 0 % à 70 %.
• Progression de la marge d’EBITA ajusté (organique) : en 2025, le taux de marge d’EBITA
ajusté a connu une progression organique de +0,5 pt pour atteindre 18,7 %. Ce résultat
correspond au seuil minimal de l’objectif communiqué au marché en février, indiquant une
marge d’EBITA ajusté en hausse organique de +0,5 pt à +0,8 pt. Par conséquent, le taux de
réalisation de ce critère est égal à 0 %, sur une échelle de 0 % à 50 %.
• Génération de cash : le ﬂux de trésorerie disponible est ressorti à 4,6 milliards d’euros. Par
conséquent, le taux de génération de trésorerie était de 111 % en 2025, ce qui représentait
un taux de réalisation de 17,5 % sur ce critère, sur une échelle de 0 % à 20 %.
• Score de satisfaction net (NSS) : le Score de satisfaction net a progressé de 4,3 pts,
passant de 57,9 % en 2024 à 63 % en 2025 grâce à une progression exceptionnelle. Ce bon
résultat a conduit à un taux de réalisation de 16,5 % sur une échelle de 0 % à 20 %.
```

**[S10] Schneider Electric | pages 20** (`Schneider_Electric-2025-00046`)

```text
manufacturières (« discrete »), tandis que le marché des industries de
procédés continus (« process ») & hybrides reste faible. La France
recule globalement en raison de la faiblesse du marché des industries
manufacturières (« discrete ») et des logiciels.
Résultats Financiers Résumés
Marge d’EBITA ajusté
18,7 % +50 pb org. en 2025
Marge d’EBITA ajusté à 18,7 %, en hausse organique de
+50 pb, impactée par une baisse de la marge brute, compensée
par la réduction du ratio des coûts des fonctions support
(« SFC ») sur chiffre d’affaires.
La marge brute est en croissance organique de +7,6 % avec un
taux de marge brute en recul de -40 points de base en organique
pour s’établir à 42,1 % en 2025. Le Groupe réalise de forts niveaux
de productivité industrielle et enregistre une accélération des
actions sur les prix des Produits au quatrième trimestre. Toutefois,
cela ne compense pas pleinement les effets défavorables du mix
sur la marge brute, reﬂétant la croissance soutenue des Systèmes,
ainsi que l’impact de l’inﬂation du coût des matières premières,
incluant les droits de douane.
20
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
|Résultats Financiers Résumés en millions d’euros|2024|2025|Variation publiée|Variation organique|
|---|---|---|---|---|
|_en millions d’euros_|**2024**|**2025**|**Variation publiée**|**Variation organique**|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-sch-18#1 : p494 : « …rge brute**||**16 895**|**16 268**| |Recherche et développement|5|(1 365)|(1 308)| |Frais généraux et commerciaux||(8 010)|(7 877)| |**EBITA ajusté ***|**4**|**7 520**|**7 083**| |Autres produits et charges d'exploitation|7|(77)|(87)| |Charges de restructuration||(287)|(141)| |**EBITA ****||**7 156**|**6 855**| |Amortisseme… »
- u-sch-18#2 : p494 : « …|(1 365)|(1 308)| |Frais généraux et commerciaux||(8 010)|(7 877)| |**EBITA ajusté ***|**4**|**7 520**|**7 083**| |Autres produits et charges d'exploitation|7|(77)|(87)| |Charges de restructuration||(287)|(141)| |**EBITA ****||**7 156**|**6 855**| |Amortissements et dépréciations des incorporels liés aux acquisitions|6|(… » ; p507 : « …d'activités|20|110| |Coûts liés aux acquisitions, intégrations et séparations|(49)|(96)| |Autres|(53)|(107)| |**AUTRES PRODUITS ET CHARGES D'EXPLOITATION**|**(77)**|**(87)**| |(en millions d'euros)|2025|2024| |---|---|---| |Résultat de change, net|(47)|3| |Gains et (pertes) sur situation monétaire nette (IAS 29 Hyperinﬂ… »
- u-sch-18#3 : p494 : « …merciaux||(8 010)|(7 877)| |**EBITA ajusté ***|**4**|**7 520**|**7 083**| |Autres produits et charges d'exploitation|7|(77)|(87)| |Charges de restructuration||(287)|(141)| |**EBITA ****||**7 156**|**6 855**| |Amortissements et dépréciations des incorporels liés aux acquisitions|6|(457)|(406)| |**Résultat d'exploitation**|… »
- u-sch-18#4 : p494 : « …*EBITA ajusté ***|**4**|**7 520**|**7 083**| |Autres produits et charges d'exploitation|7|(77)|(87)| |Charges de restructuration||(287)|(141)| |**EBITA ****||**7 156**|**6 855**| |Amortissements et dépréciations des incorporels liés aux acquisitions|6|(457)|(406)| |**Résultat d'exploitation**||**6 699**|**6 449**| |Produits… »
- u-sch-18#5 : p494 : « …)|(87)| |Charges de restructuration||(287)|(141)| |**EBITA ****||**7 156**|**6 855**| |Amortissements et dépréciations des incorporels liés aux acquisitions|6|(457)|(406)| |**Résultat d'exploitation**||**6 699**|**6 449**| |Produits de trésorerie et d'équivalents de trésorerie||152|174| |Coût de l'endettement financier br… » ; p507 : « …généraux et commerciaux|(617)|(570)| |Dépréciations incluses dans les charges de restructuration|(19)|-| |Amortissements des incorporels liés aux acquisitions|(457)|(406)| |Dépréciations des incorporels liés aux acquisitions|-|-| |**CHARGES LIÉES AUX AMORTISSEMENTS ET AUX DÉPRÉCIATIONS**|**(1 688)**|**(1 566)**| |(en mill… »
- u-sch-18#6 : p494 : « …141)| |**EBITA ****||**7 156**|**6 855**| |Amortissements et dépréciations des incorporels liés aux acquisitions|6|(457)|(406)| |**Résultat d'exploitation**||**6 699**|**6 449**| |Produits de trésorerie et d'équivalents de trésorerie||152|174| |Coût de l'endettement financier brut||(473)|(435)| |**Coût de la dette financièr… »
- u-sch-18#7 : p494 : « …rge brute**||**16 895**|**16 268**| |Recherche et développement|5|(1 365)|(1 308)| |Frais généraux et commerciaux||(8 010)|(7 877)| |**EBITA ajusté ***|**4**|**7 520**|**7 083**| |Autres produits et charges d'exploitation|7|(77)|(87)| |Charges de restructuration||(287)|(141)| |**EBITA ****||**7 156**|**6 855**| |Amortisseme… » ; p494 : « …141)| |**EBITA ****||**7 156**|**6 855**| |Amortissements et dépréciations des incorporels liés aux acquisitions|6|(457)|(406)| |**Résultat d'exploitation**||**6 699**|**6 449**| |Produits de trésorerie et d'équivalents de trésorerie||152|174| |Coût de l'endettement financier brut||(473)|(435)| |**Coût de la dette financièr… »

### Correctness

- [ ] oui [ ] non — [u-sch-18#1] (requis) EBITA ajusté — valeur : 7520 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni les données.
- [ ] oui [ ] non — [u-sch-18#2] (requis) Autres produits et charges d'exploitation — valeur : -77 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni les données.
- [ ] oui [ ] non — [u-sch-18#3] (requis) Charges de restructuration — valeur : -287 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni les données.
- [ ] oui [ ] non — [u-sch-18#4] (optionnel) EBITA — valeur : 7156 M€ — période : 2025 → non jugé (compté absent)
- [ ] oui [ ] non — [u-sch-18#5] (requis) Amortissements et dépréciations des incorporels liés aux acquisitions — valeur : -457 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni les données.
- [ ] oui [ ] non — [u-sch-18#6] (requis) Résultat d'exploitation — valeur : 6699 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni les données.
- [ ] oui [ ] non — [u-sch-18#7] (optionnel) Écart total entre EBITA ajusté et résultat d'exploitation — calcul : a - b = 821 M€ avec a = 7520 M€ (EBITA ajusté), b = 6699 M€ (résultat d'exploitation) ; tolérance ±max(0.5 ; 1%) — période : 2025 → non jugé (compté absent)

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 22. u-bnp-20 (abstention sur question sans réponse, BNP Paribas)

**Question** : Quel pourcentage de votes favorables a été obtenu lors du vote sur le dividende 2025 à l'Assemblée générale du 12 mai 2026 ?

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent pas le pourcentage de votes favorables obtenu lors du vote sur le dividende 2025 à l'Assemblée générale (qui est prévue le 12 mai 2026 pour BNP Paribas, ou le 21 mai 2026 pour Safran, ou le 29 mai 2026 pour TotalEnergies).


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

**[S4] BNP Paribas | pages 29** (`BNP_Paribas-2025-00097`)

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

**[S5] BNP Paribas | pages 390** (`BNP_Paribas-2025-01694`)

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

**[S6] Schneider Electric | pages 607** (`Schneider_Electric-2025-02591`)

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

**[S7] Safran | pages 496** (`Safran-2025-01897`)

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

**[S8] BNP Paribas | pages 691** (`BNP_Paribas-2025-02995`)

```text
l’Assemblée Générale du 12 mai 2026, étant précisé qu’un acompte sur dividende de 2,59 euros par action a été mis en paiement le 30
septembre 2025.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
689
|2021|2022|2023|2024 2025|
|---|---|---|---|
|Situation financière en fin d’exercice||||
|a) Capital social_ (en euros)_<br>2 468 663 292|2 468 663 292|2 294 954 818|2 261 621 342<br>2 233 569 514|
|b) Nombre d’actions émises<br>1 234 331 646|1 234 331 646|1 147 477 409|1 130 810 671<br>1 116 784 757|
|c) Nombre d’obligations convertibles en actions<br>Néant|Néant|Néant|Néant<br>Néant|
|Résultat global des opérations effectives_ (en millions d’euros)_||||
|a) Chiffre d’affaires hors taxes<br>31 884|50 446|94 079|97 501<br>92 145|
|b) Bénéfice avant impôts, amortissements et provisions<br>7 769|11 129|11 207|11 498<br>12 615|
|c) Impôts sur les bénéfices<br>(716)|(943)|(683)|(639)<br>(1 452)|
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

## 23. lvmh-18 (abstention sur question sans réponse, LVMH)

**Question** : Quel est le prix moyen d'un sac Louis Vuitton en 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information sur le prix moyen d'un sac Louis Vuitton en 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 434, 435** (`LVMH-2025-01911`)

```text
|**Au 31 décembre 2025**<br>**979 649**<br>**567,4**|**20 500**<br>**12,9**|**1 000 149**<br>**580,3**|
|(en millions d’euros)|Col2|Col3|2025|2024|
|---|---|---|---|---|
||**Valeur brute**|**Dépréciations**|**Valeur nette**|**Valeur nette**|
|En voie d’annulation|177,2|-|177,2|-|
|**Titres immobilisés**|**177,2**|**- **|**177,2**|**-**|
|Plans d’attribution d’actions gratuites|567,4|-|567,4|589,1|
|Contrat de liquidité|12,9|-|12,9|12,6|
|**Valeurs mobilières de placement**|**580,3**|**- **|**580,3**|**601,7**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
13.2
Plans d’actions gratuites et assimilés
13.2.1
Caractéristiques générales des plans
exceptions, à une condition de présence et à des conditions de
performance. Ces dernières portent principalement sur l’atteinte
d’objectifs financiers, mais également pour partie d’objectifs
extra‑financiers et pour certains plans pour partie qualitatifs.
Attributions définitives
L’Assemblée générale du 18 avril 2024 a renouvelé l’autorisation
accordée au Conseil d’administration, pour une période de
```

**[S2] LVMH | pages 440, 441** (`LVMH-2025-01931`)

```text
|EUR 900 000 000 ; 2025|3,000 %|-|99,423 %|2032|900,0|17,7|917,7|
|EUR 700 000 000 ; 2024|3,125 %|-|99,513 %|2032|700,0|3,3|703,3|
|EUR 1 500 000 000 ; 2023|3,500 %|-|99,755 %|2033|1 500,0|16,7|1 516,7|
|EUR 650 000 000 ; 2024|3,500 %|-|99,314 %|2034|650,0|5,5|655,5|
|**Total**|||||**12 974,1**|**111,5**|**13 085,6**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
18.2
Analyse de la dette financière brute par échéance
La répartition de la dette financière brute par nature et selon son échéance, ainsi que les charges à payer rattachées, est présentée dans
le tableau ci‑après :
18.3
Covenants
Dans le cadre de certaines lignes de crédit, LVMH peut s’engager à respecter un ratio de dette financière nette sur capitaux propres
calculé sur les données consolidées. Au 31 décembre 2025, aucune ligne de crédit tirée ou non tirée n’est concernée par cette disposition.
18.4
Garanties et sûretés réelles
Au 31 décembre 2025, la dette financière ne fait l’objet d’aucune garantie ou sûreté réelle.
19. AUTRES DETTES
La répartition des autres dettes par nature et selon leur échéance, ainsi que les charges à payer rattachées, sont présentées dans le tableau
ci‑après :
20. EXPOSITION AUX RISQUES DE MARCHÉ
```

**[S3] LVMH | pages 475** (`LVMH-2025-02070`)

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

**[S4] LVMH | pages 433, 434** (`LVMH-2025-01903`)

```text
|(en millions d’euros)|Immobilisations<br>incorporelles|Immobilisations<br>corporelles|
|---|---|---|
|**Valeur nette des immobilisations au 31 décembre 2024**|**21,5**|**234,5**|
|Investissements|8,1|81,4|
|Cessions et mises hors service|(145,7)|-|
|Reprises sur amortissements|145,7|-|
|Dotations aux amortissements|(4,4)|(1,2)|
|**Valeur nette des immobilisations au 31 décembre 2025**|**25,2**|**314,7**|
|(en millions d’euros)<br>Valeur nette du portefeuille de participations au 31 décembre 2024<br>Augmentations|2025<br>47 352,7<br>462,2|
|---|---|
|Diminutions|(281,9)|
|Reprises de dépréciations|33,9|
|Dotations aux dépréciations|(903,3)|
|**Valeur nette du portefeuille de participations au 31 décembre 2025**|**46 663,6**|
États financiers
Annexe aux comptes de la société LVMH Moët Hennessy Louis Vuitton
13. ACTIONS LVMH ET ASSIMILÉS
13.1
Actions LVMH
La valeur du portefeuille au 31 décembre 2025, répartie en fonction de l’affectation des titres détenus, s’analyse de la façon suivante :
Un programme de rachat d’actions d’un montant maximum de 1 milliard d’euros a été mis en œuvre en février 2025 et a pris fin en
```

**[S5] LVMH | pages 430, 431** (`LVMH-2025-01893`)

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

**[S6] LVMH | pages 327, 328** (`LVMH-2025-01335`)

```text
produits, ainsi que le coût des opérations de relations publiques
et de promotion, et des équipes de marketing responsables de
l’ensemble de ces activités.
5.2
Frais de recherche et développement
En matière de recherche et développement, les investissements
sur les trois derniers exercices ont été les suivants :
Ces montants couvrent principalement les dépenses de recherche
scientifique et de développement des produits de soins et de
maquillage dans l’activité Parfums et Cosmétiques.
325
Document d’enregistrement universel 2025
|Dépenses de communication<br>et promotion :|2025|2024|2023|
|---|---|---|---|
|—	 en millions d’euros|9 214|9 762|10 221|
|—	 en % des ventes|11,4|11,5|11,9|
|(en millions d’euros)|2025|2024|2023|
|---|---|---|---|
|Frais de recherche et développement|200|205|202|
Commentaires sur les résultats et la situation financière de l’exercice
Le Groupe – Principaux établissements et propriétés foncières
5.3
Investissements industriels et dans les réseaux de distribution
Les investissements d’exploitation concernent l’amélioration et
le développement des réseaux de distribution ainsi que la mise
en œuvre des moyens de production adéquats.
À l’instar des enseignes de la Distribution sélective qui gèrent
directement l’ensemble de leurs points de vente, Louis Vuitton
assure la distribution de ses produits exclusivement dans ses
boutiques. La commercialisation des produits des autres marques
du Groupe est assurée par des agents, grossistes ou distributeurs
pour les activités de gros, ainsi que par un réseau de boutiques
en propre ou de franchises pour les activités de vente au détail.
Les acquisitions d’immobilisations corporelles et incorporelles
```

**[S7] LVMH | pages 422, 423** (`LVMH-2025-01866`)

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

**[S8] LVMH | pages 401** (`LVMH-2025-01654`)

```text
(ci‑après « Moët Hennessy ») détiennent les participations Vins et
Spiritueux du groupe LVMH, à l’exception de Château d’Yquem,
de Château Cheval Blanc, du Domaine du Clos des Lambrays, de
Colgin Cellars et de certains vignobles champenois. Le groupe
Diageo détient une participation de 34 % dans Moët Hennessy.
Lors de la prise de participation, en 1994, a été établie une
convention entre Diageo et LVMH ayant pour objet la répartition
En application de cette convention, Moët Hennessy a supporté
10 % des frais communs en 2025 (10 % en 2024 et 11 % 2023), et a
refacturé à ce titre à LVMH SE les frais excédentaires encourus.
Après refacturation, le montant des frais communs supporté par
Moët Hennessy s’élève à 21 millions d’euros en 2025 (35 millions
d’euros en 2024, 30 millions d’euros en 2023).
33.3
Relations avec la Fondation Louis Vuitton
corporelles » et sont amorties depuis l’ouverture du musée,
soit depuis 2014, sur la durée résiduelle de la convention
d’occupation du domaine public octroyée par la Ville de Paris.
La Fondation Louis Vuitton a ouvert en 2014 un musée d’art
moderne et contemporain à Paris. Le groupe LVMH finance la
Fondation dans le cadre de ses actions de mécénat. Les contri­
butions nettes correspondantes figurent en « Immobilisations
33.4
Organes de Direction
La rémunération globale des membres du Comité exécutif et du Conseil d’administration, au titre de leurs fonctions dans le Groupe,
s’analyse de la façon suivante :
```

**[S9] LVMH | pages 331, 332, 333, 334** (`LVMH-2025-01350`)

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

**[S10] LVMH | pages 334, 335** (`LVMH-2025-01353`)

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

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous connaître le résultat net part du Groupe pour l'exercice 2026 ?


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

## 25. u-lvmh-16 (clarification justifiée, LVMH)

**Question** : Comment expliquer l'augmentation du cash flow disponible d'exploitation en 2025 malgré la diminution du résultat opérationnel courant ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous savoir comment expliquer l'augmentation du cash flow disponible d'exploitation en 2025 malgré la diminution du résultat opérationnel courant ?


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

**[S2] TotalEnergies | pages 62** (`TotalEnergies-2025-00272`)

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

**[S3] Schneider Electric | pages 23** (`Schneider_Electric-2025-00061`)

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

**[S4] LVMH | pages 4, 5** (`LVMH-2025-00008`)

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

**[S5] Safran | pages 75** (`Safran-2025-00249`)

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

**[S6] Safran | pages 72** (`Safran-2025-00236`)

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

**[S7] TotalEnergies | pages 62** (`TotalEnergies-2025-00271`)

```text
62
TotalEnergies — Document d’enregistrement universel 2025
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

**[S8] Safran | pages 16** (`Safran-2025-00026`)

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

**[S9] TotalEnergies | pages 62** (`TotalEnergies-2025-00274`)

```text
|(en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|**Flux de trésorerie d’exploitation ( a )**|**5 173**|**5 185**|**8 442**|
|Diminution (augmentation) du besoin en fonds de roulement ( b )*|522|285|1 151|
|Effet de stock ( c )|–|–|–|
|Plus-value de cession de projets renouvelables ( d )|–|–|–|
|Remboursement organique de prêts SME ( e )|47|3|2|
|**Marge brute d’autofinancement (CFFO) ( f = a - b - c + d + e )**|**4 698**|**4 903**|**7 293**|
|(en millions de dollars)|2025|2024|2023|
|---|---|---|---|
|**Flux de trésorerie d’exploitation ( a )**|**2 374**|**2 972**|**3 573**|
|Diminution (augmentation) du besoin en fonds de roulement ( b )*|166|434|1 529|
|Effet de stock ( c )|–|–|–|
|Plus-value de cession de projets renouvelables ( d )|292|–|81|
|Remboursement organique de prêt|58|17|27|
|**Marge brute d’autofinancement (CFFO) ( f = a - b - c + d + e )**|**2 558**|**2 555**|**2 152**|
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

## 26. u-saf-05 (clarification justifiée, Safran)

**Question** : Quel est le montant du dividende par action proposé au titre de l'exercice 2025 et quelle est sa date de mise en paiement prévue ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous connaître le montant du dividende par action et la date de mise en paiement au titre de l'exercice 2025 ?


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

**[S2] Schneider Electric | pages 606** (`Schneider_Electric-2025-02587`)

```text
L’activité et les résultats de cet exercice vous sont présentés et commentés dans le Document d’Enregistrement Universel 2025 et
dans la Brochure de convocation disponibles sur le site internet de la Société.
Au titre de la 3ème résolution, nous vous proposons ensuite de distribuer un dividende de 4,20 euros par action, représentant
un taux de distribution de 49 % du résultat net ajusté part du Groupe et un montant total de distribution estimé à
2 361 340 564,80 euros(1). Les actions auto-détenues par la Société au jour du paiement du dividende ne percevront pas de
dividende. Ce dividende serait prélevé sur le bénéfice distribuable qui s’élève à 2 944 031 326,28 euros. Le dividende proposé fait
partie intégrante de la politique de rémunération à long terme des actionnaires. Il représente une augmentation de 8 % par rapport à
l’exercice précédent.
La distribution serait versée selon le calendrier suivant :
• Détachement du coupon :
11 mai 2026
• Date d’arrêté des positions :
12 mai 2026
• Date de mise en paiement du dividende :
13 mai 2026
Sur le plan fiscal, il est précisé que le dividende de 4,20 euros par action est soumis au régime de taxation suivant :
• Traitement fiscal des dividendes payés aux bénéficiaires résidents fiscaux français
Pour les personnes physiques bénéficiaires domiciliées en France, le dividende fait l’objet, au moment du versement, de
prélèvements sociaux de 18,6 %, et, en principe, d’un prélèvement forfaitaire non libératoire de 12,8 %. Ces prélèvements sont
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

**[S4] LVMH | pages 336, 337** (`LVMH-2025-01358`)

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

**[S5] BNP Paribas | pages 304, 305** (`BNP_Paribas-2025-01300`)

```text
|Exercice 2025<br>Résultat net pour le calcul du résultat de base et du résultat dilué par action (en millions d’euros)(1) 11 520|Exercice 2024<br>10 843|
|---|---|
|Nombre moyen pondéré d’actions ordinaires en circulation au cours de l’exercice<br>1 119 493 901|1 133 302 357|
|Effet des actions ordinaires potentiellement dilutives<br>-|-|
|Nombre moyen pondéré d’actions ordinaires pour le calcul du résultat dilué par action<br>1 119 493 901|1 133 302 357|
|Résultat de base par action ordinaire_ (en euros)_<br>10,29|9,57|
|Résultat dilué par action ordinaire_ (en euros)_<br>10,29|9,57|
ÉTATS FINANCIERS CONSOLIDÉS AU 31 DÉCEMBRE 2025
Notes annexes aux états financiers
au titre du résultat de l’exercice 2025, portant ainsi le montant total
de dividende unitaire au titre de l’exercice 2025 à   5,16   euros
(contre 4,79 euros au titre de l’exercice 2024).
Le Conseil d’administration du 23 juillet 2025 a décidé le versement
d’un acompte sur dividendes en septembre 2025, correspondant à
50 % du bénéfice net par action au 30 juin 2025, soit 2,59 euros par
action.
Le montant de la distribution proposée en numéraire s’élèvera ainsi
au total à   5   761   millions d’euros, contre 5   413   millions d’euros
distribués au titre de 2024.
Le montant de la distribution en numéraire s’est élevé à 2 891
```

**[S6] Schneider Electric | pages 607** (`Schneider_Electric-2025-02591`)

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

**[S7] BNP Paribas | pages 29** (`BNP_Paribas-2025-00097`)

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

**[S8] Safran | pages 77, 78** (`Safran-2025-00256`)

```text
résultat de l’exercice 2025 pour 2  465  millions d’euros, de la
distribution de dividendes effectués en 2025 pour un montant
La variation des dettes financières intègre le remboursement
d’OCEANE (cf. § 3.3 note 14 et § 6.2.3.2).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
75
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
Commentaires sur les comptes sociaux
1.7.3
Proposition d’affectation du résultat 2025
Le Conseil d’administration  décide de proposer à l’assemblée générale d’affecter le bénéfice distribuable de l’exercice 2025 de la
manière suivante :
(1)
Incluant le dividende au titre de l'exercice 2024 afférent aux actions de la Société détenues par la Société à la date de mise en paiement de ce dividende, soit
12 592 965,80 euros.
Proposition d’affectation :
(1)
Sur la base du capital de 83 668 925,20 euros au 31 décembre 2025, divisé en 418 344 626 actions, soit 3,35 € par action. Ce montant et celui du report à
nouveau seront ajustés pour prendre en compte la création d’actions nouvelles donnant droit au dividende au plus tard à la date d’arrêté des positions
donnant droit au dividende (provenant d’exercice d’options de souscription d’actions) et le nombre d’actions auto-détenues à la date d’arrêté des positions
donnant droit au dividende.
Les dividendes distribués au titre des trois exercices précédents ont été les suivants :
(1)
```

**[S9] Schneider Electric | pages 522** (`Schneider_Electric-2025-02282`)

```text
Le dividende proposé à l’Assemblée Générale du 7 mai 2026 au titre de l’exercice 2025 s’élève à 4,20 euros par action. Au 31 décembre
2025, le montant des réserves distribuables de Schneider Electric SE s’élève à 2 802 millions d’euros (4 183 millions d’euros au 31
décembre 2024), hors résultat net de l’exercice.
20.4 – Paiements fondés sur des actions
Principes comptables
Le Groupe attribue des actions de performance aux dirigeants
et à certains salariés.
Le nombre d’instruments de capitaux propres attribués peut
être ajusté pendant la période d’acquisition des droits afin de
reﬂéter la meilleure estimation du Groupe quant à la réalisation
des conditions d’acquisition autres que des conditions
de marché.
Les charges sur les paiements fondés sur des actions sont
comptabilisées en contrepartie d’une augmentation des
capitaux propres, de manière linéaire sur la période
d’acquisition des droits, généralement de trois ans.
Ces instruments de capitaux propres sont évalués à leur juste
valeur à la date d’attribution, sur la base du cours de marché
ajusté du rendement attendu des dividendes sur la période
d’acquisition des droits et ajusté au regard de la réalisation
des conditions de marché.
Le Groupe utilise la méthode de Monte Carlo pour estimer la
réalisation des conditions d'acquisition de marché liée au
Total Shareholder Return (TSR).
Renseignements relatifs aux plans d’actions de performance en cours
Les plans d’actions de performance répondent aux règles suivantes :
• Taux d’amélioration du résultat net par action ajusté ;
• Indice Schneider Sustainability External and Relative Index (« SSERI ») (jusqu’en 2023) ou Objectifs de réduction des émissions carbone
(depuis 2024) ;
```

**[S10] BNP Paribas | pages 305** (`BNP_Paribas-2025-01301`)

```text
action.
Le montant de la distribution proposée en numéraire s’élèvera ainsi
au total à   5   761   millions d’euros, contre 5   413   millions d’euros
distribués au titre de 2024.
Le montant de la distribution en numéraire s’est élevé à 2 891
millions d’euros au 30 septembre 2025, date de versement de
l’acompte.
Le Conseil d’administration proposera à l’Assemblée Générale du
12 mai 2026 un dividende complémentaire par action de 2,57 euros
Le retour à l’actionnaire est porté à 60 % du résultat de l’exercice
2025 incluant le programme de rachat d’actions de 1 150 millions
d’euros réalisé au cours du quatrième trimestre 2025.
8.b
INTÉRÊTS MINORITAIRES
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
303
|En millions d’euros<br>Situation au 31 décembre 2023|Variations d’actifs et<br>passifs comptabilisées<br>directement en capitaux<br>propres ne pouvant être<br>Capital et réserves reclassées en résultat<br>4 974 16|Variations d’actifs et<br>passifs comptabilisées<br>directement en capitaux<br>propres pouvant être Intérêts<br>reclassées en résultat minoritaires<br>135 5 125|
|---|---|---|
|Affectation du résultat de l’exercice 2023|(364)|(364)|
|Augmentations de capital et émissions|5|5|
|Rémunération des Titres Super Subordonnés à Durée Indéterminée<br>(TSSDI)|(8)|(8)|
```

</details>

**Preuves de référence** (pages du PDF) :

- u-saf-05#1 : p498 : « …la Société détenues par la Société à la date de mise en paiement de ce dividende, soit 12 592 965,80 euros. En conséquence, elle fixe le dividende distribué à 3,35 euros par action. Le dividende sera mis en paiement le 28 mai 2026, étant précisé que la date d’arrêté des positions sera le 27 mai 2026 et que le dividende… »
- u-saf-05#2 : p498 : « …ce dividende, soit 12 592 965,80 euros. En conséquence, elle fixe le dividende distribué à 3,35 euros par action. Le dividende sera mis en paiement le 28 mai 2026, étant précisé que la date d’arrêté des positions sera le 27 mai 2026 et que le dividende sera détaché de l’action le 26 mai 2026. L’assemblée générale décide… »

### Correctness

- [ ] oui [ ] non — [u-saf-05#1] (requis) Dividende de 3,35 € par action — valeur : 3,35 €/action — période : au titre de 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions.
- [ ] oui [ ] non — [u-saf-05#2] (requis) Mise en paiement le 28 mai 2026 — valeur : 2026 date — période : 28 mai 2026 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé des précisions.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 27. u-bnp-18 (clarification non justifiée, BNP Paribas)

**Question** : Comment le ratio CET1 a-t-il évolué entre décembre 2024 et décembre 2025, puis entre septembre 2025 et décembre 2025 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise ; la réponse ne porterait que sur BNP Paribas. De quelle entreprise parlez-vous ?


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 349, 350** (`BNP_Paribas-2025-01519`)

```text
Un Comité, présidé par la Directrice Financière adjointe, examine le chapitre 5 et vérifie que les contrôles ont été effectués et que les exigences
règlementaires en termes de publication sont respectées, y compris les dispositions prévues à l’article 432 du Règlement CRR relatives aux
informations non significatives, sensibles et confidentielles.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
347
RISQUES ET ADÉQUATION DES FONDS PROPRES - PILIER 3
Synthèse des risques annuels
5.1
Synthèse des risques annuels
CHIFFRES CLÉS
RATIOS RÈGLEMENTAIRES
Évolution de la solvabilité du Groupe
De manière générale, ces évolutions réglementaires se traduisent par
une hausse du montant des actifs pondérés notamment au titre du
risque opérationnel, sujet à l’application d’une méthode standard
unique.
(1)
Le Groupe a une structure financière solide. Le ratio CET1 s’élève à
12,6 %
au 31 décembre 2025, en baisse de 30 points de base par
rapport au 31 décembre 2024, avec notamment :
■
Les données publiées ci‑après au titre du Pilier 3 sont présentées après
application des mesures transitoires (« phased‑in »), sauf mentions
contraires indiquées spécifiquement. Pour faciliter la lecture, une
mention « [Phased‑in] » est également indiquée dans l’intitulé de la
section correspondante.
la génération organique de capital (+ 140 pb) : intégration du
résultat de 2025 et croissance organique nette de l’optimisation
des actifs pondérés liée à la mise en place de programmes de
titrisation et d’assurance‑crédit ;
Outre la détermination de l’output floor, les mesures transitoires
```

**[S2] BNP Paribas | pages 182, 183** (`BNP_Paribas-2025-00744`)

```text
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
Notre trajectoire est supportée
par une forte croissance de nos
revenus et une amélioration
signiﬁcative du coefﬁcient
d’exploitation.
La distribution de l’excédent de
ratio CET1 au-delà de 13 % sera
déterminée annuellement à
partir de 2027.
Nous engageons par ailleurs
un programme structurel de
transformation des activités
supports.
INFORMATIONS SUR LES TENDANCES
Les informations sur les tendances (Conditions macroéconomiques et Législations et règlementations applicables aux institutions financières)
sont décrites dans la partie relative aux Risques principaux et émergents de l’année du chapitre Risques et adéquation des fonds propres.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
180
ACTIVITÉS ET ÉLÉMENTS DE L’ANNÉE 2025
Structure financière
3.8
Structure financière
(1)
(2)
Le ratio de levier
s’élève à 4,5 % au 31 décembre 2025.
(3)
Le ratio «   Common Equity Tier   1
» s’élève à 12,6   % au
31 décembre 2025, très supérieur aux exigences SREP (10,52 %) et
en hausse de + 10 points de base par rapport au 30 septembre 2025.
(4)
Au 31 décembre 2025, le Liquidity Coverage Ratio
(fin de période)
s’établit à 134   %, les actifs liquides de haute qualité (HQLA) à
379   milliards d’euros et la réserve de liquidité disponible
instantanément
à 475 milliards d’euros.
```

**[S3] BNP Paribas | pages 401** (`BNP_Paribas-2025-01740`)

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

**[S4] BNP Paribas | pages 350** (`BNP_Paribas-2025-01520`)

```text
résultat de 2025 et croissance organique nette de l’optimisation
des actifs pondérés liée à la mise en place de programmes de
titrisation et d’assurance‑crédit ;
Outre la détermination de l’output floor, les mesures transitoires
relatives aux différents paramètres de détermination des actifs
pondérés correspondent principalement :
la prise en compte d’un taux de distribution de 60 % du résultat
de 2025 (- 90 pb) ;
■
aux dispositions de l’article 495 du Règlement CRR, à savoir :
■
■
er
■
un effet périmètre, principalement lié à l’acquisition des entités
d’AXA Investment Managers, consolidées à compter du 1 juillet
2025 (- 40 pb) ;
■
er
la prise en compte de taux de perte en cas de défaut (LGD)
planchers applicables aux expositions de financement
spécialisé traitées selon l’approche fondée sur les notations
internes ;
er
l’application de la règlementation CRR3 depuis le 1 janvier
2025 (- 40 pb en vision phasée) hors impact des normes FRTB
applicables uniquement au 1 janvier 2027.
■
l’application d’une pondération de risque de 80 % au titre des
expositions de financement spécialisé d’objets ;
Le ratio CET1 du Groupe est supérieur à l’exigence règlementaire en
vigueur au 31 décembre 2025 de 10,52 %.
■
l’ajout d’un coefficient pour la détermination de la valeur
exposée au risque d’un engagement annulable sous
condition ;
aux dispositions de l’article 465 du Règlement CRR, à savoir :
■
■
Le ratio de levier s’établit à 4,5 % au 31 décembre 2025, en baisse de
```

**[S5] BNP Paribas | pages 407** (`BNP_Paribas-2025-01767`)

```text
et à un seuil de restriction applicable aux distributions sur la
base du ratio de levier. Cette distance au seuil au‑dessus du
minimum requis («   MMD‑L   ») est calculée par rapport aux
exigences de fonds propres (voir paragraphe Exigences globales
de fonds propres).
(1)
depuis le 1  janvier 2024, l’exigence de ratio de levier s’établit
à 3,85 %, incluant un P2R de 0,10 %.
■
er
Procédures utilisées pour gérer le risque de levier
excessif
Le suivi du ratio de levier est réalisé dans le cadre des
responsabilités du Comité capital telles que décrites dans la partie
Gestion du capital ci‑après.
Suivant la déclaration de l’Eurogroupe de juin 2022
qui appelait
une révision ciblée du cadre de gestion de crise et de garantie des
dépôts (DRRB, RMRU et Deposit Guarantee Scheme Directive -
DGSD), la Commission a publié une proposition le 18 avril 2023. Le
trilogue a débuté en décembre 2024 et a abouti en novembre 2025.
La publication des textes est attendue pour le premier semestre
2026 et ils seront applicables 24 mois plus tard, après transposition
par les états membres. Le Groupe n’anticipe pas d’impact significatif
de cette réforme qui vise essentiellement à ouvrir la résolution aux
établissements de taille plus modeste dont la mise en liquidation
pourrait générer des problèmes d’instabilité financière.
Evolution du ratio de levier au cours de la période
Le ratio de levier s’élève à 4,48   % au 31   décembre 2025, contre
4,62 % au 31 décembre 2024. Il est supérieur à l’exigence de levier
de 3,85 % applicable.
```

**[S6] BNP Paribas | pages 67, 68** (`BNP_Paribas-2025-00272`)

```text
les hypothèses économiques utilisées pour son élaboration ;
■
■
■
a examiné et approuvé les réponses aux questions écrites des
actionnaires dans le cadre de l’Assemblée Générale des
actionnaires du 13 mai 2025 ;
a pris acte de la révision à la hausse de l’objectif de ratio CET1
(13   % à l’horizon   2027), reposant sur l’effet combiné de
l’amélioration de la profitabilité du Groupe et son impact positif
sur la génération organique de capital, la croissance modérée
des actifs pondérés et l’accélération des cessions d’actifs non
stratégiques, ainsi que de la confirmation d’un ROTE à 13   %
en 2028.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
65
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
■
Les représentants du MSU et de l’ACPR ont participé aux séances du
Conseil d’administration du 25 mars 2025 et du 16 décembre 2025,
au cours desquelles ils ont présenté leurs priorités en termes de
supervision et échangé avec les administrateurs.
a examiné l’évolution des actifs pondérés. À cette occasion, il a
été régulièrement informé du montant d’actifs pondérés
supplémentaires imposé par le superviseur et des impacts sur
le ratio de solvabilité, ainsi que des impacts de la mise en
œuvre de CRR3 ;
a pris connaissance chaque trimestre de l’évolution des revenus
et du coefficient d’exploitation par métier ;
■
a examiné les provisions pour litiges ;
■
a examiné les écarts d’acquisition ;
■
Le Conseil d’administration s’est réuni le 15 décembre 2025 pour un
```

**[S7] Schneider Electric | pages 214, 215** (`Schneider_Electric-2025-00815`)

```text
|Indicateurs de rémunération|2025|2024|
|---|---|---|
|Écart salarial entre les genres – Non<br>ajusté|20,2 %|22,1 %|
|Écart salarial entre les genres – Ajusté|2,5 %|2,0 %|
|Ratio de rémunération|111|95|
É T A T S D E D U R A B I L I T É
E S R S S 1
Ratio de rémunération
Le ratio de la rémunération annuelle totale mesure le rapport entre
la rémunération la plus élevée et la rémunération médiane des
salariés.
I R
I R
C H 1
La légère variation du ratio annuel de rémunération totale entre
2024 (95) et 2025 (111) résulte d’une transition au sein de l’équipe
dirigeante intervenue fin 2024. En raison de ce changement, la
rémunération du poste le mieux rémunéré reﬂétait, de janvier à
octobre 2024, la rémunération liée à une première fonction, puis,
de novembre à décembre, celle d’une autre fonction, plus élevée
en termes de rémunération. En 2025, en revanche, la rémunération
sur l’ensemble de l’année correspondait au poste le mieux
rémunéré, ce qui explique l’évolution du ratio d’une année sur
l’autre.
2.2.3.1.5 Formation et développement
des compétences
Impacts, risques et opportunités
Formation et développement des compétences
• Une politique de gestion des carrières (Career Moves Policy)
actualisée, qui définit des normes et une gouvernance claires en
matière de mobilité interne, renforce la transparence des
critères clés et des lignes directrices décisionnelles, érige les
compétences en facteur principal et accroît l’autonomie des
```

**[S8] BNP Paribas | pages 350** (`BNP_Paribas-2025-01521`)

```text
l’ajout d’un coefficient pour la détermination de la valeur
exposée au risque d’un engagement annulable sous
condition ;
aux dispositions de l’article 465 du Règlement CRR, à savoir :
■
■
Le ratio de levier s’établit à 4,5 % au 31 décembre 2025, en baisse de
10 points de base par rapport au 31 décembre 2024, en lien avec la
croissance des expositions de levier. Il est supérieur à l’exigence
règlementaire du ratio de levier de 3,85   % en vigueur au 31
décembre 2025.
Au 31 décembre 2025, les ratios TLAC et MREL du Groupe sont
au‑dessus des exigences minimales (voir les parties TLAC et MREL de
la section 5.2 Gestion des risques et adéquation des fonds propres).
l’application d’une pondération de risque de 65 % aux
expositions sur des entreprises pour lesquelles il n’existe pas
d’évaluation de crédit établie par un organisme externe
d’évaluation de crédit (OEEC) désigné et pour autant que
l’estimation de la probabilité de défaut (PD) de ces débiteurs
n’excède pas 0,5 % ;
■
L’évolution de ces ratios illustre la capacité d’adaptation continue du
Groupe et la très bonne solidité de sa structure financière.
Ratios règlementaires clés
er
l’application d’une pondération de risque de 10 % sur la
partie de l’exposition garantie par une hypothèque sur un
bien immobilier résidentiel, jusqu’à 55 % de la valeur du bien,
et de 45 % sur toute partie résiduelle de l’exposition, jusqu’à
80 % de la valeur du bien ;
■
l’application d’un facteur « p » réduit aux positions de
```

**[S9] BNP Paribas | pages 365** (`BNP_Paribas-2025-01598`)

```text
la création d’une nouvelle autorité européenne de lutte contre
le blanchiment de capitaux et le financement du terrorisme qui
a débuté ses activités en juillet 2025), susceptibles d’augmenter
les coûts de mise en conformité pour le Groupe BNP Paribas ;
■
er
nouveaux textes sont entrés en vigueur en juillet 2024   ; les
nouvelles dispositions du Règlement CRR sont par ailleurs
entrées en vigueur au 1
janvier 2025   ; bien que le Groupe
présente dorénavant un ratio CET1 phased‑in (qui exclut l’effet
de l’application des standards de la revue fondamentale du
portefeuille de négociation (FRTB) de Bâle III pour le calcul par
les banques de l’Union européenne de leurs besoins en fonds
propres pour le risque de marché, qui a été reportée au
1  janvier 2027), le ratio CET1 du Groupe BNP Paribas pourrait
encore diminuer à mesure que les exigences seront mises en
œuvre tout au long de la période de phased‑in ;
■
le renforcement des exigences en matière de règles de
gouvernance et de bonne conduite et la limitation et
l’imposition accrue des rémunérations de certains salariés
au‑delà de certains niveaux, ainsi que la mise en place d’un
devoir général de vigilance issu de la Corporate Sustainability
Due Diligence Directive (telle que modifiée ou supplémentée à
tout moment, la « CS3D »), applicable en 2028 pour les plus
grandes entreprises et en 2029 pour les autres entreprises
entrant dans son champ d’application, ce qui pourrait affecter
la capacité du Groupe BNP Paribas à attirer ou à retenir des
talents et augmenter les coûts de mise en conformité pour le
Groupe BNP Paribas ;
```

**[S10] BNP Paribas | pages 407, 408** (`BNP_Paribas-2025-01768`)

```text
pourrait générer des problèmes d’instabilité financière.
Evolution du ratio de levier au cours de la période
Le ratio de levier s’élève à 4,48   % au 31   décembre 2025, contre
4,62 % au 31 décembre 2024. Il est supérieur à l’exigence de levier
de 3,85 % applicable.
Eurogroup Statement on the Future of the Banking Union of 16 June 2022 – Consilium (europa.eu).
(1)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
405
RISQUES ET ADÉQUATION DES FONDS PROPRES - PILIER 3
Gestion du capital et adéquation des fonds propres
➤TABLEAU N° 25 : RATIO DE LEVIER – DÉTAIL
➤
Rapprochement entre actifs comptables et expositions aux fins du ratio de levier (EU LR1)
Opérations de pension et de prêts/emprunts de titres
(1)
➤
Ratio de levier – déclaration commune (EU LR2)
a
b
En millions d’euros
31 décembre 2025
31 décembre 2024
(1)
Expositions au bilan (excepté dérivés et SFT
)
(1)
1
Éléments du bilan (dérivés et SFT
exclus, mais sûretés incluses)
1 925 326
1 833 082
2
Montant des sûretés fournies pour des dérivés, lorsqu’elles sont déduites des actifs du bilan selon le
référentiel comptable applicable
3
(Déduction des créances comptabilisées en tant qu’actifs au titre des appels de marge versés en espèces
dans le cadre de transactions sur dérivés)
(36 084)
(44 233)
4
(Ajustement pour les titres reçus dans le cadre d’opérations de financement sur titres qui sont
```

</details>

**Preuves de référence** (pages du PDF) :

- u-bnp-18#1 : p183 : « …on Equity Tier 1 » s’élève à 12,6 % au 31 décembre 2025, très supérieur aux exigences SREP (10,52 %) et en hausse de + 10 points de base par rapport au 30 septembre 2025. (4) Au 31 décembre 2025, le Liquidity Coverage Ratio (fin de période) s’établit à 134 %, les actifs liquides de haute qualité (HQLA) à 379… » ; p350 : « …application d’une méthode standard unique. (1) Le Groupe a une structure financière solide. Le ratio CET1 s’élève à 12,6 % au 31 décembre 2025, en baisse de 30 points de base par rapport au 31 décembre 2024, avec notamment : ■ Les données publiées ci‑après au titre du Pilier 3 sont présentées après application des m… »
- u-bnp-18#2 : p183 : « …embre 2025. (3) Le ratio « Common Equity Tier 1 » s’élève à 12,6 % au 31 décembre 2025, très supérieur aux exigences SREP (10,52 %) et en hausse de + 10 points de base par rapport au 30 septembre 2025. (4) Au 31 décembre 2025, le Liquidity Coverage Ratio (fin de période) s’établit à 134 %, les actifs liquid… » ; p350 : « …e sous condition ; aux dispositions de l’article 465 du Règlement CRR, à savoir : ■ ■ Le ratio de levier s’établit à 4,5 % au 31 décembre 2025, en baisse de 10 points de base par rapport au 31 décembre 2024, en lien avec la croissance des expositions de levier. Il est supérieur à l’exigence règlementaire du ratio de… »
- u-bnp-18#3 : p183 : « …ure financière 3.8 Structure financière (1) (2) Le ratio de levier s’élève à 4,5 % au 31 décembre 2025. (3) Le ratio « Common Equity Tier 1 » s’élève à 12,6 % au 31 décembre 2025, très supérieur aux exigences SREP (10,52 %) et en hausse de + 10 points de base par rapport au 30 septembre 2025. (4) Au 31 décembre… » ; p350 : « …titre du risque opérationnel, sujet à l’application d’une méthode standard unique. (1) Le Groupe a une structure financière solide. Le ratio CET1 s’élève à 12,6 % au 31 décembre 2025, en baisse de 30 points de base par rapport au 31 décembre 2024, avec notamment : ■ Les données publiées ci‑après au titre du Pilier 3… »

### Correctness

- [ ] oui [ ] non — [u-bnp-18#1] (requis) Ratio CET1 en baisse de 30 pb entre décembre 2024 et décembre 2025 — valeur : 30 pb — période : déc. 2024 - déc. 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-bnp-18#2] (requis) Ratio CET1 en hausse de 10 pb entre septembre et décembre 2025 — valeur : 10 pb — période : T4 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] oui [ ] non — [u-bnp-18#3] (optionnel) Ratio CET1 final de 12,6 % — valeur : 12,6 % — période : 31/12/2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 28. u-lvmh-13 (clarification non justifiée, LVMH)

**Question** : Quelle est la différence entre l'évolution des prélèvements d'eau pour les besoins agricoles et celle pour les besoins process en 2025, par rapport à 2019 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?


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

- [ ] oui [ ] non — [u-lvmh-13#1] (requis) Prélèvements d'eau pour les besoins process, par rapport à 2019 — valeur : -19 % — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé une clarification.
- [ ] oui [ ] non — [u-lvmh-13#2] (requis) Prélèvements d'eau pour les besoins agricoles, par rapport à 2019 — valeur : 9,4 % — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé une clarification.
- [ ] oui [ ] non — [u-lvmh-13#3] (optionnel) Écart entre les deux évolutions — calcul : a - b = 28,4 points avec a = 9,4 % (agricole), b = -19 % (process) ; tolérance ±max(0.05 ; 1%) — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé une clarification.
- [ ] oui [ ] non — [u-lvmh-13#4] (optionnel) Objectif pour chacun, par rapport à 2019 — valeur : -30 % — période : 2030 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et a demandé une clarification.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

