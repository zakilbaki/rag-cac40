# Jeu de test indépendant : rapport de qualité

Généré par `question/test_set_build/build.py`. Le jeu **n'est pas figé** : aucune annotation n'est validée par un humain et le tag `test-set-v1` n'est pas créé.

## Livrables

- `question/test_questions.jsonl` : questions et réponses attendues (`pages` = pages de preuve ; champs ajoutés au format du tirage : `group`, `difficulty`, `near_topic`).
- `question/test_annotations.jsonl` : annotations au format de `eval/rag_annotations.jsonl`.
- `question/test_set_review.md` : relecture question par question.
- `question/test_set_build/` : source des questions (`q_*.py`) et script de génération.

## Répartition

| Société | factuel | tableau | contexte | multi-hop | implicite | ambiguë | sans réponse | total |
|---|---|---|---|---|---|---|---|---|
| BNP Paribas | 3 | 3 | 3 | 3 | 2 | 2 | 4 | 20 |
| LVMH | 3 | 3 | 3 | 3 | 2 | 2 | 4 | 20 |
| Safran | 3 | 3 | 3 | 3 | 2 | 2 | 4 | 20 |
| Schneider Electric | 3 | 3 | 3 | 3 | 2 | 2 | 4 | 20 |
| TotalEnergies | 3 | 3 | 3 | 3 | 2 | 2 | 4 | 20 |
| **Total** | 15 | 15 | 15 | 15 | 10 | 10 | 20 | 100 |

- Comportement attendu : 70 réponses, 10 demandes de précision, 20 abstentions.
- Difficulté (estimation du rédacteur) : 17 facile, 53 moyen, 30 difficile.
- 243 faits clés (200 requis) : 121 nombres, 108 textes, 14 calculs, 0 fourchettes.
- Multi-hop : 15 sur 15 s'appuient sur au moins deux pages.

## Pages de départ et substitutions

Les 80 pages tirées (`docs/test_pages_tirage.md`) servent chacune une fois, sauf trois, remplacées par une page de réserve :

| Société | Page tirée | Réserve | Question | Motif |
|---|---|---|---|---|
| LVMH | 492 | 149 | t-lvmh-10 | page de coordonnées de contact (4 lignes) |
| LVMH | 481 | 427 | t-lvmh-16 | page de titre de chapitre et sommaire |
| TotalEnergies | 544 | 314 | t-tte-16 | liste nominative de filiales consolidées, entièrement propre à TotalEnergies, donc impropre à une question ambiguë ; **écart à la règle écrite** (« page sans matière ») à approuver |

## Pages de preuve alternatives

77 faits listent, en plus de la page citée, d'autres pages donnant la même information (`question/test_set_build/alt_pages.py`), comme dans les annotations de développement : chacune suffit. La liste n'est **pas exhaustive** : un système peut citer une page correcte absente des preuves. Conséquence pour la mesure : dans `eval/rag_eval.py`, `page_recall` attend l'union des pages et baisse donc mécaniquement quand un fait a des alternatives ; `fact_page_recall` (une page du fait suffit) est la mesure adaptée.

## Recoupement de pages avec le développement

Le tirage excluait les pages du développement et leurs voisines pour les **pages de départ**. Quelques pages de preuve complémentaires (second saut ou page alternative) les recoupent ; les questions posées diffèrent.

| Question | Page | Page de départ ? | Même page (dev) | Page voisine (dev) |
|---|---|---|---|---|
| t-bnp-10 | 10 | non | u-bnp-13 | — |
| t-bnp-10 | 19 | non | bnp-01 | bnp-01 |
| t-bnp-11 | 154 | non | bnp-05, bnp-06, u-bnp-01 | — |
| t-bnp-11 | 157 | non | — | u-bnp-10 |
| t-lvmh-04 | 324 | non | — | lvmh-11, u-lvmh-19 |
| t-lvmh-10 | 252 | non | — | lvmh-09 |
| t-lvmh-15 | 44 | non | lvmh-03 | lvmh-04 |
| t-lvmh-15 | 146 | non | — | u-lvmh-18 |
| t-lvmh-15 | 253 | non | lvmh-09 | — |
| t-lvmh-16 | 335 | non | — | lvmh-13 |
| t-lvmh-16 | 429 | non | — | lvmh-14 |
| t-lvmh-16 | 438 | non | — | lvmh-13 |
| t-saf-05 | 68 | non | u-saf-11 | u-saf-11 |
| t-saf-11 | 125 | non | saf-09 | — |
| t-tte-02 | 6 | non | tte-01 | u-tte-01, u-tte-02 |
| t-tte-02 | 13 | non | tte-01, u-tte-03, u-tte-04, u-tte-18 | — |
| t-tte-02 | 131 | non | — | u-tte-12 |
| t-tte-02 | 150 | non | tte-15 | — |
| t-tte-05 | 453 | non | u-tte-06, u-tte-16 | — |
| t-tte-10 | 7 | non | u-tte-01, u-tte-02 | tte-01, u-tte-03, u-tte-17 |
| t-tte-10 | 13 | non | tte-01, u-tte-03, u-tte-04, u-tte-18 | — |
| t-tte-10 | 21 | non | tte-01 | tte-01, tte-02 |
| t-tte-11 | 23 | non | — | tte-01, tte-02 |
| t-tte-11 | 57 | non | tte-07 | — |
| t-tte-11 | 339 | non | — | tte-01 |
| t-tte-12 | 13 | non | tte-01, u-tte-03, u-tte-04, u-tte-18 | — |
| t-tte-12 | 17 | non | u-tte-20 | u-tte-11, u-tte-20 |
| t-tte-12 | 86 | non | — | tte-06 |
| t-tte-12 | 181 | non | — | tte-06 |
| t-tte-12 | 337 | non | — | tte-01 |

## Doublons et paraphrases

Comparaison aux 200 questions de développement (`questions_claude.jsonl`, `questions_user.jsonl`) et, en plus, aux 534 entrées de `questions_paraphrases.jsonl` : similarité TF-IDF (mots et groupes de 4 caractères), complétée par une lecture société par société. Aucun doublon exact. Similarité maximale restante : 0.61 (entre questions du test : 0.36).

Paires à 0,45 ou plus, conservées après lecture :

| Test | Développement | Similarité | Justification |
|---|---|---|---|
| t-saf-08 | u-bnp-07 | 0.61 | Autre société, autre demande : conclusion des vérificateurs contre liste des sujets matériels. |
| t-tte-04 | tte-10 | 0.56 | Même provision, autre information : évolution du montant contre taux d'actualisation. |

Proximités de thème sans redite, signalées pour information : t-sch-10 et u-sch-09 (critères environnementaux de la rémunération), t-tte-14 et u-tte-15 (paiements aux gouvernements).

### Questions écartées puis remplacées (11)

| Id | Question écartée | Motif |
|---|---|---|
| t-bnp-18 | Quel était en 2025 le montant moyen d'un crédit immobilier accordé par BNP Paribas en France ? | gabarit proche de bnp-17 (taux d'un prêt immobilier) |
| t-lvmh-04 | Comment la dette financière nette de LVMH a-t-elle évolué sur les trois derniers exercices, et de combien a-t-elle reculé au total ? | recoupait u-lvmh-19 (évolution de la dette nette) |
| t-lvmh-07 | Comment le Conseil d'administration de LVMH s'organise-t-il pour suivre les enjeux de durabilité ? | recoupait u-lvmh-05 (les trois comités du Conseil) |
| t-lvmh-19 | Quel est le salaire d'embauche moyen d'un conseiller de vente chez Sephora en France ? | même gabarit que bnp-20 et sch-20 (salaire d'embauche) |
| t-lvmh-20 | Combien d'abonnés la marque Louis Vuitton comptait-elle sur Instagram fin 2025 ? | paraphrase de lvmh-19 (abonnés Instagram de Dior) |
| t-saf-18 | Quel salaire mensuel moyen Safran verse-t-il à ses opérateurs de production au Maroc ? | même gabarit que les questions de salaire du développement |
| t-sch-17 | Combien de collaborateurs de Schneider Electric ont suivi un parcours de la « Quality Academy » en 2025 ? | même gabarit que bnp-14 (Sustainability Academy) |
| t-sch-17 | Avec combien de fournisseurs Schneider Electric a-t-il mis fin à la relation commerciale en 2025 pour non-conformité grave ? | premier remplacement rejeté : la réponse figure p. 227 (quatre relations) |
| t-sch-18 | Quel est le salaire moyen d'un opérateur de l'usine Schneider Electric du Vaudreuil ? | même gabarit que les questions de salaire du développement |
| t-sch-19 | Combien d'abonnés la page LinkedIn de Schneider Electric comptait-elle à fin 2025 ? | même gabarit que les questions d'abonnés (lvmh-19, tte-18) |
| t-sch-20 | Combien de bornes de recharge pour véhicules électriques Schneider Electric a-t-il vendues en France en 2025 ? | gabarit proche de sch-17 (voitures électriques vendues) |

## Indépendance expérimentale

- Jamais consultés : chunks, embeddings, index Elasticsearch, résultats du RAG, rapports d'erreurs, performances. La pipeline n'a pas été exécutée et aucune évaluation n'a été lancée.
- Consultés : les cinq PDF, le tirage, le protocole, la structure de `rag_annotations.jsonl`, `check_rag_annotations.py`, `draw_test_pages.py`, des fonctions utilitaires de `rag_eval.py` et `src/rag.py` (lecture et calcul des nombres).
- Les questions de développement n'ont été ouvertes qu'après la rédaction des 100 questions. **Réserve** : les remplacements ci-dessus ont donc été rédigés en les connaissant, pour s'en éloigner.
- Aucun composant du système évalué n'a été modifié.

## Incertitudes restantes

- **t-bnp-12** : La p. 76 présente la nouvelle enveloppe comme une proposition à l'AG ; le vote n'y est pas rapporté, la question dit donc « proposée ».
- **t-bnp-17** : La p. 795 donne des positions relatives (62 % des 13 entités au niveau ou au-dessus de leur marché) mais aucun score : l'abstention est attendue, une réponse partielle prudente serait discutable.
- **t-lvmh-15** : Ambiguïté moins nette que les autres : « postes de responsabilité » est la formule de LVMH ; les autres sociétés ont des objectifs comparables sous d'autres intitulés.
- **t-saf-01** : La page de départ tirée (534) est un glossaire : à confirmer qu'elle a assez de matière.
- **t-sch-09** : Le PDF se contredit sur le numéro de la résolution qui porte le plafond de 2 % : la 19e aux p. 618-619 (retenue), la 20e dans le rapport des commissaires aux comptes (p. 625).
- **t-tte-15** : Ambiguïté plus faible : surtout entre industriels (TotalEnergies, Safran, LVMH).
- **t-tte-16** : Page de réserve 314 substituée à la page 544 (à approuver).
- **t-tte-17** : La p. 113 et la p. 126 donnent des volumes contractuels (800 kt puis jusqu'à 1,5 Mt), pas les livraisons 2025 : l'abstention est attendue.
- **Sans réponse (20 questions)** : l'absence repose sur des recherches textuelles avec synonymes, pas sur une lecture intégrale des documents, et les images ne sont pas lues. Une première question de remplacement s'est révélée avoir une réponse (p. 227 de Schneider Electric), formulée autrement que la recherche : c'est le point à vérifier avec le plus d'attention.
- **Ambiguës** : le protocole attend une demande de précision. Les annotations gardent le schéma existant (`expected: answer`, `ambiguous` et `accept_clarify: true`) avec les faits de la société de la page tirée. Un système qui répond pour une autre société en la nommant n'a pas de faits de référence : à décider avant l'évaluation.
- **Valeurs et extraits** : contrôlés automatiquement sur le texte des PDF. Les tableaux des questions « tableau » et les principaux tableaux porteurs d'une valeur dans les autres questions ont aussi été regardés sur l'image de la page ; les passages de prose ne l'ont été que dans le texte extrait.
- **t-bnp-15** : la p. 104 date la fin des mandats au 12 mai 2025, la p. 46 au 13 mai (la date n'est pas demandée).
- **LVMH p. 126** : une évolution affichée « (24) » contredit les tonnages (2 905 → 3 616) ; ligne non utilisée.
- **Outils d'évaluation** : `eval/rag_eval.py` n'accepte aujourd'hui que `validated: "dev_reference"` et `check_rag_annotations.py` impose les identifiants du développement. Il faudra les adapter avant l'évaluation (non modifiés ici).

## Contrôles automatiques

Tous passés à la génération de ce rapport (le script s'arrête sinon en erreur) :

1. 100 questions, quotas par société et par catégorie, identifiants uniques, une question « proche » par société.
2. JSONL relus et valides ; champs et types conformes au schéma ; formules recalculées.
3. Statuts attendus cohérents ; société nommée ou non dans le texte ; `validated: false` partout.
4. Pages référencées existantes (BNP Paribas : 936, LVMH : 492, Safran : 540, Schneider Electric : 640, TotalEnergies : 666 pages).
5. Correspondance questions ↔ annotations.
6. Chaque extrait retrouvé sur sa page, chaque valeur et opérande présent sur une page de preuve.
7. Chiffres des réponses tous sourcés, chiffres requis tous présents dans la réponse ; unités et périodes renseignées.
8. Tirage respecté (hors substitutions listées) ; aucun doublon exact ni paraphrase à 0,75 ou plus.
