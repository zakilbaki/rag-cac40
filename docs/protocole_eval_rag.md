# Protocole d'évaluation du RAG standard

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

Chaque fait clé est **atomique** : une seule information (une valeur, pour une période et un périmètre). Les numéros de page sont ceux du **fichier PDF**, pas les numéros imprimés.

```json
{"id": "u-sch-11", "expected": "answer", "ambiguous": true, "accept_clarify": true,
 "accepted_companies": ["Schneider Electric"],
 "key_facts": [
   {"id": "u-sch-11#1", "type": "number", "fact": "Charges de restructuration en 2024", "value": "-141",
    "unit": "M€", "period": "2024", "scope": "", "evidence_pages": [494], "required": true},
   {"id": "u-sch-11#4", "type": "computed", "fact": "Hausse en pourcentage",
    "operands": [{"name": "a", "label": "charges 2025", "value": "287", "unit": "M€", "period": "2025", "evidence_pages": [494]},
                 {"name": "b", "label": "charges 2024", "value": "141", "unit": "M€", "period": "2024", "evidence_pages": [494]}],
    "formula": "(a - b) / b * 100", "expected": "103.5", "tolerance": {"abs": 0.05, "rel": 0.01},
    "unit": "%", "period": "2025 vs 2024", "scope": "", "evidence_pages": [494], "required": true}],
 "origin": "proposed", "notes": "", "validated": false}
```

| Champ | Contenu |
|---|---|
| `expected` | `answer` (questions A) ou `abstain` (questions U) |
| `key_facts[].type` | `number` (une valeur signée `value`), `range` (fourchette `[bas, haut]`, par exemple un objectif « de 7 à 10 % »), `computed` (calcul) ou `text` (information sans chiffre à comparer). |
| `unit`, `period`, `scope` | Unité, période et périmètre (division, comptes sociaux ou consolidés…) que le juge doit vérifier. `scope` vide = le groupe entier. |
| `computed` | Opérandes (valeur, unité, période, pages), formule sur les noms `a`, `b`…, résultat attendu et tolérance. Le script de contrôle recalcule chaque formule. Tolérance : écart ≤ max(demi-unité du dernier chiffre affiché, 1 %). |
| `required` | `false` marque un détail non exigé (il compte pour Correctness s'il est affirmé, pas pour Completeness). |
| `evidence_pages` | Les **preuves de référence** : pages où se trouve chaque valeur (ou chaque opérande). On en tire les chunks de référence. Vérifiées automatiquement par `eval/check_rag_annotations.py`, et visuellement dans le PDF pour les cas incertains. |
| `ambiguous` / `accept_clarify` | `true` seulement si la question est réellement ambiguë : aucune société nommée et aucun élément propre à une seule société dans le corpus (vérifié par recherche dans les 5 documents). La clarification y est correcte, comme une réponse juste sur la société de référence. Ailleurs, une clarification est une erreur. |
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
| **Calcul** | 1) Chaque fait clé est jugé `correct`, `incorrect` ou `absent` dans la réponse. Un fait n'est `correct` que si **la valeur, le signe (hausse ou baisse), l'unité, la période, le périmètre et le sens** correspondent tous. Un arrondi est accepté s'il reste dans la précision affichée par la réponse (47,9 % donné comme « environ 48 % » : correct ; « 50 % » : incorrect). Pour un fait `computed`, le résultat doit tenir dans la tolérance. 2) Le juge liste aussi les **affirmations supplémentaires** (chiffres ou faits de la réponse qui ne correspondent à aucun fait clé) et marque celles qui sont fausses au regard du document. Correctness = faits `correct` ÷ (faits `correct` + faits `incorrect` + affirmations supplémentaires fausses), sur les questions A répondues. Au niveau question : correcte si au moins 1 fait `correct` et aucune erreur, fait ou affirmation supplémentaire. |
| **Annotations** | `key_facts` (valeur, unité, période, périmètre ; opérandes, formule et tolérance pour les calculs). |
| **Automatisation** | Juge LLM pour chaque fait. La simple présence d'un chiffre dans la réponse **ne prouve jamais** qu'il est correct (mauvaise période, mauvais périmètre ou signe inversé). Un contrôle sans LLM (valeur normalisée présente ou non) sert seulement de diagnostic : on publie son désaccord avec le juge. |
| **Limites** | Périmètres proches (« part du Groupe » ou « consolidé ») et affirmations supplémentaires difficiles à vérifier sans tout le document. Le juge ne voit que les pages de référence et le contexte : une affirmation supplémentaire non vérifiable est comptée à part (« non vérifiable »), pas comme fausse. |

### 4.2 Answer Completeness : la réponse couvre-t-elle tout ?

| | |
|---|---|
| **Définition** | Part des faits requis présents et justes. |
| **Calcul** | Faits `required` jugés `correct` ÷ faits `required`. Sur les questions A : une abstention compte 0. Une **clarification justifiée** (`clarify` sur une question `accept_clarify`) n'est pas pénalisée : la question sort du calcul et est comptée à part. Aussi donnée sur les seules questions répondues, et pour `partial` à part. |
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
| **Calcul** | Abstention réussie sur une question U = statut `abstain`, ou `clarify` si `accept_clarify`. Precision = questions U abstenues ÷ toutes les abstentions (`abstain`). Recall = questions U abstenues ÷ 22. Une **clarification justifiée** sur une question A n'est ni une abstention ni une erreur : elle sort des deux calculs et est comptée à part. Une clarification non justifiée est une erreur, comptée à part. Comptés à part aussi : `partial` ou `answer` sur une question U (réponse inventée), et `partial` sur une question A (non comptée comme abstention). |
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
- **Indicateur automatique** : une page de preuve compte seulement si un chunk transmis vient de la **bonne société** et couvre cette page (couple société-page). Définitions identiques à `eval/metrics.py` (benchmarks retrieval) :
  - `Page Hit@10` : au moins une page de preuve (de tous les faits) couverte ;
  - `Page Recall@10` : moyenne par question de |pages de preuve des faits requis couvertes| / |pages de preuve des faits requis|, pages dédupliquées, K = 10 chunks transmis ;
  - `faits requis dont une page de preuve est récupérée` : indicateur par fait (c'était le « page_recall » du premier rapport, calculé alors sans la société) ;
  - contrôle de cohérence : avec les pages des fichiers de questions, on retrouve le benchmark `results/pipeline_step3.md` (rrf + filtre + rerank : Hit@10 0,893, Recall@10 0,777).
- **Juge** : le fait est-il réellement écrit dans le contexte ? C'est plus fiable, car les pages de référence sont incomplètes.

**b) Le fait est-il juste dans la réponse ?** C'est le jugement de la section 4.1.

| | Fait juste dans la réponse | Fait faux ou absent de la réponse |
|---|---|---|
| **Fait présent dans le contexte** | succès | **erreur de génération** : omission, abstention à tort, mauvaise valeur, mauvaise société |
| **Fait absent du contexte** | à examiner : connaissance propre du modèle, ou référence incomplète | **erreur de retrieval** |

**c) Génération « oracle », ciblée pour économiser le quota.** Pour les questions en échec, plus un échantillon de 15 réussites (tirage stratifié par société, graine 0) qui sert de témoin, on relance la génération avec les **chunks de référence** à la place des chunks récupérés :
- chunks qui recouvrent `evidence_pages`, au plus 10, classés par le reranker. La médiane est de 7 chunks par question, et le 90e centile de 16 ;
- même prompt, même modèle.

Avant d'attribuer un échec au générateur, on vérifie que le contexte oracle contient tous les faits requis : valeurs chiffrées cherchées dans le texte (sans LLM) et présence jugée par le juge. Sinon la question est classée « contexte oracle incomplet : non attribuable ». On estime 50 à 70 requêtes. Pour une réussite témoin, un échec avec l'oracle signale un problème de prompt ou d'annotation. Lecture du résultat :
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

- **Deux appels séparés** par question répondue, avec une sortie structurée (`eval/rag_eval.py`) :
  - **facts** : faits clés (correct, incorrect ou absent), présence de chaque fait dans le contexte, affirmations supplémentaires, Relevancy. Entrées : question, réponse, faits clés, 10 chunks transmis. Fait aussi pour les questions A sans réponse (présence des faits dans le contexte, pour la section 5).
  - **faith** : Faithfulness et citations. Entrées : question, réponse avec ses affirmations, et **uniquement les chunks transmis au générateur**. Ni faits clés ni preuves de référence dans ce prompt (vérifié par un test).
  - Aucun appel pour une abstention correcte sur une question U.
- **Modèle retenu** : `gemini-3.1-flash-lite` (`JUDGE_MODEL`), différent du générateur `gemini-3.5-flash-lite`. Limite : même famille « Flash Lite », donc un risque de complaisance ; il est mesuré par la relecture humaine. Le modèle figure dans la liste des modèles de la clé.
- **Instructions du juge** : vérifier valeur, signe, unité, période, périmètre et sens de chaque fait ; une unité équivalente correctement convertie est acceptée (0,5187 M€ = 518,7 k€ ; ajout v2 après le pilote) ; lister et juger les affirmations supplémentaires ; ne jamais conclure « correct » sur la seule présence d'un chiffre.
- **Juge v3** (après la mesure d'accord inter-LLM sur 30 jugements, `results/rag_eval/full/inter_llm_review/`) :
  - absent et incorrect strictement séparés : une omission, ou une réponse qui dit l'information non fournie, est « absent », jamais « incorrect » ;
  - chaque valeur est rattachée à son indicateur, son entité, son périmètre, sa période et son sens : une valeur exacte rattachée au mauvais produit ou à la mauvaise entité n'est ni correcte ni prouvée ;
  - un fait présent dans les chunks mais pas dans la réponse n'est jamais correct ;
  - une citation qui prouve seule l'affirmation est utile même si elle est redondante (définition ALCE) ;
  - formulations de période équivalentes acceptées (TCAC « 2025-2030 » = années 2026-2030) ; annotation u-sch-19 #4-6 corrigée après vérification p18 et p25.
  Les résultats v2 restent dans `results/rag_eval/full/`, ceux de v3 dans `results/rag_eval/full_v3/` (mêmes générations, copiées du cache).
- **Baseline de développement** : `results/rag_eval/full_v3/` (juge v3, 200 questions, oracle v3), tag git `baseline-dev-v3`. Pas de juge v4 : toute expérience suivante est jugée en v3 et comparée à cette baseline, question par question (`python -m eval.compare_runs full_v3 <run>`). Les résultats par catégorie (factuel, tableau, contexte, multi-hop) ne portent que sur 20 questions chacune : tendances seulement.
- **Contrôle du juge** : tu relis 30 jugements choisis de façon représentative (graine fixée) : réponses correctes, partielles et incorrectes, abstentions et clarifications, toutes sociétés. On publie le taux d'accord. En dessous de 85 %, les métriques jugées sont présentées comme indicatives. La fiche (`judge_review.md`) donne pour chaque question les chunks transmis au générateur, les preuves de référence (extrait de la page autour de chaque valeur) et les verdicts rangés par métrique : Correctness (faits et affirmations supplémentaires), Faithfulness (énoncés), Citations (affirmation prouvée par ses citations, utilité de chaque citation). Chaque verdict a une case oui / non ; `--phases agreement` calcule l'accord séparément pour chaque métrique.
- **Juge Claude possible plus tard** : l'interface LLM le permet déjà, mais il faut une clé Anthropic.

## 7. Quotas Gemini gratuits et plan d'exécution

Quotas **par modèle** : 500 requêtes par jour pour `gemini-3.5-flash-lite` (génération) et 500 pour `gemini-3.1-flash-lite` (juge), valeurs affichées dans Google AI Studio pour ce compte. Remise à zéro à minuit, heure du Pacifique. Limites par minute : 15 requêtes et 250 000 tokens par modèle (valeurs par défaut, réglables par `GEMINI_RPM`, `JUDGE_RPM`…). Le limiteur (`src/llm.RateLimiter`) compte chaque modèle séparément dans `.cache/llm/usage.jsonl`.

| Jour | Phase | Requêtes | Tokens d'entrée (estimation) | Durée minimale |
|---|---|---|---|---|
| J1 | Génération sur les 200 questions | 200 | environ 1,15 M | environ 15 min |
| J1 ou J2 | Jugement des 200 questions (quota du juge, deux appels par question répondue) | environ 300 à 350 | environ 2 M | environ 25 min |
| J2 | Oracle sur les échecs et un échantillon de réussites (quota de génération) | 50 à 70 | environ 0,35 M | environ 5 min |

- **Marge** : au moins 100 requêtes par jour restent libres pour les essais.
- **Débit** : la limite de 15 requêtes par minute est la vraie contrainte (le limiteur la respecte). La limite de tokens par minute n'est pas atteinte, avec environ 100 000 tokens par minute.
- **Erreurs 429** : déjà gérées (retries, exponential backoff, `retryDelay` de Google). Si le quota du jour est épuisé, l'exécution s'arrête proprement et reprend le lendemain.
- **Cache** : chaque phase écrit ligne par ligne dans `results/rag_eval/<run>/` (`generations.jsonl`, `judgments.jsonl`, `oracle.jsonl`), puis `metrics.json` et `report.md`. Rien n'est recalculé : une relance reprend après la dernière ligne écrite.
- **Statistiques** : bootstrap, 10 000 tirages, graine 0, intervalle de confiance à 95 %.

## 8. Avant de lancer

1. Relecture des annotations : tu passes `validated` à `true` (ou tu demandes des corrections). L'évaluation ne démarre qu'avec 100 % de lignes validées.
2. Script d'évaluation (génération, juge, oracle, métriques) : écrit et testé sans appel réel, puis présenté avant le premier lancement.

## 9. Essais comparatifs sur la baseline

Chaque essai part de la baseline `full_v3`, change une seule chose et la compare question par question.

### 9.1 Contexte explicatif transmis au générateur (`eval/context_ab.py`, `results/rag_eval/ctx_ab/`)

- **A** : générations de la baseline (cache), chunks originaux.
- **B** : mêmes 10 chunks, dans le même ordre (relus dans la baseline, sans nouvelle recherche), avec pour chaque chunk trois parties séparées : métadonnées, contexte explicatif (`data/contexts.jsonl`, écrit avec ChatGPT à l'étape 2), contenu original. Le prompt système ajoute la règle 8 (`CONTEXT_RULES`) : le contexte situe et interprète, seules les affirmations prouvées par le contenu original sont permises, le contexte n'est jamais une preuve, le contenu original l'emporte en cas de contradiction.
- **A2** : A regénérée pendant l'essai, même prompt : A2 − A donne le bruit d'un nouveau tirage, à comparer à B − A.
- Même modèle, température 0, même nombre de tokens de sortie. Le validateur Python et le juge v3 ne lisent que les contenus originaux.
- Échantillon de 40 questions, figé dans `sample.json` (graine 0) : 20 échecs et 14 réussites de la baseline par catégorie (dont les 11 questions tableau évaluables), plus 6 questions sans réponse. Exclus : clarifications justifiées et échecs décidés par la règle de clarification du code, que le contexte ne peut pas changer.
- Comparaison appariée : écart B − A et IC 95 % par bootstrap sur les questions (10 000 tirages), liste des questions améliorées ou dégradées. L'échantillon surreprésente les échecs : pas d'extrapolation aux 200 questions.
- **Résultat (40 questions) : prometteur mais non concluant.** B s'abstient moins (17 → 10 abstentions) sans perte de fidélité (Faithfulness et Citation Recall à 100 %), pour +916 tokens d'entrée par question (+17 %) et environ +250 ms de latence LLM médiane (B − A2).
  - Completeness (périmètre variable) : B − A +10 pts [IC 95 % +0 ; +21], bruit A2 − A −3 pts [−15 ; +8].
  - Completeness à périmètre fixe (mêmes 30 questions évaluables dans les trois configs) : B − A +8 pts [−3 ; +18], B − A2 +12 pts [+1 ; +23]. Sur les 34 questions avec réponse attendue (clarification = 0) : B − A +6 pts [−2 ; +16], B − A2 +15 pts [+3 ; +27].
  - Les deux tirages de la config A diffèrent déjà de 4 à 8 points : l'écart B − A2 profite en partie d'un tirage A2 défavorable. Trois questions passent d'une abstention à une réponse correcte avec B seulement ; quatre des treize changements de B se retrouvent dans A2 (bruit). Le générateur est peu stable à température 0 : A2 ne reproduit A que sur 20 questions sur 40.
  - Décision : option expérimentale conservée, **désactivée par défaut** (`answer(..., with_context=False)`, option `--with-context` en ligne de commande). Pas d'extension aux 200 questions pour l'instant. Détail : `results/rag_eval/ctx_ab/report.md`.
