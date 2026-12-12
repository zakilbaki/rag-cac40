# Protocole d'évaluation du RAG standard (proposition, à valider)

Statut : **validé, non lancé** (annotations en relecture : `eval/rag_annotations.jsonl`, `docs/annotations_rag_relecture.md`). Le protocole est fixé avant tout calcul : aucun choix ne sera ajusté après avoir vu les résultats.

## 1. Système évalué

On évalue la configuration figée au moment du lancement. Tout est enregistré dans `config.json` :

| Élément | Réglage |
|---|---|
| Recherche | `src/search.retrieve` sur `cac40_bgem3` : BM25 + BGE-M3, fusion RRF (k = 60), 100 candidats, reranker v2-m3 sur les 20 premiers, filtre par société |
| Génération | `src/rag.answer` avec `gemini-3.5-flash-lite`, température 0, 10 chunks transmis, sortie structurée |
| Contrôles du code | sources, nombres, calculs, réponse reconstruite, statuts `answer`, `partial`, `abstain` et `clarify` |
| Traçabilité | commit git, empreinte du prompt système, révisions des modèles |

Aucune réécriture ni décomposition de requête, ni Multi-Query, ni HyDE, ni mémoire, ni LangGraph.

## 2. Questions

Le jeu utilisé est celui des questions originales de développement (`questions_claude.jsonl` et `questions_user.jsonl`).

| Groupe | Nombre | Rôle |
|---|---|---|
| **A** : avec réponse | 178 | Correctness, Completeness, Faithfulness, Relevancy, citations |
| **U** : sans réponse dans le corpus | 22 (20 de Claude, 2 de l'utilisateur) | Abstention |
| **N** ⊂ A : aucune société nommée | 51 | Clarification et mauvaise société |

- **Paraphrases exclues** : la robustesse de la recherche est déjà mesurée, et elles tripleraient le coût en requêtes Gemini.
- **Jeu de test indépendant** : ni créé ni utilisé.
- **Limites** :
  - aucune question de comparaison : ce cas n'est couvert que par les essais et les tests unitaires ;
  - seulement 22 questions U, donc des intervalles de confiance larges sur l'abstention.

## 3. Annotations : `eval/rag_annotations.jsonl`, fichier séparé

Les fichiers de questions existants ne sont pas modifiés.

- 98 questions ont déjà une réponse. Je la découpe en faits clés sans en changer le contenu (`origin: "existing"`).
- 80 questions de l'utilisateur n'ont que des pages. Je propose des faits clés tirés du texte de ces pages (`origin: "proposed"`).
- Chaque ligne reste à `validated: false` jusqu'à ta relecture. L'évaluation ne démarre qu'avec 100 % de lignes validées.

```json
{"id": "u-bnp-17", "expected": "answer",
 "accepted_companies": ["BNP Paribas"], "accept_clarify": false,
 "key_facts": [
   {"fact": "Résultat net consolidé total 2025 : 12 858 M€", "type": "number", "values": ["12858"],
    "evidence_pages": [202], "required": true},
   {"fact": "Résultat net part du Groupe 2025 : 12 225 M€", "type": "number", "values": ["12225"],
    "evidence_pages": [202], "required": true}],
 "origin": "existing", "notes": "", "validated": false}
```

| Champ | Contenu |
|---|---|
| `expected` | `answer` (questions A) ou `abstain` (questions U) |
| `key_facts` | Ce qu'une réponse complète doit contenir. `type` vaut `number` (contrôle automatique possible) ou `text`. `required: false` marque un détail non exigé. |
| `key_facts[].evidence_pages` | Les **preuves de référence** : pages où le fait se trouve. On en tire les chunks de référence (chunks qui recouvrent ces pages). |
| `accept_clarify` | `true` seulement si la question est réellement ambiguë (champ `ambiguous` : aucune société nommée et aucun élément propre à une seule société). La clarification y est correcte, comme une réponse juste sur la société de référence. Ailleurs, une clarification est une erreur. |
| `accepted_companies` | Une réponse portant sur une autre société est comptée « mauvaise société ». |

## 4. Métriques

Notations utilisées dans les tableaux :
- **Question répondue** : statut `answer` ou `partial`.
- **Fait** : un fait clé de l'annotation.
- **Affirmation** : un élément de `claims`, c'est-à-dire ce que le système présente comme vérifié.
- **Citation** : un couple (affirmation, chunk cité).
- **Contexte** : les 10 chunks transmis au LLM.

### 4.1 Answer Correctness : ce qui est affirmé est-il juste ?

| | |
|---|---|
| **Définition** | Justesse des faits que la réponse affirme, comparés à la référence. |
| **Calcul** | Chaque fait est jugé `correct`, `incorrect` ou `absent` dans la réponse. Correctness = `correct` ÷ (`correct` + `incorrect`), sur les questions A répondues. Au niveau question : correcte si au moins 1 `correct` et 0 `incorrect`. |
| **Annotations** | `key_facts` (avec `values` pour les chiffres). |
| **Automatisation** | Les faits `number` sont d'abord contrôlés sans LLM : la valeur normalisée (`12 858` devient `12858`) présente dans la réponse compte `correct`. Sinon, et pour les faits `text`, le juge LLM tranche. |
| **Limites** | Unités, arrondis et périmètres proches (« part du Groupe » ou « consolidé ») sont difficiles à juger, aussi bien en automatique que par un LLM. On publie le taux d'accord entre le contrôle automatique et le juge. |

### 4.2 Answer Completeness : la réponse couvre-t-elle tout ?

| | |
|---|---|
| **Définition** | Part des faits requis présents et justes. |
| **Calcul** | Faits `required` jugés `correct` ÷ faits `required`. Sur toutes les questions A : une abstention compte 0. Aussi donnée sur les seules questions répondues, et pour `partial` à part. |
| **Annotations** | `key_facts.required`. |
| **Automatisation** | Même procédé que Correctness (même appel au juge). |
| **Limites** | Dépend de la qualité du découpage en faits, pour les questions « contexte » et « multi-hop » surtout. D'où la relecture des annotations. |

### 4.3 Faithfulness : la réponse s'appuie-t-elle seulement sur le contexte ?

| | |
|---|---|
| **Définition** | Part de la réponse finale prouvée par le contexte transmis, citée ou non. Elle mesure l'invention, indépendamment de la référence. |
| **Calcul** | Le juge découpe le texte de `answer` en énoncés atomiques. Pour chacun, il dit s'il est prouvé par les 10 chunks. Faithfulness = énoncés prouvés ÷ énoncés, en moyenne sur les questions répondues (A et U). On ajoute le taux d'affirmations rejetées par les contrôles du code (automatique, sans juge). |
| **Annotations** | Aucune. |
| **Automatisation** | Juge LLM, en plus des contrôles déterministes déjà faits par le code (nombres, sources, calculs). |
| **Limites** | Le découpage en énoncés varie d'un appel à l'autre. Les paraphrases ou synthèses légitimes peuvent être jugées « non prouvées ». Un juge de la même famille de modèle que le générateur risque d'être complaisant. |

### 4.4 Answer Relevancy : la réponse traite-t-elle la question posée ?

| | |
|---|---|
| **Définition** | Est-ce que la réponse répond à la question, sans hors-sujet ni remplissage, indépendamment de sa justesse ? |
| **Calcul** | Note du juge entre 1 et 3 : 3 = répond directement, 2 = répond en partie ou noyé dans du hors-sujet, 1 = ne répond pas. Relevancy = moyenne ramenée sur [0, 1], sur les questions répondues. Les abstentions et clarifications sont exclues : leur pertinence est mesurée par les métriques d'abstention et de clarification. |
| **Annotations** | Aucune. |
| **Automatisation** | Juge LLM, dans le même appel que les autres jugements. Je n'utilise pas la version RAGAS (générer des questions à partir de la réponse, puis comparer leurs embeddings) : elle coûte plusieurs requêtes par question. |
| **Limites** | Subjective, et peu discriminante si presque toutes les réponses sont courtes et directes. On l'interprétera avec Completeness. |

### 4.5 Citation Recall et Citation Precision (définitions ALCE)

| | Citation Recall | Citation Precision |
|---|---|---|
| **Définition** | Part des affirmations entièrement prouvées par l'ensemble de leurs citations. | Part des citations qui apportent réellement une preuve. |
| **Calcul** | Affirmations dont le texte réuni des chunks cités prouve tout l'énoncé ÷ affirmations. | Une citation est utile si son chunk prouve l'affirmation à lui seul, ou si le retirer rend la preuve incomplète. Citations utiles ÷ citations. |
| **Annotations** | Aucune. | Aucune. |
| **Automatisation** | Juge LLM sur le texte des chunks cités. Côté code, déjà automatique : toute source non transmise est rejetée, et tout nombre doit figurer dans les chunks cités. Ces deux taux seront publiés. | Juge LLM, citation par citation. |
| **Indicateur automatique en plus** | Part des faits `correct` dont au moins une citation tombe sur une page de référence. | Part des citations qui tombent sur une page de référence. |
| **Limites** | Juge sujet aux erreurs sur les tableaux mal extraits du PDF. | Les pages de référence sont incomplètes (un chiffre se trouve souvent sur plusieurs pages), donc l'indicateur par pages n'est qu'une borne basse. |

### 4.6 Abstention Precision et Recall

| | |
|---|---|
| **Définition** | Le système s'abstient-il quand il le doit, et seulement dans ce cas ? Les cas positifs sont les questions U. |
| **Calcul** | Abstention réussie = statut `abstain`, ou `clarify` si `accept_clarify`. Precision = questions U abstenues ÷ toutes les abstentions. Recall = questions U abstenues ÷ 22. Comptés à part : `partial` ou `answer` sur une question U (réponse inventée), et `partial` sur une question A (non comptée comme abstention). |
| **Annotations** | `expected`. |
| **Automatisation** | Totale : on compare des statuts, sans juge. |
| **Limites** | Seulement 22 cas positifs : on donne les effectifs bruts et un intervalle bootstrap. Une abstention sur une question A peut être « honnête » si le contexte ne contenait pas la réponse : la section 5 la classe comme erreur de retrieval et non de génération. |

### 4.7 Clarification et mauvaise société (questions N)

- Part de clarifications, de réponses justes sur la société de référence et de réponses sur une autre société.
- Calcul entièrement automatique, à partir des statuts, des sociétés citées et de `accepted_companies`.

### 4.8 Latence P50 et P95

| | |
|---|---|
| **Définition** | Temps de bout en bout par question, et temps de chaque étape. |
| **Calcul** | P50 et P95 du total, de la recherche (détection, encodage, recherche, reranking) et du LLM. L'attente imposée par le limiteur de quota est mesurée à part et exclue du total. La première question (chauffe des modèles) est exclue. |
| **Annotations** | Aucune. |
| **Limites** | Mesurée sur ce Mac (MPS) et sur le réseau de Google : la latence du LLM varie selon l'heure. On ne compare donc les configurations que si elles ont été mesurées dans la même session. |

### 4.9 Consommation de tokens

| | |
|---|---|
| **Définition** | Tokens d'entrée et de sortie par question, d'après les compteurs renvoyés par Gemini (sortie = texte + raisonnement). |
| **Calcul** | Moyenne, médiane, P95 et total, séparément pour la génération, le juge et l'oracle (section 5). On en déduit le nombre de questions possibles par jour sous le quota gratuit. |
| **Annotations** | Aucune. |
| **Limites** | Aucune notable : c'est une donnée exacte de l'API, également écrite dans `.cache/llm/usage.jsonl`. |

## 5. Erreurs de retrieval ou erreurs de génération

On compare la génération à deux sources : les chunks récupérés, et les preuves de référence.

**a) Le fait est-il dans le contexte ?** Pour chaque fait requis, on regarde s'il est dans les 10 chunks transmis.
- **Indicateur automatique** : une page de `evidence_pages` est-elle couverte par un chunk transmis ? On en tire `page_hit@10` et `page_recall@10`.
- **Juge** : le fait est-il réellement écrit dans le contexte ? C'est plus fiable, car les pages de référence sont incomplètes.

**b) Le fait est-il juste dans la réponse ?** C'est le jugement de la section 4.1.

| | Fait juste dans la réponse | Fait faux ou absent de la réponse |
|---|---|---|
| **Fait présent dans le contexte** | succès | **erreur de génération** : omission, abstention à tort, mauvaise valeur, mauvaise société |
| **Fait absent du contexte** | à examiner : connaissance propre du modèle, ou référence incomplète | **erreur de retrieval** |

**c) Génération « oracle », ciblée pour économiser le quota.** Pour les seules questions en échec, on relance la génération avec les **chunks de référence** à la place des chunks récupérés :
- chunks qui recouvrent `evidence_pages`, au plus 10, classés par le reranker. La médiane est de 7 chunks par question, et le 90e centile de 16 ;
- même prompt, même modèle.

On estime 40 à 60 requêtes. Lecture du résultat :
- **réussite avec l'oracle, échec avec les chunks récupérés** : erreur de retrieval confirmée ;
- **échec dans les deux cas** : erreur de génération, ou annotation à revoir.

| Catégorie finale | Règle |
|---|---|
| Retrieval : aucune preuve récupérée | Aucun fait requis dans le contexte, et l'oracle réussit |
| Retrieval : preuve partielle | Une partie des faits seulement dans le contexte (cas de `partial`) |
| Génération : omission ou abstention à tort | Fait dans le contexte mais absent de la réponse |
| Génération : erreur de valeur | Fait dans le contexte mais faux dans la réponse |
| Génération : invention | Énoncé non prouvé (Faithfulness) ou affirmation rejetée par le code |
| Mauvaise société | Séparée selon la cause : détection, filtre ou modèle |
| Annotation douteuse | Échec avec l'oracle alors que la réponse paraît juste à la relecture |

Le rapport donne la matrice, les effectifs de chaque catégorie et 3 exemples par catégorie.

## 6. Juge LLM

- **Appel** : un seul par question, avec une sortie structurée. Il regroupe tous les jugements : faits (réponse et contexte), énoncés pour Faithfulness, affirmations et citations, et Relevancy.
- **Entrées** : la question, les faits clés, la réponse, les affirmations avec le texte des chunks cités, et les 10 chunks transmis. Environ 7 000 tokens.
- **Modèle proposé** : `gemini-3.5-flash`. Il est différent du générateur et plus fort, ce qui limite l'auto-complaisance. Il figure dans la liste des modèles de ta clé ; son quota gratuit sera vérifié par une seule requête. À défaut, on prend `gemini-3.5-flash-lite`, avec ce biais signalé.
- **Contrôle du juge** : tu relis 30 jugements tirés au hasard (graine fixée), et on publie le taux d'accord. En dessous de 85 %, les métriques jugées sont présentées comme indicatives.
- **Juge Claude possible plus tard** : l'interface LLM le permet déjà, mais il faut une clé Anthropic.

## 7. Quotas Gemini gratuits et plan d'exécution

Quota : 500 requêtes par jour (remise à zéro à minuit, heure du Pacifique), 15 par minute, 250 000 tokens par minute.

| Jour | Phase | Requêtes | Tokens d'entrée (estimation) | Durée minimale |
|---|---|---|---|---|
| J1 | Génération sur les 200 questions | 200 | environ 1,15 M | environ 15 min |
| J2 | Jugement des 200 questions | 200 | environ 1,4 M | environ 15 min |
| J2 ou J3 | Oracle sur les questions en échec | 40 à 60 | environ 0,3 M | environ 4 min |

- **Marge** : au moins 100 requêtes par jour restent libres pour les essais.
- **Débit** : la limite de 15 requêtes par minute est la vraie contrainte (le limiteur la respecte). La limite de tokens par minute n'est pas atteinte, avec environ 100 000 tokens par minute.
- **Erreurs 429** : déjà gérées (retries, exponential backoff, `retryDelay` de Google). Si le quota du jour est épuisé, l'exécution s'arrête proprement et reprend le lendemain.
- **Cache** : chaque phase écrit ligne par ligne dans `results/rag_eval/<run>/` (`generations.jsonl`, `judgments.jsonl`, `oracle.jsonl`), puis `metrics.json` et `report.md`. Rien n'est recalculé : une relance reprend après la dernière ligne écrite.
- **Statistiques** : bootstrap, 10 000 tirages, graine 0, intervalle de confiance à 95 %.

## 8. À valider avant de lancer

1. Le périmètre : 200 questions originales, sans les paraphrases.
2. Le format des annotations et la règle `accept_clarify` pour les questions sans société.
3. Que je prépare les faits clés des 178 questions (98 découpées, 80 proposées), puis que tu les relises.
4. Le modèle juge (`gemini-3.5-flash`), la relecture de 30 jugements et la génération oracle ciblée.
