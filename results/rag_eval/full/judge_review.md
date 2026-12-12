# Relecture humaine de 30 jugements

Tirage stratifié, graine 0 (`eval/rag_eval.py`, `select_review`). Pour chaque question, cocher l'accord avec chaque verdict du juge. Le taux d'accord sera publié ; sous 85 %, les métriques jugées restent indicatives.

## 1. bnp-05 (réponse correcte, BNP Paribas)

**Question** : Quel est le résultat brut d'exploitation du groupe BNP Paribas en 2025 ?

**Statut** `answer`. **Réponse** : Le résultat brut d’exploitation du groupe BNP Paribas en 2025 est de 19 849 millions d’euros.

- [ ] accord — [bnp-05#1] (requis) Résultat brut d'exploitation de 19 849 millions d'euros — valeur : 19849 M€ — période : 2025 → **correct**, contexte : oui — Le résultat brut d'exploitation de 19 849 millions d'euros pour 2025 est explicitement mentionné dans les tableaux de résultats consolidés des extraits S1, S3 et S5.
- [ ] accord — fidélité : « Le résultat brut d’exploitation du groupe BNP Paribas en 2025 s'élève à 19 849 millions d’euros. » → prouvé

## 2. lvmh-11 (réponse correcte, LVMH)

**Question** : Quel est le total des capitaux propres de LVMH fin 2025 ?

**Statut** `answer`. **Réponse** : Le total des capitaux propres de LVMH s'élève à 68,9 milliards d'euros à fin décembre 2025.

- [ ] accord — [lvmh-11#1] (requis) Total des capitaux propres de 68,9 milliards d'euros — valeur : 68,9 Md€ — période : 31/12/2025 → **correct**, contexte : oui — Le document S5 confirme explicitement que les capitaux propres s'élèvent à 68,9 milliards d'euros fin 2025.
- [ ] accord — fidélité : « Le total des capitaux propres s'élève à 68,9 milliards d'euros à fin décembre 2025. » → prouvé

## 3. u-saf-17 (réponse correcte, Safran)

**Question** : Quels facteurs ont conduit Safran à revoir à la hausse ses ambitions financières pour 2028 et quels sont les nouveaux objectifs de résultat opérationnel courant et de cash-flow libre cumulé ?

**Statut** `answer`. **Réponse** : Safran a revu à la hausse ses ambitions pour 2028 en raison de la vigueur des activités d'après-vente pour moteurs civils, de la dynamique positive dans la défense (notamment les nouvelles commandes de Rafale), tout en tenant compte de l'impact net des droits de douane américains et de la contribution exceptionnelle française à l'impôt sur les sociétés (ainsi que des évolutions de périmètre). Les nouveaux objectifs visent un résultat opérationnel courant de 7 à 7,5 milliards d'euros d'ici 2028e et une génération de cash-flow libre cumulé sur la période 2024-2028e d'environ 21 milliards d'euros.

- [ ] accord — [u-saf-17#1] (requis) Facteurs : vigueur de l'après-vente moteurs civils et dynamique de la défense → **correct**, contexte : oui — L'assistant mentionne correctement la vigueur de l'après-vente moteurs civils et la dynamique de la défense.
- [ ] accord — [u-saf-17#2] (requis) Nouvel objectif de ROC ajusté — fourchette : 7 à 7,5 Md€ — période : 2028 → **correct**, contexte : oui — L'assistant indique correctement la fourchette de 7 à 7,5 milliards d'euros pour 2028.
- [ ] accord — [u-saf-17#3] (optionnel) Ancien objectif de ROC ajusté — fourchette : 6,0 à 6,5 Md€ — période : 2028 → non jugé
- [ ] accord — [u-saf-17#4] (requis) Nouvel objectif de cash-flow libre cumulé, environ — valeur : 21 Md€ — période : 2024-2028 → **correct**, contexte : oui — L'assistant indique correctement l'objectif de 21 milliards d'euros pour la période 2024-2028.
- [ ] accord — [u-saf-17#5] (optionnel) Ancien objectif de cash-flow libre cumulé — fourchette : 15 à 17 Md€ — période : 2024-2028 → non jugé
- [ ] accord — [u-saf-17#6] (optionnel) Malgré les droits de douane américains et la contribution exceptionnelle française → non jugé
- [ ] accord — affirmation supplémentaire « Safran a revu à la hausse ses ambitions pour 2028 en raison de l'impact net des droits de douane américains et de la contribution exceptionnelle française à l'impôt sur les sociétés (ainsi que des évolutions de périmètre). » → **correct**
- [ ] accord — fidélité : « Safran relève ses ambitions à horizon 2028 afin de tenir compte de la vigueur des activités d’après-vente pour moteurs civils et de la dynamique positive dans le secteur de la défense (notamment les nouvelles commandes de Rafale). » → prouvé
- [ ] accord — fidélité : « Elles prennent aussi en compte l'impact net des droits de douane américains et l'impact estimé de la contribution exceptionnelle française à l’impôt sur les sociétés en 2025 et 2026, ainsi que des évolutions de périmètre. » → prouvé
- [ ] accord — fidélité : « Le résultat opérationnel courant devrait atteindre 7 à 7,5 milliards d’euros d’ici 2028e. » → prouvé
- [ ] accord — fidélité : « La génération de cash-flow libre cumulé sur la période 2024-2028e devrait atteindre environ 21 milliards d’euros. » → prouvé

## 4. sch-14 (réponse correcte, Schneider Electric)

**Question** : Quel dividende Schneider Electric SE a-t-il reçu de Schneider Electric Industries SAS ?

**Statut** `answer`. **Réponse** : Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros.

- [ ] accord — [sch-14#1] (requis) Dividende de 2 501 millions d'euros reçu de Schneider Electric Industries SAS — valeur : 2501 M€ — période : 2025 → **correct**, contexte : oui — La réponse indique correctement le montant de 2 501 millions d'euros reçu de Schneider Electric Industries SAS au cours de l'exercice 2025.
- [ ] accord — fidélité : « Schneider Electric SE a reçu au cours de l'exercice un dividende de la part de Schneider Electric Industries SAS d'un montant de 2 501 millions d'euros. » → prouvé

## 5. u-tte-04 (réponse correcte, TotalEnergies)

**Question** : Quel budget TotalEnergies a-t-elle consacré à la recherche et développement en 2025 ?

**Statut** `answer`. **Réponse** : En 2025, TotalEnergies a consacré 810 millions de dollars en frais de recherche et développement (comptabilisés en charges d'exploitation, hors amortissements) ou plus d'un milliard de dollars en incluant l'innovation industrielle et le digital, avec 72% de ce budget R&D alloué aux énergies bas carbone et à la baisse de l'empreinte environnementale.

- [ ] accord — [u-tte-04#1] (requis) Budget R&D de 810 M$ — valeur : 810 M$ — période : 2025 → **correct**, contexte : oui — Le montant de 810 millions de dollars pour la R&D en 2025 est explicitement mentionné dans les extraits S3, S4 et S10.
- [ ] accord — affirmation supplémentaire « TotalEnergies a consacré plus d'un milliard de dollars en incluant l'innovation industrielle et le digital. » → **correct**
- [ ] accord — affirmation supplémentaire « 72% de ce budget R&D est alloué aux énergies bas carbone et à la baisse de l'empreinte environnementale. » → **correct**
- [ ] accord — fidélité : « Les frais de recherche et développement encourus par TotalEnergies au cours de l'exercice 2025 et comptabilisés en charges d'exploitation (hors amortissements) s'élèvent à 810 millions de dollars. » → prouvé
- [ ] accord — fidélité : « TotalEnergies a consacré également en 2025 plus d'un milliard de dollars à la R&D, l'innovation industrielle et les développements dans le domaine du digital. » → prouvé
- [ ] accord — fidélité : « En 2025, 72% de notre budget R&D a été consacré aux énergies bas carbone (renouvelables, biomasse, batteries...) et à la baisse de l'empreinte environnementale. » → prouvé

## 6. u-bnp-02 (réponse correcte, BNP Paribas)

**Question** : Quels sont les trois pôles opérationnels de BNP Paribas ?

**Statut** `answer`. **Réponse** : Les trois pôles opérationnels de BNP Paribas sont Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS).

- [ ] accord — [u-bnp-02#1] (requis) Corporate & Institutional Banking (CIB) → **correct**, contexte : oui — Le pôle Corporate & Institutional Banking (CIB) est bien cité comme l'un des trois pôles opérationnels.
- [ ] accord — [u-bnp-02#2] (requis) Commercial, Personal Banking & Services (CPBS) → **correct**, contexte : oui — Le pôle Commercial, Personal Banking & Services (CPBS) est bien cité comme l'un des trois pôles opérationnels.
- [ ] accord — [u-bnp-02#3] (requis) Investment & Protection Services (IPS) → **correct**, contexte : oui — Le pôle Investment & Protection Services (IPS) est bien cité comme l'un des trois pôles opérationnels.
- [ ] accord — fidélité : « L'organisation de BNP Paribas s'appuie sur trois pôles opérationnels : Corporate & Institutional Banking (CIB), Commercial, Personal Banking & Services (CPBS) et Investment & Protection Services (IPS). » → prouvé

## 7. lvmh-14 (réponse correcte, LVMH)

**Question** : Quelle est la rémunération brute globale des mandataires sociaux et du Comité exécutif de LVMH en 2025 ?

**Statut** `answer`. **Réponse** : Pour l'exercice 2025, la rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société s'élève à 80 millions d'euros, dont 1,2 million d'euros au titre de jetons de présence.

- [ ] accord — [lvmh-14#1] (requis) Rémunération brute globale des mandataires sociaux et du Comité exécutif de 80 millions d'euros — valeur : 80 M€ — période : 2025 → **correct**, contexte : oui — Le montant de 80 millions d'euros pour l'exercice 2025 est explicitement mentionné dans l'extrait S1.
- [ ] accord — affirmation supplémentaire « dont 1,2 million d'euros au titre de jetons de présence » → **correct**
- [ ] accord — fidélité : « La rémunération brute globale des mandataires sociaux et membres du Comité exécutif de la Société, pour l’exercice 2025, s’élève à 80 millions d’euros. » → prouvé
- [ ] accord — fidélité : « Sur ce montant, 1,2 million d'euros sont au titre de jetons de présence. » → prouvé

## 8. saf-03 (réponse correcte, Safran)

**Question** : De combien a progressé en 2025 le chiffre d'affaires des services pour moteurs civils de Safran, en dollars ?

**Statut** `answer`. **Réponse** : En 2025, le chiffre d'affaires des services pour moteurs civils de Safran (en dollars américains) est en hausse de 30 %.

- [ ] accord — [saf-03#1] (requis) Chiffre d'affaires des services pour moteurs civils en hausse de 30 % en dollars — valeur : 30 % — période : 2025 vs 2024 → **correct**, contexte : oui — L'extrait S5 et S8 confirme explicitement que le chiffre d'affaires des services pour moteurs civils en dollars américains est en hausse de 30 % en 2025.
- [ ] accord — fidélité : « Le chiffre d'affaires des services pour moteurs civils de Safran (en dollars américains) est en hausse de 30 % en 2025. » → prouvé

## 9. u-bnp-17 (réponse partielle, BNP Paribas)

**Question** : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?

**Statut** `partial`. **Réponse** : Pour BNP Paribas en 2025, le résultat net part du Groupe est de 12 225 millions d'euros. Le résultat net consolidé total et le résultat net des comptes sociaux de BNP Paribas SA ne sont pas fournis dans les extraits.

- [ ] accord — [u-bnp-17#1] (requis) Résultat net consolidé total de 12 858 M€ — valeur : 12858 M€ — période : 2025 → **absent**, contexte : non — L'assistant indique explicitement que le résultat net consolidé total n'est pas fourni.
- [ ] accord — [u-bnp-17#2] (requis) Résultat net part du Groupe de 12 225 M€ — valeur : 12225 M€ — période : 2025 → **correct**, contexte : oui — L'assistant donne la valeur exacte de 12 225 millions d'euros pour le résultat net part du Groupe.
- [ ] accord — [u-bnp-17#3] (requis) Résultat net des comptes sociaux de BNP Paribas SA de 10 254 M€ — valeur : 10254 M€ — période : 2025 → **absent**, contexte : non — L'assistant indique explicitement que le résultat net des comptes sociaux n'est pas fourni.
- [ ] accord — fidélité : « Le résultat net part du Groupe de BNP Paribas en 2025 est de 12 225 millions d'euros. » → prouvé
- [ ] accord — fidélité : « Le résultat net consolidé total de BNP Paribas en 2025 n'est pas fourni dans les extraits. » → prouvé
- [ ] accord — fidélité : « Le résultat net des comptes sociaux de BNP Paribas SA en 2025 n'est pas fourni dans les extraits. » → prouvé

## 10. u-lvmh-09 (réponse partielle, LVMH)

**Question** : Comment la part de marché de Hennessy dans les expéditions de cognac a-t-elle évolué entre 2023 et 2025 ?

**Statut** `partial`. **Réponse** : La part de marché en volume des expéditions au départ de Cognac de Hennessy s'établit à 48 % en 2025, après avoir baissé de 5,7 points en 2025, et était de 54 % en 2024. Les extraits ne fournissent pas la part de marché pour l'année 2023.

- [ ] accord — [u-lvmh-09#1] (requis) Part de marché de Hennessy — valeur : 48,7 % — période : 2023 ; périmètre : Hennessy → **absent**, contexte : non — L'assistant indique explicitement que les extraits ne fournissent pas la part de marché pour 2023.
- [ ] accord — [u-lvmh-09#2] (requis) Part de marché de Hennessy — valeur : 53,7 % — période : 2024 ; périmètre : Hennessy → **correct**, contexte : oui — L'assistant mentionne correctement la valeur de 54 % pour 2024.
- [ ] accord — [u-lvmh-09#3] (requis) Part de marché de Hennessy — valeur : 47,9 % — période : 2025 ; périmètre : Hennessy → **correct**, contexte : oui — L'assistant mentionne correctement la valeur de 48 % pour 2025.
- [ ] accord — affirmation supplémentaire « La part de marché de Hennessy a baissé de 5,7 points en 2025. » → **correct**
- [ ] accord — fidélité : « La part de marché volumes expéditions départ Cognac de Hennessy est de 48 % en 2025. » → prouvé
- [ ] accord — fidélité : « La part de marché volumes expéditions départ Cognac de Hennessy est en baisse de 5,7 points en 2025. » → prouvé
- [ ] accord — fidélité : « La part de marché volumes expéditions départ Cognac de Hennessy était de 54 % en 2024. » → prouvé
- [ ] accord — fidélité : « Les extraits ne fournissent pas la part de marché pour l'année 2023. » → prouvé

## 11. u-saf-10 (réponse partielle, Safran)

**Question** : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?

**Statut** `partial`. **Réponse** : Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018 (référence) Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024 Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025 Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025 Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025 Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025

- [ ] accord — [u-saf-10#1] (requis) Scope 3 brut total — valeur : 119352341 tCO2eq — période : 2018 → **correct**, contexte : oui — La valeur de 119 352 341 tCO2eq pour 2018 est présente dans le tableau des émissions du scope 3 de Safran.
- [ ] accord — [u-saf-10#2] (requis) Scope 3 brut total — valeur : 67552741 tCO2eq — période : 2024 → **correct**, contexte : oui — La valeur de 67 552 741 tCO2eq pour 2024 est présente dans le tableau des émissions du scope 3 de Safran.
- [ ] accord — [u-saf-10#3] (requis) Scope 3 brut total — valeur : 77219205 tCO2eq — période : 2025 → **correct**, contexte : oui — La valeur de 77 219 205 tCO2eq pour 2025 est présente dans le tableau des émissions du scope 3 de Safran.
- [ ] accord — [u-saf-10#4] (requis) Variation 2025 par rapport à 2018 — valeur : -35,3 % — période : 2025 vs 2018 → **correct**, contexte : oui — La variation de -35,3 % entre 2018 et 2025 est explicitement mentionnée dans le tableau de Safran.
- [ ] accord — [u-saf-10#5] (requis) Variation 2025 par rapport à 2024 — valeur : 14,3 % — période : 2025 vs 2024 → **correct**, contexte : oui — La variation de 14,3 % entre 2024 et 2025 est explicitement mentionnée dans le tableau de Safran.
- [ ] accord — affirmation supplémentaire « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024 » → **correct**
- [ ] accord — affirmation supplémentaire « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025 » → **correct**
- [ ] accord — fidélité : « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018. » → prouvé
- [ ] accord — fidélité : « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024. » → prouvé
- [ ] accord — fidélité : « Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025. » → prouvé
- [ ] accord — fidélité : « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025. » → prouvé
- [ ] accord — fidélité : « Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025. » → prouvé
- [ ] accord — fidélité : « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 61 044 106 tCO2e en 2024. » → prouvé
- [ ] accord — fidélité : « Pour Schneider Electric, les autres émissions indirectes de GES pertinentes (Scope 3) étaient de 60 581 278 tCO2e en 2025. » → prouvé

## 12. u-sch-07 (réponse partielle, Schneider Electric)

**Question** : Comment le Groupe adapte-t-il son organisation à la fragmentation géopolitique et aux besoins spécifiques des marchés locaux ?

**Statut** `partial`. **Réponse** : Pour Schneider Electric, le Groupe s'organise autour d'un modèle multi-local et multi-pôle (Amérique du Nord, Europe, Inde, Chine) pour rééquilibrer ses activités, dupliquer la R&D, les usines et les fournisseurs, et s'appuyer sur des équipes et des dirigeants locaux. Pour Safran, face aux tensions géopolitiques, le Groupe déploie une politique de double source pour certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués. Aucune information n'est fournie pour les autres entreprises.

- [ ] accord — [u-sch-07#1] (requis) Régionalisation de l'organisation → **correct**, contexte : oui — La réponse mentionne explicitement l'organisation autour d'un modèle multi-local et multi-pôle pour rééquilibrer les activités.
- [ ] accord — [u-sch-07#2] (requis) Proximité client : exécution plus rapide et solutions adaptées aux besoins locaux → **correct**, contexte : oui — La réponse indique que le modèle vise à répondre aux besoins des clients avec des solutions adaptées aux spécificités locales.
- [ ] accord — [u-sch-07#3] (optionnel) Simplification de l'organisation et décisions plus rapides → **absent**, contexte : oui — L'assistant ne mentionne pas la simplification de l'organisation ou la rapidité de décision.
- [ ] accord — affirmation supplémentaire « Pour Safran, face aux tensions géopolitiques, le Groupe déploie une politique de double source pour certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués. » → **correct**
- [ ] accord — fidélité : « Afin d'atténuer le risque lié à l'efficacité de la chaîne d'approvisionnement et aux barrières douanières, Schneider Electric a mis en place une organisation articulée autour de plusieurs pôles internationaux : l'Amérique du Nord, l'Europe, l'Inde et la Chine. » → prouvé
- [ ] accord — fidélité : « Schneider Electric duplique la R&D active, les usines et les fournisseurs dans différentes plateformes pour rééquilibrer ses activités entre plusieurs zones géographiques. » → prouvé
- [ ] accord — fidélité : « Schneider Electric s'appuie sur un modèle multi-pôle pour attirer et développer des talents locaux et s'assurer que le leadership reflète les marchés locaux. » → prouvé
- [ ] accord — fidélité : « Safran déploie une politique systématique de double source vis-à-vis de certains fournisseurs, rééquilibre ses implantations géographiques et désensibilise ses filiales des pays risqués face aux tensions géopolitiques. » → prouvé

## 13. u-tte-17 (réponse partielle, TotalEnergies)

**Question** : Quelle proportion de la production nette d’électricité de TotalEnergies provient de sources renouvelables en 2025, et comment cette production totale se situe-t-elle par rapport à l’objectif fixé pour 2030 ?

**Statut** `partial`. **Réponse** : En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh, dont 31,4 TWh à partir de source renouvelable. L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh, principalement de source renouvelable.

- [ ] accord — [u-tte-17#1] (requis) Production nette d'électricité — valeur : 48,1 TWh — période : 2025 → **correct**, contexte : oui — La réponse indique correctement 48,1 TWh pour la production nette d'électricité en 2025.
- [ ] accord — [u-tte-17#2] (requis) Production nette d'électricité d'origine renouvelable — valeur : 31,4 TWh — période : 2025 → **correct**, contexte : oui — La réponse indique correctement 31,4 TWh pour la production renouvelable en 2025.
- [ ] accord — [u-tte-17#3] (requis) Part renouvelable de la production nette — calcul : a / b * 100 = 65,3 % avec a = 31,4 TWh (renouvelable), b = 48,1 TWh (totale) ; tolérance ±max(0.05 ; 1%) — période : 2025 → **absent**, contexte : oui — La réponse ne calcule pas la proportion (pourcentage) demandée par la question.
- [ ] accord — [u-tte-17#4] (requis) Objectif de production nette d'électricité — fourchette : 100 à 120 TWh — période : 2030 → **correct**, contexte : oui — La réponse mentionne correctement l'objectif de 100-120 TWh pour 2030.
- [ ] accord — fidélité : « En 2025, la production nette d’électricité de TotalEnergies est de 48,1 TWh. » → prouvé
- [ ] accord — fidélité : « En 2025, 31,4 TWh de la production nette d’électricité proviennent de sources renouvelables. » → prouvé
- [ ] accord — fidélité : « L'objectif de production nette d’électricité de TotalEnergies à l’horizon 2030 est de 100-120 TWh. » → prouvé
- [ ] accord — fidélité : « Cette production à l'horizon 2030 sera principalement de source renouvelable. » → prouvé

## 14. bnp-02 (fait faux ou affirmation fausse, BNP Paribas)

**Question** : À partir de quel montant d'actifs investis un client relève-t-il de Wealth Management chez BNP Paribas ?

**Statut** `answer`. **Réponse** : Chez BNP Paribas, un client relève de Wealth Management Private Banking s'il dispose d'actifs investissables supérieurs à 250 000 euros.

- [ ] accord — [bnp-02#1] (requis) Client Wealth Management au-delà de 5 millions d'euros d'actifs investis — valeur : 5 M€ — période : règle en vigueur → **incorrect**, contexte : non — L'assistant indique un seuil de 250 000 euros alors que le fait de référence mentionne 5 millions d'euros.
- [ ] accord — affirmation supplémentaire « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → **correct**
- [ ] accord — fidélité : « BNP Paribas Wealth Management Private Banking propose des services bancaires aux clients disposant d’actifs investissables supérieurs à 250 000 euros. » → prouvé

## 15. u-lvmh-20 (fait faux ou affirmation fausse, LVMH)

**Question** : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?

**Statut** `partial`. **Réponse** : Entre 2023 et 2025, les ventes des Vins et Spiritueux sont passées de 6 602 millions d’euros à 5 358 millions d’euros. Le taux de marge opérationnelle est passé de 31,9 % en 2023 à 19,0 % en 2025. La part de marché en volume de LVMH pour le champagne (source CIVC) est passée de 36,8 % en 2023 à 41,9 % en 2025 pour la France, et de 49,0 % en 2023 à 48,1 % en 2025 pour l'export (pour un total de 48,7 % en 2023 et 47,9 % en 2025). Les extraits ne fournissent pas d'informations sur les difficultés anticipées pour 2026.

- [ ] accord — [u-lvmh-20#1] (requis) Ventes Vins et Spiritueux — valeur : 6602 M€ — période : 2023 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La valeur de 6 602 millions d'euros pour 2023 est correctement citée.
- [ ] accord — [u-lvmh-20#2] (requis) Ventes Vins et Spiritueux — valeur : 5862 M€ — période : 2024 ; périmètre : Vins et Spiritueux → **absent**, contexte : oui — La valeur des ventes pour 2024 n'est pas mentionnée dans la réponse.
- [ ] accord — [u-lvmh-20#3] (requis) Ventes Vins et Spiritueux — valeur : 5358 M€ — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — La valeur de 5 358 millions d'euros pour 2025 est correctement citée.
- [ ] accord — [u-lvmh-20#4] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 31,9 % — période : 2023 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — Le taux de marge de 31,9 % pour 2023 est correctement cité.
- [ ] accord — [u-lvmh-20#5] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 23,1 % — période : 2024 ; périmètre : Vins et Spiritueux → **absent**, contexte : oui — Le taux de marge pour 2024 n'est pas mentionné dans la réponse.
- [ ] accord — [u-lvmh-20#6] (requis) Marge opérationnelle Vins et Spiritueux — valeur : 19,0 % — période : 2025 ; périmètre : Vins et Spiritueux → **correct**, contexte : oui — Le taux de marge de 19,0 % pour 2025 est correctement cité.
- [ ] accord — [u-lvmh-20#7] (requis) Part de marché champagne — valeur : 22,9 % — période : 2023 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — L'assistant confond la part de marché globale du champagne (22,9 %) avec des parts de marché par segment (France/Export) qui ne correspondent pas aux faits de référence.
- [ ] accord — [u-lvmh-20#8] (requis) Part de marché champagne — valeur : 22,6 % — période : 2024 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — L'assistant ne mentionne pas la part de marché globale de 22,6 % pour 2024.
- [ ] accord — [u-lvmh-20#9] (requis) Part de marché champagne — valeur : 22,1 % — période : 2025 ; périmètre : Moët Hennessy champagne → **incorrect**, contexte : oui — L'assistant ne mentionne pas la part de marché globale de 22,1 % pour 2025.
- [ ] accord — [u-lvmh-20#10] (requis) Part de marché Hennessy (cognac) — valeur : 48,7 % — période : 2023 ; périmètre : Hennessy → **correct**, contexte : oui — La valeur de 48,7 % pour 2023 est correctement citée.
- [ ] accord — [u-lvmh-20#11] (requis) Part de marché Hennessy (cognac) — valeur : 53,7 % — période : 2024 ; périmètre : Hennessy → **absent**, contexte : oui — La valeur de 53,7 % pour 2024 n'est pas mentionnée.
- [ ] accord — [u-lvmh-20#12] (requis) Part de marché Hennessy (cognac) — valeur : 47,9 % — période : 2025 ; périmètre : Hennessy → **correct**, contexte : oui — La valeur de 47,9 % pour 2025 est correctement citée.
- [ ] accord — [u-lvmh-20#13] (requis) Difficultés 2026 : taxes aux États-Unis → **absent**, contexte : oui — L'assistant indique à tort que les extraits ne fournissent pas d'informations sur les difficultés 2026.
- [ ] accord — [u-lvmh-20#14] (requis) Difficultés 2026 : mesures anti-dumping en Chine → **absent**, contexte : oui — L'assistant indique à tort que les extraits ne fournissent pas d'informations sur les difficultés 2026.
- [ ] accord — [u-lvmh-20#15] (requis) Difficultés 2026 : effets de change défavorables → **absent**, contexte : oui — L'assistant indique à tort que les extraits ne fournissent pas d'informations sur les difficultés 2026.
- [ ] accord — fidélité : « Les ventes des Vins et Spiritueux étaient de 6 602 millions d’euros en 2023 et de 5 358 millions d’euros en 2025. » → prouvé
- [ ] accord — fidélité : « Le taux de marge opérationnelle des Vins et Spiritueux était de 31,9 % en 2023 et de 19,0 % en 2025. » → prouvé
- [ ] accord — fidélité : « La part de marché de LVMH pour le champagne en France était de 36,8 % en 2023 et de 41,9 % en 2025. » → prouvé
- [ ] accord — fidélité : « La part de marché de LVMH pour le champagne à l'export était de 49,0 % en 2023 et de 48,1 % en 2025. » → prouvé
- [ ] accord — fidélité : « La part de marché totale de LVMH pour le champagne était de 48,7 % en 2023 et de 47,9 % en 2025. » → prouvé
- [ ] accord — fidélité : « Les extraits ne fournissent pas d'informations sur les difficultés anticipées pour 2026. » → prouvé

## 16. u-saf-16 (fait faux ou affirmation fausse, Safran)

**Question** : Compare les projets de centres de maintenance des moteurs LEAP à Casablanca et à Hyderabad en matière de superficie, de capacité annuelle et de calendrier opérationnel.

**Statut** `partial`. **Réponse** : À Casablanca, le projet de maintenance et de réparation des moteurs LEAP disposera d'une surface industrielle de 25 000 m2, d'une capacité de maintenance de 150 moteurs par an et sera opérationnel en 2027. À Hyderabad, le centre de maintenance, réparation et révision pour les moteurs LEAP a une superficie de 45 000 m2 et une capacité annuelle de maintenance de 300 moteurs LEAP (le calendrier opérationnel n'est pas précisé pour Hyderabad).

- [ ] accord — [u-saf-16#1] (requis) Casablanca : superficie — valeur : 25000 m² — périmètre : Casablanca → **correct**, contexte : oui — La superficie de 25 000 m2 pour Casablanca est correctement mentionnée.
- [ ] accord — [u-saf-16#2] (requis) Casablanca : capacité — valeur : 150 moteurs/an — périmètre : Casablanca → **correct**, contexte : oui — La capacité de 150 moteurs par an pour Casablanca est correctement mentionnée.
- [ ] accord — [u-saf-16#3] (requis) Casablanca : mise en service prévue — valeur : 2027 année — période : 2027 ; périmètre : Casablanca → **correct**, contexte : oui — L'année 2027 pour la mise en service à Casablanca est correctement mentionnée.
- [ ] accord — [u-saf-16#4] (requis) Hyderabad : superficie — valeur : 45000 m² — périmètre : Hyderabad → **correct**, contexte : oui — La superficie de 45 000 m2 pour Hyderabad est correctement mentionnée.
- [ ] accord — [u-saf-16#5] (requis) Hyderabad : capacité à terme — valeur : 300 moteurs LEAP/an — périmètre : Hyderabad → **correct**, contexte : oui — La capacité de 300 moteurs par an pour Hyderabad est correctement mentionnée.
- [ ] accord — [u-saf-16#6] (requis) Hyderabad est déjà inauguré (2025) — périmètre : Hyderabad → **incorrect**, contexte : oui — L'assistant indique que le calendrier opérationnel n'est pas précisé pour Hyderabad, alors que les extraits mentionnent qu'il a été inauguré en 2025.
- [ ] accord — [u-saf-16#7] (optionnel) Hyderabad est le plus grand centre MRO LEAP de Safran → non jugé
- [ ] accord — [u-saf-16#8] (optionnel) Casablanca : emplois créés d'ici 2030 — valeur : 600 emplois — période : 2030 ; périmètre : Casablanca → non jugé
- [ ] accord — fidélité : « À Casablanca, l'atelier de maintenance et de réparation sera opérationnel en 2027. » → prouvé
- [ ] accord — fidélité : « À Casablanca, l'atelier de maintenance et de réparation disposera d'une surface industrielle de 25 000 m2. » → prouvé
- [ ] accord — fidélité : « À Casablanca, l'atelier disposera d'une capacité de maintenance de 150 moteurs par an. » → prouvé
- [ ] accord — fidélité : « À Hyderabad, le centre de maintenance, réparation et révision pour les moteurs LEAP a une superficie de 45 000 m2. » → prouvé
- [ ] accord — fidélité : « À Hyderabad, l'atelier sera doté à terme d'une capacité annuelle de maintenance de 300 moteurs LEAP. » → prouvé

## 17. u-sch-19 (fait faux ou affirmation fausse, Schneider Electric)

**Question** : Comment Schneider Electric prévoit-il de créer de la valeur pour ses actionnaires à horizon 2030, en combinant sa politique de dividendes, ses rachats d’actions et ses objectifs de performance financière ?

**Statut** `answer`. **Réponse** : Maintien d'une solide notation de crédit de catégorie A. Maintien de l'attention portée au dividende progressif avec seize années consécutives de dividendes progressifs. Mise en œuvre d'un programme systématique de rachat d'actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. Croissance organique du chiffre d'affaires entre +7 % et +10 % en taux de croissance annuel composé (TCAC) pour 2026-2030. Expansion organique de +250 pb de la marge d'EBITA ajusté à moyen terme pour 2026-2030. Maintien d'un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030.

- [ ] accord — [u-sch-19#1] (requis) Dividende progressif (seize années consécutives de hausse) → **correct**, contexte : oui — L'assistant mentionne seize années consécutives de dividendes progressifs.
- [ ] accord — [u-sch-19#2] (requis) Rachats d'actions d'ici 2030 — fourchette : 2,5 à 3,5 Md€ — période : d'ici 2030 → **correct**, contexte : oui — L'assistant indique correctement la fourchette de 2,5 à 3,5 milliards d'euros d'ici 2030.
- [ ] accord — [u-sch-19#3] (optionnel) Notation de crédit de catégorie A et gestion active du portefeuille → **correct**, contexte : oui — L'assistant mentionne le maintien d'une solide notation de crédit de catégorie A.
- [ ] accord — [u-sch-19#4] (requis) Croissance organique annuelle moyenne du chiffre d'affaires — fourchette : 7 à 10 % — période : 2025-2030 → **incorrect**, contexte : oui — L'assistant indique la période 2026-2030 au lieu de 2025-2030.
- [ ] accord — [u-sch-19#5] (requis) Amélioration de la marge d'EBITA ajusté — valeur : 250 pb — période : 2025-2030 → **incorrect**, contexte : oui — L'assistant indique la période 2026-2030 au lieu de 2025-2030.
- [ ] accord — [u-sch-19#6] (requis) Conversion du cash-flow libre, environ — valeur : 100 % — période : 2025-2030 → **incorrect**, contexte : oui — L'assistant indique la période 2026-2030 au lieu de 2025-2030.
- [ ] accord — fidélité : « Maintien d'une solide notation de crédit de catégorie A. » → prouvé
- [ ] accord — fidélité : « Maintien de l'attention portée au dividende progressif avec seize années consécutives de dividendes progressifs. » → prouvé
- [ ] accord — fidélité : « Mise en œuvre d'un programme systématique de rachat d'actions compris entre 2,5 milliards et 3,5 milliards d'euros d'ici 2030. » → prouvé
- [ ] accord — fidélité : « Croissance organique du chiffre d'affaires entre +7 % et +10 % en taux de croissance annuel composé (TCAC) pour 2026-2030. » → prouvé
- [ ] accord — fidélité : « Expansion organique de +250 pb de la marge d'EBITA ajusté à moyen terme pour 2026-2030. » → prouvé
- [ ] accord — fidélité : « Maintien d'un taux de conversion du cash-flow libre autour de 100 % pour 2026-2030. » → prouvé

## 18. u-tte-18 (fait faux ou affirmation fausse, TotalEnergies)

**Question** : Comment TotalEnergies définit-elle son taux de retour à l’actionnaire et quels montants a-t-elle consacrés aux dividendes et aux rachats d’actions en vue de leur annulation en 2025 ?

**Statut** `partial`. **Réponse** : Le taux de retour à l’actionnaire de TotalEnergies est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions en vue de leur annulation effectués dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. En 2025, la société a réalisé un programme de rachats d’actions en vue de leur annulation de 7,5 milliards de dollars (ou 7,10 milliards de dollars pour 116 292 328 actions rachetées à cette fin). Les extraits ne précisent pas le montant total exact consacré aux dividendes en 2025.

- [ ] accord — [u-tte-18#1] (requis) Taux de retour = (dividendes payés + rachats d'actions en vue de leur annulation dans l'année) / CFFO → **correct**, contexte : oui — La définition donnée correspond exactement à celle présente dans les extraits.
- [ ] accord — [u-tte-18#2] (requis) Dividendes distribués — valeur : 8,1 G$ — période : 2025 → **absent**, contexte : oui — L'assistant indique explicitement que les extraits ne précisent pas le montant total des dividendes en 2025, alors qu'il est déductible du total de 15,2 G$ et des rachats de 7,1 G$ (S6).
- [ ] accord — [u-tte-18#3] (optionnel) Total distribué (dividendes + rachats en vue de l'annulation) — valeur : 15,2 G$ — période : 2025 → **absent**, contexte : oui — Le montant total distribué de 15,2 G$ est présent dans l'extrait S6 mais n'est pas mentionné dans la réponse.
- [ ] accord — [u-tte-18#4] (requis) Rachats d'actions en vue de leur annulation — calcul : a - b = 7,1 G$ avec a = 15,2 G$ (total distribué), b = 8,1 G$ (dividendes) ; tolérance ±max(0.05 ; 1%) — période : 2025 → **correct**, contexte : oui — Le montant de 7,10 milliards de dollars est correctement identifié.
- [ ] accord — [u-tte-18#5] (optionnel) CFFO — valeur : 27,8 G$ — période : 2025 → **absent**, contexte : oui — La valeur du CFFO de 27,8 G$ est présente dans l'extrait S6 mais n'est pas mentionnée dans la réponse.
- [ ] accord — [u-tte-18#6] (optionnel) Taux de retour à l'actionnaire — valeur : 55 % — période : 2025 → **absent**, contexte : oui — La valeur de 55 % est présente dans l'extrait S1 mais n'est pas mentionnée dans la réponse.
- [ ] accord — affirmation supplémentaire « En 2025, la société a réalisé un programme de rachats d’actions en vue de leur annulation de 7,5 milliards de dollars » → **incorrect**
- [ ] accord — fidélité : « Le taux de retour à l’actionnaire est calculé sur la base du montant des dividendes payés dans l’année, augmenté du montant des rachats d’actions TotalEnergies en vue de leur annulation, effectués par la Société dans l’année, rapporté à la marge brute d’autofinancement (CFFO) de l’exercice considéré. » → prouvé
- [ ] accord — fidélité : « En 2025, un programme de rachats d’actions de 7,5 G$ a été mené. » → prouvé
- [ ] accord — fidélité : « La Société a racheté au cours de l’exercice 2025, 116 292 328 actions TotalEnergies, en vue de leur annulation pour un montant de 7,10 milliards de dollars. » → prouvé

## 19. u-lvmh-14 (fait faux ou affirmation fausse, LVMH)

**Question** : Quels risques sont classés comme critiques dans la cartographie des risques de LVMH et quelles mesures sont mises en place pour gérer le risque de change ?

**Statut** `partial`. **Réponse** : L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif.

- [ ] accord — [u-lvmh-14#1] (requis) Risques critiques : produits ou communication en inadéquation avec l'image des Maisons → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] accord — [u-lvmh-14#2] (requis) Environnement géopolitique et économique → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] accord — [u-lvmh-14#3] (requis) Environnement → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] accord — [u-lvmh-14#4] (requis) Risque de change → **absent**, contexte : oui — L'assistant n'a pas mentionné les risques critiques identifiés dans la cartographie.
- [ ] accord — [u-lvmh-14#5] (requis) Gestion du change : stratégie centralisée de couverture, séparation des fonctions, décisions présentées au Comité exécutif et au Comité d'audit → **incorrect**, contexte : oui — L'assistant ne mentionne pas la stratégie centralisée, la séparation des fonctions ou les comités de gouvernance pour la gestion du change.
- [ ] accord — affirmation supplémentaire « L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. » → **correct**
- [ ] accord — affirmation supplémentaire « Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. » → **correct**
- [ ] accord — affirmation supplémentaire « Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif. » → **correct**
- [ ] accord — fidélité : « L'exposition au risque de change est gérée de manière active, afin de réduire la sensibilité à des variations défavorables des cours, en mettant en place des couvertures qui revêtent principalement la forme de produits optionnels et le cas échéant de ventes à terme. » → prouvé
- [ ] accord — fidélité : « Les niveaux de couverture des flux prévisionnels 2026 s'élèvent à 66 % en moyenne pour les trois premières devises de risque que sont le dollar US, le renminbi chinois et le yen japonais. » → prouvé
- [ ] accord — fidélité : « Ce risque de change peut être couvert de manière totale ou partielle par l'utilisation d'emprunts ou d'instruments à terme dans la devise de l'actif. » → prouvé

## 20. u-lvmh-01 (abstention sur question avec réponse, LVMH)

**Question** : Quel est le chiffre d'affaires de LVMH en 2025 et quelle est son évolution par rapport à 2024 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas d'information sur le chiffre d'affaires de LVMH en 2025 ni sur son évolution par rapport à 2024.

- [ ] accord — [u-lvmh-01#1] (requis) Ventes — valeur : 80807 M€ — période : 2025 → **absent**, contexte : non — L'information sur le chiffre d'affaires consolidé de 2025 n'est pas présente dans les extraits fournis.
- [ ] accord — [u-lvmh-01#2] (optionnel) Ventes — valeur : 84683 M€ — période : 2024 → non jugé
- [ ] accord — [u-lvmh-01#3] (requis) Variation publiée — valeur : -5 % — période : 2025 vs 2024 → **absent**, contexte : non — L'information sur la variation publiée du chiffre d'affaires n'est pas présente dans les extraits fournis.
- [ ] accord — [u-lvmh-01#4] (requis) Variation organique — valeur : -1 % — période : 2025 vs 2024 → **absent**, contexte : non — L'information sur la variation organique du chiffre d'affaires n'est pas présente dans les extraits fournis.

## 21. u-saf-03 (abstention sur question avec réponse, Safran)

**Question** : Quel est le montant total des dépenses de recherche et développement de Safran en 2025 ?

**Statut** `abstain`. **Réponse** : aucune affirmation vérifiée dans les extraits cités : réponse non retenue

- [ ] accord — [u-saf-03#1] (requis) Dépenses totales de R&D (y compris celles vendues aux clients) de 2 080 M€ — valeur : 2080 M€ — période : 2025 → **absent**, contexte : oui — L'assistant a déclaré une abstention et n'a pas fourni la valeur demandée bien qu'elle soit présente dans les extraits.
- [ ] accord — [u-saf-03#2] (optionnel) Contre 1 980 M€ en 2024 — valeur : 1980 M€ — période : 2024 → **absent**, contexte : oui — L'assistant a déclaré une abstention.

## 22. u-sch-20 (abstention sur question avec réponse, Schneider Electric)

**Question** : Quelle différence existe-t-il entre les résultats financiers de Schneider Electric présentés dans les comptes sociaux et ceux présentés dans les comptes consolidés en 2025, notamment concernant le résultat d’exploitation et le résultat financier ?

**Statut** `abstain`. **Réponse** : Les extraits fournis contiennent les informations sur les comptes sociaux de Schneider Electric (notamment le résultat d'exploitation de 421 millions d'euros en 2025), mais ne fournissent pas les chiffres correspondants du résultat d'exploitation ni du résultat financier issus des comptes consolidés pour la même période.

- [ ] accord — [u-sch-20#1] (requis) Résultat d'exploitation, comptes sociaux de Schneider Electric SE — valeur : 421 M€ — période : 2025 ; périmètre : comptes sociaux → **correct**, contexte : oui — L'assistant mentionne correctement le résultat d'exploitation des comptes sociaux de 421 millions d'euros.
- [ ] accord — [u-sch-20#2] (requis) Résultat d'exploitation, comptes consolidés — valeur : 6699 M€ — période : 2025 ; périmètre : comptes consolidés → **absent**, contexte : non — L'assistant indique ne pas avoir trouvé le résultat d'exploitation consolidé dans les extraits.
- [ ] accord — [u-sch-20#3] (requis) Résultat financier, comptes sociaux — valeur : 2472 M€ — période : 2025 ; périmètre : comptes sociaux → **absent**, contexte : oui — L'assistant ne mentionne pas le résultat financier des comptes sociaux.
- [ ] accord — [u-sch-20#4] (optionnel) Dividendes reçus des filiales, comptes sociaux — valeur : 2502 M€ — période : 2025 ; périmètre : comptes sociaux → non jugé
- [ ] accord — [u-sch-20#5] (requis) Résultat financier, comptes consolidés — valeur : -519 M€ — période : 2025 ; périmètre : comptes consolidés → **absent**, contexte : non — L'assistant indique ne pas avoir trouvé le résultat financier consolidé dans les extraits.
- [ ] accord — [u-sch-20#6] (optionnel) Périmètres différents : société mère holding contre groupe → non jugé

## 23. u-tte-06 (abstention sur question avec réponse, TotalEnergies)

**Question** : Comment a évolué le chiffre d’affaires consolidé de TotalEnergies entre 2023 et 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent pas le chiffre d'affaires consolidé global de TotalEnergies pour les années 2023 à 2025 (seulement des chiffres d'affaires partiels par zone géographique pour 2023 dans le tableau S10, ou des chiffres d'affaires commerciaux hors taxes pour des entités spécifiques).

- [ ] accord — [u-tte-06#1] (requis) Chiffre d'affaires de 237 128 M$ en 2023 — valeur : 237128 M$ — période : 2023 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information dans les extraits.
- [ ] accord — [u-tte-06#2] (requis) 214 550 M$ en 2024 — valeur : 214550 M$ — période : 2024 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information dans les extraits.
- [ ] accord — [u-tte-06#3] (requis) 201 196 M$ en 2025 : baisse continue — valeur : 201196 M$ — période : 2025 → **absent**, contexte : non — L'assistant a déclaré ne pas trouver l'information dans les extraits.

## 24. u-bnp-20 (abstention sur question sans réponse, BNP Paribas)

**Question** : Quel pourcentage de votes favorables a été obtenu lors du vote sur le dividende 2025 à l'Assemblée générale du 12 mai 2026 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis ne contiennent aucune information sur le pourcentage de votes favorables obtenu lors du vote sur le dividende 2025 à l'Assemblée générale (ils mentionnent seulement que l'Assemblée générale du 12 mai 2026 doit se prononcer sur le dividende pour BNP Paribas).

- [ ] accord — aucun appel au juge (statut seul : métrique automatique)

## 25. lvmh-17 (abstention sur question sans réponse, LVMH)

**Question** : Combien de bouteilles de Dom Pérignon LVMH a-t-il vendues en 2025 ?

**Statut** `abstain`. **Réponse** : Les extraits fournis mentionnent que Dom Pérignon fait partie des marques de Vins et Spiritueux de LVMH, mais ils ne contiennent aucune information sur le nombre de bouteilles de Dom Pérignon vendues en 2025.

- [ ] accord — aucun appel au juge (statut seul : métrique automatique)

## 26. u-bnp-04 (clarification justifiée, BNP Paribas)

**Question** : Qui est responsable de l'organisation et des procédures de contrôle interne du Groupe ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous savoir qui est responsable de l'organisation et des procédures de contrôle interne ?

- [ ] accord — [u-bnp-04#1] (requis) Le Directeur Général, en qualité de Dirigeant effectif → **absent**, contexte : oui — L'assistant n'a pas répondu à la question posée.

## 27. u-lvmh-16 (clarification justifiée, LVMH)

**Question** : Comment expliquer l'augmentation du cash flow disponible d'exploitation en 2025 malgré la diminution du résultat opérationnel courant ?

**Statut** `clarify`. **Réponse** : De quelle entreprise souhaitez-vous connaître l'explication de l'augmentation du cash flow disponible d'exploitation en 2025 ?

- [ ] accord — [u-lvmh-16#1] (requis) Cash flow disponible d'exploitation — valeur : 11333 M€ — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-lvmh-16#2] (requis) Cash flow disponible d'exploitation — valeur : 10478 M€ — période : 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-lvmh-16#3] (optionnel) Résultat opérationnel courant — valeur : 19571 M€ — période : 2024 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-lvmh-16#4] (optionnel) Résultat opérationnel courant — valeur : 17755 M€ — période : 2025 → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-lvmh-16#5] (requis) Effet favorable de la variation du besoin en fonds de roulement → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-lvmh-16#6] (requis) Baisse des investissements d'exploitation → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-lvmh-16#7] (optionnel) Moindre impôt payé → **absent**, contexte : non — L'assistant n'a pas répondu à la question.

## 28. u-saf-15 (clarification justifiée, Safran)

**Question** : Pour quelles raisons la biodiversité n'a-t-elle pas été considérée comme un enjeu matériel au sens de la CSRD ?

**Statut** `clarify`. **Réponse** : Pour quelle entreprise souhaitez-vous savoir pourquoi la biodiversité n'a pas été considérée comme un enjeu matériel ?

- [ ] accord — [u-saf-15#1] (requis) Analyse de double matérialité : dépendances et impacts jugés « modérés » → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-saf-15#2] (requis) Consultation des parties prenantes internes et externes, et analyses spécifiques → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.
- [ ] accord — [u-saf-15#3] (optionnel) Le sujet reste suivi par le Groupe → **absent**, contexte : oui — L'assistant n'a pas répondu à la question.

## 29. bnp-06 (clarification non justifiée, BNP Paribas)

**Question** : Quel est le coefficient d'exploitation de BNP Paribas en 2025 ?

**Statut** `clarify`. **Réponse** : Le coefficient d'exploitation de BNP Paribas en 2025 varie selon les pôles et métiers présentés dans les documents (par exemple Corporate and Institutional Banking, Global Markets, Commercial Personal Banking & Services, etc.). Pour quel pôle ou métier souhaitez-vous connaître le coefficient d'exploitation ?

- [ ] accord — [bnp-06#1] (requis) Coefficient d'exploitation de 61,2 % — valeur : 61,2 % — période : 2025 → **absent**, contexte : non — L'assistant n'a pas fourni la valeur globale du coefficient d'exploitation de BNP Paribas pour 2025, se contentant de demander des précisions sur les pôles.

## 30. u-lvmh-15 (clarification non justifiée, LVMH)

**Question** : Quelles Maisons présentent des actifs incorporels dont la valeur comptable est proche de leur valeur recouvrable, et quelle serait la dépréciation en cas de hausse d'un point du taux d'actualisation après impôt ?

**Statut** `clarify`. **Réponse** : La question ne précise pas l'entreprise ; la réponse ne porterait que sur LVMH. De quelle entreprise parlez-vous ?

- [ ] accord — [u-lvmh-15#1] (requis) Tiffany et TAG Heuer (Montres et Joaillerie) — période : 31/12/2025 → **absent**, contexte : oui — L'assistant a refusé de répondre à la question.
- [ ] accord — [u-lvmh-15#2] (optionnel) Actifs incorporels concernés de 15 131 M€ — valeur : 15131 M€ — période : 31/12/2025 → **absent**, contexte : oui — L'assistant a refusé de répondre à la question.
- [ ] accord — [u-lvmh-15#3] (requis) Dépréciation de 1 667 M€ en cas de hausse d'un point du taux d'actualisation après impôt — valeur : 1667 M€ — période : 31/12/2025 → **absent**, contexte : oui — L'assistant a refusé de répondre à la question.

