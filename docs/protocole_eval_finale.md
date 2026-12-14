# Protocole d'évaluation finale sur le jeu de test indépendant

Statut : **proposé, non validé, non lancé.** Le jeu de test n'existe pas encore : ni question, ni annotation,
ni fichier. Rien ne sera lancé avant votre validation de ce protocole puis des annotations.

Le protocole est fixé avant tout calcul. Après les résultats, aucun réglage n'est modifié et aucun
résultat n'est recalculé avec un autre réglage.

## 1. Systèmes évalués (figés)

| Système | Réglage | Rôle |
|---|---|---|
| **v5** | tag `baseline-dev-v5`, valeurs par défaut (`RAG_ADAPTIVE=true`) | système final, mesure principale |
| **v4** | même commit, `RAG_ADAPTIVE=false` | comparaison appariée : apport du graphe |

- Aucun seuil, prompt, retrieval ni stratégie de transformation ne change entre le tag et le rapport.
- **v5 est généré de bout en bout en direct.** Pas de reprise du 1er passage v4 ni de rejeu : cela lève la
  principale limite de l'évaluation de développement.
- Chaque run enregistre :
  - le commit ;
  - la configuration (`gen_config`) ;
  - l'empreinte du prompt système ;
  - les modèles (générateur gemini-3.5-flash-lite, juge gemini-3.1-flash-lite, juge v3) ;
  - la date et la clé API utilisée (projet 1 ou 2, jamais la clé elle-même).

## 2. Jeu de test indépendant

### Contraintes d'indépendance

- Les questions sont écrites sans regarder les sorties du système, ni sur le dev ni sur le test.
- Pas de question ancrée sur un extrait exact retrouvé par le système. On part des pages des DEU, choisies
  au hasard dans chaque document, pas des chunks.
- Aucune question du dev ni paraphrase d'une question du dev. Une vérification de doublons est faite sur le texte
  et les pages de référence.
- Les fichiers de test ne sont lus par aucun script de développement. Ils sont créés une seule fois, puis figés
  (empreinte SHA-256 et tag `test-set-v1`) avant le premier run.

### Composition proposée : 100 questions

| Groupe | Nombre | Détail |
|---|---|---|
| A : avec réponse, société nommée | 60 | 12 par société ; factuel, tableau, contexte et multi-hop, 15 de chaque |
| A : sans société nommée | 20 | 10 avec un indice qui désigne une seule société (réponse attendue), 10 vraiment ambiguës (clarification attendue) |
| U : sans réponse dans le corpus | 20 | 4 par société ; dont 5 proches d'un sujet traité (piège type tte-17) |

- Pourquoi 100 : coût API compatible avec 1 à 2 jours de quota (section 5), et 20 questions U au lieu de 22
  en dev. Les intervalles sur l'abstention restent larges : à interpréter comme tels.
- Les questions de comparaison entre sociétés restent hors périmètre, comme en développement.

### Annotations

Même format que `eval/rag_annotations.jsonl` :
- faits clés avec valeur, unité, période, périmètre, pages de preuve et caractère requis ;
- statut attendu ;
- `accept_clarify` ;
- `ambiguous` ;
- sociétés acceptées.

Fichiers prévus, non créés : `eval/test_questions.jsonl` et `eval/test_annotations.jsonl`.

L'évaluation ne démarre qu'avec 100 % des lignes à `validated: true`, validées par vous. Une vérification
par un autre LLM n'est pas une validation humaine.

## 3. Déroulé

1. Création des questions et des pages de référence (qui écrit : décision ouverte, section 7).
2. Annotation des faits clés, puis relecture et validation humaine de 100 % des lignes.
3. Gel du jeu : empreinte, commit et tag `test-set-v1`. Option `--annotations` ajoutée à `eval/rag_eval.py`
   (seul changement de code ; il ne touche pas le système évalué).
4. Génération v4, puis v5, en direct : `results/rag_eval/test_v4/` et `test_v5/`.
5. Jugement par le juge v3, avec les mêmes prompts. Un jugement n'est repris entre v4 et v5 que si la réponse
   est identique sur tout ce que lit le juge.
6. Métriques et comparaison appariée v5 − v4 (`eval/compare_paired`).
7. Relecture humaine d'un échantillon de verdicts du juge (décision ouverte, section 7).
8. Rapport final, avec toutes les questions en échec listées. Aucune correction n'est faite après coup.

## 4. Métriques et lecture

Les métriques et leur calcul sont ceux du développement. Écarts appariés avec IC 95 % par bootstrap
(10 000 tirages).

- **Mesures principales (v5)** :
  - Correctness (faits) ;
  - Completeness (A, abstention = 0) ;
  - Faithfulness ;
  - Abstention Recall et Precision ;
  - clarifications justifiées et injustifiées ;
  - réponses données à une question U.
- **Mesures secondaires** :
  - Citation Recall et Precision ;
  - résultats par catégorie ;
  - latence (médiane) ;
  - tokens ;
  - appels LLM par question ;
  - chemins du graphe.
- **Comparaison au dev** : un écart net entre dev et test indique un sur-ajustement au dev (seuils, indices).
  Il est rapporté, pas corrigé.
- Pas de seuil de succès imposé a posteriori. Les métriques restent indicatives tant que le juge n'est pas
  validé par un humain.

## 5. Coût estimé (100 questions)

| Poste | Appels |
|---|---|
| v4 : génération | 100 |
| v5 : génération et reformulation (≈ 1,4 appel par question, d'après le dev) | ≈ 145, borné à 300 |
| Juge : faits et fidélité, par système | ≈ 2 × 100 par système, moins les jugements repris |

En tout : environ 250 appels au générateur et 300 à 400 au juge. Cela tient en un jour avec le quota de
500 requêtes par jour et par modèle, si rien d'autre ne tourne ce jour-là. Sinon, sur deux jours. Le cache
permet de reprendre après une coupure.

## 6. Ce qui n'est pas fait

- Aucune nouvelle optimisation, aucun audit exhaustif.
- Aucune relance de l'oracle.
- Aucune comparaison avec v3.
- Un seul tirage par système. D'après le dev, régénérer un même contexte change environ 6 verdicts sur 40.

## 7. Décisions à prendre avant le lancement

1. **Auteur des questions.** Proposition : vous écrivez les questions à partir de pages tirées au hasard. Je
   peux ensuite proposer les faits clés à partir de ces pages, que vous validez. Si c'est moi qui écris les
   questions, le jeu est moins indépendant : je connais les forces et les faiblesses du système.
2. **Taille** : 100 questions (proposé), ou moins si l'annotation est trop longue.
3. **Relecture humaine du juge** : 30 questions tirées au hasard, pour mesurer l'accord avec le juge (proposé),
   ou aucune.
