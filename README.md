# rag-cac40

Assistant de questions-réponses sur cinq rapports annuels du CAC 40 (exercice 2025), qui compare quatre méthodes de recherche : BM25, vecteurs, fusion RRF et [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval).

## Avancement

| Étape | État |
|---|---|
| 0 · Extraction et découpage | fait |
| 1 · Elasticsearch (BM25 + vecteurs) | fait |
| 2 · Contextual Retrieval (contextes écrits à la main dans ChatGPT) | fait |
| 3 · Recherche (BM25, vecteurs, RRF, reranking) et tests | fait |
| 4 · Évaluation du retrieval (178 questions) | fait |
| 5 · Pipeline finale : client LLM Gemini/Claude (`src/llm.py`) | fait |
| 5 · Pipeline finale : migration du dense vers BGE-M3 (`cac40_bgem3`) | fait |
| 5 · Pipeline finale : RRF + reranker v2-m3 + filtre société (`src/search.retrieve`, [`results/pipeline_step3.md`](results/pipeline_step3.md)) | fait |
| 5 · Pipeline finale : RAG standard Gemini (`src/rag.py`, [`results/rag_trials.md`](results/rag_trials.md)) | fait |
| 5 · Pipeline finale : évaluation des réponses, citations, abstention ([protocole](docs/protocole_eval_rag.md), [annotations](docs/annotations_rag_relecture.md), [baseline v3](results/rag_eval/full_v3/report.md), [v4](results/baseline_dev_v4.md), [v5 adaptative](results/baseline_dev_v5.md)) | baseline de développement finale v5 : graphe LangGraph (`RAG_ADAPTIVE=true`, v4 avec `false`) ; métriques indicatives (juge v3), relecture humaine à faire |
| 5 · Essai A/B : contexte explicatif transmis au générateur ([rapport](results/rag_eval/ctx_ab/report.md)) | fait sur 40 questions : prometteur mais non concluant ; option expérimentale désactivée par défaut |
| 5 · Query Transformations, retrieval seul : QR, Multi-Query, décomposition, HyDE ([protocole](docs/protocole_query_transformations.md)) | phase 0 faite ([résultats](results/qt_retrieval/phase0.md)) ; essai ciblé reranking + décomposition sur 40 questions ([résultats](results/qt_retrieval/targeted40.md)) ; avec et sans reranker ([résultats](results/qt_retrieval/compare.md)) : QR-ajout à confirmer, reranker gardé |
| 5 · Évaluation finale sur le jeu de test indépendant ([protocole](docs/protocole_eval_finale.md), [rapport](results/rapport_test_final.md)) | faite : v5 contre v4 sur 100 questions ; relecture humaine du juge à faire |
| 5 · API FastAPI (`src/api.py`, [architecture](docs/api_architecture.md)) | faite : tests avec des faux, et test de bout en bout local (4 statuts, v4 et v5) |
| 5 · Interface Streamlit (`ui/app.py`), via l'API uniquement | faite : tests avec une API à RAG factice |
| 5 · Context engineering : conversations multi-tours (`src/conversation.py`, [conception](docs/context_engineering.md), [évaluation hors ligne](results/conversation_dev.md)) | fait : sessions en mémoire, règles, reformulation et compression par client Gemini secondaire (`CONTEXT_API_KEY`), tests avec clients factices ; mesures avec le LLM à faire |
| 6 · Caching applicatif (`src/cache.py`, [conception](docs/caching.md)) | fait : cache exact des réponses (API, avant la file, invalidé par l'empreinte du pipeline) et de la recherche (2,7 s → 0,05 ms), sans cache sémantique ; tests hors ligne |
| 5 · Analyse causale des erreurs avec l'Oracle, 20 échecs de v5 sur le jeu de développement (`eval/oracle_causes.py`, [analyse](results/analyse_causale_oracle.md)) | faite : 74 % des faits manqués se perdent avant le générateur (reranking, retrieval, extraction des tableaux) ; propositions 1 et 2 mesurées sans LLM (`eval/retrieval_proposals.py`) : seul K = 15 est significatif (+5 pts de passages transmis) ; rien n'est implémenté |
| 5 · MCP | à faire |
| 6 · README final | à faire |

## Migration BGE-M3

`python -m src.migrate_bgem3 index` crée `cac40_bgem3` (chunks bruts, BM25 français + vecteur BGE-M3 1024 dims, cosinus, HNSW sans quantification) à partir des embeddings déjà calculés par `eval/robustness.py`, sans réencodage. Le script vérifie l'empreinte textes + paramètres, réencode 8 documents et 8 requêtes (cosinus 1.000) et compare le kNN au cosinus exact (recouvrement top 10 : 0.993 ; Hit@10 0.758 contre 0.764). `cac40_raw` et `cac40_ctx` restent en place. Résultat : `results/migration_bgem3.json`.

## Étape 2 : contextes écrits à la main

Pas de clé API pour cette étape. Les 5 rapports sont découpés en lots d'environ 105 chunks (`python -m src.chatgpt_export`). Chaque lot est collé dans une conversation ChatGPT, avec la table des matières du document (numéros de pages PDF), qui répond `chunk N : <contexte>`. Les réponses sont rangées dans `data/chatgpt/<entreprise>/reponses/` puis importées :

```bash
python -m src.chatgpt_import --company "TotalEnergies"
```

L'import écrit `data/contexts.jsonl` (14 036 contextes, un par chunk, sur les 5 sociétés), vérifie que chaque nombre de 2 chiffres et plus existe dans le chunk, et refuse les lots incomplets.

Indexation : `python -m src.index --input data/contexts.jsonl --index cac40_ctx --recreate`.

Le contexte entre à la fois dans BM25 et dans le vecteur e5 (`contexte + chunk`).

## Étape 3 : recherche

`src/search.py` expose trois fonctions, chacune sur l'index brut (`index="raw"`) ou contextualisé (`index="ctx"`), avec un filtre optionnel par société :

- `bm25(query)` : requête `match` sur le texte, analyseur français ;
- `dense(query)` : kNN sur les vecteurs e5 (préfixe `query: `) ;
- `rrf(query, k=60)` : fusion des 50 premiers de BM25 et de dense, score = somme de 1 / (k + rang), calculée en Python.

Reranking optionnel avec `BAAI/bge-reranker-base` : top 50 vers top 10 (environ 20 s au premier appel, le temps de charger le modèle).

```bash
python -m src.search "Quel est le chiffre d'affaires de Safran en 2025 ?" --company Safran
python -m src.search "..." --mode bm25 --index raw
python -m src.search "..." --rerank
```

Tests unitaires (Elasticsearch, e5 et le reranker sont simulés) : `pytest -q tests`. Le workflow GitHub Actions `.github/workflows/tests.yml` les lance à chaque push.

## Étape 4 : évaluation du retrieval

200 questions, 20 par rapport et par auteur : `eval/questions_claude.jsonl` (écrites par Claude, pages trouvées par l'extrait exact) et `eval/questions_user.jsonl` (écrites avec ChatGPT, pages imprimées converties en pages PDF puis vérifiées par mot-clé). 22 questions n'ont pas de réponse dans les rapports ; elles servent à l'étape 5. Restent 178 questions.

```bash
python -m eval.run
```

Pas de filtre par société. Recall@k = part des questions dont au moins une page de référence (bonne société) est dans le top k. MRR sur le top 20.

| Config | Recall@10 | Recall@20 | MRR | Latence médiane (ms) |
|---|---|---|---|---|
| bm25 · raw | 0.831 | 0.888 | 0.593 | 4 |
| dense · raw | 0.657 | 0.730 | 0.429 | 26 |
| rrf · raw | 0.826 | 0.893 | 0.586 | 43 |
| bm25 · ctx | **0.860** | **0.927** | 0.589 | 4 |
| dense · ctx | 0.624 | 0.753 | 0.438 | 28 |
| rrf · ctx | 0.826 | 0.921 | 0.560 | 39 |

Lecture :

- Le contexte aide surtout BM25 : les échecs au top 20 passent de 11,2 % à 7,3 % (-35 %).
- e5-small seul est loin derrière BM25 sur ces rapports, et le contexte ne l'aide qu'au top 20 (0,730 → 0,753), pas au top 10. Aucun texte ne dépasse 512 tokens : ce n'est pas une troncature.
- RRF n'apporte rien ici : la branche dense, plus faible, dilue BM25.

Détail par jeu de questions dans [`results/results.md`](results/results.md).

Benchmark des embeddings (e5-small, base, large ; recherche exacte, sous-corpus LVMH + Safran) : [`results/bench_embed.md`](results/bench_embed.md). BM25 reste devant tous les modèles E5 ; un modèle plus gros ne suffit pas.

Ablation du contexte (BM25, 5 rapports, avec et sans filtre oracle par société) : [`results/ablation_ctx.md`](results/ablation_ctx.md). Le gain des contextes LLM (+2,8 points de Hit@10) ne vient ni du nom de la société ni du chapitre ; il vient de la description du contenu, surtout pour les tableaux. Le filtre par société vaut plus (+4,5 points, borne haute).

Robustesse aux reformulations (178 questions × 3 reformulations, BM25 / e5-small / e5-base / BGE-M3 / RRF) : [`results/robustness.md`](results/robustness.md). BM25 perd 20 points de Hit@10 après reformulation (44 sur les reformulations conceptuelles), le dense 5 à 11. RRF BM25 + BGE-M3 est la plus robuste ; le contexte LLM ne change rien à la robustesse.

Reranking, échantillon stratifié de 40 questions × 4 formulations (bge-reranker-base vs bge-reranker-v2-m3, BM25 / BGE-M3 / RRF, raw / ctx, top 20 / 50) : [`results/rerank_s40.md`](results/rerank_s40.md). v2-m3 bat base partout ; base dégrade souvent RRF et le dense. Meilleure config : RRF ctx + v2-m3 top 50 (Hit@10 reform. +0.08, originales non significatif), pour environ 11 s par requête sur Mac (MPS). Architecture non encore choisie.

Reranking v2-m3 sur RRF, toutes les questions (178 + 534 reformulations) : [`results/rerank_rrf.md`](results/rerank_rrf.md). Gain net sur le classement (reform. : Hit@1 +0.08 à +0.11, MRR +0.07 à +0.09), Hit@10 des originales inchangé. Après reranking, ctx = raw. rrf_raw + v2-m3 top 20 : 3 s par requête sur Mac.

## Les cinq rapports

Documents d'enregistrement universel 2025, en français, pris sur les sites officiels. Les PDF ne sont pas dans Git : il faut les retélécharger pour reproduire le projet. Détail dans [`data/sources.md`](data/sources.md).

| Société | Secteur | Fichier attendu | Pages | Source officielle |
|---|---|---|---|---|
| Schneider Electric | Équipements électriques | `data/pdfs/schneider_2025.pdf` | 640 | [se.com](https://www.se.com/fr/fr/download/document/2025-DEU/) |
| TotalEnergies | Énergie | `data/pdfs/totalenergies_2025.pdf` | 666 | [totalenergies.com](https://totalenergies.com/system/files/documents/totalenergies_document-enregistrement-universel-2025_2026_fr.pdf) |
| LVMH | Luxe | `data/pdfs/lvmh_2025.pdf` | 492 | [lvmh.com](https://www.lvmh.com/fr/actionnaires) |
| BNP Paribas | Banque | `data/pdfs/bnpparibas_2025.pdf` | 936 | [invest.bnpparibas](https://invest.bnpparibas/document/document-d-enregistrement-universel-et-rapport-financier-annuel-2025-pdf) |
| Safran | Aéronautique | `data/pdfs/safran_2025.pdf` | 540 | [safran-group.com](https://www.safran-group.com/fr/download/media/450818) |

Airbus faisait partie de la sélection d'origine, mais ne publie plus de document d'enregistrement universel depuis l'exercice 2023. Safran l'a remplacé, dans le même secteur.

## Mise en route

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # puis renseigner GEMINI_API_KEY (générateur) et CONTEXT_API_KEY (contexte conversationnel)
```

Placer les cinq PDF dans `data/pdfs/`, puis :

```bash
python -m src.extract    # texte, tableaux -> data/extracted/
python -m src.chunk      # chunks ~400 tokens -> data/chunks.jsonl
```

Lancer Elasticsearch, puis indexer :

```bash
docker compose up -d elasticsearch   # Elasticsearch 8.19.6 sur localhost:9200
python -m src.index --recreate       # BM25 + vecteurs e5 -> index cac40_raw
```

Sans Docker, `scripts/es_local.sh start` télécharge le tarball officiel Elastic dans `.es/` et lance le même nœud unique sur le port 9200 (`stop`, `status` pour le reste).

Installer le contrôle avant commit (secrets, fichiers de plus de 5 Mo) :

```bash
ln -sf ../../scripts/precheck.sh .git/hooks/pre-commit
```

## API

```bash
python -m src.api --host 127.0.0.1 --port 8000   # un seul processus ; documentation sur /docs
curl -s localhost:8000/health
curl -s localhost:8000/ask -H 'Content-Type: application/json' -d '{"question": "Quel est le montant des ventes de LVMH en 2025 ?"}'
```

`POST /ask` renvoie le statut (`answer`, `partial`, `abstain`, `clarify`), la réponse, les affirmations avec leurs citations et les extraits (`mode` : `v5` par défaut ou `v4` ; options `include_excerpts`, `include_trace`). Une question calculée à la fois, 4 en attente, délai de 90 s (`API_TIMEOUT_S`, attente comprise). `GET /documents/{document}/pages/{page}` renvoie une page d'un DEU en PNG (avec `highlight` pour surligner un passage). Contrats et choix : [`docs/api_architecture.md`](docs/api_architecture.md).

**Conversations** : `POST /sessions` ouvre une session (en mémoire, 2 h d'inactivité). Avec `session_id` dans `/ask`, une question de suite (« Et pour LVMH ? ») est réécrite en question autonome avant la recherche : règles déterministes d'abord, client secondaire de contextualisation sinon. La réponse indique la question envoyée et la route dans `context`. Les anciennes réponses ne servent jamais de preuve ; au-delà de 16 000 tokens d'historique (`CONTEXT_HISTORY_TOKENS`), les tours anciens sont résumés (`CONTEXT_HISTORY_STRATEGY`, défaut `rolling_summary`). Conception : [`docs/context_engineering.md`](docs/context_engineering.md).

**Cache** : une question autonome déjà calculée (même mode, même pipeline) est servie sans appel LLM, même si la file est pleine ; `use_cache: false` force le recalcul. Toute modification du code, des modèles, des réglages ou des index invalide le cache. Conception : [`docs/caching.md`](docs/caching.md).

## Exécution : Docker ou natif

Deux modes, mêmes API, interface et index ([`docs/docker.md`](docs/docker.md)) :

```bash
make up && make restore      # Docker : ES, API, interface ; index restaurés depuis .es/snapshots (sans recalcul)
make down                    # arrêt (index, modèles et caches conservés) ; make rebuild pour reconstruire
```

Sur Mac, le mode natif (`make native-es`, `make native-api`, `make native-ui`) reste recommandé : PyTorch y utilise MPS, alors que Docker sur macOS calcule sur CPU. Les clés restent dans `.env`, jamais dans les images.

## Interface

```bash
python -m src.api                 # 1. l'API (chargement des modèles : environ 15 s)
streamlit run ui/app.py           # 2. l'interface sur http://localhost:8501
```

**Modèle de contextualisation** (`CONTEXT_MODEL` dans `.env`, lu au démarrage de l'API) ; le générateur reste Gemini (`GEMINI_MODEL`) :

| `CONTEXT_MODEL` | Fournisseur | Clé dans `.env` |
|---|---|---|
| `openai/gpt-oss-20b` (défaut provisoire), `openai/gpt-oss-120b`, `qwen/qwen3.8-27b` | Groq | `GROQ_API_KEY` |
| `gemini-3.5-flash-lite` (alternative), `gemma-4-26b-a4b-it`, `gemma-4-31b-it` | Google AI Studio | `CONTEXT_API_KEY` |

```bash
CONTEXT_MODEL=gemini-3.5-flash-lite python -m src.api   # changer de modèle pour une session de l'API
```

Limites par modèle (requêtes et tokens par minute et par jour) : `CONTEXT_MODELS` dans `src/config.py`. Sans la clé du modèle choisi, l'API fonctionne avec les règles et le repli déterministe. `/health` (`context.client`) et la colonne Service de l'interface indiquent le modèle, le fournisseur et le compteur local du jour.

L'interface (`ui/app.py`) passe uniquement par l'API, en HTTP ; elle n'importe aucun composant du RAG. L'adresse de l'API se règle avec `RAG_API_URL` (défaut `http://127.0.0.1:8000`).

- **Conversation** : avec « Contexte conversationnel » (par défaut), chaque onglet a sa session côté API et les questions de suite sont interprétées ; la question réellement cherchée s'affiche (« Interprétée comme »). Désactivé, chaque question est envoyée seule.
- **Moteur** : v5 (adaptatif, par défaut) ou v4.
- **Statuts** : un badge par statut. Une réponse partielle indique ce qui manque. Une demande de précision propose de choisir la société, puis d'envoyer la question complétée, modifiable avant l'envoi.
- **Justification** : sources citées sous la réponse ; affirmations, extraits et pages du PDF (passage surligné) dans un volet replié.
- **Détails techniques** (repliés) : durées, tokens, appels LLM, scores des extraits et, en option, trace LangGraph.
- **État et erreurs** : état de l'API dans la barre latérale. Messages dédiés pour l'API injoignable, le service occupé ou en démarrage, le quota, les délais dépassés et les indisponibilités, avec un bouton « Réessayer » quand c'est utile.
- **Exemples** : six questions tirées du jeu de développement, aucune du jeu de test.
- **Direction visuelle** : [`DESIGN.md`](DESIGN.md) (palette, typographie, composants) ; contexte produit : [`PRODUCT.md`](PRODUCT.md).

## Choix de l'étape 0

- **Extraction** : PyMuPDF, page par page. Les tableaux passent par `page.find_tables(strategy="lines_strict")` et sont rendus en Markdown ; les blocs de texte couverts à plus de 50 % par un tableau sont écartés, pour éviter de compter deux fois le même contenu.
- **Numéro de page** : la page physique du PDF, à partir de 1, et non le numéro imprimé sur la page. L'évaluation de l'étape 4 utilise la même référence.
- **Chunks de 400 tokens, 60 de recouvrement**, comptés avec le tokenizer de `intfloat/multilingual-e5-small`. L'[article d'Anthropic](https://www.anthropic.com/research/contextual-retrieval) utilisait des chunks de 800 tokens, mais la fenêtre d'e5-small s'arrête à 512 tokens et tronque au-delà sans prévenir : il faut laisser la place aux 50 à 100 tokens de contexte ajoutés à l'étape 2.
- **Découpage par unités entières** (paragraphes et tableaux), jamais au milieu d'un paragraphe. Le recouvrement recule d'autant d'unités qu'il en faut pour couvrir 60 tokens.
- **OCR** : désactivé par défaut (option `--ocr`), limité aux images qui couvrent au moins 30 % de la page.

### Résultat de l'extraction

```
Schneider Electric    640 pages   401 tableaux   2 717 chunks
TotalEnergies         666 pages   605 tableaux   3 314 chunks
LVMH                  492 pages   464 tableaux   2 099 chunks
BNP Paribas           936 pages   594 tableaux   3 859 chunks
Safran                540 pages   356 tableaux   2 047 chunks
                    3 274 pages 2 420 tableaux  14 036 chunks
```

Longueur médiane d'un chunk : 390 tokens, maximum 401, aucun au-delà de 512.

### Ce que l'OCR a donné

Essai sur le rapport Safran (`python -m src.extract --only safran --ocr`, Tesseract 5.5.5, langue `fra`, 3 min pour 540 pages) : **7 pages déclenchent l'OCR, pour 1 439 caractères en tout**, alors que PyMuPDF avait déjà extrait 4 160 caractères sur ces mêmes pages. Il s'agit de couvertures et d'infographies, et le texte reconnu est à la fois redondant et abîmé (« Safran en un clin d'oœil », « Fe Re », chiffres coupés en plein milieu). Sur des rapports annuels nés en PDF numérique, l'OCR n'apporte donc rien et ajoute du bruit : il reste désactivé pour le reste du projet.

## Choix de l'étape 1

- **Un seul document par chunk** pour les deux méthodes : le champ `text` (analyseur `french` intégré d'Elasticsearch, donc racines, mots vides et élision) et le champ `vector` (`dense_vector`, 384 dims, similarité cosinus) vivent côte à côte. BM25 et la recherche vectorielle tapent le même index, et RRF n'a qu'à fusionner deux listes d'identifiants.
- **Préfixes e5 respectés** : `passage: ` à l'indexation, `query: ` à la recherche. C'est dans la carte du modèle, et l'oublier coûte du rappel.
- **Vecteurs normés**, donc le cosinus est un simple produit scalaire.
- **Nœud unique, sécurité et ML coupés.** Index local sur un poste de développement, sans donnée sensible. Même réglage dans `docker-compose.yml` (1 Go de heap par défaut, `ES_HEAP`) et dans `scripts/es_local.sh` (2 Go).
- **Deux champs non indexés**, `chunk` et `context` : l'étape 2 indexe contexte + chunk dans `text`, mais les sources affichées à l'utilisateur doivent rester le chunk d'origine.
- **Mapping unique** pour `cac40_raw` et `cac40_ctx`, pour que la comparaison de l'étape 4 ne porte que sur le contenu indexé.

### Résultat de l'indexation

```
cac40_raw   14 036 documents   136 Mo   2,9 min
```

Sur un MacBook Air M-series, les vecteurs sont calculés sur CPU, par lots de 128, à environ 80 chunks/s. Le compte par société correspond exactement au découpage : BNP Paribas 3 859, TotalEnergies 3 314, Schneider Electric 2 717, LVMH 2 099, Safran 2 047.

Versions testées : Elasticsearch 8.19.6, client `elasticsearch` 8.19.3, `sentence-transformers` 6.3.0, `torch` 2.15.0.

Le développement et les évaluations ont utilisé `scripts/es_local.sh` (mode natif). La pile Docker complète (ES, API, interface) est décrite dans [`docs/docker.md`](docs/docker.md).

## Licence

Code sous licence MIT. Les rapports annuels appartiennent à leurs éditeurs et ne sont pas redistribués ici.
