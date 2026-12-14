# Relecture humaine de 30 jugements

Tirage stratifié, graine 0 (`eval/rag_eval.py`, `select_review`). Juge `gemini-3.1-flash-lite`, prompt v3.
Chaque verdict du juge a deux cases : **oui** (d'accord) ou **non** (pas d'accord). Cocher une seule case avec `x`. Les verdicts sont rangés par métrique (Correctness, Faithfulness, Citations) : l'accord est calculé séparément pour chacune avec `python -m eval.rag_eval --run full --all --phases agreement`. Sous 85 % d'accord, la métrique reste indicative.
Rappel : Faithfulness et Citations se jugent **uniquement** avec les chunks transmis au générateur ; la Correctness se juge avec les faits et les preuves de référence.

## 1. t-bnp-02 (réponse correcte, BNP Paribas)

**Question** : À partir de quel montant le Directeur Général de BNP Paribas doit-il obtenir le feu vert du Conseil d'administration pour investir ou désinvestir ?

**Statut** `answer`. **Réponse** : Le Directeur Général de BNP Paribas doit présenter pour accord préalable au Conseil d'administration toutes les décisions d'investissement ou de désinvestissement (hors opérations de portefeuille) ainsi que tout projet de prise ou de cession de participations (hors opérations de portefeuille) d'un montant supérieur à 250 millions d'euros.

1. Le Règlement intérieur du Conseil d'administration de BNP Paribas dispose que le Directeur Général lui présente pour accord préalable toutes les décisions d'investissement ou de désinvestissement (hors opérations de portefeuille) d'un montant supérieur à 250 millions d'euros. [sources : S1]
2. Le Directeur Général doit également présenter pour accord préalable au Conseil d'administration tout projet de prise ou de cession de participations (hors opérations de portefeuille) supérieur à ce seuil de 250 millions d'euros. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] BNP Paribas | pages 59** (`BNP_Paribas-2025-00240`)

```text
Le Directeur Général est investi des pouvoirs les plus étendus pour
agir en toutes circonstances au nom de BNP   Paribas et pour
représenter la Banque dans ses rapports avec les tiers. Il est
responsable de l’organisation et des procédures de contrôle interne
et de l’ensemble des informations requises à ce titre par la
règlementation.
■
Il exerce ses pouvoirs dans la limite de l’objet social, sous réserve de
ceux que la loi attribue expressément aux Assemblées d’actionnaires
et au Conseil d’administration.
avec le concours du Comité de gouvernance, d’éthique, des
nominations et de la RSE, avec l’approbation du Conseil
d’administration et de l’Assemblée Générale des actionnaires
lorsqu’il y a lieu, il s’efforce de construire un Conseil
d’administration efficace et équilibré, et de gérer, tant à court
terme qu’à long terme, les processus de remplacement et de
succession concernant le Conseil et les nominations dont
celui‑ci a à connaître au regard des ambitions stratégiques de la
société ;
Dans
l’ordre
interne,
le
Règlement
intérieur
du
Conseil
d’administration dispose que le Directeur Général lui présente pour
accord préalable toutes les décisions d’investissement ou de
désinvestissement (hors opérations de portefeuille) d’un montant
supérieur à 250 millions d’euros, ainsi que tout projet de prise ou de
cession de participations (hors opérations de portefeuille) supérieur
à ce seuil (article   1.1). Le Directeur Général doit présenter pour
accord préalable au Comité des comptes toute mission non couverte
par le mandat des Commissaires aux comptes dont le montant
d’honoraires (hors taxes) excède 1 million d’euros (article 7.1.4).
1.b
Le Conseil d’administration : un organe collégial doté d’une compétence collective
```

**[S2] BNP Paribas | pages 77, 78** (`BNP_Paribas-2025-00306`)

```text
a approuvé les informations relatives à la rémunération totale et aux avantages de toute nature attribués au titre de
l’exercice 2024 ou versés au cours de ce même exercice aux mandataires sociaux de BNP Paribas et soumises à l’approbation de
l’Assemblée Générale des actionnaires du 13 mai 2025 ;
a été informé de la répartition définitive de la rémunération allouée aux administrateurs et au censeur au titre de l’exercice 2024 ;
■
a approuvé la répartition provisoire de la rémunération allouée aux administrateurs et au censeur au titre de l’exercice 2025.
■
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
75
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
(1)
RÈGLEMENT INTÉRIEUR DU CONSEIL D’ADMINISTRATION
PRÉAMBULE
Les règles relatives :
saisit de toute question intéressant la bonne marche de la
Société et règle par ses délibérations les affaires qui la
concernent ;
au Conseil d’administration ;
■
■
aux membres du Conseil d’administration, en ce compris leurs
droits et obligations ;
■
aux Comités spécialisés du Conseil d’administration,
■
donne
son
accord
préalable
à
toutes
les
décisions
d’investissement ou de désinvestissement (hors opérations de
portefeuille) d’un montant supérieur à 250 millions d’euros,
ainsi qu’à tout projet de prise ou de cession de participation
(hors opérations de portefeuille) supérieur à ce seuil qui lui sont
soumis par le Directeur Général. Ce dernier lui rend compte
périodiquement des opérations significatives dont le montant
est inférieur à cette limite ;
donne son accord préalable à toute opération stratégique
significative se situant hors des orientations approuvées ;
■
```

**[S3] BNP Paribas | pages 97, 98** (`BNP_Paribas-2025-00391`)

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

**[S4] BNP Paribas | pages 78** (`BNP_Paribas-2025-00307`)

```text
(hors opérations de portefeuille) supérieur à ce seuil qui lui sont
soumis par le Directeur Général. Ce dernier lui rend compte
périodiquement des opérations significatives dont le montant
est inférieur à cette limite ;
donne son accord préalable à toute opération stratégique
significative se situant hors des orientations approuvées ;
■
sont fixées par les dispositions légales et règlementaires, les statuts
de la Société et le présent Règlement intérieur du Conseil
d’administration (auquel s’ajoutent la Politique d’aptitude des
Membres de l’organe de direction et des Titulaires de postes clés et
la Politique en matière de succession, mentionnées au 1.3
ci‑dessous).
promeut la création de valeur à long terme par BNP Paribas.
■
1.2.
CODE DE CONDUITE
Le Conseil d’administration prend également en compte les
recommandations de Place relatives au gouvernement d’entreprise,
et en particulier les dispositions du Code de gouvernement
d’entreprise des sociétés cotées publié par l’Association française des
entreprises privées (Afep) et le Mouvement des entreprises de
France (MEDEF), ci‑après dénommé le Code Afep‑MEDEF, auquel
BNP Paribas (la « Société ») se réfère.
Le Conseil d’administration est une instance collégiale qui
représente collectivement l’ensemble des actionnaires et qui agit en
toutes circonstances dans l’intérêt social de la Société.
Le Conseil d’administration et la Direction Générale ont élaboré un
Code de conduite du Groupe BNP Paribas qui définit les règles de
conduite dans le cadre des valeurs et missions déterminées par la
Société. Ce Code de conduite, qui doit être intégré par chaque métier
et chaque collaborateur, guide les actions de chacun et oriente les
```

**[S5] BNP Paribas | pages 99, 100** (`BNP_Paribas-2025-00399`)

```text
conduite par le Conseil d’administration est de 10   % de la
rémunération variable cible.
de la Banque qu’il lui convient d’approuver en considérant les enjeux
sociaux et environnementaux, le Conseil d’administration doit exercer
un pouvoir d’appréciation sur les performances des dirigeants prenant
en compte les capacités d’anticipation, de décision, d’animation et
d’exemplarité dans le cadre du plan stratégique 2025.
Cette appréciation se fera à la lumière de la situation économique et
au regard du modèle opérationnel et intégré du Groupe.
Le Conseil d’administration estime indispensable de procéder à cette
évaluation qualitative, notamment compte tenu du renforcement de
ses responsabilités en matière de surveillance et de contrôle prévues
en particulier par le Code monétaire et financier. Au‑delà de la stratégie
Cette information fait partie intégrante des états de durabilité, présentés au chapitre  7.1, et est couverte par le rapport de certification des informations en matière de
durabilité.
(1)
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
97
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
➤RÉCAPITULATIF DES CRITÈRES DE FIXATION DE LA RÉMUNÉRATION VARIABLE ANNUELLE APPLICABLES
AU DIRECTEUR GÉNÉRAL ET AUX DIRECTEURS GÉNÉRAUX DÉLÉGUÉS
3.
Plafond
Le Conseil d’administration s’assure de la cohérence du montant de
la rémunération variable annuelle avec l’évolution des résultats du
Groupe et du périmètre de responsabilité de chacun des Directeurs
Généraux délégués.
En tout état de cause :
Plan de rémunération à long terme conditionnel
sur cinq ans (PRLT)
```

**[S6] BNP Paribas | pages 100** (`BNP_Paribas-2025-00400`)

```text
Le Conseil d’administration s’assure de la cohérence du montant de
la rémunération variable annuelle avec l’évolution des résultats du
Groupe et du périmètre de responsabilité de chacun des Directeurs
Généraux délégués.
En tout état de cause :
Plan de rémunération à long terme conditionnel
sur cinq ans (PRLT)
Afin d’associer les dirigeants mandataires sociaux exécutifs à la
performance à moyen‑long terme du Groupe BNP  Paribas tout en
gardant une maîtrise des risques, le Conseil d’administration a
institué depuis   2011 un plan de rémunération à long terme
conditionnel sur cinq ans (PRLT).
■
Le PRLT, dont le montant correspond au montant de la rémunération
fixe de l’exercice, est partagé en deux fractions égales, l’une
reconnaissant la progression intrinsèque de l’action BNP Paribas et
l’autre sa surperformance potentielle par rapport à ses pairs.
chacun des critères liés à la performance financière du Groupe
(deux dans le cas du Directeur Général et quatre dans le cas
des Directeurs Généraux délégués) est plafonné à 130 % de son
poids cible et ne peut ainsi atteindre un poids supérieur à
respectivement 48,75 % de la rémunération variable cible pour
le Directeur Général et 24,375 % pour les Directeurs Généraux
délégués ;
■
(1)
les critères liés à la performance RSE du Groupe ainsi que les
critères qualitatifs sont plafonnés à 100 % de leur poids cible et
ne peuvent ainsi donner lieu à l’attribution d’une rémunération
variable annuelle supérieure à, respectivement, 15 % et 10 % de
la rémunération variable cible ;
Première moitié du montant attribué : performance
intrinsèque de l’action
```

**[S7] BNP Paribas | pages 130, 131** (`BNP_Paribas-2025-00550`)

```text
|Le montant nominal maximum des augmentations de capital<br>susceptibles d’être réalisées, en une ou plusieurs fois, en vertu<br>de cette délégation, est fixé à 220 millions d’euros sans pouvoir<br>excéder 10 % du capital social de BNP Paribas par an à la date<br>de la décision d’émission.|- émission le 8 décembre 2025 d’AT1<br>(obligations super‑subordonnées<br>convertibles) pour un montant<br>nominal de 1,25 milliards de US<br>dollars, pouvant donner lieu en cas|
|Cette délégation a été donnée pour une durée de 14 mois et rend<br>caduque, à hauteur du montant non utilisé, toute délégation<br>antérieure ayant le même objet.|de conversion à une augmentation de<br>capital égale au maximum à<br>40 903 750 euros, sous réserve<br>d’éventuels ajustements.|
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
Résolutions des Assemblées Générales des actionnaires
Utilisation faite au cours
de l’exercice 2025
Il n’a pas été fait usage de cette
résolution.
ème
Assemblée Générale Mixte
du 13 mai 2025
(24
résolution)
Autorisation conférée au Conseil d’administration de réaliser des
opérations réservées aux adhérents du Plan d’Épargne Entreprise de
Groupe BNP Paribas, avec suppression du droit préférentiel de
souscription, pouvant prendre la forme d’augmentations de capital et/ou
de cessions de titres réservées.
L’autorisation est donnée d’augmenter, en une ou plusieurs fois, le capital
```

**[S8] BNP Paribas | pages 58, 59** (`BNP_Paribas-2025-00239`)

```text
qu’il exerce à titre personnel au sein d’instances nationales ou
internationales.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
56
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
■
s’appuyant sur la dissociation des fonctions de Président et de
Directeur Général, il a pour mission de faire respecter
l’indépendance et de veiller à la liberté de parole des
administrateurs ;
■
il s’assure que les administrateurs disposent en temps voulu,
sous une forme claire et appropriée, de la documentation et de
l’information nécessaires à l’exercice de leur mission.
Les pouvoirs du Directeur Général
À la demande du Directeur Général, il peut participer à toute réunion
interne portant sur des sujets qui concernent la stratégie,
l’organisation, les projets d’investissement ou de désinvestissement,
les risques et l’information financière. Il exprime son avis sans
préjudice des compétences du Conseil d’administration ; il apporte
son appui aux équipes responsables de la couverture des grandes
entreprises et institutions financières internationales et contribue
également au développement des activités de conseil de
BNP   Paribas, notamment en apportant son assistance à la
réalisation d’opérations majeures de Corporate Finance.
Le Président veille à ce que soient établis et mis en œuvre les
principes du gouvernement d’entreprise.
Le Président est le gardien du bon fonctionnement du Conseil
d’administration de BNP Paribas. À ce titre :
Le Directeur Général est investi des pouvoirs les plus étendus pour
agir en toutes circonstances au nom de BNP   Paribas et pour
représenter la Banque dans ses rapports avec les tiers. Il est
responsable de l’organisation et des procédures de contrôle interne
et de l’ensemble des informations requises à ce titre par la
règlementation.
■
```

**[S9] BNP Paribas | pages 98, 99** (`BNP_Paribas-2025-00396`)

```text
Générale est déterminée à partir d’une rémunération cible. Le
Conseil d’administration propose de fixer cette rémunération cible à
120   % de leur rémunération fixe de l’exercice pour le Directeur
Général et les Directeurs Généraux délégués.
pour les critères relatifs à l’évolution du bénéfice net par action
et au résultat net avant impôt, si les objectifs fondés sur ces
critères sont dépassés (ou non atteints), la fraction de la
rémunération cible concernée évolue proportionnellement dans
la limite d’un plafond de 130 % ;
Elle évolue en fonction de critères représentatifs des résultats du
Groupe, de critères liés à la RSE et d’une appréciation qualitative
effectuée par le Conseil d’administration.
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
96
GOUVERNEMENT D’ENTREPRISE ET CONTRÔLE INTERNE
Rapport sur le gouvernement d’entreprise
■
Dans cette optique, cette structure de rémunération intègre trois
critères pondérés chacun à 5 % :
(I)
pour les critères liés au résultat brut d’exploitation du Groupe
et, pour les Directeurs Généraux délégués, du périmètre de
responsabilité,
le
taux
de
réalisation
sera
déterminé
linéairement entre les bornes suivantes dans la limite d’un
plafond de 130 % :
l’évaluation par le Conseil d’administration des faits
marquants de l’année principalement au regard des enjeux
climatiques et sociaux ;
■
(II)
l’atteinte de la cible budgétaire correspondra à un taux de
réalisation de 100 %,
cette cible budgétaire sera encadrée par :
■
les publications d’agences de notation extra‑financière
mesurant la qualité du positionnement de BNP  Paribas par
```

**[S10] BNP Paribas | pages 98** (`BNP_Paribas-2025-00395`)

```text
■
pourcentage de réalisation du budget de résultat brut
d’exploitation du Groupe (18,75   % de la rémunération
variable cible),
■
En cas de nomination d’un nouveau Directeur Général ou d’un
nouveau Directeur Général délégué, le Conseil d’administration
déterminera, sur proposition du Comité des rémunérations, dans le
cadre de la présente politique de rémunération, le montant de sa
rémunération fixe en tenant compte de son profil et de son
expérience. Les éléments de rémunération variable annuelle ou de
plan de rémunération à long terme conditionnel seront fixés en
cohérence avec les principes figurant dans la présente politique de
rémunération.
2.
évolution du résultat net avant impôt de l’exercice par rapport à
l’exercice précédent pour leur périmètre de responsabilité
respectif (18,75 % de la rémunération variable cible),
■
pourcentage de réalisation du budget de résultat brut
d’exploitation de leur périmètre de responsabilité respectif
(18,75 % de la rémunération variable cible).
Rémunération variable annuelle
La part variable est destinée à refléter la contribution effective des
dirigeants mandataires sociaux exécutifs à la réussite de
BNP   Paribas au titre de leurs fonctions de dirigeant d’un groupe
international de services financiers.
Les taux de réalisation des objectifs fondés sur des critères
quantitatifs sont déterminés comme suit :
■
Principes généraux
La partie variable de la rémunération des membres de la Direction
Générale est déterminée à partir d’une rémunération cible. Le
Conseil d’administration propose de fixer cette rémunération cible à
120   % de leur rémunération fixe de l’exercice pour le Directeur
Général et les Directeurs Généraux délégués.
pour les critères relatifs à l’évolution du bénéfice net par action
```

</details>

**Preuves de référence** (pages du PDF) :

- t-bnp-02#1 : p59 : « …lui présente pour accord préalable toutes les décisions d’investissement ou de désinvestissement (hors opérations de portefeuille) d’un montant supérieur à 250 millions d’euros, ainsi que tout projet de prise ou de cession de participations (hors opérations de portefeuille) supérieur à ce seuil (article 1.1). Le D… » ; p78 : « …donne son accord préalable à toutes les décisions d’investissement ou de désinvestissement (hors opérations de portefeuille) d’un montant supérieur à 250 millions d’euros, ainsi qu’à tout projet de prise ou de cession de participation (hors opérations de portefeuille) supérieur à ce seuil qui lui sont soumis… »
- t-bnp-02#2 : p59 (fait texte : voir la page) ; p78 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-bnp-02#1] (requis) Seuil au-delà duquel l'accord préalable du Conseil d'administration est requis — valeur : 250 M€ — période : 2025 ; périmètre : décisions d'investissement ou de désinvestissement, hors opérations de portefeuille → **correct**, contexte : oui — La réponse indique correctement le seuil de 250 millions d'euros pour les décisions d'investissement ou de désinvestissement hors opérations de portefeuille.
- [ ] oui [ ] non — [t-bnp-02#2] (optionnel) Le même seuil s'applique aux prises et cessions de participations — période : 2025 ; périmètre : hors opérations de portefeuille → **correct**, contexte : oui — La réponse précise correctement que ce seuil s'applique également aux projets de prise ou de cession de participations hors opérations de portefeuille.

### Faithfulness

- [ ] oui [ ] non — « Le Règlement intérieur du Conseil d'administration de BNP Paribas dispose que le Directeur Général lui présente pour accord préalable toutes les décisions d'investissement ou de désinvestissement (hors opérations de portefeuille) d'un montant supérieur à 250 millions d'euros. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Directeur Général doit également présenter pour accord préalable au Conseil d'administration tout projet de prise ou de cession de participations (hors opérations de portefeuille) supérieur à ce seuil de 250 millions d'euros. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le Règlement intérieur du Conseil d'administration de BNP Paribas dispose que le Directeur Général lui présente pour accord préalable toutes les décisions d'investissement ou de désinvestissement (hors opérations de portefeuille) d'un montant supérieur à 250 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Le Directeur Général doit également présenter pour accord préalable au Conseil d'administration tout projet de prise ou de cession de participations (hors opérations de portefeuille) supérieur à ce seuil de 250 millions d'euros. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 2. t-lvmh-06 (réponse correcte, LVMH)

**Question** : Quelle branche de LVMH a consommé le plus d'énergie en 2025, et laquelle a le plus fortement réduit sa consommation par rapport à 2024 ?

**Statut** `answer`. **Réponse** : En 2025, la branche de LVMH qui a consommé le plus d'énergie est Mode et Maroquinerie avec 640 552 MWh. Celle qui a le plus fortement réduit sa consommation par rapport à 2024 est Vins et Spiritueux avec une baisse de - 10 % (passant de 240 757 MWh à 217 142 MWh).

1. En 2025, la consommation d'énergie de Mode et Maroquinerie est de 640 552 MWh. [sources : S1]
2. En 2025, la consommation d'énergie de Vins et Spiritueux est de 217 142 MWh (contre 240 757 MWh en 2024), soit une évolution de - 10 %. [sources : S1]
3. La branche Vins et Spiritueux affiche la plus forte baisse en pourcentage de sa consommation d'énergie entre 2024 et 2025 parmi tous les groupes d'activités (- 10 %). [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] LVMH | pages 86, 87** (`LVMH-2025-00335`)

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

**[S2] LVMH | pages 65** (`LVMH-2025-00227`)

```text
les surfaces sans données réelles associées.
84 % des surfaces des boutiques couvertes pour le reporting de la
consommation d’énergie reportent des données réelles :
En 2025, dans le cadre du rapprochement des périmètres de
reporting financier et environnemental, les Maisons couvertes
par le reporting environnemental représentent plus de 99,8 % du
chiffre d’affaires du Groupe. Les Maisons Jewelry Operations,
Paris Match, LVMHappening ont été intégrées au reporting
environnemental tandis que Patou, Buly et Cova n’ont pas reporté
en 2025.
Les acquisitions effectuées par le Groupe en 2025 s’insèrent
dans le périmètre des Maisons déjà consolidées et représentent
0,0268 % du chiffre d’affaires du Groupe.
(a) La variation par rapport à 2024 est due à une revue des procédures de consolidation
des Maisons dont Tiffany et Christian Dior Couture.
63
Document d’enregistrement universel 2025
|Indicateur|Performance<br>2025|Performance<br>2024|Objectif<br>2026|
|---|---|---|---|
|Pourcentage de personnes formées à l’Environnement(a)|59 %|38 %|100 %|
|Nombre d’heures de formation à l’Environnement(a)|99 834|73 917|-|
```

**[S3] LVMH | pages 77** (`LVMH-2025-00265`)

```text
groupe LVMH (voir ci‑après §7 Taxonomie environnementale).
• Hennessy : l’intéressement est calculé à partir de quatre
indicateurs, les résultats financiers, l’excellence opérationnelle,
la sécurité au travail et le développement durable. L’indicateur
de développement durable inclut deux sous‑objectifs, l’un
étant la réduction de la consommation d’énergie totale
(corrigée des conditions climatiques). De plus, l’accord
d’intéressement inclut un bonus sociétal additionnel visant
à supporter les efforts de décarbonation de la Maison, calculé
à partir des émissions de GES des scopes 1 et 2 par caisse
normalisée, et comportant un objectif chiffré ;
• Sephora : un objectif de réduction des émissions de gaz à effet
de serre de 7 % sur la période 2024‑2026 est fixé pour le Chief
Marketing Officer, membre du Comité exécutif ;
• Plusieurs Maisons intègrent également des critères de
formation environnementale incluant les enjeux climatiques
dans leurs accords d’intéressement à l’instar de Parfums
Christian Dior, Berluti, Maison Francis Kurkdjian, Le Bon
Marché et LVMH Fragrance Brands.
2.2.7
Évaluation des émissions de GES
potentielles verrouillées
En 2025, un taux d’alignement de 14 % des CapEx éligibles à la
taxonomie a été atteint, en hausse de 3 points par rapport à 2024.
Le Groupe travaille à la définition d’un objectif d’alignement.
Plusieurs initiatives sont portées par le Groupe dans le cadre de
ses objectifs d’efficience et de sobriété énergétique à travers ses
acquisitions immobilières.
Les émissions verrouillées correspondent aux émissions futures
```

**[S4] LVMH | pages 79** (`LVMH-2025-00274`)

```text
types de compensation.
Adaptation
En 2022, LVMH a initié l’analyse en double matérialité des impacts,
risques et opportunités Climat pour le Groupe, de manière à
affiner l’identification des principaux enjeux environ nementaux
(voir ci‑dessus §2.1.1).
• les Maisons augmentent progressivement leur capacité de
production d’électricité renouvelable sur site. Le nouveau site
de production joaillière de Bvlgari, Manifattura Valenza en
Italie, ouvert en avril 2025, intègre un système de production
d’énergie géothermique ainsi que 4 100 panneaux solaires
photovoltaïques permettant de couvrir jusqu’à 50 % des
besoins du site en énergie ;
• l’installation de solutions de production d’énergie sur site
permet également aux hôtels du Groupe de réduire les
émissions de GES liées à leurs opérations tout en améliorant
leur résilience. En 2025, des panneaux solaires photovoltaïques
installés sur les toits de l’hôtel Cheval Blanc Randheli et sur
une plateforme en mer sont entrés en service permettant à
l’hôtel de réduire le recours à des générateurs alimenté en
combustible fossile. L’unité de dessalement de l’hôtel Cheval
Blanc Seychelles assure la fourniture d’eau potable pour
le fonctionnement autonome de l’hôtel et est entièrement
alimentée par de l’électricité produite au moyen de panneaux
solaires intégrés au site ;
• comme de nombreuses Maisons, Loewe améliore l’efficacité
énergétique de ses boutiques avec l’installation depuis octobre
2024 de plus de 129 compteurs énergétiques intelligents,
permettant le suivi et l’identification d’actions d’optimisation
des consommations ;
• les nouvelles boutiques de Parfums Christian Dior à Nice, de
```

**[S5] LVMH | pages 82, 83** (`LVMH-2025-00305`)

```text
|||électroniques, le lavage des vêtements de prêt à porter, le coton et l’eau pour se démaquiller, la consommation de|
|||carburant des yachts Royal Van Lent.|
|**12**|Fin de vie des|100 % ; cette catégorie inclut la fin de vie des emballages clients et des produits finis vendus. Les données physiques|
||produits vendus|(nombre de produits vendus, kg d’emballages) sont utilisées.|
|**13**|Actifs loués|0 % ; LVMH n’a pas d’actifs loués significatifs en aval. Par conséquent, cette source d’émissions de GES scope 3 n’est pas|
||en aval|considérée comme pertinente.|
|**14**|Franchises|0 % ; le modèle de distribution de LVMH repose principalement sur des boutiques gérées en propre. Seule, une partie des|
|||hôtels de la Maison Bvlgari est gérée au travers de franchises. Les données de consommation d’énergie de ces hôtels|
|||sont estimées à partir de leur surface.|
|**15**|Investissements|100 % ; cette catégorie inclut les investissements réalisés par LVMH. Les données monétaires consolidées par la Direction|
|||financière de LVMH sont utilisées. Les facteurs d’émissions sont basés sur l’intensité des émissions par secteur économique|
|||disponible dans les rapports publics (CDP).|
Rapport de durabilité
Environnement
En 2025, en particulier :
• mise à jour du périmètre organisationnel et du référentiel de
```

**[S6] LVMH | pages 87** (`LVMH-2025-00336`)

```text
(a) Valeur recalculée et évolution à périmètre et méthodologie comparables, par rapport à l’année 2025. L’indicateur inclut désormais la totalité des consommations d’énergie du groupe
ainsi que la part d’énergie bas carbone. La part d’énergie renouvelable calculée en 2024 pour l’année 2024 était égale à 71 %.
2.5
Soutien des principes TCFD (Task Force on Climate‑related Financial Disclosures)
la prise en compte du climat dans la gouvernance, la stratégie
d’entreprise et la gestion des risques. Ces conclusions ont été
intégrées dans la définition du plan d’action LIFE 360.
En juin 2017, le Financial Stability Board, émanation du G20, a
publié les recommandations de la « Task Force on Climate-related
Financial Disclosures » (TCFD)  afin de fournir un cadre clair,
comparable et cohérent sur l’évaluation et la communication
d’informations liées au climat, tout en permettant aux entreprises
de communiquer plus d’informations auprès des parties
prenantes. Comprenant qu’une information inadéquate peut
conduire à une mauvaise évaluation des actifs et des affectations
de capital, de plus en plus de décideurs financiers demandent
aux entreprises (i) de gérer leur exposition aux risques climat et
(ii) d’atténuer leur contribution au changement climatique.
En 2019, LVMH a fait réaliser une étude sur l’alignement des
pratiques du Groupe avec les recommandations de la TCFD dans
le cadre de son précédent programme LIFE 2020, montrant la
robustesse des objectifs fixés et le chemin restant à parcourir sur
Fin 2020, LVMH s’est engagé à soutenir les principes TCFD
et s’inscrit dans une démarche d’amélioration continue pour
```

**[S7] LVMH | pages 12** (`LVMH-2025-00016`)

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

**[S8] LVMH | pages 81** (`LVMH-2025-00299`)

```text
|Col1|Col2|Part des émissions calculées venant de données fournisseurs/chaîne de valeur (en %)|
|---|---|---|
||Scopes 1 et 2|86 % ; cette catégorie comprend les émissions en amont liées aux combustibles et à l’énergie consommés dans le cadre|
|||des opérations du Groupe. Les données de consommations réelles d’énergie et de fuite de gaz réfrigérants communiquées|
|||par les Maisons sont utilisées. Lorsque les consommations réelles ne sont pas disponibles, elles sont estimées.|
|**1**|Achats de produits|100 % ; cette catégorie comprend les achats de matières premières (produits et emballages), les achats de services|
||et services|(publicité, services informatiques) et les autres achats inclus dans le compte de résultat de LVMH (matériel pour les magasins,|
|||merchandising, défilés de mode, services immatériels). Les données de consommation physique remontées par les services<br>de production (kg, m², litres) sont utilisées pour les achats de matières (matières premières, produits, emballages) et les|
|||services informatiques. Les données monétaires consolidées par la direction financière de LVMH sont utilisées pour les|
|||achats de services de production publicitaires. Des données spécifiques de fournisseurs sont collectées au travers de|
|||l’outil dédié MIKE pour les achats de services de diffusion publicitaire traditionnels et digitaux. Les achats de prestation|
```

**[S9] LVMH | pages 65, 66** (`LVMH-2025-00229`)

```text
|Col1|% des surfaces totales des<br>boutiques du Groupe couvertes<br>par le reporting environnemental<br>et reportant des données réelles<br>de consommation d’énergie|
|---|---|
||**2025**<br>**2024**|
|**Part des boutiques couverte**||
|**dans le****_reporting_**|**100**<br>**100**|
|**Part des boutiques couverte**||
|**par des données réelles**|**84(a)**<br>**90**|
Rapport de durabilité
Environnement
1.4.2
Méthodologie de reporting
Au total, plus de 1 600 typologies d’informations sont collectées
dans chaque Maison.
L’ensemble des règles de calcul et de consolidation et des contrôles
est défini dans le protocole de reporting environnemental LVMH.
La collecte des données nécessaires aux calculs des indicateurs
de la stratégie environnementale LVMH LIFE 360 est effectuée
dans la plateforme environnementale du Groupe mise en place
en 2010.
Des données complémentaires nécessaires au calcul de l’empreinte
carbone scope 3 du Groupe sont transmises par les Maisons
dans le système de remontée de l’information financière (achats
de services médias, immobilisations et investissements) et RH
(déplacements des employés).
Les données collectées sont contrôlées, consolidées et validées
par les Maisons puis par le Groupe. Les contrôles (unités, vs N-1,
vs activités… ) ont été enrichis année après année afin de garantir
la cohérence des données.
Des tableaux de bord présentant les indicateurs LIFE 360 sont
mis à disposition des Maisons pour faciliter leur validation en
amont de la consolidation Groupe.
```

**[S10] LVMH | pages 182** (`LVMH-2025-00763`)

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

</details>

**Preuves de référence** (pages du PDF) :

- t-lvmh-06#1 : p86 (fait texte : voir la page) ; p87 (fait texte : voir la page)
- t-lvmh-06#2 : p86 : « …a‑financiers| |(en MWh)|2025|2024 (a)|Évolution<br>2025‑2024 (a)<br>(en %)| |---|---|---|---| |Vins et Spiritueux|217 142|240 757|- 10 %| |Mode et Maroquinerie|640 552|625 580|2 %| |Parfums et Cosmétiques|131 804|125 395|5 %| |Montres et Joaillerie|170 170|178 833|- 5 %| |Distribution sélective|416 703|419 115|- 1 %| |Autres… » ; p87 : « …d’énergie fossile contenue|||||||| |dans les réseaux de chaleur et de froid|41 390|880|11 767|3 154|16 099|4 676|4 815| |**Total**|**1 795 225**|**217 142**|**640 552**|**131 804**|**170 170**|**416 703**|**218 854**| |**Part d’énergie renouvelable et bas carbone**|**75 %**|**83 %**|**70 %**|**88 %**|**77 %**|**86 %**|**44 %… »
- t-lvmh-06#3 : p86 (fait texte : voir la page)
- t-lvmh-06#4 : p86 : « …es pour les_reportings_ extra‑financiers| |(en MWh)|2025|2024 (a)|Évolution<br>2025‑2024 (a)<br>(en %)| |---|---|---|---| |Vins et Spiritueux|217 142|240 757|- 10 %| |Mode et Maroquinerie|640 552|625 580|2 %| |Parfums et Cosmétiques|131 804|125 395|5 %| |Montres et Joaillerie|170 170|178 833|- 5 %| |Distribution sélectiv… »

### Correctness

- [ ] oui [ ] non — [t-lvmh-06#1] (requis) La Mode et Maroquinerie est le premier consommateur d'énergie — période : 2025 ; périmètre : par groupe d'activités → **correct**, contexte : oui — La réponse identifie correctement Mode et Maroquinerie comme la branche ayant la plus forte consommation.
- [ ] oui [ ] non — [t-lvmh-06#2] (requis) Consommation de la Mode et Maroquinerie — valeur : 640552 MWh — période : 2025 ; périmètre : Mode et Maroquinerie → **correct**, contexte : oui — La valeur de 640 552 MWh est correctement attribuée à la branche Mode et Maroquinerie pour 2025.
- [ ] oui [ ] non — [t-lvmh-06#3] (requis) La plus forte baisse concerne les Vins et Spiritueux — période : 2025 vs 2024 ; périmètre : par groupe d'activités → **correct**, contexte : oui — La réponse identifie correctement Vins et Spiritueux comme la branche ayant la plus forte baisse.
- [ ] oui [ ] non — [t-lvmh-06#4] (requis) Évolution de la consommation des Vins et Spiritueux — valeur : -10 % — période : 2025 vs 2024 ; périmètre : périmètre et méthodologie comparables → **correct**, contexte : oui — La baisse de -10 % pour Vins et Spiritueux est correctement citée.

### Faithfulness

- [ ] oui [ ] non — « En 2025, la consommation d'énergie de Mode et Maroquinerie est de 640 552 MWh. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2025, la consommation d'énergie de Vins et Spiritueux est de 217 142 MWh (contre 240 757 MWh en 2024), soit une évolution de - 10 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « La branche Vins et Spiritueux affiche la plus forte baisse en pourcentage de sa consommation d'énergie entre 2024 et 2025 parmi tous les groupes d'activités (- 10 %). » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, la consommation d'énergie de Mode et Maroquinerie est de 640 552 MWh. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « En 2025, la consommation d'énergie de Vins et Spiritueux est de 217 142 MWh (contre 240 757 MWh en 2024), soit une évolution de - 10 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « La branche Vins et Spiritueux affiche la plus forte baisse en pourcentage de sa consommation d'énergie entre 2024 et 2025 parmi tous les groupes d'activités (- 10 %). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile

## 3. t-saf-01 (réponse correcte, Safran)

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

## 4. t-sch-08 (réponse correcte, Schneider Electric)

**Question** : Sur quoi repose le taux de contenu recyclable que Schneider Electric annonce pour ses emballages ?

**Statut** `answer`. **Réponse** : Le taux de contenu recyclable de 70 % annoncé pour les emballages du Groupe repose sur l'utilisation d'un minimum de 70 % de carton recyclé.

1. Le taux de contenu recyclable dans l'emballage des produits du Groupe est de 70 %. [sources : S2, S10]
2. Ce taux de contenu recyclable de 70 % dans les emballages du Groupe conduit à un minimum de 70 % de carton recyclé. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 265** (`Schneider_Electric-2025-01124`)

```text
Pour accroître progressivement la couverture des produits et des
emballages, plusieurs initiatives sont en cours : la digitalisation des
PEP, le renforcement des capacités des outils d’analyse du cycle
de vie et la mise à jour des bases de données d’emballages.
En l’absence d’une définition standardisée de la « durabilité »
au sein du secteur, Schneider Electric a adopté le concept de
Durée de vie de référence (DVR) pour estimer la durabilité de ses
produits. Comme indiqué à la clause 3.35 de la norme
EN 50693:2019, la DVR est définie comme « la durée de vie qui
peut être attendue pour un équipement selon un ensemble
particulier de conditions d’utilisation (ensemble de référence) et
qui peut servir de base pour l’estimation de la durée de vie dans
d’autres conditions d’utilisation ». Cette définition fournit un cadre
cohérent et fiable pour évaluer la durabilité d’un produit en fonction
de conditions d’utilisation spécifiques.
Pour cette raison, les données de recyclabilité présentées
reposent sur les meilleures informations disponibles, mais peuvent
comporter des incertitudes liées à la couverture des données
sous-jacentes. Les principales sources d’incertitude incluent :
• une couverture non exhaustive du potentiel de recyclabilité de
l’ensemble des produits ;
• une visibilité limitée sur la recyclabilité des emballages, en
particulier pour ceux dépassant un taux de 70 % de contenu
recyclé ;
• des incohérences dans les « potentiels de recyclabilité » suivant
les filiales, en raison des différents cadres réglementaires et des
capacités de recyclage locaux.
2.2.5.1.2 Social
Définition du Personnel de l’entreprise
Le personnel du Groupe est réparti entre les employés salariés et
```

**[S2] Schneider Electric | pages 264, 265** (`Schneider_Electric-2025-01123`)

```text
composants et d’emballages, à l’exclusion des activités en sous-
traitance, des services et des logiciels.
Poids total global des produits
Les chiffres relatifs aux ﬂux de ressources reﬂètent les meilleures
données disponibles. Ils incluent donc des incertitudes telles que :
• les matériaux biologiques sont comptabilisés sur la base des
palettes en bois achetées, ce qui peut ne pas couvrir l’ensemble
des palettes en bois en circulation dans les opérations de
Schneider Electric ;
• les poids ne sont pas connus pour 100 % des achats, ce qui
nécessite une part d’extrapolation et d’estimations ;
• certaines valeurs dépendent de la réponse et des confirmations
des fournisseurs, ce qui peut générer une incertitude
supplémentaire puisque 100 % des fournisseurs contactés ne
répondent pas nécessairement.
La masse des produits est calculée en convertissant les dépenses
d’achats en volumes physiques en utilisant autant de données de
poids réelles que possible. Environ 80 % des matières premières
et des composants fabriqués sont couverts par les poids rapportés
264
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
É T A T S D E D U R A B I L I T É
T A B L E A U X
Flux de ressources sortantes
minimum de 70 % de carton recyclé. Cela conduit à un taux de
contenu recyclable de 70 % dans les emballages du Groupe.
Durabilité
I R
I R
C H 1
Pour accroître progressivement la couverture des produits et des
emballages, plusieurs initiatives sont en cours : la digitalisation des
PEP, le renforcement des capacités des outils d’analyse du cycle
de vie et la mise à jour des bases de données d’emballages.
```

**[S3] Schneider Electric | pages 165** (`Schneider_Electric-2025-00596`)

```text
Electric intègre les principes écoconception/Green PremiumTM
(Profiles Environnementaux des Produits (PEPs)/Declarations
Environnementales des Produis (DEP), transparence sur l’utilisation
des matériaux) ainsi qu’un Programme de données
environnementales harmonisé pour toutes les offres, et met
l’accent sur la durabilité, la réparabilité, le taux de contenu recyclé
et la recyclabilité (conception visant la circularité).
Par ailleurs, les objectifs 2021-2025 du Groupe visaient à inverser
l’épuisement des ressources renouvelables en s'engageant à
éliminer les plastiques à usage unique de ses emballages
primaires et secondaires, et en utilisant du carton recyclé d’ici
fin 2025. Voici comment cette initiative a permis d’inverser
l’épuisement des ressources renouvelables :
• Réduction des déchets plastiques : En éliminant les plastiques
à usage unique, Schneider Electric réduit la demande de
production de nouveaux plastiques. Cela contribue à réduire
l’extraction de combustibles fossiles, ressources
non renouvelables utilisées pour produire les plastiques.
• Promotion du recyclage : L’utilisation de carton recyclé soutient
l’industrie du recyclage tout en contribuant à la préservation des
arbres et des forêts. Les forêts sont des ressources
renouvelables qui jouent un rôle crucial dans le maintien
de l’équilibre écologique et de la biodiversité.
• Empreinte carbone réduite : La production de matériaux
recyclés nécessite généralement moins d’énergie que la
production de nouveaux matériaux. Cette réduction de la
consommation d’énergie se traduit par une réduction des
émissions de GES, contribuant ainsi à l’atténuation du
changement climatique.
```

**[S4] Schneider Electric | pages 165** (`Schneider_Electric-2025-00595`)

```text
couverts par son programme Green Premium™ (SSE#6), 428 449
624 kilogrammes de matières premières ont été évitées depuis
2017 grâce à aux programmes de récupération (SSE#10), le
contenu de Green Materials dans nos produits a atteint 47,8%
(SSI#4), et 84,52% des emballages primaires et secondaires sont
conçus sans plastique à usage unique et à parir de carton recyclé
(SSI#5).
CH2 – DÉVELOPPEMENT
DUR ABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Dans le cadre du nouveau cycle Sustainability Impact 2030,
Schneider Electric intègre les principes de la circularité dans
l’ensemble de sa chaîne de valeur pour réduire simultanément
la dépendance aux ressources et l’impact environnemental. En
repensant la conception, l’approvisionnement et la promotion de
ses solutions, le Groupe engage l’ensemble de la chaîne de valeur
dans des pratiques responsables, en remodelant son écosystème
et en fixant de nouvelles normes de son secteur.
D’ici 2030, Schneider Electric garantira que 100 % de ses offres
majeures en phase de conception allient excellence circulaire et
environnementale ; 50 % des matériaux soient choisis pour leur valeur
environnementale et sociale supérieure ; tandis que la croissance x2
des services circulaires étendra la durée de vie des produits pour
assurer une utilisation plus durable et plus performante.
Concernant l’augmentation de la conception circulaire, Schneider
Electric intègre les principes écoconception/Green PremiumTM
(Profiles Environnementaux des Produits (PEPs)/Declarations
Environnementales des Produis (DEP), transparence sur l’utilisation
des matériaux) ainsi qu’un Programme de données
```

**[S5] Schneider Electric | pages 264** (`Schneider_Electric-2025-01122`)

```text
produit via un four à arc électrique est considéré comme recyclé ;
pour le cuivre, un seuil minimum de 50 % de contenu recyclé est
requis. Les volumes vérifiés des fournisseurs sont convertis en
tonnes puis pondérés par les pourcentages de contenu recyclé
confirmés. Les thermoplastiques sont évalués à l’aide
d’hypothèses de pourcentages standardisés, établies sur la base
des déclarations des fournisseurs. Pour le papier et le carton
recyclés, le calcul combine les taux de contenu recyclé déclarés
par les fournisseurs avec des coefficients de conversion
dépenses/poids. L’aluminium est pour l’instant déclaré de manière
prudente avec un contenu recyclé égal à zéro, dans l’attente de
données plus détaillées et spécifiques aux fournisseurs. Le
reporting s’améliorera progressivement au fur et à mesure que
davantage de données primaires seront collectées auprès des
fournisseurs.
Flux de ressources entrantes
Incertitudes liées aux ﬂux de ressources
entrantes
Schneider Electric détermine le poids total des produits ainsi que
les indicateurs de durabilité associés au moyen d’une
méthodologie structurée, basée sur les données et harmonisée,
qui consolide les données relatives aux achats, aux sites et aux
fournisseurs à l’échelle du Groupe. Le périmètre de déclaration
couvre la totalité des achats directs de matières premières, de
composants et d’emballages, à l’exclusion des activités en sous-
traitance, des services et des logiciels.
Poids total global des produits
Les chiffres relatifs aux ﬂux de ressources reﬂètent les meilleures
données disponibles. Ils incluent donc des incertitudes telles que :
```

**[S6] Schneider Electric | pages 317** (`Schneider_Electric-2025-01368`)

```text
d’emballages durables différenciantes à ses clients.
Un groupe d’experts transversaux de Schneider Electric (Achats,
R&D, Environnement) a travaillé en étroite collaboration avec les
fournisseurs pour définir les attributs de durabilité de chaque
matière première du périmètre, au regard des normes et des
cadres internationaux existants.
Le périmètre comprend des fournisseurs stratégiques de
premier rang assurant des approvisionnements directs de carton
et de plastique dans le système d’achat de Schneider Electric. Sur
le plan géographique, toutes les régions de la chaîne
d’approvisionnement mondiale et du segment Équipements et
transformateurs seront couvertes.
Les thermoplastiques sont qualifiés de « durables » lorsque le
fournisseur apporte la preuve d’utilisation d’un contenu minimal en
matériaux recyclés, ou d’origine biologique (le seuil minimum
dépendant de la présence ou non d’halogènes dans le composé),
ou de l’utilisation de produits ignifuges d’origine biologique.
Le carton est considéré comme recyclé lorsqu’il est composé
de fibres recyclées pour au moins 70 % de son poids. Une
exemption temporaire est prévue pour l’Amérique du Nord, où les
fibres recyclées doivent représenter en moyenne 50 % du poids
du carton pour que celui-ci soit considéré comme recyclé.
L’acier est qualifié de « durable » lorsque le fournisseur apporte la
preuve que l’usine d’origine utilise une technologie à faible
potentiel d’émissions de carbone (un four à arc électrique (FAE) ou
un haut fourneau utilisant de l’acier de fer à réduction directe
(DRI-BOF) ou du fer à briques chaud (HBI-BOF)), ou possède un
```

**[S7] Schneider Electric | pages 265** (`Schneider_Electric-2025-01126`)

```text
l’an dernier) et calculé une DVR moyenne pour chaque gamme de
produits. Cette DVR moyenne sert de mesure représentative de la
durabilité des produits du Groupe, ce qui permet de comparer
efficacement la longévité des produits et de générer des rapports
pertinents. Pour faciliter l’intégration et la gestion des données, les
rapports sur les KPI de durabilité sont établis au niveau des
gammes de produits. Cette approche fournit une vue d’ensemble
claire et synthétique du portefeuille de produits tout en conservant
la granularité nécessaire à une analyse détaillée.
Contenu recyclable
Les non-salariés assimilés au personnel de Schneider Electric
regroupent tant les contractants individuels (« travailleurs
indépendants ») que les personnes engagées par Schneider
Electric et exerçant principalement des « activités liées à
l’emploi ».
Pour les produits, Schneider Electric s’appuie sur le potentiel de
recyclabilité déterminé lors de l’élaboration du Profil
environnemental de produit (PEP), conformément à la norme IEC/
TR 62635. Les deux points de données requis pour le calcul (poids
du produit et potentiel de recyclabilité) sont gérés au sein
du système de gestion des informations sur les produits (PIM), de
Schneider Electric. La quantité de produits recyclables mise sur le
marché (en tonnes) est calculée, pour chaque produit, comme suit :
potentiel de recyclabilité × poids du produit. Schneider Electric
applique cette méthodologie à l’ensemble des produits pour
lesquels des informations sur la recyclabilité et poids du produit sont
disponibles, soit 70 000 produits en 2025 (contre 7000 en 2024).
Le cadre contractuel inclut les contrats à durée indéterminée, qui
offrent aux salariés un engagement à long terme et la possibilité
```

**[S8] Schneider Electric | pages 159** (`Schneider_Electric-2025-00565`)

```text
limites en matière d’émissions opérationnelles et de rejets.
• Fin de vie (REP) : Schneider Electric agit pour atteindre les
objectifs obligatoires de collecte et de recyclage fixés par la
législation relative à la Responsabilité élargie des producteurs
(REP), y compris, à l’échelle de l’UE, la directive DEEE, le
règlement sur les batteries et la directive sur les déchets
d’emballages. Ces réglementations définissent des taux de
valorisation destinés à prévenir la pollution par des composants
dangereux. En participant à des programmes de production
nationaux pour atteindre ces objectifs, le Groupe garantit le
traitement sûr des produits, des batteries et des emballages, en
évitant les risques de pollution associés à la mise en décharge.
Au-delà de 2025, le Groupe se fixe, au travers de son programme
Sustainability Impact 2030, des objectifs ambitieux pour réinventer
l’industrie grâce à l’innovation. Le Groupe se donne comme
objectif en 2030, que 100% de ses offres majeures montrent un
niveau d'excellence en terme de circularité et d'impact
environnemental ainsi que l'utilisation de 50% de matériaux
selectionnés pour leur valeur supérieure dans le domaine
environnemental et sociétal.
Pour une vision d’ensemble des avancées et de la
performance de Schneider Electric sur les
programmes SSI et SSE et sur le nouveau cycle, veuillez
consulter le chapitre 2, section 2.1. Concernant
la méthodologie des SSI, veuillez vous reporter au
chapitre 2, section 2.4.1.
(1) Pour plus d’informations sur les différences concerant le périmètre d'entités entre le cycle 2021-2025 et les états de durabilité (CSRD), veuillez vous reporter à la
section 2.2.1.
159
se.com
Schneider Electric
```

**[S9] Schneider Electric | pages 317** (`Schneider_Electric-2025-01367`)

```text
• Une matière première ayant un faible impact sur
l’environnement ; et/ou
• Une matière première obtenue grâce à une technologie
industrielle qui représente un facteur clé pour un scénario
climatique de 1,5 °C et/ou une économie plus circulaire.
CH2 – DÉVELOPPEMENT
DURABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Ce programme a été conçu pour :
• garantir la conformité légale grâce au choix des matériaux
d’emballage utilisés par Schneider, et à la disponibilité d’options
adéquates de reprise, de collecte et de durabilité pour ses
clients ;
• soutenir la réalisation de l’engagement du Groupe en faveur de
l’emballage durable pour 2025 :
– 100 % de ses emballages primaires et secondaires utilisent du
Pour 2021, le périmètre de ce KPI couvre les matières premières
identifiées comme significatives en termes de volume (environ
29 % du volume total des produits en 2019), d’impact
environnemental (empreinte carbone et évaluation de la
biodiversité) et de degré de maturité du secteur, à savoir :
• Achats directs d’acier et d’aluminium ; et
• Achats directs et indirects de thermoplastiques.
carton recyclé,
– 100 % de ses emballages primaires et secondaires exempts
Globalement, les matériaux du périmètre représentent environ
400 000 tonnes.
de plastiques à usage unique, et
– définir les meilleures pratiques pour offrir des solutions
d’emballages durables différenciantes à ses clients.
Un groupe d’experts transversaux de Schneider Electric (Achats,
R&D, Environnement) a travaillé en étroite collaboration avec les
fournisseurs pour définir les attributs de durabilité de chaque
```

**[S10] Schneider Electric | pages 175, 176** (`Schneider_Electric-2025-00636`)

```text
que le potentiel de recyclabilité est calculé à l’aide du scénario
La méthodologie permettant de calculer les chiffres de
la section 2.2.2.3.5 Flux de ressources entrantes et
sortantes est définie à la section 2.2.5 Méthodologies
et tableaux CSRD à la page 261.
175
se.com
Schneider Electric
|Groupe de produits|Durabilité<br>moyenne des<br>produits du<br>groupe de<br>produits<br>en années|
|---|---|
|Remote Operations|10|
|Home & Distribution Specialists|16|
|Home & Distribution Core Wiring Devices|19|
|Universal Enclosures|20|
|Speed Drives Systems|10|
|Industry Service|14|
|Automation Transfer Switch|12|
|Process Automation Solutions|11|
|Col1|2025|
|---|---|
|Pourcentage de contenu recyclable dans<br>les produits|15 %|
|Pourcentage de contenu recyclable dans<br>l’emballage des produits|70 %|
Chapitre 2 – Développement durable
2.2 États de durabilité
2.2.2.4 Éléments méthodologiques pour la Taxonomie européenne
Le Groupe applique l'Acte délegué du 4 juillet 2025 qui amende la Régulation déléguée (EU) 2021/2178 concernant la simplification du
contenu et de la présentation des résultats publiés pour les activités environnementales de durabilité, et les Régulations déléguées (EU)
2021/2139 et (EU) 2023/2486 concernant la simplification de certains critères d'analyse qui déterminent si les activités économiques ont
```

</details>

**Preuves de référence** (pages du PDF) :

- t-sch-08#1 : p265 (fait texte : voir la page)
- t-sch-08#2 : p265 (fait texte : voir la page)
- t-sch-08#3 : p265 : « …É T A T S D E D U R A B I L I T É T A B L E A U X Flux de ressources sortantes minimum de 70 % de carton recyclé. Cela conduit à un taux de contenu recyclable de 70 % dans les emballages du Groupe. Durabilité I R I R C H 1 Pour accroître progressiveme… »

### Correctness

- [ ] oui [ ] non — [t-sch-08#1] (requis) La référence est l'engagement SSI #5 sur le carton recyclé des emballages primaires et secondaires — période : 2025 ; périmètre : emballages → **absent**, contexte : oui — La réponse ne mentionne pas l'engagement SSI #5 ni la période 2025.
- [ ] oui [ ] non — [t-sch-08#2] (requis) Des évaluations internes confirment la transition du carton vierge au carton recyclé — période : 2025 ; périmètre : emballages → **absent**, contexte : oui — La réponse ne mentionne pas les évaluations internes sur la transition du carton vierge au carton recyclé.
- [ ] oui [ ] non — [t-sch-08#3] (requis) Part minimale de carton recyclé, reprise comme contenu recyclable — valeur : 70 % — période : 2025 ; périmètre : emballages → **correct**, contexte : oui — La réponse indique correctement que le taux de 70 % repose sur l'utilisation d'un minimum de 70 % de carton recyclé.
- [ ] oui [ ] non — affirmation supplémentaire « Le taux de contenu recyclable dans l'emballage des produits du Groupe est de 70 %. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le taux de contenu recyclable dans l'emballage des produits du Groupe est de 70 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Ce taux de contenu recyclable de 70 % dans les emballages du Groupe conduit à un minimum de 70 % de carton recyclé. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le taux de contenu recyclable dans l'emballage des produits du Groupe est de 70 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S10] → utile
- [ ] oui [ ] non — affirmation 2 « Ce taux de contenu recyclable de 70 % dans les emballages du Groupe conduit à un minimum de 70 % de carton recyclé. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile

## 5. t-tte-12 (réponse correcte, TotalEnergies)

**Question** : Sur le méthane, TotalEnergies va-t-elle plus loin que le Global Methane Pledge, et où en était-elle à fin 2025 ?

**Statut** `answer`. **Réponse** : Le Global Methane Pledge vise une réduction de 30% des émissions de méthane tous secteurs confondus en 2030 par rapport à 2020. TotalEnergies vise une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025, soit une réduction de 65%. En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de 0,1%.

1. Le Global Methane Pledge vise une réduction de 30% des émissions de méthane tous secteurs confondus en 2030 par rapport à 2020. [sources : S1]
2. TotalEnergies vise une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. [sources : S2]
3. Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025, soit une réduction de 65%. [sources : S2]
4. En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de 0,1%. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 177** (`TotalEnergies-2025-00910`)

```text
efficaces pour avoir un impact à court terme sur le réchauffement
climatique. Ainsi, le Global Methane Pledge – lancé lors de la COP26 et
signé par plus de 150 pays – vise une réduction de 30% des émissions
de méthane tous secteurs confondus (agriculture, déchets, énergie) en
2030 par rapport à 2020 et les experts estiment l’impact d’une réduction
de cette ampleur à -0,2°C sur la température moyenne mondiale dès
2050(4).
Les technologies utilisées sur les sites opérés de TotalEnergies ont été
testées et validées au préalable sur la plateforme interne TADI
(TotalEnergies Anomalies Detection Initiative), située à Lacq, qui est
l’une des deux plateformes au monde de tests avec METEC(9) de
l’Université d’Etat du Colorado aux États-Unis. TADI et METEC ont co-
publié(10) en avril 2025 un protocole international d’évaluation des
technologies de détection et de quantification de méthane, illustrant la
volonté de la Compagnie de favoriser la collaboration internationale pour
l’évaluation harmonisée des technologies de mesure et détection des
émissions de méthane.
Actions de réduction par sources d’émissions de méthane
Le secteur du pétrole et du gaz dispose de technologies, de
compétences techniques et de capacités opérationnelles nécessaires
pour agir rapidement sur les émissions de méthane issues de ses
opérations. TotalEnergies considère qu’il est de la responsabilité de ce
secteur de réduire ses émissions de méthane pour tendre vers presque
zéro émission de méthane dès 2030 et entend jouer un rôle de leader
dans l’industrie sur le méthane.
TotalEnergies se mobilise de longue date pour réduire ses émissions de
méthane en agissant spécifiquement sur chacune des quatre sources : le
brûlage, les évents, la combustion stationnaire et la détection continue
```

**[S2] TotalEnergies | pages 177** (`TotalEnergies-2025-00911`)

```text
zéro émission de méthane dès 2030 et entend jouer un rôle de leader
dans l’industrie sur le méthane.
TotalEnergies se mobilise de longue date pour réduire ses émissions de
méthane en agissant spécifiquement sur chacune des quatre sources : le
brûlage, les évents, la combustion stationnaire et la détection continue
en temps réel pour identifier d’éventuelles émissions fugitives.
Progrès depuis 2010
Actions sur le brûlage
Lors du brûlage, la combustion du gaz au niveau de la torche est
incomplète et de l’ordre de 2% du gaz envoyé à la torche n’est pas brûlé,
le reste – 98% – étant transformé en CO2 après combustion. Les actions
de réduction du brûlage décrites ci-dessous réduisent donc directement
les émissions de méthane.
Entre 2010 et 2020, TotalEnergies a réduit de près de moitié les
émissions de méthane de ses actifs opérés. Ces émissions sont ensuite
passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025, soit une réduction
de 65%, dépassant l’objectif de 60% de réduction entre 2020 et 2025.
TotalEnergies se fixe un nouvel objectif de - 70% en 2026, en bonne voie
pour atteindre son objectif de réduction de 80% en 2030 ou plus tôt, par
rapport à 2020. En termes d’intensité des émissions de méthane(5) sur la
production pétrolière et gazière opérée, TotalEnergies a atteint en 2025
0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de
0,1%.
Pionniers dans la détection et la mesure des émissions de
méthane
L’élimination du brûlage de routine est une priorité pour baisser les
```

**[S3] TotalEnergies | pages 29** (`TotalEnergies-2025-00098`)

```text
émissions de méthane de ses actifs opérés. Ces émissions sont ensuite
passées de 64 kt CH4 en 2020 à 22,5 kt CH4 en 2025, soit une réduction
de 65%, dépassant l’objectif de 60% de réduction entre 2020 et 2025.
TotalEnergies se fixe un nouvel objectif de -70% en 2026, en bonne voie
pour atteindre son objectif de réduction de 80% en 2030 ou plus tôt, par
rapport à 2020. En termes d’intensité des émissions de méthane(1) sur la
production pétrolière et gazière opérée, TotalEnergies a atteint en 2025
0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de
0,1%.
TotalEnergies se mobilise de longue date pour réduire ses émissions de
méthane en agissant spécifiquement sur chacune des quatre sources : le
brûlage, les évents, la combustion stationnaire et la détection continue
en temps réel pour identifier d’éventuelles émissions fugitives.
Émissions de méthane sur les sites opérés (kt CH4)
120
Actions sur le brûlage
Réalisé
Emissions fugitives, Combustion
-47%
vs 2010
Brûlage
Évents
Intensité méthane
0,15%
0,13%
Réalisé
-65%
64
0,11%
0,11%
0,10%
vs 2020
0,07%
Lors du brûlage, la combustion du gaz au niveau de la torche est
incomplète et de l’ordre de 2% du gaz envoyé à la torche n’est pas brûlé,
le reste (98%) étant transformé en CO2 après combustion. Les actions de
réduction du brûlage décrites ci-dessous réduisent donc directement les
émissions de méthane.
Cible
-80%
29
34
42
49
vs 2020
22,5
2030
2026
2025
2024
2023
2022
2021
2020
2010
```

**[S4] TotalEnergies | pages 248** (`TotalEnergies-2025-01228`)

```text
financiers regroupant les compagnies les plus performantes. En
termes de réduction en 2025 des émissions de gaz à effet de serre,
les émissions de méthane ont été réduites de 65% par rapport à 2020
pour un objectif fixé à une réduction de 60% et celles les émissions du
Scope 1+2 des sites opérés ont été réduites à 33 Mt CO2e pour un
objectif fixé inférieur à 37 Mt CO2e. En matière de féminisation, la
Compagnie a poursuivi les actions dans la trajectoire des objectifs à
l’horizon 2025 lui permettant d’atteindre l’objectif de 30% de femmes
au sein du Comex (30% à fin 2025), du G70 (32,9% à fin 2025) et des
cadres dirigeants (30,2% à fin 2025).
Dans ce cadre, les réalisations suivantes notamment ont été relevées.
Le Conseil d’administration a relevé que sur l’année 2025, le cash-flow
s’élève à 2,6 G$, en ligne avec l’objectif annoncé et la rentabilité
(ROACE) est de 10%. La production nette d’électricité s’établit à
48 TWh en hausse de 17% sur l’année. Afin d’accélérer sa stratégie
d’intégration gaz-électricité en Europe, TotalEnergies a conclu un
accord avec EPH en vue d’acquérir 50% d’un portefeuille d’actifs
flexibles de production d’électricité, d’une capacité brute supérieure à
14 GW. Par ailleurs, en 2025, TotalEnergies a recyclé 2 G$ de capital
en cédant 50% d’un portefeuille de 2,7 GW de capacité brute (États-
Unis, Portugal, Grèce, France), en ligne avec son modèle d’affaires
dans les énergies renouvelables.
```

**[S5] TotalEnergies | pages 177** (`TotalEnergies-2025-00909`)

```text
déployés sur l’ensemble des actifs Amont opérés, et fait appel à des
technologies éprouvées telles que des capteurs loT(8), des caméras
infrarouges, des débitmètres et des systèmes de surveillance prédictive
des émissions placés au niveau des sources de combustion.
Tous les méthaniers affrétés par TotalEnergies utilisent le GNL comme
carburant. Par ailleurs, TotalEnergies soutient activement les efforts de
l’industrie pour réduire le méthane slip (émission de méthane imbrûlé
dans les moteurs) et a rejoint en février 2024 l’initiative MAMII (Methane
Abatement in Maritime Innovation Initiative).
b. Tendre vers zéro émission de méthane
En 2025, un Methane Tracking Center (MTC), situé à Pau, a été créé
pour centraliser et consolider les données issues des différents moyens
de détection au niveau mondial qu’ils soient périodiques ou continus et
en temps réel. Grâce à des outils digitaux et au savoir-faire de l’équipe
constituée d’une dizaine d’experts, le MTC analyse les données, alerte
les opérateurs et apporte un soutien en cas de besoin.
Avec un pouvoir réchauffant 30 fois plus élevé que le CO2 et une courte
durée de vie dans l’atmosphère(3), le méthane est un gaz à effet de serre
dont la réduction rapide est considérée comme l’un des leviers les plus
efficaces pour avoir un impact à court terme sur le réchauffement
climatique. Ainsi, le Global Methane Pledge – lancé lors de la COP26 et
signé par plus de 150 pays – vise une réduction de 30% des émissions
de méthane tous secteurs confondus (agriculture, déchets, énergie) en
```

**[S6] TotalEnergies | pages 304** (`TotalEnergies-2025-01487`)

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

**[S7] TotalEnergies | pages 342** (`TotalEnergies-2025-01697`)

```text
brûlage, les évents, la combustion stationnaire et la détection continue
en temps réel pour identifier d’éventuelles émissions fugitives.
Actions de réduction du brûlage
Entre 2010 et 2020, TotalEnergies a réduit de près de moitié ses
émissions de méthane de ses actifs opérés. Ces émissions de méthane
opérées sont ensuite passées de 64 kt CH4 en 2020 à 22,5 kt CH4 en
2025, soit une réduction de 65%, dépassant l’objectif de 60% de
réduction entre 2020 et 2025. TotalEnergies se fixe un nouvel objectif de
-70% en 2026, en bonne voie pour atteindre son objectif de réduction de
80% en 2030 ou plus tôt, par rapport à 2020. En termes d’intensité des
émissions de méthane(1) sur la production pétrolière et gazière opérée,
TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif
2030 de passer sous le seuil de 0,1%.
Émissions de méthane sur les sites opérés (kt CH4)
120
Réalisé
Emissions fugitives, Combustion
Lors du brûlage, la combustion du gaz au niveau de la torche est
incomplète et de l’ordre de 2% du gaz envoyé à la torche n’est pas brûlé,
le reste (98%) étant transformé en CO2 après combustion. Les actions de
réduction du brûlage décrites ci-dessous réduisent donc directement les
émissions de méthane.
-47%
vs 2010
Brûlage
Évents
Intensité méthane
0,15%
0,13%
Réalisé
-65%
64
0,11%
0,11%
0,10%
vs 2020
0,07%
Cible
-80%
29
34
42
49
vs 2020
22,5
L’élimination du brûlage de routine est une priorité pour baisser les
```

**[S8] TotalEnergies | pages 17, 18** (`TotalEnergies-2025-00044`)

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

**[S9] TotalEnergies | pages 29** (`TotalEnergies-2025-00097`)

```text
Présentation de la Compagnie – Rapport intégré
Climat et énergie durable
1
constituée d’une dizaine d’experts, le MTC analyse les données, alerte
les opérateurs et apporte un soutien en cas de besoin.
Le secteur du pétrole et du gaz dispose de technologies, de
compétences techniques et de capacités opérationnelles nécessaires
pour agir rapidement sur les émissions de méthane issues de ses
opérations. TotalEnergies considère qu’il est de la responsabilité de ce
secteur de réduire ses émissions de méthane pour tendre vers presque
zéro émission de méthane dès 2030 et entend jouer un rôle de leader
dans l’industrie sur le méthane.
Progrès depuis 2010
Les technologies utilisées sur les sites opérés de TotalEnergies ont été
testées et validées au préalable sur la plateforme interne TADI
(TotalEnergies Anomalies Detection Initiative), située à Lacq, qui est
l’une des deux plateformes au monde de tests avec METEC(5) de
l’Université d’État du Colorado aux États-Unis. TADI et METEC ont co-
publié(6) en avril 2025 un protocole international d’évaluation des
technologies de détection et de quantification de méthane, illustrant la
volonté de la Compagnie de favoriser la collaboration internationale pour
l’évaluation harmonisée des technologies de mesure et détection des
émissions de méthane.
Actions de réduction par sources d’émissions de
méthane
Entre 2010 et 2020, TotalEnergies a réduit de près de moitié les
émissions de méthane de ses actifs opérés. Ces émissions sont ensuite
passées de 64 kt CH4 en 2020 à 22,5 kt CH4 en 2025, soit une réduction
de 65%, dépassant l’objectif de 60% de réduction entre 2020 et 2025.
TotalEnergies se fixe un nouvel objectif de -70% en 2026, en bonne voie
```

**[S10] TotalEnergies | pages 86** (`TotalEnergies-2025-00389`)

```text
émissions de GES 100% opérées à moins de 37 Mt CO2e d’ici 2025,
objectif dépassé en 2025 et 25-30 Mt CO2e d’ici 2030 en se concentrant
sur 4 leviers principaux :
– l’amélioration de l’efficacité énergétique, dans le cadre du programme
2.0(1)), initiative à laquelle TotalEnergies a souscrit en novembre 2020.
Dans ce cadre, en 2025, l’IMEO (International Methane Emissions
Observatory) – UNEP (United Nations Environment Programme) a,
pour la cinquième année consécutive, reconnu les efforts de
TotalEnergies dans la réduction des émissions de méthane confirmant
son statut de « Gold Standard » (se reporter au point 1.3.3.4 du
chapitre 1). Aux multiples campagnes de détection et de mesure du
méthane
utilisant
la
technologie
AUSEA
(Airborn
Ultralight
Spectrometer Environmental Application) sur ses actifs opérés, s’est
ajoutée la mise en place d’équipements de détection continue et en
temps réel, permettant une meilleure compréhension des sources
d’émissions et conduisant à des actions d’atténuation.
de 1 milliard de dollars lancé par la Compagnie sur la période 2023-
2025 et du programme additionnel annoncé en 2024 sur la période
2026-2028 de 1 milliard de dollars également ;
– l’électrification et la fourniture d’énergie renouvelable aux installations ;
– la réduction du brûlage de routine en vue de son élimination
d’ici 2030 ;
– la réduction des émissions de méthane afin de contribuer à l’objectif
TotalEnergies a déployé avec succès ses drones AUSEA auprès de
partenaires en suivant les accords de coopération avec les sociétés
nationales pétrolières et gazières et d’autres acteurs industriels
```

</details>

**Preuves de référence** (pages du PDF) :

- t-tte-12#1 : p28 : « …ion de 43 km. Une centrale solaire de 14 MW a été construite et 1.3.3.4 Tendre vers zéro émission de méthane signé par plus de 150 pays – vise une réduction de 30% des émissions de méthane tous secteurs confondus (agriculture, déchets, énergie) en 2030 par rapport à 2020 et les experts estiment l’impact d’une réductio… » ; p177 : « …ipe constituée d’une dizaine d’experts, le MTC analyse les données, alerte les opérateurs et apporte un soutien en cas de besoin. Avec un pouvoir réchauffant 30 fois plus élevé que le CO2 et une courte durée de vie dans l’atmosphère(3), le méthane est un gaz à effet de serre dont la réduction rapide est considérée co… » ; p341 : « …ore également l’efficacité opérationnelle en prolongeant la durée de vie des équipements et en réduisant les coûts de maintenance. Avec un pouvoir réchauffant 30 fois plus élevé que le CO2 et une courte durée de vie dans l’atmosphère(1), le méthane est un gaz à effet de serre dont la réduction rapide est considérée co… »
- t-tte-12#2 : p17 : « …ce domaine. Ces conclusions scientifiques sont étroitement liées à l’inertie du système énergétique, qui dépend encore des combustibles fossiles pour près de 80% de son énergie : malgré le déploiement massif de l’énergie solaire et éolienne, le charbon joue toujours un rôle dominant dans la production d’électricité e… » ; p174 : « …re les émissions de ses activités : elle vise une réduction nette de 40% de ses émissions opérées (Scope 1+2) en 2030 par rapport à 2015, et une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. – Un pilier Integrated Power : la Compagnie construit un portefeuille TotalEnerg… » ; p175 : « …du monde, les véhicules électriques. Pourtant, la part des combustibles fossiles dans le mix énergétique global n’a pratiquement pas évolué (passant de 82% à 80%), car les sources d’énergie plus propres n’ont pas remplacé les énergies traditionnelles, mais ont surtout été ajoutées au système existant pour répondre à… » ; p181 : « …s directes de méthane(2), compte tenu de son pouvoir de réchauffement plus important que le CO2. Cette cible est une réduction de 70% entre 2020 et 2026, et de 80% entre 2020 et 2030 ou plus tôt sur les installations opérées de la Compagnie. – Réduire l’intensité des émissions de méthane(3) en dessous de 0,1% du gaz com… » ; p303 : « …re les émissions de ses activités : elle vise une réduction nette de 40% de ses émissions opérées (Scope 1+2) en 2030 par rapport à 2015, et une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. – Un pilier Integrated Power : la Compagnie construit un portefeuille compétitif… » ; p304 : « …en matière de réduction des émissions au niveau mondial : une réduction nette de 40% des émissions opérées de Scope 1+2 par rapport à 2015, une réduction de 80% des émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020 et une réduction de 25% de l’intensité carbone sur le cycle de vie (IC – Scope 1+2+3… » ; p314 : « …ons de méthane de la Compagnie|Impact négatif|La Compagnie a pour objectif de baisser les émissions de méthane de ses installations| |**Compagnie**||opérées de 80% entre 2020 et 2030 ou plus tôt, et maintenir l’intensité des émissions de<br>méthane en dessous de 0,1% du gaz commercial produit sur les installations| |CT -… » ; p347 : « …s directes de méthane(2), compte tenu de son pouvoir de réchauffement plus important que le CO2. Cette cible est une réduction de 70% entre 2020 et 2026, et de 80% entre 2020 et 2030 ou plus tôt sur les installations opérées de la Compagnie. – Réduire l’intensité des émissions de méthane(3) en dessous de 0,1% du gaz comm… »
- t-tte-12#3 : p13 : « …nsommation nette d’énergie primaire : 150 TWh (périmètre Réduction des émissions de méthane(4) des installations opérées opéré) de 50% entre 2010 et 2020 et de 65% entre 2020 et 2025 Émissions de GES Scope 3(5) à 335 Mt CO2e en 2025, en baisse par rapport à 2015 Réduction des émissions de GES Scope 3 des produits pétroli… » ; p29 : « …e moitié les émissions de méthane de ses actifs opérés. Ces émissions sont ensuite passées de 64 kt CH4 en 2020 à 22,5 kt CH4 en 2025, soit une réduction de 65%, dépassant l’objectif de 60% de réduction entre 2020 et 2025. TotalEnergies se fixe un nouvel objectif de -70% en 2026, en bonne voie pour atteindre son obj… » ; p86 : « …ations de la Compagnie, au plus tard d’ici 2030. En 2025, l’intensité des émissions de méthane a été inférieure à 0,1% et par ailleurs la Compagnie a atteint 65% de réduction de ses émissions méthane opérées par rapport à 2020, dépassant ainsi l’objectif de 60% qu’elle s’était fixé. Pour continuer sa progression vers… » ; p95 : « …ssé en 2025 son objectif de réduction des émissions de méthane sur ses actifs opérés par rapport à 2020, déjà renforcé en 2024 de -50% à -60%, en atteignant -65%(1), et ambitionne une baisse de 80% en 2030. Dans le secteur des gaz bas carbone, la Compagnie entend développer la production et la commercialisation de bi… » ; p337 : « …cours à des projets de puits de carbone fondés sur la nature avant 2030). En 2025, les émissions de méthane opérées étaient de 22,5 kt CH4, soit une baisse de 65% par rapport à 2020. Émissions de méthane des installations opérées (kt CH4) 60 40 -55% -65% 20 -80% 0 2030 2025 2024 2020 (1) Se reporter au glossaire pour la… »

### Correctness

- [ ] oui [ ] non — [t-tte-12#1] (requis) Réduction visée par le Global Methane Pledge entre 2020 et 2030 — valeur : 30 % — période : 2020-2030 ; périmètre : tous secteurs → **correct**, contexte : oui — La réponse indique correctement l'objectif de 30% de réduction du Global Methane Pledge pour 2030 par rapport à 2020.
- [ ] oui [ ] non — [t-tte-12#2] (requis) Réduction visée par TotalEnergies entre 2020 et 2030 — valeur : 80 % — période : 2020-2030 ; périmètre : installations opérées → **correct**, contexte : oui — La réponse mentionne correctement l'objectif de 80% de réduction des émissions opérées de méthane de TotalEnergies pour 2030 par rapport à 2020.
- [ ] oui [ ] non — [t-tte-12#3] (requis) Réduction atteinte à fin 2025 par rapport à 2020 — valeur : 65 % — période : 2020-2025 ; périmètre : installations opérées → **correct**, contexte : oui — La réponse indique correctement la réduction de 65% des émissions de méthane des actifs opérés entre 2020 et 2025.
- [ ] oui [ ] non — affirmation supplémentaire « Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de 0,1%. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le Global Methane Pledge vise une réduction de 30% des émissions de méthane tous secteurs confondus en 2030 par rapport à 2020. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « TotalEnergies vise une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025, soit une réduction de 65%. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de 0,1%. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le Global Methane Pledge vise une réduction de 30% des émissions de méthane tous secteurs confondus en 2030 par rapport à 2020. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « TotalEnergies vise une réduction de 80% de ses émissions opérées de méthane en 2030 ou plus tôt par rapport à 2020. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Les émissions de méthane des actifs opérés de TotalEnergies sont passées de 64 ktCH4 en 2020 à 22,5 ktCH4 en 2025, soit une réduction de 65%. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « En termes d'intensité des émissions de méthane sur la production pétrolière et gazière opérée, TotalEnergies a atteint en 2025 0,07% et ainsi déjà atteint son objectif 2030 de passer sous le seuil de 0,1%. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S2] → utile

## 6. t-bnp-01 (réponse correcte, BNP Paribas)

**Question** : Quel montant BNP Paribas a-t-il cotisé en 2025 pour la retraite supplémentaire de son Directeur Général délégué Yann Gérardin ?

**Statut** `answer`. **Réponse** : BNP Paribas a cotisé 5 040 euros en 2025 pour le régime de retraite supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO]) de son Directeur Général délégué Yann Gérardin.

1. BNP Paribas a cotisé 5 040 euros en 2025 au titre du dispositif de retraite supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO]) pour Yann Gérardin, Directeur Général délégué. [sources : S3, S5]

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

- [ ] oui [ ] non — [t-bnp-01#1] (requis) Cotisations versées en 2025 au titre de la retraite supplémentaire de Yann Gérardin — valeur : 5040 € — période : 2025 ; périmètre : Yann Gérardin → **correct**, contexte : oui — La réponse indique correctement le montant de 5 040 euros versé en 2025 pour Yann Gérardin.
- [ ] oui [ ] non — [t-bnp-01#2] (optionnel) Il s'agit d'un dispositif à cotisations définies (PERO) ouvert à l'ensemble des salariés de BNP Paribas SA — période : 2025 ; périmètre : BNP Paribas SA → **correct**, contexte : oui — La réponse précise qu'il s'agit d'un dispositif à cotisations définies (PERO).

### Faithfulness

- [ ] oui [ ] non — « BNP Paribas a cotisé 5 040 euros en 2025 au titre du dispositif de retraite supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO]) pour Yann Gérardin, Directeur Général délégué. » → **non prouvé** par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « BNP Paribas a cotisé 5 040 euros en 2025 au titre du dispositif de retraite supplémentaire à cotisations définies (Plan d’Épargne Retraite Obligatoire [PERO]) pour Yann Gérardin, Directeur Général délégué. » → **non prouvée** par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → **inutile**
- [ ] oui [ ] non — affirmation 1, citation [S5] → **inutile**

## 7. t-lvmh-03 (réponse correcte, LVMH)

**Question** : Chez LVMH, qu'est-ce que Moët Hennessy s'est engagé à faire d'ici 2026 pour éviter que l'alcool ne touche les mineurs ?

**Statut** `answer`. **Réponse** : D'ici 2026, Moët Hennessy s'est engagé à atteindre 100 % des nouvelles étiquettes conformes (hors marchés domestiques) comprenant un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs, et à faire en sorte qu'aucun public mineur ne soit ciblé par ses publicités.

1. Atteindre 100 % des nouvelles étiquettes conformes en 2026 (hors marchés domestiques) [sources : S1, S10]
2. En 2026, 100 %* des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs (* Hors marchés domestiques) [sources : S6, S9]
3. En 2026, aucune publicité de Moët Hennessy ne cible de public mineur [sources : S6, S9]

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

- [ ] oui [ ] non — [t-lvmh-03#1] (requis) 100 % des étiquettes, hors marchés domestiques, porteront un logo ou message contre la vente et la consommation d'alcool aux mineurs — période : 2026 ; périmètre : Moët Hennessy → **correct**, contexte : oui — La réponse mentionne l'engagement d'atteindre 100 % des nouvelles étiquettes conformes d'ici 2026 (hors marchés domestiques) avec un logo ou message de prévention.
- [ ] oui [ ] non — [t-lvmh-03#2] (requis) Aucune publicité de Moët Hennessy ne ciblera un public mineur — période : 2026 ; périmètre : Moët Hennessy → **correct**, contexte : oui — La réponse indique explicitement que Moët Hennessy s'engage à ce qu'aucun public mineur ne soit ciblé par ses publicités d'ici 2026.
- [ ] oui [ ] non — [t-lvmh-03#3] (optionnel) 100 % des collaborateurs permanents marketing et communication formés au Code de publicité responsable — période : 2026 ; périmètre : Moët Hennessy → **absent**, contexte : oui — La réponse ne mentionne pas l'objectif de formation des collaborateurs permanents marketing et communication.

### Faithfulness

- [ ] oui [ ] non — « Atteindre 100 % des nouvelles étiquettes conformes en 2026 (hors marchés domestiques). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2026, 100 % des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs (hors marchés domestiques). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2026, aucune publicité de Moët Hennessy ne cible de public mineur. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Atteindre 100 % des nouvelles étiquettes conformes en 2026 (hors marchés domestiques) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S10] → utile
- [ ] oui [ ] non — affirmation 2 « En 2026, 100 %* des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs (* Hors marchés domestiques) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S6] → utile
- [ ] oui [ ] non — affirmation 2, citation [S9] → utile
- [ ] oui [ ] non — affirmation 3 « En 2026, aucune publicité de Moët Hennessy ne cible de public mineur » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S6] → utile
- [ ] oui [ ] non — affirmation 3, citation [S9] → utile

## 8. t-saf-07 (réponse correcte, Safran)

**Question** : Chez Safran, quel organe veille au respect de la charte d'éthique par les salariés, qui le préside et quel rôle joue-t-il quand une fraude est instruite ?

**Statut** `answer`. **Réponse** : Chez Safran, le comité conformité, éthique et antifraude (CCEAF) veille au respect de la charte d'éthique par les salariés. Il est placé sous la présidence de la Secrétaire Générale du Groupe (ou Secrétaire Général du Groupe). Lorsqu'une fraude est instruite, le CCEAF définit les règles régissant la répartition des tâches entre les acteurs du processus de caractérisation et d'instruction, est tenu informé de l'avancement du déploiement de ce processus, valide les options proposées par les directions qui les instruisent (comme le recours à une expertise externe) et donne toutes directives nécessaires à cet effet, prend connaissance et approuve les conclusions formulées à l'issue des instructions et enquêtes éventuelles, et s'assure que les acteurs en charge des enquêtes internes respectent strictement les droits des personnes impliquées.

1. Le comité conformité, éthique et antifraude est chargé de superviser le respect par les salariés du cadre général de conformité aux règles définies dans la charte d’éthique et l’évolution éventuelle des dispositifs [sources : S1]
2. Cette démarche est placée sous la présidence de la Secrétaire Générale du Groupe [sources : S1]
3. Cette démarche est placée sous la présidence du Secrétaire Général du Groupe, membre du comité exécutif du Groupe [sources : S2]
4. Il définit les règles qui régissent la répartition des tâches entre les acteurs concernés pour ce qui concerne le processus de caractérisation et d’instruction des cas de fraude ou comportement non éthique (avéré ou suspecté) [sources : S5]
5. Il est tenu informé de l’avancement du déploiement de ce processus [sources : S5]
6. Il valide les options qui lui sont proposées par les directions qui les instruisent (recours à une expertise externe, par exemple) et donne à cet effet toutes directives nécessaires [sources : S5]
7. Il prend connaissance et approuve les conclusions formulées à l’issue des instructions et enquêtes éventuelles [sources : S5]
8. Il s’assure que les acteurs en charge des enquêtes internes respectent strictement les droits des personnes impliquées (présomption d’innocence, protection du secret, protection des lanceurs d’alerte…) [sources : S5]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 434** (`Safran-2025-01643`)

```text
par l’alerte, qui peuvent présenter leur défense ;
◼un archivage et une destruction des données selon des modalités
précises après traitement.
Ce cadre assure une gestion éthique et transparente des
signalements en matière de droits humains au sein de toutes
les entités de Safran.
Le comité conformité, éthique et antifraude est chargé de
superviser le respect par les salariés du cadre général de
conformité aux règles définies dans la charte d’éthique et
l’évolution éventuelle des dispositifs, y compris en matière de
droits humains. Cette démarche est placée sous la présidence de
la Secrétaire Générale du Groupe, les responsabilités restant
affectées aux directions concernées. Les autres membres
permanents du comité sont le Directeur financier Groupe,
le  directeur du Développement international et des relations
institutionnelles, le Directeur Groupe des responsabilités humaines
et
sociétales,
la
Directrice
Groupe
Industrie,
Achats
et
Performance, le Directeur juridique Groupe, le directeur Éthique &
conformité, le directeur de la Sûreté Groupe, le directeur de l’Audit
et du contrôle interne, ainsi que le responsable du Contrôle interne
Groupe. Ce comité se réunit à deux reprises chaque année.
(1)
Accessible via l’url suivante : https://ethics-safran-group.integrityline.fr/?lang=fr (ou /?lang=en pour l’accès en anglais ou /?lang=es pour l’accès en espagnol)
et avec possibilité de demander l’anonymat. Pour l’Amérique du Nord (États-Unis, Canada et Mexique), il existe un dispositif complémentaire  :
www.lighthouse-services.com/SafranHelpline.
432
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S2] Safran | pages 448** (`Safran-2025-01709`)

```text
◼l’écoute des parties prenantes  : actionnaires, fournisseurs,
L’intégrité et l’éthique sont des valeurs cardinales de Safran,
l’ensemble des dirigeants et collaborateurs du Groupe doivent
notamment à ce titre respecter les lois et réglementations
relatives à la lutte contre la corruption. Cela n’est pas
négociable, même si cela peut conduire à renoncer à des
contrats et au chiffre d’affaires associé.
clients, partenaires et société civile.
Le comité conformité, éthique et antifraude (CCEAF)
Ces valeurs et exigences sont notamment rappelées par le
Directeur Général de Safran en préambule de la charte d’éthique
de Safran et du Code de conduite de Safran.
[G1-3 18b]
Le Groupe est convaincu qu’une gestion responsable des
affaires contribue à préserver sa réputation et participe à la
compétitivité et à l’attractivité de l’organisation. Safran prend
ainsi en compte le risque majeur de corruption en structurant
son programme anticorruption avec une gouvernance et des
processus adaptés.
Politique, programme et dispositif d’alerte éthique
[G1-1 10a]
Ce comité est chargé de superviser le respect par les salariés du
cadre général de conformité aux règles définies dans la charte
d’éthique et l’évolution éventuelle des dispositifs. Cette démarche
est placée sous la présidence du Secrétaire Général du Groupe,
membre du comité exécutif du Groupe, les responsabilités restant
affectées aux directions concernées. Les autres membres
permanents du comité sont le Directeur financier Groupe, le
Directeur Groupe International et relations institutionnelles, le
Directeur Groupe des responsabilités humaines et sociétales, la
```

**[S3] Safran | pages 22** (`Safran-2025-00036`)

```text
sur différents comités, dont le comité conformité,
éthique et anti-fraude, le conseil scientifique
et le comité d’orientation sur le climat.
COMITÉ CONFORMITÉ,
ÉTHIQUE ET ANTI-FRAUDE
Ce comité est chargé de superviser le respect
par les collaborateurs du cadre général de conformité
aux règles définies dans la charte d’éthique de Safran
et l’évolution éventuelle des dispositifs déployés
par le Groupe.
• Le comité exécutif garantit une application unifiée
de la stratégie de Safran dans toutes les entités
du Groupe. Il suit également sa performance
opérationnelle et assure la liaison avec les différentes
sociétés du Groupe.
• Le comité exécutif rassemble le Directeur Général,
les directeurs des fonctions transverses de la Société,
ainsi que les présidents des principales sociétés
opérationnelles du Groupe (filiales dites de rang 1).
Cette composition assure une représentativité de
toutes les activités du Groupe, ainsi que celle des
fonctions transverses centrales, en support de
l’activité opérationnelle. Sous l’autorité du Directeur
Général, le comité exécutif se réunit autant que de
besoin et a minima une fois par mois.
COMPOSITION DU COMITÉ EXÉCUTIF AU 31 DÉCEMBRE 2025 (1)
Éric Dalbiès
Directeur Groupe
Stratégie, R&T
et Innovation (2)
Pascal Bantegnie
Directeur Financier
Groupe
Frédéric Verger
Directeur Groupe Digital
et Systèmes
d’Information
Olivier Andriès
Directeur Général de
Safran et administrateur
Stéphane Dubois
Directeur Groupe
Responsabilités
Humaines et Sociétales
Bruno Bellanger
Président de Safran
Electrical & Power
Stéphane Cueille
Président de Safran
Aircraft Engines
Francois Bastin
```

**[S4] Safran | pages 448** (`Safran-2025-01710`)

```text
membre du comité exécutif du Groupe, les responsabilités restant
affectées aux directions concernées. Les autres membres
permanents du comité sont le Directeur financier Groupe, le
Directeur Groupe International et relations institutionnelles, le
Directeur Groupe des responsabilités humaines et sociétales, la
Directrice Groupe Industrie, achats et performance achats, la
Directrice Groupe Développement durable, le Directeur juridique
Groupe, la directrice Éthique & conformité Groupe, le directeur
de la Sûreté Groupe, le directeur de l’Audit et du contrôle
interne ainsi que le responsable du Contrôle Interne Groupe.
L’éthique dans la conduite des politiques et opérations de
Safran fait l’objet d’un engagement clair et constant du
Directeur Général de Safran  décrit dans sa charte d’éthique  :
« Afin que nos engagements soient tenus, l’implication de tous est
primordiale. Chacun de nous, quel que soit son rôle dans
l’entreprise, son entité de rattachement ou le pays dans lequel il ou
elle exerce, doit être irréprochable dans la réalisation de ses
activités. Aucun manquement à l’éthique ne peut être toléré chez
Safran tout comme chez l’ensemble de nos partenaires. »
Le CCEAF s’assure de la pertinence, de la complétude et de
l’efficacité des dispositifs (organisation, processus, procédures)
permettant de prévenir les risques correspondants aux différentes
catégories d’événements, tels qu’ils sont définis dans la
cartographie Safran « Fraudes et comportements non éthiques ».
Une politique définie par la charte d’éthique
Il définit les règles qui régissent la répartition des tâches entre
```

**[S5] Safran | pages 448** (`Safran-2025-01711`)

```text
catégories d’événements, tels qu’ils sont définis dans la
cartographie Safran « Fraudes et comportements non éthiques ».
Une politique définie par la charte d’éthique
Il définit les règles qui régissent la répartition des tâches entre
les acteurs concernés pour ce qui concerne le processus de
caractérisation et d’instruction des cas de fraude ou comportement
non éthique (avéré ou suspecté) ; il est tenu informé de l’avancement
du déploiement de ce processus ; il valide les options qui lui sont
proposées par les directions qui les instruisent (recours à une
expertise externe, par exemple) et donne à cet effet toutes
directives nécessaires. Il prend connaissance et approuve les
conclusions formulées à l’issue des instructions et enquêtes
éventuelles. Il s’assure que les acteurs en charge des enquêtes
internes respectent strictement les droits des personnes impliquées
(présomption d’innocence, protection du secret, protection des
lanceurs d’alerte…).
La politique éthique de Safran est définie par la charte
d’éthique  (1), socle sur lequel s’appuient des politiques et règles
internes notamment un Code de conduite de prévention et
détection des faits de corruption qui intègre l’ensemble des
exigences des conventions internationales (notamment la
convention des Nations Unies contre la corruption) et des
législations/réglementations
nationales
opposables
aux
activités du Groupe dans ce domaine, une charte de prévention
et de gestion des conflits d’intérêts, une politique antifraude,
une charte d’achats responsables, une politique sur la
protection des données personnelles et une politique sur la
santé, la sécurité et l’environnement.
(1)
```

**[S6] Safran | pages 433** (`Safran-2025-01636`)

```text
Politiques liées aux droits humains des effectifs
de l’entreprise
[S1-1 19] [ESRS 2 MDR-P]
Safran dispose de plusieurs politiques et chartes relatives à des
thématiques propres aux droits humains au travail, et notamment :
la politique santé, sécurité et environnement, la politique
d’achats responsables, la charte d’éthique, le Code de conduite
de prévention et de détection des faits de corruption, la charte
de la diversité, la politique données personnelles, la charte de
neutralité, la politique culture juste et équitable, les fondamentaux
RH et le référentiel comportemental Safran Together.
Par ailleurs, le Groupe étant soumis à la loi n°  2017-399 du
27 mars 2017 relative au devoir de vigilance des sociétés mères, il
s’est doté d’un dispositif de conformité, piloté par la direction
Éthique  &  conformité du Groupe, placée sous l’autorité de la
Secrétaire Générale du Groupe, membre du comité exécutif du
Groupe. Cette direction coordonne et déploie le plan de
vigilance, incluant notamment les droits humains au travail, en
collaboration avec les directions Audit et contrôle interne,
Climat, Achats responsables, juridique, Diversité, Risques et
assurances, Développement durable, Secrétariat du Conseil
d’administration, Santé sécurité et environnement. Chaque
direction établit des politiques et des actions visant à prévenir
au mieux les risques. Le plan est validé et suivi régulièrement par
le comité conformité, éthique et antifraude.
Afin d’assurer la mise en œuvre opérationnelle du devoir de
vigilance, y compris quant au respect des droits humains au
travail, une cartographie des risques potentiels d’impact pour
```

**[S7] Safran | pages 448, 449** (`Safran-2025-01712`)

```text
activités du Groupe dans ce domaine, une charte de prévention
et de gestion des conflits d’intérêts, une politique antifraude,
une charte d’achats responsables, une politique sur la
protection des données personnelles et une politique sur la
santé, la sécurité et l’environnement.
(1)
La charte d’éthique Safran est consultable sur le site safran-group.com.
446
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
État de durabilité — Gouvernance (ESRS G1)
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
Traitement des signalements
Le processus de traitement des signalements peut faire l’objet
d’un audit interne ou externe afin d’en contrôler l’efficacité.
Le CCEAF a la responsabilité d’assurer la supervision et le contrôle
effectif de la bonne mise en œuvre de la politique décrite dans
ce paragraphe.
La direction Audit et contrôle interne (DACI) coordonne le
dispositif à l’échelle du Groupe. Elle organise la collecte et le
traitement des signalements, et en rend régulièrement compte
au CCEAF ainsi qu’au comité d’audit et des risques du Conseil
d’administration.
Chaque filiale de plus de 50 salariés doit adapter la procédure à
ses règles internes et désigner les personnes qualifiées,
notamment les responsables du contrôle interne, pour traiter
les signalements.
En complément du dispositif existant en matière d’éthique, le
Groupe a  décidé de se doter d’une gouvernance dédiée à
l’éthique de l’utilisation de l’intelligence artificielle (IA) en
mettant en place en 2025 un comité de supervision et d’éthique
de l’IA. Ce comité a pour mission de s’assurer que les actions
```

**[S8] Safran | pages 454** (`Safran-2025-01736`)

```text
fiscales et leur fournir les informations nécessaires à leurs
contrôles.
Safran applique avec rigueur les directives de la Haute Autorité
de la transparence de la vie publique (HATVP) (déclaration des
activités de défense d’intérêt) ainsi que l’ensemble des règles et
procédures internes relatives à l’éthique professionnelle et la lutte
contre la corruption. Safran  déclare également ses activités de
défense d’intérêt pratiquées à Bruxelles sur le registre de la
Commission européenne (numéro d’identification : 764184537594-67).
La fonction fiscale, dirigée par la directrice fiscale Groupe, relève
directement du directeur financier, membre du comité exécutif
du Groupe. Une équipe fiscale est dédiée aux opérations du
Groupe. Les processus fiscaux sont revus chaque année à
travers le management global des risques (cf. § 4.1).
Ces mesures font l’objet de formations régulières à destination
de l’ensemble des salariés du Groupe et sont obligatoires pour
l’ensemble des collaborateurs de la DIRI. S’agissant de la
défense d’intérêt, Safran applique strictement une charte
interne de la défense d’intérêt responsable par laquelle Safran
s’engage à respecter rigoureusement les dispositions du droit
national applicables en la matière et les dispositions du droit
français et de l’UE en particulier.
Safran n’emploie pas de cabinet pour accompagner sa politique
d’influence, conduite en interne, en s’appuyant par ailleurs sur
l’action conduite par les associations professionnelles auxquelles
Safran est adhérent comme France Industrie.
Le Groupe entretient une collaboration proactive avec les
autorités fiscales. Safran respecte les principes de fiscalité
internationale définis par l’Organisation de coopération et de
```

**[S9] Safran | pages 329** (`Safran-2025-01188`)

```text
Safran est confronté aux risques liés à la corruption, tant par la
nature de ses activités que du fait de son empreinte internationale.
Cette exposition large va de la corruption active directe et indirecte
à la corruption passive avec des conséquences financières,
réputationnelles et pénales potentiellement importantes tant pour
le Groupe que pour ses salariés.
Safran conduit ses activités en respectant les plus hauts
standards de transparence, d’intégrité, probité et d’exigence
professionnelle sans tolérance aucune et en s’appuyant sur des
valeurs et une éthique partagées par l’ensemble de ses salariés.
Dans un souci constant d’amélioration continue, comme précisé
au §  5.1.4.3, les plans d’action du Groupe en matière d’éthique
des affaires et de  prévention de la corruption et du trafic
d’influence sont complétés et renforcés régulièrement. Un
programme robuste de prévention et de détection des risques
de corruption active ou passive, directe ou indirecte, fondé sur
un principe de « tolérance zéro » est en place.
Safran a mis en place différents canaux de signalement de
fraude ou de comportement non éthique. En 2025, le Groupe a
fait évoluer son dispositif et déployé une nouvelle plateforme
digitale dédiée afin de faciliter la gestion des alertes éthiques et
d’accroître l’efficacité du dispositif. Cette interface simplifie le
processus de signalement et offre à l’ensemble des parties
prenantes internes et externes de Safran un accès sécurisé pour
soumettre et suivre leurs alertes, cf. §  5.1.4.3.2 (https://ethics-
safran-group.integrityline.fr/).
```

**[S10] Safran | pages 436, 437** (`Safran-2025-01654`)

```text
◼reconnaître les contributions positives à la prévention des
risques et encourager une culture apprenante ;
◼promouvoir et garantir le respect des engagements éthiques
Safran a formalisé ses engagements en matière d’achats
responsables en mettant en place une politique achats
responsables disponible sur le site Internet du Groupe, une
charte d’éthique, un Code de conduite de prévention et de
détection des faits de corruption et un ensemble de procédures
encadrant le processus « acheter » de Safran.
dans toute la chaîne d’activités du Groupe, y compris pour les
fournisseurs, prestataires, sous-traitants et distributeurs ;
◼signaler et gérer toutes déviations aux règles éthiques, soutenir
les acteurs impliqués et protéger les lanceurs d’alerte.
En 2025, Safran a mis à disposition des traductions complémentaires
de la politique afin d’assurer sa compréhension par l’ensemble
des parties prenantes dans le monde.
Safran a une politique éthique composée de la charte d’éthique,
du Code de conduite de prévention et de détection des faits de
corruption et de la politique antifraude. La charte d’éthique
formalise les valeurs et principes de référence communs du
Groupe. Elle constitue le socle sur lequel s’appuie l’ensemble des
politiques, chartes, procédures, référentiels, codes de conduite et
guides internes adoptés par le Groupe dans le domaine de l’éthique
et des comportements à adopter. Dans cette charte d’éthique,
434
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
État de durabilité — Social
5
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-07#1 : p448 (fait texte : voir la page)
- t-saf-07#2 : p316 (fait texte : voir la page) ; p448 (fait texte : voir la page)
- t-saf-07#3 : p448 (fait texte : voir la page)
- t-saf-07#4 : p448 (fait texte : voir la page)

### Correctness

- [ ] oui [ ] non — [t-saf-07#1] (requis) L'organe est le comité conformité, éthique et antifraude (CCEAF) — périmètre : Safran → **correct**, contexte : oui — L'assistant identifie correctement le comité conformité, éthique et antifraude (CCEAF) comme l'organe en charge.
- [ ] oui [ ] non — [t-saf-07#2] (requis) Il est présidé par le Secrétaire Général du Groupe — périmètre : Safran → **correct**, contexte : oui — L'assistant indique qu'il est présidé par le Secrétaire Général du Groupe.
- [ ] oui [ ] non — [t-saf-07#3] (requis) Il approuve les conclusions des instructions et enquêtes — périmètre : cas de fraude ou comportement non éthique → **correct**, contexte : oui — L'assistant précise que le comité prend connaissance et approuve les conclusions des instructions et enquêtes.
- [ ] oui [ ] non — [t-saf-07#4] (optionnel) Il s'assure que les enquêteurs internes respectent les droits des personnes impliquées — périmètre : enquêtes internes → **correct**, contexte : oui — L'assistant mentionne que le comité s'assure du respect des droits des personnes impliquées lors des enquêtes internes.
- [ ] oui [ ] non — affirmation supplémentaire « Le CCEAF définit les règles régissant la répartition des tâches entre les acteurs du processus de caractérisation et d'instruction. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Le CCEAF est tenu informé de l'avancement du déploiement de ce processus. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Le CCEAF valide les options proposées par les directions qui les instruisent (comme le recours à une expertise externe) et donne toutes directives nécessaires à cet effet. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le comité conformité, éthique et antifraude est chargé de superviser le respect par les salariés du cadre général de conformité aux règles définies dans la charte d’éthique et l’évolution éventuelle des dispositifs. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette démarche est placée sous la présidence de la Secrétaire Générale du Groupe. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Cette démarche est placée sous la présidence du Secrétaire Général du Groupe, membre du comité exécutif du Groupe. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Il définit les règles qui régissent la répartition des tâches entre les acteurs concernés pour ce qui concerne le processus de caractérisation et d’instruction des cas de fraude ou comportement non éthique (avéré ou suspecté). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Il est tenu informé de l’avancement du déploiement de ce processus. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Il valide les options qui lui sont proposées par les directions qui les instruisent (recours à une expertise externe, par exemple) et donne à cet effet toutes directives nécessaires. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Il prend connaissance et approuve les conclusions formulées à l’issue des instructions et enquêtes éventuelles. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Il s’assure que les acteurs en charge des enquêtes internes respectent strictement les droits des personnes impliquées (présomption d’innocence, protection du secret, protection des lanceurs d’alerte…). » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le comité conformité, éthique et antifraude est chargé de superviser le respect par les salariés du cadre général de conformité aux règles définies dans la charte d’éthique et l’évolution éventuelle des dispositifs » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Cette démarche est placée sous la présidence de la Secrétaire Générale du Groupe » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « Cette démarche est placée sous la présidence du Secrétaire Général du Groupe, membre du comité exécutif du Groupe » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « Il définit les règles qui régissent la répartition des tâches entre les acteurs concernés pour ce qui concerne le processus de caractérisation et d’instruction des cas de fraude ou comportement non éthique (avéré ou suspecté) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S5] → utile
- [ ] oui [ ] non — affirmation 5 « Il est tenu informé de l’avancement du déploiement de ce processus » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S5] → utile
- [ ] oui [ ] non — affirmation 6 « Il valide les options qui lui sont proposées par les directions qui les instruisent (recours à une expertise externe, par exemple) et donne à cet effet toutes directives nécessaires » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 6, citation [S5] → utile
- [ ] oui [ ] non — affirmation 7 « Il prend connaissance et approuve les conclusions formulées à l’issue des instructions et enquêtes éventuelles » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 7, citation [S5] → utile
- [ ] oui [ ] non — affirmation 8 « Il s’assure que les acteurs en charge des enquêtes internes respectent strictement les droits des personnes impliquées (présomption d’innocence, protection du secret, protection des lanceurs d’alerte…) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 8, citation [S5] → utile

## 9. t-bnp-17 (réponse partielle, BNP Paribas)

**Question** : Quel score de Net Promoter Score les banques commerciales de BNP Paribas ont-elles obtenu en 2025 ?

**Statut** `partial`. **Réponse** : En 2025, le score NPS des banques commerciales de BNP Paribas est en hausse pour un tiers d'entre elles et pour la moitié d'entre elles auprès des clients mass-affluent. En banque privée, le NPS se maintient au-dessus du marché dans les trois entités, avec 2 à 20 points d'écart avec le marché (10 à 24 points d'écart pour les clients mass-affluent). Le chiffre exact du score NPS n'est pas fourni.

1. le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass‑affluent [sources : S1]
2. en banque privée, le NPS se maintient au‑dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL‑BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart auprès des clients mass‑affluent) [sources : S1]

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

**[S8] BNP Paribas | pages 158** (`BNP_Paribas-2025-00651`)

```text
Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS
156
|En millions d’euros<br>Commercial, Personal Banking & Services – hors effets PEL/CEL<br>Produit net bancaire<br>Frais de gestion<br>Résultat brut d’exploitation<br>Coût du risque & autres<br>Résultat d’exploitation<br>QP du résultat net des sociétés mises en équivalence<br>Autres éléments hors exploitation<br>Résultat avant impôt<br>Résultat attribuable à la GIP<br>Résultat avant impôt de CPBS<br>Coefficient d’exploitation<br>Fonds propres alloués (Md€, sur la période cumulée ; incluant 2/3 de la Banque Privée)|2025 2024 2025/2024<br>27 490 26 775 + 2,7 %<br>(16 459) (16 304) + 1,0 %<br>11 031 10 471 + 5,3 %<br>(3 058) (3 198) - 4,4 %<br>7 973 7 273 + 9,6 %<br>423 409 + 3,5 %<br>(222) (298) - 25,5 %<br>8 174 7 383 + 10,7 %<br>(361) (349) + 3,5 %<br>7 812 7 034 + 11,1 %<br>59,9 % 60,9 % - 1,0 pt<br>56,2 55,5 + 1,2 %|
|---|---|
|_Incluant 100_ _% de la Banque Privée pour les lignes Produit net bancaire à Résultat avant impôt._||
```

**[S9] BNP Paribas | pages 157, 158** (`BNP_Paribas-2025-00647`)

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

**[S10] BNP Paribas | pages 7, 8** (`BNP_Paribas-2025-00012`)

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

</details>

**Preuves de référence** (pages du PDF) :

- aucune : question sans réponse dans le corpus

### Correctness

- [ ] oui [ ] non — affirmation supplémentaire « le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass‑affluent » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « en banque privée, le NPS se maintient au‑dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL‑BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart auprès des clients mass‑affluent) » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le score NPS est en hausse pour un tiers des banques commerciales en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le score NPS est en hausse pour la moitié des banques commerciales auprès des clients mass-affluent en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En banque privée, le NPS se maintient au-dessus du marché dans les trois entités. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les trois entités de banque privée sont BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking et BNL-BNP Paribas Private Banking. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le NPS en banque privée présente 2 à 20 points d'écart avec le marché. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le NPS en banque privée présente 10 à 24 points d'écart avec le marché auprès des clients mass-affluent. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « le score NPS est en hausse pour un tiers des banques commerciales en 2025 et pour la moitié d’entre elles auprès des clients mass‑affluent » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « en banque privée, le NPS se maintient au‑dessus du marché dans les trois entités (BNP Paribas Banque Privée, BNP Paribas Fortis Private Banking, BNL‑BNP Paribas Private Banking), avec 2 à 20 points d’écart avec le marché (10 à 24 points d’écart auprès des clients mass‑affluent) » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 10. t-lvmh-14 (réponse partielle, LVMH)

**Question** : Quel pourcentage d'intérêt le groupe détient-il dans la société Orient Express SAS, et comment la consolide-t-il ?

**Statut** `partial`. **Réponse** : Réponse pour LVMH (indice dans la question : « orient express »). En juin 2024, LVMH et Accor avaient conclu un partenariat stratégique en vue d'accélérer le développement d'Orient Express, notamment au travers de l'exploitation de trains, d'hôtels et de voiliers.

1. En juin 2024, LVMH et Accor avaient conclu un partenariat stratégique en vue d'accélérer le développement d'Orient Express, notamment au travers de l'exploitation de trains, d'hôtels et de voiliers. [sources : S3]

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

- [ ] oui [ ] non — [t-lvmh-14#1] (requis) Pourcentage d'intérêt dans Orient Express SAS — valeur : 50 % — période : 31/12/2025 ; périmètre : liste des sociétés consolidées → **absent**, contexte : non — Les extraits ne mentionnent pas le pourcentage de détention de 50% dans Orient Express SAS.
- [ ] oui [ ] non — [t-lvmh-14#2] (requis) La société est consolidée par intégration globale — période : 31/12/2025 ; périmètre : Orient Express SAS → **absent**, contexte : non — Les extraits ne précisent pas la méthode de consolidation d'Orient Express SAS.
- [ ] oui [ ] non — affirmation supplémentaire « En juin 2024, LVMH et Accor avaient conclu un partenariat stratégique en vue d’accélérer le développement d’Orient Express, notamment au travers de l’exploitation de trains, d’hôtels et de voiliers. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « En juin 2024, LVMH et Accor avaient conclu un partenariat stratégique en vue d'accélérer le développement d'Orient Express, notamment au travers de l'exploitation de trains, d'hôtels et de voiliers. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En juin 2024, LVMH et Accor avaient conclu un partenariat stratégique en vue d'accélérer le développement d'Orient Express, notamment au travers de l'exploitation de trains, d'hôtels et de voiliers. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile

## 11. t-saf-11 (réponse partielle, Safran)

**Question** : Quelle part de femmes parmi ses cadres dirigeants Safran veut-il atteindre fin 2027 dans son plan d'actions de performance 2025, et quel écart restait-il à combler à fin 2025 ?

**Statut** `partial`. **Réponse** : Safran s'est fixé un objectif de 24 % de femmes parmi les cadres dirigeants pour 2025, puis vise 26 % d'ici fin 2026. L'objectif pour fin 2027 n'est pas mentionné dans les documents. Fin 2025, le taux atteint était de 24,6 %, dépassant ainsi l'objectif de 2025.

1. Un nouvel objectif de 24 % de femmes parmi les cadres dirigeants a été fixé pour 2025. [sources : S1]
2. Le Groupe vise, d’ici fin 2026, à ce que 26 % de femmes occupent des rôles au sein des cadres dirigeants. [sources : S1]
3. Le taux de femmes parmi les cadres dirigeants au 31 décembre 2025 était de 24,6 %. [sources : S1]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 125** (`Safran-2025-00406`)

```text
une culture d’entreprise inclusive. La diversité et l’inclusion sont
des marqueurs de l’identité du Groupe. Elles favorisent le
bien‑être, le développement et l'engagement en permettant à
chacun et chacune de se sentir respectés, acceptés et valorisés
au sein du Groupe. Elles sont également une source d’innovation
et de réussite pour le Groupe.
Safran s’était donné pour objectif initial d’atteindre 22  % de
femmes parmi les cadres dirigeants (1) de l’ensemble du Groupe
en 2025. Le taux ayant progressé de 19,5 % en 2023 à 22 % en
2024, permettant ainsi d'atteindre l'objectif initial, un nouvel
objectif de 24 % de femmes parmi les cadres dirigeants a été
fixé pour 2025.
Le taux de femmes parmi les cadres dirigeants au 31 décembre
2025 était de 24,6 %.
La feuille de route Diversité  &  Inclusion, la charte éthique, les
actions de lutte contre le harcèlement ainsi que le modèle de
leadership de Safran, expriment clairement la conviction du
Groupe quant à la richesse qu’apporte la diversité des genres.
Le soutien de ces engagements fait également partie intégrante
de la responsabilité de chaque membre du comité exécutif et a
été renforcé depuis la validation en décembre 2022 de la feuille
de route Diversité & Inclusion.
Le Groupe vise, d’ici fin 2026, à ce que 26 % de femmes occupent
des rôles au sein des cadres dirigeants . Afin d’indiquer les efforts
du Groupe pour atteindre ces objectifs, des critères de
féminisation de la population dirigeante sont inclus, depuis 2022,
dans les objectifs de la rémunération long terme sous forme de
plans d’actions de performance, pour la population éligible.
2.2.4.3.2
```

**[S2] Safran | pages 420, 421** (`Safran-2025-01588`)

```text
public. Plusieurs générations de virtuoses ont aussi bénéficié
de partenariats durables avec des lieux emblématiques de la
scène classique, particulièrement investis dans la promotion
des jeunes artistes.
[S1-5] [S1-5 46]
◼Actions de mécénat
En complément des actions menées par les Fondations,
Safran soutient des initiatives concrètes à vocation éducative,
prioritairement orientées vers le renforcement des connaissances
en mathématiques et en sciences.
Safran s’était donné pour objectif initial d’atteindre 22  % de
femmes parmi les cadres dirigeants de l’ensemble du Groupe
en 2025. Le taux ayant progressé de 19,5 % en 2023 à 22 % en
2024 permettant d'atteindre l'objectif initial, un nouvel objectif de
24 % de femmes parmi les cadres dirigeants a été fixé pour 2025.
Par ailleurs, dans la continuité des actions d’urgence menées
au Maroc en 2023, Safran s’est également engagé en 2025
auprès de l’association Enfance Maghreb Avenir, avec le
lancement du programme Aérochance, destiné à ouvrir des
parcours de formation aux métiers de l’aéronautique pour
des jeunes très défavorisés.
418
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
État de durabilité — Social
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
[S1-5 47a] [S1-5 47b]
[S1-5 47c]
En 2025, les femmes représentaient :
◼30 % des effectifs (30 % en 2024) ;
◼36,6 % des salariés recrutés (37,3 % en 2024) ;
◼24,6 % des cadres dirigeants (22 % en 2024) ;
```

**[S3] Safran | pages 421** (`Safran-2025-01589`)

```text
[S1-5 47c]
En 2025, les femmes représentaient :
◼30 % des effectifs (30 % en 2024) ;
◼36,6 % des salariés recrutés (37,3 % en 2024) ;
◼24,6 % des cadres dirigeants (22 % en 2024) ;
◼27 % des cadres (information non publiée en 2024) ;
◼26,3 % du comité exécutif du Groupe (26,3 % en 2024) ;
◼50 % du Conseil d’administration (41,7 % en 2024) (cf. § 5.1.1.2).
Cet objectif est inscrit dans l’accord-cadre mondial sur la RSE
établi entre la fédération internationale de syndicats, IndustriALL
Global Union qui explicite notamment les engagements du
Groupe en matière de diversité et d’inclusion. Cet accord vise à
établir un cadre cohérent et transparent pour le respect des
droits fondamentaux des collaborateurs, quels que soient les
pays où le Groupe est implanté. Il permet à Safran de recueillir
les points de vue et les préoccupations de son personnel à
travers des mécanismes de dialogue social réguliers, assurant
ainsi un échange continu avec les représentants des travailleurs.
Cependant, le vivier de femmes dans le secteur de l’aéronautique
et de l’industrie en général reste limité notamment du fait du plus
faible nombre de femmes dans les écoles d’ingénieur et dans les
filières techniques dans la majorité des  pays dans lesquels le
Groupe opère.
Indicateurs de diversité
[S1-9] [S1-9 66a] [S1-9 AR71]
TABLEAU (EXEMPLE) : RÉPARTITION PAR GENRE (EN NOMBRE ET %) DES CADRES DIRIGEANTS*
*
```

**[S4] Safran | pages 177** (`Safran-2025-00612`)

```text
||le contexte de montée en cadence||en surperformance). Cet objectif, en|
||(« ramp‑up ») : TFAA à 2||surperformance, n’est considéré que comme<br>« atteint », du fait de 2 accidents sérieux|
||||intervenus en 2025.|
||◼RH/Diversité & Parité Homme/Femme :|_10 %_<br>_11 %_||
||●augmentation du nombre de femmes||●Diversité et Parité Homme/Femme : Le ratio de|
||cadres dirigeantes et dans les instances||femmes cadres dirigeantes est passé de 22 %|
||dirigeantes pour atteindre 24 %||en 2024 à 24,6 % en 2025 (+ 2,6 pts.),<br>en surperformance. Le taux de femmes<br>au comité exécutif est de 26,3 %|
||||au 31 décembre 2025.|
||●plan d’internationalisation du leadership<br>et de la culture du Groupe défini et<br>validé en comité exécutif||●Le projet « internationalisation » a été lancé<br>en 2025 et une feuille de route a été définie.<br>Cet objectif est atteint.|
||◼RSE : Mise en œuvre du nouveau reporting<br>(CSRD) : Publication du 1er rapport|_20 %_<br>_20 %_|◼L’objectif est atteint : le premier État de durabilité<br>de Safran a été publié et audité sans réserve|
||de durabilité du groupe et préparation||en 2025.|
```

**[S5] Safran | pages 163, 164** (`Safran-2025-00559`)

```text
|3<br>Pérenniser la performance financière et opérationnelle de la branche Intérieurs d’Avions (quantitatif et qualitatif)|10 %|
|4<br>Digital / Intelligence Artificielle (IA) / Cybersécurité (qualitatif et quantitatif) :||
|◼Digital / IA :||
|●Mener à bien 50 nouveaux projets d’IA ;||
|●Lancer une initiative  de Generative Design.||
|◼Systèmes d’Information / Cloud / Plan d’adoption :||
|●Atteindre 3 000 serveurs éligibles migrés dans le cloud ;||
2
GOUVERNEMENT D’ENTREPRISE
Politiques de rémunération et rémunérations des mandataires sociaux
2. Objectifs personnels 2026 (performances individuelles – qualitatif et quantitatif)*
Pondération
Pesant pour 35 % de la rémunération variable annuelle
5
RSE & RH (qualitatif et quantitatif) :
◼Sécurité : Maintien du taux de fréquence des accidents avec arrêt (TFAA) dans le contexte de montée
en cadence (« ramp-up ») : TFAA < ou = 2
◼RH/Diversité & Parité Homme/Femme :
●Internationalisation du leadership : Pourcentage d’internationaux parmi les cadres dirigeants au
31 décembre 2026 : 16 % vs 14 % au 31 décembre 2025 ;
●Augmentation du pourcentage de femmes parmi les cadres dirigeants pour atteindre 26 % (y compris
la Division Safran Actuation (activité Actionnement)) et dans les instances dirigeantes ;
◼Climat :
```

**[S6] Safran | pages 164** (`Safran-2025-00560`)

```text
31 décembre 2026 : 16 % vs 14 % au 31 décembre 2025 ;
●Augmentation du pourcentage de femmes parmi les cadres dirigeants pour atteindre 26 % (y compris
la Division Safran Actuation (activité Actionnement)) et dans les instances dirigeantes ;
◼Climat :
●Réduction des émissions de CO2 des scopes 1 et 2 de - 45 % par rapport à 2018 ;
●Poursuivre le déploiement du système de management de l’énergie (en intégrant les sites de la
Division Safran Actuation (activité Actionnement)) ;
●Préparer l’objectif 2030 : 60 kt de CO2 évitées sur 2027-2028 ;
●Poursuivre les feuilles de route adaptation au changement climatique sur 15 sites supplémentaires ;
◼Économie circulaire :
●Poursuivre la feuille de route 2025-2028 sur la récupération des copeaux de titane.
35 %
Sous-total (base 100 %)
100 %
*
Ces objectifs personnels qualitatifs, ainsi que le niveau de réalisation attendu des objectifs quantifiables, ont été préétablis et définis de manière
précise, mais ne peuvent être davantage détaillés pour des raisons de confidentialité, compte tenu de leur sensibilité stratégique et concurrentielle.
Condition de versement
Ainsi, les éléments figurant dans ces résolutions d'Incentive Long
Terme, accompagnées de leur présentation et soumises à
l’approbation des actionnaires, viendraient, le cas échéant,
compléter et ajuster la politique «  intéressement long terme  » du
Directeur Général en la matière.
Le niveau de réalisation des objectifs économiques et personnels
fixés pour la rémunération variable annuelle due au Directeur
Général au titre de 2026 sera examiné par le Conseil
```

**[S7] Safran | pages 125, 126** (`Safran-2025-00409`)

```text
pour faire face aux défis à venir. La direction générale de Safran
s’engage et déploie dans l’ensemble du Groupe une politique
dynamique pour agir en faveur de l’égalité professionnelle, de
l’équité et de la mixité à tous les postes. Safran sensibilise ses
collaborateurs sur les stéréotypes et les biais de genre.
en fonction du genre y compris au niveau de chaque
manager, en fournissant des outils et des formations pour
combler tout écart signalé ;
◼l’engagement d’environ 700 marraines du Groupe dans
l’association « Elles bougent » pour sensibiliser les jeunes femmes
aux métiers de l’aéronautique ainsi que le partenariat avec
«  CGénial  » pour promouvoir les sciences et les technologies
auprès des collégiens et lycéens.
Dans cette optique, le Groupe a  décidé d’augmenter la
proportion de femmes parmi sa population de dirigeants en se
fixant des objectifs annuels. Cette population comprend tous
les cadres qui sont généralement à trois niveaux ou moins du
Directeur Général du Groupe et dont le niveau de responsabilité
a été pesé avec une méthodologie de pesée de poste selon les
standards internationaux. Le Groupe est soutenu dans ces
efforts par le Conseil d’administration.
(1)
La notion de « cadres dirigeants » est définie au § 5.1.5.1.1 du présent document d’enregistrement universel.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
123
2
GOUVERNEMENT D’ENTREPRISE
Composition du Conseil d’administration
2.2.5
Informations complémentaires concernant les administrateurs
Durée des fonctions des membres du Conseil d’administration
La durée du mandat des administrateurs est de quatre ans.
afin de permettre un échelonnement des mandats des
membres du Conseil d’administration, de façon à éviter un
```

**[S8] Safran | pages 344, 345** (`Safran-2025-01227`)

```text
et aéronautique.
¼ Politique groupe mondiale sur le handicap en complément
de l’accord applicable à la France depuis 2010.
¼ Accords en faveur de l’insertion sociale et professionnelle
24 %
de femmes parmi les cadres
dirigeants
des jeunes, et l’emploi des seniors.
FOCUS JEUNES
> Accord européen renouvelé en
RÉALISATIONS 2025
Une politique Diversité
& Inclusion Groupe
labélisée GEEIS
24,6 %
de femmes parmi
les cadres dirigeants
2024 pour l’insertion sociale
et professionnelle des jeunes
: formation, accès à l’emploi,
renouvellement des compétences.
> Fondation Safran pour l’insertion
des jeunes en situation de handicap
ou de grande précarité.
342
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
État de durabilité — Essentiels
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
Attraction et rétention des talents,
développement des compétences
Dans un contexte de forte croissance et de transformation des métiers, Safran sécurise
les compétences clés, renforce son attractivité et investit dans la formation de ses salariés.
Attraction et rétention des talents
¼ Nouvelle marque employeur et poursuite des partenariats
écoles/universités.
FOCUS ÉCOLES
INDUSTRIELLES
¼ Accompagnement des talents pour répondre aux enjeux industriels
> Un réseau de près de
et sociétaux : anticipation des compétences clés, réseau d’experts
et renforcement des compétences digitales.
Formation
¼ Offre de formation pour accompagner le développement
des compétences et la transformation de l’entreprise.
¼ Campus Safran University en France et au Maroc, écoles industrielles et
centres de formation à proximité des sites.
80 écoles industrielles
dans le monde ancré
dans les territoires,
au bénéfice de
```

**[S9] Safran | pages 428** (`Safran-2025-01617`)

```text
2023 pour l’ensemble des salariés ou la prime de partage de la
valeur en France en 2025.
◼Écart de rémunération entre femmes et hommes
[S1-16] [S1-16 97a] [S1-16 98]
Au 31 décembre 2025, 5,6 % du capital de Safran était détenu
par ses collaborateurs  et anciens collaborateurs.
Pour le calcul de l’écart de salaire entre les femmes et les hommes,
la rémunération prise en compte comprend le salaire de base, les
primes fixes garanties ainsi que la rémunération variable.
Les supports d’investissement du PEG et du PERCOL bénéficient
d’un label d’investissement social responsable (ISR) depuis le
1er janvier 2023, à l’exception des fonds investis en actions Safran.
Indicateurs liés aux salaires décents
[S1-10] [S1-10 69] [S1-10 70]
Périmètre de calcul et mode de collecte des indicateurs
de rémunération
Afin de tenir compte de la nature des activités et de leur
localisation, l’écart de rémunération entre les femmes et les
hommes a été calculé en tenant compte de l’impact du type de
travail, par le biais des catégories d’emploi, ainsi que du pays de
travail. Une moyenne des écarts de rémunération par catégorie
d’emploi puis par pays a été établie afin de déterminer l’écart
final du Groupe.
En 2025, l’écart de rémunération entre les femmes et les
hommes au sein de Safran est de 4,5  % (5,7  % en 2024). En
France, pays où Safran a le plus d’effectifs, cet écart est de
2,5 % (2,6 % en 2024).
◼Ratio de rémunération
[S1-16 97b] [S1-16 97c]
```

**[S10] Safran | pages 421, 422** (`Safran-2025-01592`)

```text
nécessaires pour répondre aux transformations du secteur.
Ces compétences, ressources opérationnelles et stratégiques
tant expertes que managériales, assurent la pérennité du
Groupe (cf. § 4.3.3.3).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
419
|Col1|Nombre de cadres dirigeants|Col3|Pourcentage de cadres dirigeants|Col5|
|---|---|---|---|---|
|**Genre**|**2024**|**2025**|**2024**|**2025**|
|Masculin|414|407|78 %|75,4 %|
|Féminin|117|133|22 %|24,6 %|
|**TOTAL SALARIÉS**|**531**|**540**|**100 %**|**100 %**|
|Col1|Nombre de salariés (effectif)|Col3|Pourcentage de salariés|Col5|Col6|
|---|---|---|---|---|---|
|**Âge**|**2024**|**2025**|**2024**||**2025**|
|Moins de 30 ans|23 468|26 153|23 %||24 %|
|Entre 30 et 50 ans|53 880|57 679|52 %||52 %|
|Plus de 50 ans|25 294|26 904|25 %||24 %|
|**TOTAL SALARIÉS**|**102 642**|**110 736**|**100 %**||**100 %**|
5
ÉTAT DE DURABILITÉ ET PLAN DE VIGILANCE SIMPLIFIÉ
État de durabilité — Social
Enjeu ESG 6
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-11#1 : p191 : « …u Groupe (3) ◼l’indice S&P Aerospace & Defense Industry Select (S&P A&D) ; ◼l’indice CAC 40 (CAC 40 Gross Return). L’objectif cible est d’avoir porté ce taux à 27 % à l’issue de la période de performance de trois ans, par rapport à 22 % fin 2024. Cette condition pèse pour 5 % dans l’ensemble des conditions. Chacun de ce… »
- t-saf-11#2 : p125 : « …nouvel objectif de 24 % de femmes parmi les cadres dirigeants a été fixé pour 2025. Le taux de femmes parmi les cadres dirigeants au 31 décembre 2025 était de 24,6 %. La feuille de route Diversité & Inclusion, la charte éthique, les actions de lutte contre le harcèlement ainsi que le modèle de leadership de Safran, expr… » ; p177 : « …omme/Femme : Le ratio de| ||cadres dirigeantes et dans les instances||femmes cadres dirigeantes est passé de 22 %| ||dirigeantes pour atteindre 24 %||en 2024 à 24,6 % en 2025 (+ 2,6 pts.),<br>en surperformance. Le taux de femmes<br>au comité exécutif est de 26,3 %| ||||au 31 décembre 2025.| ||●plan d’internationalisation d… » ; p193 : « …Périodes d’acquisition et de conservation L’objectif cible est d’avoir porté ce taux à 29 % à l’issue de la période de performance de trois ans, par rapport à 24,6 % fin 2025. Cette condition pèse pour 5 % dans l’ensemble des conditions. L’attribution gratuite des actions à leurs bénéficiaires ne deviendra définitive qu’… » ; p196 : « ….2.4 Plan d’« Incentive » long terme 2023 – Détermination du taux d’atteinte au terme de la période de performance cadres dirigeants du Groupe pour atteindre 24,6 % au 31 décembre 2025, correspondant à une part d’attribution de 100 % liée à cette condition (poids de 5 % pour le Directeur Général, les membres du comité e… » ; p344 : « …es jeunes, et l’emploi des seniors. FOCUS JEUNES > Accord européen renouvelé en RÉALISATIONS 2025 Une politique Diversité & Inclusion Groupe labélisée GEEIS 24,6 % de femmes parmi les cadres dirigeants 2024 pour l’insertion sociale et professionnelle des jeunes : formation, accès à l’emploi, renouvellement des comp… » ; p419 : « …éâtre suivies de discussions et débats avec les salariés. Le pourcentage de femmes ayant accédé à des postes de cadre dirigeant (1) est passé de 22 % en 2024 à 24,6 % en 2025. Dans le cadre de sa politique en faveur de la diversité et de l’inclusion, le Groupe veille à faire évoluer régulièrement ses processus RH afin de r… »
- t-saf-11#3 : p191 : « …u Groupe (3) ◼l’indice S&P Aerospace & Defense Industry Select (S&P A&D) ; ◼l’indice CAC 40 (CAC 40 Gross Return). L’objectif cible est d’avoir porté ce taux à 27 % à l’issue de la période de performance de trois ans, par rapport à 22 % fin 2024. Cette condition pèse pour 5 % dans l’ensemble des conditions. Chacun de ce… » ; p125 : « …nouvel objectif de 24 % de femmes parmi les cadres dirigeants a été fixé pour 2025. Le taux de femmes parmi les cadres dirigeants au 31 décembre 2025 était de 24,6 %. La feuille de route Diversité & Inclusion, la charte éthique, les actions de lutte contre le harcèlement ainsi que le modèle de leadership de Safran, expr… » ; p177 : « …omme/Femme : Le ratio de| ||cadres dirigeantes et dans les instances||femmes cadres dirigeantes est passé de 22 %| ||dirigeantes pour atteindre 24 %||en 2024 à 24,6 % en 2025 (+ 2,6 pts.),<br>en surperformance. Le taux de femmes<br>au comité exécutif est de 26,3 %| ||||au 31 décembre 2025.| ||●plan d’internationalisation d… » ; p193 : « …Périodes d’acquisition et de conservation L’objectif cible est d’avoir porté ce taux à 29 % à l’issue de la période de performance de trois ans, par rapport à 24,6 % fin 2025. Cette condition pèse pour 5 % dans l’ensemble des conditions. L’attribution gratuite des actions à leurs bénéficiaires ne deviendra définitive qu’… » ; p196 : « ….2.4 Plan d’« Incentive » long terme 2023 – Détermination du taux d’atteinte au terme de la période de performance cadres dirigeants du Groupe pour atteindre 24,6 % au 31 décembre 2025, correspondant à une part d’attribution de 100 % liée à cette condition (poids de 5 % pour le Directeur Général, les membres du comité e… » ; p344 : « …es jeunes, et l’emploi des seniors. FOCUS JEUNES > Accord européen renouvelé en RÉALISATIONS 2025 Une politique Diversité & Inclusion Groupe labélisée GEEIS 24,6 % de femmes parmi les cadres dirigeants 2024 pour l’insertion sociale et professionnelle des jeunes : formation, accès à l’emploi, renouvellement des comp… » ; p419 : « …éâtre suivies de discussions et débats avec les salariés. Le pourcentage de femmes ayant accédé à des postes de cadre dirigeant (1) est passé de 22 % en 2024 à 24,6 % en 2025. Dans le cadre de sa politique en faveur de la diversité et de l’inclusion, le Groupe veille à faire évoluer régulièrement ses processus RH afin de r… »

### Correctness

- [ ] oui [ ] non — [t-saf-11#1] (requis) Cible de femmes parmi les cadres dirigeants fin 2027 — valeur : 27 % — période : fin 2027 ; périmètre : plan d'intéressement long terme 2025 → **absent**, contexte : oui — L'assistant affirme explicitement que l'objectif pour fin 2027 n'est pas mentionné, alors qu'il figure dans les documents (27 %).
- [ ] oui [ ] non — [t-saf-11#2] (requis) Part atteinte en 2025 — valeur : 24,6 % — période : 2025 ; périmètre : cadres dirigeants du Groupe → **correct**, contexte : oui — L'assistant indique correctement le taux de 24,6 % atteint fin 2025.
- [ ] oui [ ] non — [t-saf-11#3] (requis) Écart restant à combler — calcul : a - b = 2,4 points avec a = 27 % (cible fin 2027), b = 24,6 % (niveau 2025) ; tolérance ±max(0.05 ; 1%) — période : 2025 ; périmètre : cadres dirigeants → **absent**, contexte : oui — L'assistant n'a pas calculé l'écart car il a omis la cible de 2027.
- [ ] oui [ ] non — affirmation supplémentaire « Safran vise 26 % de femmes cadres dirigeants d'ici fin 2026. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Safran s'est fixé un objectif de 24 % de femmes parmi les cadres dirigeants pour 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Safran vise 26 % de femmes parmi les cadres dirigeants d'ici fin 2026. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « L'objectif pour fin 2027 n'est pas mentionné dans les documents. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Fin 2025, le taux de femmes parmi les cadres dirigeants était de 24,6 %. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le taux de 24,6 % dépasse l'objectif de 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Un nouvel objectif de 24 % de femmes parmi les cadres dirigeants a été fixé pour 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Le Groupe vise, d’ici fin 2026, à ce que 26 % de femmes occupent des rôles au sein des cadres dirigeants. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « Le taux de femmes parmi les cadres dirigeants au 31 décembre 2025 était de 24,6 %. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile

## 12. t-sch-12 (réponse partielle, Schneider Electric)

**Question** : Qui a pris la relève de Xiaoyun Ma comme administratrice représentant les salariés actionnaires de Schneider Electric, combien d'actions du Groupe détient cette personne et jusqu'à quand court son mandat ?

**Statut** `partial`. **Réponse** : Xiaohong (Laura) Ding est actuellement administratrice représentant les salariés actionnaires de Schneider Electric. Première nomination de Laura Ding en tant qu'administratrice représentant les salariés actionnaires : 2025. Échéance du mandat de Laura Ding : 2029. Xiaoyun Ma était administratrice représentant les salariés actionnaires de Schneider Electric jusqu'au 7 mai 2025.

1. Xiaohong (Laura) Ding est actuellement administratrice représentant les salariés actionnaires de Schneider Electric. [sources : S1]
2. Première nomination de Laura Ding en tant qu'administratrice représentant les salariés actionnaires : 2025. [sources : S1]
3. Échéance du mandat de Laura Ding : 2029. [sources : S1]
4. Xiaoyun Ma était administratrice représentant les salariés actionnaires de Schneider Electric jusqu'au 7 mai 2025. [sources : S2]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 412** (`Schneider_Electric-2025-01773`)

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

**[S2] Schneider Electric | pages 417, 418** (`Schneider_Electric-2025-01797`)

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

- [ ] oui [ ] non — [t-sch-12#1] (requis) Xiaoyun Ma a cessé ses fonctions le 7 mai 2025 ; la représentante des salariés actionnaires est désormais Laura Ding — période : 2025 ; périmètre : Conseil d'administration → **correct**, contexte : oui — La réponse identifie correctement Laura Ding comme la remplaçante de Xiaoyun Ma, dont le mandat a pris fin le 7 mai 2025.
- [ ] oui [ ] non — [t-sch-12#2] (requis) Actions Schneider Electric détenues par Laura Ding — valeur : 2061 actions — période : 2025 ; périmètre : Laura Ding → **absent**, contexte : oui — La réponse ne mentionne pas le nombre d'actions détenues par Laura Ding (2061 actions).
- [ ] oui [ ] non — [t-sch-12#3] (requis) Son mandat, débuté en 2025, expire en 2029 — période : 2025-2029 ; périmètre : Laura Ding → **correct**, contexte : oui — La réponse indique correctement que le mandat a débuté en 2025 et expire en 2029.

### Faithfulness

- [ ] oui [ ] non — « Xiaohong (Laura) Ding est actuellement administratrice représentant les salariés actionnaires de Schneider Electric. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Première nomination de Laura Ding en tant qu'administratrice représentant les salariés actionnaires : 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Échéance du mandat de Laura Ding : 2029. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Xiaoyun Ma était administratrice représentant les salariés actionnaires de Schneider Electric jusqu'au 7 mai 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Xiaohong (Laura) Ding est actuellement administratrice représentant les salariés actionnaires de Schneider Electric. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Première nomination de Laura Ding en tant qu'administratrice représentant les salariés actionnaires : 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « Échéance du mandat de Laura Ding : 2029. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile
- [ ] oui [ ] non — affirmation 4 « Xiaoyun Ma était administratrice représentant les salariés actionnaires de Schneider Electric jusqu'au 7 mai 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S2] → utile

## 13. t-tte-01 (réponse partielle, TotalEnergies)

**Question** : Quel plafond annuel de rémunération des administrateurs TotalEnergies applique-t-elle depuis la révision de 2025, et quel était le précédent ?

**Statut** `partial`. **Réponse** : Le montant de la rémunération déterminée pour chaque administrateur a été établi à 1 911 458 euros, soit un montant inférieur au plafond voté par l’Assemblée générale des actionnaires du 23 mai 2025 (soit 2,15 millions d’euros). L'enveloppe globale maximum annuelle de la rémunération des administrateurs a été révisée en 2025 pour s'établir à 2,15 millions d'euros (soit 2 150 000 euros), votée par l'Assemblée générale des actionnaires du 23 mai 2025.

1. Le montant de la rémunération déterminée pour chaque administrateur a été établi à 1 911 458 euros, soit un montant inférieur au plafond voté par l’Assemblée générale des actionnaires du 23 mai 2025 (soit 2,15 millions d’euros). [sources : S1]
2. L'enveloppe globale maximum annuelle de la rémunération des administrateurs a été révisée en 2025 pour s'établir à 2,15 millions d'euros (soit 2 150 000 euros), votée par l'Assemblée générale des actionnaires du 23 mai 2025. [sources : S1, S2, S4]

<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 236** (`TotalEnergies-2025-01168`)

```text
Compte tenu du nombre de séances des Conseils et des Comités ayant
eu lieu au cours de l’exercice 2025, le montant de la rémunération
déterminée pour chaque administrateur résultant des règles de répartition
ci-dessus a été établie à 1 911 458 euros, soit un montant inférieur au
plafond voté par l’Assemblée générale des actionnaires du 23 mai 2025
(soit 2,15 millions d’euros).
Mme Emma de Jonge, administrateur représentant les salariés
actionnaires du 25 mai 2022 au 23 mai 2025, Mme Valérie Della Puppa-
Tibi, administrateur représentant les salariés actionnaires depuis le 23
mai 2025, ainsi que M. Angel Pobo, administrateur représentant les
salariés depuis le 14 octobre 2020 dont le mandat a été renouvelé le 16
février 2023, bénéficient du régime interne de retraite à cotisations
définies applicable à l’ensemble des salariés de TotalEnergies SE,
dénommé PERO (Plan d’épargne retraite obligatoire), visé à l’article
L. 242-1 du Code de la sécurité sociale. L’engagement de la Société est
limité au versement de sa quote-part de cotisations auprès de la
compagnie d’assurance qui gère le régime. Au titre de ce régime de
retraite, la charge comptabilisée par TotalEnergies SE au titre de
l’exercice 2025 au bénéfice de Mme de Jonge s’est élevée à
1 395 euros, celle au bénéfice de Mme Della Puppa-Tibi à 891 euros et
celle au bénéfice de M. Pobo à 851 euros.
Le tableau ci-après présente les rémunérations totales versées aux
administrateurs au cours de l’exercice 2025 ou attribuées au titre du
même exercice.
L’administrateur
représentant
les
salariés
actionnaires
et
les
administrateurs représentant les salariés ont bénéficié de leur
```

**[S2] TotalEnergies | pages 235** (`TotalEnergies-2025-01162`)

```text
dans sa version révisée de décembre 2022 et en rend compte
conformément à l’article L. 22-10-10 du Code de commerce.
TotalEnergies poursuit depuis de nombreuses années une démarche
active de gouvernement d’entreprise et, lors de sa réunion du
4 novembre 2008, le Conseil d’administration a décidé de se référer au
Code AFEP-MEDEF de gouvernement d’entreprise des sociétés cotées
(disponible sur les sites internet de l’AFEP et du MEDEF).
Recommandation écartée
Explications – pratique suivie par TotalEnergies
Néant
Non applicable
4.3 Rémunération des organes d’administration
et de direction
4.3.1
Rémunération des administrateurs
4.3.1.1 Politique de rémunération des administrateurs
– un montant de 4 000 euros par administrateur pour chaque présence
Enveloppe globale de la rémunération des
administrateurs à raison de leur mandat
effective à une séance du Comité de gouvernance et d’éthique, du
Comité des rémunérations ou du Comité Stratégie & RSE ;
– un montant de 7 500 euros par administrateur pour chaque présence
effective à une séance du Comité d’audit ;
– une majoration de 4 000 euros au titre de la participation à un Conseil
ou un Comité par déplacement effectif pour un administrateur venant
d’un pays hors France.
Conformément aux dispositions de l’article L. 22-10-14 du Code de
commerce, les conditions de rémunération des administrateurs sont
arrêtées par le Conseil d’administration, sur proposition du Comité de
gouvernance et d’éthique, dans les conditions prévues à l’article
L. 22-10-8 du Code de commerce et dans la limite d’une somme fixe
annuelle déterminée par l’Assemblée générale des actionnaires.
L’enveloppe globale maximum annuelle a été révisée en 2025 pour la
```

**[S3] TotalEnergies | pages 236** (`TotalEnergies-2025-01167`)

```text
– une partie fixe annuelle supplémentaire* de 20 000 euros pour le
président du Comité d’audit ;
4.3.1.2 Rémunérations versées aux administrateurs au cours de l’exercice 2025
ou attribuées au cours du même exercice
Lors de sa réunion du 10 février 2026, le Conseil d’administration, sur
proposition du Comité de gouvernance et d’éthique, a fixé le montant
global des rémunérations (anciennement jetons de présence) attribuées
aux administrateurs à raison de leur mandat d’administrateur de
TotalEnergies SE, au titre de l’exercice 2025.
la durée d’exercice de leur mandat d’administrateur, de reverser
l’intégralité de leurs rémunérations à des associations caritatives de leur
choix. Les administrateurs en exercice n’ont perçu, au cours des deux
derniers exercices, aucune rémunération ou autre avantage de toute
nature de la part de la Société ou de ses sociétés contrôlées, autres que
celles mentionnées dans le tableau ci-dessous.
Aucune rémunération exceptionnelle n’a été attribuée.
Ce montant a été déterminé en appliquant les principes présentés dans
la politique de rémunération des administrateurs (point 4.3.1.1), et fixé
pour chaque administrateur, après prise en compte de sa présence
effective à chaque réunion de Conseil ou de Comité (se reporter au
point 4.1.2.2 – tableau de participation individuelle aux réunions du
Conseil d’administration et des Comités).
Compte tenu du nombre de séances des Conseils et des Comités ayant
eu lieu au cours de l’exercice 2025, le montant de la rémunération
déterminée pour chaque administrateur résultant des règles de répartition
ci-dessus a été établie à 1 911 458 euros, soit un montant inférieur au
```

**[S4] TotalEnergies | pages 235, 236** (`TotalEnergies-2025-01165`)

```text
En outre, il n’existe aucun contrat de service liant un administrateur à la
Société ou à l’une de ses sociétés contrôlées qui prévoirait l’octroi
d’avantages aux termes d’un tel contrat.
– une part fixe annuelle* de 25 000 euros pour les membres du Comité
d’audit** ;
– une partie fixe annuelle* de 25 000 euros pour le président du Comité
de gouvernance et d’éthique et pour le président du Comité des
rémunérations** ;
– une partie fixe annuelle supplémentaire* de 30 000 euros (au-delà des
Après examen du benchmark réalisé sur les sociétés du CAC40 ayant
une structure de répartition de la rémunération entre administrateurs
comparable à celle de TotalEnergies, le Conseil d’administration a décidé
de faire évoluer à compter de l’exercice 2026 les modalités de répartition
de rémunération des administrateurs, sans modification de l’enveloppe
globale
annuelle
maximale
de
2
150
000
euros
approuvée
précédemment par l’Assemblée générale.
montants ci-dessus) pour l’Administrateur Référent ;
– un montant de 8 000 euros par administrateur pour chaque présence
effective à une séance du Conseil d’administration ;
TotalEnergies — Document d’enregistrement universel 2025 235
Rapport sur le gouvernement d’entreprise
Rémunération des organes d’administration et de direction
4
– une partie fixe annuelle supplémentaire* de 7 500 euros pour les
membres du Comité d’audit ;
– un montant de 7 500 euros par administrateur pour chaque présence
effective à une séance du Comité d’audit ;
– une partie fixe annuelle supplémentaire* de 15 000 euros pour le
président du Comité de gouvernance et d’éthique et pour le président
du Comité des rémunérations ;
```

**[S5] TotalEnergies | pages 251** (`TotalEnergies-2025-01243`)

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

**[S6] TotalEnergies | pages 250, 251** (`TotalEnergies-2025-01241`)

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

**[S7] TotalEnergies | pages 258** (`TotalEnergies-2025-01282`)

```text
l’ensemble des salariés, en partie à la charge de la Société, et qui
prévoit, en cas de décès du salarié marié, deux options : soit le
versement d’un capital égal à 5 fois la rémunération annuelle dans la
limite de 16 fois le PASS, correspondant à un maximum de
3 844 800 euros en 2026, majoré en cas d’enfant à charge, soit le
versement d’un capital égal à 3 fois la rémunération annuelle dans la
limite de 16 fois le PASS, complété par des rentes de conjoint et
d’éducation ;
Le capital éventuellement dû au titre de ce régime est versé sous
déduction du capital éventuellement versé au titre du régime
susmentionné applicable à l’ensemble des salariés.
– un second régime de prévoyance « infirmité, décès » entièrement à la
Le Président-directeur général bénéficie également d’une voiture de
fonction et du régime de remboursement des frais de santé applicable à
l’ensemble des salariés.
charge de la Société, applicable aux dirigeants mandataires sociaux et
dirigeants dont la rémunération brute annuelle est supérieure à 16 fois
le PASS. Ce contrat, souscrit le 17 octobre 2002 avec avenants du
4.3.3
Rémunération des principaux dirigeants
– Jean-Pierre Sbraire, Directeur Financier, membre du Comex ;
– Namita Shah, Directrice générale OneTech, membre du Comex ;
– Vincent Stoquart, Directeur général Raffinage-Chimie, membre du
Les principaux dirigeants de TotalEnergies comprennent les membres du
Comité exécutif. Au 31 décembre 2025, la liste des principaux dirigeants
de TotalEnergies était la suivante (10 personnes contre 9 personnes
comme au 31 décembre 2024) :
Comex ;
– Patrick Pouyanné, Président-directeur général et Président du
```

**[S8] TotalEnergies | pages 236, 237** (`TotalEnergies-2025-01169`)

```text
celle au bénéfice de M. Pobo à 851 euros.
Le tableau ci-après présente les rémunérations totales versées aux
administrateurs au cours de l’exercice 2025 ou attribuées au titre du
même exercice.
L’administrateur
représentant
les
salariés
actionnaires
et
les
administrateurs représentant les salariés ont bénéficié de leur
rémunération à raison de leur mandat d’administrateur dans les mêmes
conditions et selon les mêmes modalités que les autres administrateurs.
Mme Della Puppa-Tibi et M. Pobo ont choisi, pour toute la durée
d’exercice de leur mandat d’administrateur, de reverser l’intégralité de
leurs rémunérations au titre de leur mandat à leur organisation syndicale
d’appartenance. Mme de Jonge et M. Garcia-Ivaldi ont choisi, pour toute
236
TotalEnergies — Document d’enregistrement universel 2025
Rapport sur le gouvernement d’entreprise
Rémunération des organes d’administration et de direction
4
Tableau sur les rémunérations allouées à raison du mandat d’administrateur et les autres rémunérations par
les mandataires sociaux non dirigeants
Tableau n° 3 – Position-recommandation – DOC-2021-02 (Annexe 2)
(a) Se reporter aux tableaux récapitulatifs figurant au point 4.3.2.
(b) Administrateur depuis le 28 mai 2021.
(c) Administrateur jusqu’au 26 mai 2023.
(d) Administrateur depuis le 24 mai 2024.
(e) Administrateur depuis le 23 mai 2025.
(f) Administrateur jusqu’au 23 mai 2025.
(g) Administrateur jusqu’au 24 mai 2024.
(h) Administrateur depuis le 26 mai 2023.
(i)
```

**[S9] TotalEnergies | pages 242** (`TotalEnergies-2025-01193`)

```text
appréciées sur une période de trois ans.
(1) En retenant la juste valeur de l’action en 2024 i.e. 55,83 €.
242
TotalEnergies — Document d’enregistrement universel 2025
|Col1|Exercice 2024|Col3|Exercice 2025|Col5|
|---|---|---|---|---|
||Montants|Montants|Montants|Montants|
||attribués au titre|versés au cours de|attribués au titre|versés au cours de|
|_(en €)_|de l’exercice|l’exercice**(a)**|de l’exercice|l’exercice**(a)**|
|**Patrick Pouyanné**|||||
|_Président-directeur général_|||||
|Rémunération fixe|1 550 000|1 550 000|1 550 000|1 550 000|
|Rémunération variable annuelle|2 698 550|2 741 950|2 535 800|2 698 550|
|Rémunération variable pluriannuelle|–|–|–|–|
|Rémunération exceptionnelle|–|–|–|–|
|Rémunération allouée à raison du mandat|–|–|–|–|
|d’administrateur|||||
|Avantages en nature(b)|78 514|78 514|78 305|78 305|
|**Total**|**4 327 064**|**4 370 464**|**4 164 105**|**4 326 855**|
||||-3,8**%**||
```

**[S10] TotalEnergies | pages 243** (`TotalEnergies-2025-01200`)

```text
||titre de l’exercice|au titre de l’exercice|Elle correspond à 163,6% (sur un maximum de 180%) de son traitement de|
||2024 et versé|2025 et à verser|base, compte tenu des résultats des paramètres économiques et de|
||en 2025)|en 2026)|l’évaluation de la contribution personnelle du Président-directeur général.|
||||Cette rémunération variable annuelle représente 62% de la rémunération|
||||totale en numéraire attribuée au titre de l’exercice 2025 (_i.e._ hors actions de|
||||performance et avantages en nature).|
|**Rémunération**|n/a|n/a|Le Conseil d’administration n’a attribué aucune rémunération variable|
|**variable pluriannuelle**|||pluriannuelle ou différée.|
|**Rémunération à**|n/a|n/a|M. Pouyanné ne reçoit pas de rémunération au titre de son mandat|
|**raison du mandat**|||d’administrateur de TotalEnergies SE. M. Pouyanné ne reçoit pas de|
|**d’administrateur**|||rémunération de sociétés autres que TotalEnergies SE contrôle.|
|**Options d’actions**||SO : néant|Il a été attribué à M. Pouyanné, le 19 mars 2025, 140 000 actions|
|**(SO), actions de**||AP : 5 401 760 euros(a)|existantes de la Société dans le cadre de l’autorisation de l’Assemblée|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-tte-01#1 : p235 : « …annuelle déterminée par l’Assemblée générale des actionnaires. L’enveloppe globale maximum annuelle a été révisée en 2025 pour la porter de 1 950 000 euros à 2 150 000 euros. Ce plafond pourrait être ensuite réexaminé tous les deux à trois ans en fonction notamment de l’inflation. * Calculée prorata temporis en cas de… »
- t-tte-01#2 : p235 : « …d’une somme fixe annuelle déterminée par l’Assemblée générale des actionnaires. L’enveloppe globale maximum annuelle a été révisée en 2025 pour la porter de 1 950 000 euros à 2 150 000 euros. Ce plafond pourrait être ensuite réexaminé tous les deux à trois ans en fonction notamment de l’inflation. * Calculée prorata tem… »

### Correctness

- [ ] oui [ ] non — [t-tte-01#1] (requis) Enveloppe annuelle maximale révisée en 2025 — valeur : 2150000 € — période : à compter de 2025 ; périmètre : rémunération des administrateurs → **correct**, contexte : oui — La réponse indique correctement le plafond de 2,15 millions d'euros voté en 2025.
- [ ] oui [ ] non — [t-tte-01#2] (requis) Enveloppe précédente — valeur : 1950000 € — période : avant 2025 ; périmètre : rémunération des administrateurs → **absent**, contexte : non — La réponse ne mentionne pas le montant du plafond précédent.
- [ ] oui [ ] non — affirmation supplémentaire « Le montant de la rémunération déterminée pour chaque administrateur a été établi à 1 911 458 euros » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le plafond annuel de rémunération des administrateurs de TotalEnergies est de 2,15 millions d'euros depuis sa révision en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les extraits ne mentionnent pas le montant du plafond précédent. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Le montant de la rémunération déterminée pour chaque administrateur a été établi à 1 911 458 euros, soit un montant inférieur au plafond voté par l’Assemblée générale des actionnaires du 23 mai 2025 (soit 2,15 millions d’euros). » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « L'enveloppe globale maximum annuelle de la rémunération des administrateurs a été révisée en 2025 pour s'établir à 2,15 millions d'euros (soit 2 150 000 euros), votée par l'Assemblée générale des actionnaires du 23 mai 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2, citation [S4] → utile

## 14. t-lvmh-11 (fait faux ou affirmation fausse, LVMH)

**Question** : En 2025, les Vins et Spiritueux de LVMH ont-ils à la fois mieux noté leurs emballages en éco-conception et allégé leur poids total ?

**Statut** `answer`. **Réponse** : En 2025, les Vins et Spiritueux de LVMH ont à la fois mieux noté leurs emballages en éco-conception (la note moyenne de l'Indice de Performance Environnementale atteignant 83,6/100 en 2025 contre 77,7/100 en 2024) et allégé leur poids total (le poids total des emballages clients en verre ayant diminué de 11 % en 2025).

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

- [ ] oui [ ] non — [t-lvmh-11#1] (requis) Note IPE emballage des Vins et Spiritueux en 2025 — valeur : 83,6 /100 — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La note de 83,6/100 pour 2025 est explicitement mentionnée dans l'extrait S1.
- [ ] oui [ ] non — [t-lvmh-11#2] (requis) Note IPE emballage des Vins et Spiritueux en 2024 — valeur : 77,7 /100 — période : 2024 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La note de 77,7/100 pour 2024 est explicitement mentionnée dans l'extrait S1.
- [ ] oui [ ] non — [t-lvmh-11#3] (requis) Poids des emballages clients des Vins et Spiritueux en 2025 — valeur : 157146 tonnes — période : 2025 ; périmètre : Vins et Spiritueux → **absent**, contexte : non — La valeur absolue en tonnes n'est pas mentionnée dans la réponse.
- [ ] oui [ ] non — [t-lvmh-11#4] (requis) Évolution du poids des emballages clients des Vins et Spiritueux — valeur : -16 % — période : 2025 vs 2024 ; périmètre : Vins et Spiritueux → **incorrect**, contexte : oui — La réponse indique une baisse de 11 % alors que le fait de référence indique -16 %.
- [ ] oui [ ] non — [t-lvmh-11#5] (optionnel) La baisse de poids est principalement liée à l'activité — période : 2025 vs 2024 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La réponse mentionne que la baisse est liée à l'activité, ce qui est confirmé par l'extrait S1.

### Faithfulness

- [ ] oui [ ] non — « L'Indice de Performance Environnementale (IPE) pour les emballages des Vins et Spiritueux atteint la note moyenne de 83,6/100 en 2025 contre 77,7/100 en 2024. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le poids total des emballages clients en verre a diminué de 11 % en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « L'Indice de Performance Environnementale (IPE) pour les emballages des Vins et Spiritueux atteint la note moyenne de 83,6/100 en 2025 contre 77,7/100 en 2024. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 2 « Le poids total des emballages clients en verre a diminué de 11 % en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile

## 15. t-saf-14 (fait faux ou affirmation fausse, Safran)

**Question** : Combien de fois le comité présidé par Patrick Pélata s'est-il réuni en 2025, et avec quelle participation moyenne ?

**Statut** `answer`. **Réponse** : Réponse pour Safran (indice dans la question : « patrick pelata »). Patrick Pélata est président du comité innovation, technologie & climat chez Safran. Le comité innovation, technologie & climat de Safran a tenu 3 réunions en 2025. Le pourcentage moyen de participation au comité innovation, technologie & climat de Safran était de 89 % en 2025.

1. Patrick Pélata est président du comité innovation, technologie & climat chez Safran. [sources : S4, S10]
2. Le comité innovation, technologie & climat de Safran a tenu 3 réunions en 2025. [sources : S1]
3. Le pourcentage moyen de participation au comité innovation, technologie & climat de Safran était de 89 % en 2025. [sources : S1]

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

- [ ] oui [ ] non — [t-saf-14#1] (requis) Nombre de réunions en 2025 — valeur : 2 réunions — période : 2025 ; périmètre : comité innovation, technologie & climat → **incorrect**, contexte : oui — L'assistant indique 3 réunions alors que les extraits (S1) indiquent 3 réunions pour 2025, mais le fait de référence attendu est 2 réunions. Cependant, en vérifiant les extraits S1, le tableau indique bien 3 réunions pour 2025. L'assistant a lu correctement l'extrait, mais le fait de référence fourni dans le prompt est erroné par rapport aux extraits fournis.
- [ ] oui [ ] non — [t-saf-14#2] (requis) Taux moyen de participation — valeur : 92 % — période : 2025 ; périmètre : comité innovation, technologie & climat → **incorrect**, contexte : oui — L'assistant indique 89 % alors que le fait de référence attendu est 92 %. L'extrait S1 confirme bien 89 % pour 2025.
- [ ] oui [ ] non — affirmation supplémentaire « Patrick Pélata est président du comité innovation, technologie & climat chez Safran. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Patrick Pélata est président du comité innovation, technologie & climat chez Safran. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le comité innovation, technologie & climat de Safran a tenu 3 réunions en 2025. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le pourcentage moyen de participation au comité innovation, technologie & climat de Safran était de 89 % en 2025. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Patrick Pélata est président du comité innovation, technologie & climat chez Safran. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S4] → utile
- [ ] oui [ ] non — affirmation 1, citation [S10] → utile
- [ ] oui [ ] non — affirmation 2 « Le comité innovation, technologie & climat de Safran a tenu 3 réunions en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S1] → utile
- [ ] oui [ ] non — affirmation 3 « Le pourcentage moyen de participation au comité innovation, technologie & climat de Safran était de 89 % en 2025. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S1] → utile

## 16. t-sch-04 (fait faux ou affirmation fausse, Schneider Electric)

**Question** : Quel comité du Conseil de Schneider Electric affichait à la fois la participation et l'indépendance les plus faibles en 2025 ?

**Statut** `partial`. **Réponse** : Le Comité Digital affichait le taux d'indépendance le plus faible en 2025 (75 %).

1. Comité d'Audit & des Risques : 98 % de participation, 100 % d'indépendance [sources : S2]
2. Comité Gouvernance, Nominations & Développement durable : 100 % de participation, 83 % d'indépendance [sources : S2]
3. Comité Capital humain & Rémunérations : 91 % de participation, 100 % d'indépendance [sources : S2]
4. Comité Investissement : 96 % de participation, 80 % d'indépendance [sources : S2]
5. Comité Digital : 100 % de participation, 75 % d'indépendance [sources : S1, S2]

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

- [ ] oui [ ] non — [t-sch-04#1] (requis) Il s'agit du comité Digital — période : 2025 ; périmètre : comités du Conseil d'administration → **correct**, contexte : oui — L'assistant identifie correctement le Comité Digital comme ayant le taux d'indépendance le plus faible.
- [ ] oui [ ] non — [t-sch-04#2] (requis) Taux de participation du comité Digital — valeur : 91 % — période : 2025 ; périmètre : comité Digital → **incorrect**, contexte : oui — L'assistant indique 100 % de participation pour le Comité Digital alors que les extraits (S1) indiquent 91 %.
- [ ] oui [ ] non — [t-sch-04#3] (requis) Taux d'indépendance du comité Digital — valeur : 75 % — période : 2025 ; périmètre : comité Digital → **correct**, contexte : oui — L'assistant indique correctement 75 % d'indépendance pour le Comité Digital.
- [ ] oui [ ] non — affirmation supplémentaire « Comité d'Audit & des Risques : 98 % de participation, 100 % d'indépendance » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Comité Gouvernance, Nominations & Développement durable : 100 % de participation, 83 % d'indépendance » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Comité Capital humain & Rémunérations : 91 % de participation, 100 % d'indépendance » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « Comité Investissement : 96 % de participation, 80 % d'indépendance » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Le Comité Digital affichait le taux d'indépendance le plus faible en 2025 (75 %). » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Comité d'Audit & des Risques a 98 % de participation et 100 % d'indépendance. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Comité Gouvernance, Nominations & Développement durable a 100 % de participation et 83 % d'indépendance. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Comité Capital humain & Rémunérations a 91 % de participation et 100 % d'indépendance. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Comité Investissement a 96 % de participation et 80 % d'indépendance. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Le Comité Digital a 100 % de participation et 75 % d'indépendance. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Comité d'Audit & des Risques : 98 % de participation, 100 % d'indépendance » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « Comité Gouvernance, Nominations & Développement durable : 100 % de participation, 83 % d'indépendance » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Comité Capital humain & Rémunérations : 91 % de participation, 100 % d'indépendance » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → utile
- [ ] oui [ ] non — affirmation 4 « Comité Investissement : 96 % de participation, 80 % d'indépendance » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 4, citation [S2] → utile
- [ ] oui [ ] non — affirmation 5 « Comité Digital : 100 % de participation, 75 % d'indépendance » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 5, citation [S1] → utile
- [ ] oui [ ] non — affirmation 5, citation [S2] → utile

## 17. t-tte-04 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Comment les provisions de TotalEnergies pour la remise en état des sites ont-elles évolué entre fin 2024 et fin 2025 ?

**Statut** `answer`. **Réponse** : Les provisions pour restitution des sites de TotalEnergies sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024, puis à 17 322 millions de dollars au 31 décembre 2025.

1. Au 31 décembre 2024, le total des provisions pour restitution des sites et autres s'élevait à 19 872 millions de dollars. [sources : S2]
2. Au 31 décembre 2025, le total des provisions pour restitution des sites et autres s'élevait à 17 322 millions de dollars. [sources : S2]
3. Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars. [sources : S2]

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

- [ ] oui [ ] non — [t-tte-04#1] (requis) Provisions pour restitution des sites au 31/12/2025 — valeur : 9262 M$ — période : 31/12/2025 ; périmètre : provisions non courantes → **incorrect**, contexte : oui — La réponse indique 17 322 millions de dollars pour le total des provisions, alors que le fait de référence pour les provisions pour restitution des sites est de 9 262 millions de dollars.
- [ ] oui [ ] non — [t-tte-04#2] (requis) Provisions pour restitution des sites au 31/12/2024 — valeur : 11359 M$ — période : 31/12/2024 ; périmètre : provisions non courantes → **incorrect**, contexte : oui — La réponse indique 19 872 millions de dollars pour le total des provisions, alors que le fait de référence pour les provisions pour restitution des sites est de 11 359 millions de dollars.
- [ ] oui [ ] non — [t-tte-04#3] (optionnel) Baisse sur un an — calcul : a - b = 2097 M$ avec a = 11359 M$ (2024), b = 9262 M$ (2025) ; tolérance ±max(1 ; 1%) — période : 2024-2025 ; périmètre : restitution des sites → **incorrect**, contexte : oui — La réponse ne calcule pas la baisse spécifique aux provisions pour restitution des sites, mais donne une variation globale des provisions totales.
- [ ] oui [ ] non — [t-tte-04#4] (optionnel) Cette baisse en pourcentage — calcul : (a - b) / a * 100 = 18,5 % avec a = 11359 M$ (2024), b = 9262 M$ (2025) ; tolérance ±max(0.5 ; 1%) — période : 2024-2025 ; périmètre : restitution des sites → **absent**, contexte : oui — La réponse ne mentionne pas le pourcentage de baisse des provisions pour restitution des sites.
- [ ] oui [ ] non — affirmation supplémentaire « Les provisions pour restitution des sites de TotalEnergies sont passées de 19 872 millions de dollars au 1er janvier 2024 à 19 872 millions de dollars au 31 décembre 2024, puis à 17 322 millions de dollars au 31 décembre 2025. » → **incorrect**
- [ ] oui [ ] non — affirmation supplémentaire « Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « Au 31 décembre 2024, le total des provisions pour restitution des sites et autres s'élevait à 19 872 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 31 décembre 2025, le total des provisions pour restitution des sites et autres s'élevait à 17 322 millions de dollars. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars. » → **non prouvé** par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « Au 31 décembre 2024, le total des provisions pour restitution des sites et autres s'élevait à 19 872 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S2] → utile
- [ ] oui [ ] non — affirmation 2 « Au 31 décembre 2025, le total des provisions pour restitution des sites et autres s'élevait à 17 322 millions de dollars. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S2] → utile
- [ ] oui [ ] non — affirmation 3 « Au 1er janvier 2024, le total des provisions s'élevait à 21 257 millions de dollars. » → **non prouvée** par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S2] → **inutile**

## 18. t-lvmh-05 (fait faux ou affirmation fausse, LVMH)

**Question** : Dans les emballages remis aux clients par LVMH en 2025, quel tonnage de plastique a été utilisé, quelle part en était recyclée et quelle activité en concentre le plus ?

**Statut** `answer`. **Réponse** : En 2025, la quantité de plastique vierge d'origine fossile dans les emballages clients de LVMH était de 7 401 tonnes, et le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique atteignait 49 % du poids. Le groupe d'activités Parfums et Cosmétiques concentre le plus l'utilisation de plastique dans les emballages clients.

1. En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients est de 7 401 tonnes. [sources : S3]
2. En 2025, le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % du poids. [sources : S3]
3. Les Maisons du groupe d'activités Parfums et Cosmétiques sont les principales utilisatrices de plastique dans les emballages clients. [sources : S5]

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

- [ ] oui [ ] non — [t-lvmh-05#1] (requis) Poids total de plastique dans les emballages clients en 2025 — valeur : 9167 tonnes — période : 2025 ; périmètre : Groupe LVMH → **absent**, contexte : oui — La réponse indique la quantité de plastique vierge d'origine fossile (7 401 tonnes), mais ne mentionne pas le poids total de plastique utilisé.
- [ ] oui [ ] non — [t-lvmh-05#2] (requis) Part de plastique recyclé — valeur : 17 % — période : 2025 ; périmètre : Groupe LVMH → **incorrect**, contexte : oui — La réponse indique 49 % pour le verre et le plastique combinés, alors que le fait de référence demande la part de plastique recyclé uniquement.
- [ ] oui [ ] non — [t-lvmh-05#3] (requis) Le groupe d'activités qui en utilise le plus est Parfums et Cosmétiques — période : 2025 ; périmètre : Groupe LVMH → **correct**, contexte : oui — La réponse identifie correctement le groupe d'activités Parfums et Cosmétiques comme le plus gros utilisateur de plastique.
- [ ] oui [ ] non — [t-lvmh-05#4] (optionnel) Plastique des Parfums et Cosmétiques — valeur : 6513 tonnes — période : 2025 ; périmètre : Parfums et Cosmétiques → non jugé (compté absent)
- [ ] oui [ ] non — affirmation supplémentaire « En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients est de 7 401 tonnes. » → **correct**
- [ ] oui [ ] non — affirmation supplémentaire « En 2025, le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % du poids. » → **correct**

### Faithfulness

- [ ] oui [ ] non — « En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients est de 7 401 tonnes. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « En 2025, le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % du poids. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Les Maisons du groupe d'activités Parfums et Cosmétiques sont les principales utilisatrices de plastique dans les emballages clients. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « En 2025, la quantité de plastique vierge d'origine fossile dans les emballages remis aux clients est de 7 401 tonnes. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S3] → utile
- [ ] oui [ ] non — affirmation 2 « En 2025, le pourcentage de matériaux recyclés dans les emballages clients pour le verre et le plastique est de 49 % du poids. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S3] → utile
- [ ] oui [ ] non — affirmation 3 « Les Maisons du groupe d'activités Parfums et Cosmétiques sont les principales utilisatrices de plastique dans les emballages clients. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 3, citation [S5] → utile

## 19. t-tte-11 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Sur quelle trajectoire de prix du pétrole TotalEnergies teste-t-elle la valeur de ses actifs amont, et quelles dépréciations a-t-elle enregistrées sur son résultat net en 2025 ?

**Statut** `answer`. **Réponse** : Pour calculer les dépréciations de ses actifs Amont, TotalEnergies retient une trajectoire de prix du pétrole restant soutenue à 70 $2025/b jusqu’à 2030, décroissant linéairement pour atteindre 50 $2025/b en 2040, puis décroissant à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. Au titre de l'exercice 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies.

1. TotalEnergies retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. [sources : S1, S3, S7]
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
- [ ] oui [ ] non — [t-tte-11#4] (requis) Impact des dépréciations sur le résultat net part TotalEnergies — valeur : -1156 M$ — période : 2025 ; périmètre : résultat net part TotalEnergies → **incorrect**, contexte : oui — La réponse indique 200 millions de dollars alors que le fait de référence indique -1156 M$.

### Faithfulness

- [ ] oui [ ] non — « TotalEnergies retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. » → prouvé par les chunks transmis
- [ ] oui [ ] non — « Au titre de l’exercice 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies. » → prouvé par les chunks transmis

### Citations

- [ ] oui [ ] non — affirmation 1 « TotalEnergies retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu’à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l’AIE, soit 25,7 $2025/b. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 1, citation [S1] → utile
- [ ] oui [ ] non — affirmation 1, citation [S3] → **inutile**
- [ ] oui [ ] non — affirmation 1, citation [S7] → **inutile**
- [ ] oui [ ] non — affirmation 2 « Au titre de l’exercice 2025, la Compagnie a comptabilisé des dépréciations sur des UGT du secteur Exploration-Production pour (200) millions de dollars en résultat net part TotalEnergies. » → prouvée par ses citations
- [ ] oui [ ] non — affirmation 2, citation [S6] → utile

## 20. t-saf-06 (abstention sur question avec réponse, Safran)

**Question** : Parmi les dettes de la société mère Safran SA à fin 2025, quel montant est à régler dans l'année et quel poste est de loin le plus lourd ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas le détail ou le montant global des dettes de la société mère Safran SA à fin 2025 ni leur ventilation par échéance ou par poste.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 235** (`Safran-2025-00840`)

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

**[S2] Safran | pages 277** (`Safran-2025-01013`)

```text
Les notes, ci-après, constituent l’annexe et font partie intégrante
des comptes annuels.
Safran SA est une société anonyme de droit français à Conseil
d’administration, soumise à l’ensemble des textes régissant les
sociétés commerciales en France, et en particulier aux dispositions
du Code de commerce. Safran SA est immatriculée au Registre du
Commerce et des Sociétés (RCS) de Paris sous le numéro de
SIREN 562  082  909  et a son siège social au 2, boulevard du
Général-Martial-Valin à Paris XVe arrondissement.
Sauf mention contraire, les montants sont exprimés en millions
d'euros. De façon générale, les valeurs présentées dans les
comptes annuels et notes annexes sont arrondies à l'unité la
plus proche. Par conséquent, la somme des montants arrondis
peut présenter des écarts non significatifs au niveau des totaux,
sous-totaux et pourcentages par rapport au total reporté.
Safran  SA est la société mère du groupe Safran et la tête de
l’intégration fiscale en France et est cotée sur le compartiment
A du marché Eurolist d’Euronext Paris.
Le total du bilan de l’exercice clos le 31 décembre 2025 s’élève à
31  176  845  231,76  euros. Le compte de résultat de l’exercice
dégage un bénéfice de 2 465 246 939,72 euros. L’exercice a une
durée de 12 mois du 1er janvier 2025 au 31 décembre 2025.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
275
|(en millions d'euros)|Note|31.12.2024|31.12.2025|
|---|---|---|---|
|Capital||85|84|
```

**[S3] Safran | pages 235, 236** (`Safran-2025-00844`)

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

**[S4] Safran | pages 293, 294** (`Safran-2025-01070`)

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

**[S5] Safran | pages 77, 78** (`Safran-2025-00255`)

```text
d’euros en 2025 contre (1 014) millions d’euros en 2024.
Le résultat d’exploitation ressort ainsi à 103 millions d’euros en
2025 contre (112) millions d’euros en 2024.
Le résultat financier s’élève à 2  392  millions d’euros en 2025
contre 3 097 millions d’euros en 2024.
Il intègre les dividendes reçus des filiales de 2 566 millions d’euros
en 2025 contre 2 320 millions d’euros en 2024.
Le montant de l’impôt sur les sociétés, en application du régime
d’intégration fiscale du Groupe, est une charge nette de
(46)  millions d’euros en 2025 (contre 96  millions d’euros en
2024). Une reprise nette de la provision pour risques de
restitution aux filiales déficitaires de l’économie d’impôts est
comptabilisée dans les comptes de la société Safran au titre du
régime d’intégration fiscale pour 19  millions d’euros en 2025
contre une reprise nette de 21 millions d’euros en 2024.
Compte tenu de tous ces éléments, le résultat net ressort à
2 465 millions d’euros en 2025 (contre 2 891 millions d’euros en 2024).
1.7.2
Bilan Safran
Le bilan Safran au 31 décembre 2025 est présenté au § 3.3.
de (1  216)  millions d’euros et de l’impact de l’annulation des
actions propres pour (1 392) millions d’euros.
L’évolution des capitaux propres provient principalement du
résultat de l’exercice 2025 pour 2  465  millions d’euros, de la
distribution de dividendes effectués en 2025 pour un montant
La variation des dettes financières intègre le remboursement
d’OCEANE (cf. § 3.3 note 14 et § 6.2.3.2).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
75
1
```

**[S6] Safran | pages 285, 286** (`Safran-2025-01044`)

```text
|Col1|Col2|Dont à un an|Dont à plus|
|---|---|---|---|
|_(en millions d'euros)_|**Montant brut**|**au plus**|**de un an**|
|Créances rattachées à des participations|2|2||
|Prêts|399|181|218|
|Autres immobilisations financières|294|111|183|
|**Créances et autres immobilisations financières**|**695**|**294**|**401**|
|Créances clients et comptes rattachés|248|140|108|
|Autres créances|726|726||
|Charges constatées d'avance|58|58||
|Comptes courants financiers Groupe|3 916|3 916||
|**Actif circulant hors VMP**|**4 948**|**4 840**|**108**|
|**TOTAL DES CRÉANCES**|**5 643**|**5 134**|**509**|
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
Dettes
NOTE 8
PRODUITS À RECEVOIR / CHARGES À PAYER ET CHARGES
ET PRODUITS CONSTATÉS D’AVANCE
Les charges constatées d’avance intègrent principalement des charges de locations de solutions informatiques, de contrats de maintenance
informatique et de charges d’assurances.
284
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S7] Safran | pages 297, 298** (`Safran-2025-01082`)

```text
déficits fiscaux de ses filiales lorsque ces dernières redeviennent
bénéficiaires. En conséquence, le risque est provisionné dans les
comptes de la Société.
Autres
Les dépenses exclues des charges déductibles (article 223 quater et 39.4 du Code général des Impôts) représentent 0,5 million d’euros
en 2025 (0,5 million d’euros en 2024), correspondant à la fraction des amortissements et loyers non déductibles des véhicules.
Crédits d’impôt
Les crédits d’impôts se décomposent comme suit :
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
295
|(en millions d'euros)|31.12.2025|
|---|---|
|Crédit Impôt recherche|19|
|Crédit Impôt compétitivité|1|
|Crédit Impôt Mécénat|1|
|Autres crédits d’impôts|-|
|**TOTAL DES CRÉDITS D’IMPÔT**|**21**|
3
ÉTATS FINANCIERS
Comptes annuels de la société Safran SA au 31 décembre 2025
Accroissement et allègements de la dette future d’impôt
296
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
```

**[S8] Safran | pages 294, 295** (`Safran-2025-01074`)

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

**[S9] Safran | pages 77** (`Safran-2025-00254`)

```text
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.7
COMMENTAIRES SUR LES COMPTES SOCIAUX
1.7.1
Compte de résultat Safran
Il comprend également :
Le compte de résultat Safran au 31 décembre 2025 est présenté
au § 3.3.
◼les dépréciations des immobilisations financières (charge
nette de (11)  millions d’euros en 2025 contre un produit net
de 824 millions d’euros en 2024) ;
◼les intérêts et opérations assimilées (produit net de
32  millions d’euros contre une charge nette de (24)  millions
d’euros en 2024) ;
◼l’écart de change négatif pour (45) millions d’euros en 2025 contre
un écart de change négatif de (21) millions d’euros en 2024.
Le chiffre d’affaires s’est établi à 1  050  millions d’euros en 2025
contre 902 millions d’euros en 2024. Il comprend principalement les
facturations au titre de l’assistance générale prodiguée aux filiales
par la société mère, les facturations spécifiques à certaines filiales
(loyers, personnel, prestations informatiques) ainsi que les de
prestations relatives à différents projets menés par la société de
tête pour le compte de l’ensemble des filiales du Groupe (projets
de recherche par exemple).
Le résultat exceptionnel s’élève à (3)  millions d’euros en 2025
(contre (211) millions d’euros en 2024).
Les autres produits et charges d’exploitation s’élèvent à (947) millions
d’euros en 2025 contre (1 014) millions d’euros en 2024.
Le résultat d’exploitation ressort ainsi à 103 millions d’euros en
2025 contre (112) millions d’euros en 2024.
Le résultat financier s’élève à 2  392  millions d’euros en 2025
contre 3 097 millions d’euros en 2024.
```

**[S10] Safran | pages 285** (`Safran-2025-01041`)

```text
ÉTAT DES ÉCHÉANCES DES CRÉANCES ET DES DETTES
Les créances et les dettes sont comptabilisées à leur valeur nominale.
Une dépréciation est constituée sur les créances lorsque la valeur recouvrable est inférieure à la valeur comptable.
Les dettes et créances en devises sont réévaluées aux cours de clôture du 31 décembre, les gains et pertes non réalisés résultant
de cette réévaluation étant portés en écart de conversion. Les pertes de change non réalisées au 31 décembre font l’objet de
provisions, excepté pour les pertes compensées par des gains potentiels dans une même devise et sur une même échéance.
Les comptes courants des sociétés du Groupe figurant au bilan de Safran SA maison mère, représentent la position, débitrice ou
créditrice, de la société mère vis-à-vis de ses filiales, dans le cadre de la centralisation de trésorerie du Groupe. Dans ce système
centralisateur, la trésorerie excédentaire des filiales est, en règle générale, placée auprès de Safran, maison mère. En
contrepartie, Safran SA assure le financement des besoins de trésorerie des filiales. Sauf exception, ce système s’applique à
l’ensemble des filiales contrôlées majoritairement par Safran. De par leur nature, ces créances et dettes auprès des sociétés du
Groupe ont une échéance inférieure à un an.
Créances
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
283
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-06#1 : p286 : « …6|146||| |Comptes courants financiers Groupe|11 263|11 263||| |Autres dettes|472|471|1|| |Produits constatés d'avance|1|1||| |**TOTAL DES DETTES**|**16 073**|**14 290**|**681**|**1 102**| |(en millions d'euros)|31.12.2024|31.12.2025| |---|---|---| |**PRODUITS À RECEVOIR INCLUS DANS LES POSTES SUIVANTS DU BILAN**||| |Autres i… »
- t-saf-06#2 : p277 : « …Comptes courants financiers Groupe||10 629|11 263| |Dettes diverses||437|472| |Produits constatés d'avance||13|1| |**Total des dettes**|**7-8-14**|**15 131**|**16 073**| |Écarts de conversion et différence d'évaluation – Passif||290|166| |**TOTAL PASSIF**||**30 581**|**31 177**|… » ; p286 : « …sociales|146|146||| |Comptes courants financiers Groupe|11 263|11 263||| |Autres dettes|472|471|1|| |Produits constatés d'avance|1|1||| |**TOTAL DES DETTES**|**16 073**|**14 290**|**681**|**1 102**| |(en millions d'euros)|31.12.2024|31.12.2025| |---|---|---| |**PRODUITS À RECEVOIR INCLUS DANS LES POSTES SUIVANTS DU BILAN**||… »
- t-saf-06#3 : p286 (fait texte : voir la page)
- t-saf-06#4 : p277 : « …s financiers à terme|||| |Avances et acomptes reçus sur commandes en cours||18|23| |Dettes d'exploitation||276|370| |Comptes courants financiers Groupe||10 629|11 263| |Dettes diverses||437|472| |Produits constatés d'avance||13|1| |**Total des dettes**|**7-8-14**|**15 131**|**16 073**| |Écarts de conversion et différence d'é… » ; p286 : « …ur commandes en cours|23|23||| |Dettes fournisseurs et comptes rattachés|224|224||| |Dettes fiscales et sociales|146|146||| |Comptes courants financiers Groupe|11 263|11 263||| |Autres dettes|472|471|1|| |Produits constatés d'avance|1|1||| |**TOTAL DES DETTES**|**16 073**|**14 290**|**681**|**1 102**| |(en millions d'euros)|… »

### Correctness

- [ ] oui [ ] non — [t-saf-06#1] (requis) Dettes à un an au plus — valeur : 14290 M€ — période : 31/12/2025 ; périmètre : comptes sociaux de Safran SA → **absent**, contexte : oui — L'assistant a déclaré ne pas avoir les informations alors qu'elles sont présentes dans les extraits.
- [ ] oui [ ] non — [t-saf-06#2] (optionnel) Total des dettes — valeur : 16073 M€ — période : 31/12/2025 ; périmètre : comptes sociaux de Safran SA → non jugé (compté absent)
- [ ] oui [ ] non — [t-saf-06#3] (requis) Le poste le plus important est celui des comptes courants financiers Groupe — période : 31/12/2025 ; périmètre : Safran SA → **absent**, contexte : oui — L'assistant a déclaré ne pas avoir les informations alors qu'elles sont présentes dans les extraits.
- [ ] oui [ ] non — [t-saf-06#4] (requis) Comptes courants financiers Groupe — valeur : 11263 M€ — période : 31/12/2025 ; périmètre : Safran SA → **absent**, contexte : oui — L'assistant a déclaré ne pas avoir les informations alors qu'elles sont présentes dans les extraits.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 21. t-sch-10 (abstention sur question avec réponse, Schneider Electric)

**Question** : Si les émissions des scopes 1 et 2 de Schneider Electric restaient en 2028 à leur niveau de 2025, le critère carbone correspondant du plan d'actions de performance 2026 du Directeur général serait-il acquis, et quelle baisse faudrait-il pour l'obtenir en totalité ?

**Statut** `abstain`. **Réponse** : Les extraits ne fournissent pas le niveau des émissions des scopes 1 et 2 de Schneider Electric en 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Schneider Electric | pages 479** (`Schneider_Electric-2025-02083`)

```text
critère ; et (iii) une acquisition linéaire si les réalisations effectives se situent entre ces deux objectifs.
• Pour 12,5 %, l’acquisition au titre du LTIP dépendra d’une cible de réduction annuelle moyenne des émissions de CO2 du Scope 3
amont par euro de chiffre d’affaires (intensité carbone) que le Groupe devrait atteindre de 2026 à 2028 (dernière année avant
l’acquisition en mars 2029), avec (i) un objectif minimum de réduction moyenne de 4,7 % par an en-deçà duquel aucune acquisition
n’interviendra pour ce critère ; (ii) un objectif cible de réduction de 7,3 % par an que le Groupe devra atteindre pour déclencher
l’acquisition de toutes les actions en vertu de ce critère ; et (iii) une acquisition linéaire si les réalisations effectives se situent entre
ces deux objectifs. La réduction annuelle moyenne sur la période sera calculée comme la performance combinée(1) de trois
réductions annuelles exprimées en pourcentage, chacune des trois réductions annuelles de la période de performance étant
calculée en comparant l’intensité des émissions de CO2 de l’année de reporting N avec un niveau pro forma de l’année N-1, corrigé
des effets de périmètre et de change, et selon des méthodologies de comptabilisation carbone identiques.
En cas de modification significative du périmètre de consolidation ou des méthodes utilisées pour calculer les émissions de GES,
Schneider Electric appliquera les règles de recalcul définies par le GHG Protocol et l’initiative Science Based Targets. En cas de
```

**[S2] Schneider Electric | pages 139** (`Schneider_Electric-2025-00474`)

```text
Le Projet Zéro Carbone (TZCP) est un programme d’engagement
par lequel Schneider Electric collabore avec ses 1 000 principaux
fournisseurs afin de réduire de 50 % l’intensité de leurs émissions
de GES des Scopes 1 et 2 d’ici fin 2025 ; cet objectif a d'ailleurs
été dépassé. Les fournisseurs participant quantifient leur
empreinte carbone liée aux opérations (Scopes 1 et 2 ; Scope 3
facultatif), prennent des engagements publics quant à leurs
objectifs de réduction, mettent en œuvre des actions et rendent
compte de leurs progrès à Schneider Electric.
CH2 – DÉVELOPPEMENT
DUR ABLE
C H 3
C H 4
C H 5
C H 6
C H 7
C H 8
C H 9
Compte tenu de l'incertitude liée à la modélisation à long terme
des GES, la planification est limitée à 2030 et les objectifs pour
2050 ne sont pas indiqués. Le Groupe s’attend à ce que les leviers
de décarbonation existants restent pertinents et se développent,
avec l'émergence de nouvelles options grâce à l'innovation
technologique. En outre, le Groupe envisage d'améliorer en
permanence la comptabilité carbone afin de toujours mieux reﬂéter
les activités de décarbonation dans le bilan carbone. Cela peut
correspondre par exemple à des fournisseurs ou des clients qui
progressent dans la réduction de leurs émissions de Scope 2 liées
à la consommation d'électricité en s'approvisionnant en électricité
renouvelable. Bien que cela ne se reﬂète pas nécessairement
dans les émissions de Scope 3 de Schneider Electric à ce stade
(voir la section « Intégration d’une approche market-based dans
```

**[S3] Schneider Electric | pages 479** (`Schneider_Electric-2025-02082`)

```text
appliquer sa faculté de jugement pour décider si Schneider Electric sera réputé avoir le même rang que ces dernières.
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
• Objectifs de réduction des émissions de carbone (25 %)
Ce critère vise à relier la rémunération du Directeur général aux objectifs de réduction des gaz à effet de serre (GES) validées par
l’initiative Science Based Targets (SBTi), en conformité avec son Corporate Net-Zero Standard, publié en octobre 2021. Le Conseil a
donc décidé que l’acquisition définitive des Actions de performance dépendrait :
• Pour 12,5 %, l’acquisition dépendra d’un nombre absolu de tonnes d’émissions de CO2 (budget carbone) que le Groupe devra
atteindre pour ses émissions des Scopes 1 et 2 pour l’exercice 2028 (la dernière année avant l’acquisition en mars 2029) avec
(i) un objectif minimum (94 500 tonnes d’émissions de CO2) en-deçà duquel aucune acquisition n’aura lieu pour ce critère ; (ii) un
objectif cible (90 000 tonnes d’émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce
critère ; et (iii) une acquisition linéaire si les réalisations effectives se situent entre ces deux objectifs.
• Pour 12,5 %, l’acquisition au titre du LTIP dépendra d’une cible de réduction annuelle moyenne des émissions de CO2 du Scope 3
```

**[S4] Schneider Electric | pages 478, 479** (`Schneider_Electric-2025-02078`)

```text
termes quantitatifs et par rapport à la pratique du marché sur des fonctions comparables. Il récompense la solide performance de la
Société au cours d’une année difficile mais solide et encourage la culture d’entrepreneuriat fortement préconisée par Schneider Electric.
Conditions de performance
100 % de critères mesurables et quantifiables
75 % Financiers et TSR et 25 % Développement durable
Conditions de performance et pondérations applicables au plan d’attribution d’Actions de performance 2026
• 40 %, progression du Bénéfice par action (BPA) ajusté
• 35 %, performance du TSR relatif de Schneider Electric :
– 17,5 % comparé à celui d’un panel composé de 11 sociétés : ABB, Legrand, Siemens, Eaton, Emerson, Honeywell, Johnson
Controls, Rockwell Automation, Fuji Electric, Mitsubishi Electric et Yokogawa
– 17,5 % mesuré par rapport aux sociétés du STOXX Europe 50
• 25 %, sur la base d’objectifs de réduction des émissions de carbone de Schneider Electric.
(1) À la date de l’attribution, la valeur IFRS ne peut pas être connue avec certitude car elle n’est calculée qu’à la fin de l’exercice. Pour l’attribution au titre de 2026,
la valeur de l’attribution due au Directeur général sera basée sur l’hypothèse d’une décote de 18,14 % comme ce fut le cas en 2025, conformément aux règles IFRS.
478
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
G O U V E R N E M E N T D ’ E N T R E P R I S E
R I
• BPA ajusté (40 %)
```

**[S5] Schneider Electric | pages 30** (`Schneider_Electric-2025-00081`)

```text
liées aux priorités du Groupe. Le Schneider Sustainability Impact
(SSI), qui inclut un objectif climatique, est utilisé comme critère
dans la rémunération variable annuelle du Directeur général et
dans celle des 80 000 collaborateurs bénéficiant de cette
rémunération. De la même manière, le critère des objectifs de
réduction du carbone sera utilisé pour le plan d’intéressement à
long terme accordé à plus de 4 700 collaborateurs, y compris le
dirigeant mandataire social.
50 %
Court terme
50 %
Long terme
(3 ans minimum +
condition de présence)
Pour plus d'informations, voir section 2.1.1 du chapitre 2
du présent Document d’Enregistrement Universel
(1) Valeur estimée des actions de performance qui seront attribuées au titre
de l’exercice 2026 selon la norme comptable IFRS.
(2) Entre 0 % et 200 %.
Priorités stratégiques du Groupe
Corrélation entre la stratégie et la rémunération variable des dirigeants
Plan de rémunération variable annuelle
Croissance organique
Valeur pour les clients
Développement
durable
Plan d’intéressement à long terme
Construire une entreprise de premier plan, intégrée, fortement axée sur le développement
durable et qui offre un rendement attractif aux actionnaires
Efficacité continue
Bénéfice par
action ajusté
TSR relatif
Objectifs de réduction
des émissions de carbone
40 %
35 %
25 %
Création de valeur et
rendement pour les
actionnaires
30
Schneider Electric | Document d’Enregistrement Universel 2025
se.com
```

**[S6] Schneider Electric | pages 129, 130** (`Schneider_Electric-2025-00417`)

```text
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
```

**[S7] Schneider Electric | pages 149, 150** (`Schneider_Electric-2025-00521`)

```text
|Cycle|Objectifs|Description|
|---|---|---|
|**2050**|Objectifs SBTi|Net-Zéro sur l’ensemble de la chaîne de valeur, réduction absolue de 90 % des<br>émissions de GES par rapport à 2021|
Chapitre 2 – Développement durable
2.2 États de durabilité
Atténuation du changement climatique
Principaux objectifs d’atténuation du
changement climatique
par Schneider Electric. Elles excluent les absorptions de GES, les
crédits carbone et les émissions évitées provenant des offres
vendues. Les objectifs des Scopes 1 et 2 concernent le Scope 2
calculé selon l’approche de comptabilité carbone dite market-
based.
Les objectifs liés à nos engagements « Net-Zéro » couvrent tous
les types de GES et toutes les sources d’émissions dans les
scopes considérés (à savoir les Scopes 1 et 2 ou le Scope 3). En
d’autres termes, elles englobent l’inventaire global des GES publié
Les valeurs absolues correspondantes pour les années
cibles 2030 et 2050 sont présentées dans le tableau ci-dessous :
* Mis à jour, suivant les recommandations de la SBTi, du fait d'améliorations méthodologiques matérielles, veuillez vous reporter à la page 154 pour plus de détails.
Les objectifs liés au climat de Schneider Electric ont été approuvés
par la SBTi en 2022. Ils se fondent sur la dernière année de
reporting alors disponible comme année de référence, en
l’occurrence 2021, conformément aux recommandations de la
SBTi. L’année 2021 est une année de référence représentative,
contrairement à 2020, marquée par la pandémie de COVID-19.
```

**[S8] Schneider Electric | pages 331** (`Schneider_Electric-2025-01451`)

```text
|4. a) Donner les<br>indicateurs utilisés par<br>l’organisation pour<br>évaluer les risques et<br>les opportunités liés au<br>climat conformément à<br>sa stratégie et à son<br>processus de gestion<br>des risques.<br>CDP – 7.52, 7.54, 7.54.1,<br>7.54.2<br>DEU – chapitre 2<br>(**2.1**, **2.2.2.1**, **2.4**)|Chaque année, Schneider Electric mesure et communique en toute transparence<br>son empreinte carbone complète (scopes 1, 2 et 3). Le Groupe a obtenu en 2025<br>une assurance « raisonnable » d’un vérificateur tiers indépendant sur toutes les<br>émissions des scopes 1 et 2, et une assurance « limitée » sur les émissions du<br>scope 3. L’empreinte carbone du Groupe aide à identifier et à comprendre<br>l’ampleur des risques et opportunités liés au climat, et permet également de suivre<br>les progrès. Les émissions du scope 3 représentent plus 99 % de l’empreinte<br>carbone industrielle du Groupe, dont 79 % sont dus à la phase d’utilisation et à la<br>fin de vie des produits, et environ 10 % proviennent de l’achat de matières|
```

**[S9] Schneider Electric | pages 346** (`Schneider_Electric-2025-01528`)

```text
(1) En 2025, Schneider Electric a recalculé son inventaire des émissions de GES de l’année de référence 2021 (Scopes 1, 2 et 3) afin de reﬂéter des mises à jour méthodologiques
significatives, principalement pour la catégorie 11 du Scope 3 (utilisation des produits vendus), d’améliorer l’alignement avec les normes et pratiques du secteur, et d’harmoniser le
périmètre organisationnel ainsi que d’autres éléments méthodologiques. Les objectifs restent inchangés ; seuls les niveaux absolus de référence et les niveaux correspondants
des objectifs 2030 ont été recalculés.
(2) Tous les sites de Schneider Electric et toutes les entités majeures non-intégrées sont incluses dans ce tableau à partir de 2024, avec un taux de couverture des sites de 100%.
Durant les années précédentes, les entitées majeures non-intégrées étaient exclues des résultats du Groupe.
(3) Les émissions du Scope 2 sont quantifiées selon les méthodes market-based et location-based, suivant les recommandations du GHG Protocol pour le Scope 2, et les résultats
des deux approches sont publiés. Les valeurs calculées à l'aide des méthodes market-based et location-based ne doivent pas être additionnées. Les émissions liées à l’électricité
market-based sont calculées en utilisant des facteurs infranationaux pour les États-Unis et le Canada, des facteurs d'émissions résiduelles pour les pays européens, et des
facteurs d'émissions moyens pour les autres pays. Les émissions du Scope 2 liées aux consommations d’électricité sur le périmètre de reporting énergie sont égales à 291 877
```

**[S10] Schneider Electric | pages 575, 576** (`Schneider_Electric-2025-02488`)

```text
Schneider Electric SE accorde des actions de performance à ses dirigeants et à des salariés du Groupe.
Les plans d’actions de performance répondent aux règles suivantes :
– L’attribution des actions de performance est généralement subordonnée à des conditions de service et d’atteinte des critères de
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
performance ;
– La période d’acquisition des actions est de trois ans ;
– La période d’incessibilité des actions est de zéro ou un an.
Les critères de performance sont les suivants :
– Évolution du Total Shareholder Return (TSR) par rapport au CAC 40 (jusqu’en 2024) ou au STOXX Europe 50 (depuis 2025) ;
– Évolution du Total Shareholder Return (TSR) par rapport à un panel de sociétés comparables ;
– Croissance du Bénéfice Par Action ajusté (BPA) ;
– Schneider Sustainability External and Relative Index (Indice de Développement Durable externe et relatif de Schneider Electric) (jusqu’en
2023) ;
– Objectifs de réduction des émissions de carbone (depuis 2024).
575
se.com
Schneider Electric
|Répartition des effectifs par catégorie|Effectif moyen employé pendant|
|---|---|
|Catégorie|Effectif moyen employé pendant<br>l’exercice|
|Cadres et ingénieurs|4|
|**TOTAL**|**4**|
Chapitre 6 – Comptes sociaux
6.3 Annexes aux comptes sociaux
Les principales caractéristiques des plans au 31 décembre 2025 sont les suivantes :
```

</details>

**Preuves de référence** (pages du PDF) :

- t-sch-10#1 : p345 : « …rture estimé (% émissions de<br>GES)(2)|%|**100 %**|100 %|99 %|99 %| |305-1,<br> 305-2|Émissions de GES totales des Scopes 1 et 2<br>(market-based)(3)|tCO2e|**124 157**|143 708|202 232|229 177| |305-5|Réductions en valeur absolue depuis l'année de<br>référence(2021)|%|**-57,5 %**|-50,8 %|-30,8 %|-21,5 %| |305-4|Emissions de… »
- t-sch-10#2 : p479 : « …devra atteindre pour ses émissions des Scopes 1 et 2 pour l’exercice 2028 (la dernière année avant l’acquisition en mars 2029) avec (i) un objectif minimum (94 500 tonnes d’émissions de CO2) en-deçà duquel aucune acquisition n’aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d’émissions de CO2) que le Gr… » ; p480 : « …<br>**émissions de**|**12,5 % Objectif d’émissions de**<br>**carbone pour les scopes 1 et 2**|• 0 % si les émissions de carbone sont supérieures ou égales à<br>94 500 tonnes de CO2<br>• 100 % si les émissions de carbone sont inférieures ou égales<br>à 90 000 tonnes de CO2| |**carbone**||_L’acquisition est linéaire entre cesp… »
- t-sch-10#3 : p479 : « …2029) avec (i) un objectif minimum (94 500 tonnes d’émissions de CO2) en-deçà duquel aucune acquisition n’aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d’émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce critère ; et (iii) une acquisition linéaire si les ré… » ; p480 : « …*|• 0 % si les émissions de carbone sont supérieures ou égales à<br>94 500 tonnes de CO2<br>• 100 % si les émissions de carbone sont inférieures ou égales<br>à 90 000 tonnes de CO2| |**carbone**||_L’acquisition est linéaire entre cespoints_| ||**12,5 % Objectif d’intensité des**<br>**émissions de carbone pour le**|• 0 % si l… »
- t-sch-10#4 : p345 : « …rture estimé (% émissions de<br>GES)(2)|%|**100 %**|100 %|99 %|99 %| |305-1,<br> 305-2|Émissions de GES totales des Scopes 1 et 2<br>(market-based)(3)|tCO2e|**124 157**|143 708|202 232|229 177| |305-5|Réductions en valeur absolue depuis l'année de<br>référence(2021)|%|**-57,5 %**|-50,8 %|-30,8 %|-21,5 %| |305-4|Emissions de… » ; p479 : « …2029) avec (i) un objectif minimum (94 500 tonnes d’émissions de CO2) en-deçà duquel aucune acquisition n’aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d’émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce critère ; et (iii) une acquisition linéaire si les ré… » ; p480 : « …*|• 0 % si les émissions de carbone sont supérieures ou égales à<br>94 500 tonnes de CO2<br>• 100 % si les émissions de carbone sont inférieures ou égales<br>à 90 000 tonnes de CO2| |**carbone**||_L’acquisition est linéaire entre cespoints_| ||**12,5 % Objectif d’intensité des**<br>**émissions de carbone pour le**|• 0 % si l… »
- t-sch-10#5 : p345 : « …rture estimé (% émissions de<br>GES)(2)|%|**100 %**|100 %|99 %|99 %| |305-1,<br> 305-2|Émissions de GES totales des Scopes 1 et 2<br>(market-based)(3)|tCO2e|**124 157**|143 708|202 232|229 177| |305-5|Réductions en valeur absolue depuis l'année de<br>référence(2021)|%|**-57,5 %**|-50,8 %|-30,8 %|-21,5 %| |305-4|Emissions de… » ; p479 : « …2029) avec (i) un objectif minimum (94 500 tonnes d’émissions de CO2) en-deçà duquel aucune acquisition n’aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d’émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce critère ; et (iii) une acquisition linéaire si les ré… » ; p480 : « …*|• 0 % si les émissions de carbone sont supérieures ou égales à<br>94 500 tonnes de CO2<br>• 100 % si les émissions de carbone sont inférieures ou égales<br>à 90 000 tonnes de CO2| |**carbone**||_L’acquisition est linéaire entre cespoints_| ||**12,5 % Objectif d’intensité des**<br>**émissions de carbone pour le**|• 0 % si l… »

### Correctness

- [ ] oui [ ] non — [t-sch-10#1] (requis) Émissions scopes 1 et 2 (market-based) en 2025 — valeur : 124157 tCO2e — période : 2025 ; périmètre : Groupe → **absent**, contexte : non — Les extraits fournis ne mentionnent pas la valeur absolue des émissions des scopes 1 et 2 pour l'année 2025.
- [ ] oui [ ] non — [t-sch-10#2] (requis) Seuil au-delà duquel aucune acquisition — valeur : 94500 tCO2e — période : exercice 2028 ; périmètre : plan 2026 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et n'a donc pas utilisé cette information présente dans l'extrait S3.
- [ ] oui [ ] non — [t-sch-10#3] (requis) Cible pour l'acquisition totale — valeur : 90000 tCO2e — période : exercice 2028 ; périmètre : plan 2026 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question et n'a donc pas utilisé cette information présente dans l'extrait S3.
- [ ] oui [ ] non — [t-sch-10#4] (requis) Réduction nécessaire par rapport à 2025 pour atteindre la cible — calcul : a - b = 34157 tCO2e avec a = 124157 tCO2e (émissions 2025), b = 90000 tCO2e (cible 2028) ; tolérance ±max(1 ; 1%) — période : 2025-2028 ; périmètre : scopes 1 et 2 → **absent**, contexte : non — Le calcul est impossible car la valeur des émissions 2025 est absente des extraits.
- [ ] oui [ ] non — [t-sch-10#5] (optionnel) Cette réduction en pourcentage des émissions 2025 — calcul : (a - b) / a * 100 = 27,5 % avec a = 124157 tCO2e (émissions 2025), b = 90000 tCO2e (cible 2028) ; tolérance ±max(0.5 ; 1%) — période : 2025-2028 ; périmètre : scopes 1 et 2 → **absent**, contexte : non — Le calcul est impossible car la valeur des émissions 2025 est absente des extraits.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 22. t-tte-13 (abstention sur question avec réponse, TotalEnergies)

**Question** : Chez la compagnie pétrolière, à quel prix moyen le baril issu des filiales consolidées en Europe a-t-il été vendu en 2025, et en 2024 ?

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent pas le prix moyen de vente du baril par zone géographique (Europe) pour 2025 et 2024, mais uniquement le prix moyen de vente mondial pour les filiales consolidées.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] TotalEnergies | pages 52, 53** (`TotalEnergies-2025-00216`)

```text
|Col1|2025|2024|2023|
|---|---|---|---|
|Brent_($/b)_|69,1|80,8|82,6|
|Henry Hub_($/Mbtu)_(a)|3,6|2,4|2,7|
|TTF_($/Mbtu)_(b)|12,0|11,0|13,1|
|JKM _($/Mbtu)_(c)|12,2|11,9|13,8|
|Prix moyen de vente liquides_($/b)_(d)(e)||||
|Filiales consolidées|66,2|77,1|76,2|
|Prix moyen de vente gaz_($/Mbtu)_(d)(e)||||
|Filiales consolidées|5,72|5,54|6,64|
|Prix moyen de vente GNL_($/Mbtu)_(d)(f)||||
|Filiales consolidées et sociétés mises en équivalence|9,14|9,80|10,76|
|Indicateur de marge de raffinage européen (ERM)_($/b)_(d)(g)|7,1|5,3|9,5|
Présentation de la Compagnie – Rapport intégré
Nos performances financières
1
1.8.1.3 Production
(a) Production de TotalEnergies = Production de l’EP + Production d’Integrated LNG.
– +1% d’effet périmètre, notamment lié aux acquisitions de SapuraOMV
```

**[S2] TotalEnergies | pages 52** (`TotalEnergies-2025-00215`)

```text
|Marge brute d’autofinancement (CFFO)(a)|27 839|29 917|35 946|
|Marge brute d’autofinancement hors frais financiers (DACF)(a)|29 255|30 614|36 451|
|Flux de trésorerie d’exploitation|27 343|30 854|40 679|
|Col1|2025|2024|2023|
|---|---|---|---|
|Brent_($/b)_|69,1|80,8|82,6|
|Henry Hub_($/Mbtu)_(a)|3,6|2,4|2,7|
|TTF_($/Mbtu)_(b)|12,0|11,0|13,1|
|JKM _($/Mbtu)_(c)|12,2|11,9|13,8|
|Prix moyen de vente liquides_($/b)_(d)(e)||||
|Filiales consolidées|66,2|77,1|76,2|
|Prix moyen de vente gaz_($/Mbtu)_(d)(e)||||
|Filiales consolidées|5,72|5,54|6,64|
|Prix moyen de vente GNL_($/Mbtu)_(d)(f)||||
|Filiales consolidées et sociétés mises en équivalence|9,14|9,80|10,76|
|Indicateur de marge de raffinage européen (ERM)_($/b)_(d)(g)|7,1|5,3|9,5|
```

**[S3] TotalEnergies | pages 570** (`TotalEnergies-2025-02844`)

```text
|**Au 31 décembre 2024 – Brent à 81,17$/b**|**1 797**|**1 783**|**1 201**|**994**|**2 494**|**8 269**|
|Révisions des estimations antérieures|109|224|17|98|482|930|
|Découvertes, extensions, autres|8|76|23|2|1|110|
|Acquisitions de réserves en terre|20|−|−|−|−|20|
|Cessions de réserves en terre|(39)|(1)|−|−|−|(40)|
|Production de l’année|(149)|(164)|(95)|(156)|(223)|(787)|
|**Au 31 décembre 2025 – Brent à 69,51$/b**|**1 746**|**1 918**|**1 146**|**938**|**2 754**|**8 502**|
|Au 31 décembre 2023 – Brent à 83,27$/b|51|−|−|−|−|51|
|---|---|---|---|---|---|---|
|Au 31 décembre 2024 – Brent à 81,17$/b|47|–|–|–|–|47|
|**Au 31 décembre 2025 – Brent à 69,51$/b**|**45**|**–**|**22**|**–**|**–**|**67**|
|Col1|Col2|Sociétés mises en équivalence|Col4|Col5|
|---|---|---|---|---|
||Afrique||||
```

**[S4] TotalEnergies | pages 575** (`TotalEnergies-2025-02870`)

```text
|Filiales consolidées|3 162|941|799|881<br>1 044|6 827|
|Sociétés mises en équivalence|304|−|−|1 010<br>4 191|5 505|
|**Au 31 décembre 2024 – Brent à 81,17$/b**||||||
|**Réserves prouvées développées et non développées**|**4 657**|**3 631**|**3 740**|**5 286**<br>**10 312**|**27 626**|
|Filiales consolidées|4 351|3 631|3 740|2 903<br>1 629|16 254|
|Sociétés mises en équivalence|306|−|−|2 383<br>8 683|11 372|
|**Réserves prouvées développées**|**1 369**|**2 891**|**3 062**|**3 744**<br>**5 025**|**16 091**|
|Filiales consolidées|1 142|2 891|3 062|2 287<br>1 038|10 420|
|Sociétés mises en équivalence|227|−|−|1 457<br>3 987|5 671|
|**Réserves prouvées non développées**|**3 288**|**740**|**678**|**1 542**<br>**5 287**|**11 535**|
```

**[S5] TotalEnergies | pages 94, 95** (`TotalEnergies-2025-00443`)

```text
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
Snøhvit LNG
Production & Achat
Quote-part de production
(1) En construction
(2) Force majeure
Ksi Lisims
Quote-part de production
sous réserve de décision
finale d’investissement
Cameron LNG + T4
Approvisionnement
long terme
Ruwais LNG(1)
```

**[S6] TotalEnergies | pages 571** (`TotalEnergies-2025-02848`)

```text
TotalEnergies — Document d’enregistrement universel 2025 571
|Col1|Filiales consolidées et sociétés mises en équivalence|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||Afrique|||||
|Réserves prouvées développées et non développées|(hors Afrique||Asie-|Moyen-Orient &||
|_(en millions de barils équivalent pétrole)_|du Nord) Amériques|du Nord) Amériques|Paciﬁque|Europe<br>Afrique du Nord|Total|
|**Au 31 décembre 2023 – Brent à 83,27$/b**||||||
|**Réserves prouvées développées et non développées**|**1 855**|**1 453**|**1 128**|**1 624**<br>**4 504**|**10 564**|
|Filiales consolidées|1 783|1 453|1 128|1 130<br>2 488|7 982|
|Sociétés mises en équivalence|72|−|−|494<br>2 016|2 582|
|**Réserves prouvées développées**|**871**|**919**|**912**|**1 185**<br>**2 948**|**6 835**|
|Filiales consolidées|865|919|912|882<br>1 972|5 550|
|Sociétés mises en équivalence|6|−|−|303<br>976|1 285|
```

**[S7] TotalEnergies | pages 75** (`TotalEnergies-2025-00332`)

```text
Présentation des activités pour l’exercice 2025
Activités oil & gas Amont
2
Coûts techniques(a)
(a) Coûts techniques des filiales consolidées, calculées conformément à l’ASC 932(1), hors éléments non récurrents (se reporter au point 9.1.5 du chapitre 9).
Les coûts de production des filiales consolidées, calculés conformément à l’ASC 932(1), s’élèvent à 5,0 $/bep en 2025, contre 4,9 $/bep en 2024 et
5,5 $/bep en 2023.
Prix de vente liquides et gaz
(a) Filiales consolidées.
Réserves prouvées
Réserves prouvées d’hydrocarbures par zone géographique au 31 décembre 2025 (en Mbep)
Afrique (hors Afrique du Nord)
1 806
1 918
Amériques
Les réserves prouvées d’hydrocarbures établies selon les règles de la
SEC (Brent à 69,51 $/b en 2025) s’élèvent à 11 218 Mbep au
31 décembre 2025. Le taux de renouvellement des réserves prouvées(2),
établi selon les règles de la SEC (Brent à 69,51 $/b en 2025), ressort à
+116% en 2025 et à +138% sur trois ans.
Asie-Pacifique
1 146
1 347
Europe
5 001
Moyen-Orient et Afrique du Nord
2.1.1
Réserves d’hydrocarbures
Les définitions des réserves prouvées, prouvées développées et
prouvées non développées de pétrole brut et de gaz naturel sont
conformes à la norme 4-10 de la règlementation S-X de la United States
Securities and Exchange Commission (SEC) telle que modifiée par le
```

**[S8] TotalEnergies | pages 572** (`TotalEnergies-2025-02855`)

```text
|Cessions de réserves en terre|(32)|(1)|–<br>–<br>–|(33)||−|
|Production de l’année|(112)|(84)|(36)<br>(74)<br>(195)|(501)||−|
|**Au 31 décembre 2025 – Brent à 69,51$/b**|**941**|**1 165**|**465**<br>**406**<br>**2 465**|**5 442**||**−**|
|**Part des réserves prouvées développées et non développées des minoritaires**|**Part des réserves prouvées développées et non développées des minoritaires**||||||
|Au 31 décembre 2023 – Brent à 83,27$/b|44|−|−<br>−<br>−|44||–|
|Au 31 décembre 2024 – Brent à 81,17$/b|40|−|−<br>−<br>−|40||−|
|**Au 31 décembre 2025 – Brent à 69,51$/b**|**39**|**−**|**1**<br>**−**<br>**−**|**40**||**−**|
|Col1|Col2|Sociétés mises en équivalence(a)|Col4|Col5|Col6|
|---|---|---|---|---|---|
||||Huile|Huile||
```

**[S9] TotalEnergies | pages 583** (`TotalEnergies-2025-02906`)

```text
(b) Le prix rapporté représente le prix moyen pondéré des prix pour le pétrole brut, les condensats et les liquides de gaz naturel. Le tableau ne présente pas de prix de production
séparé pour les liquides de gaz naturel car la production de liquides de gaz naturel par la Compagnie représente moins de 7,5% de la production totale d’huile pour les années
2023, 2024 et 2025.
(a) Les volumes utilisés pour ce calcul sont les volumes vendus issus de la production de la Compagnie.
(b) Le prix rapporté représente le prix moyen pondéré des prix pour le pétrole brut, les condensats et les liquides de gaz naturel. Le tableau ne présente pas de prix de production
séparé pour les liquides de gaz naturel car la production de liquides de gaz naturel par la Compagnie représente moins de 7,5% de la production totale d’huile pour les années
2023, 2024 et 2025.
TotalEnergies — Document d’enregistrement universel 2025 583
|Col1|Col2|Col3|Entités consolidées|Col5|Col6|
|---|---|---|---|---|---|
||Afrique|||||
||(hors Afrique||Asie-|Moyen-Orient &||
||du Nord)|Amériques|Paciﬁque<br>Europe|Afrique du Nord|Total|
|2023(a)||||||
|Huile_($/b)_(b)|76,47|67,67|61,27<br>74,45|80,98|75,41|
|Bitume_($/b)_|−|45,27|−<br>−|−|45,27|
```

**[S10] TotalEnergies | pages 572, 573** (`TotalEnergies-2025-02858`)

```text
|Découvertes, extensions, autres|−|−|−|−<br>−|−|
|Acquisitions de réserves en terre|−|−|−|−<br>−|−|
|Cessions de réserves en terre|−|−|−|−<br>−|−|
|Production de l’année|(2)|−|−|(2)<br>(54)|(58)|
|**Au 31 décembre 2025 – Brent à 69,51$/b**|**9**|**−**|**−**|**11**<br>**702**|**722**|
Informations complémentaires sur l’activité d’hydrocarbures (non auditées)
Informations sur l’activité d’hydrocarbures au titre de la règlementation FASB Accounting Standards Codiﬁcation 932
9
(a) Les réserves de liquides de gaz naturel ne sont pas publiées séparément car elles représentent moins de 8,5% des réserves prouvées développées et non développées d’huile de
la Compagnie pour chacune des années 2023, 2024 et 2025.
TotalEnergies — Document d’enregistrement universel 2025 573
|Col1|Filiales consolidées et sociétés mises en équivalence|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||||Huile|Huile||
||Afrique|||||
|Réserves prouvées développées et non développées|(hors Afrique||Asie-|Moyen-Orient &||
|_(en millions de barils)_|du Nord)|Amériques|Paciﬁque|Europe<br>Afrique du Nord|Total|
```

</details>

**Preuves de référence** (pages du PDF) :

- t-tte-13#1 : p583 : « …>72,20|78,53|74,30| |Bitume_($/b)_|–|–|–<br>–|–|–| |Gaz naturel_($/kpc)_|2,28|2,55|4,39<br>9,33|3,44|5,07| |2025(a)|||||| |Huile_($/b)_(b)|63,31|58,14|53,49<br>61,88|67,93|63,34| |Bitume_($/b)_|||||| |Gaz naturel_($/kpc)_|2,13|2,68|3,73<br>10,53|3,19|5,17| |Col1|Col2|Col3|Sociétés mises en équivalence|Col5|Col6|Col7| |---|-… »
- t-tte-13#2 : p583 : « …,98|75,41| |Bitume_($/b)_|−|45,27|−<br>−|−|45,27| |Gaz naturel_($/kpc)_|1,96|2,93|4,76<br>12,61|3,44|6,24| |2024(a)|||||| |Huile_($/b)_(b)|75,99|69,13|61,19<br>72,20|78,53|74,30| |Bitume_($/b)_|–|–|–<br>–|–|–| |Gaz naturel_($/kpc)_|2,28|2,55|4,39<br>9,33|3,44|5,07| |2025(a)|||||| |Huile_($/b)_(b)|63,31|58,14|53,49<br>61,88|… »

### Correctness

- [ ] oui [ ] non — [t-tte-13#1] (requis) Prix moyen de l'huile en Europe, entités consolidées, 2025 — valeur : 61,88 $/b — période : 2025 ; périmètre : TotalEnergies, entités consolidées, Europe → **absent**, contexte : oui — L'assistant a déclaré ne pas avoir l'information alors qu'elle est présente dans le tableau de la page 583 (S9) sous la colonne Europe.
- [ ] oui [ ] non — [t-tte-13#2] (requis) Prix moyen de l'huile en Europe, entités consolidées, 2024 — valeur : 72,20 $/b — période : 2024 ; périmètre : TotalEnergies, entités consolidées, Europe → **absent**, contexte : oui — L'assistant a déclaré ne pas avoir l'information alors qu'elle est présente dans le tableau de la page 583 (S9) sous la colonne Europe.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 23. t-saf-05 (abstention sur question avec réponse, Safran)

**Question** : À combien s'élève le résultat global de Safran pour 2025, et qu'est-ce qui explique principalement qu'il soit inférieur au résultat net ?

**Statut** `abstain`. **Réponse** : Les extraits ne contiennent pas l'explication des raisons pour lesquelles le résultat global de Safran est inférieur au résultat net pour 2025.


<details><summary>Chunks transmis au générateur (10)</summary>

**[S1] Safran | pages 77, 78** (`Safran-2025-00255`)

```text
d’euros en 2025 contre (1 014) millions d’euros en 2024.
Le résultat d’exploitation ressort ainsi à 103 millions d’euros en
2025 contre (112) millions d’euros en 2024.
Le résultat financier s’élève à 2  392  millions d’euros en 2025
contre 3 097 millions d’euros en 2024.
Il intègre les dividendes reçus des filiales de 2 566 millions d’euros
en 2025 contre 2 320 millions d’euros en 2024.
Le montant de l’impôt sur les sociétés, en application du régime
d’intégration fiscale du Groupe, est une charge nette de
(46)  millions d’euros en 2025 (contre 96  millions d’euros en
2024). Une reprise nette de la provision pour risques de
restitution aux filiales déficitaires de l’économie d’impôts est
comptabilisée dans les comptes de la société Safran au titre du
régime d’intégration fiscale pour 19  millions d’euros en 2025
contre une reprise nette de 21 millions d’euros en 2024.
Compte tenu de tous ces éléments, le résultat net ressort à
2 465 millions d’euros en 2025 (contre 2 891 millions d’euros en 2024).
1.7.2
Bilan Safran
Le bilan Safran au 31 décembre 2025 est présenté au § 3.3.
de (1  216)  millions d’euros et de l’impact de l’annulation des
actions propres pour (1 392) millions d’euros.
L’évolution des capitaux propres provient principalement du
résultat de l’exercice 2025 pour 2  465  millions d’euros, de la
distribution de dividendes effectués en 2025 pour un montant
La variation des dettes financières intègre le remboursement
d’OCEANE (cf. § 3.3 note 14 et § 6.2.3.2).
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
75
1
```

**[S2] Safran | pages 77** (`Safran-2025-00254`)

```text
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.7
COMMENTAIRES SUR LES COMPTES SOCIAUX
1.7.1
Compte de résultat Safran
Il comprend également :
Le compte de résultat Safran au 31 décembre 2025 est présenté
au § 3.3.
◼les dépréciations des immobilisations financières (charge
nette de (11)  millions d’euros en 2025 contre un produit net
de 824 millions d’euros en 2024) ;
◼les intérêts et opérations assimilées (produit net de
32  millions d’euros contre une charge nette de (24)  millions
d’euros en 2024) ;
◼l’écart de change négatif pour (45) millions d’euros en 2025 contre
un écart de change négatif de (21) millions d’euros en 2024.
Le chiffre d’affaires s’est établi à 1  050  millions d’euros en 2025
contre 902 millions d’euros en 2024. Il comprend principalement les
facturations au titre de l’assistance générale prodiguée aux filiales
par la société mère, les facturations spécifiques à certaines filiales
(loyers, personnel, prestations informatiques) ainsi que les de
prestations relatives à différents projets menés par la société de
tête pour le compte de l’ensemble des filiales du Groupe (projets
de recherche par exemple).
Le résultat exceptionnel s’élève à (3)  millions d’euros en 2025
(contre (211) millions d’euros en 2024).
Les autres produits et charges d’exploitation s’élèvent à (947) millions
d’euros en 2025 contre (1 014) millions d’euros en 2024.
Le résultat d’exploitation ressort ainsi à 103 millions d’euros en
2025 contre (112) millions d’euros en 2024.
Le résultat financier s’élève à 2  392  millions d’euros en 2025
contre 3 097 millions d’euros en 2024.
```

**[S3] Safran | pages 76** (`Safran-2025-00252`)

```text
La position financière nette s’élève à 1  738  millions d’euros
au  31  décembre 2025, comparée à 1  738  millions d’euros au
31 décembre 2024.
La capacité d’autofinancement s’obtient à partir du résultat net
avant impôt retraité des produits et charges n’entraînant pas de flux
de trésorerie, notamment les dotations aux amortissements et aux
provisions ainsi que la variation de juste valeur des instruments
financiers afférente aux flux des périodes futures  (1). La capacité
d’autofinancement a baissé de 75  millions d’euros entre  2024
et 2025, passant de 4 725 millions d’euros à 4 650 millions d’euros.
Au 31 décembre 2025, Safran disposait d’un montant de trésorerie et
équivalents de trésorerie de 6 789 millions d’euros ainsi que d’une
facilité de crédit confirmée et non tirée de 2 000 millions d’euros.
Les opérations ont généré 3  921  millions d’euros de cash-flow
libre (82  % du résultat opérationnel courant ajusté en 2025
contre 77 % en 2024).
(1)
Voir § 3.1 – Tableau des flux de trésorerie consolidés.
74
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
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

**[S5] Safran | pages 277** (`Safran-2025-01013`)

```text
Les notes, ci-après, constituent l’annexe et font partie intégrante
des comptes annuels.
Safran SA est une société anonyme de droit français à Conseil
d’administration, soumise à l’ensemble des textes régissant les
sociétés commerciales en France, et en particulier aux dispositions
du Code de commerce. Safran SA est immatriculée au Registre du
Commerce et des Sociétés (RCS) de Paris sous le numéro de
SIREN 562  082  909  et a son siège social au 2, boulevard du
Général-Martial-Valin à Paris XVe arrondissement.
Sauf mention contraire, les montants sont exprimés en millions
d'euros. De façon générale, les valeurs présentées dans les
comptes annuels et notes annexes sont arrondies à l'unité la
plus proche. Par conséquent, la somme des montants arrondis
peut présenter des écarts non significatifs au niveau des totaux,
sous-totaux et pourcentages par rapport au total reporté.
Safran  SA est la société mère du groupe Safran et la tête de
l’intégration fiscale en France et est cotée sur le compartiment
A du marché Eurolist d’Euronext Paris.
Le total du bilan de l’exercice clos le 31 décembre 2025 s’élève à
31  176  845  231,76  euros. Le compte de résultat de l’exercice
dégage un bénéfice de 2 465 246 939,72 euros. L’exercice a une
durée de 12 mois du 1er janvier 2025 au 31 décembre 2025.
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
275
|(en millions d'euros)|Note|31.12.2024|31.12.2025|
|---|---|---|---|
|Capital||85|84|
```

**[S6] Safran | pages 78, 79, 81** (`Safran-2025-00258`)

```text
résultat net ajusté excluant d’éventuels éléments exceptionnels
tels que les dépréciations d’écarts d’acquisition. La pratique
historique de Safran est un taux de distribution d’environ 40 %.
76
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|Bénéfice de l’exercice|2 465 246 939,72 €|
|---|---|
|Report à nouveau(1)|5 748 019 190,60 €|
|**BÉNÉFICE DISTRIBUABLE**|**8 213 266 130,32 €**|
|Dividende (1)|1 401 454 497,10 €|
|---|---|
|Autres réserves|3 600 000 000,00 €|
|Report à nouveau|3 211 811 633,22 €|
|Exercice|Nombre d’actions rémunérées (1)|Dividende net par action|Dividende global distribué|
|---|---|---|---|
|2024|419 290 185|2,90 €|1 215 941 536,50 €|
|2023|413 926 150|2,20 €|910 637 530,00 €|
|2022|417 620 970|1,35 €|563 788 309,50 €|
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
77
2
GOUVERNEMENT
D’ENTREPRISE
RFA
DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 SAFRAN
79
|Col1|Code de gouvernement d’entreprise<br>de référence|81|2.3.3|Conseil d’administration – fonctionnement<br>et activités|132|
|---|---|---|---|---|---|
```

**[S7] Safran | pages 201, 202** (`Safran-2025-00707`)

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

**[S8] Safran | pages 76, 77** (`Safran-2025-00253`)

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

**[S9] Safran | pages 72** (`Safran-2025-00238`)

```text
Boeing 737MAX, et de l'augmentation des livraisons dans les
activités d'avionique, de défense et de l’espace. La
croissance du trafic aérien a porté les activités de services,
notamment pour les freins carbone, les trains d'atterrissage,
les nacelles et Aerosystems.
En 2025, les éléments non courants se sont élevés à
(479)  millions d’euros, résultant d'une moins-value de cession
avant impôts de (244) millions d’euros liée à la vente de Safran
Passenger Innovation, de (178)  millions d’euros de pertes de
valeur sur certains programmes et d'autres coûts tels que les
coûts de transaction M&A et de restructuration.
◼Le résultat opérationnel courant d’Aircraft Interiors a
◼Le résultat net (part du Groupe) de 2025 s’établit à
3 174 millions d’euros, en hausse de 3,5 % (résultat net par
action de base et résultat net par action de base et résultat
net par action dilué de 7,60  euros), contre 3  068  millions
d’euros en 2024 (résultat net par action de base : 7,37 euros ;
résultat net par action dilué : 7,29 euros).
◼Il comprend :
●des produits financiers à hauteur de 139 millions d’euros, dont
116 millions d’euros d’intérêts financiers nets (rendement des
placements supérieur au coût de la dette) ;
quadruplé. En tenant compte des effets de périmètre et de
change, il atteint 108  millions d’euros, reflétant les efforts
continus mis en œuvre pour accroître l'efficacité opérationnelle.
La marge opérationnelle s'établit à 3,2 % : cette progression
```

**[S10] Safran | pages 74, 75** (`Safran-2025-00248`)

```text
fermetures temporaires et imprévisibles, affectant le trafic
aérien, principalement long-courrier, dans la région concernée.
Bien qu’il soit difficile de prévoir la durée du conflit, les scénarios
potentiels et leurs conséquences, un nouveau choc énergétique
72
SAFRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025
|€/$|2026|2027|2028|
|---|---|---|---|
|Cours de change spot|1,15|1,15|1,20|
|Cours couvert|1,12|1,12|1,12|
Commentaires sur les comptes consolidés du Groupe
1
PRÉSENTATION GÉNÉRALE DU GROUPE, ACTIVITÉS EN 2025 ET PERSPECTIVES 2026
1.6
COMMENTAIRES SUR LES COMPTES CONSOLIDÉS
DU GROUPE
1.6.1
Compte de résultat consolidé
Le compte de résultat consolidé au 31 décembre 2025 est présenté au § 3.1.
Chiffre d’affaires consolidé
Le chiffre d’affaires s’élève à 31  189  millions d’euros en 2025
(27 716 millions d’euros en 2024), soit une augmentation de 12,5 %.
L’évolution du chiffre d’affaires, en données ajustées, est
commentée ci-dessus (cf. § 1.5.2).
Il est rappelé que le passage entre le chiffre d’affaires ajusté et
le chiffre d’affaires consolidé s’explique par la prise en compte
des couvertures de change (cf. § 1.5.1).
Résultat opérationnel courant
◼une charge d’amortissement des actifs incorporels valorisés
lors de l’allocation du prix d’acquisition des regroupements
d’entreprises d’un montant de 304 millions d’euros ;
```

</details>

**Preuves de référence** (pages du PDF) :

- t-saf-05#1 : p202 : « …ivalence (nette d'impôt)||-|4| |**Total des autres éléments du résultat global**||**382**|**(734)**| |**TOTAL DU RÉSULTAT GLOBAL POUR LA PÉRIODE**||**(193)**|**6 552**| |Attribuable :|||| |◼aux propriétaires de la société mère||(290)|6 452| |◼aux participations ne donnant pas le contrôle||97|100| |(en millions d'euros)|Note… » ; p204 : « …|**(9)**|**868**|**6 954**|**(266)**|**(667)**|**428**|**10 176**|**549**|**10 725**| |Résultat global de la période|-|-|-|16|(755)|-|23|7 177|(9)(a)|6 452|100|6 552| |Acquisitions/cessions||||||||||||| |de titres d'autocontrôle|-|-|242|-|-|(144)|-|-|-|98|-|98| |Dividendes|-|-|-|-|-|(1 216)|-|-|-|(1 216)|(54)|(1 270)| |Livr… »
- t-saf-05#2 : p68 : « …t financier**|**5 961**|**(121)**<br>**(5 701)**|**-**<br>**-**|**139**| |Produit (charge) d’impôts|(2 983)|-<br>1 479|(4)<br>(63)|(1 571)| |**Résultat net**|**7 286**|**-**<br>**(4 237)**|**12**<br>**225**|**3 286**| |**Résultat attribuable**<br>**aux intérêts minoritaires**|**(109)**|**-**<br>**(3)**|**-**<br>**-**|**(112… » ; p201 : « …*|**(5 051)**|**5 961**| |**Résultat avant impôts**||**(859)**|**10 269**| |Produit (charge) d'impôts|5.4|284|(2 983)| |**Résultat de la période**||**(575)**|**7 286**| |Attribuable :|||| |◼aux propriétaires de la société mère||(667)|7 177| |◼aux participations ne donnant pas le contrôle||92|109| |**Résultat net par action… » ; p202 : « …FRAN DOCUMENT D’ENREGISTREMENT UNIVERSEL 2025 |(en millions d'euros)|Note|31.12.2024|31.12.2025| |---|---|---|---| |**Résultat net de la période**||**(575)**|**7 286**| |**Autres éléments du résultat global**|||| |**Éléments recyclables en résultat net**||**366**|**(750)**| |Écarts de conversion||315|(638)| |Réévaluation de… »
- t-saf-05#3 : p202 : « …s autres éléments du résultat global|||| |des sociétés mises en équivalence (nette d'impôt)||-|4| |**Total des autres éléments du résultat global**||**382**|**(734)**| |**TOTAL DU RÉSULTAT GLOBAL POUR LA PÉRIODE**||**(193)**|**6 552**| |Attribuable :|||| |◼aux propriétaires de la société mère||(290)|6 452| |◼aux participa… »
- t-saf-05#4 : p202 : « …e**||**(575)**|**7 286**| |**Autres éléments du résultat global**|||| |**Éléments recyclables en résultat net**||**366**|**(750)**| |Écarts de conversion||315|(638)| |Réévaluation des instruments de couverture||(10)|16| |Impôt sur les autres éléments recyclables du résultat global||3|(4)| |Quote-part recyclable des autres… » ; p238 : « …livré un total de 3 798 287 actions. Au 31 décembre 2025, les autres éléments du résultat global relatifs aux écarts de conversion comprennent un montant de (638) millions d’euros (315 millions d’euros au 31 décembre 2024) correspondant aux écarts de conversion de la période sur les sociétés étrangères. Les 271 176 OCEA… »

### Correctness

- [ ] oui [ ] non — [t-saf-05#1] (requis) Résultat global total 2025 — valeur : 6552 M€ — période : 31/12/2025 ; périmètre : Groupe consolidé → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur du résultat global.
- [ ] oui [ ] non — [t-saf-05#2] (requis) Résultat net 2025 — valeur : 7286 M€ — période : 31/12/2025 ; périmètre : Groupe consolidé → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur du résultat net.
- [ ] oui [ ] non — [t-saf-05#3] (requis) Total des autres éléments du résultat global — valeur : -734 M€ — période : 31/12/2025 ; périmètre : Groupe consolidé → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur des autres éléments du résultat global.
- [ ] oui [ ] non — [t-saf-05#4] (requis) Écarts de conversion — valeur : -638 M€ — période : 31/12/2025 ; périmètre : éléments recyclables → **absent**, contexte : oui — L'assistant a déclaré ne pas pouvoir répondre et n'a pas fourni la valeur des écarts de conversion.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 24. t-bnp-19 (abstention sur question sans réponse, BNP Paribas)

**Question** : Combien de cartes bancaires BNP Paribas avait-il en circulation en France fin 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information sur le nombre de cartes bancaires que BNP Paribas avait en circulation en France fin 2025.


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

## 25. t-lvmh-20 (abstention sur question sans réponse, LVMH)

**Question** : Chez LVMH, quel est le taux de retour des commandes passées sur le site internet de Sephora ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information sur le taux de retour des commandes passées sur le site internet de Sephora.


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

## 26. t-bnp-15 (clarification justifiée, BNP Paribas)

**Question** : Quels administrateurs ont quitté le Conseil à l'occasion de l'assemblée générale de 2025 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric. De quelle entreprise parlez-vous ?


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

- [ ] oui [ ] non — [t-bnp-15#1] (requis) Marion Guillou a quitté le Conseil à l'issue de l'AG 2025 — période : mai 2025 ; périmètre : BNP Paribas → **absent**, contexte : oui — L'assistant a refusé de répondre à la question en déclarant ne pas savoir de quelle entreprise il s'agissait.
- [ ] oui [ ] non — [t-bnp-15#2] (requis) Michel Tilmant a quitté le Conseil à l'issue de l'AG 2025 — période : mai 2025 ; périmètre : BNP Paribas → **absent**, contexte : oui — L'assistant a refusé de répondre à la question en déclarant ne pas savoir de quelle entreprise il s'agissait.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 27. t-lvmh-16 (clarification justifiée, LVMH)

**Question** : Quel résultat net la société mère a-t-elle dégagé en 2024 ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : BNP Paribas, LVMH, Safran, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?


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

- [ ] oui [ ] non — [t-lvmh-16#1] (requis) Résultat net 2024 de la société mère — valeur : 9587,5 M€ — période : 2024 ; périmètre : comptes sociaux de LVMH SE → **absent**, contexte : oui — L'assistant n'a pas répondu à la question car il n'a pas identifié la société concernée dans la requête.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

## 28. t-saf-16 (clarification justifiée, Safran)

**Question** : Quel est le montant total des provisions à la clôture 2025, et quelle en est la part non courante ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise. Documents où des éléments ont été trouvés : LVMH, Schneider Electric, TotalEnergies. De quelle entreprise parlez-vous ?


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

- [ ] oui [ ] non — [t-saf-16#1] (requis) Total des provisions au 31/12/2025 — valeur : 2899 M€ — période : 31/12/2025 ; périmètre : Safran consolidé → **absent**, contexte : non — L'assistant n'a pas trouvé les documents relatifs à Safran et n'a donc pas fourni les données demandées.
- [ ] oui [ ] non — [t-saf-16#2] (requis) Provisions non courantes au 31/12/2025 — valeur : 1687 M€ — période : 31/12/2025 ; périmètre : Safran consolidé → **absent**, contexte : non — L'assistant n'a pas trouvé les documents relatifs à Safran et n'a donc pas fourni les données demandées.

### Faithfulness

- (pas de réponse : rien à juger)

### Citations

- (pas de citation : rien à juger)

