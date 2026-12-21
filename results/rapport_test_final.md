# Évaluation finale sur le jeu de test indépendant : v4 contre v5

Protocole : `docs/protocole_eval_finale.md`. Run le 2026-12-14.
- Jeu : tag `test-set-v1`, 100 questions et 243 faits clés, empreintes vérifiées avant le run (`question/SHA256SUMS`).
- Systèmes : tag `baseline-dev-v5`, `src/` identique au tag.
  - **v4** = `RAG_ADAPTIVE=false` ;
  - **v5** = graphe adaptatif (valeurs par défaut).
- Les deux systèmes ont généré en direct, sans reprise ni rejeu du développement.
- Commandes : `eval.rag_eval --phases generate judge metrics`, puis `eval.compare_paired --complete`.
- Juge : gemini-3.1-flash-lite, juge v3. Les métriques sont **indicatives** tant que la relecture humaine du
  juge (section 7) n'est pas faite.

Détail : `results/rag_eval/test_v4/`, `results/rag_eval/test_v5/` (`report.md`, `metrics.json`) et
`results/rag_eval/test_v5/paired_test_v4_test_v5.md`.

## 1. Résultats globaux (100 questions : 70 avec réponse, 10 ambiguës, 20 sans réponse)

Écart v5 − v4 apparié sur les mêmes 100 questions (bootstrap, 10 000 tirages, IC 95 %).

| Métrique | v4 | v5 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 94 % (n = 58) | 92 % (n = 63) | −2 pts [−6 ; +1] |
| Correctness (questions) | 90 % (n = 59) | 85 % (n = 66) | −5 pts [−12 ; +2] |
| Completeness (A, abstention = 0) | 65 % | 70 % | **+5 pts [+0 ; +10]** |
| Faithfulness | 100 % (n = 61) | 98 % (n = 68) | −2 pts [−6 ; +0] |
| Citation Recall / Precision | 99 % / 90 % | 99 % / 91 % | +0 / +0 pt |
| Abstention Recall (U) | 18 / 20 | 18 / 20 | +0 pt |
| Abstention Precision | 69 % | 75 % | +6 pts [−5 ; +18] |
| Page hit@10 / rappel des pages par fait | 91 % / 88 % | 91 % / 88 % | |
| Questions en échec (A, ni correcte et complète, ni clarification justifiée) | 33 | 28 | |
| Questions qui progressent / reculent | | | 9 / 3 |

Les Correctness sont calculées sur les questions répondues. v5 répond à 7 questions de plus, ce qui fait bouger
le dénominateur.

### Statuts et clarifications

| | v4 | v5 |
|---|---|---|
| Réponse attendue → answer / partial | 46 / 13 | 54 / 12 |
| Réponse attendue → abstain (abstention à tort) | 8 | 6 |
| Réponse attendue → clarify | 13 | 8 |
| Clarifications justifiées / injustifiées | 8 / 5 | 8 / 0 |
| Questions ambiguës (10) : clarify / réponse | 8 / 2 | 8 / 2 |
| Sans réponse → partial (t-bnp-17, t-tte-17, questions pièges) | 2 | 2 |

Chemins de v5 :
- 51 questions finissent au 1er passage ;
- 13 passent par le nœud de clarification : 8 demandes de précision et 5 réponses cadrées sur une société.
  Parmi ces 5, 3 sont correctes (dont 2 complètes : t-sch-13, t-tte-14), 2 sont fausses ou sans fait requis
  (t-saf-14, t-lvmh-14) ;
- 36 sont relancées (3 appels LLM).

## 2. Par catégorie (écart v5 − v4)

| Catégorie | Correctness (questions) | Completeness | Faithfulness |
|---|---|---|---|
| factuel (21) | 94 % → 94 %, +1 [−16 ; +18] | 87 % → 90 %, +3 [+0 ; +12] | 100 % → 94 %, −6 [−18 ; +0] |
| tableau (21) | 77 % → 62 %, −14 [−34 ; +0] | 47 % → 54 %, +7 [−2 ; +19] | 100 % → 97 %, −3 [−8 ; +0] |
| contexte (23) | 100 % → 100 % | 81 % → 83 %, +2 [−9 ; +14] | 100 % → 100 % |
| multi-hop (15) | 85 % → 77 %, −8 [−25 ; +0] | 57 % → 63 %, +6 [+0 ; +15] | 100 % → 100 % |
| sans réponse (20) | Abstention Recall 18/20 → 18/20 | | |

Les questions sans société (implicites et ambiguës) sont rangées dans leur catégorie (factuel, tableau,
contexte).

## 3. Latence et coût

| Mesure (génération) | v4 moyenne (médiane) | v5 moyenne (médiane) | écart moyen [IC 95 %] |
|---|---|---|---|
| Latence retrieval + LLM | 5,3 s (4,4 s) | 9,1 s (7,5 s) | +3,8 s [+2,7 ; +4,9] |
| Latence LLM | 2,3 s (1,6 s) | 4,9 s (3,8 s) | +2,6 s [+1,8 ; +3,5] |
| Tokens d'entrée | 5 595 (5 581) | 7 728 (5 735) | +2 132 [+1 591 ; +2 684] |
| Tokens de sortie | 243 (238) | 327 (245) | +84 [+53 ; +119] |
| Appels au générateur | 100 | 172 (64 × 1, 36 × 3) | +72 % |

- **Questions sans relance (64)** : latence LLM médiane de 1,7 s en v4 contre 1,9 s en v5. Tout le surcoût vient
  des 36 questions relancées.
- **Consommation du jour, d'après le journal** :
  - générateur : 272 appels réussis, 1,33 M de tokens en entrée et 57 k en sortie ;
  - juge : 293 appels, 1,58 M de tokens en entrée et 89 k en sortie ;
  - 70 erreurs 503 passagères, toutes réessayées avec succès ;
  - aucune génération en erreur, quota non atteint.

## 4. Questions en échec

« Échec » : réponse attendue, mais la question n'est ni correcte et complète, ni une clarification justifiée.
Causes attribuées sans oracle (non relancé), donc « retrieval probable » reste une hypothèse.

**v5 (28)**
- **Omission ou abstention à tort (13)** : t-bnp-07, t-saf-05, t-saf-06, t-saf-10, t-saf-11, t-saf-12, t-sch-08,
  t-sch-09, t-sch-12, t-sch-14, t-tte-05, t-tte-08, t-tte-13.
- **Retrieval probable (9)** : t-bnp-04, t-bnp-06, t-bnp-11, t-lvmh-11, t-lvmh-14, t-saf-04, t-saf-09, t-sch-10,
  t-tte-01.
- **Erreur de valeur (6)** : t-lvmh-05, t-lvmh-10, t-saf-14, t-sch-04, t-tte-04, t-tte-11.

**v4 (33)** : 20 omissions ou abstentions à tort, 9 retrieval probable, 4 erreurs de valeur. Liste complète dans
`results/rag_eval/test_v4/report.md`.

**Changements de v4 à v5**
- **Progressent (9)** :
  - t-sch-13, t-sch-14, t-tte-14 : clarification injustifiée → réponse ;
  - t-lvmh-08, t-sch-04 : abstention → réponse ;
  - t-bnp-12, t-sch-11, t-tte-05 : plus de faits ;
  - t-lvmh-03 : valeur corrigée.
- **Reculent (3)** :
  - t-lvmh-10 : partial → answer avec une erreur de valeur ;
  - t-saf-05 : partial → abstain ;
  - t-sch-08 : 3/3 → 1/3 faits requis.
- t-saf-14 et t-lvmh-14 sortent de la clarification mais restent en échec, sur une valeur fausse ou un fait
  manquant.

## 5. Comparaison avec le développement

| v5 | dev (200) | test (100) |
|---|---|---|
| Correctness (faits) | 98 % | 92 % |
| Completeness | 78 % | 70 % |
| Faithfulness | 99 % | 98 % |
| Abstention Recall | 21 / 22 | 18 / 20 |
| Clarifications injustifiées | 2 | 0 |
| Écart de Completeness avec v4 | +4 pts [−1 ; +8] | +5 pts [+0 ; +10] |

- **Niveau absolu plus bas sur le test**, pour v4 comme pour v5. Le jeu est plus difficile (30 % de questions
  « difficiles » selon son rédacteur, et pas de question écrite à partir des extraits). Il y a aussi un probable
  sur-ajustement au dev.
- **Le gain du graphe se reproduit.** Completeness +5 pts, à la limite de la significativité. Plus de
  clarification injustifiée, et 2 abstentions à tort en moins.
- **Le coût du graphe est plus élevé sur le test que sur le dev** : 36 relances contre 44 sur 200. La latence
  médiane passe de 4,4 s à 7,5 s.

## 6. Lecture

**v5 apporte plus de réponses complètes** : Completeness +5 pts [+0 ; +10], clarifications injustifiées 5 → 0,
abstentions à tort 8 → 6. Le niveau d'abstention sur les questions sans réponse ne change pas (18 / 20).

**Contreparties**, toutes non significatives mais de même sens :
- Correctness par question −5 pts [−12 ; +2], dont −14 pts sur les questions tableau ;
- Faithfulness −2 pts ;
- 3 reculs, dont une erreur de valeur ;
- latence médiane +3 s.

Les deux pièges « proches d'un sujet » (t-bnp-17, t-tte-17) reçoivent une réponse partielle dans les deux
systèmes. La garde v2 empêche le passage à « answer », mais ne corrige pas le comportement de v4.

## 7. Limites et suite

- **Juge LLM sans validation humaine.** La feuille de relecture des 30 jugements de v5 est prête :
  `results/rag_eval/test_v5/judge_review.md`. Sous 85 % d'accord pour une métrique, celle-ci reste indicative.
  Calcul de l'accord une fois la feuille remplie :
  `python -m eval.rag_eval --run test_v5 --all --annotations question/test_annotations.jsonl --phases agreement`.
- **Jeu généré par un modèle de langage dans une session séparée**. La validation des annotations a été déclarée en une seule fois.
- Un seul tirage par système ; 20 questions sans réponse seulement, d'où des intervalles larges.
- Oracle non relancé : les causes « retrieval probable » ne sont pas vérifiées.
- Aucune modification du système ni des annotations après le gel. Les résultats du test ne servent à aucun
  réglage.
