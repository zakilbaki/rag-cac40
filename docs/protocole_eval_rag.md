# Protocole d'évaluation du RAG standard (proposition, à valider)

Statut : **non lancé**. Ce document fixe le protocole avant tout calcul, pour qu'aucun choix ne soit ajusté après coup.

## 1. Système évalué

On évalue la configuration figée au moment du lancement. Tout est enregistré dans `config.json` :

| Élément | Réglage |
|---|---|
| Recherche | `src/search.retrieve` sur `cac40_bgem3` : BM25 + BGE-M3, fusion RRF (k = 60), 100 candidats, reranker v2-m3 sur les 20 premiers, filtre par société |
| Génération | `src/rag.answer` avec Gemini `gemini-3.5-flash-lite`, température 0, 10 chunks transmis |
| Contrôles du code | sources, nombres, calculs, réponse reconstruite, statuts `partial`, `abstain` et `clarify` |
| Traçabilité | commit git, empreinte du prompt système |

Aucune réécriture de requête, ni Multi-Query, ni HyDE, ni LangGraph.

## 2. Questions

- **Jeu utilisé** : les questions originales du jeu de développement (`questions_claude.jsonl` et `questions_user.jsonl`). Les paraphrases sont exclues : la robustesse de la recherche est déjà mesurée, et elles tripleraient le coût.
  - **A** : 178 questions avec une réponse dans le corpus.
  - **U** : 22 questions sans réponse dans le corpus (20 de Claude et 2 de l'utilisateur).
  - **N** : sous-ensemble de A. Ce sont les 51 questions qui ne nomment aucune société.
- **Jeu de test indépendant** : il n'est ni créé ni utilisé ici.
- **Limite** : aucune question de comparaison dans le jeu. Les comparaisons ne sont couvertes que par les essais et les tests unitaires. On peut ajouter un petit lot de comparaisons de développement si tu le demandes.

## 3. Annotations : `eval/rag_annotations.jsonl`, fichier séparé

Les fichiers de questions existants ne sont pas modifiés. Il faut une réponse de référence découpée en **faits clés** :

- 98 questions ont déjà une réponse. Je la découpe en faits clés sans en changer le contenu (`origin: "existing"`).
- 80 questions de l'utilisateur (niveaux factuel, tableau, contexte, multi-hop) n'ont que des pages. Je propose des faits clés tirés du texte de ces pages (`origin: "proposed"`).
- **Toutes les lignes restent à `validated: false` tant que tu ne les as pas relues.** L'évaluation ne démarre qu'avec 100 % de lignes validées.

Format (une ligne JSON par question) :

```json
{"id": "u-bnp-17", "expected": "answer",
 "accepted_companies": ["BNP Paribas"], "accept_clarify": false,
 "key_facts": [
   {"fact": "Résultat net consolidé total 2025 : 12 858 M€", "type": "number", "values": ["12858"], "pages": [202], "required": true},
   {"fact": "Résultat net part du Groupe 2025 : 12 225 M€", "type": "number", "values": ["12225"], "pages": [202], "required": true},
   {"fact": "Résultat net des comptes sociaux de BNP Paribas SA 2025 : … M€", "type": "number", "values": ["…"], "pages": [656], "required": true}],
 "origin": "existing", "notes": "", "validated": false}
```

| Champ | Contenu |
|---|---|
| `expected` | `answer` (questions A) ou `abstain` (questions U) |
| `key_facts` | Ce qu'une réponse complète doit contenir. `type` vaut `number` (comparaison automatique possible) ou `text`. `required: false` marque un détail utile mais non exigé. |
| `accept_clarify` | `true` par défaut pour les questions N. Une demande de clarification y est une bonne réponse, au même titre qu'une réponse correcte sur la société de référence. Pour une question U sans société, l'abstention et la clarification sont toutes deux acceptées. |
| `accepted_companies` | Une réponse sur une autre société est comptée « mauvaise société ». |

## 4. Exécution et reproductibilité

1. **Génération** : 200 requêtes Gemini, une par question, en séquence, sous le limiteur (15 par minute).
   - Sortie : `results/rag_eval/<run>/generations.jsonl`.
   - Contenu par question : identifiants et scores des chunks transmis, sortie brute du modèle, sortie contrôlée, latences, tokens.
   - Le texte des chunks se retrouve par leur identifiant dans `data/chunks.jsonl`, qui ne change pas.
2. **Jugement** : un appel par question, avec une sortie structurée. Sortie : `judgments.jsonl`.
3. **Calcul** : script déterministe, sans appel au LLM. Sorties : `metrics.json` et `report.md`.

Les sorties déjà produites ne sont jamais recalculées : on reprend là où le calcul s'est arrêté. La baseline des essais (`results/rag_trials.md`) est conservée.

## 5. Métriques et calculs

Notations :
- un fait est jugé `correct`, `incorrect` ou `absent` dans la réponse ;
- une question « répondue » a le statut `answer` ou `partial`.

| Métrique | Calcul | Questions |
|---|---|---|
| **Answer Correctness** | Faits `correct` ÷ (`correct` + `incorrect`), sur les questions répondues : la justesse de ce qui est affirmé. Au niveau question : correcte si au moins 1 fait `correct` et 0 `incorrect`. | A répondues |
| **Answer Completeness** | Faits requis `correct` ÷ faits requis. Une abstention compte 0. Aussi donnée sur les seules questions répondues. | A |
| **Faithfulness** | Affirmations présentées et jugées « prouvées par le texte des chunks qu'elles citent » ÷ affirmations présentées. Aussi donné : le taux d'affirmations rejetées par les contrôles du code (automatique). | A et U répondues |
| **Citation Precision** | Couples (affirmation, chunk cité) où le chunk contient au moins une partie de la preuve ÷ couples. Aussi donnée, en automatique : la part des citations qui tombent sur une page de référence (borne basse, car les pages de référence sont incomplètes). | idem |
| **Abstention Precision** | Questions U abstenues ÷ toutes les abstentions. Une abstention sur une question A est un faux positif. | A + U |
| **Abstention Recall** | Questions U abstenues ÷ 22. Un `partial` ou un `answer` sur une question U est compté à part comme réponse inventée. | U |
| **Clarification** | Sur N : part de `clarify`, part de réponses correctes, part de réponses sur une mauvaise société. | N |
| **Latence** | P50 et P95 du total, de la recherche (détection, encodage, recherche, reranking) et du LLM. L'attente du limiteur est comptée à part. Une question de chauffe est exclue. | toutes |
| **Tokens** | Entrée et sortie par question (moyenne, médiane, P95), total, nombre de questions possibles par jour sous le quota. Les tokens du juge sont comptés à part. | toutes |

**Faits numériques** : on contrôle d'abord en automatique. La valeur normalisée (`12 858` devient `12858`, `0,85` devient `0.85`) présente dans la réponse est comptée `correct`. Sinon, c'est le juge qui tranche (unités, arrondis, conversions). On publie le taux d'accord entre le contrôle automatique et le juge.

**Incertitude** : bootstrap, 10 000 tirages, graine 0, intervalle de confiance à 95 %. Avec seulement 22 questions U, les intervalles sur l'abstention seront larges. On publie aussi les effectifs bruts.

## 6. Juge LLM

- **Entrées** : la question, les faits clés, la réponse, les affirmations avec le texte des chunks qu'elles citent, et les 10 chunks transmis.
- **Sorties** (JSON) :
  - pour chaque fait : `correct`, `incorrect` ou `absent` dans la réponse, et `present` ou `missing` dans le contexte transmis ;
  - pour chaque affirmation : prouvée ou non ;
  - pour chaque citation : utile ou non.
- **Modèle proposé** : `gemini-3.5-flash`. C'est un modèle plus fort et différent du générateur, ce qui limite l'auto-complaisance. On vérifie son quota gratuit avec une seule requête avant de lancer. À défaut, on prend `gemini-3.5-flash-lite`, avec ce biais signalé.
- **Contrôle du juge** : tu relis 30 jugements tirés au hasard, et on publie le taux d'accord. Si l'accord est inférieur à 85 %, les métriques jugées sont présentées comme indicatives.

## 7. Retrieval ou génération : à qui la faute ?

Pour chaque fait requis, on croise deux questions : le fait est-il dans le contexte transmis (selon le juge) ? Est-il juste dans la réponse ?

| | Fait juste dans la réponse | Fait faux ou absent de la réponse |
|---|---|---|
| **Fait présent dans le contexte** | succès | **erreur de génération** : omission, abstention à tort, mauvaise valeur |
| **Fait absent du contexte** | réponse juste malgré un contexte sans le fait : à vérifier (mémoire du modèle ?) | **erreur de retrieval** |

Compléments automatiques, sans juge :
- `page_hit@10` et `page_recall@10` des pages de référence parmi les chunks transmis ;
- abstentions à tort, séparées selon qu'une page de référence a été transmise ou non ;
- affirmations non prouvées (génération) ;
- mauvaise société, séparée selon que l'erreur vient de la détection, du filtre ou du modèle.

Le rapport donne cette matrice, les effectifs de chaque catégorie, et 3 exemples par catégorie.

## 8. Budget (quota gratuit : 500 requêtes par jour, 15 par minute, 250 000 tokens par minute)

| Phase | Requêtes | Tokens d'entrée (estimation) | Durée minimale |
|---|---|---|---|
| Génération | 200 | environ 1,15 M | environ 15 min |
| Jugement | 200 | environ 1,4 M | environ 15 min |

Les deux phases ont lieu sur deux jours différents (le quota se remet à zéro à minuit, heure du Pacifique), ou le même jour si le juge a son propre quota. Aucun recalcul : les sorties sont gardées en cache.

## 9. À valider avant de lancer

1. Le périmètre (200 questions originales, sans les paraphrases).
2. Le format des annotations et la règle `accept_clarify` pour les questions sans société.
3. Que je prépare les faits clés des 178 questions (98 découpées, 80 proposées), puis que tu les relises.
4. Le modèle juge (`gemini-3.5-flash`) et la relecture de 30 jugements.
