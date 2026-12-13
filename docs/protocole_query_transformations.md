# Protocole : Query Transformations, évaluation du retrieval seul

Statut : **protocole, non implémenté**. Aucun appel API, aucun code de transformation à ce stade.

But : savoir si une transformation de la requête apporte de meilleures preuves au générateur, avant de toucher au générateur. On compare cinq configurations :

| Code | Technique | Idée |
|---|---|---|
| BASE | Retrieval actuel | la question telle quelle |
| QR | Query Rewriting | une requête réécrite pour la recherche |
| MQ | Multi-Query | plusieurs formulations de la même question |
| DEC | Query Decomposition | des sous-questions, une par information demandée |
| HyDE | Hypothetical Document Embeddings | un passage hypothétique, encodé pour la recherche dense |

## 1. Ce qui ne change pas

- Index `cac40_bgem3`, chunks bruts, BM25 (analyseur français) et kNN BGE-M3 (1024 dims, HNSW).
- Même modèle d'embedding (BGE-M3), même reranker (`bge-reranker-v2-m3`, révision figée), même Top-K final : **10 chunks**.
- Filtre par société décidé sur la **question d'origine** seulement (`src/companies.py`). Une société ajoutée par le LLM dans une requête transformée n'ouvre jamais un filtre : elle est journalisée.
- Le reranker note toujours les paires (**question d'origine**, chunk). Les requêtes transformées servent à trouver des candidats, pas à juger la pertinence. Une seule exception, déclarée : la variante DEC-quota (section 3.3).
- Générateur, prompt de génération, juge : inchangés et non appelés. Jeu de test indépendant : non créé, non utilisé. Aucun audit du juge.

Rappel de la configuration BASE (`src/search.retrieve`) : BM25 top 100 et kNN top 100 (filtre société appliqué dans les deux), fusion RRF (k = 60), 20 premiers reclassés par le reranker, 10 gardés. Plusieurs sociétés citées : une recherche par société, puis entrelacement.

## 2. Données et métriques

### 2.1 Questions

- Les **178 questions avec réponse** du jeu de développement (les 22 questions sans réponse n'ont pas de pages de référence ; elles serviront à l'étape génération).
- Référence : pages de preuve des faits requis (`eval/rag_annotations.jsonl`), comptées par couple (société, page), exactement comme `eval/rag_eval.py`.
- Phase 2 seulement : les reformulations existantes (`eval/questions_paraphrases.jsonl`, types `syn`, `syntax`, `concept`), avec la même référence que la question d'origine. C'est là que BM25 perdait 20 points de Hit@10 : les transformations y ont le plus de marge.

### 2.2 Métriques de retrieval (sans LLM)

| Métrique | Définition | Pourquoi |
|---|---|---|
| Page Hit@10 | au moins une page de référence dans le top 10 | continuité avec la baseline |
| **Page Recall@10** | part des pages de référence (faits requis) couvertes | métrique principale, surtout multi-hop |
| Contexte complet@10 | tous les faits requis ont au moins une page de preuve dans le top 10 | ce dont le générateur a besoin |
| Fact Page Recall@10 | part des faits requis dont une page de preuve est dans le top 10 | lecture par fait |
| Value Recall@10 | part des faits chiffrés requis dont la valeur figure dans le texte du top 10 (logique de `oracle_coverage`) | tableaux ; compense en partie les pages de référence incomplètes |
| Pool Recall@20 | Page Recall des 20 candidats envoyés au reranker | sépare « la transformation trouve la preuve » de « le reranker la classe » |
| Pool Recall@max | Page Recall de tous les candidats fusionnés | plafond atteignable sans reranker plus profond |
| MRR@10, Hit@1 | rang de la première page de référence | ordre du contexte transmis |
| Densité de preuve@10 | part des 10 chunks situés sur une page de référence | moins de bruit pour le générateur |
| Mauvaise société@10 | part des chunks d'une autre société, sur les 51 questions sans société citée | effet de bord des requêtes réécrites |
| Pages distinctes@10 | nombre de pages différentes dans le top 10 | effet de la déduplication |

Comparaison appariée avec BASE : écart et IC 95 % par bootstrap sur les questions (10 000 tirages, graine 0), plus la liste des questions gagnées ou perdues (Page Hit, Contexte complet).

### 2.3 Résultats par catégorie

Chaque tableau est donné en global et par :

- catégorie : **multi-hop** (20), **tableau** (20), factuel (20), contexte (20), non classées (98) ;
- jeu : questions Claude / questions utilisateur ;
- société citée ou non dans la question (127 / 51) ;
- statut dans la baseline `full_v3` : échec retrieval (aucune preuve, preuve partielle), échec génération (omission, erreur de valeur), réussite.

Points de départ (baseline `full_v3`, Page Recall@10) : non classées 0,90 ; contexte 0,88 ; factuel 0,74 ; multi-hop 0,58 ; tableau 0,47. 52 questions sur 178 ont un Page Recall inférieur à 1, et 20 n'ont aucune page de référence dans le top 10.

Les 21 échecs « génération : omission ou abstention à tort » de la baseline font l'objet d'un suivi à part : rang de la première preuve, densité de preuve, chunks distracteurs. Ces échecs ne sont pas considérés comme indépendants du retrieval : un contexte mieux ordonné ou moins bruité peut les changer. Le retrieval seul ne permet pas de conclure ; il dit seulement si le contexte a changé.

## 3. Techniques

Règles communes à QR, MQ et DEC (contrôlées par le code, pas seulement par le prompt) :

- pas de nombre absent de la question d'origine (années comprises) : une requête qui en invente un est écartée et journalisée ;
- pas de société absente de la question d'origine (`detect_companies` sur la requête transformée) : requête écartée et journalisée ;
- garder la période et le périmètre demandés ; sortie JSON (schéma pydantic), température 0 ;
- en cas d'échec de l'appel ou de sortie vide : repli sur BASE, journalisé.

Déduplication : par identifiant de chunk, dans la fusion RRF (un chunk trouvé par plusieurs requêtes additionne ses scores). Les chunks voisins qui se recouvrent (60 tokens) gardent des identifiants distincts : on mesure seulement les pages distinctes, sans dédupliquer par page.

### 3.1 Query Rewriting (QR)

- **Mécanisme** : un appel LLM produit une requête de recherche : termes du rapport annuel (« produit net bancaire », « résultat net part du Groupe »), sigles développés, exercice explicite, mots vides retirés.
- **Fusion** :
  - QR-ajout (principale) : BM25 et kNN sur la question et sur la requête réécrite (4 listes), RRF, 20 premiers, reranker (question d'origine) ;
  - QR-remplace (contrôle) : BM25 et kNN sur la requête réécrite seule.
- **Budget** : 100 candidats par liste, 20 paires reclassées, 1 appel LLM, 1 encodage BGE-M3 de plus.

### 3.2 Multi-Query (MQ)

- **Mécanisme** : un appel LLM produit 3 formulations de la même question, avec un vocabulaire différent (synonymes, tournure, terme comptable).
- **Fusion** : BM25 et kNN sur la question et les 3 formulations (8 listes), RRF sur toutes les listes, 20 premiers, reranker (question d'origine).
- **Budget** : 100 candidats par liste, 20 paires reclassées (principale) ; variante MQ-40 avec 40 paires, pour savoir si la profondeur du reranker est le goulot. 1 appel LLM, 3 encodages de plus (en un lot).

### 3.3 Query Decomposition (DEC)

- **Mécanisme** : un appel LLM découpe la question en 1 à 4 sous-questions autonomes (une par information demandée). Une question simple renvoie une seule sous-question : on applique alors BASE.
- **Fusion** :
  - DEC-global (principale) : BM25 et kNN sur la question et chaque sous-question, RRF sur toutes les listes, 20 premiers, reranker (question d'origine) ;
  - DEC-quota : pour chaque sous-question, RRF de ses listes, puis ses ⌈20 / n⌉ premiers candidats reclassés avec la **sous-question**, puis entrelacement (A1, B1, A2, B2…, fonction `interleave` existante) jusqu'à 10. Chaque sous-question a sa place dans le contexte : c'est la variante faite pour le multi-hop. Le reranker y note la sous-question, et non la question d'origine : c'est la seule exception à la section 1.
- **Budget** : 100 candidats par liste ; 20 paires reclassées au total dans les deux variantes ; 1 appel LLM, n encodages de plus. Question avec plusieurs sociétés : les sous-questions héritent des groupes par société de la question d'origine.

### 3.4 HyDE

- **Mécanisme** : un appel LLM écrit un court passage hypothétique (120 mots au plus), dans le style d'un rapport annuel, qui répondrait à la question. Le passage peut contenir des chiffres inventés : il ne sert **qu'à la recherche dense**, jamais à BM25, et il n'est jamais transmis au générateur.
- **Fusion** :
  - HyDE-ajout (principale) : BM25(question) + kNN(question) + kNN(passage), RRF, 20 premiers, reranker (question d'origine) ;
  - HyDE-remplace (contrôle) : BM25(question) + kNN(passage).
- **Budget** : 100 candidats par liste, 20 paires reclassées, 1 appel LLM, 1 encodage de plus.

### 3.5 Budgets résumés

| Config | Appels LLM | Requêtes cherchées | Listes fusionnées | Paires reclassées | Encodages BGE-M3 |
|---|---|---|---|---|---|
| BASE | 0 | 1 | 2 | 20 | 1 |
| QR-ajout | 1 | 2 | 4 | 20 | 2 |
| MQ / MQ-40 | 1 | 4 | 8 | 20 / 40 | 4 |
| DEC-global / DEC-quota | 1 | 1 + n | 2 + 2n / 2n | 20 | 1 + n |
| HyDE-ajout | 1 | 1 + passage | 3 | 20 | 2 |

Le budget de reranking est fixé à 20 paires (sauf MQ-40) : les gains ne pourront pas venir d'un reranking plus large, et la latence du reranker (2,8 s pour 20 paires sur Mac, 97 % de la latence actuelle) reste comparable.

## 4. Coût

Estimations à vérifier par la mesure (Gemini 3.5 Flash-Lite, prompts courts ; latences locales de `results/pipeline_step3.md`) :

| Config | Tokens d'entrée / sortie par appel | Latence LLM ajoutée | Latence locale ajoutée |
|---|---|---|---|
| QR | ~300 / ~40 | ~0,5 à 1 s | +1 encodage (30-50 ms), +2 recherches ES (~20 ms) |
| MQ | ~300 / ~120 | ~0,5 à 1,5 s | +3 encodages, +6 recherches ; MQ-40 : +2,8 s de reranking |
| DEC | ~350 / ~100 | ~0,5 à 1,5 s | +n encodages, +2n recherches |
| HyDE | ~300 / ~250 | ~1 à 2 s | +1 encodage, +1 recherche |

On mesure par question : appels LLM, tokens d'entrée et de sortie, latence LLM, latence d'encodage, latence ES, latence du reranker, latence totale P50 et P95. La transformation se place avant la recherche : sa latence s'ajoute à celle de l'utilisateur. Les recherches d'une même question peuvent se faire en un lot.

## 5. Plan progressif et économe

Principe : **un seul appel LLM par question et par technique**, mis en cache (clé : technique, version du prompt, modèle, question). Toutes les variantes de fusion et de budget se calculent ensuite en local, sans appel. Les scores du reranker sont mis en cache par paire (question, chunk) ; les paires déjà notées dans `.cache/pipeline/` et `.cache/rerank/` sont réutilisées. Les vecteurs BGE-M3 des 178 questions et des 534 reformulations sont déjà en cache.

### Phase 0 : sans appel API

1. Banc d'essai du retrieval seul, qui reproduit BASE et retrouve les valeurs de `full_v3` (Page Hit@10 89 %, Page Recall@10 80 %) : contrôle de cohérence avant tout essai.
2. Analyse de marge, par catégorie : pour les 52 questions à Page Recall < 1, la page manquante est-elle dans les 100 + 100 candidats ? dans les 20 reclassés ? Si elle est déjà dans le pool mais coupée par la RRF ou le reranker, une transformation de requête n'y peut rien : c'est la profondeur qu'il faudrait changer.
3. Plafond par fuite, présenté comme tel et jamais comme une technique : requête construite à partir des faits de référence (texte et valeurs). Si même cette requête ne trouve pas la page, aucune transformation ne la trouvera.

**Résultat de la phase 0** (`results/qt_retrieval/phase0.md`, `python -m eval.qt_retrieval`) : BASE refaite identique à `full_v3` (178 / 178, même ordre). Pool Recall@max 97 % : sur 68 faits requis absents du top 10, 6 seulement sont hors des candidats ; 41 sont coupés par la RRF (rang > 20), 21 écartés par le reranker. Plafond par fuite : Page Recall@10 +2 pts (ajout) en global, malgré Pool Recall@20 +7 pts ; marge surtout en multi-hop (58 → 68 %) et en tableau (Value Recall 48 → 94 % quand la requête de fuite remplace la question). Le goulot est le reranker et la profondeur de fusion ; la règle de passage globale (+3 pts) dépasse le plafond « ajout ».

**Essai BASE-40** (même rapport, section 4) : reclasser 40 candidats au lieu de 20 ne gagne rien en global (Page Recall@10 80 → 79 %, Value Recall 79 → 76 %) et double la latence du reranker (P50 2,2 → 4,4 s sur Mac). Pool Recall des reclassés 84 → 91 %, mais les faits écartés par le reranker passent de 21 à 51 (tableau 13 → 28). Multi-hop +5 pts, contexte −14 pts. La profondeur n'est pas le levier ; la variante MQ-40 perd son intérêt.

**Essai ciblé, 40 questions tableau et multi-hop** (`results/qt_retrieval/targeted40.md`, `python -m eval.qt_targeted`) :

- reranking sur les mêmes 20 candidats : aucune paire originale tronquée (5 % avec contexte, quelques tokens) ; la RRF seule fait au moins aussi bien que le reranker (Page Recall@10 53 → 58 %, Value Recall tableau 48 → 65 %) ; le contexte enrichi aide les valeurs (+6 pts) mais pas les pages (−2 pts) ;
- décomposition (40 appels, 8 replis sur BASE) : DEC-global ≈ BASE (+1 pt), DEC-quota −1 pt de Page Recall@10 et −10 pts de Contexte complet en multi-hop ; aucune ne passe la règle de passage ;
- Query Rewriting et Multi-Query restent dans le protocole : ils agissent sur l'ordre de la RRF.

**Avec et sans reranker** (`results/qt_retrieval/compare.md`, `python -m eval.qt_compare`, 80 appels QR et MQ) :

- RRF seule sur les 178 questions : MRR −5 pts (IC excluant 0), Page Recall −3 pts, factuel −15 pts ; gain seulement en tableau et multi-hop. Le reranker reste dans la pipeline principale ;
- 40 questions tableau et multi-hop : QR-ajout avec reranker est le seul gain régulier (Page Recall@10 +6 pts, IC [+1 ; +12], aucun contexte complet perdu) → candidat pour la phase 2 ; MQ, QR-remplace et DEC-quota écartés ;
- piste exploratoire, définie après coup : DEC-route (DEC-global sans reranker si la question se décompose, BASE sinon), Contexte complet +7 pts ; à tester sur les 178 questions.

### Phase 1 : criblage sur 60 questions

- Échantillon figé (graine 0) : les 20 multi-hop, les 20 tableau, 5 factuel, 5 contexte, 10 non classées (5 à contexte incomplet, 5 complets). Il contient des échecs et des réussites du retrieval, pour mesurer les pertes autant que les gains.
- Appels : 4 techniques × 60 = **240 appels**, plus une seconde génération des transformations pour 20 questions (80 appels) afin de mesurer le bruit du LLM. Leçon de l'essai A/B : à température 0, le modèle ne redonne pas toujours la même sortie.
- Prompts figés avant le premier appel. Variantes de fusion limitées à celles de la section 3, déclarées à l'avance.
- Règle de passage, fixée avant de voir les résultats : une technique passe en phase 2 si, en comparaison appariée avec BASE :
  - Page Recall@10 gagne au moins 3 points en global, ou au moins 8 points en multi-hop ou en tableau ;
  - et Contexte complet ne perd pas plus de 2 points sur les questions déjà complètes en baseline ;
  - et le gain dépasse l'écart observé entre les deux générations de transformations.
  Au plus deux techniques passent. Si aucune ne passe, on s'arrête et on documente.

### Phase 2 : confirmation

- Techniques retenues sur les 178 questions : au plus 2 × 118 nouveaux appels (les 60 de la phase 1 sont en cache).
- Robustesse : la meilleure technique sur les 178 reformulations `concept`, celles où BM25 perd le plus (178 appels).
- Total phases 1 et 2 : environ 750 appels au plus, sur deux jours de quota (15 requêtes par minute, 500 par jour et par clé).

### Phase 3 : plus tard, avec ton feu vert

Génération de bout en bout pour la technique retenue, avec le même générateur, en A/B apparié et avec un tirage de contrôle (comme `eval/context_ab.py`). Hors du périmètre de ce protocole.

## 6. Mise en œuvre prévue (non écrite)

- `src/query_transform.py` : quatre prompts versionnés, schémas pydantic, contrôles (nombres, sociétés), cache JSONL dans `.cache/qt/`.
- `eval/qt_retrieval.py` : phases `transform` (appels LLM), `retrieve` (local), `report`. Réutilise `bm25`, `knn`, `fuse`, `rerank`, `interleave` et `encode_query_bgem3` de `src/search.py`, sans modifier `retrieve`. Résultats dans `results/qt_retrieval/`.
- Tests unitaires sans réseau : fusion et déduplication, quotas de DEC, rejet des requêtes qui inventent un nombre ou une société, repli sur BASE.

## 7. Limites connues

- Pages de référence incomplètes pour les chiffres répétés dans le rapport : une technique qui trouve une autre page valide est pénalisée. Value Recall corrige en partie.
- Jeu de développement unique : les choix de phase 1 sont faits sur des questions qui servent aussi à la phase 2. Le jeu de test indépendant reste la seule mesure non biaisée, plus tard.
- 20 questions par catégorie : en multi-hop et en tableau, seuls des écarts d'environ 10 points ou plus seront visibles.
- Le retrieval seul ne mesure pas la réponse : un meilleur rappel peut aussi ajouter du bruit pour le générateur (à voir en phase 3).
