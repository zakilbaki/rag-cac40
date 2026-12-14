# Exécution : mode Docker et mode natif macOS

Il y a deux modes, avec la même API, la même interface et les mêmes index.

| | Mode natif macOS (recommandé sur Mac) | Mode Docker |
|---|---|---|
| PyTorch (BGE-M3, reranker) | **MPS**, accéléré par le GPU Apple | CPU : Docker sur macOS n'accède pas à MPS |
| Elasticsearch | `scripts/es_local.sh`, port 9200 | conteneur `cac40-es` |
| Usage | développement, évaluations | démonstration, déploiement, machine sans Python |

Le générateur RAG reste Gemini. Le client de contextualisation est `CONTEXT_MODEL`, Groq `gpt-oss-20b` par défaut.
Seul le matériel de calcul change entre les deux modes : la recherche hybride, le reranker, le graphe et les
prompts sont les mêmes. Les scores du reranker peuvent différer d'un ordre de grandeur infime entre MPS et CPU.
Les baselines v4/v5 et les résultats publiés ont été mesurés en mode natif.

## Mode Docker

**Prérequis**
- Docker Desktop, avec 8 Go de mémoire alloués. Mesuré : API 4,2 Go, Elasticsearch 1,6 Go, UI 60 Mo.
- `.env` rempli : `GEMINI_API_KEY`, `GROQ_API_KEY`, éventuellement `CONTEXT_API_KEY`.

```bash
make up                  # construit les images si besoin, démarre ES -> API -> UI
make restore             # restaure les index dans l'ES du conteneur (à faire une seule fois)
```

Interface : http://localhost:8501. API : http://localhost:8000/docs.

| Commande | Effet |
|---|---|
| `make up` | construit si besoin et démarre ; attend que chaque service soit sain |
| `make down` | arrête ; index, modèles et caches conservés |
| `make restart` | recrée l'API et l'UI, par exemple après une modification de `.env` |
| `make rebuild` | reconstruit les images sans le cache Docker, puis redémarre |
| `make logs` / `make ps` | journaux / état des services |
| `make clean` | supprime aussi le volume des index du conteneur ; `make restore` les rétablit |

**Démarrage ordonné**
- L'API attend qu'Elasticsearch soit sain (`yellow`), et l'interface attend que l'API soit saine (`/health` en 200,
  modèles chargés).
- Démarrage complet mesuré en 22 s : modèles chargés en 9 à 11 s sur CPU.

**Volumes**

| Donnée | Emplacement | Persistance |
|---|---|---|
| Index Elasticsearch | volume `es-data` | conservé par `make down` |
| Snapshots des index | `.es/snapshots/` (lien) | partagé avec l'ES natif |
| Modèles Hugging Face | `${HF_CACHE:-~/.cache/huggingface}` (lien) | partagé avec le mode natif, rien n'est retéléchargé |
| Données (chunks, contextes, PDF) | `./data` (lien, lecture seule) | aucune copie dans l'image |
| Cache applicatif, compteurs LLM | `./.cache/app`, `./.cache/llm` (liens) | partagés avec le mode natif : un seul décompte des quotas par clé |

**Clés API**
- Elles restent dans `.env`, lu par Compose (`env_file`) au démarrage de l'API seulement.
- Elles ne sont jamais copiées dans les images, car `.dockerignore` est une liste blanche : `src/`, `ui/`,
  `.streamlit/`, dépendances.
- L'interface ne reçoit aucune clé.
- Les journaux de l'API masquent les clés.

**Ports**
- Ils sont liés à `127.0.0.1` et réglables par `ES_PORT`, `API_PORT` et `UI_PORT`.
- Si l'ES natif tourne déjà sur 9200 : `ES_PORT=9201 make up`.

**Autres réglages**
- `ES_HEAP` : mémoire d'Elasticsearch, 1 Go par défaut.
- Sur une machine sans les modèles, au premier démarrage : `HF_HUB_OFFLINE=0 make up`. Le téléchargement fait
  environ 4,5 Go, dans `HF_CACHE`.

## Index : restauration ou création

Les embeddings ne sont pas recalculés : les index se transportent par snapshot Elasticsearch, même version 8.19.6
des deux côtés.

```bash
make snapshot            # ES natif (localhost:9200) -> .es/snapshots/cac40-AAAAMMJJ-HHMMSS
make restore             # dernier snapshot -> ES du conteneur
scripts/es_snapshot.sh list --docker
```

- Le snapshot contient les 5 index `cac40_*` : `cac40_bgem3`, `cac40_tables`, `cac40_table_fragments`,
  `cac40_raw`, `cac40_ctx`, soit 14 036 chunks et environ 860 Mo.
- Restauration mesurée : 22 s, 5 shards sur 5, mêmes nombres de documents que l'ES natif.
- La restauration est idempotente : les index présents sont fermés puis remplacés.
- Dans l'autre sens, `scripts/es_snapshot.sh create --docker` puis `restore` côté natif.
- **Création complète, sans snapshot.** C'est long, car il faut recalculer les embeddings : suivre les étapes
  d'indexation du README en mode natif (MPS), puis `make snapshot` et `make restore`.

## Mode natif macOS

```bash
make native-es           # Elasticsearch local (scripts/es_local.sh), dépôt de snapshots compris
make native-api          # API avec MPS
make native-ui           # interface sur http://localhost:8501
```

Les deux modes utilisent les ports 8000 et 8501 : arrêter l'un (`make down`, ou Ctrl+C) avant de lancer l'autre.

## Vérification de bout en bout (2026-12-15, mode Docker)

- `/health` : `ok` ; Elasticsearch `ok` ; modèles sur `cpu`, chargés en 11 s ; générateur
  `gemini-3.5-flash-lite` ; contexte `openai/gpt-oss-20b` (groq), clé présente.
- Conversation de 3 tours :
  - « Quel est le total des capitaux propres de LVMH fin 2025 ? » : `autonome`, réponse vérifiée, 3 sources ;
  - « Et pour Safran ? » : `regles`, réponse vérifiée ;
  - « Comment ont-ils évolué par rapport à 2024 ? » : `llm`, reformulée par Groq en 377 ms, réponse partielle
    citée.
- Cache : la même question, posée à nouveau, est servie sans appel Gemini.
- Citations : une page citée est rendue en PNG par l'API depuis les PDF montés, puis affichée dans la fenêtre
  « Document source » de l'interface du conteneur.
- Aucune clé dans les images ni dans les journaux.
