# Analyse causale des erreurs du RAG v5 avec l'Oracle (jeu de développement)

2026-12-15. Script : `eval/oracle_causes.py`. Tests : `tests/test_oracle_causes.py`. Sorties brutes :
`results/oracle_causes/` (`report.md` fait par fait, `summary.json`, `oracle.jsonl`, `oracle_judgments.jsonl`).

**Périmètre.**
- Jeu de développement seulement : 200 questions, `eval/rag_annotations.jsonl`.
- Le jeu de test indépendant n'est ni lu ni utilisé.
- Les baselines v4 (`q2_v2`) et v5 (`adaptive_v2`) sont relues en cache, sans modification.
- Aucune amélioration n'est implémentée.

**Coût.** 50 appels Gemini en tout, aucune autre requête LLM :
- 25 générations `gemini-3.5-flash-lite` : 105 k tokens en entrée, 11 k en sortie ;
- 25 jugements `gemini-3.1-flash-lite` : 112 k tokens en entrée, 9 k en sortie.

## 1. Vérification de l'Oracle existant (`eval/rag_eval.py`)

| Point | Constat |
|---|---|
| Générateur | Correct. Même modèle, même prompt v2, même contrôle numérique v2 que le 1er passage de v5 (`src.rag`, `RAG_ADAPTIVE=false` imposé). |
| Contexte | **Incomplet pour 3 des 27 échecs v5** (u-tte-18, u-sch-20, u-lvmh-20). Le contexte rassemble les chunks des pages de preuve, triés par le reranker, et n'en garde que 10. Sur une page riche (11 à 34 chunks), le passage qui porte la valeur est classé au-delà du 10e et disparaît. |
| Contrôle du contexte | Correct pour les faits chiffrés (valeur cherchée dans le texte). Les faits textuels ne sont contrôlés que par le juge. |
| Attribution (`attribute`) | **Biaisée vers la génération.** Elle accuse le générateur dès que le juge dit « fait présent dans le contexte ». Or le juge surestime cette présence : dans bnp-02, u-tte-06 et u-saf-20, le passage de preuve n'avait pas été transmis. Le rapport v5 attribue ainsi 18 échecs sur 27 à la génération. Sur les 20 cas analysés ici, 7 seulement relèvent du générateur. |
| Taxonomie | Deux familles seulement, retrieval et génération. Ni reranking, ni extraction, ni calcul, ni abstention. |
| Fraîcheur | Pas relancé depuis la baseline v3, dont le prompt était différent. |

**Correctif appliqué, dans l'analyse seulement.** L'Oracle « passages vérifiés » (`verified_context`) procède en deux temps :
1. pour chaque valeur requise, il prend d'abord le passage de preuve qui la contient ; pour un fait textuel, le meilleur chunk de ses pages ;
2. il complète ensuite par le reranker, jusqu'à 10 extraits, dans l'ordre du reranker.

Résultat :
- les 20 cas ont un contexte complet, à une exception près : u-sch-20#3, valeur coupée dans le PDF (artefact connu) et donc absente de l'index ;
- 7 extraits en médiane, contre 10 dans le RAG standard ;
- `rag_eval.oracle_context` est inchangé, pour que les anciens runs restent reproductibles.

## 2. Méthode

**Cas : 20 des 27 échecs de v5** du jeu de développement (sélection déterministe, graine 0) :
- les 4 réponses avec une valeur fausse : bnp-02, tte-09, u-saf-09, u-tte-06 ;
- les 6 refus (abstention ou clarification) : u-lvmh-12, u-lvmh-13, u-lvmh-15, u-saf-07, u-saf-20, u-sch-15 ;
- 10 omissions tirées tour à tour par société.

Témoins : 5 réussites de v5, une par société.

**Comparaison.** Pour chaque cas, on compare trois runs : v5 (standard), v4 et l'Oracle. Le générateur et le juge v3 sont les mêmes. Les écarts sont appariés, avec un bootstrap de 10 000 tirages (graine 0).

**Diagnostic, sans LLM.** Pour chacun des 53 faits requis que v5 manque, on suit la valeur à travers la chaîne :
1. **Page extraite :** la valeur est-elle dans `data/extracted`, et dans quelle partie (texte, tableaux ou OCR) ?
2. **Chunks indexés :** est-elle dans un chunk de sa page ?
3. **Candidats :** ce chunk figure-t-il parmi ceux que lit le reranker ?
   - 20 candidats RRF, plus 2 candidats tableaux ;
   - rejoués pour la question et pour les requêtes du 2e passage v5.
4. **Profondeur :** à défaut, figure-t-il dans les listes BM25 et kNN complètes (100 + 100) ?
5. **Transmission :** est-il transmis au générateur ?

**Règle de présence dans le contexte.** Un chiffre compte comme présent dans le contexte s'il remplit l'une de ces conditions :
- son passage de preuve est transmis ;
- la valeur est écrite dans un autre extrait transmis et le juge le confirme.

Une valeur de moins de 3 chiffres (« 5 », « 19 ») exige aussi l'accord du juge.

**Cause attribuée :**
- **fait présent dans le contexte :** abstention, calcul, valeur erronée ou omission ;
- **fait absent du contexte :** extraction, retrieval ou reranking.

**Lecture de l'Oracle.** Pour une cause liée au contexte, elle est confirmée si l'Oracle obtient le fait.

**Relecture.** Les chunks et les réponses de v5 et de l'Oracle ont été relus pour les 20 cas. Le diagnostic automatique a été corrigé pour 12 faits (`REVIEW` dans le script, raison écrite pour chacun) :
- 6 faits relèvent en réalité de l'extraction des tableaux. La valeur est présente dans le chunk, mais la structure du tableau est perdue, ce que le contrôle automatique ne peut pas voir.
- 1 fait relève de l'annotation.
- 2 faits de u-lvmh-15 relèvent d'une abstention imposée par le graphe. La cause automatique était déjà « abstention » : la correction n'ajoute que l'explication.
- 3 faits de u-lvmh-20 relèvent d'une omission du générateur, pas du reranking. Le rejeu du 1er passage (section 8) montre que le passage Hennessy (p. 12-13) était transmis au 1er passage. La réponse l'a omis, puis la fusion du 2e passage l'a écarté du contexte final, le seul que voit le diagnostic automatique.

## 3. Gains de l'Oracle

| Mesure (20 échecs) | v4 | v5 | Oracle | Oracle − v5 [IC 95 %] |
|---|---|---|---|---|
| Completeness | 43 % (n = 18) | 37 % | **74 %** | **+37 pts [+18 ; +60]** |
| Correctness (faits) | 88 % (n = 13) | 87 % (n = 14) | **99 %** (n = 19) | **+13 pts [+2 ; +31]** (14 questions répondues dans les deux) |
| Correctness (questions) | 69 % | 71 % | 84 % | +14 pts [−14 ; +43] |
| Questions justes et complètes | 1 / 20 | 0 / 20 | **13 / 20** | +65 pts [+45 ; +85] |
| Statuts | | 5 answer, 9 partial, 4 abstain, 2 clarify | 13 answer, 6 partial, 1 abstain | |

- **Les 53 faits manqués.** L'Oracle en retrouve 37 :
  - 30 des 39 faits chiffrés ;
  - 7 des 14 faits textuels.
- **Témoins.** Les 5 témoins restent justes et complets avec l'Oracle : le contexte de référence ne dégrade rien.
- **Lecture.** La borne haute est élevée : sur ces échecs, un contexte juste double la completeness. Les 7 échecs qui persistent avec l'Oracle sont analysés en section 4.
- **Prudence.** Ces gains portent sur des cas choisis parmi les échecs : ce sont des bornes hautes locales, pas une estimation pour tout le système. L'Oracle a aussi l'avantage d'un contexte plus court (7 extraits contre 10), donc moins de distracteurs.

## 4. Causes

### Par fait requis manqué (53)

| Cause retenue | Faits | Chiffrés | Valeur fausse | Corrigés par l'Oracle |
|---|---|---|---|---|
| Reranking : passage parmi les 20 candidats, écarté des 10 transmis | 17 | 12 | 0 | 15 |
| Retrieval : passage hors des 20 candidats | 15 | 15 | 1 | 13 |
| Extraction des tableaux : structure perdue | 6 | 2 | 2 | 2 |
| Extraction du texte : valeur coupée dans le PDF | 1 | 1 | 0 | 0 |
| Abstention à tort, fait dans le contexte | 8 | 5 | 0 | 6 |
| Génération : omission, fait dans le contexte | 5 | 3 | 0 | 1 |
| Génération : valeur erronée, fait dans le contexte | 0 | | | |
| Calcul | 0 | | | |
| Annotation à revoir | 1 | 1 | 1 | — |

- **Le contexte domine : 39 faits sur 53 (74 %)** se perdent avant le générateur (retrieval, reranking, extraction).
- **Ce sont surtout des tableaux.** Pour 30 des 32 faits de retrieval et de reranking, le passage de preuve est un chunk avec tableau : états financiers, tableaux par division, séries pluriannuelles.
- **Retrieval :** 12 des 15 passages manquants sont dans les listes BM25 et kNN, mais classés au-delà des 20 candidats reclassés. 3 sont absents des 100 + 100 candidats : u-bnp-17#3 (comptes sociaux, p. 657), u-tte-18#2 et u-lvmh-01#3.
- **Confirmation par l'Oracle :** 28 des 32 causes de retrieval et de reranking sont confirmées. Les 4 autres sont les faits de u-saf-20 : l'Oracle s'abstient aussi.

### Par question (cause dominante, 20 cas)

| Cause | Questions |
|---|---|
| Retrieval | 7 : bnp-02, u-tte-06, u-bnp-17, u-saf-06, u-tte-18, u-sch-20, u-lvmh-01 |
| Reranking | 3 : u-saf-07, u-sch-15, u-lvmh-09 |
| Abstention | 4 : u-lvmh-12, u-lvmh-13, u-lvmh-15, u-saf-20 |
| Extraction des tableaux | 2 : u-saf-09, u-sch-17 |
| Génération (omission) | 3 : u-saf-15, u-tte-16, u-lvmh-20 |
| Annotation à revoir | 1 : tte-09 |

### Erreurs numériques

v5 donne 4 valeurs fausses sur des faits requis, plus 1 affirmation chiffrée fausse hors faits requis (u-tte-06). **Aucune ne vient d'une erreur de calcul ou d'une lecture fautive d'un passage correct :**
- **bnp-02 (retrieval puis distracteur).**
  - La page qui fixe le seuil Wealth Management (5 M€) n'est pas transmise : elle est dans les listes profondes, au-delà des candidats.
  - Le modèle répond avec un autre seuil du contexte, 250 000 € (banque privée).
  - L'Oracle répond juste.
- **u-tte-06 (retrieval puis distracteur).**
  - Le tableau du chiffre d'affaires consolidé (p. 453) n'est pas transmis.
  - v5 cite le chiffre d'affaires d'un secteur (45 654 M$) et un montant en euros des informations sur cinq ans.
  - L'Oracle donne les 3 valeurs justes.
- **u-saf-09 (extraction de graphiques).**
  - Pages 235 et 290 : deux camemberts côte à côte (capital, droits de vote) sont aplatis en une seule liste.
  - « 8,57 % Salariés » y précède « 5,55 % Salariés », et v5 inverse les deux valeurs.
  - Sur la p. 486, l'ordre est correct : l'Oracle répond juste.
- **tte-09 (annotation).**
  - La question ne donne pas d'année, et la p. 440 décrit plusieurs augmentations de capital réservées aux salariés.
  - v5 cite celle de juin 2025 (10 572 824 actions), l'Oracle celles de la p. 440.
  - La référence (7 760 062) est à revoir avec l'annotateur. Elle n'a pas été modifiée.

**Calcul.**
- Aucun fait calculé requis n'est manqué par une erreur d'arithmétique. Le seul fait calculé manqué (u-saf-07#4) l'est faute de contexte.
- Avec l'Oracle, u-saf-07 échoue sur la comparaison entre divisions. La cause est l'extraction (en-têtes perdus), pas le calcul.

### Omissions de faits

49 des 53 faits manqués sont des omissions. Leur cause est presque toujours en amont.
- **Le passage n'est pas transmis (32 faits)**, le cas typique des réponses `partial`. Exemples :
  - u-bnp-17 : le résultat consolidé total et les comptes sociaux sont absents, seul le résultat part du Groupe est transmis ;
  - u-saf-06 : 4 valeurs sur 12 d'un tableau par division ;
  - u-lvmh-09 : part de marché Hennessy.
- **Abstention ou clarification alors que des faits sont présents (8 faits).**
  - u-lvmh-15 : le modèle répond juste (Tiffany, TAG Heuer, 1 667 M€). Le graphe remplace la réponse par une clarification, parce que la question ne cite pas de société et que le contexte en compte quatre. C'est une décision du code, pas du modèle.
  - u-lvmh-13 : l'indice « besoins process » désigne LVMH, mais un seul chunk Schneider dans le contexte suffit pour que le modèle demande une précision.
  - u-lvmh-12 : les variations −5 % et −1 % sont transmises, mais pas l'explication (effet de change). Le modèle s'abstient au lieu de répondre partiellement.
  - u-saf-20 : l'explication demande une inférence (intensité rapportée aux sièges.km). Le modèle refuse, y compris avec l'Oracle.
- **Structure de tableau perdue (u-sch-17).** Dans le tableau SSI de la p. 36, la colonne « Progrès en 2025 » est extraite à « 0 % ». Les résultats (862 M, 56 %, 75 %) ne figurent que sur la page de chiffres clés, sans libellé apparié. Le modèle ne peut donc pas dire quels objectifs sont dépassés, et l'Oracle fait moins bien (0/6).
- **Omission pure du générateur (2 faits textuels).**
  - u-saf-15#2 : la consultation des parties prenantes est omise, y compris avec l'Oracle.
  - u-tte-16#3 : l'explicitation du périmètre manque ; l'Oracle la donne.
- **Réponses très longues (u-lvmh-20, 15 faits).** Les parts de marché Hennessy sont omises par v5 au 1er passage alors que le passage est transmis. Avec l'Oracle, la réponse omet encore 6 valeurs présentes dans le contexte.

## 5. Améliorations proposées (non implémentées)

Elles sont classées par nombre de faits concernés. Chacune se mesure d'abord **sans LLM** quand c'est possible (rappel de pages au rejeu, comme `candidate_pool`), puis sur le jeu de développement.

1. **Reranking des tableaux (17 faits, 3 questions).**
   - **Constat.** Les passages corrects sont parmi les 20 candidats, mais le reranker les classe sous le 10e.
   - **Pistes :**
     - réserver dans les 10 extraits transmis une place aux 2 candidats de `cac40_tables`, aujourd'hui garantis seulement dans les candidats ;
     - ou transmettre 12 à 15 extraits quand les candidats contiennent des tableaux financiers.
   - **Mesure.** Rappel de pages @10 des faits requis par rejeu (0 appel). Puis completeness et tokens d'entrée sur les questions « tableau ».
2. **Profondeur du retrieval (12 faits).**
   - **Constat.** Les passages sont dans les listes BM25 et kNN, mais au-delà des 20 candidats reclassés.
   - **Piste.** Reclasser 40 candidats au lieu de 20 (`RERANK_DEPTH`). Dans un protocole antérieur, l'étude `results/rerank_s40.md` montrait +5 pts de Hit@10 à 50 candidats sur les originales, pour une latence ×2,6.
   - **Mesure.** Rejeu sans LLM, puis latence.
3. **Questions à plusieurs parties (u-bnp-17, u-tte-18 : passages hors des 100 + 100 candidats).**
   - **Constat.** Au 2e passage de v5, les candidats des sous-requêtes sont reclassés avec la question d'origine et sont presque tous écartés (« nouveaux retenus : 0 » dans les traces).
   - **Piste.** Reclasser chaque sous-requête avec son propre texte et réserver une place par partie.
   - **Contrainte.** Cela touche `src/graph.py`, figé par la baseline v5 : à faire dans une version v6, comparée à v5.
4. **Extraction des tableaux et graphiques (7 faits, 2 questions, et sans doute bien d'autres).**
   - **Constats.** Trois défauts identifiés :
     - en-têtes de groupe perdus dans les tableaux à deux niveaux (Safran p. 73 : divisions) ;
     - graphiques côte à côte aplatis en une seule liste (Safran p. 235 et 290) ;
     - valeurs graphiques extraites à 0 (Schneider p. 36).
   - **Pistes :**
     - recenser automatiquement les tableaux dont les colonnes répètent « 2024 | 2025 » sans libellé ;
     - repérer les pages où un même libellé suit deux valeurs ;
     - corriger la représentation (`src/table_repr.py`) ou ré-extraire ces pages.
   - **Contrainte.** Cela exige une réindexation partielle des chunks concernés, sans recalcul des autres embeddings.
5. **Abstentions et clarifications à tort (8 faits, 4 questions).**
   - **Constat.** La clarification du graphe écarte une réponse dont toutes les affirmations vérifiées portent sur une seule société (u-lvmh-15).
   - **Pistes :**
     - autoriser dans ce cas une réponse cadrée sur cette société, comme pour un indice ;
     - dans le prompt, préférer `partial` à `abstain` quand une partie des chiffres demandés est présente (u-lvmh-12).
   - **Mesure.** Le risque porte sur les 20 clarifications justifiées de v5 : il faut mesurer les deux côtés (abstention et clarification) sur les 200 questions.
6. **Évaluation.**
   - **Attribution des échecs.** Remplacer l'attribution `rag_eval.attribute`, fondée sur le seul avis du juge, par le contrôle littéral des valeurs utilisé ici.
   - **Oracle.** Adopter l'Oracle « passages vérifiés » dans `rag_eval`.
   - **Annotation.** Faire relire tte-09 par l'annotateur.
7. **Génération pure (2 faits).**
   - **Constat.** Les cas sont trop rares pour justifier un changement de prompt.
   - **Piste.** À revoir si les points 1 à 5 font remonter d'autres omissions.

Ordre recommandé : 1 et 2 (rejeu sans LLM, quasi gratuits, mesurés en section 8), puis 4, puis 5. Les points 3 et 5 modifient le graphe : ils relèvent d'une version v6, comparée à v5.

## 6. Limites

- **Échantillon.** 20 cas choisis parmi les échecs, avec une seule génération par configuration. Les intervalles sont larges, et la comparaison est faite sur des échecs (régression vers la moyenne).
- **Oracle en un seul passage.** L'Oracle passe par le générateur v4 (un appel), alors que v5 peut faire jusqu'à 3 appels. Son contexte est plus court.
- **Rejeu approximatif.** Les candidats du 2e passage v5 sont rejoués avec la détection de société de `src.companies`. Pour une valeur courte (moins de 3 chiffres), la présence dans un chunk reste approximative.
- **Juge et relecture.**
  - Le juge v3 est indicatif : sa relecture humaine reste à faire.
  - La relecture des 20 cas n'a été faite qu'une fois, sans relecture croisée. Les 12 corrections sont listées avec leur raison dans `REVIEW` et dans `report.md`.

## 8. Mesure des propositions 1 et 2, sans LLM

Script : `eval/retrieval_proposals.py`. Tests : `tests/test_retrieval_proposals.py`. Sorties :
`results/retrieval_proposals/` (`report.md`, `metrics.json`, `selections.jsonl`, scores du reranker en cache).

**Méthode.**
- **Rejeu du 1er passage de `src.search.retrieve`**, celui de v4 et de v5, sur les 178 questions avec réponse (374 faits requis). Aucun appel LLM.
- **Variantes simulées** à partir des mêmes listes BM25, kNN et RRF et des mêmes scores du reranker. Le code de production n'est pas modifié.
- **Validation :** la variante de base reproduit `retrieve` à l'identique, dans le même ordre, sur 30 questions tirées au sort.
- **Mesure principale :** le passage vérifié est-il transmis ? Pour un fait chiffré, c'est le chunk de la page de preuve qui contient la valeur, comme pour l'Oracle. Pour un fait textuel, c'est un chunk de sa page de preuve.
- **Statistiques :** écarts appariés à la base, bootstrap de 10 000 tirages (graine 0).

| Variante (candidats reclassés, extraits transmis) | Passage vérifié transmis | Écart [IC 95 %] | Questions « tableau » (n = 20) | Contexte transmis (caractères) | Reranker (médiane) |
|---|---|---|---|---|---|
| Base (20, 10) | 67,6 % | — | 17 % | 13 900 | 2,8 s |
| P1a : candidats `cac40_tables` garantis (20, 10) | 69,3 % | +1,6 pt [−1,9 ; +6,2] | 32 % | −3 % | 2,8 s |
| P1c : 2 places pour les chunks avec tableau (20, 10) | 69,3 % | +1,6 pt [−1,4 ; +5,9] | 29 % | −3 % | 2,8 s |
| P1b : K = 12 (20, 12) | 71,4 % | +3,7 pts [+0,0 ; +8,7] | 36 % | +19 % | 2,8 s |
| **P1b : K = 15 (20, 15)** | **73,0 %** | **+5,3 pts [+0,9 ; +10,6]** | **40 %** | +49 % | 2,8 s |
| P2 : profondeur 30 (30, 10) | 69,3 % | +1,6 pt [−2,1 ; +5,8] | 19 % | 0 % | — |
| P2 : profondeur 40 (40, 10) | 69,0 % | +1,3 pt [−2,5 ; +5,6] | 21 % | 0 % | 5,4 s |
| P1b + P2 (40, 15) | 74,6 % | +7,0 pts [+2,5 ; +12,4] | 35 % | +49 % | 5,4 s |

Les variantes P1a + P2 et P1c + P2 (+1,6 et +0,3 pt) figurent dans `report.md`. Latence du reranker : MPS, 19 questions, après chauffe ; P95 : 3,4 s à 20 candidats, 6,6 s à 40.

**Faits perdus dans l'analyse causale (32).** Nombre de faits dont le passage vérifié est transmis au 1er passage :

| | Base | P1a | P1c | K = 12 | K = 15 | Profondeur 40 | K = 15 + profondeur 40 |
|---|---|---|---|---|---|---|---|
| Perdus par le reranking (17) | 6 | 7 | 9 | 9 | 12 | 6 | 8 |
| Perdus par le retrieval (15) | 0 | 0 | 0 | 0 | 0 | 4 | 4 |

La base en transmet déjà 6. Ce sont des faits textuels, que l'analyse jugeait absents d'après le juge alors qu'un chunk de leur page est transmis. La mesure par page est plus large que celle du juge.

**Lecture.**
- **Seul gain significatif : transmettre plus d'extraits (P1b).**
  - K = 15 récupère 12 des 17 faits perdus par le reranking.
  - Il fait passer les questions « tableau » de 17 % à 40 % de passages transmis.
  - Il ne coûte aucune latence de reranking, mais 49 % de contexte en plus : environ 6 800 caractères, soit près de 1 700 tokens d'entrée à 4 caractères par token (estimation).
  - K = 12 fait les deux tiers du chemin pour 19 % de contexte en plus.
- **Places réservées (P1a, P1c) : gratuites, mais non significatives.**
  - Elles aident les questions « tableau » (+12 à +15 pts).
  - Elles déplacent des passages utiles ailleurs : questions factuelles 62 % → 57 %.
- **Profondeur du reranking (P2) : déconseillée seule.**
  - Elle retrouve 4 des 15 faits perdus par le retrieval, et aide les questions factuelles (+8 pts).
  - Elle dégrade les questions « contexte » et « multi-hop » (−5 et −7 pts), car plus de candidats signifie plus de concurrents pour les 10 places.
  - Elle double la latence du reranker (2,8 s → 5,4 s de médiane).
- **Combinaison K = 15 + profondeur 40 :** +1,7 pt seulement de plus que K = 15 seul, pour une latence doublée.

**Recommandation.**
1. Évaluer K = 12 et K = 15 avec le générateur sur le jeu de développement, puisque le rappel ne dit pas si le modèle exploite les extraits supplémentaires. Mesures : completeness, correctness, abstentions, tokens. Chaque variante coûte environ 200 générations et 180 jugements Gemini : à planifier sur une journée de quota.
2. Une variante intermédiaire se mesure sans LLM avec les scores en cache : 10 extraits, plus 5 seulement si leur score au reranker dépasse un seuil.
3. Écarter la profondeur 40 seule.

**Limites.**
- La mesure porte sur le 1er passage : le 2e passage de v5 peut retrouver certains passages.
- Pour un fait textuel, le passage vérifié est une approximation par page.
- Les questions « tableau » sont seulement 20 : leur écart reste indicatif.

## 9. Reproduire

```bash
RAG_ADAPTIVE=false PYTHONPATH=. python -m eval.oracle_causes   # 0 appel : générations et jugements en cache
PYTHONPATH=. python -m eval.retrieval_proposals                 # 0 appel LLM : scores du reranker en cache
```
