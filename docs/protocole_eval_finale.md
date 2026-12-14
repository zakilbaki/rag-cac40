# Protocole d'évaluation finale sur le jeu de test indépendant

Statut : **validé, exécuté le 2026-12-14** (tag `test-set-v1` ; rapport : `results/rapport_test_final.md`). Jeu de test construit (100 questions, 243 faits clés) dans
`question/`, validé (`validated: true` sur les 100 lignes), non figé.

**Mode de validation (2026-12-14)** : l'utilisateur a déclaré avoir relu les 100 questions et leurs faits clés,
puis a demandé de les valider toutes en une fois. Les 100 lignes ont été passées à `true` d'après cette
déclaration, sans passer par l'interface de relecture question par question (`eval/review_test_set.py`) :
aucune décision ni commentaire n'y est enregistré, et aucune question n'est marquée « à corriger ». Aucune
question ni aucun fait n'a été modifié. Fichier d'origine sauvegardé : `question/test_annotations.backup.jsonl`. Pages de départ tirées au hasard :
`docs/test_pages_tirage.md` (`eval/draw_test_pages.py`). Rien ne sera lancé avant la validation des annotations.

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

Fichiers : `question/test_questions.jsonl` et `question/test_annotations.jsonl` (relecture :
`question/test_set_review.md`, rapport : `question/test_set_quality_report.md`, sources : `question/test_set_build/`).

### Construction effective (2026-12-14)

Les questions et les annotations ont été **générées par un agent Codex dans une session séparée**, indépendante
de celle qui a développé le système. C'est un écart à la décision 1 (section 7) : les questions ne sont pas
écrites par un humain.
- **Codex n'a pas consulté** : les chunks, les index, les sorties du RAG ni les résultats.
- **Codex a lu** : les PDF, le tirage, ce protocole, le format des annotations et des utilitaires d'évaluation.
- **Questions du dev** : Codex ne les a ouvertes qu'après avoir rédigé les 100 questions. 11 questions écartées
  ont ensuite été remplacées en connaissant le dev, pour s'en éloigner.
- **Pages de départ** : 3 ont été remplacées par une page de réserve (t-lvmh-10, t-lvmh-16, t-tte-16). Celle de
  t-tte-16 sort de la règle écrite : la page tirée n'était pas vide, mais ne se prêtait pas à une question ambiguë.
- **Vérification par la session de développement** (sans exécuter le RAG ni l'évaluation) :
  - la répartition est conforme ;
  - chaque page tirée sert une fois, en dehors des 3 remplacements ;
  - la structure est conforme et les valeurs chiffrées sont retrouvées sur leurs pages de preuve
    (`eval/check_rag_annotations`) ;
  - aucun doublon ni paraphrase des questions du dev ;
  - pour les 20 questions sans réponse, une recherche textuelle sur les thèmes n'a trouvé aucune réponse.

  Cette vérification **n'est pas une validation humaine**. Les 108 faits textuels ne sont pas vérifiables
  automatiquement.
- **Questions ambiguës** : le schéma des annotations est celui du dev (`expected: answer`, `ambiguous` et
  `accept_clarify: true`, faits de la société de la page tirée). Une demande de précision et une réponse sur la
  société de référence sont toutes deux acceptées. Le taux de demandes de précision est rapporté à part.

L'évaluation ne démarre qu'avec 100 % des lignes à `validated: true`, validées par vous. Une vérification
par un autre LLM n'est pas une validation humaine.

## 3. Déroulé

1. Création des questions et des pages de référence (qui écrit : décision ouverte, section 7).
2. Annotation des faits clés, puis relecture et validation humaine de 100 % des lignes.
3. Gel du jeu : empreinte, commit et tag `test-set-v1`. Les outils d'évaluation sont prêts (2026-12-14), sans
   changement du système évalué ni des sorties du dev :
   - `--annotations question/test_annotations.jsonl` pour `eval/rag_eval.py`, `eval/compare_paired.py` et
     `eval/compare_runs.py` ;
   - l'évaluation n'accepte que `validated: "dev_reference"` (dev) ou `validated: true` (validation humaine) ;
     tout autre valeur, y compris une vérification par un LLM, est refusée ;
   - `python -m eval.check_rag_annotations --test` contrôle la structure et les preuves sur les identifiants du test ;
   - les questions `t-` forment leur propre jeu dans les rapports (« jeu de test indépendant ») ;
   - relecture du juge : la feuille `judge_review.md` tire 30 jugements par strates (graine fixe), pas un tirage
     simple.

   Commandes : section 8.
4. Génération v4, puis v5, en direct : `results/rag_eval/test_v4/` et `test_v5/`.
5. Jugement par le juge v3, avec les mêmes prompts. Chaque run est jugé séparément : aucun jugement n'est repris
   d'un run à l'autre.
6. Métriques et comparaison appariée v5 − v4 (`eval/compare_paired --complete`) : elle porte sur les 100
   questions des deux runs, et elle est refusée s'il manque une génération ou un jugement requis dans l'un d'eux.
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
| Juge : faits et fidélité, par système | au plus 2 × 100 par système |

En tout : environ 250 appels au générateur et 300 à 400 au juge. Cela tient en un jour avec le quota de
500 requêtes par jour et par modèle, si rien d'autre ne tourne ce jour-là. Sinon, sur deux jours. Le cache
permet de reprendre après une coupure.

## 6. Ce qui n'est pas fait

- Aucune nouvelle optimisation, aucun audit exhaustif.
- Aucune relance de l'oracle.
- Aucune comparaison avec v3.
- Un seul tirage par système. D'après le dev, régénérer un même contexte change environ 6 verdicts sur 40.

## 7. Décisions (validées le 2026-12-14)

1. **Auteur des questions** : décidé « vous », puis remplacé par un agent Codex dans une session séparée
   (section 2, « Construction effective »). Validation humaine des 100 lignes toujours requise avant le run.
2. **Taille** : 100 questions.
3. **Relecture humaine du juge** : 30 questions tirées au hasard, pour mesurer l'accord avec le juge.

## 8. Commandes finales (à lancer seulement dans cet ordre, après la validation)

Depuis la racine du dépôt. Préfixe commun : `PYTHONPATH=. HF_HUB_OFFLINE=1`. L'oracle n'est jamais lancé :
toutes les commandes d'évaluation donnent `--phases` explicitement.

### A. Validation (vous)

1. Relire `question/test_set_review.md`. Corriger une question dans `question/test_set_build/q_<société>.py`, puis
   régénérer tant qu'aucune ligne n'est validée :

   ```bash
   .venv/bin/python question/test_set_build/build.py
   ```

2. Passer `validated` à `true` dans `question/test_annotations.jsonl`, ligne par ligne, seulement après relecture.
3. Contrôle : le résultat doit être « 100 validées par un humain ; preuves vérifiées » et « aucun problème ».

   ```bash
   PYTHONPATH=. .venv/bin/python -m eval.check_rag_annotations --test
   ```

### B. Gel du jeu

```bash
shasum -a 256 question/test_questions.jsonl question/test_annotations.jsonl > question/SHA256SUMS
```

```bash
git add question && git commit -m "data: freeze independent test set (test-set-v1)"
```

```bash
git tag -a test-set-v1 -m "Jeu de test indépendant figé" && git push && git push origin test-set-v1
```

### C. Évaluation

Contrôles avant le premier appel : l'arbre de travail est propre, les empreintes correspondent et la
configuration est celle de `baseline-dev-v5`.

```bash
git status --short -- src eval question && shasum -c question/SHA256SUMS && git diff --stat baseline-dev-v5 -- src
```

v4 (`RAG_ADAPTIVE=false`), puis v5 (valeurs par défaut), en direct :

```bash
RAG_ADAPTIVE=false PYTHONPATH=. HF_HUB_OFFLINE=1 .venv/bin/python -m eval.rag_eval --run test_v4 --all --annotations question/test_annotations.jsonl --phases generate judge metrics
```

```bash
PYTHONPATH=. HF_HUB_OFFLINE=1 .venv/bin/python -m eval.rag_eval --run test_v5 --all --annotations question/test_annotations.jsonl --phases generate judge metrics
```

Si le quota du jour est atteint, la commande s'arrête. Relancée telle quelle, elle reprend depuis le cache.

Comparaison appariée sur les 100 questions :

```bash
PYTHONPATH=. .venv/bin/python -m eval.compare_paired test_v4 test_v5 --annotations question/test_annotations.jsonl --complete
```

### D. Relecture humaine du juge (30 jugements de v5)

Remplir `results/rag_eval/test_v5/judge_review.md` (oui / non), puis :

```bash
PYTHONPATH=. .venv/bin/python -m eval.rag_eval --run test_v5 --all --annotations question/test_annotations.jsonl --phases agreement
```

### Sorties attendues

- `results/rag_eval/test_v4/` et `results/rag_eval/test_v5/` : `report.md`, `metrics.json`, `judge_review.md`.
- `results/rag_eval/test_v5/paired_test_v4_test_v5.md`.

Le rapport final est rédigé ensuite, sans modifier le système ni les annotations.
