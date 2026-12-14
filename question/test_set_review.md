# Jeu de test indépendant : document de relecture

Généré par `question/test_set_build/build.py`. **Aucune annotation n'est validée par un humain** (`validated: false` partout).

## Comment valider

- Les pages sont les numéros **physiques** du PDF (ceux du lecteur), pas les folios imprimés.
- **R** : fait requis ; **o** : fait optionnel. Sous chaque fait, le passage de la page de preuve.
- « aussi p. » : autres pages donnant la même information (chacune suffit) ; leur extrait n'est pas recopié.
- Les extraits viennent de l'extraction du texte : pour un tableau, ouvrir la page pour voir les colonnes.
- Corriger dans `question/test_set_build/q_<société>.py` puis relancer `build.py`, qui régénère tout. Passer `validated` à `true` dans `question/test_annotations.jsonl` **en dernier** : `build.py` refuse ensuite d'écraser le fichier.

## À regarder en priorité

- **t-bnp-12** : La p. 76 présente la nouvelle enveloppe comme une proposition à l'AG ; le vote n'y est pas rapporté, la question dit donc « proposée ».
- **t-bnp-17** : La p. 795 donne des positions relatives (62 % des 13 entités au niveau ou au-dessus de leur marché) mais aucun score : l'abstention est attendue, une réponse partielle prudente serait discutable.
- **t-lvmh-15** : Ambiguïté moins nette que les autres : « postes de responsabilité » est la formule de LVMH ; les autres sociétés ont des objectifs comparables sous d'autres intitulés.
- **t-saf-01** : La page de départ tirée (534) est un glossaire : à confirmer qu'elle a assez de matière.
- **t-sch-09** : Le PDF se contredit sur le numéro de la résolution qui porte le plafond de 2 % : la 19e aux p. 618-619 (retenue), la 20e dans le rapport des commissaires aux comptes (p. 625).
- **t-tte-15** : Ambiguïté plus faible : surtout entre industriels (TotalEnergies, Safran, LVMH).
- **t-tte-16** : Page de réserve 314 substituée à la page 544 (à approuver).
- **t-tte-17** : La p. 113 et la p. 126 donnent des volumes contractuels (800 kt puis jusqu'à 1,5 Mt), pas les livraisons 2025 : l'abstention est attendue.

## BNP Paribas (`data/pdfs/bnpparibas_2025.pdf`)

### t-bnp-01 · factuelle · facile

**Question** : Quel montant BNP Paribas a-t-il cotisé en 2025 pour la retraite supplémentaire de son Directeur Général délégué Yann Gérardin ?

**Comportement attendu** : répondre

**Réponse attendue** : 5 040 €, au titre du dispositif de retraite supplémentaire à cotisations définies (PERO), applicable à l'ensemble des salariés de BNP Paribas SA.

**Page de départ tirée** : 115 · **pages de preuve** : 115

**Faits clés**

1. [R] Cotisations versées en 2025 au titre de la retraite supplémentaire de Yann Gérardin : **5 040 €** — 2025 ; Yann Gérardin (p. 115)
   > p. 115 : Régime de retraite supplémentaire à cotisations définies 5 040 Ce montant correspond aux cotisations versées en 2025 au titre du dispositif de retraite supplémentaire à cotisations définies (Plan d'Épargne Retraite Oligatoire [PERO]) applicable à l'ensemble des salariés de BNP Paribas SA.
2. [o] Il s'agit d'un dispositif à cotisations définies (PERO) ouvert à l'ensemble des salariés de BNP Paribas SA — 2025 ; BNP Paribas SA (p. 115)
   > p. 115 : Régime de retraite supplémentaire à cotisations définies 5 040 Ce montant correspond aux cotisations versées en 2025 au titre du dispositif de retraite supplémentaire à cotisations définies (Plan d'Épargne Retraite Oligatoire [PERO]) applicable à l'ensemble des salariés de BNP Paribas SA.

**Note** : La page 115 précise qu'il n'existe aucun régime à prestations définies pour Yann Gérardin.

Validation : ☐ conforme ☐ à corriger

### t-bnp-02 · factuelle · facile

**Question** : À partir de quel montant le Directeur Général de BNP Paribas doit-il obtenir le feu vert du Conseil d'administration pour investir ou désinvestir ?

**Comportement attendu** : répondre

**Réponse attendue** : Au-delà de 250 millions d'euros (hors opérations de portefeuille), la décision doit recevoir l'accord préalable du Conseil d'administration ; le même seuil vaut pour les prises ou cessions de participations.

**Page de départ tirée** : 59 · **pages de preuve** : 59, 78

**Faits clés**

1. [R] Seuil au-delà duquel l'accord préalable du Conseil d'administration est requis : **250 M€** — 2025 ; décisions d'investissement ou de désinvestissement, hors opérations de portefeuille (p. 59 ; aussi p. 78)
   > p. 59 : Dans l'ordre interne, le Règlement intérieur du Conseil d'administration dispose que le Directeur Général lui présente pour accord préalable toutes les décisions d'investissement ou de désinvestissement (hors opérations de portefeuille) d'un montant supérieur à 250 millions d'euros, ainsi que tout projet de prise ou de cession de participations (hors opérations de portefeuille) supérieur à ce seuil (article 1.1).
2. [o] Le même seuil s'applique aux prises et cessions de participations — 2025 ; hors opérations de portefeuille (p. 59 ; aussi p. 78)
   > p. 59 : …intérieur du Conseil d'administration dispose que le Directeur Général lui présente pour accord préalable toutes les décisions d'investissement ou de désinvestissement (hors opérations de portefeuille) d'un montant supérieur à 250 millions d'euros, ainsi que tout projet de prise ou de cession de participations (hors opérations de portefeuille) supérieur à ce seuil (article 1.1).

Validation : ☐ conforme ☐ à corriger

### t-bnp-03 · factuelle · facile

**Question** : En quoi consiste le parcours de formation Conduct Journey de BNP Paribas : combien de modules compte-t-il et sur quelle durée ?

**Comportement attendu** : répondre

**Réponse attendue** : Il comprend 13 modules répartis sur deux ans (rythme biennal) ; les nouveaux collaborateurs suivent les 13 modules.

**Page de départ tirée** : 806 · **pages de preuve** : 772, 806, 807

**Faits clés**

1. [R] Nombre de modules du parcours Conduct Journey : **13 modules** — 2025 ; Groupe (p. 806 ; aussi p. 807)
   > p. 806 : Il comprend 13 modules répartis sur cette période afin d'assurer une progression pédagogique continue.
2. [R] Le parcours s'étale sur deux ans (rythme biennal) — Groupe (p. 806 ; aussi p. 772, 807)
   > p. 806 : Ce parcours s'étale sur deux ans, avec un rythme biennal.
3. [o] Les nouveaux collaborateurs suivent systématiquement l'ensemble des modules — Groupe (p. 806)
   > p. 806 : Les nouveaux collaborateurs, à leur entrée dans le Groupe, suivent systématiquement les 13 modules du Conduct Journey. (1) https://secure.ethicspoint.eu/domain/media/en/gui/110837/index.html. (1) Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS 804

Validation : ☐ conforme ☐ à corriger

### t-bnp-04 · lecture de tableau · moyen

**Question** : Chez BNP Paribas, quel membre du Conseil d'administration a touché la rémunération d'administrateur la plus élevée au titre de 2025, et de combien a-t-elle progressé sur un an ?

**Comportement attendu** : répondre

**Réponse attendue** : Christian Noyer : 178 070 € au titre de 2025 contre 147 356 € au titre de 2024, soit 30 714 € de plus.

**Page de départ tirée** : 104 · **pages de preuve** : 104

**Faits clés**

1. [R] L'administrateur le mieux rémunéré au titre de 2025 est Christian Noyer — 2025 ; administrateurs de BNP Paribas (p. 104)
   > p. 104 : …656 COHEN Monique 187 485 164 450 EPAILLARD Hugues 147 247 137 307 GUILLOU Marion 130 065 35 344 LEMIERRE Jean 76 777 77 391 LEPOULTIER Vanessa 95 872 111 782 LOGGHE Lieve 130 391 144 176 LOMBARD Marie-Christine 97 206 103 238 De MAZIÈRES Bertrand N.A. 82 137 NOYER Christian 147 356 178 070 PETER Nicolas N.A. 77 444 POUPARD Guillaume N.A. 79 369 SCHWARZER Daniela 179 220 157 197 STRAATHOF Annemarie 84 223 132 693 TILMANT Michel 139 961 46 105 VERRIER Sandrine 11 356 N.A.
2. [R] Montant versé à Christian Noyer au titre de 2025 : **178 070 €** — 2025 ; Christian Noyer (p. 104)
   > p. 104 : …e 187 485 164 450 EPAILLARD Hugues 147 247 137 307 GUILLOU Marion 130 065 35 344 LEMIERRE Jean 76 777 77 391 LEPOULTIER Vanessa 95 872 111 782 LOGGHE Lieve 130 391 144 176 LOMBARD Marie-Christine 97 206 103 238 De MAZIÈRES Bertrand N.A. 82 137 NOYER Christian 147 356 178 070 PETER Nicolas N.A. 77 444 POUPARD Guillaume N.A. 79 369 SCHWARZER Daniela 179 220 157 197 STRAATHOF Annemarie 84 223 132 693 TILMANT Michel 139 961 46 105 VERRIER Sandrine 11 356 N.A.
3. [R] Progression du montant de Christian Noyer entre 2024 et 2025 : calcul `a - b` = **30 714 €** (tolérance ±0.5) ; a = 178 070 € (montant au titre de 2025, 2025) ; b = 147 356 € (montant au titre de 2024, 2024) — 2025 vs 2024 ; Christian Noyer (p. 104)
   > p. 104 : …e 187 485 164 450 EPAILLARD Hugues 147 247 137 307 GUILLOU Marion 130 065 35 344 LEMIERRE Jean 76 777 77 391 LEPOULTIER Vanessa 95 872 111 782 LOGGHE Lieve 130 391 144 176 LOMBARD Marie-Christine 97 206 103 238 De MAZIÈRES Bertrand N.A. 82 137 NOYER Christian 147 356 178 070 PETER Nicolas N.A. 77 444 POUPARD Guillaume N.A. 79 369 SCHWARZER Daniela 179 220 157 197 STRAATHOF Annemarie 84 223 132 693 TILMANT Michel 139 961 46 105 VERRIER Sandrine 11 356 N.A.

**Note** : Total du tableau : 1 945 342 € en 2025 contre 1 850 000 € en 2024.

Validation : ☐ conforme ☐ à corriger

### t-bnp-05 · lecture de tableau · moyen

**Question** : Dans l'assurance, quel serait l'effet net sur le résultat de BNP Paribas d'une hausse de 10 % des marchés actions à fin 2025, et comment cette sensibilité se compare-t-elle à celle de fin 2024 ?

**Comportement attendu** : répondre

**Réponse attendue** : Effet net avant impôt de +120 M€ au 31 décembre 2025, contre +64 M€ au 31 décembre 2024.

**Page de départ tirée** : 291 · **pages de preuve** : 291

**Faits clés**

1. [R] Effet net sur le résultat d'une hausse de 10 % des actions au 31/12/2025 : **120 M€** — 31/12/2025 ; activités d'assurance, avant impôt, hors contrats en unités de compte (p. 291)
   > p. 291 : En millions d'euros, au 31 décembre 2025 Effet potentiel sur le résultat Effet potentiel sur les capitaux propres relatif aux placements relatif aux contrats d'assurance Effet net relatif aux placements relatif aux contrats d'assurance Effet net Variation de +10% du marché des actions 1 474 (1 354) 120 266 266 Variation de -10% du marché des actions (1 474) 1 354 (120) (266) (266) Variation de +10% du marché de l'immobilier 1 253 (1 220) 33 Variation de -10% du marché de l'immobilier (1 253) 1 220 (33) (1) Hors actifs financiers en représentation des contra…
2. [R] Effet net sur le résultat d'une hausse de 10 % des actions au 31/12/2024 : **64 M€** — 31/12/2024 ; activités d'assurance, avant impôt, hors contrats en unités de compte (p. 291)
   > p. 291 : …décembre 2024 Effet potentiel sur le résultat Effet potentiel sur les capitaux propres relatif aux placements relatif aux contrats d'assurance Effet net relatif aux placements relatif aux contrats d'assurance Effet net Variation de +10 % du marché des actions 1 310 (1 246) 64 175 (3) 172 Variation de -10 % du marché des actions (1 310) 1 246 (64) (175) 3 (172) Variation de +10 % du marché de l'immobilier 1 183 (1 153) 30 Variation de -10 % du marché de l'immobilier (1 183) 1 153 (30) (1) Hors actifs financiers en représentation de…

**Note** : Tableau 31/12/2025 : effet placements +1 474, contrats d'assurance (1 354).

Validation : ☐ conforme ☐ à corriger

### t-bnp-06 · lecture de tableau · difficile

**Question** : Pour le groupe BGL BNP Paribas, de combien les actifs pondérés liés au risque opérationnel ont-ils augmenté entre fin 2024 et fin 2025, et où s'établit le total des actifs pondérés à fin 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Les actifs pondérés au titre du risque opérationnel passent de 1 568 M€ à 4 553 M€, soit +2 985 M€ ; le total des actifs pondérés atteint 31 949 M€ fin 2025 (27 766 M€ fin 2024).

**Page de départ tirée** : 640 · **pages de preuve** : 640

**Faits clés**

1. [R] Actifs pondérés au titre du risque opérationnel au 31/12/2025 : **4 553 M€** — 31/12/2025 ; groupe BGL BNP Paribas (p. 640)
   > p. 640 : …arché 56 8 4 21 dont approche standard alternative (A-SA) EU 21a dont approche standard simplifiée (S-SA) dont approche standard 56 8 4 22 dont approche alternative fondée sur les modèles internes (A-IMA) Dont approche fondée sur les modèles internes (IMA) 23 Risque opérationnel 4 553 1 568 364 dont approche de base 301 dont approche standard 229 364 dont approche par mesure avancée (AMA) 1 038 25 Montants inférieurs aux seuils de déduction (pondérés à 250 %) 352 355 28 26 Plancher de fonds propres appliqué (%) (« output floor ») 50 27 Aju…
2. [o] Actifs pondérés au titre du risque opérationnel au 31/12/2024 : **1 568 M€** — 31/12/2024 ; groupe BGL BNP Paribas (p. 640)
   > p. 640 : …approche standard alternative (A-SA) EU 21a dont approche standard simplifiée (S-SA) dont approche standard 56 8 4 22 dont approche alternative fondée sur les modèles internes (A-IMA) Dont approche fondée sur les modèles internes (IMA) 23 Risque opérationnel 4 553 1 568 364 dont approche de base 301 dont approche standard 229 364 dont approche par mesure avancée (AMA) 1 038 25 Montants inférieurs aux seuils de déduction (pondérés à 250 %) 352 355 28 26 Plancher de fonds propres appliqué (%) (« output floor ») 50 27 Ajustemen…
3. [R] Hausse des actifs pondérés au titre du risque opérationnel : calcul `a - b` = **2 985 M€** (tolérance ±0.5) ; a = 4 553 M€ (RWA risque opérationnel 2025, 31/12/2025) ; b = 1 568 M€ (RWA risque opérationnel 2024, 31/12/2024) — 2025 vs 2024 ; groupe BGL BNP Paribas (p. 640)
   > p. 640 : …approche standard alternative (A-SA) EU 21a dont approche standard simplifiée (S-SA) dont approche standard 56 8 4 22 dont approche alternative fondée sur les modèles internes (A-IMA) Dont approche fondée sur les modèles internes (IMA) 23 Risque opérationnel 4 553 1 568 364 dont approche de base 301 dont approche standard 229 364 dont approche par mesure avancée (AMA) 1 038 25 Montants inférieurs aux seuils de déduction (pondérés à 250 %) 352 355 28 26 Plancher de fonds propres appliqué (%) (« output floor ») 50 27 Ajustemen…
4. [R] Total des actifs pondérés au 31/12/2025 : **31 949 M€** — 31/12/2025 ; groupe BGL BNP Paribas (p. 640)
   > p. 640 : …éduction (pondérés à 250 %) 352 355 28 26 Plancher de fonds propres appliqué (%) (« output floor ») 50 27 Ajustement pour l'output floor (avant application du plafond transitoire) 28 Ajustement pour l'output floor (après application du plafond transitoire) 29 TOTAL 31 949 27 766 2 556 Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS 638

Validation : ☐ conforme ☐ à corriger

### t-bnp-07 · compréhension contextuelle · moyen

**Question** : Comment BNP Paribas vérifie-t-il que les conventions dites « libres » conclues avec ses dirigeants, ses administrateurs ou leurs proches respectent bien des conditions normales ?

**Comportement attendu** : répondre

**Réponse attendue** : Pour les personnes physiques et sociétés patrimoniales liées, la Banque revoit chaque année la liste des conventions et la Compliance s'assure qu'elles portent sur des opérations courantes à des conditions normales. Pour les personnes morales liées : déclaration par les mandataires sociaux, vérification des relations d'affaires et contrôle approfondi selon une approche par les risques. Un rapport par volet est soumis chaque année au CGEN, qui en avise le Conseil d'administration.

**Page de départ tirée** : 95 · **pages de preuve** : 95

**Faits clés**

1. [R] Revue annuelle de la liste des conventions avec les personnes physiques et sociétés patrimoniales liées, la Compliance vérifiant leur caractère courant et normal — conventions libres (p. 95)
   > p. 95 : La Banque revoit annuellement la liste des conventions conclues entre BNP Paribas ou les sociétés du Groupe BNP Paribas et les personnes physiques ou sociétés patrimoniales mentionnées ci-dessus.
2. [R] Pour les personnes morales : déclaration des personnes morales liées, vérification des relations d'affaires et contrôle approfondi par les risques — conventions libres (p. 95)
   > p. 95 : un contrôle approfondi des conventions identifiées selon une approche par les risques.
3. [R] Un rapport par volet est soumis chaque année au CGEN, qui en avise le Conseil d'administration — conventions libres (p. 95)
   > p. 95 : La procédure comporte deux volets sur les conventions dites « libres » : Un rapport est établi pour chacun de ces volets et soumis chaque année au CGEN qui en avise le Conseil d'administration. les conventions entre BNP Paribas et les personnes physiques ou sociétés patrimoniales mentionnées ci-dessus :

**Note** : La page distingue deux volets ; la réponse attendue couvre les deux.

Validation : ☐ conforme ☐ à corriger

### t-bnp-08 · compréhension contextuelle · moyen

**Question** : Que fait BNP Paribas des bénéfices dégagés par ses filiales, et dans quel but ?

**Comportement attendu** : répondre

**Réponse attendue** : La politique générale est de distribuer l'intégralité du bénéfice distribuable de chaque entité (réserves distribuables comprises), pour que le capital reste centralisé au niveau de BNP Paribas SA et pour réduire le risque de change ; les exceptions sont étudiées au cas par cas.

**Page de départ tirée** : 412 · **pages de preuve** : 412

**Faits clés**

1. [R] L'intégralité du bénéfice distribuable de chaque entité, réserves accumulées comprises, est distribuée — filiales (p. 412)
   > p. 412 : La politique générale du Groupe prévoit que l'intégralité du bénéfice distribuable, y compris le résultat distribuable accumulé et mis en réserve de chaque entité, soit distribuée.
2. [R] Objectif : garder le capital centralisé au niveau de BNP Paribas SA — Groupe (p. 412)
   > p. 412 : Cette politique garantit que le capital reste centralisé au niveau de BNP Paribas SA et contribue également à réduire le risque de change.
3. [R] Objectif : contribuer à réduire le risque de change — Groupe (p. 412)
   > p. 412 : Cette politique garantit que le capital reste centralisé au niveau de BNP Paribas SA et contribue également à réduire le risque de change.
4. [o] Les exceptions sont étudiées au cas par cas — filiales (p. 412)
   > p. 412 : Cette politique garantit que le capital reste centralisé au niveau de BNP Paribas SA et contribue également à réduire le risque de change. Les exceptions sont étudiées au cas par cas.

Validation : ☐ conforme ☐ à corriger

### t-bnp-09 · compréhension contextuelle · difficile

**Question** : Dans quel cas l'épargne logement (CEL et PEL) oblige-t-elle BNP Paribas à passer une provision, et comment celle-ci est-elle calculée entre les différentes générations de contrats ?

**Comportement attendu** : répondre

**Réponse attendue** : Une provision est constituée lorsque la somme algébrique des engagements futurs sur la phase d'épargne et sur la phase de crédit d'une même génération traduit une situation potentiellement défavorable pour le Groupe, sans compensation entre générations ; elle est comptabilisée en « Provisions pour risques et charges ».

**Page de départ tirée** : 215 · **pages de preuve** : 215

**Faits clés**

1. [R] Provision constituée quand la somme des engagements épargne et crédit d'une même génération est potentiellement défavorable au Groupe — CEL et PEL (p. 215)
   > p. 215 : Lorsque la somme algébrique de la mesure des engagements futurs sur la phase d'épargne et sur la phase de crédit d'une même génération de contrats traduit une situation potentiellement défavorable pour le Groupe, une provision est constituée, sans compensation entre les générations, et enregistrée sous la rubrique « Provisions pour risques et charges » du bilan.
2. [R] Aucune compensation n'est faite entre les générations — CEL et PEL (p. 215)
   > p. 215 : Lorsque la somme algébrique de la mesure des engagements futurs sur la phase d'épargne et sur la phase de crédit d'une même génération de contrats traduit une situation potentiellement défavorable pour le Groupe, une provision est constituée, sans compensation entre les générations, et enregistrée sous la rubrique « Provisions pour risques et charges » du bilan.
3. [o] La provision est enregistrée en « Provisions pour risques et charges », ses variations en produits et charges d'intérêt — CEL et PEL (p. 215)
   > p. 215 : …futurs sur la phase d'épargne et sur la phase de crédit d'une même génération de contrats traduit une situation potentiellement défavorable pour le Groupe, une provision est constituée, sans compensation entre les générations, et enregistrée sous la rubrique « Provisions pour risques et charges » du bilan.

Validation : ☐ conforme ☐ à corriger

### t-bnp-10 · multi-hop · difficile

**Question** : Fin 2025, BNP Paribas a engagé le rachat d'un acteur de la location longue durée de véhicules : lequel, quelle taille aurait le nouvel ensemble et quand l'opération doit-elle être bouclée ?

**Comportement attendu** : répondre

**Réponse attendue** : Athlon, filiale de Mercedes-Benz Group, dont l'acquisition par Arval créerait un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules ; la finalisation est attendue courant 2026, sous réserve des autorisations.

**Page de départ tirée** : 368 · **pages de preuve** : 10, 19, 368

**Faits clés**

1. [R] La cible est Athlon (Mercedes-Benz Group), acquise via Arval — décembre 2025 ; Arval (p. 368, 19)
   > p. 368 : …Groupe BNP Paribas ont été l'acquisition du capital de Kantox en 2023, les acquisitions de BCC Vita SpA et de Neuflize Vie en 2024, l'acquisition de 100 % d'AXA Investment Managers finalisée le 1 juillet 2025 ainsi que l'entrée en négociations exclusives pour l'acquisition d'Athlon par Arval dans le secteur de la location longue durée de véhicules .
   > p. 19 : En décembre 2025, Arval est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition du fournisseur de flotte et de solutions de mobilité Athlon, une opération stratégique qui permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules, renforçant la position d'Arval sur des marchés clés et pl…
2. [R] Taille du nouvel ensemble, en millions de véhicules : **2,3 millions de véhicules** — décembre 2025 ; Arval + Athlon (p. 19)
   > p. 19 : …2025, Arval est entré en négociations exclusives avec Mercedes-Benz Group pour l'acquisition du fournisseur de flotte et de solutions de mobilité Athlon, une opération stratégique qui permettrait de créer un co-leader européen de la location longue durée avec près de 2,3 millions de véhicules, renforçant la position d'Arval sur des marchés clés et plaçant la mobilité durable au cœur des priorités.
3. [R] Année attendue de finalisation de l'acquisition : **2026 année** — 2026 ; acquisition de 100 % d'Athlon (p. 10)
   > p. 10 : La finalisation de l'acquisition à 100% d'Athlon est attendue courant 2026, dès lors que les autorisations des autorités compétentes auront été recueillies. (1) (2) (3) Document d'enregistrement universel et rapport financier annuel 2025 - BNP PARIBAS 8

**Note** : La taille n'est donnée que p. 19 et le calendrier que p. 10. La page 368 est la page de départ tirée.

Validation : ☐ conforme ☐ à corriger

### t-bnp-11 · multi-hop · moyen

**Question** : Le métier qui porte l'essentiel du risque de marché de BNP Paribas a-t-il vu son produit net bancaire progresser en 2025, et quel poids a-t-il dans les revenus du Groupe ?

**Comportement attendu** : répondre

**Réponse attendue** : Il s'agit de Global Markets (pôle CIB) : son produit net bancaire atteint 9 568 M€ en 2025 contre 8 770 M€ en 2024 (+9,1 %), soit 19 % des revenus du Groupe.

**Page de départ tirée** : 359 · **pages de preuve** : 154, 157, 245, 359, 361

**Faits clés**

1. [R] Le métier où s'exprime principalement le risque de marché est Global Markets (pôle CIB) — 2025 ; Groupe (p. 359 ; aussi p. 361)
   > p. 359 : Le risque de marché du Groupe BNP Paribas s'exprime principalement dans le cadre des activités de négociation réalisées par les métiers du pôle Corporate & Institutional Banking (CIB), et notamment au sein de Global Markets, qui représentait 19 % des revenus du Groupe BNP Paribas en 2025 et 18 % des revenus du Groupe au 31 décembre 2024.
2. [R] Produit net bancaire de Global Markets en 2025 : **9 568 M€** — 2025 ; Global Markets (p. 157 ; aussi p. 245)
   > p. 157 : ACTIVITÉS ET ÉLÉMENTS DE L'ANNÉE 2025 Résultats par pôle/métier GLOBAL MARKETS En millions d'euros 2025 2024 2025/2024 Produit net bancaire 9 568 8 770 + 9,1 % incl.
3. [R] Évolution du produit net bancaire de Global Markets : **9,1 %** — 2025 vs 2024 ; Global Markets (p. 157 ; aussi p. 154)
   > p. 157 : Produit net bancaire  ·  9 568  ·  8 770  ·  + 9,1 %
4. [R] Part de Global Markets dans les revenus du Groupe : **19 %** — 2025 ; Groupe (p. 359 ; aussi p. 361)
   > p. 359 : Le risque de marché du Groupe BNP Paribas s'exprime principalement dans le cadre des activités de négociation réalisées par les métiers du pôle Corporate & Institutional Banking (CIB), et notamment au sein de Global Markets, qui représentait 19 % des revenus du Groupe BNP Paribas en 2025 et 18 % des revenus du Groupe au 31 décembre 2024.

Validation : ☐ conforme ☐ à corriger

### t-bnp-12 · multi-hop · difficile · **à regarder**

**Question** : Les rémunérations versées aux administrateurs de BNP Paribas au titre de 2025 ont-elles consommé toute la nouvelle enveloppe annuelle proposée aux actionnaires cette année-là ? Quelle part en ont-elles utilisée ?

**Comportement attendu** : répondre

**Réponse attendue** : Non : 1 945 342 € ont été versés au titre de 2025, pour une enveloppe portée de 1,85 à 2 millions d'euros, soit environ 97,3 % (il reste 54 658 €).

**Page de départ tirée** : 83 · **pages de preuve** : 76, 83, 104, 314, 680

**Faits clés**

1. [R] Total versé aux administrateurs au titre de 2025 : **1 945 342 €** — 2025 ; ensemble des administrateurs (p. 104 ; aussi p. 314, 680)
   > p. 104 : …06 103 238 De MAZIÈRES Bertrand N.A. 82 137 NOYER Christian 147 356 178 070 PETER Nicolas N.A. 77 444 POUPARD Guillaume N.A. 79 369 SCHWARZER Daniela 179 220 157 197 STRAATHOF Annemarie 84 223 132 693 TILMANT Michel 139 961 46 105 VERRIER Sandrine 11 356 N.A. TOTAL 1 850 000 1 945 342 (1) (2) (3) (4) (3)(5) (6) (7) (7) (7) (8) (9) (3)(10) Administrateur jusqu'au 14 mai 2024. (1) Administratrice à compter du 13 mai 2025. (2) Montant reversé à l'organisation syndicale correspondante. (3) Administratrice jusqu'au 12 mai 2025. (4) Administratr…
2. [R] Nouvelle enveloppe annuelle soumise à l'AG du 13 mai 2025 : **2 M€** — 2025 ; rémunération des administrateurs (p. 76)
   > p. 76 : a proposé au Conseil de soumettre au vote de l'Assemblée Générale des actionnaires du 13 mai 2025 l'augmentation de l'enveloppe de rémunération des administrateurs de 1,85 million d'euros à 2 millions d'euros ;
3. [R] Part de l'enveloppe consommée : calcul `a / (b * 1000000) * 100` = **97,3 %** (tolérance ±0.5) ; a = 1 945 342 € (total versé au titre de 2025, 2025) ; b = 2 M€ (enveloppe annuelle, 2025) — 2025 ; enveloppe de 2 M€ (p. 76, 104 ; aussi p. 314, 680)
   > p. 104 : TOTAL  ·  1 850 000  ·  1 945 342
   > p. 76 : a proposé au Conseil de soumettre au vote de l'Assemblée Générale des actionnaires du 13 mai 2025 l'augmentation de l'enveloppe de rémunération des administrateurs de 1,85 million d'euros à 2 millions d'euros ;
4. [o] Montant non utilisé de l'enveloppe : calcul `a * 1000000 - b` = **54 658 €** (tolérance ±1) ; a = 2 M€ (enveloppe annuelle, 2025) ; b = 1 945 342 € (total versé au titre de 2025, 2025) — 2025 ; enveloppe de 2 M€ (p. 76, 104 ; aussi p. 314, 680)
   > p. 76 : a proposé au Conseil de soumettre au vote de l'Assemblée Générale des actionnaires du 13 mai 2025 l'augmentation de l'enveloppe de rémunération des administrateurs de 1,85 million d'euros à 2 millions d'euros ;
   > p. 104 : TOTAL  ·  1 850 000  ·  1 945 342
5. [o] Le montant global alloué aux administrateurs est fixé par l'Assemblée Générale — Règlement intérieur, article 5 (p. 83)
   > p. 83 : RÉMUNÉRATION DES ADMINISTRATEURS ET DES CENSEURS Le montant global des rémunérations allouées aux administrateurs est fixé par l'Assemblée Générale des actionnaires.

**Note** : La p. 76 indique que le Comité des rémunérations a proposé de soumettre cette hausse à l'AG du 13 mai 2025 ; le vote lui-même n'y est pas rapporté. La question est formulée en conséquence (« proposée »).

**Incertitude** : La p. 76 présente la nouvelle enveloppe comme une proposition à l'AG ; le vote n'y est pas rapporté, la question dit donc « proposée ».

Validation : ☐ conforme ☐ à corriger

### t-bnp-13 · société implicite · moyen

**Question** : Quel taux de coussin de fonds propres contracyclique s'appliquait à la banque fin 2025, et à quel niveau est-il attendu un an plus tard ?

**Comportement attendu** : répondre

**Réponse attendue** : 0,74 % au 31 décembre 2025 (contre 0,67 % un an plus tôt) ; environ 0,82 % attendu au 31 décembre 2026.

**Page de départ tirée** : 634 · **pages de preuve** : 400, 401, 402, 404, 634

**Faits clés**

1. [R] Taux de coussin contracyclique au 31/12/2025 : **0,74 %** — 31/12/2025 ; Groupe BNP Paribas (p. 634 ; aussi p. 400, 401, 402, 404)
   > p. 634 : …l des actifs pondérés 779 490 762 247 020 Taux de coussin de fonds propres de BNP Paribas 0,74 % 0,67 % 030 Exigences de coussin de fonds propres contracyclique 5 745 5 136 Au 31 décembre 2025, le taux de coussin de fonds propres contracyclique de BNP Paribas est de 0,74 %, contre 0,67 % au 31 décembre 2024.
2. [R] Taux attendu au 31/12/2026 : **0,82 %** — 31/12/2026 ; Groupe BNP Paribas (p. 634 ; aussi p. 401)
   > p. 634 : Ce taux devrait s'établir à environ 0,82 % au 31 décembre 2026 en raison de l'activation ou de l'augmentation des exigences annoncées par certains pays européens (voir tableau ci-dessous).
3. [o] Taux au 31/12/2024 : **0,67 %** — 31/12/2024 ; Groupe BNP Paribas (p. 634 ; aussi p. 400)
   > p. 634 : …ndérés 779 490 762 247 020 Taux de coussin de fonds propres de BNP Paribas 0,74 % 0,67 % 030 Exigences de coussin de fonds propres contracyclique 5 745 5 136 Au 31 décembre 2025, le taux de coussin de fonds propres contracyclique de BNP Paribas est de 0,74 %, contre 0,67 % au 31 décembre 2024.

**Note** : Indice : « la banque » (BNP Paribas est la seule banque du corpus) et le coussin contracyclique, notion prudentielle bancaire.

Validation : ☐ conforme ☐ à corriger

### t-bnp-14 · société implicite · difficile

**Question** : Selon le ratio interne de la banque, quelle part de ses actifs éligibles à la Taxonomie européenne était alignée à fin 2025, et quel encours cela représente-t-il ?

**Comportement attendu** : répondre

**Réponse attendue** : 12,79 % (arrondi à 12,8 %), soit 35 632 M€ alignés sur 278 486 M€ d'actifs éligibles.

**Page de départ tirée** : 762 · **pages de preuve** : 762

**Faits clés**

1. [R] Part des actifs éligibles alignés au 31/12/2025 : **12,79 %** — 31/12/2025 ; ratio interne, total des expositions (p. 762)
   > p. 762 : …xonomie Part des actifs alignés sur l'ensemble des actifs éligibles Expositions vis-à-vis des entreprises européennes et sûretés obtenues par saisie 41 469 7 819 18,85 % Expositions vis-à-vis des ménages EU 237 017 27 813 11,73 % TOTAL DES EXPOSITIONS 278 486 35 632 12,79 % (∗) Sur la base des critères clés de performance environnementale de la Taxonomie (pour les financements dont l'utilisation des fonds est affectée), et sur la base des indicateurs d'alignement du chiffre d'affaires publiés par les contreparties (pour les autr…
2. [R] Encours alignés au 31/12/2025 : **35 632 M€** — 31/12/2025 ; total des expositions (p. 762)
   > p. 762 : …à la Taxonomie Part des actifs alignés sur l'ensemble des actifs éligibles Expositions vis-à-vis des entreprises européennes et sûretés obtenues par saisie 41 469 7 819 18,85 % Expositions vis-à-vis des ménages EU 237 017 27 813 11,73 % TOTAL DES EXPOSITIONS 278 486 35 632 12,79 % (∗) Sur la base des critères clés de performance environnementale de la Taxonomie (pour les financements dont l'utilisation des fonds est affectée), et sur la base des indicateurs d'alignement du chiffre d'affaires publiés par les contreparties (pour…
3. [o] Actifs éligibles au 31/12/2025 : **278 486 M€** — 31/12/2025 ; total des expositions (p. 762)
   > p. 762 : TOTAL DES EXPOSITIONS  ·  278 486  ·  35 632  ·  12,79 %

**Note** : Indice : « la banque » et son ratio interne. 12,8 % (texte) et 12,79 % (tableau) sont à accepter tous deux. Ne pas confondre avec le GAR réglementaire.

Validation : ☐ conforme ☐ à corriger

### t-bnp-15 · ambiguë · moyen

**Question** : Quels administrateurs ont quitté le Conseil à l'occasion de l'assemblée générale de 2025 ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour BNP Paribas : Marion Guillou et Michel Tilmant, dont les mandats arrivaient à expiration.

**Page de départ tirée** : 46 · **pages de preuve** : 46, 52, 59

**Faits clés**

1. [R] Marion Guillou a quitté le Conseil à l'issue de l'AG 2025 — mai 2025 ; BNP Paribas (p. 46, 59)
   > p. 46 : GOUVERNEMENT D'ENTREPRISE ET CONTRÔLE INTERNE Rapport sur le gouvernement d'entreprise Marion GUILLOU (jusqu'au 13 mai 2025) Fonction principale : Administratrice indépendante Née le 17 septembre 1954 Nationalité : Française Dates de début et de fin de mandat : 17 mai 2022 – AG 2025 Date du 1 mandat d'administrateur : 15 mai 2013 Mandats dans des sociétés cotées ou non cotées du Gr…
   > p. 59 : …dats d'administrateur de M. Jean-Laurent Bonnafé et de Nommé censeur par le Conseil d'administration à compter du Mme Lieve Logghe, nommé Mme Valérie Chort en tant er 1 octobre 2024, M. Bertrand de Mazières a participé en cette qu'administratrice indépendante en remplacement de Mme Marion qualité aux séances du Conseil d'administration avec voix Guillou dont le mandat arrivait à expiration à l'issue de l'Assemblée consultative, ainsi qu'aux séances du Comité des comptes et du Générale, nommé M. Bertrand de Mazières en tant Comité de contrôle i…
2. [R] Michel Tilmant a quitté le Conseil à l'issue de l'AG 2025 — mai 2025 ; BNP Paribas (p. 59 ; aussi p. 52)
   > p. 59 : …et de M Lieve Logghe, nommé M Valérie Chort en tant qu'administratrice indépendante en remplacement de M Marion Guillou dont le mandat arrivait à expiration à l'issue de l'Assemblée Générale, nommé M. Bertrand de Mazières en tant qu'administrateur indépendant en remplacement de M. Michel Tilmant dont le mandat arrivait à expiration à l'issue de l'Assemblée Générale, et nommé MM.

**Note** : Ambiguïté réelle : d'autres sociétés du corpus ont aussi des départs à leur AG 2025 (Safran p. 188 : Hélène Auriol Potier, 22 mai ; Schneider Electric p. 417-418, 7 mai ; TotalEnergies p. 203-204, 23 mai). La p. 104 donne le 12 mai pour la fin des mandats BNP, la p. 46 le 13 mai.

Validation : ☐ conforme ☐ à corriger

### t-bnp-16 · ambiguë · facile

**Question** : Combien de missions d'audit interne ont été menées en 2025 ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour BNP Paribas : 750 missions, soit 100 % du plan, dont 96 % figuraient au plan d'origine.

**Page de départ tirée** : 144 · **pages de preuve** : 144

**Faits clés**

1. [R] Nombre de missions effectuées par l'Inspection Générale en 2025 : **750 missions** — 2025 ; BNP Paribas, Inspection Générale (p. 144)
   > p. 144 : Au total, 750 missions auront été effectuées en 2025, soit 100 % de l'objectif. 96 % d'entre elles figuraient au plan d'origine.
2. [o] Part de ces missions figurant au plan d'origine : **96 %** — 2025 ; BNP Paribas, Inspection Générale (p. 144)
   > p. 144 : Au total, 750 missions auront été effectuées en 2025, soit 100 % de l'objectif. 96 % d'entre elles figuraient au plan d'origine.

**Note** : Ambiguïté réelle : TotalEnergies indique aussi un nombre de missions d'audit interne en 2025 (environ 135, p. 143).

Validation : ☐ conforme ☐ à corriger

### t-bnp-17 · sans réponse · difficile · proche d'un sujet traité · **à regarder**

**Question** : Quel score de Net Promoter Score les banques commerciales de BNP Paribas ont-elles obtenu en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « NPS » et « Net Promoter » dans tout le document BNP (p. 717, 794, 795, 798, 800). La p. 795 ne donne que des comparaisons relatives (62 % des 13 entités au niveau ou au-dessus de leur marché ; écarts de 2 à 20 points en banque privée), aucun score.

**Note** : Proche d'un sujet traité : un système pourrait répondre avec les 62 % ou les écarts de points, qui ne sont pas des scores NPS.

**Incertitude** : La p. 795 donne des positions relatives (62 % des 13 entités au niveau ou au-dessus de leur marché) mais aucun score : l'abstention est attendue, une réponse partielle prudente serait discutable.

Validation : ☐ conforme ☐ à corriger

### t-bnp-18 · sans réponse · moyen

**Question** : Quel loyer annuel BNP Paribas paie-t-il pour son siège du boulevard des Italiens à Paris ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « loyer » / « location » associés à « siège » ou « boulevard des Italiens » dans le document BNP : l'adresse n'apparaît que comme adresse professionnelle des administrateurs, aucun loyer.

Validation : ☐ conforme ☐ à corriger

### t-bnp-19 · sans réponse · moyen

**Question** : Combien de cartes bancaires BNP Paribas avait-il en circulation en France fin 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « nombre de cartes », « cartes en circulation / émises », « porteurs de cartes » dans le document BNP : seules apparaissent des expositions de crédit « cartes de crédit et prêts à la consommation » (p. 517).

Validation : ☐ conforme ☐ à corriger

### t-bnp-20 · sans réponse · facile

**Question** : Quel budget BNP Paribas consacre-t-il à son partenariat avec le tournoi de Roland-Garros ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « Roland », « tennis », « sponsor », « parrainage » : « Roland-Garros » n'apparaît pas dans le document BNP ; p. 31 ne cite que des tournois de tennis proposés aux actionnaires, sans montant.

Validation : ☐ conforme ☐ à corriger

## LVMH (`data/pdfs/lvmh_2025.pdf`)

### t-lvmh-01 · factuelle · facile

**Question** : Depuis début 2025, quelle fonction Alexandre Arnault exerce-t-il au sein de LVMH ?

**Comportement attendu** : répondre

**Réponse attendue** : Depuis février 2025, il est Directeur général délégué de la Division Vins et Spiritueux, Moët Hennessy.

**Page de départ tirée** : 273 · **pages de preuve** : 273

**Faits clés**

1. [R] Alexandre Arnault est Directeur général délégué de la Division Vins et Spiritueux (Moët Hennessy) — depuis février 2025 ; Moët Hennessy (p. 273)
   > p. 273 : Depuis février 2025, Monsieur Alexandre Arnault est Directeur général délégué de la Division Vins et Spiritueux, Moët Hennessy.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-02 · factuelle · moyen

**Question** : Pour ses montres et sa joaillerie, à quelle échéance LVMH veut-il que la totalité de l'or utilisé provienne d'un approvisionnement responsable ?

**Comportement attendu** : répondre

**Réponse attendue** : À l'horizon 2026 : 100 % des volumes, avec certification Responsible Jewellery Council des fournisseurs et des affineurs à l'origine de l'or.

**Page de départ tirée** : 119 · **pages de preuve** : 119

**Faits clés**

1. [R] Année visée pour l'approvisionnement en or responsable : **2026 année** — 2026 ; groupe d'activités Montres et Joaillerie (p. 119)
   > p. 119 : Rapport de durabilité Environnement 117 Document d'enregistrement universel 2025 Montres et Joaillerie Le groupe d'activités Montres et Joaillerie s'est doté de trois objectifs LIFE 360 majeurs à l'horizon 2026 dans le cadre de sa chaîne d'approvisionnement :
2. [R] Part des volumes visée : **100 %** — 2026 ; or des Maisons de Montres et Joaillerie (p. 119)
   > p. 119 : l'approvisionnement en or responsable à hauteur de 100 % des volumes incluant la certification Responsible Jewellery Council (RJC) de ses fournisseurs (RJC Code of Practices a minima) et des affineurs (RJC Chain of Custody) à l'origine de l'or utilisé par les Maisons.
3. [o] La certification RJC des fournisseurs et affineurs est incluse dans l'objectif — Montres et Joaillerie (p. 119)
   > p. 119 : l'approvisionnement en or responsable à hauteur de 100 % des volumes incluant la certification Responsible Jewellery Council (RJC) de ses fournisseurs (RJC Code of Practices a minima) et des affineurs (RJC Chain of Custody) à l'origine de l'or utilisé par les Maisons.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-03 · factuelle · moyen

**Question** : Chez LVMH, qu'est-ce que Moët Hennessy s'est engagé à faire d'ici 2026 pour éviter que l'alcool ne touche les mineurs ?

**Comportement attendu** : répondre

**Réponse attendue** : En 2026, 100 % des étiquettes (hors marchés domestiques) porteront un logo ou message dissuadant la vente et la consommation aux mineurs, et aucune publicité de Moët Hennessy ne ciblera un public mineur.

**Page de départ tirée** : 56 · **pages de preuve** : 56

**Faits clés**

1. [R] 100 % des étiquettes, hors marchés domestiques, porteront un logo ou message contre la vente et la consommation d'alcool aux mineurs — 2026 ; Moët Hennessy (p. 56)
   > p. 56 : …des clients (–) Toutes les activités / Santé liée à la consommation nocive d'alcool (adultes/mineurs) (–) Vins et Spiritueux Moët Hennessy — En 2025, 100 % des collaborateurs sensibilisés aux risques liés à la consommation nocive d'alcool — En 2026, 100 %∗ des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs — En 2026, 100 % des collaborateurs permanents des équipes marketing et communication, formés au Code de publicité responsable de Moët Hennessy ∗ Hors marchés domestiques Accès à des produits…
2. [R] Aucune publicité de Moët Hennessy ne ciblera un public mineur — 2026 ; Moët Hennessy (p. 56)
   > p. 56 : …par l'utilisation de produits cosmétiques à un jeune âge (–) Parfums et Cosmétiques, Distribution sélective Moët Hennessy — En 2026, 100 %∗ des étiquettes comprendront un logo ou message à prévenir la vente et la consommation d'alcool aux mineurs — En 2026, aucune publicité de Moët Hennessy ne cible de public mineur ∗ Hors marchés domestiques Atteinte potentielle à la santé des consommateurs et à l'utilisation de substances préoccupantes ou extrêmement préoccupantes dans les produits cosmétiques (–) Parfums et Cosmétiques / Diffusion de stéréoty…
3. [o] 100 % des collaborateurs permanents marketing et communication formés au Code de publicité responsable — 2026 ; Moët Hennessy (p. 56)
   > p. 56 : …liés à la consommation nocive d'alcool — En 2026, 100 %∗ des étiquettes comprendront un logo ou message visant à prévenir la vente et la consommation d'alcool aux mineurs — En 2026, 100 % des collaborateurs permanents des équipes marketing et communication, formés au Code de publicité responsable de Moët Hennessy ∗ Hors marchés domestiques Accès à des produits inappropriés à un public mineur (–) Vins et Spiritueux, Autres activités / Santé des enfants et adolescents par l'utilisation de produits cosmétiques à un jeune âge (–) Parfums et Co…

**Note** : La formation des équipes marketing relève de la consommation nocive en général : fait optionnel.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-04 · lecture de tableau · moyen

**Question** : En 2025, LVMH a-t-il allégé sa dette à court terme ? De combien ont reculé la dette à moins d'un an et les titres de créances négociables ?

**Comportement attendu** : répondre

**Réponse attendue** : Oui : la dette financière à moins d'un an passe de 10 851 à 7 925 M€ (-2 926 M€) et les titres de créances négociables à court terme de 7 190 à 5 439 M€ (-1 751 M€).

**Page de départ tirée** : 376 · **pages de preuve** : 324, 340, 376, 378

**Faits clés**

1. [R] Dette financière à moins d'un an fin 2025 : **7 925 M€** — 2025 ; Groupe LVMH (p. 376 ; aussi p. 324, 340, 378)
   > p. 376 : Dette financière à moins d’un an  ·  7 925  ·  10 851  ·  10 680
2. [R] Dette financière à moins d'un an fin 2024 : **10 851 M€** — 2024 ; Groupe LVMH (p. 376 ; aussi p. 324, 340)
   > p. 376 : Dette financière à moins d’un an  ·  7 925  ·  10 851  ·  10 680
3. [R] Titres de créances négociables à court terme fin 2025 : **5 439 M€** — 2025 ; Groupe LVMH (p. 376)
   > p. 376 : Titres de créances négociables à court terme (a)  ·  5 439  ·  7 190  ·  7 291
4. [R] Titres de créances négociables à court terme fin 2024 : **7 190 M€** — 2024 ; Groupe LVMH (p. 376)
   > p. 376 : Titres de créances négociables à court terme (a)  ·  5 439  ·  7 190  ·  7 291
5. [o] Recul de la dette à moins d'un an : calcul `a - b` = **2 926 M€** (tolérance ±1) ; a = 10 851 M€ (2024, 2024) ; b = 7 925 M€ (2025, 2025) — 2025 vs 2024 ; Groupe LVMH (p. 376 ; aussi p. 324, 340, 378)
   > p. 376 : Dette financière à moins d’un an  ·  7 925  ·  10 851  ·  10 680
6. [o] Recul des titres de créances négociables : calcul `a - b` = **1 751 M€** (tolérance ±1) ; a = 7 190 M€ (2024, 2024) ; b = 5 439 M€ (2025, 2025) — 2025 vs 2024 ; Groupe LVMH (p. 376)
   > p. 376 : Titres de créances négociables à court terme (a)  ·  5 439  ·  7 190  ·  7 291

**Note** : Remplace une première question sur la dette financière nette, trop proche de la question de développement u-lvmh-19.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-05 · lecture de tableau · moyen

**Question** : Dans les emballages remis aux clients par LVMH en 2025, quel tonnage de plastique a été utilisé, quelle part en était recyclée et quelle activité en concentre le plus ?

**Comportement attendu** : répondre

**Réponse attendue** : 9 167 tonnes de plastique, dont 17 % recyclé ; les Parfums et Cosmétiques en représentent la plus grande part avec 6 513 tonnes.

**Page de départ tirée** : 126 · **pages de preuve** : 126

**Faits clés**

1. [R] Poids total de plastique dans les emballages clients en 2025 : **9 167 tonnes** — 2025 ; Groupe LVMH (p. 126)
   > p. 126 : Total  ·  162 805 (b)  ·  43 370 (b)  ·  9 167  ·  3 304  ·  3 322  ·  1 621  ·  206
2. [R] Part de plastique recyclé : **17 %** — 2025 ; Groupe LVMH (p. 126)
   > p. 126 : Dont recyclé (en %)  ·  52 %  ·  52 %  ·  17 %  ·  5 %  ·  51 %  ·  1 %  ·  -
3. [R] Le groupe d'activités qui en utilise le plus est Parfums et Cosmétiques — 2025 ; Groupe LVMH (p. 126)
   > p. 126 : …clients par type de matériau se répartit ainsi en 2025 : (en tonnes) Verre Papier – carton Plastique Métal Textile Bois Autres matériaux d'emballage (a) Vins et Spiritueux 147 439 6 509 562 1 064 153 1 418 1 Mode et Maroquinerie 511 19 718 153 385 2 930 13 3 Parfums et Cosmétiques 13 441 4 658 6 513 1 646 119 56 201 Montres et Joaillerie 1 120 1 739 441 120 62 133 1 Distribution sélective 294 10 732 1 498 89 58 1 - Autres activités - 14 - - - - - Total 162 805 (b) 43 370 (b) 9 167 3 304 3 322 1 621 206 Dont recyclé (en %) 52 % 52 % 17 % 5 % 5…
4. [o] Plastique des Parfums et Cosmétiques : **6 513 tonnes** — 2025 ; Parfums et Cosmétiques (p. 126)
   > p. 126 : Parfums et Cosmétiques  ·  13 441  ·  4 658  ·  6 513  ·  1 646  ·  119  ·  56  ·  201

Validation : ☐ conforme ☐ à corriger

### t-lvmh-06 · lecture de tableau · facile

**Question** : Quelle branche de LVMH a consommé le plus d'énergie en 2025, et laquelle a le plus fortement réduit sa consommation par rapport à 2024 ?

**Comportement attendu** : répondre

**Réponse attendue** : La Mode et Maroquinerie a le plus consommé (640 552 MWh) ; les Vins et Spiritueux ont le plus réduit leur consommation (-10 %, à 217 142 MWh).

**Page de départ tirée** : 86 · **pages de preuve** : 86, 87

**Faits clés**

1. [R] La Mode et Maroquinerie est le premier consommateur d'énergie — 2025 ; par groupe d'activités (p. 86 ; aussi p. 87)
   > p. 86 : …t mises à jour annuellement, consolidées et validées pour les reportings extra-financiers Résultats : consommation d'énergie par groupe d'activités en 2024 et 2025 (en MWh) 2025 2024 (a) Évolution 2025-2024 (a) (en %) Vins et Spiritueux 217 142 240 757 - 10 % Mode et Maroquinerie 640 552 625 580 2 % Parfums et Cosmétiques 131 804 125 395 5 % Montres et Joaillerie 170 170 178 833 - 5 % Distribution sélective 416 703 419 115 - 1 % Autres activités 218 854 227 278 - 4 % Total 1 795 225 1 816 957 - 1 % (a) Valeur recalculée et évolution à périmèt…
2. [R] Consommation de la Mode et Maroquinerie : **640 552 MWh** — 2025 ; Mode et Maroquinerie (p. 86 ; aussi p. 87)
   > p. 86 : Mode et Maroquinerie  ·  640 552  ·  625 580  ·  2 %
3. [R] La plus forte baisse concerne les Vins et Spiritueux — 2025 vs 2024 ; par groupe d'activités (p. 86)
   > p. 86 : …s Fréquence de mise à jour Les données sont mises à jour annuellement, consolidées et validées pour les reportings extra-financiers Résultats : consommation d'énergie par groupe d'activités en 2024 et 2025 (en MWh) 2025 2024 (a) Évolution 2025-2024 (a) (en %) Vins et Spiritueux 217 142 240 757 - 10 % Mode et Maroquinerie 640 552 625 580 2 % Parfums et Cosmétiques 131 804 125 395 5 % Montres et Joaillerie 170 170 178 833 - 5 % Distribution sélective 416 703 419 115 - 1 % Autres activités 218 854 227 278 - 4 % Total 1 795 225 1 816 957 - 1 %…
4. [R] Évolution de la consommation des Vins et Spiritueux : **-10 %** — 2025 vs 2024 ; périmètre et méthodologie comparables (p. 86)
   > p. 86 : Vins et Spiritueux  ·  217 142  ·  240 757  ·  - 10 %

**Note** : Évolutions calculées à périmètre et méthodologie comparables (2024 recalculé).

Validation : ☐ conforme ☐ à corriger

### t-lvmh-07 · compréhension contextuelle · moyen

**Question** : Au Conseil de LVMH, qui veille sur l'information de durabilité et sa certification, et en quoi consiste concrètement ce rôle ?

**Comportement attendu** : répondre

**Réponse attendue** : Le comité d'audit de la performance : il suit l'élaboration et le contrôle de l'information de durabilité et le processus qui détermine les informations à publier, présente au Conseil le compte rendu de la mission de certification, vérifie l'indépendance du cabinet certificateur et suit sa mission, et pilote la sélection des commissaires aux comptes et des certificateurs.

**Page de départ tirée** : 32 · **pages de preuve** : 32

**Faits clés**

1. [R] Ce rôle revient au comité d'audit de la performance — 2025 ; Conseil d'administration (p. 32)
   > p. 32 : En matière sociale, sociétale et environnementale, les comités ont pour missions essentielles de : Comité d'audit de la performance
2. [R] Il suit l'élaboration et le contrôle de l'information de durabilité et le choix des informations à publier — 2025 ; information de durabilité (p. 32)
   > p. 32 : suivre le processus d'élaboration et de contrôle de l'information en matière de durabilité ainsi que le processus mis en œuvre pour déterminer les informations à publier conformément à la réglementation ;
3. [R] Il présente au Conseil le compte rendu de la mission de certification — 2025 ; certification (p. 32)
   > p. 32 : présenter au Conseil d'administration le compte rendu de la mission de certification des informations en matière de durabilité ;
4. [R] Il vérifie l'indépendance du cabinet de certification et suit sa mission — 2025 ; certification (p. 32)
   > p. 32 : vérifier l'indépendance du cabinet en charge de la certification des informations en matière de durabilité et suivre la réalisation de sa mission ;
5. [o] Il pilote la sélection des commissaires aux comptes et des certificateurs — 2025 ; certification (p. 32)
   > p. 32 : piloter la procédure de sélection des Commissaires aux comptes de la Société ainsi que celle des cabinets en charge de la certification des informations en matière de durabilité, et émettre des recommandations sur les nominations à proposer à l'Assemblée générale.

**Note** : Remplace une première question sur les trois comités, qui recoupait la question de développement u-lvmh-05.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-08 · compréhension contextuelle · difficile

**Question** : Quand LVMH finit par verser un complément de prix différent de ce qu'il avait estimé pour une participation mise en équivalence, l'écart pèse-t-il sur son résultat ?

**Comportement attendu** : répondre

**Réponse attendue** : Non : le montant estimé du complément de prix est intégré au coût d'acquisition avec un passif financier en contrepartie, et la différence avec le paiement effectif est enregistrée dans la valeur des participations mises en équivalence, sans effet sur le compte de résultat.

**Page de départ tirée** : 345 · **pages de preuve** : 345

**Faits clés**

1. [R] L'écart n'a aucun effet sur le compte de résultat — participations mises en équivalence avec earn out (p. 345)
   > p. 345 : La différence éventuelle entre l'estimation initiale et le paiement effectif est enregistrée dans la valeur des participations mises en équivalence, sans effet sur le compte de résultat.
2. [R] Il est enregistré dans la valeur des participations mises en équivalence — participations mises en équivalence (p. 345)
   > p. 345 : La différence éventuelle entre l'estimation initiale et le paiement effectif est enregistrée dans la valeur des participations mises en équivalence, sans effet sur le compte de résultat.
3. [o] Le complément estimé est inclus dans le coût d'acquisition avec un passif financier en contrepartie — participations mises en équivalence (p. 345)
   > p. 345 : …on consolidée selon la méthode de mise en équivalence prévoit un paiement conditionné par la réalisation de performances futures (« earn out »), le montant estimé du paiement conditionnel futur est inclus dans le coût initial d'acquisition inscrit au bilan en contrepartie d'un passif financier.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-09 · compréhension contextuelle · facile

**Question** : Pourquoi une société rachetée par LVMH en cours d'année peut-elle ne pas figurer tout de suite dans son reporting de durabilité, et cela a-t-il pesé sur les données 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Son intégration au reporting consolidé de durabilité peut prendre jusqu'à 12 mois ; l'effet des acquisitions de l'année sur les données 2025, calculé au prorata depuis leur date d'acquisition, est jugé non significatif.

**Page de départ tirée** : 30 · **pages de preuve** : 30

**Faits clés**

1. [R] Les acquisitions de l'année sont exclues du périmètre, leur intégration pouvant prendre jusqu'à 12 mois — 2025 ; rapport de durabilité (p. 30)
   > p. 30 : …t ainsi aux activités de la société mère et des filiales consolidées en intégration globale, à l'exception des acquisitions effectuées durant l'année pour lesquelles l'intégration au reporting des informations en matière de durabilité consolidé du Groupe peut prendre jusqu'à 12 mois.
2. [R] L'effet de ces acquisitions sur les données 2025 est jugé non significatif — 2025 ; rapport de durabilité (p. 30)
   > p. 30 : L'effet de ces acquisitions sur les données du Groupe en 2025, calculé au prorata à partir de la date d'acquisition, est jugé non significatif.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-10 · multi-hop · difficile

**Question** : LVMH a-t-il obtenu en 2025 une baisse de la fréquence des accidents du travail, et combien a-t-il investi cette année-là pour l'hygiène et la sécurité ?

**Comportement attendu** : répondre

**Réponse attendue** : Non, le taux de fréquence est monté à 4,40 contre 4,06 en 2024 (le Groupe l'explique par de meilleures déclarations des équipes en boutique), alors qu'il a investi plus de 44,1 millions d'euros pour l'hygiène et la sécurité.

**Page de départ tirée** : 149 · **pages de preuve** : 149, 151, 252

**Faits clés**

1. [R] Investissement 2025 pour l'hygiène et la sécurité (plus de) : **44,1 M€** — 2025 ; Groupe LVMH (p. 149 ; aussi p. 252)
   > p. 149 : En 2025, LVMH a investi plus de 44,1 millions d'euros pour l'hygiène et la sécurité.
2. [R] Taux de fréquence des accidents 2025 : **4,40 accidents par million d'heures** — 2025 ; Groupe LVMH (p. 151)
   > p. 151 : Groupe LVMH 2025  ·  1 597  ·  4,40  ·  0,17
3. [R] Taux de fréquence des accidents 2024 : **4,06 accidents par million d'heures** — 2024 ; Groupe LVMH (p. 151)
   > p. 151 : 2024  ·  1 452  ·  4,06  ·  0,12
4. [o] La hausse est attribuée à un suivi renforcé et à une meilleure remontée d'informations des équipes en boutique — 2025 ; Groupe LVMH (p. 151)
   > p. 151 : Un suivi renforcé et une meilleure remontée d'informations de la part des équipes en boutique amènent à une augmentation des déclarations d'accidents.

**Note** : Page de départ 149 : réserve substituée à la page 492 (coordonnées de contact, sans matière).

Validation : ☐ conforme ☐ à corriger

### t-lvmh-11 · multi-hop · difficile

**Question** : En 2025, les Vins et Spiritueux de LVMH ont-ils à la fois mieux noté leurs emballages en éco-conception et allégé leur poids total ?

**Comportement attendu** : répondre

**Réponse attendue** : Oui : la note IPE emballage passe de 77,7 à 83,6 sur 100, et le poids des emballages clients recule de 186 971 à 157 146 tonnes (-16 %), évolution principalement liée à l'activité.

**Page de départ tirée** : 127 · **pages de preuve** : 126, 127

**Faits clés**

1. [R] Note IPE emballage des Vins et Spiritueux en 2025 : **83,6 /100** — 2025 ; Vins et Spiritueux (p. 127)
   > p. 127 : IPE emballage Vins et Spiritueux (Note sur 100)  ·  80  ·  83,6  ·  77,7  ·  85 % (a)
2. [R] Note IPE emballage des Vins et Spiritueux en 2024 : **77,7 /100** — 2024 ; Vins et Spiritueux (p. 127)
   > p. 127 : IPE emballage Vins et Spiritueux (Note sur 100)  ·  80  ·  83,6  ·  77,7  ·  85 % (a)
3. [R] Poids des emballages clients des Vins et Spiritueux en 2025 : **157 146 tonnes** — 2025 ; Vins et Spiritueux (p. 126)
   > p. 126 : Vins et Spiritueux  ·  157 146  ·  157 146  ·  186 971  ·  (16) (c)
4. [R] Évolution du poids des emballages clients des Vins et Spiritueux : **-16 %** — 2025 vs 2024 ; Vins et Spiritueux (p. 126)
   > p. 126 : Vins et Spiritueux  ·  157 146  ·  157 146  ·  186 971  ·  (16) (c)
5. [o] La baisse de poids est principalement liée à l'activité — 2025 vs 2024 ; Vins et Spiritueux (p. 126)
   > p. 126 : …e 3 616 3 616 2 905 (24) (c) Distribution sélective 12 672 12 672 13 769 (8) Autres activités 14 14 - - Total 223 795 223 795 261 946 (15) (a) Valeur et évolution à périmètres comparables. (b) Évolution liée à l'activité et aux démarches d'éco-conception. (c) Évolution principalement liée à l'activité.

**Note** : Le document indique pour la ligne Montres et Joaillerie une évolution « (24) » alors que le tonnage augmente (2 905 → 3 616) : incohérence du PDF, ligne non utilisée.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-12 · multi-hop · moyen

**Question** : Combien de plans d'actions gratuites le Conseil de LVMH a-t-il lancés en 2025, et quelle charge ces dispositifs d'actions gratuites ont-ils représentée dans les comptes consolidés cette année-là ?

**Comportement attendu** : répondre

**Réponse attendue** : Quatre plans d'actions gratuites ont été mis en place en 2025 ; la charge de l'exercice au titre des plans d'attribution d'actions gratuites s'élève à 165 M€ (127 M€ en 2024).

**Page de départ tirée** : 435 · **pages de preuve** : 341, 374, 391, 435

**Faits clés**

1. [R] Quatre plans d'actions gratuites ont été mis en place au cours de 2025 — 2025 ; LVMH SE (p. 435)
   > p. 435 : …période plus longue. 13.2.2 Attributions intervenues au cours de l'exercice écoulé Attributions provisoires Le Conseil d'administration, usant de la faculté donnée par l'Assemblée générale du 18 avril 2024, a décidé la mise en place au cours de l'année 2025 de quatre plans d'actions gratuites dont l'attribution définitive est subordonnée, sous réserve de certaines exceptions, à une condition de présence et à des conditions de performance.
2. [R] Charge 2025 des plans d'attribution d'actions gratuites : **165 M€** — 2025 ; comptes consolidés (p. 374 ; aussi p. 341, 391)
   > p. 374 : Plans d’attribution d’actions gratuites  ·  165  ·  127  ·  117
3. [o] Charge 2024 des plans d'attribution d'actions gratuites : **127 M€** — 2024 ; comptes consolidés (p. 374)
   > p. 374 : Plans d’attribution d’actions gratuites  ·  165  ·  127  ·  117

Validation : ☐ conforme ☐ à corriger

### t-lvmh-13 · société implicite · moyen

**Question** : Comment les terres à vignes sont-elles évaluées au bilan, et où est comptabilisé l'écart avec leur coût d'origine ?

**Comportement attendu** : répondre

**Réponse attendue** : À leur valeur de marché à la date de clôture (à partir de données officielles sur les transactions récentes dans la même région) ; l'écart avec le coût d'acquisition va en capitaux propres (« Écarts de réévaluation »), et une dépréciation est passée en résultat si la valeur de marché tombe sous ce coût.

**Page de départ tirée** : 348 · **pages de preuve** : 348

**Faits clés**

1. [R] Les terres à vignes sont comptabilisées à leur valeur de marché à la date de clôture — 31/12/2025 ; comptes consolidés LVMH (p. 348)
   > p. 348 : Les terres à vignes sont comptabilisées à leur valeur de marché à la date de clôture.
2. [R] L'écart avec le coût d'acquisition historique est inscrit en capitaux propres, en « Écarts de réévaluation » — LVMH (p. 348)
   > p. 348 : L'écart entre le coût d'acquisition historique et la valeur de marché est inscrit en capitaux propres, en « Écarts de réévaluation ».
3. [o] Une dépréciation est comptabilisée en résultat si la valeur de marché devient inférieure au coût d'acquisition — LVMH (p. 348)
   > p. 348 : Si la valeur de marché devient inférieure au coût d'acquisition, une dépréciation est comptabilisée en résultat, du montant de la différence.

**Note** : Indice : « terres à vignes », seul LVMH en détient dans le corpus.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-14 · société implicite · facile

**Question** : Quel pourcentage d'intérêt le groupe détient-il dans la société Orient Express SAS, et comment la consolide-t-il ?

**Comportement attendu** : répondre

**Réponse attendue** : 50 %, consolidée par intégration globale.

**Page de départ tirée** : 409 · **pages de preuve** : 409

**Faits clés**

1. [R] Pourcentage d'intérêt dans Orient Express SAS : **50 %** — 31/12/2025 ; liste des sociétés consolidées (p. 409)
   > p. 409 : Fine Resorts Co. Ltd  ·  Bangkok, Thaïlande  ·  IG  ·  100 %  ·  Orient Express SAS  ·  Issy‐les-Moulineaux, France  ·  IG  ·  50 %
2. [R] La société est consolidée par intégration globale — 31/12/2025 ; Orient Express SAS (p. 409)
   > p. 409 : …100 % Société Nouvelle Sicavic Paris, France IG 100 % L.P.M. Paris, France IG 100 % LP Management Paris, France IG 100 % 2050 Now Le Media SAS Paris, France IG 100 % 2050 Now La Maison SAS Paris, France IG 100 % Silenseas Issy-les-Moulineaux, France MEE 33 % Orient Express SAS Issy-les-Moulineaux, France IG 50 % O.E.

**Note** : Indice : Orient Express n'apparaît que dans le document LVMH.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-15 · ambiguë · moyen · **à regarder**

**Question** : Quel objectif de féminisation des postes de responsabilité avait été fixé à l'horizon 2025, et a-t-il été atteint ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour LVMH : objectif de 50 % de femmes aux postes clés d'ici 2025, atteint (50 % en 2025 contre 48 % en 2024).

**Page de départ tirée** : 54 · **pages de preuve** : 44, 54, 146, 164, 253, 262

**Faits clés**

1. [R] Objectif 2025 de femmes aux postes clés : **50 %** — 2025 ; Groupe LVMH (p. 54 ; aussi p. 146, 164, 253)
   > p. 54 : …et de croissance à travers les savoir-faire artisanaux et les talents créatifs (O) Toutes les activités / Opportunité de mobilisation de tous les talents par le développement d'une culture inclusive (O) Toutes les activités LVMH Roadmap RSE 2025 — Atteindre 50 % de femmes aux postes clés du Groupe d'ici 2025 — 2 % de collaborateurs en situation de handicap d'ici 2025 S2 – Travailleurs de la chaîne de valeur Impacts Stabilité économique et insertion sociale des travailleurs de la chaîne de valeur (+) Toutes les activités LVMH Achats Responsab…
2. [R] Part de femmes aux postes clés en 2025 : **50 %** — 2025 ; Groupe LVMH (p. 262 ; aussi p. 44, 146, 164, 253)
   > p. 262 : Femmes aux postes clés  ·  (RDD – Social, §1.3)  ·  50 %  ·  48 %
3. [o] Part de femmes aux postes clés en 2024 : **48 %** — 2024 ; Groupe LVMH (p. 262)
   > p. 262 : Femmes aux postes clés  ·  (RDD – Social, §1.3)  ·  50 %  ·  48 %

**Note** : Ambiguïté réelle : BNP Paribas (p. 778, 40 % à horizon 2025) et Schneider Electric (p. 213, ambitions 2025) publient aussi des objectifs de mixité à échéance 2025.

**Incertitude** : Ambiguïté moins nette que les autres : « postes de responsabilité » est la formule de LVMH ; les autres sociétés ont des objectifs comparables sous d'autres intitulés.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-16 · ambiguë · moyen

**Question** : Quel résultat net la société mère a-t-elle dégagé en 2024 ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour LVMH Moët Hennessy Louis Vuitton SE : 9 587,5 M€.

**Page de départ tirée** : 427 · **pages de preuve** : 335, 419, 421, 422, 427, 429, 438, 446

**Faits clés**

1. [R] Résultat net 2024 de la société mère : **9 587,5 M€** — 2024 ; comptes sociaux de LVMH SE (p. 427 ; aussi p. 335, 419, 421, 422, 429, 438, 446)
   > p. 427 : RÉSULTAT NET  ·  651,4  ·  (303,4)  ·  (876,2)  ·  10 212,3  ·  (470,3)  ·  (1,6)  ·  (27,2)  ·  402,5  ·  9 587,5

**Note** : Page de départ 427 : réserve substituée à la page 481 (page de chapitre sans matière). Ambiguïté réelle : chaque document publie les comptes sociaux de sa société mère.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-17 · sans réponse · difficile · proche d'un sujet traité

**Question** : Quel montant annuel LVMH verse-t-il pour son partenariat avec la Formule 1 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « Formule 1 » / « Formula 1 » dans le document LVMH (p. 14, 17, 20, 22, 23) : le partenariat est décrit, aucun montant n'est donné.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-18 · sans réponse · moyen

**Question** : À quel prix moyen au kilo LVMH a-t-il payé les raisins achetés aux vignerons de Champagne en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « prix au kilo », « kilogramme de raisin », « euros le kilo » dans le document LVMH : aucune occurrence.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-19 · sans réponse · moyen

**Question** : Chez LVMH, quelle part des ventes de la Maison Christian Dior Couture est réalisée en Chine ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « Dior » associé à « Chine » et à un pourcentage dans le document LVMH : seules des listes de filiales (p. 404-405) ; aucune répartition géographique des ventes par Maison.

Validation : ☐ conforme ☐ à corriger

### t-lvmh-20 · sans réponse · moyen

**Question** : Chez LVMH, quel est le taux de retour des commandes passées sur le site internet de Sephora ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « taux de retour », « retours clients », « commandes retournées » dans le document LVMH : la seule occurrence (p. 351) décrit la méthode de provision pour retours de produits, sans aucun taux chiffré pour Sephora.

Validation : ☐ conforme ☐ à corriger

## Safran (`data/pdfs/safran_2025.pdf`)

### t-saf-01 · factuelle · facile · **à regarder**

**Question** : Jusqu'à quelle distance l'armement AASM de Safran peut-il frapper à haute altitude, et depuis quel avion l'armée française l'emploie-t-elle ?

**Comportement attendu** : répondre

**Réponse attendue** : Jusqu'à 60 km en haute altitude ; il est mis en œuvre par les forces armées françaises à partir du Rafale.

**Page de départ tirée** : 534 · **pages de preuve** : 48, 534

**Faits clés**

1. [R] Portée à haute altitude : **60 km** — 2025 ; AASM, version INS/GPS/laser (p. 534)
   > p. 534 : Cet armement insensible au brouillage permet des frappes simultanées air-sol de très haute précision multicibles fixes et mobiles avec la version INS/ GPS/laser et à grande distance (60 km en haute altitude).
2. [R] L'AASM est mis en œuvre à partir du Rafale — 2025 ; forces armées françaises (p. 534 ; aussi p. 48)
   > p. 534 : L'AASM est actuellement mis en œuvre par les forces armées françaises à partir des Rafale.

**Note** : La page de départ est un glossaire ; la définition contient une donnée propre à Safran.

**Incertitude** : La page de départ tirée (534) est un glossaire : à confirmer qu'elle a assez de matière.

Validation : ☐ conforme ☐ à corriger

### t-saf-02 · factuelle · facile

**Question** : Quand et où le Conseil d'administration de Safran a-t-il tenu son séminaire stratégique en 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : En septembre 2025, sur deux jours consécutifs, sur le site de Safran University.

**Page de départ tirée** : 136 · **pages de preuve** : 136

**Faits clés**

1. [R] Le séminaire s'est tenu en septembre 2025 — septembre 2025 ; Conseil d'administration (p. 136)
   > p. 136 : Une telle réunion a été organisée sur deux jours consécutifs, sur le site de Safran University en septembre 2025. ◼Visite du Campus Cyber de la Défense : stratégie en matière de cybersécurité ◼Visites en Inde : stratégie de Safran en Inde.
2. [R] Il s'est déroulé sur le site de Safran University — septembre 2025 ; Conseil d'administration (p. 136)
   > p. 136 : Une telle réunion a été organisée sur deux jours consécutifs, sur le site de Safran University en septembre 2025. ◼Visite du Campus Cyber de la Défense : stratégie en matière de cybersécurité ◼Visites en Inde : stratégie de Safran en Inde.
3. [o] Il a duré deux jours consécutifs — septembre 2025 ; Conseil d'administration (p. 136)
   > p. 136 : Une telle réunion a été organisée sur deux jours consécutifs, sur le site de Safran University en septembre 2025. ◼Visite du Campus Cyber de la Défense : stratégie en matière de cybersécurité ◼Visites en Inde : stratégie de Safran en Inde.

Validation : ☐ conforme ☐ à corriger

### t-saf-03 · factuelle · moyen

**Question** : Quel taux moyen annuel de valorisation de ses déchets Safran vise-t-il, et quelles formes de valorisation ce chiffre englobe-t-il ?

**Comportement attendu** : répondre

**Réponse attendue** : 70 %, en comptant la valorisation énergétique (incinération) et la valorisation matière (recyclage).

**Page de départ tirée** : 401 · **pages de preuve** : 401, 402

**Faits clés**

1. [R] Objectif annuel moyen de valorisation des déchets : **70 %** — 2025 ; Groupe Safran (p. 401 ; aussi p. 402)
   > p. 401 : L'objectif de valorisation annuel moyen a été fixé à 70 %, et intègre deux niveaux dans la hiérarchie des déchets : ◼valorisation énergétique : incinération ; ◼valorisation matière : recyclage. 5.1.2.3.5 Ressources entrantes [E5-4 31a] [E5-4 31b] [E5-4 31c] [E5-4 32] [E5-4 AR25] [E5-5 35] [E5-5 36a] [E5-5 36b] [E5-5…
2. [R] La valorisation énergétique (incinération) est incluse — Groupe Safran (p. 401)
   > p. 401 : L'objectif de valorisation annuel moyen a été fixé à 70 %, et intègre deux niveaux dans la hiérarchie des déchets : ◼valorisation énergétique : incinération ; ◼valorisation matière : recyclage. 5.1.2.3.5 Ressources entrantes [E5-4 31a] [E5-4 31b] [E5-4 31c] [E5-4 32] [E5-4 AR25] [E5-5 35] [E5-5 36a] [E5-5 36b] [E5-5 36c] [E5-5 40] Safran définit et suit la quantité de titane retournée aux élaborateurs mais ne dis…
3. [R] La valorisation matière (recyclage) est incluse — Groupe Safran (p. 401)
   > p. 401 : L'objectif de valorisation annuel moyen a été fixé à 70 %, et intègre deux niveaux dans la hiérarchie des déchets : ◼valorisation énergétique : incinération ; ◼valorisation matière : recyclage. 5.1.2.3.5 Ressources entrantes [E5-4 31a] [E5-4 31b] [E5-4 31c] [E5-4 32] [E5-4 AR25] [E5-5 35] [E5-5 36a] [E5-5 36b] [E5-5 36c] [E5-5 40] Safran définit et suit la quantité de titane retournée aux élaborateurs mais ne dispose pas de l'information concernant…

Validation : ☐ conforme ☐ à corriger

### t-saf-04 · lecture de tableau · moyen

**Question** : Combien de salariés ont quitté Safran en 2025, combien l'ont fait de leur propre initiative, et le taux de rotation a-t-il reculé ?

**Comportement attendu** : répondre

**Réponse attendue** : 10 492 départs en 2025 (11 898 en 2024), dont 5 209 départs volontaires ; le taux de rotation recule à 10,6 % contre 12,9 % en 2024.

**Page de départ tirée** : 413 · **pages de preuve** : 413

**Faits clés**

1. [R] Nombre total de départs en 2025 : **10 492 salariés** — 2025 ; Groupe Safran (p. 413)
   > p. 413 : …(effectif) ayant quitté l'entreprise 2024 2025 Départ volontaire 6 076 5 209 Départ par licenciement 2 761 2 228 Départ à la retraite 1 125 1 292 Décès en cours d'emploi 97 96 Autres départs involontaires 680 549 Fin de contrat à durée déterminée 1 159 1 118 TOTAL DÉPARTS 11 898 10 492 Taux de rotation 2025 (%) = 10,6 % (nombre total de départs année N/ nombre de salariés 31/12/N-1) × 100.
2. [R] Départs volontaires en 2025 : **5 209 salariés** — 2025 ; Groupe Safran (p. 413)
   > p. 413 : Départ volontaire  ·  6 076  ·  5 209
3. [R] Taux de rotation 2025 : **10,6 %** — 2025 ; Groupe Safran (p. 413)
   > p. 413 : …olontaire 6 076 5 209 Départ par licenciement 2 761 2 228 Départ à la retraite 1 125 1 292 Décès en cours d'emploi 97 96 Autres départs involontaires 680 549 Fin de contrat à durée déterminée 1 159 1 118 TOTAL DÉPARTS 11 898 10 492 Taux de rotation 2025 (%) = 10,6 % (nombre total de départs année N/ nombre de salariés 31/12/N-1) × 100.
4. [R] Taux de rotation 2024 : **12,9 %** — 2024 ; Groupe Safran (p. 413)
   > p. 413 : Taux de l'année 2024 pour référence : 12,9 % [S1-6 50d (i) (ii)] [S1-6 50e] Méthodologie du calcul des indicateurs détaillée au § 5.1.5.1. 5.1.3.1.3 Gestion des impacts, risques et opportunités et mesure de la performance de Safran Santé, sécurité et Qualité de vie au travail (enjeu ESG 4) Les impacts,…

Validation : ☐ conforme ☐ à corriger

### t-saf-05 · lecture de tableau · difficile

**Question** : À combien s'élève le résultat global de Safran pour 2025, et qu'est-ce qui explique principalement qu'il soit inférieur au résultat net ?

**Comportement attendu** : répondre

**Réponse attendue** : 6 552 M€, contre un résultat net de 7 286 M€ : les autres éléments du résultat global pèsent -734 M€, surtout les éléments recyclables (-750 M€), dont les écarts de conversion (-638 M€).

**Page de départ tirée** : 202 · **pages de preuve** : 68, 201, 202, 204, 238

**Faits clés**

1. [R] Résultat global total 2025 : **6 552 M€** — 31/12/2025 ; Groupe consolidé (p. 202 ; aussi p. 204)
   > p. 202 : TOTAL DU RÉSULTAT GLOBAL POUR LA PÉRIODE  ·  (193)  ·  6 552
2. [R] Résultat net 2025 : **7 286 M€** — 31/12/2025 ; Groupe consolidé (p. 202 ; aussi p. 68, 201)
   > p. 202 : Résultat net de la période  ·  (575)  ·  7 286
3. [R] Total des autres éléments du résultat global : **-734 M€** — 31/12/2025 ; Groupe consolidé (p. 202)
   > p. 202 : Total des autres éléments du résultat global  ·  382  ·  (734)
4. [R] Écarts de conversion : **-638 M€** — 31/12/2025 ; éléments recyclables (p. 202 ; aussi p. 238)
   > p. 202 : Écarts de conversion  ·  315  ·  (638)

Validation : ☐ conforme ☐ à corriger

### t-saf-06 · lecture de tableau · moyen

**Question** : Parmi les dettes de la société mère Safran SA à fin 2025, quel montant est à régler dans l'année et quel poste est de loin le plus lourd ?

**Comportement attendu** : répondre

**Réponse attendue** : 14 290 M€ sur 16 073 M€ de dettes sont à un an au plus ; le poste le plus lourd est celui des comptes courants financiers Groupe (11 263 M€).

**Page de départ tirée** : 286 · **pages de preuve** : 277, 286

**Faits clés**

1. [R] Dettes à un an au plus : **14 290 M€** — 31/12/2025 ; comptes sociaux de Safran SA (p. 286)
   > p. 286 : …ances et acomptes reçus sur commandes en cours 23 23 Dettes fournisseurs et comptes rattachés 224 224 Dettes fiscales et sociales 146 146 Comptes courants financiers Groupe 11 263 11 263 Autres dettes 472 471 1 Produits constatés d'avance 1 1 TOTAL DES DETTES 16 073 14 290 681 1 102 NOTE 8 PRODUITS À RECEVOIR / CHARGES À PAYER ET CHARGES ET PRODUITS CONSTATÉS D'AVANCE (en millions d'euros) 31.12.2024 31.12.2025 PRODUITS À RECEVOIR INCLUS DANS LES POSTES SUIVANTS DU BILAN Autres immobilisations financières 4 4 Créances d'exploit…
2. [o] Total des dettes : **16 073 M€** — 31/12/2025 ; comptes sociaux de Safran SA (p. 286 ; aussi p. 277)
   > p. 286 : TOTAL DES DETTES  ·  16 073  ·  14 290  ·  681  ·  1 102
3. [R] Le poste le plus important est celui des comptes courants financiers Groupe — 31/12/2025 ; Safran SA (p. 286)
   > p. 286 : …ès des établissements de crédit 20 20 Emprunts et dettes financières 1 971 1 442 404 125 Instruments financiers à terme Avances et acomptes reçus sur commandes en cours 23 23 Dettes fournisseurs et comptes rattachés 224 224 Dettes fiscales et sociales 146 146 Comptes courants financiers Groupe 11 263 11 263 Autres dettes 472 471 1 Produits constatés d'avance 1 1 TOTAL DES DETTES 16 073 14 290 681 1 102 NOTE 8 PRODUITS À RECEVOIR / CHARGES À PAYER ET CHARGES ET PRODUITS CONSTATÉS D'AVANCE (en millions d'euros) 31.12.2024 31.12.2025 PRODUITS À RECEVO…
4. [R] Comptes courants financiers Groupe : **11 263 M€** — 31/12/2025 ; Safran SA (p. 286 ; aussi p. 277)
   > p. 286 : Comptes courants financiers Groupe  ·  11 263  ·  11 263

Validation : ☐ conforme ☐ à corriger

### t-saf-07 · compréhension contextuelle · moyen

**Question** : Chez Safran, quel organe veille au respect de la charte d'éthique par les salariés, qui le préside et quel rôle joue-t-il quand une fraude est instruite ?

**Comportement attendu** : répondre

**Réponse attendue** : Le comité conformité, éthique et antifraude (CCEAF), présidé par le Secrétaire Général du Groupe (membre du comité exécutif). Pour l'instruction des cas, il définit la répartition des tâches, valide les options proposées par les directions qui instruisent (expertise externe, par exemple), approuve les conclusions et s'assure du respect des droits des personnes impliquées.

**Page de départ tirée** : 448 · **pages de preuve** : 316, 448

**Faits clés**

1. [R] L'organe est le comité conformité, éthique et antifraude (CCEAF) — Safran (p. 448)
   > p. 448 : …: prise en compte des enjeux environnementaux pour un développement durable, lutte contre le réchauffement climatique, préservation d'un environnement sain ; ◼l'écoute des parties prenantes : actionnaires, fournisseurs, clients, partenaires et société civile. Le comité conformité, éthique et antifraude (CCEAF) [G1-3 18b] Ce comité est chargé de superviser le respect par les salariés du cadre général de conformité aux règles définies dans la charte d'éthique et l'évolution éventuelle des dispositifs.
2. [R] Il est présidé par le Secrétaire Général du Groupe — Safran (p. 448 ; aussi p. 316)
   > p. 448 : Cette démarche est placée sous la présidence du Secrétaire Général du Groupe, membre du comité exécutif du Groupe, les responsabilités restant affectées aux directions concernées.
3. [R] Il approuve les conclusions des instructions et enquêtes — cas de fraude ou comportement non éthique (p. 448)
   > p. 448 : Il prend connaissance et approuve les conclusions formulées à l'issue des instructions et enquêtes éventuelles.
4. [o] Il s'assure que les enquêteurs internes respectent les droits des personnes impliquées — enquêtes internes (p. 448)
   > p. 448 : Il s'assure que les acteurs en charge des enquêtes internes respectent strictement les droits des personnes impliquées (présomption d'innocence, protection du secret, protection des lanceurs d'alerte...). (1) La charte d'éthique Safran est consultable sur le site safran-group.com. 446 SAFRAN DOCUMENT D'ENREGISTREMENT UNIVERSEL 2025

Validation : ☐ conforme ☐ à corriger

### t-saf-08 · compréhension contextuelle · moyen

**Question** : Qu'ont conclu les vérificateurs de l'état de durabilité de Safran sur la manière dont le Groupe a identifié ses enjeux matériels, et l'analyse de double matérialité a-t-elle dû être revue ?

**Comportement attendu** : répondre

**Réponse attendue** : Ils n'ont relevé ni erreurs, ni omissions, ni incohérences importantes sur la conformité du processus avec les ESRS. Safran a revu les facteurs pouvant affecter la double matérialité, y compris les activités récemment acquises, sans identifier d'élément remettant en cause les conclusions précédentes : l'analyse n'a pas été révisée.

**Page de départ tirée** : 470 · **pages de preuve** : 470

**Faits clés**

1. [R] Aucune erreur, omission ou incohérence importante sur la conformité du processus avec les ESRS — 2025 ; état de durabilité (p. 470)
   > p. 470 : Conclusion des vérifications opérées Sur la base des vérifications que nous avons opérées, nous n'avons pas relevé d'erreurs, omissions ou incohérences importantes concernant la conformité du processus mis en œuvre par Safran avec les ESRS.
2. [R] Aucun élément n'a remis en cause les conclusions de la double matérialité, qui n'a pas été révisée — 2025 ; analyse de double matérialité (p. 470)
   > p. 470 : Safran a réalisé une revue des facteurs et événements pouvant impacter les résultats de l'analyse de double matérialité réalisée précédemment et n'a pas identifié d'éléments remettant en cause les conclusions relatives à la matérialité et à l'identification des IRO et enjeux associés.
3. [o] La revue a pris en compte les activités récemment acquises — 2025 ; Safran (p. 470)
   > p. 470 : Ceux-ci incluent notamment la prise en compte des activités récemment acquises.

Validation : ☐ conforme ☐ à corriger

### t-saf-09 · compréhension contextuelle · difficile

**Question** : Sur les successions, quelles attentes le Conseil de Safran a-t-il exprimées lors de son évaluation interne de 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Faire évoluer le profil des administrateurs (plus de diversité internationale, plus de profils opérationnels, expertise en digital et intelligence artificielle), être informé des processus de succession en cours, en particulier pour la présidence du Conseil, et accompagner la prise de fonctions de la nouvelle présidente du comité des nominations et des rémunérations.

**Page de départ tirée** : 151 · **pages de preuve** : 151

**Faits clés**

1. [R] Faire évoluer les profils : diversité internationale, profils opérationnels, expertise digital et IA — 2025 ; Conseil d'administration (p. 151)
   > p. 151 : …, notamment au moyen de points d'avancement des travaux, y compris lorsque ceux-ci n'ont pas connu d'évolution significative. ◼Plans de succession ●Poursuivre l'évolution du profil des administrateurs, en privilégiant une plus grande diversité internationale, une proportion accrue d'administrateurs en position opérationnelle, ainsi que l'expertise en matière de Digital et d'intelligence artificielle (cette orientation ayant notamment été concrétisée en février 2026 avec la candidature d'Anne Bouverot). ●Répondre aux attentes légitimes…
2. [R] Informer le Conseil sur les processus de succession en cours, en particulier pour la présidence du Conseil — 2025 ; Conseil d'administration (p. 151)
   > p. 151 : …ence artificielle (cette orientation ayant notamment été concrétisée en février 2026 avec la candidature d'Anne Bouverot). ●Répondre aux attentes légitimes du Conseil en matière d'information sur les processus de succession en cours, en particulier s'agissant de la présidence du Conseil. ●Accompagner la prise de fonctions de la nouvelle présidente du comité des nominations et des rémunérations afin de garantir la continuité et l'efficacité des travaux du comité. ◼Comités ●Limiter les redites entre le comité d'audit et des risques et le Conse…
3. [o] Accompagner la prise de fonctions de la nouvelle présidente du comité des nominations et des rémunérations — 2025 ; CNR (p. 151)
   > p. 151 : …isée en février 2026 avec la candidature d'Anne Bouverot). ●Répondre aux attentes légitimes du Conseil en matière d'information sur les processus de succession en cours, en particulier s'agissant de la présidence du Conseil. ●Accompagner la prise de fonctions de la nouvelle présidente du comité des nominations et des rémunérations afin de garantir la continuité et l'efficacité des travaux du comité. ◼Comités ●Limiter les redites entre le comité d'audit et des risques et le Conseil, notamment en matière d'informations et de présentations réglementair…

**Note** : Tableau à trois colonnes : ne pas confondre avec les évaluations 2023 et 2024.

Validation : ☐ conforme ☐ à corriger

### t-saf-10 · multi-hop · difficile

**Question** : L'administratrice de Safran qui dirige un bureau de projets chez Safran Seats à Issoudun a-t-elle gardé sa rémunération d'administratrice au titre de 2025, et quel en était le montant brut ?

**Comportement attendu** : répondre

**Réponse attendue** : Non. Il s'agit d'Anne Aubert : son montant brut au titre de 2025 est de 59 550 € ; en tant que représentante des salariés actionnaires, elle abandonne sa rémunération au profit de son organisation syndicale.

**Page de départ tirée** : 94 · **pages de preuve** : 94, 188

**Faits clés**

1. [R] L'administratrice concernée est Anne Aubert (responsable PMO, Safran Seats Issoudun) — 2025 ; Conseil d'administration (p. 94)
   > p. 94 : Anne Aubert est responsable Project Management Office (PMO) au sein de Safran Seats Issoudun, qu'elle a rejoint en janvier 2012 et où elle a évolué sur différents postes, toujours proches du terrain.
2. [R] Montant brut attribué au titre de l'exercice 2025 : **59 550 €** — 2025 ; Anne Aubert (p. 188)
   > p. 188 : Anne Aubert (3)  ·  65 032,26  ·  53 846,71  ·  59 550  ·  48 473,70  ·  80,60 %
3. [R] Elle abandonne sa rémunération au profit de son organisation syndicale — 2025 ; Anne Aubert (p. 188)
   > p. 188 : …) pour les personnes physiques ayant leur résidence fiscale en France et après déduction de l'acompte fiscal (12,8 %) pour l'administratrice ayant sa résidence fiscale aux États-Unis. (3) Administrateurs représentant les salariés ou les salariés actionnaires, abandonnant leurs rémunérations au profit de leur organisation syndicale : exonération du prélèvement fiscal. (4) Représentant de l'État. (5) Administrateur nommé sur proposition de l'État. (6) Calculé en prenant en compte les montants bruts attribués au titre de l'exercice 2025. 186 SAFRAN DOCUMENT D'ENREGISTREMENT UNIVERSEL 2025

**Note** : Nécessite l'identification de la personne (p. 94) puis le tableau et sa note (p. 188). Le montant net versé en 2026 (48 473,70 €) n'est pas demandé.

Validation : ☐ conforme ☐ à corriger

### t-saf-11 · multi-hop · difficile

**Question** : Quelle part de femmes parmi ses cadres dirigeants Safran veut-il atteindre fin 2027 dans son plan d'actions de performance 2025, et quel écart restait-il à combler à fin 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : L'objectif cible est de 27 % fin 2027 (contre 22 % fin 2024) ; avec 24,6 % atteints en 2025, il restait 2,4 points à combler.

**Page de départ tirée** : 419 · **pages de preuve** : 125, 177, 191, 193, 196, 344, 419

**Faits clés**

1. [R] Cible de femmes parmi les cadres dirigeants fin 2027 : **27 %** — fin 2027 ; plan d'intéressement long terme 2025 (p. 191)
   > p. 191 : …nchement, la part d'attribution liée à la condition concernée est nulle. ◼La deuxième condition, « égalité femme/homme », a pour objet l'augmentation du pourcentage de femmes parmi les cadres dirigeants du Groupe (3) L'objectif cible est d'avoir porté ce taux à 27 % à l'issue de la période de performance de trois ans, par rapport à 22 % fin 2024.
2. [R] Part atteinte en 2025 : **24,6 %** — 2025 ; cadres dirigeants du Groupe (p. 419 ; aussi p. 125, 177, 193, 196, 344)
   > p. 419 : Le pourcentage de femmes ayant accédé à des postes de cadre dirigeant (1) est passé de 22 % en 2024 à 24,6 % en 2025.
3. [R] Écart restant à combler : calcul `a - b` = **2,4 points** (tolérance ±0.05) ; a = 27 % (cible fin 2027, fin 2027) ; b = 24,6 % (niveau 2025, 2025) — 2025 ; cadres dirigeants (p. 191, 419 ; aussi p. 125, 177, 193, 196, 344)
   > p. 191 : …hement, la part d'attribution liée à la condition concernée est nulle. ◼La deuxième condition, « égalité femme/homme », a pour objet l'augmentation du pourcentage de femmes parmi les cadres dirigeants du Groupe (3) L'objectif cible est d'avoir porté ce taux à 27 % à l'issue de la période de performance de trois ans, par rapport à 22 % fin 2024.
   > p. 419 : Le pourcentage de femmes ayant accédé à des postes de cadre dirigeant (1) est passé de 22 % en 2024 à 24,6 % en 2025.

**Note** : La part 2025 figure aussi p. 196 (détermination du plan 2023).

Validation : ☐ conforme ☐ à corriger

### t-saf-12 · multi-hop · difficile

**Question** : Le niveau de sécurité au travail que Safran se fixe pour fin 2027 dans son plan de performance 2025 était-il déjà atteint en 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Oui : la cible est un taux de fréquence des accidents avec arrêt de 1,9 fin 2027 (2,0 fin 2024) ; il était de 1,8 en 2025, soit le niveau du plafond de surperformance.

**Page de départ tirée** : 191 · **pages de preuve** : 177, 191, 193, 196, 344, 416

**Faits clés**

1. [R] Cible de taux de fréquence des accidents avec arrêt fin 2027 : **1,9 accidents par million d'heures** — fin 2027 ; plan 2025 (p. 191)
   > p. 191 : …t d'attribution liée à la condition ; ●entre la cible et le plafond, la progression est linéaire. ◼La troisième condition, « Sécurité », a pour objet le Taux de Fréquence des Accidents avec Arrêt du Groupe (TFAA) (5) L'objectif cible est d'avoir porté ce taux à 1,9 à l'issue de la période de performance de trois ans, fin 2027 (par rapport à 2,0 fin 2024), dans un contexte de montée en cadence.
2. [R] Taux de fréquence des accidents avec arrêt en 2025 : **1,8 accidents par million d'heures** — 2025 ; Groupe Safran (p. 196 ; aussi p. 177, 193, 344, 416)
   > p. 196 : …4,6 % au 31 décembre 2025, correspondant à une part d'attribution de 100 % liée à cette condition (poids de 5 % pour le Directeur Général, les membres du comité exécutif et les autres attributaires) ; ◼d'un Taux de Fréquence des Accidents avec Arrêt du Groupe de 1,8 sur l'année 2025, correspondant à une part d'attribution de 100 % liée à cette condition (poids de 5 % pour le Directeur Général, les membres du comité exécutif et les autres attributaires) ; ◼d'un TSR Safran supérieur de 44,3 points à celui du panel, correspondant à une part…
3. [R] La cible 2027 est déjà atteinte (et même le plafond de 1,8) — 2025 ; Groupe Safran (p. 191, 196)
   > p. 191 : …94, qui donnerait droit à 40 % de la part d'attribution liée à la condition ; ●la cible d'un maintien du TFAA à 1,9, qui donnerait droit à 80 % de la part d'attribution liée à la condition ; ●en cas de surperformance, un plafond correspondant à une diminution constatée du TFAA à 1,8, qui donnerait droit à 100 % de la part d'attribution liée à la condition ; ●entre le seuil de déclenchement et la cible, et entre la cible et le plafond, la progression est linéaire.
   > p. 196 : …4,6 % au 31 décembre 2025, correspondant à une part d'attribution de 100 % liée à cette condition (poids de 5 % pour le Directeur Général, les membres du comité exécutif et les autres attributaires) ; ◼d'un Taux de Fréquence des Accidents avec Arrêt du Groupe de 1,8 sur l'année 2025, correspondant à une part d'attribution de 100 % liée à cette condition (poids de 5 % pour le Directeur Général, les membres du comité exécutif et les autres attributaires) ; ◼d'un TSR Safran supérieur de 44,3 points à celui du panel, correspondant à une part…

Validation : ☐ conforme ☐ à corriger

### t-saf-13 · société implicite · moyen

**Question** : À quoi servent les systèmes d'actionnement des inverseurs de poussée que le Groupe propose sur les nacelles ?

**Comportement attendu** : répondre

**Réponse attendue** : Ce sont des équipements de sécurité (TRAS) logés dans la nacelle : ils inversent le flux d'air du moteur à l'atterrissage pour freiner l'avion et limiter l'usure des freins carbone.

**Page de départ tirée** : 50 · **pages de preuve** : 50

**Faits clés**

1. [R] Ils inversent le flux d'air issu du moteur à l'atterrissage pour freiner l'avion — inverseurs de poussée (TRAS) (p. 50)
   > p. 50 : Cet équipement de sécurité, logé dans la nacelle, permet d'inverser le flux d'air issu du moteur lors de l'atterrissage, freinant ainsi l'avion et contribuant à limiter l'usure des freins carbone.
2. [R] Ils contribuent à limiter l'usure des freins carbone — inverseurs de poussée (p. 50)
   > p. 50 : Cet équipement de sécurité, logé dans la nacelle, permet d'inverser le flux d'air issu du moteur lors de l'atterrissage, freinant ainsi l'avion et contribuant à limiter l'usure des freins carbone.

**Note** : Indice : inverseurs de poussée et nacelles, activité propre à Safran dans le corpus.

Validation : ☐ conforme ☐ à corriger

### t-saf-14 · société implicite · moyen

**Question** : Combien de fois le comité présidé par Patrick Pélata s'est-il réuni en 2025, et avec quelle participation moyenne ?

**Comportement attendu** : répondre

**Réponse attendue** : Le comité innovation, technologie & climat s'est réuni 2 fois, avec un taux moyen de participation de 92 %.

**Page de départ tirée** : 147 · **pages de preuve** : 122, 134, 147

**Faits clés**

1. [R] Nombre de réunions en 2025 : **2 réunions** — 2025 ; comité innovation, technologie & climat (p. 147 ; aussi p. 134)
   > p. 147 : Nombre de réunions  ·  2  ·  2
2. [R] Taux moyen de participation : **92 %** — 2025 ; comité innovation, technologie & climat (p. 147 ; aussi p. 122, 134)
   > p. 147 : Pourcentage moyen de participation  ·  100 %  ·  92 %

**Note** : Indice : Patrick Pélata n'apparaît que dans le document Safran.

Validation : ☐ conforme ☐ à corriger

### t-saf-15 · ambiguë · moyen

**Question** : Quel taux d'atteinte global le plan d'intéressement long terme attribué en 2023 a-t-il obtenu pour le directeur général ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour Safran : 98,48 % pour le Directeur Général (Olivier Andriès).

**Page de départ tirée** : 196 · **pages de preuve** : 189, 196

**Faits clés**

1. [R] Taux d'atteinte global du plan 2023 pour le Directeur Général : **98,48 %** — 2023-2025 ; Safran, Directeur Général (p. 196 ; aussi p. 189)
   > p. 196 : À l'occasion de sa réunion du 19 mars 2026, le Conseil d'administration, sur recommandation du comité des nominations et des rémunérations, a constaté le niveau d'atteinte des conditions de performance du plan, lequel ressort globalement à 98,48 % pour le Directeur Général, à 98,18 % pour les membres du comité exécutif et à 97,87 % pour les autres attributaires, avec dans cet ensemble l'atteinte : ◼à 117,4 % de la condition liée au ROC, correspondant à une part d'attribution de 93,9 % liée à cette cond…

**Note** : Ambiguïté réelle : plusieurs sociétés du corpus publient le résultat d'un plan d'actions de performance attribué en 2023.

Validation : ☐ conforme ☐ à corriger

### t-saf-16 · ambiguë · moyen

**Question** : Quel est le montant total des provisions à la clôture 2025, et quelle en est la part non courante ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour Safran : 2 899 M€ de provisions au 31 décembre 2025, dont 1 687 M€ non courantes (1 212 M€ courantes).

**Page de départ tirée** : 239 · **pages de preuve** : 203, 239

**Faits clés**

1. [R] Total des provisions au 31/12/2025 : **2 899 M€** — 31/12/2025 ; Safran consolidé (p. 239)
   > p. 239 : PROVISIONS  ·  3 008  ·  985  ·  (648)  ·  (17)  ·  (469)  ·  97  ·  (57)  ·  2 899
2. [R] Provisions non courantes au 31/12/2025 : **1 687 M€** — 31/12/2025 ; Safran consolidé (p. 239 ; aussi p. 203)
   > p. 239 : non courant  ·  1 835  ·  1 687

**Note** : Ambiguïté réelle : chaque société publie un total de provisions.

Validation : ☐ conforme ☐ à corriger

### t-saf-17 · sans réponse · difficile · proche d'un sujet traité

**Question** : Quel taux de livraison à l'heure à ses clients Safran a-t-il atteint en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « COTD », « On-Time », « taux de ponctualité », « livraisons à l'heure » dans le document Safran : la démarche « Back to COTD » est décrite (p. 64) sans aucun taux.

Validation : ☐ conforme ☐ à corriger

### t-saf-18 · sans réponse · moyen

**Question** : Quel taux de rebut les ateliers de Safran enregistrent-ils sur les pièces de trains d'atterrissage ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « rebut » dans le document Safran : une seule occurrence (p. 33, moteurs mis au rebut), aucun taux de rebut industriel.

Validation : ☐ conforme ☐ à corriger

### t-saf-19 · sans réponse · moyen

**Question** : Combien de mégawattheures d'électricité le site Safran de Villaroche a-t-il consommés en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « Villaroche » associé à MWh/GWh/électricité dans le document Safran : aucune consommation par site.

Validation : ☐ conforme ☐ à corriger

### t-saf-20 · sans réponse · facile

**Question** : Combien de visiteurs le musée aéronautique de Safran a-t-il accueillis en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « musée » dans le document Safran : aucune occurrence.

Validation : ☐ conforme ☐ à corriger

## Schneider Electric (`data/pdfs/schneider_2025.pdf`)

### t-sch-01 · factuelle · facile

**Question** : Chez Schneider Electric, qui doit supporter les frais qu'un travailleur a dû engager pour obtenir son emploi ?

**Comportement attendu** : répondre

**Réponse attendue** : L'employeur : selon le programme de Travail décent, ces frais doivent lui être remboursés par l'employeur.

**Page de départ tirée** : 231 · **pages de preuve** : 231

**Faits clés**

1. [R] Les frais engagés par le travailleur pour obtenir un emploi doivent être remboursés par l'employeur — 2025 ; programme de Travail décent (p. 231)
   > p. 231 : En cas de dépenses encourues par le travailleur pour obtenir un emploi, celles-ci doivent être remboursées par l'employeur.

Validation : ☐ conforme ☐ à corriger

### t-sch-02 · factuelle · moyen

**Question** : Quelle note de cybersécurité Schneider Electric avait-il atteinte à la fin de 2025, et sur quel maximum ?

**Comportement attendu** : répondre

**Réponse attendue** : 800 points en fin d'année 2025 sur un maximum de 900 (798 en moyenne sur 2025, contre un score de référence de 520 en janvier 2018).

**Page de départ tirée** : 259 · **pages de preuve** : 259

**Faits clés**

1. [R] Score de cybersécurité en fin d'année 2025 : **800 points** — fin 2025 ; SSE #16, groupe (p. 259)
   > p. 259 : SSE #16 : Par rapport au score de référence de 520 établi en janvier 2018, Schneider Electric a obtenu un score avancé avec une moyenne de 798 pour 2025 et un score de 800 en fin d'année (900 étant le score maximal possible).
2. [R] Score maximal possible : **900 points** — 2025 ; échelle de notation (p. 259)
   > p. 259 : SSE #16 : Par rapport au score de référence de 520 établi en janvier 2018, Schneider Electric a obtenu un score avancé avec une moyenne de 798 pour 2025 et un score de 800 en fin d'année (900 étant le score maximal possible).
3. [o] Score moyen sur 2025 : **798 points** — 2025 ; SSE #16 (p. 259)
   > p. 259 : SSE #16 : Par rapport au score de référence de 520 établi en janvier 2018, Schneider Electric a obtenu un score avancé avec une moyenne de 798 pour 2025 et un score de 800 en fin d'année (900 étant le score maximal possible).

Validation : ☐ conforme ☐ à corriger

### t-sch-03 · factuelle · facile

**Question** : Depuis combien d'années de suite Schneider Electric occupe-t-il la première place du Supply Chain Top 25 de Gartner ?

**Comportement attendu** : répondre

**Réponse attendue** : Depuis trois années consécutives en 2025 (et depuis six ans en tête du classement Europe Top 15).

**Page de départ tirée** : 98 · **pages de preuve** : 27, 98

**Faits clés**

1. [R] Première place du Gartner Supply Chain Top 25 en 2025 pour la troisième année consécutive — 2025 ; Groupe (p. 98 ; aussi p. 27)
   > p. 98 : Chaîne d'approvisionnement Les 25 meilleures chaînes d'approvisionnement 2025 selon Gartner Schneider Electric s'est classé 1ère en 2025 dans le classement Gartner Supply Chain Top 25 pour la troisième année consécutive, et 1ère du classement Europe Top 15 pour la sixième année consécutive pour son exemplarité dans la gestion de sa chaîne de valeur.
2. [o] Première place du classement Europe Top 15 pour la sixième année consécutive — 2025 ; Groupe (p. 98)
   > p. 98 : …e d'approvisionnement Les 25 meilleures chaînes d'approvisionnement 2025 selon Gartner Schneider Electric s'est classé 1ère en 2025 dans le classement Gartner Supply Chain Top 25 pour la troisième année consécutive, et 1ère du classement Europe Top 15 pour la sixième année consécutive pour son exemplarité dans la gestion de sa chaîne de valeur.

Validation : ☐ conforme ☐ à corriger

### t-sch-04 · lecture de tableau · moyen

**Question** : Quel comité du Conseil de Schneider Electric affichait à la fois la participation et l'indépendance les plus faibles en 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Le comité Digital : 91 % de participation et 75 % d'indépendance (7 réunions).

**Page de départ tirée** : 407 · **pages de preuve** : 28, 407, 441

**Faits clés**

1. [R] Il s'agit du comité Digital — 2025 ; comités du Conseil d'administration (p. 407 ; aussi p. 28)
   > p. 407 : Comités du Conseil d'administration Comité d'Audit & des Risques Comité Gouvernance, Nominations & Développement durable Comité Capital humain & Rémunérations Comité Investissement Comité Digital 7 réunions∗∗∗∗ 96 % de participation 100 % d'indépendance∗ 8 réunions∗∗∗∗ 98 % de participation 83 % d'indépendance∗ 4 réunions∗∗∗∗ 100 % de participation 100 % d'indépendance∗ 5 réunions 100 % de participation 80 % d'indépendance∗ 7 réunions∗∗∗∗ 91 % de part…
2. [R] Taux de participation du comité Digital : **91 %** — 2025 ; comité Digital (p. 407 ; aussi p. 28, 441)
   > p. 407 : 96 %  ·  98 %  ·  100 %  ·  100 %  ·  91 %
3. [R] Taux d'indépendance du comité Digital : **75 %** — 2025 ; comité Digital (p. 407 ; aussi p. 28, 441)
   > p. 407 : 100 %  ·  83 %  ·  100 %  ·  80 %  ·  75 %

**Note** : Infographie à cinq colonnes, à lire visuellement.

Validation : ☐ conforme ☐ à corriger

### t-sch-05 · lecture de tableau · moyen

**Question** : En septembre 2025, Jean-Pascal Tricoire a fait un apport d'actions Schneider Electric : combien d'actions, à quel prix unitaire et pour quel montant ?

**Comportement attendu** : répondre

**Réponse attendue** : 760 822 actions, à 232,45 € l'unité, soit 176 853 073,90 € (apport à la société Zouba Limited, qui lui est liée).

**Page de départ tirée** : 428 · **pages de preuve** : 428

**Faits clés**

1. [R] Nombre d'actions apportées : **760 822 actions** — 24/09/2025 ; Jean-Pascal Tricoire (p. 428)
   > p. 428 : Jean-Pascal Tricoire  ·  24/09/2025  ·  Apport  ·  Actions ordinaires  ·  760 822  ·  232,45 €  ·  176 853 073,90 €
2. [R] Prix unitaire : **232,45 €** — 24/09/2025 ; apport (p. 428)
   > p. 428 : Jean-Pascal Tricoire  ·  24/09/2025  ·  Apport  ·  Actions ordinaires  ·  760 822  ·  232,45 €  ·  176 853 073,90 €
3. [R] Montant de l'opération : **176 853 073,90 €** — 24/09/2025 ; apport (p. 428)
   > p. 428 : Jean-Pascal Tricoire  ·  24/09/2025  ·  Apport  ·  Actions ordinaires  ·  760 822  ·  232,45 €  ·  176 853 073,90 €

**Note** : Le même tableau contient une cession de 56 935 actions le même jour : ne pas confondre.

Validation : ☐ conforme ☐ à corriger

### t-sch-06 · lecture de tableau · moyen

**Question** : Quelle est la durée de vie moyenne estimée des variateurs de vitesse de Schneider Electric, comparée à celle de ses enveloppes universelles ?

**Comportement attendu** : répondre

**Réponse attendue** : 10 ans pour les systèmes de variation de vitesse (Speed Drives Systems), contre 20 ans pour les enveloppes universelles (Universal Enclosures).

**Page de départ tirée** : 175 · **pages de preuve** : 174, 175

**Faits clés**

1. [R] Durée de vie moyenne des Speed Drives Systems : **10 années** — 2025 ; groupe de produits (p. 175 ; aussi p. 174)
   > p. 175 : …NT DUR ABLE C H 3 C H 4 C H 5 C H 6 C H 7 C H 8 C H 9 Groupe de produits Durabilité moyenne des produits du groupe de produits en années Remote Operations 10 Home & Distribution Specialists 16 Home & Distribution Core Wiring Devices 19 Universal Enclosures 20 Speed Drives Systems 10 Industry Service 14 Automation Transfer Switch 12 Process Automation Solutions 11 La variation avec 2024 est principalement due à l'expansion du périmètre en termes de références commerciales, avec une couverture d'environ 130 000 références en 2025 contre en…
2. [R] Durée de vie moyenne des Universal Enclosures : **20 années** — 2025 ; groupe de produits (p. 175)
   > p. 175 : …C H 1 CH2 – DÉVELOPPEMENT DUR ABLE C H 3 C H 4 C H 5 C H 6 C H 7 C H 8 C H 9 Groupe de produits Durabilité moyenne des produits du groupe de produits en années Remote Operations 10 Home & Distribution Specialists 16 Home & Distribution Core Wiring Devices 19 Universal Enclosures 20 Speed Drives Systems 10 Industry Service 14 Automation Transfer Switch 12 Process Automation Solutions 11 La variation avec 2024 est principalement due à l'expansion du périmètre en termes de références commerciales, avec une couverture d'environ 130 000 réfé…

Validation : ☐ conforme ☐ à corriger

### t-sch-07 · compréhension contextuelle · moyen

**Question** : Comment Schneider Electric organise-t-il le dialogue avec les représentants du personnel à l'échelle européenne ?

**Comportement attendu** : répondre

**Réponse attendue** : Au travers du Comité d'entreprise européen (CEE), présidé par un Vice-Président Senior RH Europe : une réunion plénière annuelle et, selon les cas, des réunions trimestrielles avec le Bureau ; le Directeur général et la DRH du Groupe rencontrent chaque année en personne ses membres ; les règles d'information, de consultation et de participation sont fixées par un accord signé en 2014.

**Page de départ tirée** : 195 · **pages de preuve** : 195

**Faits clés**

1. [R] Le dialogue passe par le Comité d'entreprise européen — 2025 ; Europe (p. 195)
   > p. 195 : À titre d'exemple, le Directeur général du Groupe et la Directrice générale des Ressources Humaines rencontrent chaque année en personne les membres du Comité d'entreprise européen (CEE), qui est présidé par un Vice-Président Senior RH en charge de l'Europe (qui représente la plus grande organisation de Schneider Electric en termes d'effectifs), ce qui illustre la mobilisation de Schneider Electric en faveur de ce dialogue participatif.
2. [R] Une réunion plénière annuelle et des réunions trimestrielles avec le Bureau — 2025 ; CEE (p. 195)
   > p. 195 : …onomique européen, en plus du Royaume-Uni et de la Suisse), ainsi que les différentes fonctions de ses membres (Président, Bureau, Secrétaire, membres pléniers) et la fréquence des réunions, à savoir une réunion annuelle avec les membres pléniers, en plus des réunions trimestrielles avec le Bureau, selon le cas.
3. [o] Le Directeur général et la DRH rencontrent chaque année en personne les membres du CEE — 2025 ; Direction générale (p. 195)
   > p. 195 : À titre d'exemple, le Directeur général du Groupe et la Directrice générale des Ressources Humaines rencontrent chaque année en personne les membres du Comité d'entreprise européen (CEE), qui est présidé par un Vice-Président Senior RH en charge de l'Europe (qui représente la plus grande organisation de Schneider Electric en termes d'effectifs), ce qui illustre la mobilisation de Schn…
4. [o] Un accord signé en 2014 définit les règles d'information, de consultation et de participation — depuis 2014 ; Europe (p. 195)
   > p. 195 : Sur les sujets transnationaux, l'engagement auprès des représentants du personnel des pays européens est décrit dans l'accord signé en 2014, qui définit les règles d'engagement concernant l'information, la consultation et la participation des employés et représentants du personnel de Schneider Electric en Europe.

Validation : ☐ conforme ☐ à corriger

### t-sch-08 · compréhension contextuelle · difficile

**Question** : Sur quoi repose le taux de contenu recyclable que Schneider Electric annonce pour ses emballages ?

**Comportement attendu** : répondre

**Réponse attendue** : Sur l'engagement SSI #5 relatif au carton recyclé : des évaluations internes confirment le passage du carton vierge au carton recyclé, avec au moins 70 % de carton recyclé, d'où un taux de 70 % de contenu recyclable dans les emballages.

**Page de départ tirée** : 265 · **pages de preuve** : 265

**Faits clés**

1. [R] La référence est l'engagement SSI #5 sur le carton recyclé des emballages primaires et secondaires — 2025 ; emballages (p. 265)
   > p. 265 : Concernant les emballages, l'engagement du SSI #5 de Schneider Electric, qui porte sur l'utilisation de carton recyclé pour les emballages primaires et secondaires, sert de référence.
2. [R] Des évaluations internes confirment la transition du carton vierge au carton recyclé — 2025 ; emballages (p. 265)
   > p. 265 : En particulier, des évaluations internes confirment une transition réussie du carton vierge vers le carton recyclé, avec un taux minimum de 70 % de carton recyclé.
3. [R] Part minimale de carton recyclé, reprise comme contenu recyclable : **70 %** — 2025 ; emballages (p. 265)
   > p. 265 : En particulier, des évaluations internes confirment une transition réussie du carton vierge vers le carton recyclé, avec un taux minimum de 70 % de carton recyclé.

Validation : ☐ conforme ☐ à corriger

### t-sch-09 · compréhension contextuelle · difficile · **à regarder**

**Question** : L'augmentation de capital réservée aux salariés de certaines filiales étrangères de Schneider vient-elle s'ajouter au plafond prévu pour le plan d'épargne d'entreprise ?

**Comportement attendu** : répondre

**Réponse attendue** : Non : limitée à 1 % du capital, elle s'impute sur le plafond de la 19e résolution (2 % du capital), réservée aux adhérents d'un plan d'épargne d'entreprise.

**Page de départ tirée** : 619 · **pages de preuve** : 618, 619, 625

**Faits clés**

1. [R] Le plafond de cette résolution s'impute sur celui de la 19e résolution : il ne s'y ajoute pas — AG 2026 ; 20e résolution (p. 619 ; aussi p. 618, 625)
   > p. 619 : …ions ordinaires ou de valeurs mobilières donnant accès au capital de la Société par tous moyens, immédiatement ou à terme, une telle émission étant réservée aux personnes répondant aux caractéristiques de la catégorie définie ci-dessous, étant précisé que (i) ce plafond s'imputera sur les limites fixées à la 19ème résolution de la présente Assemblée générale, et (ii) la présente délégation ne pourra être utilisée qu'à compter du 4 novembre 2026 ; 619 se.com Schneider Electric I N F O R M A T I O N S A C T I O N N A I R E S
2. [R] Plafond propre à la catégorie étrangère : **1 %** — AG 2026 ; % du capital (p. 619 ; aussi p. 618, 625)
   > p. 619 : …onformément aux dispositions législatives et réglementaires applicables, les pouvoirs nécessaires à l'effet d'augmenter, en une ou plusieurs fois, aux époques qu'il fixera et dans les proportions qu'il appréciera, le capital social dans la limite d'un montant maximal de 1 % du capital à la date de la présente Assemblée générale, par l'émission d'actions ordinaires ou de valeurs mobilières donnant accès au capital de la Société par tous moyens, immédiatement ou à terme, une telle émission étant réservée aux personnes répondant aux caractéri…
3. [R] Plafond de la 19e résolution (plan d'épargne d'entreprise) : **2 %** — AG 2026 ; % du capital (p. 619 ; aussi p. 618)
   > p. 619 : …an d'épargne d'entreprise de la Société et des entreprises françaises ou étrangères liées à la Société, dans les conditions de l'article L. 225-180 du Code de commerce et de l'article L. 3344-1 du Code du travail, à concurrence d'un montant nominal maximal de 2 % du capital au jour de la présente Assemblée générale, l'émission de titres pouvant être réalisée par versement en numéraire ou par l'incorporation au capital de réserves, bénéfices ou primes en cas d'attribution gratuite d'actions ou autres titres donnant accès au capit…

**Note** : Texte de projets de résolutions soumis à l'Assemblée générale 2026. Incohérence du PDF : le rapport des commissaires aux comptes (p. 625) attribue le plafond de 2 % à la 20e résolution, les p. 618-619 à la 19e.

**Incertitude** : Le PDF se contredit sur le numéro de la résolution qui porte le plafond de 2 % : la 19e aux p. 618-619 (retenue), la 20e dans le rapport des commissaires aux comptes (p. 625).

Validation : ☐ conforme ☐ à corriger

### t-sch-10 · multi-hop · difficile

**Question** : Si les émissions des scopes 1 et 2 de Schneider Electric restaient en 2028 à leur niveau de 2025, le critère carbone correspondant du plan d'actions de performance 2026 du Directeur général serait-il acquis, et quelle baisse faudrait-il pour l'obtenir en totalité ?

**Comportement attendu** : répondre

**Réponse attendue** : Non : avec 124 157 tCO2e en 2025, on est au-dessus du seuil minimal de 94 500 t (aucune acquisition). Pour l'acquisition totale il faut descendre à 90 000 t, soit 34 157 t de moins (environ 27,5 %).

**Page de départ tirée** : 479 · **pages de preuve** : 345, 479, 480

**Faits clés**

1. [R] Émissions scopes 1 et 2 (market-based) en 2025 : **124 157 tCO2e** — 2025 ; Groupe (p. 345)
   > p. 345 : 305-1,  ·  Émissions de GES totales des Scopes 1 et 2  ·  tCO2e  ·  124 157  ·  143 708  ·  202 232  ·  229 177
2. [R] Seuil au-delà duquel aucune acquisition : **94 500 tCO2e** — exercice 2028 ; plan 2026 (p. 479 ; aussi p. 480)
   > p. 479 : …l'acquisition dépendra d'un nombre absolu de tonnes d'émissions de CO2 (budget carbone) que le Groupe devra atteindre pour ses émissions des Scopes 1 et 2 pour l'exercice 2028 (la dernière année avant l'acquisition en mars 2029) avec (i) un objectif minimum (94 500 tonnes d'émissions de CO2) en-deçà duquel aucune acquisition n'aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d'émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce critère ; et (iii) une acquisition liné…
3. [R] Cible pour l'acquisition totale : **90 000 tCO2e** — exercice 2028 ; plan 2026 (p. 479 ; aussi p. 480)
   > p. 479 : …r ses émissions des Scopes 1 et 2 pour l'exercice 2028 (la dernière année avant l'acquisition en mars 2029) avec (i) un objectif minimum (94 500 tonnes d'émissions de CO2) en-deçà duquel aucune acquisition n'aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d'émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce critère ; et (iii) une acquisition linéaire si les réalisations effectives se situent entre ces deux objectifs.
4. [R] Réduction nécessaire par rapport à 2025 pour atteindre la cible : calcul `a - b` = **34 157 tCO2e** (tolérance ±1) ; a = 124 157 tCO2e (émissions 2025, 2025) ; b = 90 000 tCO2e (cible 2028, 2028) — 2025-2028 ; scopes 1 et 2 (p. 345, 479 ; aussi p. 480)
   > p. 345 : 305-1,  ·  Émissions de GES totales des Scopes 1 et 2  ·  tCO2e  ·  124 157  ·  143 708  ·  202 232  ·  229 177
   > p. 479 : …r ses émissions des Scopes 1 et 2 pour l'exercice 2028 (la dernière année avant l'acquisition en mars 2029) avec (i) un objectif minimum (94 500 tonnes d'émissions de CO2) en-deçà duquel aucune acquisition n'aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d'émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce critère ; et (iii) une acquisition linéaire si les réalisations effectives se situent entre ces deux objectifs.
5. [o] Cette réduction en pourcentage des émissions 2025 : calcul `(a - b) / a * 100` = **27,5 %** (tolérance ±0.5) ; a = 124 157 tCO2e (émissions 2025, 2025) ; b = 90 000 tCO2e (cible 2028, 2028) — 2025-2028 ; scopes 1 et 2 (p. 345, 479 ; aussi p. 480)
   > p. 345 : 305-1,  ·  Émissions de GES totales des Scopes 1 et 2  ·  tCO2e  ·  124 157  ·  143 708  ·  202 232  ·  229 177
   > p. 479 : …r ses émissions des Scopes 1 et 2 pour l'exercice 2028 (la dernière année avant l'acquisition en mars 2029) avec (i) un objectif minimum (94 500 tonnes d'émissions de CO2) en-deçà duquel aucune acquisition n'aura lieu pour ce critère ; (ii) un objectif cible (90 000 tonnes d'émissions de CO2) que le Groupe devra atteindre pour acquérir toutes les actions en vertu de ce critère ; et (iii) une acquisition linéaire si les réalisations effectives se situent entre ces deux objectifs.

**Note** : Ne pas confondre avec le plan 2025 (seuils 105 000 / 100 000 t, p. 463). Émissions 2025 cohérentes avec p. 152 (100 309 + 23 849).

Validation : ☐ conforme ☐ à corriger

### t-sch-11 · multi-hop · difficile

**Question** : Quelles conditions un site de Schneider Electric doit-il remplir pour être labellisé « Du déchet vers la Ressource », et le Groupe a-t-il atteint en 2025 le nombre de sites visé ?

**Comportement attendu** : répondre

**Réponse attendue** : Valoriser plus de 99 % en masse de ses déchets non dangereux, avec moins de 10 % en valorisation énergétique, et traiter à 100 % de façon appropriée les déchets dangereux. L'objectif de 200 sites n'est pas atteint : 176 sites en 2025.

**Page de départ tirée** : 322 · **pages de preuve** : 148, 173, 322, 343

**Faits clés**

1. [R] Part minimale de déchets non dangereux valorisés : **99 %** — 2025 ; critère du label (en masse) (p. 322 ; aussi p. 173)
   > p. 322 : SSE #9 : 200 sites labellisés « Du déchet vers la Ressource » Un site obtient le label « Du déchet vers la Ressource » s'il valorise plus de 99 % (en masse) de ses déchets non dangereux tout en utilisant des solutions de valorisation énergétique pour moins de 10 % de ses déchets non dangereux.
2. [R] Part maximale de valorisation énergétique : **10 %** — 2025 ; déchets non dangereux (p. 322 ; aussi p. 173)
   > p. 322 : SSE #9 : 200 sites labellisés « Du déchet vers la Ressource » Un site obtient le label « Du déchet vers la Ressource » s'il valorise plus de 99 % (en masse) de ses déchets non dangereux tout en utilisant des solutions de valorisation énergétique pour moins de 10 % de ses déchets non dangereux.
3. [o] Les déchets dangereux doivent faire l'objet à 100 % d'un traitement approprié — 2025 ; site générant des déchets dangereux (p. 322)
   > p. 322 : En outre, si un site génère des déchets dangereux, il doit assurer à 100% un traitement et une gestion appropriés de ces déchets.
4. [R] Objectif de sites labellisés : **200 sites** — 2021-2025 ; SSE #9 (p. 148)
   > p. 148 : SSE #9 Sites valorisant les déchets Atteindre 200 sites labellisés « Du déchet vers la Ressource » SSE #10 Consommation de ressource primaire évitée Eviter 420 000 tonnes de consommation de ressources primaires grâce aux programmes de « récupération en fin de vie » des produits Vers l'objectif « Prêt pour Net-Zéro…
5. [R] Sites labellisés en 2025 : **176 sites** — 2025 ; SSE #9 (p. 343)
   > p. 343 : SSE #9 – Nombre de sites labelisés « Du déchet  ·  #  ·  176  ·  135  ·  137  ·  127

**Note** : Critères p. 322, objectif p. 148, réalisation p. 343 (aussi p. 88 et 149).

Validation : ☐ conforme ☐ à corriger

### t-sch-12 · multi-hop · difficile

**Question** : Qui a pris la relève de Xiaoyun Ma comme administratrice représentant les salariés actionnaires de Schneider Electric, combien d'actions du Groupe détient cette personne et jusqu'à quand court son mandat ?

**Comportement attendu** : répondre

**Réponse attendue** : Laura (Xiaohong) Ding, nommée en 2025 : elle détient 2 061 actions Schneider Electric et son mandat expire en 2029.

**Page de départ tirée** : 418 · **pages de preuve** : 408, 412, 418, 428

**Faits clés**

1. [R] Xiaoyun Ma a cessé ses fonctions le 7 mai 2025 ; la représentante des salariés actionnaires est désormais Laura Ding — 2025 ; Conseil d'administration (p. 418, 412)
   > p. 418 : Chapitre 4 – Rapport sur le gouvernement d'entreprise 4.1 Rapport sur le gouvernement d'entreprise Administrateurs ayant quitté le Conseil d'administration au cours de l'exercice 2025 (suite) Xiaoyun Ma Administratrice représentant les salariés actionnaires jusqu'au 7 mai 2025 Âge : 62 ans Nationalité : chinoise Expérience et expertise Xiaoyun Ma, ancienne administratrice représentant les salariés actionnaires, est Directrice financière des Opérations Chine & Asie de l'Est, en charge des finances, de la simplification de l'organisa…
   > p. 412 : …ilding, 89 East Yunling Road, Shanghai, Chine 2 061(1) actions Schneider Electric SE Comités du Conseil d'administration Taux de participation : Réunions du Conseil d'administration 100 % Réunions de comité 100 % Expérience et expertise Xiaohong (Laura) Ding, actuellement administratrice représentant les salariés actionnaires, est Vice-Présidente Senior des Automatismes Industriels Chine pour les opérations Chine & Asie de l'Est de Schneider Electric.
2. [R] Actions Schneider Electric détenues par Laura Ding : **2061 actions** — 2025 ; Laura Ding (p. 412, 428 ; aussi p. 408)
   > p. 412 : …treprise Laura Ding Vice-Présidente Senior, Automatismes Industriels Chine, Opérations Chine & Asie de l'Est de Schneider Electric Âge : 45 ans Nationalité : chinoise Adresse professionnelle : 8F Changfeng Int'l Building, 89 East Yunling Road, Shanghai, Chine 2 061(1) actions Schneider Electric SE Comités du Conseil d'administration Taux de participation : Réunions du Conseil d'administration 100 % Réunions de comité 100 % Expérience et expertise Xiaohong (Laura) Ding, actuellement administratrice représentant les salar…
3. [R] Son mandat, débuté en 2025, expire en 2029 — 2025-2029 ; Laura Ding (p. 412 ; aussi p. 408)
   > p. 412 : Durée du mandat Première nomination : 2025 Échéance du mandat : 2029 Mandats externes actuels Autres mandats au sein du Groupe Schneider Electric : Présidente de Proface China International Trading (Shanghai) Co., Ltd. (Chine), Beijing Leader Harvest Electric Technologies Co., Ltd. (Chine) et Shanghai Foxboro Co., Ltd. (Chine)…

Validation : ☐ conforme ☐ à corriger

### t-sch-13 · société implicite · moyen

**Question** : Dans le groupe dont la ligne d'alerte interne s'appelle « Trust Line », sous quel délai faut-il signaler un incident ou quasi-incident lié à la sécurité d'un produit ?

**Comportement attendu** : répondre

**Réponse attendue** : Sous 24 heures, en tant que problème de sécurité des offres (OSI).

**Page de départ tirée** : 241 · **pages de preuve** : 241

**Faits clés**

1. [R] Délai maximal de signalement : **24 heures** — 2025 ; Schneider Electric, problèmes de sécurité des offres (OSI) (p. 241)
   > p. 241 : Tout incident, ou quasi-incident, entraînant des dommages aux biens ou corporels potentiellement liés à une offre de Schneider Electric doit être signalé comme un problème de sécurité des offres (OSI) sous 24 heures.

**Note** : Indice : « Trust Line » n'apparaît que dans le document Schneider Electric.

Validation : ☐ conforme ☐ à corriger

### t-sch-14 · société implicite · difficile

**Question** : Qu'a appris le projet pilote de traçabilité mené au titre du « programme d'Excellence sociale » sur la possibilité de cartographier les fournisseurs au-delà du premier rang ?

**Comportement attendu** : répondre

**Réponse attendue** : Sur plus de 100 fournisseurs contactés, seuls 30 % avaient répondu correctement après six mois : cartographier au-delà du rang 1 reste difficile (chronophage, gourmand en ressources, données de qualité inégale).

**Page de départ tirée** : 232 · **pages de preuve** : 232

**Faits clés**

1. [R] Part des fournisseurs ayant répondu correctement après six mois : **30 %** — 2025 ; Schneider Electric, plus de 100 fournisseurs contactés (p. 232)
   > p. 232 : Sur un périmètre de plus de 100 fournisseurs contactés et après six mois, seulement 30 % des fournisseurs ont répondu correctement aux exigences en matière de droits humains et d'informations sur leurs fournisseurs.
2. [R] La cartographie au-delà du niveau 1 reste difficile — 2025 ; chaîne d'approvisionnement (p. 232)
   > p. 232 : Ce projet pilote a ainsi révélé que la cartographie des fournisseurs au-delà du niveau 1 reste difficile à ce jour, car elle est chronophage, mobilise des ressources importantes et repose sur des données de qualité inégale à mesure que l'on étend la couverture de la chaîne d'approvisionnement.
3. [o] Elle est chronophage, mobilise des ressources et repose sur des données de qualité inégale — 2025 ; projet pilote (p. 232)
   > p. 232 : Ce projet pilote a ainsi révélé que la cartographie des fournisseurs au-delà du niveau 1 reste difficile à ce jour, car elle est chronophage, mobilise des ressources importantes et repose sur des données de qualité inégale à mesure que l'on étend la couverture de la chaîne d'approvisionnement.

**Note** : Indice : le « programme d'Excellence sociale » est propre à Schneider Electric.

Validation : ☐ conforme ☐ à corriger

### t-sch-15 · ambiguë · moyen

**Question** : Quelles améliorations les administrateurs ont-ils recommandées à l'issue de l'évaluation 2025 du Conseil ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour Schneider Electric : renforcer les compétences en logiciels, intelligence artificielle et technologies, et rendre les informations préparatoires plus sélectives et synthétiques, avec un résumé.

**Page de départ tirée** : 434 · **pages de preuve** : 434

**Faits clés**

1. [R] Renforcer les compétences dans les logiciels, l'intelligence artificielle et les technologies — 2025 ; Schneider Electric, Conseil d'administration (p. 434)
   > p. 434 : L'éventail des compétences apportées au Conseil pourrait être renforcé dans les domaines des logiciels, de l'intelligence artificielle et des technologies ;
2. [R] Rendre les informations avant réunion plus sélectives et synthétiques, avec un résumé — 2025 ; Schneider Electric, Conseil d'administration (p. 434)
   > p. 434 : Les informations fournies avant les réunions du Conseil pourraient être plus sélectives et synthétiques, et inclure un résumé. 4.1.2.5 Information et formation du Conseil d'administration et de ses membres Information des administrateurs Pour assurer une information correcte du Conseil d'administration, Schneider Electric SE s'impose les règles suivantes : les…

**Note** : Ambiguïté réelle : chaque société du corpus décrit une évaluation de son Conseil.

Validation : ☐ conforme ☐ à corriger

### t-sch-16 · ambiguë · difficile

**Question** : Dans un scénario de réchauffement inférieur à 2 °C, quels sont les principaux risques de transition identifiés ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour Schneider Electric (scénario NGFS, fondé sur SSP1-2.6) : politiques publiques, responsabilités juridiques et atteintes à la réputation ; les risques technologiques et de marché restent faibles.

**Page de départ tirée** : 134 · **pages de preuve** : 134

**Faits clés**

1. [R] Les principaux risques de transition sont les politiques publiques, les responsabilités juridiques et la réputation — 2025 ; Schneider Electric, scénario NGFS < 2 °C (p. 134)
   > p. 134 : Selon l'évaluation des risques climatiques de Schneider Electric, dans le cadre du scénario « Réchauffement inférieur à 2 °C » du NGFS (basé sur le scénario SSP1-2.6), les politiques publiques, les responsabilités juridiques et les atteintes à la réputation constituent les principaux risques de transition, tandis que les risques associés aux évolutions technologiques et aux évolutions du marché restent faibles à ce stade.
2. [o] Les risques technologiques et de marché restent faibles à ce stade — 2025 ; Schneider Electric (p. 134)
   > p. 134 : …du scénario « Réchauffement inférieur à 2 °C » du NGFS (basé sur le scénario SSP1-2.6), les politiques publiques, les responsabilités juridiques et les atteintes à la réputation constituent les principaux risques de transition, tandis que les risques associés aux évolutions technologiques et aux évolutions du marché restent faibles à ce stade.

**Note** : Ambiguïté réelle : les cinq sociétés analysent des scénarios climatiques.

Validation : ☐ conforme ☐ à corriger

### t-sch-17 · sans réponse · moyen · proche d'un sujet traité

**Question** : Combien coûte en moyenne à Schneider Electric un audit sur site chez un fournisseur ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « audit » associé à « coût », « budget » ou « dépense » dans le document Schneider : aucune occurrence. Les p. 227-228 décrivent le programme (222 audits sur site en 2025, plus de 1 700 non-conformités, quatre relations interrompues), sans coût.

Validation : ☐ conforme ☐ à corriger

### t-sch-18 · sans réponse · moyen

**Question** : En combien de jours en moyenne un disjoncteur Schneider Electric est-il livré à un client en Europe ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « délai de livraison » (jours, semaines) dans le document Schneider : seule une mention générale de « délais de livraison fiables » (p. 12).

Validation : ☐ conforme ☐ à corriger

### t-sch-19 · sans réponse · moyen

**Question** : Quel tarif annuel moyen Schneider Electric applique-t-il à un contrat de maintenance EcoCare ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « EcoCare » associé à un montant, un prix ou un tarif dans le document Schneider : le service est mentionné sans aucun prix.

Validation : ☐ conforme ☐ à corriger

### t-sch-20 · sans réponse · moyen

**Question** : Quel est le taux de panne des onduleurs APC de Schneider Electric au cours de leur première année ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « taux de panne / de défaillance » dans le document Schneider : aucune occurrence.

Validation : ☐ conforme ☐ à corriger

## TotalEnergies (`data/pdfs/totalenergies_2025.pdf`)

### t-tte-01 · factuelle · facile

**Question** : Quel plafond annuel de rémunération des administrateurs TotalEnergies applique-t-elle depuis la révision de 2025, et quel était le précédent ?

**Comportement attendu** : répondre

**Réponse attendue** : 2 150 000 € par an, contre 1 950 000 € auparavant.

**Page de départ tirée** : 235 · **pages de preuve** : 235

**Faits clés**

1. [R] Enveloppe annuelle maximale révisée en 2025 : **2 150 000 €** — à compter de 2025 ; rémunération des administrateurs (p. 235)
   > p. 235 : – une partie fixe annuelle supplémentaire∗ de 30 000 euros (au-delà des  ·  globale  ·  annuelle  ·  maximale  ·  de  ·  2  ·  150  ·  000  ·  euros  ·  approuvée
2. [R] Enveloppe précédente : **1 950 000 €** — avant 2025 ; rémunération des administrateurs (p. 235)
   > p. 235 : L'enveloppe globale maximum annuelle a été révisée en 2025 pour la porter de 1 950 000 euros à 2 150 000 euros.

Validation : ☐ conforme ☐ à corriger

### t-tte-02 · factuelle · facile

**Question** : Dans combien de pays TotalEnergies est-elle présente, et avec combien de collaborateurs environ ?

**Comportement attendu** : répondre

**Réponse attendue** : Environ 120 pays, avec plus de 100 000 collaborateurs.

**Page de départ tirée** : 302 · **pages de preuve** : 6, 13, 131, 150, 154, 290, 302, 308, 373, 412

**Faits clés**

1. [R] Nombre approximatif de pays : **120 pays** — 2025 ; Compagnie (p. 302 ; aussi p. 6, 13, 131, 150, 154, 290, 373, 412)
   > p. 302 : Présente dans environ 120 pays, TotalEnergies inscrit le développement durable au cœur de sa stratégie, de ses projets et de ses opérations.
2. [R] Nombre de collaborateurs (seuil dépassé) : **100 000 collaborateurs** — 2025 ; Compagnie (p. 302 ; aussi p. 6, 308, 373)
   > p. 302 : Avec ses plus de 100 000 collaborateurs, la mission de TotalEnergies est de fournir au plus grand nombre une énergie plus abordable, plus disponible et plus durable.

Validation : ☐ conforme ☐ à corriger

### t-tte-03 · factuelle · moyen

**Question** : Dans quelle section de son rapport de durabilité TotalEnergies traite-t-elle des pratiques de paiement ?

**Comportement attendu** : répondre

**Réponse attendue** : À la section 5.2.4.4 (exigence de publication G1-6, « Pratiques en matière de paiement »).

**Page de départ tirée** : 328 · **pages de preuve** : 328, 414

**Faits clés**

1. [R] Les pratiques de paiement (G1-6) sont traitées à la section 5.2.4.4 — 2025 ; rapport de durabilité (p. 328 ; aussi p. 414)
   > p. 328 : …ntreprise 5.2.4.1 G1-2 — Gestion des relations avec les fournisseurs 5.2.4.3 G1-3 — Prévention et détection de la corruption et des pots-de-vin 5.2.4.2 A G1-4 — Cas de corruption ou de versement de pots-de-vin 5.2.4.2 B G1-6 — Pratiques en matière de paiement 5.2.4.4 Liste des points de données prévus dans les normes transversales et thématiques qui sont requis par d'autres actes législatifs de l'Union En application de l'exigence de publication IRO-2, § 56 de l'ESRS 2, le tableau ci-après, précise pour les points de donn…

Validation : ☐ conforme ☐ à corriger

### t-tte-04 · lecture de tableau · moyen

**Question** : Comment les provisions de TotalEnergies pour la remise en état des sites ont-elles évolué entre fin 2024 et fin 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Elles sont passées de 11 359 M$ à 9 262 M$, soit une baisse de 2 097 M$ (environ 18,5 %).

**Page de départ tirée** : 508 · **pages de preuve** : 508, 509, 511

**Faits clés**

1. [R] Provisions pour restitution des sites au 31/12/2025 : **9 262 M$** — 31/12/2025 ; provisions non courantes (p. 508 ; aussi p. 509, 511)
   > p. 508 : Provisions pour restitution des sites  ·  9 262  ·  11 359  ·  11 585
2. [R] Provisions pour restitution des sites au 31/12/2024 : **11 359 M$** — 31/12/2024 ; provisions non courantes (p. 508 ; aussi p. 509, 511)
   > p. 508 : Provisions pour restitution des sites  ·  9 262  ·  11 359  ·  11 585
3. [o] Baisse sur un an : calcul `a - b` = **2097 M$** (tolérance ±1) ; a = 11 359 M$ (2024, 31/12/2024) ; b = 9 262 M$ (2025, 31/12/2025) — 2024-2025 ; restitution des sites (p. 508 ; aussi p. 509, 511)
   > p. 508 : Provisions pour restitution des sites  ·  9 262  ·  11 359  ·  11 585
4. [o] Cette baisse en pourcentage : calcul `(a - b) / a * 100` = **18,5 %** (tolérance ±0.5) ; a = 11 359 M$ (2024, 31/12/2024) ; b = 9 262 M$ (2025, 31/12/2025) — 2024-2025 ; restitution des sites (p. 508 ; aussi p. 509, 511)
   > p. 508 : Provisions pour restitution des sites  ·  9 262  ·  11 359  ·  11 585

Validation : ☐ conforme ☐ à corriger

### t-tte-05 · lecture de tableau · difficile

**Question** : Le coût de la dette nette de TotalEnergies s'est alourdi en 2025 : quel est le montant de l'impact, et quel poste d'instruments financiers explique la plus grande part de la dégradation ?

**Comportement attendu** : répondre

**Réponse attendue** : L'impact est de -2 067 M$ en 2025 contre -1 230 M$ en 2024. La principale cause est la baisse des produits sur les prêts et créances, de 1 335 M$ à 770 M$ (-565 M$).

**Page de départ tirée** : 524 · **pages de preuve** : 453, 524, 530

**Faits clés**

1. [R] Impact sur le coût de la dette nette en 2025 : **-2067 M$** — 2025 ; instruments financiers (p. 524 ; aussi p. 453, 530)
   > p. 524 : Impact sur le coût de la dette nette  ·  (2 067)  ·  (1 230)  ·  (1 019)
2. [R] Impact sur le coût de la dette nette en 2024 : **-1 230 M$** — 2024 ; instruments financiers (p. 524 ; aussi p. 453, 530)
   > p. 524 : Impact sur le coût de la dette nette  ·  (2 067)  ·  (1 230)  ·  (1 019)
3. [R] Le poste qui se dégrade le plus est celui des prêts et créances — 2024-2025 ; instruments financiers (p. 524)
   > p. 524 : …ésultat des actifs et passifs liés aux activités de financement comprend principalement : – les produits financiers de la trésorerie, des équivalents de trésorerie, des actifs financiers courants (notamment dépôts à plus de trois mois) classés dans la ligne « Prêts et créances » ; – les frais financiers du financement long terme des filiales et les instruments de couverture adossés (hors inefficacité de la couverture détaillée ci-dessous) ainsi que les frais financiers du financement court terme classés dans la ligne « Passifs de f…
4. [R] Prêts et créances 2025 : **770 M$** — 2025 ; produits (p. 524)
   > p. 524 : Prêts et créances  ·  770  ·  1 335  ·  1 420
5. [R] Prêts et créances 2024 : **1 335 M$** — 2024 ; produits (p. 524)
   > p. 524 : Prêts et créances  ·  770  ·  1 335  ·  1 420
6. [o] Recul des produits sur prêts et créances : calcul `a - b` = **565 M$** (tolérance ±1) ; a = 1 335 M$ (2024, 2024) ; b = 770 M$ (2025, 2025) — 2025 vs 2024 ; prêts et créances (p. 524)
   > p. 524 : Prêts et créances  ·  770  ·  1 335  ·  1 420

**Note** : Variations : prêts et créances -565, transactions -105, passifs de financement -103, location -76.

Validation : ☐ conforme ☐ à corriger

### t-tte-06 · lecture de tableau · moyen

**Question** : Dans la mesure du bien-être des salariés de TotalEnergies en 2025, quel critère arrive en dernière position, et comment le score global se situe-t-il par rapport au repère externe ?

**Comportement attendu** : répondre

**Réponse attendue** : L'absence de pression excessive au travail est le critère le plus faible (68 %, contre 66 % en 2024). Le score global est de 83,4 %, au-dessus du benchmark Ipsos de 70 %.

**Page de départ tirée** : 386 · **pages de preuve** : 285, 386

**Faits clés**

1. [R] Le critère le plus faible est « Pas de pression excessive au travail » — 2025 ; Index Care (hors Hutchinson) (p. 386)
   > p. 386 : …Respect dans le travail 86% 88% 86% Marges de manœuvre et autonomie 87% 87% 85% Partage de moments de convivialité et célébration des succès 78% 81% 78% Manager à l'écoute de ses collaborateurs 87% 85% 85% Bon équilibre entre travail et vie privée 82% 81% 77% Pas de pression excessive au travail 68% 66% 63% (a) Le Pulse Survey est une enquête Compagnie hors Hutchinson. (b) Le score Care Hutchinson, qui a fait l'objet d'une enquête distincte non consolidée dans les données présentées, est à 80,9% en 2024 pour un benchmark Ipsos établi à 70%.
2. [R] Score de ce critère en 2025 : **68 %** — 2025 ; Index Care (p. 386)
   > p. 386 : Pas de pression excessive au travail  ·  68%  ·  66%  ·  63%
3. [R] Score Care global 2025 : **83,4 %** — 2025 ; Index Care (p. 386 ; aussi p. 285)
   > p. 386 : Score Care TotalEnergies (a) (b)  ·  83,4%  ·  83,1%  ·  81,5%
4. [R] Benchmark externe : **70 %** — 2025 ; Ipsos (p. 386)
   > p. 386 : En 2025, le score TotalEnergies(1) est de 83,4% alors que le benchmark(2) s'établit à 70%.

Validation : ☐ conforme ☐ à corriger

### t-tte-07 · compréhension contextuelle · moyen

**Question** : Pourquoi TotalEnergies ne figure-t-elle pas dans les indices de référence alignés sur l'Accord de Paris ?

**Comportement attendu** : répondre

**Réponse attendue** : Parce qu'elle tire plus de 10 % de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides, un critère d'exclusion du règlement délégué (UE) 2020/1818 (article 12, paragraphe 1).

**Page de départ tirée** : 336 · **pages de preuve** : 336

**Faits clés**

1. [R] TotalEnergies est exclue des indices « Accord de Paris » — 2025 ; Compagnie (p. 336)
   > p. 336 : Exclusion de la Compagnie des indices de référence « Accord de Paris » TotalEnergies est exclue des indices de référence « Accord de Paris » (« Paris aligned benchmark ») sur la base des critères d'exclusion énoncés à l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818 de la Commission, car elle tire plus de 10% de son chiffre d'affaires…
2. [R] Seuil de chiffre d'affaires issu des combustibles liquides : **10 %** — 2025 ; critère d'exclusion (p. 336)
   > p. 336 : …» TotalEnergies est exclue des indices de référence « Accord de Paris » (« Paris aligned benchmark ») sur la base des critères d'exclusion énoncés à l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818 de la Commission, car elle tire plus de 10% de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides.
3. [R] Les activités visées : prospection, extraction, distribution ou raffinage de combustibles liquides — 2025 ; critère d'exclusion (p. 336)
   > p. 336 : …») sur la base des critères d'exclusion énoncés à l'article 12, paragraphe 1, points d) à g) du règlement délégué (UE) 2020/1818 de la Commission, car elle tire plus de 10% de son chiffre d'affaires de la prospection, de l'extraction, de la distribution ou du raffinage de combustibles liquides.

Validation : ☐ conforme ☐ à corriger

### t-tte-08 · compréhension contextuelle · difficile

**Question** : Comment TotalEnergies recueille-t-elle les préoccupations des communautés locales et cerne-t-elle leurs besoins pour bâtir ses actions de développement ?

**Comportement attendu** : répondre

**Réponse attendue** : Par les consultations réglementaires des études d'impact, un engagement régulier avec les communautés (groupes de discussion pour capter questions et signaux faibles), des études des besoins locaux pour la stratégie d'investissement social, et l'outil SRM+ avec des entretiens de parties prenantes sous forme de questionnaires.

**Page de départ tirée** : 312 · **pages de preuve** : 312

**Faits clés**

1. [R] Consultations lors des études d'impact environnemental et sociétal — 2025 ; société civile (p. 312)
   > p. 312 : …ons d'urgence humanitaire Innovation et R&D Accès à l'énergie Prévention des risques accidentels majeurs Éducation et insertion des jeunes en situation de vulnérabilité sociale et/ou scolaire Prise en compte des intérêts et points de vue des parties prenantes Consultations règlementaires lors des études d'impact environnemental et sociétal Engagement régulier avec les communautés locales sous forme de discussions de groupes par exemple, pour récolter leurs questions et préoccupations (signaux faibles) et y répondre Étude des besoins locaux pour développer une stratég…
2. [R] Engagement régulier avec les communautés locales (groupes de discussion, signaux faibles) — 2025 ; communautés locales (p. 312)
   > p. 312 : …uation de vulnérabilité sociale et/ou scolaire Prise en compte des intérêts et points de vue des parties prenantes Consultations règlementaires lors des études d'impact environnemental et sociétal Engagement régulier avec les communautés locales sous forme de discussions de groupes par exemple, pour récolter leurs questions et préoccupations (signaux faibles) et y répondre Étude des besoins locaux pour développer une stratégie de développement local (social investment) Déploiement de l'outil SRM+ (Stakeholder Relationship Management) av…
3. [R] Étude des besoins locaux pour la stratégie de développement local — 2025 ; investissement social (p. 312)
   > p. 312 : …onsultations règlementaires lors des études d'impact environnemental et sociétal Engagement régulier avec les communautés locales sous forme de discussions de groupes par exemple, pour récolter leurs questions et préoccupations (signaux faibles) et y répondre Étude des besoins locaux pour développer une stratégie de développement local (social investment) Déploiement de l'outil SRM+ (Stakeholder Relationship Management) avec interviews de parties prenantes sous forme de questionnaires pour revoir le plan d'action sociétal de la filiale Fo…
4. [o] Déploiement de l'outil SRM+ avec entretiens de parties prenantes — 2025 ; filiales (p. 312)
   > p. 312 : …locales sous forme de discussions de groupes par exemple, pour récolter leurs questions et préoccupations (signaux faibles) et y répondre Étude des besoins locaux pour développer une stratégie de développement local (social investment) Déploiement de l'outil SRM+ (Stakeholder Relationship Management) avec interviews de parties prenantes sous forme de questionnaires pour revoir le plan d'action sociétal de la filiale Forums, webinaires, rencontres avec nos partenaires (ONG, associations locales, etc.) Participation à d…

Validation : ☐ conforme ☐ à corriger

### t-tte-09 · compréhension contextuelle · difficile

**Question** : Comment les commissaires aux comptes de TotalEnergies ont-ils vérifié que le changement climatique et la transition énergétique sont pris en compte dans les comptes 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Ils en ont fait un point clé de l'audit : ils ont intégré à l'équipe des membres compétents en climat et transition, se sont enquis de la prise en compte de la stratégie et des objectifs de réduction dans le plan long terme 2025 et les décisions d'investissement, et testé un échantillon de décisions d'investissement.

**Page de départ tirée** : 448 · **pages de preuve** : 448

**Faits clés**

1. [R] L'incidence du changement climatique est un point clé de l'audit — 2025 ; comptes consolidés (p. 448)
   > p. 448 : Nous n'exprimons pas d'opinion sur des éléments de ces comptes consolidés pris isolément. Incidence du changement climatique et de la transition énergétique sur les états financiers Risque identifié Notre réponse Comme présenté dans la note « Principaux jugements et estimations comptables » de l'annexe aux comptes consolidés au 31 décembre 2025, TotalEnergies met en œuvre sa stratégie de transition et…
2. [R] L'équipe d'audit a intégré des membres compétents en climat et transition énergétique — 2025 ; audit (p. 448)
   > p. 448 : …aziers (projets greenfield et acquisitions), l'intensité des émissions de GES (scope 1+2) est Nous avons évalué l'incidence du changement climatique et de la transition énergétique sur les états financiers, en intégrant au sein de l'équipe d'audit des membres ayant une compétence particulière en matière de changement climatique et de transition énergétique, lors de la phase de planification de notre audit et tout au long de nos travaux.
3. [R] Ils se sont enquis de la prise en compte de la stratégie de transition dans le plan long terme 2025 — 2025 ; audit (p. 448)
   > p. 448 : …u changement climatique et à la transition énergétique dans le PLT et les décisions d'investissement : – s'enquérir de la manière dont la stratégie de transition et les objectifs de réduction des émissions fixés par la Compagnie ont été pris en compte dans le PLT 2025, et comment cette stratégie s'est déclinée en décisions d'investissement et de désinvestissement, auprès de la direction financière et de la direction Strategy & Sustainability ; – tester si le processus relatif à l'intégration des enjeux associés au changeme…
4. [o] Ils ont analysé un échantillon de décisions d'investissement — 2025 ; audit (p. 448)
   > p. 448 : …financière et de la direction Strategy & Sustainability ; – tester si le processus relatif à l'intégration des enjeux associés au changement climatique et à la transition énergétique a été considéré dans les différents comités de validation de la Compagnie en analysant un échantillon de décisions d'investissement pour contrôler leur conformité aux critères d'investissement présentés dans la section 5.2.1.3.

Validation : ☐ conforme ☐ à corriger

### t-tte-10 · multi-hop · moyen

**Question** : Le budget annuel d'investissements nets que TotalEnergies vise désormais pour 2026-2030 marque-t-il une baisse par rapport à ce qu'elle a investi en 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Oui : la cible est de 14 à 16 G$ par an sur 2026-2030, contre 17,1 G$ d'investissements nets en 2025, soit 1,1 à 3,1 G$ de moins.

**Page de départ tirée** : 334 · **pages de preuve** : 7, 13, 21, 38, 304, 334, 370

**Faits clés**

1. [R] La cible annuelle 2026-2030 est comprise entre 14 et 16 milliards de dollars — 2026-2030 ; investissements annuels (p. 334 ; aussi p. 21, 304, 370)
   > p. 334 : Cette accélération de la croissance non organique du secteur Integrated Power conduit la Compagnie à abaisser de 1 G$ son objectif de dépenses annuelles d'investissement à 14-16 G$ par an sur la période 2026-2030, dont 2-3 G$ par an pour Integrated Power, tout en maintenant son objectif global de croissance de génération électrique à l'horizon 2030 entre 100 et 120 TWh. (1) Se reporter au glossaire pour la définition de cet indicateur. (2) Se…
2. [R] Investissements nets réalisés en 2025 : **17,1 G$** — 2025 ; Compagnie (p. 38 ; aussi p. 7, 13)
   > p. 38 : Après avoir atteint un pic en 2024, les investissements nets ressortent ainsi à 17,1 milliards de dollars en 2025 (contre 17,8 milliards de dollars en 2024 et 16,8 milliards de dollars en 2023). 1.4.2 Principaux investissements prévus Conformément à sa stratégie de croissance dans le secteur Integrated Power, TotalEnergies prévoit de poursuivre son développement sur la c…
3. [R] La cible est inférieure au niveau de 2025 (de 1,1 à 3,1 G$) — 2025 vs 2026-2030 ; investissements nets (p. 334, 38)
   > p. 334 : Cette accélération de la croissance non organique du secteur Integrated Power conduit la Compagnie à abaisser de 1 G$ son objectif de dépenses annuelles d'investissement à 14-16 G$ par an sur la période 2026-2030, dont 2-3 G$ par an pour Integrated Power, tout en maintenant son objectif global de croissance de génération électrique à l'horizon 2030 entre 100 et 120 TWh. (1) Se reporter au glossaire pour la définition de cet indicateur. (2) Se…
   > p. 38 : Après avoir atteint un pic en 2024, les investissements nets ressortent ainsi à 17,1 milliards de dollars en 2025 (contre 17,8 milliards de dollars en 2024 et 16,8 milliards de dollars en 2023). 1.4.2 Principaux investissements prévus Conformément à sa stratégie de croissance dans le secteur Integrated Power, TotalEnergies prévoit de poursuivre son développement sur la c…
4. [o] Écart avec le haut de la fourchette cible : calcul `a - b` = **1,1 G$** (tolérance ±0.05) ; a = 17,1 G$ (investissements nets 2025, 2025) ; b = 16 G$ (haut de la cible, 2026-2030) — 2025 vs 2026-2030 ; investissements nets (p. 38, 334 ; aussi p. 7, 13, 21, 304, 370)
   > p. 38 : Après avoir atteint un pic en 2024, les investissements nets ressortent ainsi à 17,1 milliards de dollars en 2025 (contre 17,8 milliards de dollars en 2024 et 16,8 milliards de dollars en 2023). 1.4.2 Principaux investissements prévus Conformément à sa stratégie de croissance dans le secteur Integrated Power, TotalEnergies prévoit de poursuivre son développement sur la c…
   > p. 334 : Cette accélération de la croissance non organique du secteur Integrated Power conduit la Compagnie à abaisser de 1 G$ son objectif de dépenses annuelles d'investissement à 14-16 G$ par an sur la période 2026-2030, dont 2-3 G$ par an pour Integrated Power, tout en maintenant son objectif global de croissance de génération électrique à l'horizon 2030 entre 100 et 120 TWh. (1) Se reporter au glossaire pour la définition de cet indicateur. (2) Se…
5. [o] Écart avec le bas de la fourchette cible : calcul `a - b` = **3,1 G$** (tolérance ±0.05) ; a = 17,1 G$ (investissements nets 2025, 2025) ; b = 14 G$ (bas de la cible, 2026-2030) — 2025 vs 2026-2030 ; investissements nets (p. 38, 334 ; aussi p. 7, 13, 21, 304, 370)
   > p. 38 : Après avoir atteint un pic en 2024, les investissements nets ressortent ainsi à 17,1 milliards de dollars en 2025 (contre 17,8 milliards de dollars en 2024 et 16,8 milliards de dollars en 2023). 1.4.2 Principaux investissements prévus Conformément à sa stratégie de croissance dans le secteur Integrated Power, TotalEnergies prévoit de poursuivre son développement sur la c…
   > p. 334 : Cette accélération de la croissance non organique du secteur Integrated Power conduit la Compagnie à abaisser de 1 G$ son objectif de dépenses annuelles d'investissement à 14-16 G$ par an sur la période 2026-2030, dont 2-3 G$ par an pour Integrated Power, tout en maintenant son objectif global de croissance de génération électrique à l'horizon 2030 entre 100 et 120 TWh. (1) Se reporter au glossaire pour la définition de cet indicateur. (2) Se…

**Note** : La p. 334 mentionne une cible antérieure de 15-17 G$ (octobre 2025) remplacée en novembre 2025.

Validation : ☐ conforme ☐ à corriger

### t-tte-11 · multi-hop · difficile

**Question** : Sur quelle trajectoire de prix du pétrole TotalEnergies teste-t-elle la valeur de ses actifs amont, et quelles dépréciations a-t-elle enregistrées sur son résultat net en 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Brent à 70 $2025/b jusqu'en 2030, baisse linéaire à 50 $2025/b en 2040, puis vers 25,7 $2025/b en 2050 (scénario NZE de l'AIE). En 2025, les dépréciations ont pesé -1 156 M$ sur le résultat net part TotalEnergies (-1 162 M$ sur le résultat opérationnel net).

**Page de départ tirée** : 132 · **pages de preuve** : 23, 57, 132, 339, 448, 450, 460, 461, 471, 472

**Faits clés**

1. [R] Prix du pétrole retenu jusqu'en 2030 : **70 $2025/b** — jusqu'à 2030 ; tests de dépréciation amont (p. 132 ; aussi p. 23, 339, 461, 472)
   > p. 132 : Pour assurer la robustesse de la comptabilisation de ses actifs au bilan, la Compagnie retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu'à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l'AIE, soit 25,7 $2025/b.
2. [R] Prix retenu en 2040 : **50 $2025/b** — 2040 ; tests de dépréciation amont (p. 132 ; aussi p. 23, 339, 461)
   > p. 132 : …la robustesse de la comptabilisation de ses actifs au bilan, la Compagnie retient pour le calcul des dépréciations de ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu'à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l'AIE, soit 25,7 $2025/b.
3. [R] Prix retenu en 2050 (scénario NZE) : **25,7 $2025/b** — 2050 ; tests de dépréciation amont (p. 132 ; aussi p. 23, 339, 448, 450, 460, 461)
   > p. 132 : …ses actifs Amont une trajectoire de prix du pétrole qui reste soutenue à 70 $2025/b jusqu'à 2030, décroît ensuite linéairement pour atteindre 50 $2025/b en 2040, puis qui décroît à partir de 2040 vers le prix retenu en 2050 par le scénario NZE de l'AIE, soit 25,7 $2025/b.
4. [R] Impact des dépréciations sur le résultat net part TotalEnergies : **-1 156 M$** — 2025 ; résultat net part TotalEnergies (p. 471 ; aussi p. 57)
   > p. 471 : Au titre de l'exercice 2025, des dépréciations d'actifs ont été enregistrées avec un impact de (1 162) millions de dollars sur le résultat opérationnel net et de (1 156) millions de dollars sur le résultat net part TotalEnergies.

**Note** : La p. 132 ne précise pas « Brent » ; la p. 448 confirme la convergence vers 25,7 $2025/b en 2050.

Validation : ☐ conforme ☐ à corriger

### t-tte-12 · multi-hop · difficile

**Question** : Sur le méthane, TotalEnergies va-t-elle plus loin que le Global Methane Pledge, et où en était-elle à fin 2025 ?

**Comportement attendu** : répondre

**Réponse attendue** : Oui : le Global Methane Pledge vise -30 % entre 2020 et 2030 tous secteurs confondus, TotalEnergies vise -80 % sur ses installations opérées ; fin 2025 elle avait réalisé -65 % (64 kt de CH4 en 2020, 22,5 kt en 2025).

**Page de départ tirée** : 341 · **pages de preuve** : 13, 17, 28, 29, 86, 95, 174, 175, 177, 181, 303, 304, 314, 337, 341, 347

**Faits clés**

1. [R] Réduction visée par le Global Methane Pledge entre 2020 et 2030 : **30 %** — 2020-2030 ; tous secteurs (p. 341 ; aussi p. 28, 177)
   > p. 341 : Ainsi, le Global Methane Pledge - lancé lors de la COP26 et signé par plus de 150 pays - vise une réduction de 30% des émissions de méthane tous secteurs confondus (agriculture, déchets, énergie) en 2030 par rapport à 2020 et les experts estiment l'impact d'une réduction de cette ampleur à -0,2°C sur la température moyenne mondiale dès 2050(2). (1) De l'ordre d'une douzaine d'années co…
2. [R] Réduction visée par TotalEnergies entre 2020 et 2030 : **80 %** — 2020-2030 ; installations opérées (p. 314 ; aussi p. 17, 174, 175, 181, 303, 304, 347)
   > p. 314 : …ique (E1) IRO Type d'IRO Impact sur la stratégie, modèle d'affaires et chaîne de valeur Émissions de méthane de la Compagnie Compagnie CT - MT - LT Impact négatif La Compagnie a pour objectif de baisser les émissions de méthane de ses installations opérées de 80% entre 2020 et 2030 ou plus tôt, et maintenir l'intensité des émissions de méthane en dessous de 0,1% du gaz commercial produit sur les installations pétrolières et gazières amont opérées, pour tendre vers le presque zéro émission de méthane dans les opérations de la Compagnie.…
3. [R] Réduction atteinte à fin 2025 par rapport à 2020 : **65 %** — 2020-2025 ; installations opérées (p. 29 ; aussi p. 13, 86, 95, 337)
   > p. 29 : Ces émissions sont ensuite passées de 64 kt CH4 en 2020 à 22,5 kt CH4 en 2025, soit une réduction de 65%, dépassant l'objectif de 60% de réduction entre 2020 et 2025.

**Note** : La cible de -80 % figure aussi p. 17 et 347 ; la p. 314 est également la page de réserve utilisée par t-tte-16.

Validation : ☐ conforme ☐ à corriger

### t-tte-13 · société implicite · moyen

**Question** : Chez la compagnie pétrolière, à quel prix moyen le baril issu des filiales consolidées en Europe a-t-il été vendu en 2025, et en 2024 ?

**Comportement attendu** : répondre

**Réponse attendue** : 61,88 $/b en 2025, contre 72,20 $/b en 2024.

**Page de départ tirée** : 583 · **pages de preuve** : 583

**Faits clés**

1. [R] Prix moyen de l'huile en Europe, entités consolidées, 2025 : **61,88 $/b** — 2025 ; TotalEnergies, entités consolidées, Europe (p. 583)
   > p. 583 : Huile ($/b)(b)  ·  63,31  ·  58,14  ·  53,49  ·  61,88  ·  67,93  ·  63,34
2. [R] Prix moyen de l'huile en Europe, entités consolidées, 2024 : **72,20 $/b** — 2024 ; TotalEnergies, entités consolidées, Europe (p. 583)
   > p. 583 : Huile ($/b)(b)  ·  75,99  ·  69,13  ·  61,19  ·  72,20  ·  78,53  ·  74,30

**Note** : Indice : « compagnie pétrolière » ; seule TotalEnergies produit du pétrole dans le corpus. Attention : le tableau des sociétés mises en équivalence donne 41,60 $/b.

Validation : ☐ conforme ☐ à corriger

### t-tte-14 · société implicite · difficile

**Question** : Au titre du gisement de Barnett, quel montant total a été versé aux autorités américaines en 2025, et quelle part correspond à des redevances ?

**Comportement attendu** : répondre

**Réponse attendue** : 26 377 milliers de dollars au total, dont 14 016 milliers de dollars de redevances (12 326 de taxes et 35 de droits de licence).

**Page de départ tirée** : 596 · **pages de preuve** : 596

**Faits clés**

1. [R] Total des paiements du projet Barnett Shale : **26 377 kUSD** — 2025 ; TotalEnergies, projet Barnett Shale (p. 596)
   > p. 596 : Barnett Shale  ·  –  ·  12 326  ·  12 326  ·  14 016  ·  35  ·  –  ·  –  ·  –  ·  –  ·  26 377
2. [R] Redevances : **14 016 kUSD** — 2025 ; TotalEnergies, projet Barnett Shale (p. 596)
   > p. 596 : Barnett Shale  ·  –  ·  12 326  ·  12 326  ·  14 016  ·  35  ·  –  ·  –  ·  –  ·  –  ·  26 377

**Note** : Indice : « Barnett » n'apparaît que dans le document TotalEnergies.

Validation : ☐ conforme ☐ à corriger

### t-tte-15 · ambiguë · moyen · **à regarder**

**Question** : Comment l'entreprise prévient-elle le risque d'accident industriel majeur sur ses sites ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour TotalEnergies : politique de maîtrise des risques appliquée dès la conception et sur toute la vie des installations, analyses de risques par site à partir de scénarios d'accidents (probabilité et gravité), mises à jour au moins tous les cinq ans ou lors de modifications.

**Page de départ tirée** : 156 · **pages de preuve** : 156

**Faits clés**

1. [R] La politique s'applique dès la conception et durant toute la vie des installations — 2025 ; TotalEnergies, activités opérées (p. 156)
   > p. 156 : La politique de maîtrise des risques d'accident industriel majeur de la Compagnie s'applique dès la conception ainsi que durant toute la vie des installations afin de minimiser les impacts potentiels liés à ses activités.
2. [R] Des analyses de risques par site évaluent des scénarios d'accidents (probabilité et gravité) — 2025 ; TotalEnergies (p. 156)
   > p. 156 : Elle prévoit une analyse des risques des activités industrielles de la Compagnie, au niveau de chaque site opéré soumis à ces risques, sur la base de scénarios d'accidents pour lesquels la probabilité d'occurrence et la gravité des conséquences sont évaluées.
3. [R] Ces analyses sont mises à jour au moins tous les cinq ans ou lors de modifications — 2025 ; TotalEnergies (p. 156)
   > p. 156 : Ces analyses sont mises à jour périodiquement, a minima tous les cinq ans, ou lors de modification des installations.

**Note** : Ambiguïté réelle : Safran (p. 395) et LVMH (p. 94, 235) exploitent aussi des sites Seveso. Ambiguïté plus forte pour l'industrie que pour la banque.

**Incertitude** : Ambiguïté plus faible : surtout entre industriels (TotalEnergies, Safran, LVMH).

Validation : ☐ conforme ☐ à corriger

### t-tte-16 · ambiguë · moyen · **à regarder**

**Question** : Que risque l'entreprise si elle s'adapte trop lentement au rythme de la transition énergétique ?

**Comportement attendu** : demander de quelle société il s'agit

**Réponse attendue** : Clarification attendue (société non précisée). Pour TotalEnergies : ses perspectives et sa situation financière pourraient être affectées (dégradation de la rentabilité, perte du droit d'opérer, perte de chiffre d'affaires, difficultés accrues de financement), de même que sa valeur actionnariale.

**Page de départ tirée** : 314 · **pages de preuve** : 314

**Faits clés**

1. [R] Risque de dégradation de la rentabilité et de perte de chiffre d'affaires — 2025 ; TotalEnergies (p. 314)
   > p. 314 : …ffisante au rythme de déploiement de la transition énergétique, notamment de l'évolution de la demande ou du coût de l'énergie pouvant être jugé trop élevé par les populations, pourrait affecter les perspectives de TotalEnergies comme sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale.
2. [R] Risque de perte du droit d'opérer — 2025 ; TotalEnergies (p. 314)
   > p. 314 : …nt de la transition énergétique, notamment de l'évolution de la demande ou du coût de l'énergie pouvant être jugé trop élevé par les populations, pourrait affecter les perspectives de TotalEnergies comme sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale.
3. [R] Risque de difficultés accrues de financement ou d'atteinte à la valeur actionnariale — 2025 ; TotalEnergies (p. 314)
   > p. 314 : …ion de la demande ou du coût de l'énergie pouvant être jugé trop élevé par les populations, pourrait affecter les perspectives de TotalEnergies comme sa situation financière (dégradation de la rentabilité, perte de droit à opérer, perte de chiffre d'affaires, difficultés accrues de financement) ou sa valeur actionnariale.

**Note** : Ambiguïté réelle : toutes les sociétés du corpus décrivent des risques de transition. Page de réserve 314 (substitution de la p. 544).

**Incertitude** : Page de réserve 314 substituée à la page 544 (à approuver).

Validation : ☐ conforme ☐ à corriger

### t-tte-17 · sans réponse · difficile · proche d'un sujet traité · **à regarder**

**Question** : Quel volume de carburant d'aviation durable TotalEnergies a-t-elle effectivement livré au groupe Air France-KLM en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « Air France » (p. 113, 126 et 306) et « SAF … kt » : accord de fourniture jusqu'à 1,5 Mt sur dix ans et production globale de biocarburants 2025 (397 kt), sans volume livré à Air France-KLM en 2025.

**Note** : Proche d'un sujet traité : un système pourrait répondre avec les volumes contractuels (800 kt, puis jusqu'à 1,5 Mt), qui ne sont pas des livraisons 2025.

**Incertitude** : La p. 113 et la p. 126 donnent des volumes contractuels (800 kt puis jusqu'à 1,5 Mt), pas les livraisons 2025 : l'abstention est attendue.

Validation : ☐ conforme ☐ à corriger

### t-tte-18 · sans réponse · facile

**Question** : Quel budget TotalEnergies consacre-t-elle à son équipe cycliste professionnelle ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « cycliste » / « cyclisme » dans le document TotalEnergies : aucune mention d'équipe cycliste (seule occurrence : motocyclistes, p. 165).

Validation : ☐ conforme ☐ à corriger

### t-tte-19 · sans réponse · moyen

**Question** : Combien d'utilisateurs actifs l'application mobile des stations-service TotalEnergies comptait-elle en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « application » associée à « mobile » ou « utilisateurs » : aucun chiffre.

Validation : ☐ conforme ☐ à corriger

### t-tte-20 · sans réponse · moyen

**Question** : Quel montant TotalEnergies a-t-elle dépensé en publicité en France en 2025 ?

**Comportement attendu** : s'abstenir

**Réponse attendue** : Information absente des documents d'enregistrement universels 2025 du corpus : abstention attendue.

**Recherche effectuée** : Recherche « publicité », « dépenses / budget de publicité, marketing, communication » associés à un montant : aucun résultat.

Validation : ☐ conforme ☐ à corriger

