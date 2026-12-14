# Caching applicatif : proposition

Statut :
- **implémenté** le 2026-12-14 (C1 à C7 retenus tels que proposés) ; voir la section 9 ;
- seule mesure faite pour la rédiger : les durées de la recherche (sans LLM) sur 40 questions de développement ;
- aucun appel d'API, aucune nouvelle expérimentation RAG ; le jeu de test (`question/`) n'a pas servi.

## 0. En bref

**Deux caches exacts, côté application** :
- **Cache des réponses**, dans l'API. Clé : la question autonome (celle que reçoit le RAG), le mode et l'empreinte
  du pipeline. Un succès répond en quelques millisecondes, sans appel LLM ni file d'attente.
- **Cache de la recherche**, injecté dans les pipelines par les points d'entrée qui existent déjà
  (`graph.Deps.retrieve`, `rag.answer(retrieve_fn=...)`). Il évite environ 2,6 s de recherche quand le même
  résultat sert à nouveau : nouvel essai après une erreur LLM, passage v4 ↔ v5.

**Pas de cache sémantique.** Deux questions sur des années ou des sociétés différentes ont des embeddings proches,
et un faux succès donnerait un chiffre faux avec une citation valide.

**Principe directeur : un cache ne change jamais un résultat.** Un succès rend exactement ce que le pipeline a
rendu pour la même clé. Toute modification du pipeline (code, prompt, modèle, réglage, index) change l'empreinte
et invalide le cache.

**Évaluations.** Elles n'utilisent pas le cache : il ne vit que dans l'API. `src/graph.py`, `src/rag.py` et
`src/search.py` ne sont pas modifiés.

## 1. Existant

**Ce qui est déjà mis en cache :**

| Élément | Où | Portée |
|---|---|---|
| Modèles (BGE-M3, reranker, tables) | `lru_cache` dans `src/embed.py` et `src/search.py` | Un chargement par processus, avec préchauffage au démarrage de l'API. |
| Pages PDF rendues | `render_page`, `lru_cache(64)` dans `src/api.py`, plus `Cache-Control: private, max-age=3600` | Une page déjà vue n'est pas redessinée. |
| Réutilisation de la sortie v4 dans v5 | `graph.Deps.seed` | Évaluation seulement, pas l'API. |
| Vecteurs, tokens, index | `.cache/` (hors git) | Construction et évaluation. |

Aucun cache ne porte sur les réponses ou les recherches de l'API.

**Où passent le temps et le quota :**

| Étape | Coût | Source |
|---|---|---|
| Chargement des modèles | 13,8 s, une fois | Mesure du 2026-12-14 |
| Encodage de la question (BGE-M3) | 41 ms (médiane) | 40 questions dev, recherche seule |
| BM25 + kNN Elasticsearch | 40 à 59 ms | idem |
| Reranking (top 20) | 2,5 s (médiane) | idem |
| Recherche complète | 2,65 s (médiane), 2,9 s (p90) | idem, identique au 2e passage : rien n'est mis en cache aujourd'hui |
| Recherche + LLM, v5 | 4,7 s (médiane), 6,7 s (moyenne) | `results/baseline_dev_v5.md` |
| Appels LLM par question, v5 | 1 en général ; 3 pour les questions relancées (44 sur 200) | idem |
| Quota Gemini (génération) | 500 requêtes par jour et par modèle | `src/config.py` |

**Lecture.** Le reranker fait l'essentiel de la latence de recherche, et le LLM l'essentiel du reste et tout le
quota. Avec 500 requêtes par jour, une question répétée coûte entre 1/500 et 3/500 du quota quotidien.

## 2. Principes

1. **Exactitude avant tout.** Les clés sont exactes. Aucune question n'en remplace une autre parce qu'elles
   « se ressemblent ».
2. **Empreinte complète.** La clé contient tout ce qui peut changer la sortie :
   - le code du pipeline (`src/graph.py`, `src/rag.py`, `src/search.py`, `src/query_transform.py`, `src/cues.py`,
     `src/companies.py`) ;
   - les modèles (génération, embeddings, reranker et leurs révisions) ;
   - les réglages (top-k, profondeur de reranking, RRF, Table Retriever, versions du contrôle) ;
   - les index Elasticsearch : nom et nombre de documents, lus au démarrage.
3. **Jamais d'erreur en cache.** Délai dépassé, quota, indisponibilité, sortie incohérente : rien n'est stocké.
   Une demande de précision venue du contexte conversationnel n'atteint pas le RAG ; elle n'est donc pas
   concernée.
4. **Transparence.** La réponse indique qu'elle vient du cache et depuis quand. Le client peut demander un
   recalcul.
5. **Hors des évaluations.** Les scripts d'évaluation appellent les pipelines directement, sans cache. Les
   baselines v4 et v5 ne sont pas modifiées.
6. **Données personnelles.** La clé est stockée sous forme d'empreinte SHA-256, sans le texte de la question. Les
   journaux contiennent `cache_hit`, jamais la question.

## 3. Architecture proposée

```
POST /ask ──> [contexte : question autonome] ──> cache des réponses ──(succès)──> réponse (ms, 0 appel LLM)
                                                      │ (échec)
                                                      v
                                     file d'exécution ──> graph.answer / rag.answer
                                                              └─ retrieve = cache de la recherche ──> search.retrieve
```

### 3.1 Cache des réponses (API)

- **Clé** : SHA-256 de `(mode, question normalisée, empreinte)`.
  - **Normalisation minimale** : Unicode NFC, espaces réduits, bords retirés. La casse et la ponctuation sont
    gardées, car le reranker et la détection des sociétés peuvent y être sensibles.
  - Avec une session, la clé porte sur la **question autonome**. Ainsi « Et pour LVMH ? » profite de la réponse
    à « Quelle est la marge opérationnelle de LVMH en 2025 ? ».
- **Valeur** : la sortie interne du pipeline (statut, réponse, affirmations, extraits, trace, durées d'origine) et
  les extraits rendus. La réponse HTTP est reconstruite à chaque requête, selon `include_excerpts`,
  `include_trace` et un nouveau `request_id`.
- **Statuts stockés** : `answer`, `partial`, `abstain`, `clarify` (demande de précision du RAG). Ce sont des
  sorties du pipeline, pas des incidents.
- **Consultation avant la file.** Un succès est servi même si la file est pleine, sans attendre le calcul en
  cours et sans quota.
- **Un seul calcul par clé (single-flight).** Si une question identique est déjà en calcul, la seconde attend son
  résultat au lieu de relancer le pipeline.
- **Durée de vie** : 7 jours par défaut, configurable. Le corpus (DEU 2025) ne change pas ; l'invalidation passe
  par l'empreinte.
- **Taille** : 1 000 entrées par défaut, éviction des moins récemment utilisées. Une entrée avec ses extraits pèse
  environ 20 à 40 Ko, soit 20 à 40 Mo au plus.

### 3.2 Cache de la recherche (pipelines, par injection)

- **Branchement.** Le backend de l'API passe à `graph.answer` un `Deps(retrieve=cached_retrieve)`, et à
  `rag.answer` un `retrieve_fn=cached_retrieve`. Le code des pipelines ne change pas.
- **Clé** : requête exacte, tous les arguments (`size`, `companies`, `use_rerank`, …) et l'empreinte de la
  recherche.
- **Valeur** : `{"hits", "companies"}`, rendue en **copie profonde** pour qu'un pipeline ne puisse pas modifier
  l'entrée. Les `timings_ms` sont mis à 0, et l'indicateur `cache` est ajouté à la trace de l'API, pas à la
  sortie du pipeline.
- **Cas utiles** :
  - nouvel essai après une erreur LLM (quota, 503, délai dépassé) : la recherche n'est pas refaite ;
  - même question en v4 puis en v5 : le premier passage v5 reprend la recherche de v4 ;
  - bouton « Réessayer » de l'interface.
  
  Les requêtes reformulées par v5 aux passages suivants sont mises en cache comme les autres, mais elles se
  répètent rarement.
- **Taille** : 256 entrées, en mémoire seulement : la recherche ne consomme pas de quota.

### 3.3 Stockage

- **Mémoire** (proposé pour commencer) : dictionnaire ordonné avec TTL et LRU, protégé par un verrou. C'est
  cohérent avec D3 (sessions en mémoire) et cela ne demande aucune dépendance.
- **SQLite** (option, `sqlite3` de la bibliothèque standard) : fichier `.cache/app/answers.sqlite`, hors git, qui
  survit aux redémarrages. Il garde l'économie de quota entre deux lancements.
- Les deux magasins ont la même interface (`get`, `set`, `stats`) : passer de l'un à l'autre est un réglage, pas un
  changement de code.

### 3.4 Contrat d'API et interface

- **Requête** : champ facultatif `use_cache` (vrai par défaut). Faux : recalcul, puis remplacement de l'entrée.
- **Réponse** : champ `cache` = `{"hit": bool, "age_s": int | null}`. Sur un succès, `usage.llm_calls = 0` et
  `timings_ms` donnent la durée réelle (quelques ms), pas celle d'origine.
- **`/health`** : entrées, succès, échecs, taux de succès, évictions, magasin et empreinte courte.
- **Journal** : `cache_hit` et l'âge de l'entrée, jamais la question.
- **Interface** : une mention discrète « Réponse déjà calculée (il y a 3 min) » et un bouton « Recalculer ».

### 3.5 Configuration

| Variable | Défaut | Rôle |
|---|---|---|
| `CACHE_ENABLED` | `true` | Désactive tout le caching applicatif. |
| `CACHE_STORE` | `memory` | `memory` ou `sqlite`. |
| `CACHE_TTL_S` | 604 800 (7 jours) | Durée de vie des réponses. |
| `CACHE_MAX_ENTRIES` | 1 000 | Réponses gardées. |
| `RETRIEVAL_CACHE_MAX` | 256 | Recherches gardées. |

## 4. Ce qui est écarté

| Option | Raison |
|---|---|
| **Cache sémantique** (questions proches par embedding) | « Marge opérationnelle de Safran en 2025 » et « … en 2024 » ou « … de LVMH » sont très proches pour un modèle d'embedding. Un faux succès donne un chiffre faux avec une citation valide : c'est l'erreur la plus grave de ce projet. Une variante sous garde-fous (mêmes sociétés, années, nombres et indicateur) pourra être étudiée plus tard, en exigeant un taux de faux succès mesuré à 0 ; les 534 paraphrases de `eval/questions_paraphrases.jsonl` le permettraient. |
| **Cache des appels LLM par prompt** (dans `src/llm.py`) | Recoupe le cache des réponses, et toucherait le module partagé avec les évaluations. Dans v5, les prompts des passages suivants dépendent des extraits ; ils se répètent rarement. |
| **Cache de la reformulation conversationnelle** | Dépend de l'historique, donc presque jamais deux fois identique. Les tours résolus par règles ne coûtent déjà rien. |
| **Cache de l'encodage de la question** | 41 ms : gain négligeable. |
| **Cache de contexte du fournisseur** (Gemini) | Ni contrôlé ni garanti par l'application ; à mesurer à part si besoin. |

## 5. Tests hors ligne (clients factices)

1. Un succès rend un contenu identique à la sortie d'origine ; `usage.llm_calls = 0` ; `cache.hit` vrai.
2. **Sensibilité de la clé** : un autre mode, une autre société, une autre année ou une autre empreinte → échec.
   Espaces et NFC → succès.
3. Erreurs jamais stockées : délai, quota, `inconsistent_output`, exception du backend.
4. TTL et LRU, avec une horloge factice.
5. **Single-flight** : deux requêtes identiques simultanées → un seul appel au faux RAG.
6. Succès servi alors que la file est pleine (sinon 503).
7. `use_cache=false` : recalcul et remplacement.
8. **Sessions** : une suite résolue en une question déjà calculée est un succès, et le tour est bien enregistré.
9. Cache de la recherche : copie profonde (modifier le résultat ne change pas l'entrée), clés par argument,
   branchement dans `Deps` et `retrieve_fn` vérifié avec un faux `retrieve`.
10. **Confidentialité** : aucune question dans les journaux ni dans le fichier SQLite (recherche du texte en clair).
11. **Baselines** : `git diff baseline-dev-v5` vide sur les modules du pipeline ; les scripts `eval/` n'importent pas
    le cache.

**Mesures.** Latence d'un succès et d'un échec avec le faux RAG, et gain de la recherche en cache sur les 40
questions dev (sans LLM). Le taux de succès réel dépend du trafic, que nous n'avons pas : il ne sera pas estimé.

## 6. Plan d'implémentation

1. `src/cache.py` (environ 150 lignes) : magasins mémoire et SQLite, clé, empreinte, single-flight,
   `cached_retrieve`.
2. `src/api.py` : consultation avant la file, `use_cache`, champ `cache`, `/health`, journal ; branchement du cache
   de recherche dans `Backend.answer`.
3. `ui/app.py` : mention et bouton « Recalculer ».
4. Tests (section 5), documentation, README.
5. Commit, push, CI.

## 7. Risques et limites

- **Empreinte incomplète.** Un changement non couvert (par exemple une réindexation avec le même nombre de
  documents) servirait des réponses périmées. Parade : `CACHE_ENABLED=false` ou redémarrage avec le magasin
  mémoire. On pourrait ajouter au nombre de documents une somme de contrôle des identifiants.
- **Une réponse fausse est répétée.** Le cache fige la première sortie. Parades : bouton « Recalculer », TTL,
  invalidation par empreinte.
- **Rétention.** Avec SQLite, les réponses et les extraits restent sur disque, mais jamais les questions. Le magasin
  mémoire n'a pas ce problème.
- **Gains non mesurés en conditions réelles** : sans trafic, aucun taux de succès n'est annoncé.

## 8. Décisions (retenues telles que proposées)

| # | Décision | Proposition |
|---|---|---|
| C1 | Caches retenus | Réponses (API) et recherche (injection). Pas de cache sémantique, ni par prompt LLM, ni de la reformulation. |
| C2 | Clé des réponses | Question autonome avec normalisation minimale (NFC, espaces), mode, empreinte complète du pipeline. Casse gardée. |
| C3 | Magasin | Mémoire pour commencer ; SQLite prévu derrière la même interface, activable par `CACHE_STORE`. |
| C4 | Statuts stockés | `answer`, `partial`, `abstain`, `clarify` du RAG. Jamais d'erreur. |
| C5 | Durée de vie | 7 jours, configurable, plus l'invalidation par empreinte. |
| C6 | File d'attente | Succès servis avant la file ; un seul calcul par clé. |
| C7 | Contrôle client | `use_cache` (vrai par défaut) et bouton « Recalculer » dans l'interface. |

## 9. Implémentation

| Fichier | Rôle |
|---|---|
| `src/cache.py` | `MemoryStore` (TTL + LRU), `SqliteStore` (même interface, JSON, clés SHA-256), `answer_key`, `pipeline_fingerprint`, `CachedRetrieve`. |
| `src/api.py` | Consultation avant la file (sans session), puis dans le calcul (après la résolution du contexte) ; stockage des seules sorties valides ; `use_cache` ; champ `cache` ; section `cache` de `/health` ; `cache_hit` et `cache_age_s` dans le journal. `Backend.answer` injecte `CachedRetrieve` (v5 : `Deps(retrieve=...)`, v4 : `retrieve_fn`). `Backend.fingerprint()` : fichiers du pipeline, modèles et révisions, prompt, réglages, index et nombre de documents. |
| `ui/app.py` | « déjà calculée il y a … » dans la ligne de statut ; bouton « Recalculer » (renvoie la question autonome avec `use_cache=false`). |
| `src/config.py`, `.env.example` | `CACHE_ENABLED`, `CACHE_STORE`, `CACHE_TTL_S`, `CACHE_MAX_ENTRIES`, `RETRIEVAL_CACHE_MAX`. |

**Précisions par rapport à la proposition.**
- **Un seul calcul par clé.** La file exécute un calcul à la fois. Le cache est donc consulté une seconde fois au
  début de chaque calcul : une question identique en attente reçoit la réponse de la première, sans relancer le
  pipeline. Elle occupe toutefois une place dans la file.
- **Requêtes avec session.** La question autonome n'est connue qu'après la résolution du contexte, faite dans le
  thread de calcul (le client secondaire n'est pas partagé entre threads). Un succès évite alors le pipeline et le
  quota, mais passe par la file.
- **Délai dépassé.** Un calcul qui finit après le délai est quand même stocké. Le bouton « Réessayer » obtient
  alors la réponse immédiatement.
- **Empreinte indisponible** (Elasticsearch injoignable) : le cache est ignoré pour la requête, qui suit le chemin
  normal.
- **Cache de la recherche** : en mémoire seulement. Il est utilisé dès que `CACHE_ENABLED=true`, y compris avec
  `use_cache=false`, car la recherche est déterministe : vérifié sur 10 questions, deux appels directs donnent les
  mêmes extraits dans le même ordre.

**Mesures hors ligne (2026-12-14, 40 questions de développement, sans LLM).**

| Mesure | Résultat |
|---|---|
| Recherche sans cache (échec) | 2 684 ms (médiane), 2 802 ms (p90) |
| Recherche en cache (succès) | 0,05 ms (médiane) |
| Résultats identiques entre échec et succès | 40 / 40 |

Un succès du cache des réponses évite toute la chaîne (environ 4,7 s en médiane pour v5, et 1 à 3 appels LLM).

**Tests** : `tests/test_cache.py` et les sections cache de `tests/test_api.py` et `tests/test_ui.py`. Ils couvrent :
- les magasins, les clés et l'empreinte ;
- l'injection dans les pipelines, sans modifier leur code ;
- les erreurs et sorties incohérentes, jamais stockées ;
- un succès servi alors que la file est pleine, et les doublons calculés une seule fois ;
- les sessions, le journal sans texte, `/health` et l'interface ;
- la cohérence entre `.env.example` et le code.

Les baselines sont inchangées : `git diff baseline-dev-v5` est vide sur `src/graph.py`, `src/rag.py` et
`src/search.py`.
