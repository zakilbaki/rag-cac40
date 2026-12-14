# API FastAPI du RAG adaptatif

Statut :
- architecture **validée** le 2026-12-14, avec les précisions de l'utilisateur ;
- **implémentée** dans `src/api.py` et testée avec des faux (`tests/test_api.py`) : aucun modèle, aucun appel à
  Gemini ou à Elasticsearch ;
- test réel de bout en bout : **fait** le 2026-12-14 (section 6).

L'API expose `baseline-dev-v5` telle quelle. Elle ne modifie ni le retrieval, ni le graphe, ni les prompts, ni les
seuils. Aucun résultat du jeu de test n'a servi à ces choix.

## 1. Existant (analyse)

| Élément | Où | Ce qui compte pour l'API |
|---|---|---|
| Point d'entrée | `src.graph.answer(question, llm)` (v5) ; `src.rag.answer(question, llm=...)` (v4) | Mêmes appels que `eval/rag_eval.py`. Fonctions synchrones qui renvoient un dict : statut, réponse, affirmations, extraits, durées, tokens, trace. |
| Contrat de sortie | `src.rag.RAGOutput`, `Claim`, puis `src.rag.check` | Statuts `answer`, `partial`, `abstain` et `clarify`. Une affirmation cite des labels `S1`, `S2`… ; les labels inconnus sont rejetés par `check`. |
| Modèles lourds | `src.embed.bgem3()`, `src.search._reranker()` (MPS en fp16), `_page_tables()` | `lru_cache` : un seul chargement par processus. |
| LLM | `src.llm.get_llm()` : limiteur par minute et par jour, jusqu'à 5 essais | `QuotaExceeded` si le compteur local du jour est plein. Après le dernier essai : `RuntimeError`, avec l'erreur passagère dans `__context__`. Le limiteur n'est pas protégé pour plusieurs threads. |
| Suivi | `src.llm.usage_today()` lit `.cache/llm/usage.jsonl` | Affiche l'état du quota sans appeler Gemini. |
| Dépendances | `fastapi` et `uvicorn` déjà dans `requirements.txt` ; `httpx` vient avec `google-genai` | Aucune dépendance nouvelle. La CI ajoute `fastapi`. |

## 2. Architecture

```
client ──HTTP──> uvicorn (1 processus)
                   └─ src/api.py : create_app(backend)
                        ├─ lifespan : chargement unique + préchauffage, dans le thread de calcul
                        ├─ middleware : X-Request-ID, une ligne de journal JSON par requête
                        ├─ POST /ask ──> Runner (1 thread de calcul, 4 en attente) ──> graph.answer | rag.answer
                        └─ GET /health ──> serveur, modèles, ES (ping 2 s), clé, compteur local, file
```

- **Fichiers** : `src/api.py` (schémas, conversion, file d'exécution, routes, journal) et `tests/test_api.py`.
- **`create_app(backend=None, timeout_s, max_waiting, preload)`** :
  - `Backend` donne accès au RAG réel ;
  - les tests passent un faux qui a les mêmes méthodes : `load`, `answer`, `excerpts`, `search_ok`, `llm_state` et
    `system`.
- **Lancement** : `python -m src.api --host 127.0.0.1 --port 8000`.
  - Un seul processus est garanti, car uvicorn reçoit une instance et non un chemin d'import.
  - Le journal d'accès d'uvicorn est coupé ; le service écrit sa propre ligne JSON par requête.
- **Variables d'environnement** :
  - `API_TIMEOUT_S` (90) ;
  - `API_MAX_WAITING` (4) ;
  - `API_PRELOAD` (`true`).

## 3. Contrats d'API

### `POST /ask`

| Champ | Type | Règle |
|---|---|---|
| `question` | str | 3 à 1 000 caractères, espaces retirés aux bords |
| `mode` | `"v5"` \| `"v4"` | `v5` par défaut (graphe adaptatif) ; `v4` = premier passage seul |
| `include_excerpts` | bool | `false` ; ajoute `sources[].excerpt`, le texte exact transmis au générateur (champ `chunk` de `cac40_bgem3`) |
| `include_trace` | bool | `false` ; ajoute `trace.steps` (nœuds du graphe) et `trace.adaptive` (passages, budget, provenance) |

Un champ inconnu donne une erreur 422.

Réponse `200` pour les quatre statuts :

```json
{
  "request_id": "4f1c…",
  "status": "answer",
  "answer": "Les ventes de LVMH s'élèvent à 80,8 milliards d'euros au 31 décembre 2025.",
  "reason": "",
  "claims": [{"statement": "…", "kind": "extracted", "calculation": "",
              "sources": [{"label": "S1", "chunk_id": "LVMH-2025-00108"}]}],
  "sources": [{"label": "S1", "chunk_id": "LVMH-2025-00108", "company": "LVMH", "document": "lvmh_2025.pdf",
               "pages": [35, 36], "score": 0.9978, "cited": true, "excerpt": null}],
  "companies": ["LVMH"],
  "warnings": [],
  "usage": {"llm_calls": 1, "input_tokens": 5600, "output_tokens": 240},
  "timings_ms": {"queue_ms": 0.4, "retrieval_ms": 2900.0, "llm_ms": 1600.0, "total_ms": 4520.0},
  "system": {"mode": "v5", "baseline": "baseline-dev-v5", "model": "gemini/gemini-3.5-flash-lite", "prompt": "e6859530d7039bdc"},
  "trace": null
}
```

| `status` | `answer` | `claims` | `reason` |
|---|---|---|---|
| `answer` | texte vérifié | ≥ 1 | vide, ou remarque du modèle |
| `partial` | partie vérifiée | ≥ 1 | ce qui manque |
| `abstain` | vide | vide | pourquoi les extraits ne suffisent pas |
| `clarify` | vide | vide | **question à poser à l'utilisateur** |

**Citations.** Chaque citation donne le label **et** l'identifiant du chunk. Le service vérifie que les deux
correspondent à un même extrait de `sources`. Si ce n'est pas le cas, il renvoie `500 inconsistent_output` et
jamais de réponse. Il refuse de la même façon un statut `answer` ou `partial` sans affirmation, et une affirmation
sans citation.

Autres champs :
- `cited` vaut vrai si une affirmation cite l'extrait ;
- `document` est le PDF de la société ;
- `pages` sont les pages physiques du PDF ;
- `warnings` regroupe les affirmations rejetées par le contrôle du code.

### `GET /documents/{document}/pages/{page}`

Ajoutée pour l'interface, qui ne lit aucun fichier elle-même. La route rend une page physique d'un DEU du corpus
(à partir de 1) en PNG, sans appel au RAG.

- `document` doit être l'un des cinq fichiers du corpus.
- `highlight` (300 caractères au plus) surligne ce texte s'il est trouvé sur la page.
- `zoom` va de 0,5 à 3 (1,5 par défaut).
- En-tête `X-Page-Count` : nombre de pages du document.
- Erreurs : `404 document_not_found` ou `page_not_found`, `422` pour un paramètre invalide.
- Le rendu (PyMuPDF) passe par un verrou et un cache de 64 pages, hors du thread de calcul du RAG.

### `GET /health`

Aucun appel à Gemini. Réponse `200` si `status` vaut `ok`, `503` sinon.

| Champ | Sens |
|---|---|
| `status` | `ok`. `starting` : serveur démarré, modèles en chargement. `error` : échec du chargement. `degraded` : modèles prêts, mais Elasticsearch injoignable ou clé absente. |
| `server` | `started_at`, `uptime_s` : le serveur répond. |
| `models` | `state` : `loading`, `ready`, `failed` ou `lazy` (préchargement désactivé). `load_s`, `device` (mps ou cpu), `error` (type de l'exception). |
| `elasticsearch` | `ok` ou `unreachable` (ping, 2 s, sans nouvel essai). |
| `llm` | `key_configured`, `local_counter` : requêtes du jour selon `usage.jsonl`, limite configurée, et une note qui précise qu'il s'agit d'une **estimation locale**. Le quota réel est géré par Google et peut différer. |
| `queue` | `running`, `waiting`, `max_waiting`. |

### Erreurs

Même corps pour toutes : `{"request_id": "…", "error": {"code", "message", "phase"?, "details"?}}`. L'en-tête
`X-Request-ID` est présent sur toutes les réponses.

| Cas | HTTP | `code` | Remarque |
|---|---|---|---|
| Requête invalide | 422 | `invalid_request` | `details` sans la valeur reçue |
| Compteur local du jour plein (`QuotaExceeded`) | 429 | `quota_exceeded` | `Retry-After` jusqu'à minuit (Pacifique) ; message « estimation » |
| Gemini renvoie 429 après tous les essais | 429 | `upstream_rate_limited` | `Retry-After: 60` |
| Gemini en erreur 5xx après tous les essais | 503 | `llm_unavailable` | `Retry-After: 30` |
| Elasticsearch injoignable | 503 | `search_unavailable` | `Retry-After: 30` |
| Modèles en chargement ou en échec, clé absente | 503 | `not_ready` | `Retry-After: 5` |
| File pleine | 503 | `busy` | `Retry-After: 10` |
| Délai dépassé | 504 | `timeout` | `phase` : `file` ou `calcul` |
| Citation incohérente | 500 | `inconsistent_output` | |
| Autre erreur | 500 | `internal_error` | message générique ; trace dans le journal |

## 4. Choix techniques

- **Chargement unique.** Au démarrage, `load` passe une fois par le thread de calcul : BGE-M3, reranker et tables,
  avec un encodage et un reranking de préchauffage.
  - `/health` passe de `starting` à `ok`.
  - `/ask` renvoie `503 not_ready` tant que le chargement n'est pas fini.
  - L'instance LLM est créée une seule fois, pour que le limiteur garde ses compteurs.
- **Concurrence.** `Runner` est un `ThreadPoolExecutor` à un seul thread, avec un compteur protégé par un verrou.
  - Un seul calcul à la fois, garanti par le thread unique : MPS et limiteur LLM.
  - Au plus 4 calculs en attente ; au-delà, `503 busy`.
  - Le contexte du journal (`request_id`) suit le calcul dans son thread.
- **Délai.** `API_TIMEOUT_S` vaut 90 s et **inclut l'attente dans la file** : il court depuis l'arrivée de la
  requête.
  - Expiré dans la file : la question est retirée et **jamais calculée**, donc aucun quota consommé.
  - Expiré pendant le calcul : `504`, mais le calcul va à son terme et **garde le créneau** jusqu'à sa fin réelle. La
    requête suivante attend.
  - Une ligne « calcul abandonné terminé » est écrite à la fin.
- **Déconnexion du client.** Même règle : la question est retirée si elle attend ; si elle est en cours, le calcul
  continue et garde le créneau.
- **Quota.** Le service réutilise le limiteur de `src/llm.py` sans le modifier. Le compteur affiché est local et
  présenté comme une estimation.
- **Journal.** Format JSON, bibliothèque standard, loggers `src.api` et `llm`.
  - Une ligne par requête : `request_id`, route, code HTTP, durée, mode, statut RAG, attente, appels LLM, tokens,
    nombre de sources et d'affirmations, longueur de la question, code d'erreur.
  - **Jamais le texte de la question.**
  - Les clés API et la question en cours sont masquées dans toute ligne, traces d'erreur comprises.
  - `X-Request-ID` est repris s'il est valide (1 à 64 caractères `[A-Za-z0-9._-]`), sinon c'est un UUID4.
- **Sécurité.** v1 locale : écoute sur `127.0.0.1`, sans authentification ni CORS.
- **OpenAPI.** `/docs` et `/openapi.json`, en français.
  - Exemples de requête : v5, v4 avec extraits, question sans société.
  - Exemples de réponse 200 pour les 4 statuts, tirés de générations du dev.
  - Exemples pour chaque code d'erreur.

## 5. Tests (`tests/test_api.py`, 48 tests, faux RAG)

- **Statuts** : les 4 statuts (schéma, `reason`, `cited`) ; choix v4 ou v5 ; v4 sans extrait ; options
  `include_excerpts` et `include_trace` ; question nettoyée ; 6 requêtes invalides.
- **Citations** : label absent, ou label d'un autre chunk → 500 ; `answer` sans affirmation → 500.
- **Erreurs** :
  - `QuotaExceeded` → 429 ;
  - vrai `src.llm.LLM` avec un fournisseur factice en 503, 500 ou 429 → 503 ou 429 ;
  - Elasticsearch injoignable → 503 ;
  - erreur interne → 500 sans détail ;
  - clé absente → 503 ;
  - route inconnue → 404 au même format.
- **Journal** : `X-Request-ID` repris ou généré ; une ligne JSON par requête, sans la question ; clé et question
  masquées dans une trace d'erreur.
- **`/health`** : `ok` sans appel au RAG ; `degraded` sans Elasticsearch ou sans clé ; `starting` → `ok` au fil du
  chargement ; `error` après un échec de chargement.
- **Concurrence** :
  - 5 requêtes simultanées → un seul calcul à la fois ;
  - 1 en cours et 4 en attente → la 6e reçoit `503 busy` ;
  - délai dépassé pendant le calcul → 504, créneau gardé, la requête suivante commence après la fin réelle ;
  - délai dépassé dans la file → jamais calculée ;
  - déconnexions → le calcul en cours continue, la question en attente est retirée.
- **Pages PDF** : PNG et nombre de pages ; document inconnu, page absente, paramètres invalides ; rendu réel sur un
  petit PDF généré.
- **OpenAPI** : routes, codes, exemples et schémas.

## 6. Test de bout en bout (2026-12-14)

Lancement : `python -m src.api --host 127.0.0.1 --port 8000`, avec Elasticsearch local et la vraie clé.
Questions tirées du **dev** uniquement.

- **Démarrage**
  - `/health` répond `503 starting` pendant le chargement, puis `200 ok`.
  - Modèles prêts en 13,2 s sur `mps:0`.
  - Elasticsearch `ok`, clé présente, compteur local affiché comme estimation.
- **Sans coût**
  - Requête invalide : `422 invalid_request`, avec le `X-Request-ID` fourni.
  - `/docs` et `/openapi.json` répondent.

| Question (dev) | Mode | Statut | Appels LLM | Durée | Citations |
|---|---|---|---|---|---|
| lvmh-04, avec `include_trace` | v5 | `answer` | 1 | 5,6 s | S2, label et chunk cohérents ; trace en 5 nœuds |
| u-bnp-14 | v5 | `partial` | 1 (+1 essai après un 503) | 10,9 s | S1, S3 ; une affirmation calculée |
| lvmh-19 | v5 | `abstain` | 1 | 4,8 s | aucune |
| u-lvmh-02 | v5 | `clarify` | 1 (+3 essais après des 503) | 22,2 s | aucune ; `reason` = question à poser |
| saf-07, avec `include_excerpts` | v4 | `answer` | 1 | 4,4 s | S1 ; 10 extraits sur 10 avec leur texte |

- **Consommation** : 9 requêtes Gemini, soit 5 réussies et 4 erreurs 503 passagères réessayées par `src/llm.py`. Le
  compteur local passe de 318 à 327.
  - `usage.llm_calls` compte les appels logiques du RAG, pas les nouveaux essais.
- **Journal**
  - Une ligne JSON par requête, avec le `request_id`. Les nouveaux essais de `src/llm.py` portent le même
    `request_id`.
  - Aucune question n'apparaît dans le journal.
  - Seules les barres de progression du chargement des poids (bibliothèque `transformers`) ne sont pas en JSON.
- **Non testé en réel**, pour ne pas consommer de quota : saturation de la file et délais dépassés. Ces cas sont
  couverts par les tests avec des faux.

Hors périmètre : authentification, réponses en flux, Docker, serveur MCP, interface.
