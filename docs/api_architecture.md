# API FastAPI du RAG adaptatif : proposition d'architecture

Statut : **proposition, non validée, non implémentée.** Aucun code, aucun modèle chargé, aucun appel Gemini.
L'API expose `baseline-dev-v5` telle quelle. Elle ne modifie ni le retrieval, ni le graphe, ni les prompts, ni
les seuils. Aucun résultat du jeu de test n'a servi à ces choix.

## 1. Existant (analyse)

| Élément | Où | Ce qui compte pour l'API |
|---|---|---|
| Point d'entrée | `src.graph.answer(question, llm)` (v5) ; `src.rag.answer(question, llm=...)` (v4) | Fonctions synchrones. Elles renvoient un dict : statut, réponse, affirmations, extraits, durées, tokens, trace. |
| Contrat de sortie du modèle | `src.rag.RAGOutput`, `Claim` (pydantic) | Statuts `answer`, `partial`, `abstain` et `clarify`. Une affirmation cite des labels `S1`, `S2`… |
| Modèles lourds | `src.embed.bgem3()` et `src.search._reranker()` (`lru_cache`, MPS en fp16 si disponible) ; `_page_tables()` | Chargés à la demande, une fois par processus. |
| Elasticsearch | `src.search._client()` (`lru_cache`, timeout 120 s) | Index `cac40_bgem3` et `cac40_tables`. |
| LLM | `src.llm.get_llm()` : limiteur par minute et par jour, jusqu'à 5 essais avec attente plafonnée à 60 s | `QuotaExceeded` (quota du jour) ; `RuntimeError` (clé absente, erreur 4xx). Le limiteur n'est pas protégé pour plusieurs threads. Le compteur du jour est lu une seule fois, au démarrage du processus. |
| Suivi | `src.llm.usage_today()` lit `.cache/llm/usage.jsonl` | Permet d'afficher l'état du quota sans appeler Gemini. |
| Dépendances | `requirements.txt` liste déjà `fastapi` et `uvicorn`, non installés dans le `.venv` ; `httpx` et `pydantic` sont présents | **Aucune dépendance nouvelle** : seulement installer celles déjà déclarées. |

## 2. Architecture

```
client ──HTTP──> uvicorn (1 processus, 1 worker)
                   └─ src/api.py : FastAPI
                        ├─ lifespan : chargement unique (ES, BGE-M3, reranker, tableaux, LLM) + préchauffage
                        ├─ middleware : request_id, journal JSON, durée
                        ├─ POST /ask ──> file d'attente bornée ──> thread ──> graph.answer | rag.answer
                        │                (1 requête en cours)               (code inchangé)
                        └─ GET /health ──> ES (ping), modèles chargés, clé présente, quota du jour (fichier)
```

- **Un seul fichier de code** : `src/api.py` (schémas, conversion de la sortie, routes, erreurs), et ses tests
  `tests/test_api.py`.
- **Fabrique `create_app(answer_fn=None, preload=True)`** : les tests injectent un faux `answer_fn` et ne chargent
  aucun modèle.
- **Lancement** (local, après les évaluations) :
  `.venv/bin/uvicorn src.api:app --host 127.0.0.1 --port 8000 --workers 1`.

## 3. Contrats d'API

### `POST /ask`

Requête :

```json
{"question": "Quel est le chiffre d'affaires de Safran en 2025 ?", "mode": "v5", "include_trace": false}
```

| Champ | Type | Règle |
|---|---|---|
| `question` | str | 3 à 1 000 caractères, espaces retirés aux bords |
| `mode` | `"v5"` \| `"v4"` | défaut `v5` (graphe adaptatif) ; `v4` = `RAG_ADAPTIVE=false`, même code que l'évaluation |
| `include_trace` | bool | défaut `false` ; ajoute la trace des nœuds et la provenance (diagnostic) |

Réponse `200`, pour les quatre statuts. Une demande de précision ou une abstention n'est pas une erreur HTTP.

```json
{
  "request_id": "7f3c…",
  "status": "answer",
  "answer": "Le chiffre d'affaires de Safran atteint 31 329 M€ en 2025 [S1].",
  "reason": "",
  "claims": [{"statement": "…", "kind": "extracted", "calculation": "", "sources": ["S1"]}],
  "sources": [{"label": "S1", "chunk_id": "Safran-2025-00123", "company": "Safran", "document": "safran_2025.pdf",
               "pages": [12], "rerank_score": 0.98, "cited": true}],
  "companies": ["Safran"],
  "warnings": [],
  "usage": {"llm_calls": 1, "input_tokens": 5700, "output_tokens": 160},
  "timings_ms": {"retrieval": 2900, "llm": 1500, "total": 4700},
  "system": {"mode": "v5", "baseline": "baseline-dev-v5", "model": "gemini-3.5-flash-lite", "prompt": "e6859530d7039bdc"},
  "trace": null
}
```

Sens des statuts :

| `status` | `answer` | `claims` | `reason` |
|---|---|---|---|
| `answer` | texte reconstruit à partir des affirmations vérifiées | ≥ 1 | vide |
| `partial` | partie vérifiée | ≥ 1 | ce qui manque |
| `abstain` | vide | vide | pourquoi les extraits ne suffisent pas |
| `clarify` | vide | vide | **question à poser à l'utilisateur** (ex. « De quelle entreprise parlez-vous ? ») |

Citations et sources :
- `sources` = les 10 extraits transmis au générateur, dans l'ordre. `cited` vaut `true` si une affirmation les cite.
- `claims[].sources` ne contient que des labels présents dans `sources` : c'est garanti par le contrôle existant
  de `src.rag.check`, et vérifié une seconde fois à la conversion (sinon erreur 500, jamais de citation orpheline).
- `document` est déduit de la société (`safran_2025.pdf`). `pages` sont les pages physiques du PDF.
- Pas de texte des extraits dans la réponse : le client affiche les pages. À rediscuter si le client en a besoin.

### `GET /health`

`200` si le service est prêt, `503` sinon. Aucun appel Gemini.

```json
{"status": "ok", "baseline": "baseline-dev-v5", "models_loaded": true, "elasticsearch": "ok",
 "llm": {"provider": "gemini", "model": "gemini-3.5-flash-lite", "key_configured": true,
         "requests_today": 120, "daily_limit": 500},
 "queue": {"running": 0, "waiting": 0, "max_waiting": 4}}
```

### Erreurs

Même corps pour toutes : `{"request_id": "…", "error": {"code": "…", "message": "…"}}`. Le `request_id` est aussi
dans l'en-tête `X-Request-ID`.

| Cas | HTTP | `code` | Détail |
|---|---|---|---|
| Question invalide | 422 | `invalid_request` | validation pydantic |
| File pleine | 503 | `busy` | en-tête `Retry-After: 10` |
| Quota du jour atteint (`QuotaExceeded`) | 429 | `quota_exceeded` | `Retry-After` jusqu'à minuit (Pacifique) |
| Gemini indisponible après les essais, ou ES injoignable | 503 | `upstream_unavailable` | |
| Délai dépassé | 504 | `timeout` | voir § 4 |
| Clé absente, autre erreur | 500 | `internal_error` | message générique, détail dans le journal seulement |

## 4. Choix techniques

- **Chargement unique au démarrage** (lifespan) :
  - appel des fonctions `lru_cache` existantes (`bgem3()`, `_reranker()`, `_page_tables()`, `_client()`) ;
  - un encodage et un reranking factices pour le préchauffage MPS ;
  - création du LLM une fois.

  Rien n'est rechargé ensuite. `/health` renvoie `503` tant que le chargement n'est pas fini.
- **Concurrence : une requête à la fois.** Une file d'attente bornée (sémaphore asyncio, 1 requête en cours,
  4 en attente, `503 busy` au-delà) exécute le pipeline dans un thread. Trois raisons :
  1. le reranker et BGE-M3 sur MPS ne sont pas faits pour des appels simultanés depuis plusieurs threads ;
  2. le limiteur Gemini de `src/llm.py` n'est pas protégé pour plusieurs threads, et le modifier toucherait la baseline ;
  3. le goulot est de toute façon le quota Gemini (15 requêtes par minute, et jusqu'à 3 appels par question en v5).

  Un seul processus, car le compteur du quota du jour vit dans le processus : avec plusieurs workers, chacun
  compterait de son côté et dépasserait le quota.
- **Délais** :
  - `ASK_TIMEOUT_S` = 90 s par défaut, via `asyncio.wait_for` autour du thread ;
  - un thread Python ne s'interrompt pas : en cas de dépassement, le client reçoit `504`, mais le calcul finit en
    arrière-plan et garde sa place dans la file. C'est voulu, cela évite de surcharger le MPS et le quota ;
  - les essais Gemini (jusqu'à 5, avec attente plafonnée à 60 s) restent ceux de `src/llm.py`.
- **Quotas** : on réutilise le limiteur existant (attente si la minute est pleine, `QuotaExceeded` si le jour est
  plein). `/health` affiche la consommation du jour, lue dans `usage.jsonl`. Pas de second compteur.
- **Journal structuré** : bibliothèque standard `logging` avec un formateur JSON (environ 15 lignes, sans dépendance).
  - Le `request_id` vient de l'en-tête `X-Request-ID` s'il est fourni, sinon c'est un UUID4. Il est propagé par
    `contextvars`.
  - Une ligne par requête : `request_id`, route, code HTTP, statut RAG, durée, appels LLM, tokens, chemin du graphe,
    empreinte et longueur de la question. Le texte de la question n'apparaît qu'au niveau DEBUG.
  - Jamais la clé API.
- **Sécurité (v1 locale)** : écoute sur `127.0.0.1`, sans authentification ni CORS. À revoir avant toute exposition
  réseau.
- **OpenAPI** : générée par FastAPI (`/docs`, `/openapi.json`).
  - Descriptions en français.
  - Exemples de réponse pour les quatre statuts et pour chaque erreur.
  - Schéma `ErrorResponse` déclaré sur chaque code.

## 5. Tests (sans appel réel, sans modèle)

`tests/test_api.py`, avec `fastapi.testclient` (s'appuie sur `httpx`, déjà présent) et un faux `answer_fn` :

1. `/ask` pour chacun des 4 statuts : schéma respecté, `reason` rempli pour `clarify` et `abstain`, sources citées
   marquées `cited`.
2. Une citation orpheline (label absent des extraits) donne une erreur 500, jamais une réponse.
3. Correspondance des erreurs : `QuotaExceeded` → 429 avec `Retry-After` ; Gemini indisponible → 503 ;
   délai → 504 ; file pleine → 503 `busy` ; question vide → 422.
4. `X-Request-ID` repris s'il est fourni, sinon généré ; présent dans le journal JSON.
5. `/health` : 503 avant le chargement, 200 après, aucun appel au LLM.
6. `mode: "v4"` appelle bien `src.rag.answer`, et `v5` appelle `src.graph.answer`.
7. `/openapi.json` contient `/ask`, `/health` et les exemples.

La CI ajoute `fastapi` (et `httpx`) à la ligne `pip install` existante.

## 6. Plan d'implémentation (après validation)

1. Installer `fastapi` et `uvicorn` (déjà déclarés) ; écrire `src/api.py` et `tests/test_api.py` avec des faux.
   Aucun modèle chargé, aucun appel Gemini.
2. Tests, CI, documentation (`README`, section API).
3. **Après la fin des évaluations, et avec votre accord pour 1 ou 2 appels Gemini** : test de bout en bout local
   (démarrage, `/health`, une question par statut si possible).

Hors périmètre pour l'instant : authentification, réponses en flux, Docker, serveur MCP, interface de discussion.

## 7. Décisions à valider

1. Une requête à la fois, avec 4 en attente (proposé), ou un parallélisme limité au seul appel LLM (plus complexe,
   car il faudrait protéger le limiteur).
2. Exposer `mode: "v4"` (proposé, utile pour comparer), ou v5 seulement.
3. Ne pas renvoyer le texte des extraits (proposé), ou l'inclure en option.
4. Délai de 90 s (proposé), et texte des questions absent des journaux sauf au niveau DEBUG.
