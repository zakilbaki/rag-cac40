# rag-cac40 : synthèse complète (pipeline, démarche, résultats)

Document autonome destiné à une relecture critique externe. Il décrit le projet du début à l'état actuel (étapes 0 à 4 faites, plus quatre études complémentaires), les choix, les résultats chiffrés, les erreurs corrigées et les limites connues. Dépôt : https://github.com/zakilbaki/rag-cac40 (dernier commit : `5e767ab`).

---

## 1. Objectif

Construire un assistant de questions-réponses (RAG) en français sur 5 rapports annuels du CAC 40 (documents d'enregistrement universel, exercice 2025), et **comparer rigoureusement des méthodes de recherche** : BM25, recherche dense (embeddings), fusion RRF, et Contextual Retrieval (méthode Anthropic : ajouter à chaque chunk un court contexte rédigé par un LLM avant de l'indexer).

Contraintes du projet :
- code simple, dépendances minimales, pas de LangChain ;
- sources officielles uniquement ;
- pas de clé API disponible pendant les étapes 0 à 4 : les contextes ont été écrits **à la main via l'interface ChatGPT** (coût API = 0) ;
- chaque étape est lancée, vérifiée, commitée, puis validée par l'utilisateur avant la suivante ;
- les études expérimentales ne modifient ni les index ni la pipeline principale.

Plan :

| Étape | Contenu | État |
|---|---|---|
| 0 | Extraction PDF et découpage | fait |
| 1 | Index Elasticsearch (BM25 + vecteurs) | fait |
| 2 | Contextual Retrieval (contextes ChatGPT) | fait |
| 3 | Fonctions de recherche (BM25, dense, RRF, reranker) + tests | fait |
| 4 | Évaluation du retrieval (178 questions) + 3 études | fait |
| 5 | Agent LangGraph, API, MCP, Streamlit (génération de réponses) | à faire |
| 6 | README final | à faire |

---

## 2. Corpus

| Société | Secteur | Pages | Tableaux | Chunks |
|---|---|---|---|---|
| Schneider Electric | Équipements électriques | 640 | 401 | 2 717 |
| TotalEnergies | Énergie | 666 | 605 | 3 314 |
| LVMH | Luxe | 492 | 464 | 2 099 |
| BNP Paribas | Banque | 936 | 594 | 3 859 |
| Safran | Aéronautique | 540 | 356 | 2 047 |
| **Total** | | **3 274** | **2 420** | **14 036** |

Airbus était prévu mais ne publie plus de DEU depuis 2023 ; remplacé par Safran (même secteur).

---

## 3. Pipeline

### Étape 0 : extraction et découpage (`src/extract.py`, `src/chunk.py`)

- PyMuPDF page par page. Tableaux via `page.find_tables(strategy="lines_strict")`, rendus en Markdown ; les blocs texte couverts à plus de 50 % par un tableau sont écartés (pas de double comptage).
- Numéro de page = page physique du PDF (à partir de 1), pas le numéro imprimé. Même référence dans l'évaluation.
- Chunks de **400 tokens, recouvrement 60**, comptés avec le tokenizer d'`intfloat/multilingual-e5-small`. Découpage par unités entières (paragraphes, tableaux), jamais au milieu d'un paragraphe. Choix plus petit que les 800 tokens de l'article Anthropic, car la fenêtre e5 est de 512 tokens et il faut laisser la place au contexte (50 à 100 tokens).
- Médiane 390 tokens, max 401. Avec contexte, le plus long texte fait 483 tokens : **aucune troncature** (vérifié).
- OCR testé sur Safran (Tesseract, 7 pages déclenchées, texte redondant et abîmé) : désactivé.

### Étape 1 : indexation Elasticsearch (`src/index.py`)

- Elasticsearch 8.19.6, nœud unique local.
- Un document par chunk, avec le champ `text` (analyseur `french` intégré : racinisation, mots vides, élision) et le champ `vector` (`dense_vector` 384 dims, cosinus, HNSW).
- e5-small, préfixes `passage: ` / `query: `, vecteurs normés.
- Deux index au mapping identique : `cac40_raw` (chunk seul) et `cac40_ctx` (contexte + chunk, pour BM25 **et** pour le vecteur).
- Indexation : 14 036 docs, 136 Mo, 2,9 min (CPU, ~80 chunks/s).

### Étape 2 : Contextual Retrieval (`src/chatgpt_export.py`, `src/chatgpt_import.py`)

- Les chunks sont exportés par lots d'environ 105, collés dans ChatGPT avec la table des matières du rapport (en pages PDF). ChatGPT répond `chunk N : <contexte>`.
- Import avec contrôles : lots complets obligatoires, et chaque nombre de 2 chiffres ou plus cité dans un contexte doit exister dans le chunk (anti-hallucination).
- Résultat : 14 036 contextes dans `data/contexts.jsonl`, coût API 0.
- **Bug trouvé et corrigé plus tard** : dans une première version, l'index `cac40_ctx` avait des vecteurs calculés sur le chunk brut (le contexte n'entrait que dans BM25). Corrigé (`flush` encode désormais le texte final), test unitaire ajouté, index réindexé.

### Étape 3 : recherche (`src/search.py`)

- `bm25(query)` : requête `match` sur `text`.
- `dense(query)` : kNN Elasticsearch sur les vecteurs e5-small.
- `rrf(query, k=60)` : fusion des 50 premiers de chaque liste, score = Σ 1/(k + rang).
- Option : filtre par société, reranking `BAAI/bge-reranker-base` (top 50 → top 10).
- Tests unitaires avec Elasticsearch et modèles simulés ; CI GitHub Actions (25 tests aujourd'hui, tous verts).

### Étape 4 : évaluation (`eval/`)

Voir sections 4 à 8.

---

## 4. Jeu d'évaluation

- **200 questions**, 20 par rapport et par auteur :
  - `eval/questions_claude.jsonl` : 100 questions écrites par Claude, pages trouvées via un **extrait exact** du rapport (champ `evidence`). 20 sont volontairement sans réponse dans les rapports.
  - `eval/questions_user.jsonl` : 100 questions écrites par l'utilisateur (avec ChatGPT). Pages données en numérotation imprimée, converties en pages PDF puis vérifiées par mot-clé. 2 sans page (u-bnp-19, u-bnp-20).
- **178 questions avec pages de référence** (80 Claude + 98 utilisateur) servent au retrieval. Les questions sans réponse serviront à l'étape 5 (refus de répondre).
- Ce jeu est un **jeu de développement** : il a servi à tous les choix ; il faudra un jeu indépendant pour la validation finale.
- Niveaux de difficulté variés (factuel simple, comparaison entre années, calcul, réconciliation comptes sociaux / consolidés, questions de synthèse).

### Métriques (`eval/metrics.py`, testées)

Toutes au niveau **page** : un chunk est pertinent s'il vient de la bonne société et touche une page de référence.

- **Hit@K** : au moins une page pertinente dans les K premiers chunks.
- **Recall@K** : part des pages de référence couvertes (pages dédupliquées ; K compté en chunks).
- **MRR@20** : 1 / rang du premier chunk pertinent (0 au-delà de 20).
- **nDCG@K** dédupliqué par page : gain 1 si le chunk apporte une nouvelle page de référence ; IDCG sur min(nb pages, K).
- **Mauvaise société @K** : part des chunks du top K venant d'une autre société.
- **Extrait@10** : l'extrait exact est dans un chunk du top 10 (seulement pour les questions Claude, dénominateur explicité).
- **IC 95 %** : bootstrap apparié, 10 000 tirages, graine 0. Pour l'étude de robustesse : bootstrap **groupé par question originale**.

> Attention : dans le tableau de l'étape 4 (README et `results/results.md`), la colonne « Recall@k » correspond en fait au **Hit@k** défini ci-dessus. Les études suivantes utilisent les définitions ci-dessus.

---

## 5. Résultats de l'étape 4 (Elasticsearch, 5 rapports, 178 questions, sans filtre)

| Config | Hit@10 | Hit@20 | MRR@20 | Latence médiane (ms) |
|---|---|---|---|---|
| bm25 · raw | 0.831 | 0.888 | 0.593 | 4 |
| dense e5-small · raw | 0.657 | 0.730 | 0.429 | 26 |
| rrf · raw | 0.826 | 0.893 | 0.586 | 43 |
| **bm25 · ctx** | **0.860** | **0.927** | 0.589 | 4 |
| dense e5-small · ctx | 0.624 | 0.753 | 0.438 | 28 |
| rrf · ctx | 0.826 | 0.921 | 0.560 | 39 |

Par auteur (Hit@10) : BM25 ctx 0.938 sur les questions Claude, 0.796 sur les questions utilisateur. Dense raw 0.750 / 0.582.

Lecture initiale : BM25 domine, le contexte aide BM25, le dense e5-small est loin derrière, RRF n'apporte rien (la branche dense dilue BM25). Ce constat a motivé les trois études suivantes.

---

## 6. Étude 1 : benchmark des embeddings E5 (`eval/bench_embed.py`, `results/bench_embed.md`)

**Question** : le dense est-il faible parce qu'e5-small est trop petit ?

Protocole : sous-corpus LVMH + Safran (4 146 chunks, 72 questions), cosinus exact NumPy (pas de HNSW), BM25 recalculé en Python sur le même sous-corpus, e5-small / base / large, raw et ctx.

| Config | Hit@10 | Recall@10 | MRR@20 | nDCG@10 | Latence P50 (ms) |
|---|---|---|---|---|---|
| **bm25 raw** | **0.889** | 0.728 | **0.628** | **0.578** | 0.5 |
| bm25 ctx | 0.889 | **0.742** | 0.576 | 0.554 | 0.5 |
| e5-small raw | 0.736 | 0.545 | 0.458 | 0.411 | 6.9 |
| e5-base raw | 0.764 | 0.611 | 0.553 | 0.504 | 11.0 |
| e5-large raw | 0.681 | 0.549 | 0.483 | 0.442 | 26.8 |
| e5-large ctx | 0.778 | 0.603 | 0.518 | 0.467 | 26.8 |

Conclusions :
- Aucun E5 n'égale BM25 (écart significatif pour toutes les configs denses).
- La taille n'explique pas tout : base > small en classement (MRR +0.095, significatif), mais large ≤ base.
- Les échecs denses portent surtout sur des chiffres financiers précis ; avec le critère « extrait exact dans le top 10 », dense 0.56–0.63 contre 0.91 pour BM25.
- À budget égal (20 chunks), l'union BM25 top 10 + dense top 10 n'apporte rien par rapport à BM25 top 20. *(Une première version annonçait +1,4 à +2,8 points, à tort : comparaison à budget inégal. Corrigé.)*
- Sur ce sous-corpus, le contexte baisse le MRR de BM25 (−0.053, significatif) : il ajoute des termes génériques.

---

## 7. Étude 2 : ablation du Contextual Retrieval (`eval/ablation_ctx.py`, `results/ablation_ctx.md`)

**Question** : le gain du contexte LLM vient-il de l'identification de la société, de la structure du document, ou du contenu ?

Protocole : BM25 Python (reproduit exactement l'ES : Hit@10 0.831), 5 rapports, 178 questions. Quatre textes : `raw`, `company` (nom de la société + chunk), `meta` (société, année, chapitre, section + chunk, tiré du sommaire), `llm` (contexte ChatGPT + chunk). Deux modes : sans filtre, et **filtre oracle** sur la société du ground truth (borne haute, pas atteignable telle quelle).

| Config | Hit@10 | Recall@10 | MRR@20 | Mauvaise société @10 |
|---|---|---|---|---|
| raw · sans filtre | 0.831 | 0.717 | 0.599 | 0.221 |
| company · sans filtre | 0.831 | 0.720 | 0.595 | 0.216 |
| meta · sans filtre | 0.820 | 0.714 | 0.580 | 0.208 |
| **llm · sans filtre** | **0.860** | **0.747** | 0.596 | 0.217 |
| raw · oracle | 0.876 | 0.769 | 0.638 | 0 |
| **llm · oracle** | **0.904** | **0.794** | 0.628 | 0 |

Δ clés : llm − raw = +0.028 Hit@10 [+0.006, +0.056] ; company − raw = 0.000 ; oracle − sans filtre = +0.045 [+0.017, +0.079].

Conclusions :
- Le gain du contexte **ne vient ni du nom de la société ni de la structure** : il vient de la **description du contenu**, surtout pour les tableaux et chunks pauvres en mots (5 questions gagnées, 0 perdue).
- Le contexte ne réduit pas la confusion entre sociétés (~22 % des chunks du top 10 viennent de la mauvaise société).
- Le filtre par société vaut plus que le contexte (+4,5 points, borne haute).
- 5 questions ratées par toutes les configs : 4 semblent avoir un **ground truth incomplet** (la réponse est sur une autre page : u-tte-01 → p56, u-tte-08 → p517, u-tte-17 → p103, u-sch-01 → p18-19). lvmh-01 est un vrai échec. **Annotations non modifiées**, en attente de validation humaine.

---

## 8. Étude 3 : robustesse aux reformulations (`eval/robustness.py`, `results/robustness.md`)

**Question** : le benchmark favorise-t-il BM25 parce que les questions reprennent les mots des documents ?

Protocole :
- 3 reformulations par question (534 au total, `eval/questions_paraphrases.jsonl`) : `syn` (synonymes), `syntax` (ordre des mots), `concept` (idée dite autrement, sans jargon). Écrites sans consulter les passages ; même sens, même réponse, entités et années conservées.
- Même corpus (14 036 chunks, raw et ctx), sans filtre, cosinus exact.
- Méthodes : BM25, e5-small, e5-base, BGE-M3 (dense seul), RRF BM25 + chaque dense.
- IC bootstrap groupé par question originale.

Recouvrement lexical requête / meilleur chunk pertinent (tokens analysés) : orig 0.78, syn 0.63, syntax 0.73, concept 0.46.

Hit@10 :

| Config | Orig | Syn | Syntax | Concept | Moy. reform. | Dégradation (IC 95 %) |
|---|---|---|---|---|---|---|
| bm25 raw | 0.831 | 0.646 | 0.848 | 0.388 | 0.627 | −0.204 [−0.243, −0.165] |
| bm25 ctx | 0.860 | 0.629 | 0.854 | 0.365 | 0.616 | −0.243 [−0.285, −0.202] |
| e5-small raw | 0.663 | 0.573 | 0.635 | 0.455 | 0.554 | −0.109 [−0.154, −0.066] |
| e5-base raw | 0.730 | 0.685 | 0.725 | 0.528 | 0.646 | −0.084 [−0.120, −0.047] |
| bge-m3 raw | 0.764 | 0.725 | 0.764 | **0.635** | 0.708 | −0.056 [−0.094, −0.021] |
| bge-m3 ctx | 0.758 | 0.719 | 0.770 | 0.629 | 0.706 | −0.052 [−0.082, −0.022] |
| rrf bm25+e5-base raw | 0.837 | 0.725 | 0.837 | 0.494 | 0.685 | −0.152 |
| rrf bm25+bge-m3 raw | 0.865 | 0.747 | 0.860 | 0.567 | 0.725 | −0.140 [−0.178, −0.103] |
| **rrf bm25+bge-m3 ctx** | **0.876** | **0.764** | **0.865** | 0.601 | **0.743** | −0.133 [−0.174, −0.094] |

Comparaison à BM25 (même texte indexé), Hit@10 :

| Config | Δ orig | Δ reform. |
|---|---|---|
| bge-m3 raw | −0.067 [−0.135, −0.005] | +0.081 [+0.022, +0.137] |
| rrf bge-m3 raw | +0.034 [−0.011, +0.079] | +0.097 [+0.062, +0.133] |
| rrf bge-m3 ctx | +0.017 [−0.028, +0.067] | +0.127 [+0.086, +0.169] |
| e5-base raw | −0.101 [−0.169, −0.034] | +0.019 [−0.036, +0.073] |

Latence P50 par requête : BM25 0.9 ms, e5-small 6.9, e5-base 11.7, BGE-M3 32.5, RRF ≈ dense + 1 ms.

Contexte (ctx − raw) sur les reformulations : tous les IC contiennent 0, pour toutes les méthodes.

BM25 selon le recouvrement : Hit@10 0.21 si recouvrement < 0,5 (154 requêtes), 0.81 sinon (558).

Cas où le dense résiste : BGE-M3 raw trouve 70 reformulations que BM25 rate (alors que BM25 trouvait l'originale) ; l'inverse 16 fois. Exemples : « collaborateurs » → « personnes qui travaillent » (lvmh-02), « garanties » → « somme engagée à couvrir si les prêts n'étaient pas remboursés » (tte-12), « scope 3 » → « pollution liée aux fournisseurs » (u-saf-10). BM25 garde l'avantage quand un nom propre ou un chiffre reste (« Coursera », montants BNP).

Conclusions :
1. Le soupçon est confirmé : la proximité lexicale questions/documents avantage BM25.
2. Sur les questions originales, BM25 reste meilleur que tout dense seul.
3. Sur les reformulations, BGE-M3 dépasse BM25 ; la **RRF BM25 + BGE-M3** est la plus robuste au global (égale à BM25 sur les originales, nettement meilleure sur les reformulations).
4. Le contexte LLM n'améliore pas la robustesse.

---

## 9. Étude 4 : reranking cross-encoder (`eval/rerank.py`, `results/rerank_s40.md`, `results/rerank_rrf.md`)

Question : un cross-encoder placé après la recherche améliore-t-il le classement, et lequel choisir ?

Protocole commun :
- **Candidats** : BM25, BGE-M3 et RRF (top 100), en raw et en ctx, calculés une fois (`.cache/rerank/cands.json`). Le top d (20 ou 50) est reclassé, puis on garde le top 20.
- **Texte lu par le reranker** : le même que l'index (raw, ou contexte + chunk). Coupé à 512 tokens : environ 1 % des paires.
- **Matériel** : sentence-transformers `CrossEncoder`, MPS, float16, lots de 32.
- **Métriques** : celles de `eval/metrics.py`. IC par bootstrap groupé par question originale (10 000 tirages).
- **Latence** : recherche + reranking, une requête à la fois, après un passage de chauffe. Sans chauffe, la première config mesurée paie la compilation MPS : c'est une erreur corrigée.

### 9a. Échantillon : bge-reranker-base vs bge-reranker-v2-m3

- **Échantillon** : 40 questions originales stratifiées (4 par société × auteur, graine 0) et leurs 120 reformulations, soit 160 requêtes.
- **Grille** : 3 recherches × 2 textes × 2 rerankers × 2 profondeurs (20, 50).

| Config (orig / reform.) | Hit@1 | Hit@10 | MRR@20 | Latence P50 |
|---|---|---|---|---|
| rrf_ctx sans reranking | 0.475 / 0.375 | 0.875 / 0.700 | 0.583 / 0.478 | 34 ms |
| rrf_ctx + base@20 | 0.500 / 0.342 | 0.825 / 0.725 | 0.600 / 0.460 | 0.9 s |
| rrf_ctx + v2-m3@50 | 0.500 / 0.417 | 0.900 / 0.783 | 0.632 / 0.534 | 10.9 s |
| bm25_raw sans reranking | 0.300 / 0.233 | 0.775 / 0.567 | 0.479 / 0.353 | 1 ms |
| bm25_raw + v2-m3@50 | 0.475 / 0.350 | 0.850 / 0.717 | 0.611 / 0.477 | 7.6 s |

Constats :
1. **v2-m3 bat base dans toutes les configs** : MRR de +0.01 à +0.16, jamais négatif.
2. **base nuit souvent** : sur le dense et RRF, il fait baisser Hit@1 et MRR. Il est donc écarté.
3. **v2-m3 aide surtout BM25 seul** : Hit@10 reform. +0.15, et les reformulations conceptuelles passent de 0.30 à 0.53. Il compense la faiblesse lexicale.

### 9b. Jeu complet : v2-m3 sur RRF (178 questions + 534 reformulations)

| Config (orig / reform.) | Hit@1 | Hit@10 | MRR@20 | nDCG@10 | Latence P50 / P95 |
|---|---|---|---|---|---|
| rrf_raw | 0.567 / 0.401 | 0.871 / 0.736 | 0.661 / 0.509 | 0.614 / 0.483 | 34 / 39 ms |
| rrf_raw + v2-m3@20 | 0.607 / 0.485 | 0.893 / 0.779 | 0.703 / 0.583 | 0.670 / 0.560 | 3.0 / 3.2 s |
| rrf_raw + v2-m3@50 | 0.612 / 0.493 | 0.888 / 0.794 | 0.711 / 0.598 | 0.678 / 0.574 | 7.7 / 9.3 s |
| rrf_ctx | 0.511 / 0.390 | 0.882 / 0.736 | 0.630 / 0.505 | 0.607 / 0.480 | 34 / 39 ms |
| rrf_ctx + v2-m3@20 | 0.607 / 0.496 | 0.888 / 0.760 | 0.706 / 0.590 | 0.665 / 0.553 | 4.2 / 4.9 s |
| rrf_ctx + v2-m3@50 | 0.612 / 0.489 | 0.888 / 0.792 | 0.714 / 0.593 | 0.675 / 0.567 | 10.9 / 13.3 s |

Constats :
1. **Classement amélioré (IC excluant 0)** :
   - reformulations : Hit@1 de +0.08 à +0.11, MRR de +0.07 à +0.09, nDCG@10 de +0.07 à +0.09 ;
   - originales : nDCG@10 +0.06.
2. **Hit@10 des originales inchangé** (de +0.006 à +0.022, non significatif). Sur les reformulations, Hit@10 gagne de +0.04 à +0.06, et les reformulations conceptuelles passent de 0.57 à 0.67.
3. **Gains et pertes** : sur les reformulations, Hit@1 gagne environ 80 requêtes et en perd environ 30.
4. **Top 50 vs top 20** : petit gain, seulement sur les reformulations, pour 2,5 fois plus de temps.
5. **ctx = raw après reranking** : tous les écarts sont au plus de 0.02, avec des IC qui contiennent 0. Sans reranker, raw a même un meilleur Hit@1 sur les originales (0.567 contre 0.511).
6. **Échantillon vs jeu complet** : même sens des effets. Gains un peu plus faibles, mais IC plus serrés.

---

## 10. Synthèse transversale

| Constat | Preuve | Solidité |
|---|---|---|
| BM25 est la meilleure méthode seule sur les questions originales | Étapes 4, études 1 et 3 | Forte, mais jeu biaisé lexicalement |
| Le jeu de questions est lexicalement proche des documents | Recouvrement 0.78 ; chute de BM25 après reformulation | Forte |
| Un dense multilingue fort (BGE-M3) est plus robuste à la reformulation | Étude 3 | Moyenne (reformulations non validées par un humain) |
| RRF BM25 + BGE-M3 = meilleur compromis | Étude 3 | Moyenne ; RRF avec e5-small n'aidait pas (étape 4) |
| Le contexte LLM aide un peu BM25 (+3 pts Hit@10) via la description du contenu | Étude 2 | Faible à moyenne (5 questions) |
| Le contexte LLM n'aide pas le dense ni la robustesse | Études 1 et 3 | Moyenne |
| Le filtre par société a le plus gros potentiel (+4,5 pts) | Étude 2 (oracle) | Borne haute, détection réelle non mesurée |
| Le ground truth est incomplet pour les chiffres phares | Étude 2, 4 cas | Forte sur ces cas ; ampleur globale inconnue |
| bge-reranker-v2-m3 améliore le classement de RRF (Hit@1, MRR, nDCG), surtout sur les reformulations | Étude 4, jeu complet | Moyenne à forte (IC excluant 0) ; Hit@10 des originales inchangé |
| bge-reranker-base n'est pas utile | Étude 4, échantillon de 40 | Moyenne |
| Après reranking v2-m3, le contexte LLM n'apporte plus rien | Étude 4 | Moyenne |
| Le reranking coûte cher en local : 3 s (top 20) à 8 s (top 50) par requête | Étude 4, MPS | Spécifique à la machine |

Pistes déjà identifiées (non encore faites) :
- détection automatique de la société dans la question, puis filtre ;
- passer la branche dense de la pipeline d'e5-small à BGE-M3 et utiliser la RRF ;
- compléter les pages de référence (version séparée, validation humaine) ;
- jeu de test indépendant, questions non ancrées par extrait exact ;
- BGE-M3 en mode sparse + dense (FlagEmbedding) ;
- choix final : RRF raw + v2-m3 top 20 ou top 50, ou RRF sans reranker (latence) ;
- reranker plus léger ou GPU serveur pour réduire la latence ;
- étape 5 : génération des réponses, refus sur les 22 questions sans réponse.

---

## 11. Erreurs rencontrées et corrigées

1. Vecteurs de `cac40_ctx` identiques à `raw` (le contexte n'entrait pas dans l'embedding) → corrigé, test ajouté, réindexé.
2. Affirmation erronée d'une troncature à 512 tokens → vérifiée fausse (max 483), retirée.
3. Gain de l'union BM25 + dense annoncé à budget inégal → recalculé à budget égal (gain nul), correction documentée.
4. Mesure mémoire faussée par la réutilisation du cache → mémoire d'encodage stockée dans les métadonnées du cache.
5. Extraits de texte des rapports présents dans un `summary.json` → supprimés.
6. Coupure réseau pendant le téléchargement de BGE-M3 → relancé, caches d'embeddings vérifiés (712 requêtes = 178 × 4 par modèle).
7. Latence du reranking faussée : la première config mesurée payait la compilation MPS (raw plus lent que ctx avec base) → passage de chauffe complet avant la mesure, puis nouvelle mesure.
8. Notes de tableau fausses en mode échantillon (« 178 requêtes », « 50 questions ») → calculées à partir des données.

---

## 12. Limites globales et biais possibles

- **Jeu de développement unique** (178 questions) utilisé pour tous les choix : risque de sur-ajustement des conclusions.
- **Biais d'ancrage lexical** des questions Claude (pages trouvées par extrait exact) ; questions utilisateur générées avec ChatGPT.
- **Reformulations écrites par Claude**, non validées par un humain ; Claude avait vu les passages des 80 questions Claude plus tôt (fuite de vocabulaire possible). Tendances identiques sur les 98 questions utilisateur.
- **Ground truth incomplet** : chiffres phares présents sur beaucoup de pages, une ou deux seulement annotées → toutes les méthodes sous-estimées, et inégalement.
- **Pages parfois larges** (groupes de questions LVMH, plages Safran).
- **Oracle** = borne haute.
- **Une seule machine** (MacBook, MPS) pour les latences ; latence ES de l'étape 4 non comparable aux latences Python des études.
- **Écart ES / études** : l'étape 4 dense utilise HNSW (approché), les études le cosinus exact (écarts de l'ordre de 0,005).
- **Reranking** : BM25 seul et dense seul reclassés uniquement sur l'échantillon de 40 ; latence mesurée sur 40 requêtes, sur Mac.
- **Génération non évaluée** : tout ce document porte sur le retrieval seul.

---

## 13. Reproduire

```bash
python -m src.extract && python -m src.chunk
scripts/es_local.sh start
python -m src.index --recreate
python -m src.index --input data/contexts.jsonl --index cac40_ctx --recreate
python -m eval.run                       # étape 4
python -m eval.bench_embed all           # étude 1
python -m eval.ablation_ctx              # étude 2
python -m eval.robustness encode-all && python -m eval.robustness run   # étude 3
python -m eval.rerank cands                                              # étude 4 : candidats
python -m eval.rerank score --model base --sample && python -m eval.rerank score --model v2m3 --sample
python -m eval.rerank latency --model base --sample && python -m eval.rerank latency --model v2m3 --sample
python -m eval.rerank run --sample                                       # 9a
python -m eval.rerank score --model v2m3 --rrf && python -m eval.rerank run --rrf   # 9b
pytest -q tests
```

Fichiers de résultats : `results/results.md`, `results/bench_embed.md`, `results/ablation_ctx.md`, `results/robustness.md`, `results/rerank_s40.md`, `results/rerank_rrf.md`, et pour chaque étude les dossiers `runs/` (détail par question), `summary.json`, `tables.md`.

---

## 14. Questions ouvertes pour la relecture

1. Les conclusions sont-elles robustes au biais lexical du jeu et à l'incomplétude du ground truth ?
2. Le choix « RRF BM25 + BGE-M3 » est-il justifié, ou faut-il d'abord un jeu de test indépendant ?
3. Comment mesurer proprement la détection de société sans retomber sur l'oracle ?
4. Les reformulations conceptuelles sont-elles représentatives de vraies questions d'utilisateurs ?
5. Faut-il garder le Contextual Retrieval (gain faible, coût de production élevé hors interface manuelle) ?
6. Quelles métriques et quel protocole pour l'étape 5 (fidélité, citations, refus) ?
7. Le gain de classement du reranker (Hit@1 +0.1 sur les reformulations) justifie-t-il 3 à 8 s par requête ? Le Hit@10 des originales ne bouge pas.
8. Top 20 ou top 50 : le plafond RRF passe de 0.82 à 0.91 sur les reformulations, mais le gain mesuré reste petit.
