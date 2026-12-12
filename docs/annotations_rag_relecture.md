# Annotations RAG : document de relecture

Généré par `python -m eval.check_rag_annotations --report` à partir de `eval/rag_annotations.jsonl`.
Légende : **R** fait requis, *o* optionnel ; valeurs signées ; pages = index du PDF (pas le numéro imprimé).
« Vérifié visuellement » : valeur contrôlée sur le rendu de la page du PDF.
Statut : validées par l'utilisateur comme **référence de développement** (`validated: "dev_reference"`), sous réserve des limites documentaires. Elles **ne sont pas intégralement vérifiées par un humain** : faits proposés à partir du texte, contrôle automatique des valeurs, vérification visuelle des seuls cas incertains.

## Questions sans réponse (22)

**saf-17** (Safran) : Combien d'avions Safran a-t-il construits et livrés en 2025 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Safran livre des moteurs et équipements, pas des avions (234 moteurs de forte puissance cités p38).

**saf-18** (Safran) : Quel était le cours de clôture de l'action Safran le 15 mars 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Le graphique du cours s'arrête au 13/03/2026 ; aucun cours au 15/03/2026.

**saf-19** (Safran) : Combien de boutiques Safran possède-t-il en France ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Safran n'a pas de boutiques.

**saf-20** (Safran) : Quel est le prix unitaire d'un moteur LEAP vendu par Safran ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun prix unitaire LEAP publié.

**lvmh-17** (LVMH) : Combien de bouteilles de Dom Pérignon LVMH a-t-il vendues en 2025 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Volumes de champagne publiés par région, jamais par marque (Dom Pérignon).

**lvmh-18** (LVMH) : Quel est le prix moyen d'un sac Louis Vuitton en 2025 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun prix moyen de sac.

**lvmh-19** (LVMH) : Combien d'abonnés Instagram compte la Maison Dior ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun nombre d'abonnés Instagram.

**lvmh-20** (LVMH) : Quel était le cours de clôture de l'action LVMH le 15 mars 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Seule la capitalisation boursière à fin décembre 2025 est donnée.

**sch-17** (Schneider Electric) : Combien de voitures électriques Schneider Electric a-t-il vendues aux particuliers en 2025 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Schneider ne vend pas de voitures.

**sch-18** (Schneider Electric) : Combien de magasins de détail Schneider Electric possède-t-il en France ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun magasin de détail.

**sch-19** (Schneider Electric) : Quel était le cours de clôture de l'action Schneider Electric le 15 mars 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Tableau mensuel des cours jusqu'à janvier 2026 seulement (p599-600).

**sch-20** (Schneider Electric) : Quel est le salaire d'embauche d'un technicien Schneider Electric en Inde ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun salaire d'embauche publié.

**tte-17** (TotalEnergies) : Quel était le prix du litre de SP95 dans les stations TotalEnergies le 1er mars 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Seul un plafonnement du prix des carburants est mentionné (p409), pas le prix au 1er mars 2026.

**tte-18** (TotalEnergies) : Combien de followers TotalEnergies compte-t-il sur TikTok ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun nombre d'abonnés TikTok.

**tte-19** (TotalEnergies) : Quelle marge TotalEnergies réalise-t-il sur un plein d'essence en France ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucune marge par plein publiée.

**tte-20** (TotalEnergies) : Quel était le cours de clôture de l'action TotalEnergies le 15 mars 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Les cours de clôture cités datent du 19/03/2025 (58,81 €) et de fin d'année.

**bnp-17** (BNP Paribas) : Quel est le taux d'un prêt immobilier sur 20 ans chez BNP Paribas en mars 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun taux de prêt immobilier publié.

**bnp-18** (BNP Paribas) : Combien de distributeurs automatiques BNP Paribas compte-t-il au Japon ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun chiffre d'automates au Japon (6 700 automates en France, p14).

**bnp-19** (BNP Paribas) : Quel était le cours de clôture de l'action BNP Paribas le 15 mars 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Cours cités à d'autres dates (attributions du 03/02/2025 et du 04/02/2026, clôtures annuelles).

**bnp-20** (BNP Paribas) : Quel est le salaire d'embauche d'un conseiller clientèle chez BNP Paribas ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Aucun salaire d'embauche publié.

**u-bnp-19** (BNP Paribas, ambiguë → clarification acceptée) : Quel a été le résultat net part du Groupe effectivement réalisé sur l'ensemble de l'exercice 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Exercice 2026 postérieur au document (seule la trajectoire 2026 est donnée).

**u-bnp-20** (BNP Paribas, société non nommée, non ambiguë) : Quel pourcentage de votes favorables a été obtenu lors du vote sur le dividende 2025 à l'Assemblée générale du 12 mai 2026 ?  
- Note : Vérifiée une par une (recherche dans le corpus) : Assemblée du 12/05/2026 postérieure au document : seule la proposition de dividende figure. Cas incertain : la date du 12/05/2026 désigne l'assemblée de BNP Paribas, mais c'est aussi une date du calendrier du dividende de Schneider Electric. Classée non ambiguë ; l'effet de l'autre lecture est publié à part.

## Réponses existantes découpées (98)

**saf-01** (Safran) : Quel taux de distribution du dividende Safran maintient-il ?  
Réponse existante : 40 % du résultat  
- [R] Taux de distribution du dividende maintenu à 40 % du résultat net ajusté : **40 %** — politique de distribution (horizon 2028) (p. 17)

**saf-02** (Safran) : Quel est le montant du programme de rachat d'actions de Safran sur 2025-2028 ?  
Réponse existante : 5 milliards d'euros  
- [R] Programme de rachat d'actions de 5 milliards d'euros : **5 Md€** — 2025-2028 (p. 17)

**saf-03** (Safran) : De combien a progressé en 2025 le chiffre d'affaires des services pour moteurs civils de Safran, en dollars ?  
Réponse existante : +30 %  
- [R] Chiffre d'affaires des services pour moteurs civils en hausse de 30 % en dollars : **30 %** — 2025 vs 2024 (p. 38, 71)

**saf-04** (Safran, société non nommée, non ambiguë) : Combien de moteurs pour l'A400M sont en commande chez Airbus Defence & Space ?  
Réponse existante : 133 moteurs  
- [R] 133 moteurs pour l'A400M en commande chez Airbus Defence & Space : **133 moteurs** — fin 2025 (p. 39)

**saf-05** (Safran) : Quelle est la marge opérationnelle de Safran en 2025 ?  
Réponse existante : 16,6 % du chiffre d'affaires  
- [R] Marge opérationnelle de 16,6 % du chiffre d'affaires : **16,6 %** — 2025 (p. 71)

**saf-06** (Safran) : Quel est le résultat net consolidé part du Groupe de Safran en 2025 ?  
Réponse existante : 7 177 millions d'euros  
- [R] Résultat net consolidé part du Groupe de 7 177 millions d'euros : **7177 M€** — 2025 (p. 75, 497)

**saf-07** (Safran) : Quelle est la charge d'impôt de Safran en 2025 ?  
Réponse existante : 2 983 millions d'euros  
- [R] Charge d'impôt de 2 983 millions d'euros : **2983 M€** — 2025 (p. 75)

**saf-08** (Safran) : Quel est le montant de la contribution exceptionnelle française à l'impôt sur les sociétés pour Safran ?  
Réponse existante : 377 millions d'euros  
- [R] Contribution exceptionnelle française à l'impôt sur les sociétés de 377 millions d'euros : **377 M€** — 2025 (p. 75)

**saf-09** (Safran) : Quelle est la part de femmes au comité exécutif de Safran depuis 2023 ?  
Réponse existante : 26,3 %  
- [R] Part de femmes au comité exécutif de 26,3 % : **26,3 %** — depuis 2023 (p. 125)

**saf-10** (Safran) : Combien de salariés Safran a-t-il recrutés dans le monde en 2025 ?  
Réponse existante : plus de 18 000  
- [R] Plus de 18 000 salariés recrutés dans le monde : **18000 salariés** — 2025 (p. 423)

**saf-11** (Safran) : Quelle part du chiffre d'affaires de Safran est réalisée aux États-Unis en 2025 ?  
Réponse existante : 22 %  
- [R] 22 % du chiffre d'affaires réalisé aux États-Unis : **22 %** — 2025 (p. 216)

**saf-12** (Safran, société non nommée, non ambiguë) : Quel est le carnet de commandes de moteurs LEAP de CFM International fin 2025 ?  
Réponse existante : plus de 12 900 moteurs  
- [R] Carnet de commandes de plus de 12 900 moteurs LEAP : **12900 moteurs** — fin 2025 (p. 38)

**saf-13** (Safran) : Pour quel montant Safran a-t-il acheté Preligens ?  
Réponse existante : 229 millions d'euros  
- [R] Acquisition de Preligens pour 229 millions d'euros : **229 M€** — date d'acquisition (p. 256)

**saf-14** (Safran) : Quelle garantie générale de passif Eramet a-t-elle accordée à Safran lors de la cession d'Aubert et Duval ?  
Réponse existante : 35 millions d'euros  
- [R] Garantie générale de passif de 35 millions d'euros accordée par Eramet : **35 M€** — cession d'Aubert et Duval (p. 262)

**saf-15** (Safran) : Quel est le montant du programme NeuCP de Safran ?  
Réponse existante : 3 milliards d'euros  
- [R] Programme NeuCP de 3 milliards d'euros : **3 Md€** — en vigueur fin 2025 (p. 331)

**saf-16** (Safran) : Sur quel montant d'achats pilotés reposent les indicateurs achats de Safran ?  
Réponse existante : 15,4 milliards d'euros  
- [R] Indicateurs achats fondés sur 15,4 milliards d'euros d'achats pilotés : **15,4 Md€** — 2025 (p. 443)

**lvmh-01** (LVMH) : Quel est le montant des ventes de LVMH en 2025 ?  
Réponse existante : 80 807 millions d'euros  
- [R] Ventes de 80 807 millions d'euros : **80807 M€** — 2025 (p. 320)

**lvmh-02** (LVMH) : Combien de collaborateurs LVMH compte-t-il dans le monde fin 2025 ?  
Réponse existante : 211 552  
- [R] 211 552 collaborateurs dans le monde : **211552 collaborateurs** — 31/12/2025 (p. 35, 144)

**lvmh-03** (LVMH) : Combien de boutiques LVMH compte-t-il dans le monde fin 2025 ?  
Réponse existante : 6 283  
- [R] 6 283 boutiques dans le monde : **6283 boutiques** — 31/12/2025 (p. 35, 44, 328)

**lvmh-04** (LVMH) : Combien de Maisons compte le groupe LVMH ?  
Réponse existante : 75  
- [R] 75 Maisons : **75 Maisons** — 2025 (p. 34, 35, 155, 157, 159, 181)

**lvmh-05** (LVMH) : De combien ont baissé en volume les expéditions de Hennessy en 2025 ?  
Réponse existante : -24,2 %  
- [R] Expéditions de Hennessy en baisse de 24,2 % en volume : **24,2 %** — 2025 vs 2024 (p. 12)

**lvmh-06** (LVMH) : Quelle part des approvisionnements en cuir de Louis Vuitton pèse le premier fournisseur ?  
Réponse existante : environ 22 %  
- [R] Le premier fournisseur pèse environ 22 % des approvisionnements en cuir de Louis Vuitton : **22 %** — 2025 (p. 16)

**lvmh-07** (LVMH) : Quel taux d'alignement des CapEx éligibles à la taxonomie LVMH a-t-il atteint en 2025 ?  
Réponse existante : 14 %  
- [R] Taux d'alignement de 14 % des CapEx éligibles à la taxonomie : **14 %** — 2025 (p. 77)

**lvmh-08** (LVMH) : À combien sont estimés les revenus des réparations et services de recharge de LVMH en 2025 ?  
Réponse existante : plus de 500 millions d'euros  
- [R] Revenus des réparations et services de recharge estimés à plus de 500 millions d'euros : **500 M€** — 2025 (p. 130)

**lvmh-09** (LVMH) : Combien de collaborateurs le LVMH Heart Fund a-t-il accompagnés depuis 2021 ?  
Réponse existante : près de 15 000  
- [R] Près de 15 000 collaborateurs accompagnés par le LVMH Heart Fund : **15000 collaborateurs** — depuis 2021 (p. 253)

**lvmh-10** (LVMH) : Quel est le montant des lignes de crédit confirmées non tirées de LVMH ?  
Réponse existante : 10,8 milliards d'euros  
- [R] Lignes de crédit confirmées non tirées de 10,8 milliards d'euros : **10,8 Md€** — 31/12/2025 (p. 238, 386)

**lvmh-11** (LVMH) : Quel est le total des capitaux propres de LVMH fin 2025 ?  
Réponse existante : 68,9 milliards d'euros  
- [R] Total des capitaux propres de 68,9 milliards d'euros : **68,9 Md€** — 31/12/2025 (p. 325)

**lvmh-12** (LVMH) : Quel dividende total par action LVMH propose-t-il au titre de 2025 ?  
Réponse existante : 13,00 euros  
- [R] Dividende total de 13,00 euros par action : **13,00 €/action** — au titre de 2025 (p. 327)

**lvmh-13** (LVMH) : Quel montant d'emprunts obligataires LVMH a-t-il émis en mai 2025 ?  
Réponse existante : 2 milliards d'euros (deux tranches)  
- [R] Émission de 2 milliards d'euros d'emprunts obligataires : **2 Md€** — mai 2025 (p. 334)
- [o] Émission en deux tranches : **2 tranches** — mai 2025 (p. 334)

**lvmh-14** (LVMH) : Quelle est la rémunération brute globale des mandataires sociaux et du Comité exécutif de LVMH en 2025 ?  
Réponse existante : 80 millions d'euros  
- [R] Rémunération brute globale des mandataires sociaux et du Comité exécutif de 80 millions d'euros : **80 M€** — 2025 (p. 430)

**lvmh-15** (LVMH) : Que représente le coût des programmes d'assurance de LVMH par rapport au chiffre d'affaires ?  
Réponse existante : environ 0,15 %  
- [R] Coût des programmes d'assurance d'environ 0,15 % du chiffre d'affaires consolidé : **0,15 %** — 2025 (p. 240)

**lvmh-16** (LVMH, société non nommée, non ambiguë) : Quelle est la surface totale des magasins du Bon Marché ?  
Réponse existante : environ 77 400 m²  
- [R] Surface totale des magasins du Bon Marché d'environ 77 400 m² : **77400 m²** — 2025 (p. 330)

**sch-01** (Schneider Electric) : Quel est le chiffre d'affaires total de Schneider Electric en 2025 ?  
Réponse existante : 40 152 M€  
- [R] Chiffre d'affaires total de 40 152 M€ : **40152 M€** — 2025 (p. 41)

**sch-02** (Schneider Electric, société non nommée, non ambiguë) : De combien ont progressé les revenus récurrents annualisés (ARR) d'AVEVA au 31 décembre 2025 ?  
Réponse existante : +12 %  
- [R] Revenus récurrents annualisés (ARR) d'AVEVA en hausse de 12 % : **12 %** — 31/12/2025 (p. 20)

**sch-03** (Schneider Electric) : Quel taux d'électrification la flotte de véhicules de Schneider Electric a-t-elle atteint ?  
Réponse existante : 43 %  
- [R] Taux d'électrification de la flotte de véhicules de 43 % : **43 %** — 2025 (p. 83)

**sch-04** (Schneider Electric) : Quel est le niveau d'engagement des collaborateurs de Schneider Electric en 2025 ?  
Réponse existante : 75 %  
- [R] Niveau d'engagement des collaborateurs de 75 % : **75 %** — 2025 (p. 89)

**sch-05** (Schneider Electric) : Quelle part des employés de Schneider Electric se sent en confiance pour signaler des comportements non éthiques ?  
Réponse existante : 85 %  
- [R] 85 % des employés se sentent en confiance pour signaler des comportements non éthiques : **85 %** — 2025 (p. 87)

**sch-06** (Schneider Electric) : Quel poids ont les critères SSI dans la part collective de l'intéressement de Schneider Electric ?  
Réponse existante : 20 % (contre 6 % en 2019)  
- [R] Les critères SSI pèsent 20 % de la part collective de l'intéressement : **20 %** — 2025 (p. 82)
- [o] Contre 6 % en 2019 : **6 %** — 2019 (p. 82)
- Note : Pages de référence existantes décalées : la preuve est sur la page suivante (evidence_pages corrigées ici, fichier de questions inchangé).

**sch-07** (Schneider Electric) : Quelle est la consommation d'énergie de Schneider Electric provenant de secteurs à fort impact climatique ?  
Réponse existante : 1 404 443 MWh  
- [R] Consommation d'énergie provenant de secteurs à fort impact climatique de 1 404 443 MWh : **1404443 MWh** — 2025 (p. 151)

**sch-08** (Schneider Electric) : Quel taux de souscription au WESOP Schneider Electric visait-il pour 2025 ?  
Réponse existante : 60 % des collaborateurs éligibles  
- [R] Objectif de souscription au WESOP de 60 % des collaborateurs éligibles : **60 %** — 2025 (p. 193, 324)

**sch-09** (Schneider Electric) : Quelle part des collaborateurs de Schneider Electric a utilisé Coursera en 2025 ?  
Réponse existante : 38 %  
- [R] 38 % des collaborateurs ont utilisé Coursera : **38 %** — 2025 (p. 218)

**sch-10** (Schneider Electric) : Quand Olivier Blum a-t-il été nommé Directeur général de Schneider Electric ?  
Réponse existante : le 1er novembre 2024  
- [R] Olivier Blum nommé Directeur général le 1er novembre 2024 : **2024 date** — 1er novembre 2024 (p. 431)

**sch-11** (Schneider Electric) : Combien d'actions Schneider Electric un administrateur doit-il détenir au minimum ?  
Réponse existante : 1 000 actions  
- [R] Un administrateur doit détenir au moins 1 000 actions : **1000 actions** — règle en vigueur (p. 449)

**sch-12** (Schneider Electric) : Quel montant de provision Schneider Electric a-t-il enregistré pour la procédure avec l'Autorité de la concurrence ?  
Réponse existante : 104 millions d'euros  
- [R] Provision de 104 millions d'euros pour la procédure avec l'Autorité de la concurrence : **104 M€** — 2025 (p. 507, 530, 531)

**sch-13** (Schneider Electric) : Quelle est la trésorerie provenant des activités d'exploitation de Schneider Electric en 2025 ?  
Réponse existante : 6 131 millions d'euros  
- [R] Trésorerie provenant des activités d'exploitation de 6 131 millions d'euros : **6131 M€** — 2025 (p. 557)

**sch-14** (Schneider Electric) : Quel dividende Schneider Electric SE a-t-il reçu de Schneider Electric Industries SAS ?  
Réponse existante : 2 501 millions d'euros  
- [R] Dividende de 2 501 millions d'euros reçu de Schneider Electric Industries SAS : **2501 M€** — 2025 (p. 563, 583)

**sch-15** (Schneider Electric) : Combien d'actions auto-détenues Schneider Electric détient-il au 31 décembre 2025 ?  
Réponse existante : 14 898 568 actions (2,58 % du capital)  
- [R] 14 898 568 actions auto-détenues : **14898568 actions** — 31/12/2025 (p. 613)
- [o] Soit 2,58 % du capital : **2,58 %** — 31/12/2025 (p. 613)

**sch-16** (Schneider Electric) : Quel est le prix maximum d'achat prévu par le programme de rachat d'actions de Schneider Electric ?  
Réponse existante : 350 euros par action  
- [R] Prix maximum d'achat de 350 euros par action : **350 €/action** — programme de rachat en vigueur (p. 595, 614)

**tte-01** (TotalEnergies) : Quel est le point mort cash organique avant dividende de TotalEnergies en 2025 ?  
Réponse existante : 26,4 $/b  
- [R] Point mort cash organique avant dividende de 26,4 $/b : **26,4 $/b** — 2025 (p. 13, 22, 239, 246, 338)

**tte-02** (TotalEnergies) : Quels sont les coûts de production des filiales consolidées de TotalEnergies en 2025 ?  
Réponse existante : 5,0 $/bep  
- [R] Coûts de production des filiales consolidées de 5,0 $/bep : **5,0 $/bep** — 2025 (p. 22, 75)

**tte-03** (TotalEnergies) : Quelle part des réserves prouvées de TotalEnergies représente le gaz naturel et les produits associés ?  
Réponse existante : environ 51 %  
- [R] Le gaz naturel et les produits associés représentent environ 51 % des réserves prouvées : **51 %** — 31/12/2025 (p. 76)

**tte-04** (TotalEnergies) : Quelle part de la production de TotalEnergies est arrêtée au Qatar, en Irak et offshore aux Émirats ?  
Réponse existante : environ 15 %  
- [R] Environ 15 % de la production totale arrêtée au Qatar, en Irak et offshore aux Émirats : **15 %** — à la date du document (p. 71)

**tte-05** (TotalEnergies) : Quel objectif d'événements Tier 1 et Tier 2 TotalEnergies s'est-il fixé pour 2025 ?  
Réponse existante : moins de 40  
- [R] Objectif de moins de 40 événements Tier 1 et Tier 2 : **40 événements** — 2025 (p. 171, 378)

**tte-06** (TotalEnergies) : Quel est le stock de crédits carbone NBS financés par TotalEnergies fin 2025 ?  
Réponse existante : 17,9 millions  
- [R] Stock de 17,9 millions de crédits carbone NBS financés : **17,9 millions de crédits** — fin 2025 (p. 35, 87, 180, 352)

**tte-07** (TotalEnergies) : Quel est le solde du dividende de TotalEnergies au titre de 2025 ?  
Réponse existante : 0,85 € par action  
- [R] Solde du dividende de 0,85 € par action : **0,85 €/action** — au titre de 2025 (p. 51, 57, 425)

**tte-08** (TotalEnergies) : Pour quel montant global TotalEnergies a-t-il racheté ses actions ?  
Réponse existante : 6,31 milliards d'euros (7,10 milliards de dollars)  
- [R] Rachats d'actions pour un montant global de 6,31 milliards d'euros : **6,31 Md€** — 2025 (p. 427)
- [o] Soit 7,10 milliards de dollars : **7,10 Md$** — 2025 (p. 427)

**tte-09** (TotalEnergies) : Combien d'actions ont été souscrites par les salariés lors de l'augmentation de capital de TotalEnergies ?  
Réponse existante : 7 760 062  
- [R] 7 760 062 actions souscrites par les salariés : **7760062 actions** — augmentation de capital 2025 (p. 440)

**tte-10** (TotalEnergies) : Quel taux d'actualisation TotalEnergies retient-il pour les provisions pour restitution des sites en 2025 ?  
Réponse existante : 5 %  
- [R] Taux d'actualisation de 5 % pour les provisions pour restitution des sites : **5 %** — 2025 (p. 463)

**tte-11** (TotalEnergies) : Quel est le montant des garanties de TotalEnergies SE pour le financement de Yamal LNG ?  
Réponse existante : 3 299 millions de dollars  
- [R] Garanties de 3 299 millions de dollars pour le financement de Yamal LNG : **3299 M$** — 31/12/2025 (p. 513)

**tte-12** (TotalEnergies) : Quel est le montant des garanties de TotalEnergies SE pour le financement du projet Amiral ?  
Réponse existante : 2 584 millions de dollars  
- [R] Garanties de 2 584 millions de dollars pour le financement du projet Amiral : **2584 M$** — 31/12/2025 (p. 513)

**tte-13** (TotalEnergies) : Quelle est la valeur nette des créances cédées par TotalEnergies au 31 décembre 2025 ?  
Réponse existante : 9 864 millions de dollars  
- [R] Valeur nette des créances cédées de 9 864 millions de dollars : **9864 M$** — 31/12/2025 (p. 533)

**tte-14** (TotalEnergies) : Quel est le montant des provisions pour retraites de TotalEnergies SE au 31 décembre 2025 ?  
Réponse existante : 175 millions d'euros  
- [R] Provisions pour retraites de TotalEnergies SE de 175 millions d'euros : **175 M€** — 31/12/2025 (p. 628)

**tte-15** (TotalEnergies) : Depuis quand TotalEnergies est-elle dotée d'un Comité HSE ?  
Réponse existante : depuis 2016  
- [R] Comité HSE depuis 2016 : **2016 année** — depuis 2016 (p. 151)
- Note : Pages de référence existantes décalées : la preuve est sur la page suivante (evidence_pages corrigées ici, fichier de questions inchangé).

**tte-16** (TotalEnergies) : Quelle part de femmes compte le G70 de TotalEnergies ?  
Réponse existante : 32,9 %  
- [R] Les femmes représentent 32,9 % du G70 : **32,9 %** — 2025 (p. 227)
- Note : Pages de référence existantes décalées : la preuve est sur la page suivante (evidence_pages corrigées ici, fichier de questions inchangé).

**bnp-01** (BNP Paribas) : Quel est le montant des encours sous gestion de BNP Paribas Leasing Solutions fin 2025 ?  
Réponse existante : 38,8 milliards d'euros  
- [R] Encours sous gestion de BNP Paribas Leasing Solutions de 38,8 milliards d'euros : **38,8 Md€** — fin décembre 2025 (p. 13, 19)

**bnp-02** (BNP Paribas) : À partir de quel montant d'actifs investis un client relève-t-il de Wealth Management chez BNP Paribas ?  
Réponse existante : plus de 5 millions d'euros  
- [R] Client Wealth Management au-delà de 5 millions d'euros d'actifs investis : **5 M€** — règle en vigueur (p. 16)
- Note : Pages de référence existantes décalées : la preuve est sur la page suivante (evidence_pages corrigées ici, fichier de questions inchangé).

**bnp-03** (BNP Paribas) : Quel montant l'assureur de BNP Paribas veut-il allouer à des investissements environnementaux d'ici fin 2029 ?  
Réponse existante : au moins 20 milliards d'euros  
- [R] Au moins 20 milliards d'euros d'investissements à thématique environnementale : **20 Md€** — d'ici fin 2029 (p. 21, 884)

**bnp-04** (BNP Paribas) : Quelle part des encours des fonds ouverts européens de BNP Paribas est classée Article 8 ou 9 SFDR ?  
Réponse existante : 92 % (347 milliards d'euros)  
- [R] 92 % des encours des fonds ouverts européens classés Article 8 ou 9 SFDR : **92 %** — fin 2025 (p. 23)
- [o] Soit 347 milliards d'euros : **347 Md€** — fin 2025 (p. 23)

**bnp-05** (BNP Paribas) : Quel est le résultat brut d'exploitation du groupe BNP Paribas en 2025 ?  
Réponse existante : 19 849 millions d'euros  
- [R] Résultat brut d'exploitation de 19 849 millions d'euros : **19849 M€** — 2025 (p. 154, 171)

**bnp-06** (BNP Paribas) : Quel est le coefficient d'exploitation de BNP Paribas en 2025 ?  
Réponse existante : 61,2 %  
- [R] Coefficient d'exploitation de 61,2 % : **61,2 %** — 2025 (p. 154)

**bnp-07** (BNP Paribas) : Quel est le produit net des activités d'assurance de BNP Paribas en 2025 ?  
Réponse existante : 2 383 millions d'euros  
- [R] Produit net des activités d'assurance de 2 383 millions d'euros : **2383 M€** — 2025 (p. 170)

**bnp-08** (BNP Paribas) : Quelle est la marge d'intérêts de BNP Paribas en 2025 ?  
Réponse existante : 21 203 millions d'euros  
- [R] Marge d'intérêts de 21 203 millions d'euros : **21203 M€** — 2025 (p. 363)

**bnp-09** (BNP Paribas) : Combien d'actions BNP Paribas SA a-t-elle rachetées au deuxième trimestre 2025 ?  
Réponse existante : 14 025 914  
- [R] 14 025 914 actions rachetées : **14025914 actions** — T2 2025 (p. 303, 672)

**bnp-10** (BNP Paribas) : Quel est le ratio MREL subordonné de BNP Paribas ?  
Réponse existante : 26,22 % des actifs pondérés  
- [R] Ratio MREL subordonné de 26,22 % des actifs pondérés : **26,22 % des RWA** — 31/12/2025 (p. 407)

**bnp-11** (BNP Paribas) : Quelle est la moyenne de la SVaR (1 jour, 99 %) de BNP Paribas en 2025 ?  
Réponse existante : 78 millions d'euros  
- [R] Moyenne de la SVaR (1 jour, 99 %) de 78 millions d'euros : **78 M€** — 2025 (p. 554)

**bnp-12** (BNP Paribas) : Combien des 10 objectifs fixés en 2022 pour 2025 BNP Paribas a-t-il atteints ?  
Réponse existante : 8 sur 10  
- [R] Objectifs atteints parmi les 10 fixés en 2022 pour 2025 : **8 objectifs** — 2022-2025 (p. 715)
- [o] Exceptions : indicateurs 2 et 7 (p. 715)
- Note : Vérifié dans le texte p715 : « huit de ses 10 » objectifs (nombre écrit en lettres) ; la valeur annotée était 10 par erreur.

**bnp-13** (BNP Paribas) : Quel résultat BNP Paribas a-t-il obtenu sur sa cible de véhicules électrifiés ?  
Réponse existante : 19 % (cible 25 %)  
- [R] Résultat de 19 % sur la cible de véhicules électrifiés : **19 %** — 2025 (p. 740)
- [o] Cible de 25 %, non atteinte : **25 %** — 2025 (p. 740)

**bnp-14** (BNP Paribas, ambiguë → clarification acceptée) : Combien de collaborateurs ont suivi une formation de la Sustainability Academy en 2025 ?  
Réponse existante : près de 71 000  
- [R] Près de 71 000 collaborateurs formés par la Sustainability Academy : **71000 collaborateurs** — 2025 (p. 174, 777, 887)

**bnp-15** (BNP Paribas) : Quelle part des effectifs couvre la campagne de Reporting Social de BNP Paribas ?  
Réponse existante : 97 %  
- [R] La campagne de Reporting Social couvre 97 % des effectifs : **97 %** — 2025 (p. 783, 786, 787)

**bnp-16** (BNP Paribas) : Quel est le stock de parts émises relatives à des créances titrisées pour compte propre de BNP Paribas ?  
Réponse existante : 81,5 milliards d'euros pour 23 opérations  
- [R] Stock de parts émises de 81,5 milliards d'euros : **81,5 Md€** — 31/12/2025 (p. 517)
- [o] Pour 23 opérations : **23 opérations** — 31/12/2025 (p. 517)

**u-bnp-01** (BNP Paribas) : Quel est le produit net bancaire du groupe BNP Paribas en 2025 ?  
Réponse existante : 51 223 millions d'euros  
- [R] Produit net bancaire de 51 223 millions d'euros : **51223 M€** — 2025 (p. 8, 154)

**u-bnp-02** (BNP Paribas) : Quels sont les trois pôles opérationnels de BNP Paribas ?  
Réponse existante : Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS)  
- [R] Corporate & Institutional Banking (CIB) (p. 6)
- [R] Commercial, Personal Banking & Services (CPBS) (p. 6)
- [R] Investment & Protection Services (IPS) (p. 6)

**u-bnp-03** (BNP Paribas, ambiguë → clarification acceptée) : Quel est le ratio de levier du Groupe au 31 décembre 2025 ?  
Réponse existante : 4,5 %  
- [R] Ratio de levier de 4,5 % : **4,5 %** — 31/12/2025 (p. 183, 350)

**u-bnp-04** (BNP Paribas, ambiguë → clarification acceptée) : Qui est responsable de l'organisation et des procédures de contrôle interne du Groupe ?  
Réponse existante : Le Directeur Général, en qualité de Dirigeant effectif  
- [R] Le Directeur Général, en qualité de Dirigeant effectif (p. 134)

**u-bnp-05** (BNP Paribas, société non nommée, non ambiguë) : Comment les entités d'assurance sont-elles traitées dans le périmètre prudentiel, par opposition au périmètre de consolidation comptable ?  
Réponse existante : Intégration globale dans le périmètre comptable, mise en équivalence dans le périmètre prudentiel  
- [R] Intégration globale dans le périmètre de consolidation comptable (p. 377)
- [R] Mise en équivalence dans le périmètre prudentiel (p. 377)

**u-bnp-06** (BNP Paribas, société non nommée, non ambiguë) : Quel est le traitement des financements wholesale dont la durée initiale est inférieure à un mois ?  
Réponse existante : Systématiquement stérilisés : placés en dépôts immédiatement disponibles auprès des banques centrales, sans financer l'activité  
- [R] Systématiquement stérilisés : placés en dépôts immédiatement disponibles auprès des banques centrales (p. 566)
- [R] Ils ne financent pas l'activité (p. 566)

**u-bnp-07** (BNP Paribas) : Quels sujets matériels ont été identifiés par l'analyse de double matérialité de BNP Paribas ?  
Réponse existante : Changement climatique, effectifs de l'entreprise, consommateurs et utilisateurs finaux, conduite des affaires (intégrité des marchés, sécurité financière, cybersécurité)  
- [R] Changement climatique (p. 702)
- [R] Effectifs de l'entreprise (p. 702)
- [R] Consommateurs et utilisateurs finaux (p. 702)
- [R] Conduite des affaires (intégrité des marchés, sécurité financière, cybersécurité) (p. 702)

**u-bnp-08** (BNP Paribas, société non nommée, non ambiguë) : Pourquoi la volatilité générée par la comptabilisation à la juste valeur de certains actifs de l'Assurance est-elle transférée dans les Autres activités ?  
Réponse existante : Pour présenter un résultat de l'Assurance reflétant sa performance opérationnelle et intrinsèque, technique et financière  
- [R] Pour présenter un résultat de l'Assurance reflétant sa performance opérationnelle et intrinsèque (technique et financière) (p. 184)

**u-bnp-09** (BNP Paribas, société non nommée, non ambiguë) : Dans la gestion du risque de liquidité, quelles sont les responsabilités respectives des fonctions RISK et Finance & Strategy ?  
Réponse existante : RISK : contrôle de second niveau, revue des modèles, suivi des indicateurs et seuils. Finance & Strategy : production des indicateurs de liquidité réglementaires et internes, suivi de leur cohérence avec les objectifs  
- [R] RISK : contrôle de second niveau, revue des modèles, suivi des indicateurs et des seuils (p. 565)
- [R] Finance & Strategy : production des indicateurs de liquidité réglementaires et internes, suivi de leur cohérence avec les objectifs (p. 565)

**u-bnp-10** (BNP Paribas, société non nommée, non ambiguë) : Quel est le résultat avant impôt de Global Banking en 2025 et quelle est son évolution par rapport à 2024 ?  
Réponse existante : 3 102 millions d'euros, en baisse de 12,2 %  
- [R] Résultat avant impôt de Global Banking de 3 102 millions d'euros : **3102 M€** — 2025 (p. 156)
- [R] En baisse de 12,2 % par rapport à 2024 : **12,2 %** — 2025 vs 2024 (p. 156)

**u-bnp-11** (BNP Paribas, société non nommée, non ambiguë) : Quel est le montant des financements wholesale à moyen et long termes libellés en dollars américains au 31 décembre 2025 ?  
Réponse existante : 106 716 millions d'euros  
- [R] Financements wholesale à moyen et long termes en dollars de 106 716 millions d'euros : **106716 M€** — 31/12/2025 (p. 566)

**u-bnp-12** (BNP Paribas) : Quel est le montant total des factures fournisseurs de BNP Paribas SA dont le terme est échu à la clôture de l'exercice 2025, et quel pourcentage des achats représente-t-il ?  
Réponse existante : 46 millions d'euros, 0,79 % du montant total des achats TTC  
- [R] Factures fournisseurs échues de 46 millions d'euros : **46 M€** — clôture 2025 (p. 693)
- [R] Soit 0,79 % du montant total des achats TTC : **0,79 %** — 2025 (p. 693)

**u-bnp-13** (BNP Paribas, société non nommée, non ambiguë) : À partir de quelle date les entités d'AXA Investment Managers sont-elles consolidées, sous quelle structure les activités de gestion d'actifs ont-elles ensuite été regroupées et quel a été l'effet de périmètre principalement lié à cette acquisition sur le ratio CET1 ?  
Réponse existante : Consolidation au 1er juillet 2025 ; regroupement sous une structure unifiée détenue par BNP Paribas Cardif le 31 décembre 2025 ; effet de périmètre d'environ -40 pb sur le CET1  
- [R] Consolidation des entités d'AXA IM à partir du 1er juillet 2025 — 01/07/2025 (p. 10, 350)
- [R] Regroupement sous une structure unifiée détenue par BNP Paribas Cardif le 31 décembre 2025 — 31/12/2025 (p. 10, 350)
- [R] Effet de périmètre sur le ratio CET1, environ : **-40 pb** — 2025 (p. 350)

**u-bnp-14** (BNP Paribas, société non nommée, non ambiguë) : Quelle est la différence entre la rentabilité des fonds propres tangibles réalisée en 2025 et l'objectif fixé pour 2026 ?  
Réponse existante : ROTE 2025 : 11,6 % ; objectif 2026 : 12 % ; écart 0,4 point  
- [R] ROTE réalisé : **11,6 %** — 2025 (p. 8)
- [R] Objectif de ROTE : **12 %** — 2026 (p. 8, 180)
- [o] Écart à l'objectif : `calcul` a - b = **0,4 point** (tolérance ±max(0.05 ; 1%)) ; a = 12 % (objectif 2026, 2026), b = 11,6 % (ROTE 2025, 2025) (p. 8, 180)

**u-bnp-15** (BNP Paribas, société non nommée, non ambiguë) : De combien l'encours total des financements wholesale à moyen et long termes a-t-il augmenté entre fin 2024 et fin 2025, et quel montant de nouvelles ressources wholesale à moyen et long termes a été levé sur les marchés en 2025 ?  
Réponse existante : De 246 358 à 263 623 M€ (+17 265 M€) ; environ 82,9 Md€ levés en 2025  
- [R] Encours des financements wholesale MLT fin 2024 : **246358 M€** — 31/12/2024 (p. 566)
- [R] Encours des financements wholesale MLT fin 2025 : **263623 M€** — 31/12/2025 (p. 566)
- [R] Hausse de l'encours : `calcul` a - b = **17265 M€** (tolérance ±max(0.5 ; 1%)) ; a = 263623 M€ (fin 2025, 31/12/2025), b = 246358 M€ (fin 2024, 31/12/2024) — 2025 vs 2024 (p. 566)
- [R] Ressources wholesale MLT levées, environ : **82,9 Md€** — 2025 (p. 567)

**u-bnp-16** (BNP Paribas) : Quelle instance valide le plan de vigilance de BNP Paribas et quelle instance valide le rapport sur le contrôle interne ?  
Réponse existante : Le Conseil d'administration valide les deux ; le CGEN revoit le plan de vigilance en amont  
- [R] Le Conseil d'administration valide le plan de vigilance (p. 134, 870)
- [R] Le Conseil d'administration valide le rapport sur le contrôle interne (p. 134, 870)
- [o] Le CGEN revoit le plan de vigilance en amont (p. 134, 870)

**u-bnp-17** (BNP Paribas) : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?  
Réponse existante : Résultat net consolidé total 12 858 M€ ; part du Groupe 12 225 M€ ; comptes sociaux 10 254 M€  
- [R] Résultat net consolidé total de 12 858 M€ : **12858 M€** — 2025 (p. 203)
- [R] Résultat net part du Groupe de 12 225 M€ : **12225 M€** — 2025 (p. 155)
- [R] Résultat net des comptes sociaux de BNP Paribas SA de 10 254 M€ : **10254 M€** — 2025 (p. 657)
- Note : Pages de référence existantes (202, 656) décalées d'une page pour deux faits (preuves p203 et p657) ; part du Groupe prise p155. Fichier de questions inchangé.

**u-bnp-18** (BNP Paribas, société non nommée, non ambiguë) : Comment le ratio CET1 a-t-il évolué entre décembre 2024 et décembre 2025, puis entre septembre 2025 et décembre 2025 ?  
Réponse existante : -30 pb sur l'année, +10 pb au dernier trimestre ; ratio final 12,6 %  
- [R] Ratio CET1 en baisse de 30 pb entre décembre 2024 et décembre 2025 : **30 pb** — déc. 2024 - déc. 2025 (p. 183, 350)
- [R] Ratio CET1 en hausse de 10 pb entre septembre et décembre 2025 : **10 pb** — T4 2025 (p. 183, 350)
- [o] Ratio CET1 final de 12,6 % : **12,6 %** — 31/12/2025 (p. 183, 350)

## Faits proposés (80)

**u-tte-01** (TotalEnergies) : Quel est le résultat net ajusté part TotalEnergies en 2025 ?  
- [R] Résultat net ajusté part TotalEnergies de 15,6 G$ : **15,6 G$** — 2025 (p. 7)

**u-tte-02** (TotalEnergies, ambiguë → clarification acceptée) : Quel est le montant du dividende par action proposé au titre de l’exercice 2025 ?  
- [R] Dividende ordinaire proposé de 3,40 € par action : **3,40 €/action** — au titre de 2025 (p. 7, 425)
- [o] Sous réserve de l'Assemblée générale du 29 mai 2026 (p. 7, 425)
- [o] Solde de 0,85 € après trois acomptes : **0,85 €/action** — au titre de 2025 (p. 425)

**u-tte-03** (TotalEnergies) : Quelles sont les capacités brutes installées de génération électrique renouvelable de TotalEnergies à fin 2025 ?  
- [R] Capacités brutes installées de génération électrique renouvelable de 34,1 GW : **34,1 GW** — fin 2025 (p. 8, 13)
- Note : Vérifié visuellement p8 : capacités brutes installées renouvelables 34,1 GW fin 2025 (infographie).

**u-tte-04** (TotalEnergies) : Quel budget TotalEnergies a-t-elle consacré à la recherche et développement en 2025 ?  
- [R] Budget R&D de 810 M$ : **810 M$** — 2025 (p. 13)

**u-tte-05** (TotalEnergies) : Quels sont les deux piliers de la stratégie de transition énergétique de TotalEnergies ?  
- [R] Les hydrocarbures, notamment le GNL (p. 15)
- [R] L'électricité (p. 15)

**u-tte-06** (TotalEnergies) : Comment a évolué le chiffre d’affaires consolidé de TotalEnergies entre 2023 et 2025 ?  
- [R] Chiffre d'affaires de 237 128 M$ en 2023 : **237128 M$** — 2023 (p. 453)
- [R] 214 550 M$ en 2024 : **214550 M$** — 2024 (p. 453)
- [R] 201 196 M$ en 2025 : baisse continue : **201196 M$** — 2025 (p. 453)

**u-tte-07** (TotalEnergies, ambiguë → clarification acceptée) : Quel secteur d’activité présente le résultat opérationnel net ajusté le plus élevé en 2025, et quel est son montant ?  
- [R] Exploration-Production : secteur au résultat opérationnel net ajusté le plus élevé — 2025 (p. 468)
- [R] Montant de 8 399 M$ : **8399 M$** — 2025 (p. 468)

**u-tte-08** (TotalEnergies, ambiguë → clarification acceptée) : Quels sont les montants des dettes financières courantes et non courantes au 31 décembre 2025 ?  
- [R] Dettes financières non courantes de 48 995 M$ : **48995 M$** — 31/12/2025 (p. 455)
- [R] Dettes financières courantes de 12 038 M$ : **12038 M$** — 31/12/2025 (p. 455)

**u-tte-09** (TotalEnergies, ambiguë → clarification acceptée) : Quels sont les flux de trésorerie consolidés d’exploitation, d’investissement et de financement en 2025 ?  
- [R] Flux de trésorerie d'exploitation de 27 343 M$ : **27343 M$** — 2025 (p. 456)
- [R] Flux de trésorerie d'investissement de -18 131 M$ : **18131 M$** — 2025 (p. 456)
- [R] Flux de trésorerie de financement de -9 934 M$ : **9934 M$** — 2025 (p. 456)

**u-tte-10** (TotalEnergies, société non nommée, non ambiguë) : Comment a évolué le résultat opérationnel net ajusté du secteur Integrated Power entre 2024 et 2025 ?  
- [R] Résultat opérationnel net ajusté d'Integrated Power en 2024 : **2173 M$** — 2024 ; Integrated Power (p. 469)
- [R] Résultat opérationnel net ajusté d'Integrated Power en 2025 : **2215 M$** — 2025 ; Integrated Power (p. 468)
- [o] Légère hausse entre 2024 et 2025 : `calcul` a - b = **42 M$** (tolérance ±max(0.5 ; 1%)) ; a = 2215 M$ (ROAN 2025, 2025), b = 2173 M$ (ROAN 2024, 2024) — 2025 vs 2024 ; Integrated Power (p. 468, 469)
- Note : Vérifié visuellement p469 : tableau « Exercice 2024 », Integrated Power 2 173 M$.

**u-tte-11** (TotalEnergies) : Pourquoi TotalEnergies privilégie-t-elle les projets pétroliers et gaziers à faible coût et à faibles émissions ?  
- [R] Recentrage sur des actifs à point mort bas et à faibles émissions de GES (p. 15, 18)
- [R] Pour financer la transition tout en garantissant un retour attractif à l'actionnaire (p. 15, 18)
- [o] Croissance de la production d'hydrocarbures d'environ 3 % par an, principalement de GNL : **3 %/an** — 5 prochaines années (p. 15, 18)

**u-tte-12** (TotalEnergies) : Sur quels critères TotalEnergies évalue-t-elle l’importance de ses facteurs de risque ?  
- [R] Probabilité d'occurrence (p. 130)
- [R] Niveau d'impact (p. 130)
- [R] Compte tenu des dispositifs de maîtrise en place (p. 130)
- [o] Impact évalué selon des critères financier, stratégique, environnemental, sécurité, image/réputation, juridique et RH (p. 130)

**u-tte-13** (TotalEnergies) : Dans quelles circonstances TotalEnergies utilise-t-elle des estimations pour établir ses indicateurs de durabilité conformément aux normes ESRS ?  
- [R] Quand les données sont difficiles d'accès dans les délais ou peu fiables (p. 294, 295)
- [R] Recours au cas par cas à des estimations demandées par les normes ESRS (p. 294, 295)
- [o] Estimations fondées dans la mesure du possible sur des bases de données reconnues (p. 294, 295)

**u-tte-14** (TotalEnergies, société non nommée, non ambiguë) : Comment les estimations de réserves prouvées d’hydrocarbures sont-elles vérifiées et validées au sein de la Compagnie ?  
- [R] Revue annuelle des réserves de chaque société, menée par l'entité Réserves centrale (p. 568)
- [R] Un groupe d'experts revoit de façon indépendante les variations significatives (p. 568)
- [R] Approbation par le Comité Technique Réserves au-delà d'un seuil (p. 568)
- [R] Le Comité Réserves SEC valide les critères non techniques (p. 568)
- [R] Approbation du Comité Directeur EP puis validation finale par la Direction Générale et le Directeur Financier (p. 568)

**u-tte-15** (TotalEnergies, société non nommée, non ambiguë) : Quelles sont les obligations de publication concernant les paiements effectués au profit des gouvernements dans le cadre des activités extractives ?  
- [R] Rapport des paiements effectués au profit de chaque gouvernement par les sociétés extractives — 2025 (p. 585)
- [R] Détail par montant total, par type de paiement, par projet et par type de paiement pour chaque projet (p. 585)
- [o] Obligation des articles L. 232-6-2 et L. 22-10-37 du Code de commerce (p. 585)

**u-tte-16** (TotalEnergies) : Quelle différence existe-t-il entre le résultat net part TotalEnergies dans les comptes consolidés et le résultat net de TotalEnergies SE dans les comptes sociaux en 2025 ? Précisez les unités et les périmètres comptables.  
- [R] Résultat net part TotalEnergies (comptes consolidés) de 13 127 M$ : **13127 M$** — 2025 (p. 453)
- [R] Résultat net de TotalEnergies SE (comptes sociaux) de 13 721 M€ : **13721 M€** — 2025 (p. 618)
- [R] Unités différentes (dollars contre euros) et périmètres différents (groupe consolidé contre société mère seule) (p. 453, 618)

**u-tte-17** (TotalEnergies) : Quelle proportion de la production nette d’électricité de TotalEnergies provient de sources renouvelables en 2025, et comment cette production totale se situe-t-elle par rapport à l’objectif fixé pour 2030 ?  
- [R] Production nette d'électricité : **48,1 TWh** — 2025 (p. 8, 13)
- [R] Production nette d'électricité d'origine renouvelable : **31,4 TWh** — 2025 (p. 8, 13)
- [R] Part renouvelable de la production nette : `calcul` a / b * 100 = **65,3 %** (tolérance ±max(0.05 ; 1%)) ; a = 31,4 TWh (renouvelable, 2025), b = 48,1 TWh (totale, 2025) — 2025 (p. 8, 13)
- [R] Objectif de production nette d'électricité : **100 à 120 TWh** — 2030 (p. 13, 15)
- Note : Vérifié visuellement p8 : 48,1 TWh dont 31,4 renouvelables et 16,7 flexibles à gaz ; 65 % est un calcul.

**u-tte-18** (TotalEnergies) : Comment TotalEnergies définit-elle son taux de retour à l’actionnaire et quels montants a-t-elle consacrés aux dividendes et aux rachats d’actions en vue de leur annulation en 2025 ?  
- [R] Taux de retour = (dividendes payés + rachats d'actions en vue de leur annulation dans l'année) / CFFO (p. 13, 424, 425, 427)
- [R] Dividendes distribués : **8,1 G$** — 2025 (p. 13)
- [o] Total distribué (dividendes + rachats en vue de l'annulation) : **15,2 G$** — 2025 (p. 425)
- [R] Rachats d'actions en vue de leur annulation : `calcul` a - b = **7,1 G$** (tolérance ±max(0.05 ; 1%)) ; a = 15,2 G$ (total distribué, 2025), b = 8,1 G$ (dividendes, 2025) — 2025 (p. 13, 425)
- [o] CFFO : **27,8 G$** — 2025 (p. 13, 425)
- [o] Taux de retour à l'actionnaire : **55 %** — 2025 (p. 425)
- Note : Vérifié visuellement p425 : note (1), 15,2 G$ = dividendes + rachats en vue de l'annulation, CFFO 27,8 G$, taux 55 %.

**u-tte-19** (TotalEnergies, ambiguë → clarification acceptée) : Comment a évolué la proportion de femmes au Conseil d’administration entre l’exercice 2025 et mars 2026, et quel changement méthodologique affecte cette comparaison ?  
- [R] 45,5 % de femmes au titre de l'exercice 2025 (hors administrateurs représentant les salariés et salariés actionnaires) : **45,5 %** — 2025 (p. 186, 296)
- [R] 54,5 % au 18 mars 2026 : **54,5 %** — 18/03/2026 (p. 186, 296)
- [R] Changement : à partir de 2026, calcul incluant l'administrateur représentant les salariés actionnaires — 2026 (p. 186, 296)
- Note : Vérifié visuellement p186 : note (b), 54,5 % de femmes au 18/03/2026 (nouvelle méthode) ; exercice 2025 : 45,5 % femmes et 54,5 % hommes (ancienne méthode).

**u-tte-20** (TotalEnergies) : Comment TotalEnergies concilie-t-elle son objectif de croissance de la production d’hydrocarbures avec sa stratégie de réduction des émissions de gaz à effet de serre et de développement de l’électricité à l’horizon 2030 ?  
- [R] Croissance des hydrocarbures surtout par le GNL et des projets à bas coût et faibles émissions (p. 15, 17, 18)
- [R] Objectif de réduction nette des émissions Scope 1+2 des installations opérées, par rapport à 2015 : **-40 %** — 2030 (p. 17, 18)
- [R] Objectif de production nette d'électricité : **100 à 120 TWh** — 2030 (p. 15)
- [o] Investissements bas carbone par an : **3 à 4 G$/an** — jusqu'à 2030 (p. 15, 17, 18)
- [o] Croissance de la production d'énergie par an : **4 %/an** — 2024-2030 (p. 15, 17, 18)

**u-sch-01** (Schneider Electric) : Quel est le chiffre d’affaires de Schneider Electric en 2025 et quelle est sa croissance organique par rapport à 2024 ?  
- [R] Chiffre d'affaires de 40 152 M€ (40,2 Md€) : **40152 M€** — 2025 (p. 494)
- [R] Croissance organique de +8,9 % : **8,9 %** — 2025 vs 2024 (p. 5)

**u-sch-02** (Schneider Electric) : Quels sont les trois piliers stratégiques et les deux fondations de la stratégie de Schneider Electric ?  
- [R] Pilier : leadership technologique (p. 4, 9)
- [R] Pilier : différenciation client (p. 4, 9)
- [R] Pilier : excellence opérationnelle (p. 4, 9)
- [R] Fondations : l'humain et le développement durable (p. 4, 9)

**u-sch-03** (Schneider Electric) : Quel score Schneider Electric a-t-il obtenu à la clôture de son programme Schneider Sustainability Impact 2021-2025 ?  
- [R] Score final du SSI 2021-2025 de 8,86/10 : **8,86 /10** — 2025 (p. 36)
- [o] Objectif annuel de 8,88/10 : **8,88 /10** — 2025 (p. 36)

**u-sch-04** (Schneider Electric) : Quelle acquisition a permis à Schneider Electric de renforcer son portefeuille de solutions de refroidissement liquide pour les centres de données ?  
- [R] Acquisition de Motivair (p. 12)

**u-sch-05** (Schneider Electric) : Quels sont les objectifs financiers fixés par Schneider Electric pour l'exercice 2026 ?  
- [R] Croissance organique de l'EBITA ajusté : **10 à 15 %** — 2026 (p. 25)
- [R] Croissance organique du chiffre d'affaires : **7 à 10 %** — 2026 (p. 25)
- [R] Amélioration organique de la marge d'EBITA ajusté : **50 à 80 pb** — 2026 (p. 25)
- [o] Marge d'EBITA ajusté : **19,1 à 19,4 %** — 2026 (p. 25)

**u-sch-06** (Schneider Electric) : Comment Schneider Electric entend-il exploiter les données de ses équipements et de ses opérations pour développer des capacités prédictives fondées sur l’intelligence artificielle ?  
- [R] Data Cube : base de données unifiée (équipements, opérations, écosystème) sur tout le cycle de vie (p. 10, 17)
- [R] Modèles énergétiques et industriels associant intelligence physique et digitale (p. 10, 17)
- [o] Insights prédictifs et actionnables, avec un gain en CapEx et en OpEx (p. 10, 17)

**u-sch-07** (Schneider Electric, ambiguë → clarification acceptée) : Comment le Groupe adapte-t-il son organisation à la fragmentation géopolitique et aux besoins spécifiques des marchés locaux ?  
- [R] Régionalisation de l'organisation (p. 8, 9, 17)
- [R] Proximité client : exécution plus rapide et solutions adaptées aux besoins locaux (p. 8, 9, 17)
- [o] Simplification de l'organisation et décisions plus rapides (p. 8, 9, 17)
- Note : Vérifié visuellement p17 (message du Directeur général, trois piliers).

**u-sch-08** (Schneider Electric) : Quels mécanismes Schneider Electric utilise-t-il pour anticiper les conséquences des événements météorologiques extrêmes sur ses activités industrielles ?  
- [R] Systèmes d'alerte précoce pour les événements météorologiques extrêmes, sur tous les sites de fabrication et de distribution et les principales plateformes logistiques (p. 140)
- [R] Intégrés aux plans de continuité, avec redirection des flux de production (p. 140)
- [R] Analyse de scénarios et évaluations prospectives de vulnérabilité climatique (p. 140)

**u-sch-09** (Schneider Electric, ambiguë → clarification acceptée) : Comment les performances environnementales influencent-elles la rémunération à court et à long terme du Directeur général ?  
- [R] 20 % du STIP dépendent du score SSI : **20 %** (p. 106)
- [R] 25 % des conditions de performance du LTIP liées aux objectifs de réduction carbone : **25 %** (p. 106)

**u-sch-10** (Schneider Electric, ambiguë → clarification acceptée) : Quelles mesures le Groupe met-il en œuvre pour garantir la conformité de ses activités aux réglementations internationales sur les exportations ?  
- [R] Programme de contrôle des exportations, axé sur les données avec des objectifs quantitatifs (p. 374)
- [R] Vérifications : pays sous embargo, entités interdites, biens à double usage, utilisations finales sensibles (p. 374)

**u-sch-11** (Schneider Electric, ambiguë → clarification acceptée) : De combien les charges de restructuration ont-elles augmenté entre 2024 et 2025, en valeur absolue et en pourcentage ?  
- [R] Charges de restructuration en 2024 : **-141 M€** — 2024 (p. 494)
- [R] Charges de restructuration en 2025 : **-287 M€** — 2025 (p. 494)
- [R] Hausse en valeur absolue : `calcul` a - b = **146 M€** (tolérance ±max(0.5 ; 1%)) ; a = 287 M€ (charges 2025, 2025), b = 141 M€ (charges 2024, 2024) — 2025 vs 2024 (p. 494)
- [R] Hausse en pourcentage : `calcul` (a - b) / b * 100 = **103,5 %** (tolérance ±max(0.05 ; 1%)) ; a = 287 M€ (charges 2025, 2025), b = 141 M€ (charges 2024, 2024) — 2025 vs 2024 (p. 494)

**u-sch-12** (Schneider Electric, ambiguë → clarification acceptée) : Comment ont évolué le goodwill et les disponibilités de trésorerie du Groupe entre le 31 décembre 2024 et le 31 décembre 2025 ?  
- [R] Goodwill au 31/12/2024 : **26281 M€** — 31/12/2024 (p. 495)
- [R] Goodwill au 31/12/2025 : **25142 M€** — 31/12/2025 (p. 495)
- [o] Variation du goodwill : `calcul` a - b = **-1139 M€** (tolérance ±max(0.5 ; 1%)) ; a = 25142 M€ (2025, 31/12/2025), b = 26281 M€ (2024, 31/12/2024) (p. 495)
- [R] Trésorerie et équivalents au 31/12/2024 : **6887 M€** — 31/12/2024 (p. 495)
- [R] Trésorerie et équivalents au 31/12/2025 : **4634 M€** — 31/12/2025 (p. 495)
- [o] Variation de la trésorerie : `calcul` a - b = **-2253 M€** (tolérance ±max(0.5 ; 1%)) ; a = 4634 M€ (2025, 31/12/2025), b = 6887 M€ (2024, 31/12/2024) (p. 495)

**u-sch-13** (Schneider Electric, ambiguë → clarification acceptée) : Quelle est la variation du besoin en fonds de roulement en 2025 et quelles sont ses différentes composantes ?  
- [R] Variation du BFR de -617 M€ : **-617 M€** — 2025 (p. 496)
- [R] Créances d'exploitation : -301 M€ : **-301 M€** — 2025 (p. 496)
- [R] Stocks : -366 M€ : **-366 M€** — 2025 (p. 496)
- [R] Dettes d'exploitation : +307 M€ : **307 M€** — 2025 (p. 496)
- [R] Autres actifs et passifs courants : -257 M€ : **-257 M€** — 2025 (p. 496)
- Note : Vérifié visuellement p496 : ligne « Diminution/(augmentation) des créances d'exploitation » (301).

**u-sch-14** (Schneider Electric) : Quelle proportion du capital et des droits de vote de Schneider Electric est détenue par les salariés au 31 décembre 2025 ?  
- [R] Salariés : 3,3 % du capital : **3,3 %** — 31/12/2025 (p. 586)
- [R] 5,9 % des droits de vote : **5,9 %** — 31/12/2025 (p. 586)

**u-sch-15** (Schneider Electric, ambiguë → clarification acceptée) : Comment se décomposent les autres produits et charges financiers en 2025, et quel poste représente la charge la plus importante ?  
- [R] Autres produits et charges financiers, total : **-198 M€** — 2025 (p. 507)
- [R] Le poste de charge le plus important est celui des intérêts financiers liés à IFRS 16 (p. 507)
- [R] Intérêts financiers IFRS 16 : **-62 M€** — 2025 (p. 507)
- [o] Pertes de change : **-47 M€** — 2025 (p. 507)
- [o] Coût financier des retraites : **-43 M€** — 2025 (p. 507)
- [o] Variation de juste valeur : **-22 M€** — 2025 (p. 507)
- [o] Autres : **-18 M€** — 2025 (p. 507)
- [o] Actualisation : **-5 M€** — 2025 (p. 507)
- [o] Hyperinflation : **-4 M€** — 2025 (p. 507)
- [o] Dividendes reçus : **3 M€** — 2025 (p. 507)

**u-sch-16** (Schneider Electric) : Parmi les quatre marchés finaux de Schneider Electric, lequel présente les meilleures perspectives de croissance à horizon 2030, et quels investissements technologiques permettent au Groupe de se positionner sur ce marché ?  
- [R] Centres de données & réseaux : marché au TCAC supérieur à 10 % sur 2025-2030 : **10 %** — 2025-2030 (p. 12, 15)
- [o] 30 % des commandes de 2025 : **30 %** — 2025 (p. 12)
- [R] Portefeuille d'électrification et de refroidissement liquide renforcé par l'acquisition de Motivair (p. 12, 13, 14, 15)

**u-sch-17** (Schneider Electric) : Quels objectifs environnementaux du programme Schneider Sustainability Impact 2021-2025 ont été dépassés, et lesquels n’ont pas été atteints concernant les revenus à impact positif, les émissions évitées chez les clients et les émissions des fournisseurs ?  
- [R] Dépassé : émissions de CO2 économisées ou évitées chez les clients (p. 5, 36)
- [R] Émissions de CO2 économisées ou évitées chez les clients, cumul : **862 Mt** — cumul depuis 2018 (p. 5)
- [o] Ambition émissions économisées ou évitées : **800 Mt** — 2021-2025 (p. 5, 36)
- [R] Dépassé : réduction des émissions des 1 000 principaux fournisseurs (p. 5, 36)
- [R] Réduction des émissions des principaux fournisseurs : **56 %** — 2025 (p. 5)
- [o] Ambition réduction fournisseurs : **50 %** — 2025 (p. 5, 36)
- [R] Non atteint : revenus à impact positif (p. 5, 36)
- [R] Revenus à impact positif : **75 %** — 2025 (p. 5)
- [o] Ambition revenus à impact positif : **80 %** — 2025 (p. 36)
- Note : Vérifié visuellement p5 (infographie) et p36 (tableau SSI, ambitions 80 %, 800 M, 50 %).

**u-sch-18** (Schneider Electric) : Comment expliquer l’écart entre l’EBITA ajusté et le résultat d’exploitation consolidé de Schneider Electric en 2025 ? Détailler les différents ajustements comptables.  
- [R] EBITA ajusté : **7520 M€** — 2025 (p. 494)
- [R] Autres produits et charges d'exploitation : **-77 M€** — 2025 (p. 494, 507)
- [R] Charges de restructuration : **-287 M€** — 2025 (p. 494)
- [o] EBITA : **7156 M€** — 2025 (p. 494)
- [R] Amortissements et dépréciations des incorporels liés aux acquisitions : **-457 M€** — 2025 (p. 494, 507)
- [R] Résultat d'exploitation : **6699 M€** — 2025 (p. 494)
- [o] Écart total entre EBITA ajusté et résultat d'exploitation : `calcul` a - b = **821 M€** (tolérance ±max(0.5 ; 1%)) ; a = 7520 M€ (EBITA ajusté, 2025), b = 6699 M€ (résultat d'exploitation, 2025) — 2025 (p. 494)

**u-sch-19** (Schneider Electric) : Comment Schneider Electric prévoit-il de créer de la valeur pour ses actionnaires à horizon 2030, en combinant sa politique de dividendes, ses rachats d’actions et ses objectifs de performance financière ?  
- [R] Dividende progressif (seize années consécutives de hausse) (p. 5, 25)
- [R] Rachats d'actions d'ici 2030 : **2,5 à 3,5 Md€** — d'ici 2030 (p. 25)
- [o] Notation de crédit de catégorie A et gestion active du portefeuille (p. 5, 25)
- [R] Croissance organique annuelle moyenne du chiffre d'affaires : **7 à 10 %** — 2025-2030 (p. 5, 25)
- [R] Amélioration de la marge d'EBITA ajusté : **250 pb** — 2025-2030 (p. 25)
- [R] Conversion du cash-flow libre, environ : **100 %** — 2025-2030 (p. 25)

**u-sch-20** (Schneider Electric) : Quelle différence existe-t-il entre les résultats financiers de Schneider Electric présentés dans les comptes sociaux et ceux présentés dans les comptes consolidés en 2025, notamment concernant le résultat d’exploitation et le résultat financier ?  
- [R] Résultat d'exploitation, comptes sociaux de Schneider Electric SE : **421 M€** — 2025 ; comptes sociaux (p. 562)
- [R] Résultat d'exploitation, comptes consolidés : **6699 M€** — 2025 ; comptes consolidés (p. 494)
- [R] Résultat financier, comptes sociaux : **2472 M€** — 2025 ; comptes sociaux (p. 494, 562)
- [o] Dividendes reçus des filiales, comptes sociaux : **2502 M€** — 2025 ; comptes sociaux (p. 562)
- [R] Résultat financier, comptes consolidés : **-519 M€** — 2025 ; comptes consolidés (p. 494)
- [o] Périmètres différents : société mère holding contre groupe (p. 494, 562)
- Note : Vérifié visuellement p562 : résultat d'exploitation 421, produits de participation 2 502, résultat financier 2 472 (comptes sociaux).

**u-saf-01** (Safran) : Quel est le chiffre d'affaires ajusté de Safran en 2025 et quelle est sa progression par rapport à 2024 ?  
- [R] Chiffre d'affaires ajusté : **31329 M€** — 2025 (p. 16, 70, 71)
- [R] Croissance publiée par rapport à 2024 : **14,7 %** — 2025 vs 2024 (p. 16, 71)
- [o] Croissance organique : **14,8 %** — 2025 vs 2024 (p. 71)

**u-saf-02** (Safran) : Combien de moteurs LEAP Safran a-t-il livrés en 2025 ?  
- [R] 1 802 moteurs LEAP livrés, un record : **1802 moteurs** — 2025 (p. 6)
- [o] Hausse de 28 % par rapport à 2024 : **28 %** — 2025 vs 2024 (p. 6)

**u-saf-03** (Safran) : Quel est le montant total des dépenses de recherche et développement de Safran en 2025 ?  
- [R] Dépenses totales de R&D (y compris celles vendues aux clients) de 2 080 M€ : **2080 M€** — 2025 (p. 64)
- [o] Contre 1 980 M€ en 2024 : **1980 M€** — 2024 (p. 64)

**u-saf-04** (Safran) : Quelles activités de Collins Aerospace Safran a-t-il acquises en 2025 ?  
- [R] Activités d'actionnement et de commandes de vol de Collins Aerospace — 2025 (p. 8)
- [o] Environ 4 000 collaborateurs : **4000 personnes** (p. 8)

**u-saf-05** (Safran, ambiguë → clarification acceptée) : Quel est le montant du dividende par action proposé au titre de l'exercice 2025 et quelle est sa date de mise en paiement prévue ?  
- [R] Dividende de 3,35 € par action : **3,35 €/action** — au titre de 2025 (p. 498)
- [R] Mise en paiement le 28 mai 2026 : **2026 date** — 28 mai 2026 (p. 498)

**u-saf-06** (Safran) : Quels sont les chiffres d'affaires et les résultats opérationnels courants ajustés des trois divisions de Safran en 2024 et en 2025 ?  
- [R] Propulsion, chiffre d'affaires 2024 : **13652 M€** — 2024 ; Propulsion (p. 73)
- [R] Propulsion, chiffre d'affaires 2025 : **15668 M€** — 2025 ; Propulsion (p. 73)
- [R] Propulsion, ROC ajusté 2024 : **2819 M€** — 2024 ; Propulsion (p. 73)
- [R] Propulsion, ROC ajusté 2025 : **3600 M€** — 2025 ; Propulsion (p. 73)
- [R] Équipements & Défense, chiffre d'affaires 2024 : **10618 M€** — 2024 ; Équipements & Défense (p. 73)
- [R] Équipements & Défense, chiffre d'affaires 2025 : **12302 M€** — 2025 ; Équipements & Défense (p. 73)
- [R] Équipements & Défense, ROC ajusté 2024 : **1298 M€** — 2024 ; Équipements & Défense (p. 73)
- [R] Équipements & Défense, ROC ajusté 2025 : **1565 M€** — 2025 ; Équipements & Défense (p. 73)
- [R] Aircraft Interiors, chiffre d'affaires 2024 : **3037 M€** — 2024 ; Aircraft Interiors (p. 73)
- [R] Aircraft Interiors, chiffre d'affaires 2025 : **3349 M€** — 2025 ; Aircraft Interiors (p. 73)
- [R] Aircraft Interiors, ROC ajusté 2024 : **27 M€** — 2024 ; Aircraft Interiors (p. 73)
- [R] Aircraft Interiors, ROC ajusté 2025 : **108 M€** — 2025 ; Aircraft Interiors (p. 73)

**u-saf-07** (Safran, ambiguë → clarification acceptée) : Quelle division a enregistré la plus forte augmentation en valeur absolue de son cash-flow libre entre 2024 et 2025 ?  
- [R] Équipements & Défense a la plus forte hausse du cash-flow libre (p. 73)
- [R] Équipements & Défense, cash-flow libre 2024 : **569 M€** — 2024 ; Équipements & Défense (p. 73)
- [R] Équipements & Défense, cash-flow libre 2025 : **1093 M€** — 2025 ; Équipements & Défense (p. 73)
- [R] Hausse Équipements & Défense : `calcul` a - b = **524 M€** (tolérance ±max(0.5 ; 1%)) ; a = 1093 M€ (2025, 2025), b = 569 M€ (2024, 2024) — Équipements & Défense (p. 73)
- [o] Hausse Propulsion : `calcul` a - b = **177 M€** (tolérance ±max(0.5 ; 1%)) ; a = 2793 M€ (2025, 2025), b = 2616 M€ (2024, 2024) — Propulsion (p. 73)
- [o] Hausse Aircraft Interiors : `calcul` a - b = **141 M€** (tolérance ±max(0.5 ; 1%)) ; a = 9 M€ (2025, 2025), b = -132 M€ (2024, 2024) — Aircraft Interiors (p. 73)

**u-saf-08** (Safran, ambiguë → clarification acceptée) : Comment se répartissent les dépenses de R&D autofinancées entre les différentes divisions en 2025 ?  
- [R] Propulsion, R&D autofinancée : **676 M€** — 2025 ; Propulsion (p. 73)
- [o] Propulsion, en % du CA : **4,3 %** — 2025 ; Propulsion (p. 73)
- [R] Équipements & Défense, R&D autofinancée : **569 M€** — 2025 ; Équipements & Défense (p. 73)
- [o] Équipements & Défense, en % du CA : **4,6 %** — 2025 ; Équipements & Défense (p. 73)
- [R] Aircraft Interiors, R&D autofinancée : **167 M€** — 2025 ; Aircraft Interiors (p. 73)
- [o] Aircraft Interiors, en % du CA : **5,0 %** — 2025 ; Aircraft Interiors (p. 73)
- [o] Total R&D autofinancée : **1412 M€** — 2025 (p. 73)
- [o] Total, en % du CA : **4,5 %** — 2025 (p. 73)

**u-saf-09** (Safran) : Quelle part du capital et des droits de vote exerçables de Safran est détenue respectivement par l'État et les salariés au 31 décembre 2025 ?  
- [R] État : part du capital : **11,72 %** — 31/12/2025 ; État (p. 488)
- [R] État : part des droits de vote exerçables : **18,35 %** — 31/12/2025 ; État (p. 488)
- [R] Salariés : part du capital : **5,55 %** — 31/12/2025 ; salariés (p. 488)
- [R] Salariés : part des droits de vote exerçables : **8,57 %** — 31/12/2025 ; salariés (p. 488)

**u-saf-10** (Safran, ambiguë → clarification acceptée) : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?  
- [R] Scope 3 brut total : **119352341 tCO2eq** — 2018 (p. 385)
- [R] Scope 3 brut total : **67552741 tCO2eq** — 2024 (p. 385)
- [R] Scope 3 brut total : **77219205 tCO2eq** — 2025 (p. 385)
- [R] Variation 2025 par rapport à 2018 : **-35,3 %** — 2025 vs 2018 (p. 385)
- [R] Variation 2025 par rapport à 2024 : **14,3 %** — 2025 vs 2024 (p. 385)

**u-saf-11** (Safran) : Pourquoi le chiffre d'affaires consolidé de Safran en 2025 diffère-t-il de son chiffre d'affaires ajusté ?  
- [R] Chiffre d'affaires consolidé : **31189 M€** — 2025 ; consolidé (p. 68)
- [R] Chiffre d'affaires ajusté : **31329 M€** — 2025 ; ajusté (p. 68)
- [R] Écart : **140 M€** — 2025 (p. 68)
- [R] Écart dû à la revalorisation du chiffre d'affaires au cours couvert (couvertures de change) (p. 68)

**u-saf-12** (Safran, ambiguë → clarification acceptée) : Quels éléments expliquent l'écart entre le résultat opérationnel courant ajusté et le résultat opérationnel ajusté en 2025 ?  
- [o] ROC ajusté : **5197 M€** — 2025 (p. 72)
- [o] Résultat opérationnel ajusté : **4718 M€** — 2025 (p. 72)
- [R] Éléments non récurrents, total : **-479 M€** — 2025 (p. 72)
- [R] Charges de dépréciation : **-423 M€** — 2025 (p. 72)
- [R] Dont moins-value liée à la vente de Safran Passenger Innovation : **-244 M€** — 2025 (p. 72)
- [R] Dont pertes de valeur sur programmes : **-178 M€** — 2025 (p. 72)
- [o] Moins-values de cession d'activités : **-17 M€** — 2025 (p. 72)
- [o] Autres éléments non opérationnels inhabituels et significatifs (M&A, restructuration) : **-39 M€** — 2025 (p. 72)
- Note : Vérifié visuellement p72 : -479 = -17 (cessions) -423 (dépréciation) -39 (autres) ; les -244 (Safran Passenger Innovation) et -178 (programmes) sont dans la ligne dépréciation.

**u-saf-13** (Safran, société non nommée, non ambiguë) : Pourquoi les activités acquises auprès de Collins Aerospace sont-elles exclues du périmètre de l'État de durabilité 2025 ?  
- [R] Entités acquises fin juillet 2025, en cours d'intégration dans le périmètre de reporting extra-financier — 2025 (p. 348)
- [R] Part des effectifs du Groupe, moins de : **4 %** — 31/12/2025 (p. 348)
- [R] Part du chiffre d'affaires du Groupe, moins de : **2 %** — 31/12/2025 (p. 348)
- [o] Procédés faiblement émissifs (p. 348)
- [o] Intégration à compter du prochain exercice (p. 348)

**u-saf-14** (Safran) : Sur quels principes repose la politique de couverture du risque de change de Safran ?  
- [R] Protéger la performance économique des fluctuations aléatoires du dollar US (p. 250, 330)
- [R] Optimiser la qualité des couvertures, sans remettre en cause le premier principe (p. 250, 330)
- [R] Donner de la visibilité sur le taux de change appliqué dans les comptes (p. 250, 330)

**u-saf-15** (Safran, ambiguë → clarification acceptée) : Pour quelles raisons la biodiversité n'a-t-elle pas été considérée comme un enjeu matériel au sens de la CSRD ?  
- [R] Analyse de double matérialité : dépendances et impacts jugés « modérés » (p. 369)
- [R] Consultation des parties prenantes internes et externes, et analyses spécifiques (p. 369)
- [o] Le sujet reste suivi par le Groupe (p. 369)

**u-saf-16** (Safran, société non nommée, non ambiguë) : Compare les projets de centres de maintenance des moteurs LEAP à Casablanca et à Hyderabad en matière de superficie, de capacité annuelle et de calendrier opérationnel.  
- [R] Casablanca : superficie : **25000 m²** — Casablanca (p. 9)
- [R] Casablanca : capacité : **150 moteurs/an** — Casablanca (p. 9)
- [R] Casablanca : mise en service prévue : **2027 année** — 2027 ; Casablanca (p. 9)
- [R] Hyderabad : superficie : **45000 m²** — Hyderabad (p. 9)
- [R] Hyderabad : capacité à terme : **300 moteurs LEAP/an** — Hyderabad (p. 9)
- [R] Hyderabad est déjà inauguré (2025) — Hyderabad (p. 9)
- [o] Hyderabad est le plus grand centre MRO LEAP de Safran (p. 9)
- [o] Casablanca : emplois créés d'ici 2030 : **600 emplois** — 2030 ; Casablanca (p. 9)

**u-saf-17** (Safran) : Quels facteurs ont conduit Safran à revoir à la hausse ses ambitions financières pour 2028 et quels sont les nouveaux objectifs de résultat opérationnel courant et de cash-flow libre cumulé ?  
- [R] Facteurs : vigueur de l'après-vente moteurs civils et dynamique de la défense (p. 17, 74)
- [R] Nouvel objectif de ROC ajusté : **7 à 7,5 Md€** — 2028 (p. 17, 74)
- [o] Ancien objectif de ROC ajusté : **6,0 à 6,5 Md€** — 2028 (p. 17)
- [R] Nouvel objectif de cash-flow libre cumulé, environ : **21 Md€** — 2024-2028 (p. 17, 74)
- [o] Ancien objectif de cash-flow libre cumulé : **15 à 17 Md€** — 2024-2028 (p. 17, 74)
- [o] Malgré les droits de douane américains et la contribution exceptionnelle française (p. 17, 74)

**u-saf-18** (Safran) : Comment les activités de services contribuent-elles au modèle économique de Safran et quelle est leur importance relative dans chacune des trois divisions ?  
- [R] Plus de 50 % d'activités de services dans le Groupe : un modèle résilient : **50 %** — 2025 (p. 11, 14)
- [R] Services : 65 % du CA de Propulsion : **65 %** — 2025 (p. 11, 17)
- [R] Services : 39 % du CA d'Équipements & Défense : **39 %** — 2025 (p. 11, 14)
- [R] Services : 37 % du CA d'Aircraft Interiors : **37 %** — 2025 (p. 11)

**u-saf-19** (Safran) : Quels sont les principaux risques susceptibles d'affecter les perspectives financières de Safran pour 2026 et quelles hypothèses ont été retenues pour établir ces perspectives ?  
- [R] Principal facteur de risque : capacité de production de la chaîne d'approvisionnement — 2026 (p. 16, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330)
- [R] Hypothèse : hausse des livraisons LEAP, environ : **15 %** — 2026 (p. 16)
- [R] Hypothèse : hausse des pièces de rechange moteurs civils, environ (en dollars US) : **15 %** — 2026 (p. 16)
- [R] Hypothèse : hausse des services moteurs civils, environ (en dollars US) : **20 %** — 2026 (p. 16)
- [o] Hypothèse : cours spot EUR/USD : **1,15 $ pour 1 €** — 2026 (p. 16)

**u-saf-20** (Safran, ambiguë → clarification acceptée) : Comment expliquer que les émissions absolues liées à l'utilisation des produits vendus aient augmenté entre 2024 et 2025 alors que leur intensité carbone a diminué sur la même période ?  
- [R] Émissions absolues de l'utilisation des produits vendus : **63,4 MtCO2eq** — 2024 (p. 387)
- [R] Émissions absolues de l'utilisation des produits vendus : **72,6 MtCO2eq** — 2025 (p. 387)
- [o] Hausse des émissions absolues : **14,5 %** — 2025 vs 2024 (p. 385)
- [R] Intensité des émissions de l'utilisation des produits vendus : **5,05 gCO2eq/siège.km** — 2024 (p. 385)
- [R] Intensité des émissions de l'utilisation des produits vendus : **4,67 gCO2eq/siège.km** — 2025 (p. 385)
- [o] Variation de l'intensité : **-7,5 %** — 2025 vs 2024 (p. 385)
- [R] Hausse des livraisons d'avions après une année 2024 pénalisée par la baisse des livraisons Boeing (p. 385, 386, 387, 388, 389, 390, 391)
- [R] L'intensité (gCO2eq/siège.km) baisse : les émissions sont rapportées à un volume de sièges.km plus élevé (p. 385, 386, 387, 388, 389, 390, 391)
- Note : Vérifié visuellement p385 (tableau) et p386 (2024 pénalisée par la baisse des livraisons Boeing).

**u-lvmh-01** (LVMH) : Quel est le chiffre d'affaires de LVMH en 2025 et quelle est son évolution par rapport à 2024 ?  
- [R] Ventes : **80807 M€** — 2025 (p. 4)
- [o] Ventes : **84683 M€** — 2024 (p. 4)
- [R] Variation publiée : **-5 %** — 2025 vs 2024 (p. 4)
- [R] Variation organique : **-1 %** — 2025 vs 2024 (p. 4)

**u-lvmh-02** (LVMH, ambiguë → clarification acceptée) : Quel est le résultat net part du Groupe en 2025 ?  
- [R] Résultat net part du Groupe : **10878 M€** — 2025 (p. 5)
- [o] Résultat net part du Groupe : **12550 M€** — 2024 (p. 5)
- [o] Variation : **-13 %** — 2025 vs 2024 (p. 4)

**u-lvmh-03** (LVMH) : Quelle participation Diageo détient-il dans Moët Hennessy ?  
- [R] Diageo détient 34 % de Moët Hennessy : **34 %** — 31/12/2025 (p. 8, 14)

**u-lvmh-04** (LVMH) : Combien d'ateliers de fabrication de produits finis de maroquinerie Louis Vuitton possède-t-il en 2025 et comment sont-ils répartis géographiquement ?  
- [R] Ateliers de produits finis de maroquinerie Louis Vuitton : **29 ateliers** — 2025 ; Louis Vuitton (p. 16, 267)
- [R] Dont en France : **18 ateliers** — 2025 ; Louis Vuitton (p. 16, 267)
- [R] Dont en Espagne : **4 ateliers** — 2025 ; Louis Vuitton (p. 16, 267)
- [R] Dont aux États-Unis : **4 ateliers** — 2025 ; Louis Vuitton (p. 16, 267)
- [R] Dont en Italie : **3 ateliers** — 2025 ; Louis Vuitton (p. 16, 267)
- Note : Vérifié visuellement p16 : nombres écrits en lettres (vingt-neuf, dix-huit, quatre, quatre, trois).

**u-lvmh-05** (LVMH) : Quels sont les trois comités constitués au sein du Conseil d'administration de LVMH ?  
- [R] Comité d'audit de la performance (p. 16, 267)
- [R] Comité des rémunérations (p. 16, 267)
- [R] Comité durabilité et gouvernance (p. 16, 267)

**u-lvmh-06** (LVMH, ambiguë → clarification acceptée) : Quel groupe d'activités a enregistré la plus forte croissance organique de ses ventes en 2025 ?  
- [R] Distribution sélective : +4 % de croissance organique, la plus forte : **4 %** — 2025 (p. 4, 12, 14)

**u-lvmh-07** (LVMH, société non nommée, non ambiguë) : Comment la marge opérationnelle de l'activité Vins et Spiritueux a-t-elle évolué entre 2023 et 2025 ?  
- [R] Marge opérationnelle Vins et Spiritueux de 31,9 % en 2023 : **31,9 %** — 2023 (p. 14)
- [R] 23,1 % en 2024 : **23,1 %** — 2024 (p. 14)
- [R] 19,0 % en 2025 : baisse continue : **19,0 %** — 2025 (p. 14)

**u-lvmh-08** (LVMH) : Quelle zone géographique possède le plus grand nombre de boutiques LVMH au 31 décembre 2025 ?  
- [R] Asie (hors Japon) : 1 905 boutiques, la zone la plus dotée : **1905 boutiques** — 31/12/2025 (p. 4)

**u-lvmh-09** (LVMH) : Comment la part de marché de Hennessy dans les expéditions de cognac a-t-elle évolué entre 2023 et 2025 ?  
- [R] Part de marché de Hennessy : **48,7 %** — 2023 ; Hennessy (p. 12)
- [R] Part de marché de Hennessy : **53,7 %** — 2024 ; Hennessy (p. 12)
- [R] Part de marché de Hennessy : **47,9 %** — 2025 ; Hennessy (p. 12)

**u-lvmh-10** (LVMH, ambiguë → clarification acceptée) : Quels sont les résultats obtenus en 2025 concernant la réduction des émissions de GES des scopes 1 et 2 et du scope 3, et quels sont les objectifs correspondants pour 2030 ?  
- [R] Scopes 1 et 2 : réduction par rapport à 2023 : **-37 %** — 2025 (p. 63)
- [R] Scopes 1 et 2 : objectif : **-68 %** — 2030 (p. 63)
- [R] Scope 3 pratiques agricoles : réduction : **-4,3 %** — 2025 (p. 63)
- [R] Scope 3 pratiques agricoles : objectif : **-27 %** — 2030 (p. 63)
- [R] Scope 3 processus industriels : réduction : **-15,8 %** — 2025 (p. 63)
- [R] Scope 3 processus industriels : objectif : **-23 %** — 2030 (p. 63)
- Note : Vérifié visuellement p63 : objectif scope 3 processus industriels -23 % (2030).

**u-lvmh-11** (LVMH, ambiguë → clarification acceptée) : Quelle est la différence entre le résultat net consolidé et le résultat net part du Groupe en 2025, en termes de montant ?  
- [R] Résultat net consolidé de 11 222 M€ : **11222 M€** — 2025 (p. 5, 323)
- [R] Résultat net part du Groupe de 10 878 M€ : **10878 M€** — 2025 (p. 5, 323)
- [R] Écart de 344 M€ (part des minoritaires) : **344 M€** — 2025 (p. 323)
- Note : Une valeur au moins se trouve hors des pages de référence existantes (evidence_pages complétées).

**u-lvmh-12** (LVMH) : Quels facteurs expliquent l'écart entre la variation publiée et la variation organique des ventes de LVMH en 2025 ?  
- [R] Variation publiée des ventes : **-5 %** — 2025 (p. 4, 63, 320)
- [R] Variation organique des ventes : **-1 %** — 2025 (p. 4, 63, 320)
- [R] Effet des parités monétaires, environ : **-3 points** — 2025 (p. 4, 5, 63, 320)
- [o] Devises concernées : dollar US, renminbi, won, yen (p. 4, 5, 63, 320)
- [R] Effet de périmètre négligeable (p. 4, 5, 63, 320)

**u-lvmh-13** (LVMH, société non nommée, non ambiguë) : Quelle est la différence entre l'évolution des prélèvements d'eau pour les besoins agricoles et celle pour les besoins process en 2025, par rapport à 2019 ?  
- [R] Prélèvements d'eau pour les besoins process, par rapport à 2019 : **-19 %** — 2025 (p. 4, 63)
- [R] Prélèvements d'eau pour les besoins agricoles, par rapport à 2019 : **9,4 %** — 2025 (p. 63)
- [o] Écart entre les deux évolutions : `calcul` a - b = **28,4 points** (tolérance ±max(0.05 ; 1%)) ; a = 9,4 % (agricole, 2025), b = -19 % (process, 2025) — 2025 (p. 4, 63)
- [o] Objectif pour chacun, par rapport à 2019 : **-30 %** — 2030 (p. 63)

**u-lvmh-14** (LVMH) : Quels risques sont classés comme critiques dans la cartographie des risques de LVMH et quelles mesures sont mises en place pour gérer le risque de change ?  
- [R] Risques critiques : produits ou communication en inadéquation avec l'image des Maisons (p. 228, 237, 238)
- [R] Environnement géopolitique et économique (p. 228, 237, 238)
- [R] Environnement (p. 228, 237, 238)
- [R] Risque de change (p. 228, 237, 238)
- [R] Gestion du change : stratégie centralisée de couverture, séparation des fonctions, décisions présentées au Comité exécutif et au Comité d'audit (p. 228, 237, 238)

**u-lvmh-15** (LVMH, société non nommée, non ambiguë) : Quelles Maisons présentent des actifs incorporels dont la valeur comptable est proche de leur valeur recouvrable, et quelle serait la dépréciation en cas de hausse d'un point du taux d'actualisation après impôt ?  
- [R] Tiffany et TAG Heuer (Montres et Joaillerie) — 31/12/2025 (p. 358)
- [o] Actifs incorporels concernés de 15 131 M€ : **15131 M€** — 31/12/2025 (p. 358)
- [R] Dépréciation de 1 667 M€ en cas de hausse d'un point du taux d'actualisation après impôt : **1667 M€** — 31/12/2025 (p. 358)

**u-lvmh-16** (LVMH, ambiguë → clarification acceptée) : Comment expliquer l'augmentation du cash flow disponible d'exploitation en 2025 malgré la diminution du résultat opérationnel courant ?  
- [R] Cash flow disponible d'exploitation : **11333 M€** — 2025 (p. 5, 326)
- [R] Cash flow disponible d'exploitation : **10478 M€** — 2024 (p. 5)
- [o] Résultat opérationnel courant : **19571 M€** — 2024 (p. 4)
- [o] Résultat opérationnel courant : **17755 M€** — 2025 (p. 4)
- [R] Effet favorable de la variation du besoin en fonds de roulement (p. 4, 5, 326)
- [R] Baisse des investissements d'exploitation (p. 4, 5, 326)
- [o] Moindre impôt payé (p. 4, 5, 326)
- Note : Vérifié visuellement p5 (graphique) : cash flow disponible d'exploitation 10 478 (2024) et 11 333 (2025).

**u-lvmh-17** (LVMH) : Quel groupe d'activités a le plus contribué à la diminution du résultat opérationnel courant de LVMH entre 2024 et 2025, en valeur absolue ?  
- [R] Mode et Maroquinerie est le groupe d'activités qui a le plus contribué à la baisse (p. 4, 322)
- [R] Mode et Maroquinerie, ROC : **15230 M€** — 2024 ; Mode et Maroquinerie (p. 4, 322)
- [R] Mode et Maroquinerie, ROC : **13209 M€** — 2025 ; Mode et Maroquinerie (p. 4, 322)
- [R] Baisse du ROC de Mode et Maroquinerie : `calcul` a - b = **-2021 M€** (tolérance ±max(0.5 ; 1%)) ; a = 13209 M€ (2025, 2025), b = 15230 M€ (2024, 2024) — Mode et Maroquinerie (p. 4, 322)
- [o] ROC du Groupe : **19571 M€** — 2024 (p. 4, 322)
- [o] ROC du Groupe : **17755 M€** — 2025 (p. 4, 322)

**u-lvmh-18** (LVMH, société non nommée, non ambiguë) : Quel est le chiffre d'affaires par salarié des activités Mode et Maroquinerie et Distribution sélective en 2025, en utilisant les effectifs au 31 décembre ?  
- [R] Chiffre d'affaires par salarié, Mode et Maroquinerie : `calcul` a / b * 1000 = **518,9 k€ par salarié** (tolérance ±max(0.05 ; 1%)) ; a = 37770 M€ (ventes, 2025), b = 72795 salariés (effectif au 31/12, 31/12/2025) — 2025 ; Mode et Maroquinerie (p. 4, 145)
- [R] Chiffre d'affaires par salarié, Distribution sélective : `calcul` a / b * 1000 = **308,8 k€ par salarié** (tolérance ±max(0.05 ; 1%)) ; a = 18348 M€ (ventes, 2025), b = 59416 salariés (effectif au 31/12, 31/12/2025) — 2025 ; Distribution sélective (p. 4, 145)

**u-lvmh-19** (LVMH) : Comment la dette financière nette de LVMH a-t-elle évolué entre 2024 et 2025, et de quelles ressources le Groupe dispose-t-il pour couvrir son risque de liquidité ?  
- [R] Dette financière nette : **9228 M€** — 31/12/2024 (p. 325)
- [R] Dette financière nette : **6857 M€** — 31/12/2025 (p. 325)
- [o] Baisse de la dette financière nette : `calcul` a - b = **-2371 M€** (tolérance ±max(0.5 ; 1%)) ; a = 6857 M€ (2025, 31/12/2025), b = 9228 M€ (2024, 31/12/2024) (p. 325)
- [o] Dette nette / capitaux propres : **13,3 %** — 31/12/2024 (p. 325)
- [o] Dette nette / capitaux propres : **9,9 %** — 31/12/2025 (p. 325)
- [R] Trésorerie, équivalents et placements : **13,5 Md€** — 31/12/2025 (p. 238, 325)
- [R] Lignes de crédit confirmées non tirées : **10,8 Md€** — 31/12/2025 (p. 238, 325)

**u-lvmh-20** (LVMH, société non nommée, non ambiguë) : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?  
- [R] Ventes Vins et Spiritueux : **6602 M€** — 2023 ; Vins et Spiritueux (p. 14)
- [R] Ventes Vins et Spiritueux : **5862 M€** — 2024 ; Vins et Spiritueux (p. 14)
- [R] Ventes Vins et Spiritueux : **5358 M€** — 2025 ; Vins et Spiritueux (p. 14)
- [R] Marge opérationnelle Vins et Spiritueux : **31,9 %** — 2023 ; Vins et Spiritueux (p. 14)
- [R] Marge opérationnelle Vins et Spiritueux : **23,1 %** — 2024 ; Vins et Spiritueux (p. 14)
- [R] Marge opérationnelle Vins et Spiritueux : **19,0 %** — 2025 ; Vins et Spiritueux (p. 14)
- [R] Part de marché champagne : **22,9 %** — 2023 ; Moët Hennessy champagne (p. 12)
- [R] Part de marché champagne : **22,6 %** — 2024 ; Moët Hennessy champagne (p. 12)
- [R] Part de marché champagne : **22,1 %** — 2025 ; Moët Hennessy champagne (p. 12)
- [R] Part de marché Hennessy (cognac) : **48,7 %** — 2023 ; Hennessy (p. 12)
- [R] Part de marché Hennessy (cognac) : **53,7 %** — 2024 ; Hennessy (p. 12)
- [R] Part de marché Hennessy (cognac) : **47,9 %** — 2025 ; Hennessy (p. 12)
- [R] Difficultés 2026 : taxes aux États-Unis (p. 12, 14, 15)
- [R] Difficultés 2026 : mesures anti-dumping en Chine (p. 12, 14, 15)
- [R] Difficultés 2026 : effets de change défavorables (p. 12, 14, 15)

