# RAG adaptatif avec LangGraph : architecture proposée

Statut : implémenté (`src/graph.py`), évalué (`results/rapport_adaptatif.md`) et retenu : version v2 active par défaut (`RAG_ADAPTIVE=true`) depuis `baseline-dev-v5` (`results/baseline_dev_v5.md`). Revenir à v4 : `RAG_ADAPTIVE=false`.
LangGraph ne sert qu'à l'orchestration. Retrieval, reranking, génération, contrôles et évaluation restent ceux du
projet. Pas de LangChain (ni chaînes, ni retrievers, ni wrappers LLM) : chaque nœud appelle nos fonctions.

## 1. Ce que disent les expériences déjà faites

| Constat (source) | Conséquence pour le graphe |
|---|---|
| v4 répond bien du premier coup : 125 / 178 réponses « answer », Faithfulness 99 % (`q2_v2`) | premier passage = pipeline v4 inchangée ; l'adaptatif ne sert que là où elle échoue |
| Avec v4, les faits requis manquants sont surtout dans le contexte (39 faits) plutôt qu'absents (8), sur 40 questions (`rapport_generation.md`) | ne pas relancer de recherche quand les preuves sont déjà là ; une seconde recherche ne vise que les éléments que le générateur déclare manquants |
| QR-ajout : seul gain régulier avec reranker, Page Recall@10 +6 pts [+1 ; +12], Pool Recall@20 66 → 72 %, 0,5 s, environ 260 tokens (`qt_retrieval/compare.md`) | requête de seconde recherche par défaut |
| DEC : sous-questions fidèles (0 écartée), 8 / 40 restent simples. DEC-global ≈ BASE avec reranker ; DEC-quota perd des faits ; DEC-route prometteur mais choisi après coup et sans reranker (`targeted40.md`, `compare.md`) | décomposition seulement si le générateur signale plusieurs éléments manquants, et reranking toujours avec la question d'origine (comme DEC-global) |
| MQ : Contexte complet −8 pts ; QR-remplace : 4 contextes perdus | écartés |
| Tableaux : Q2 retenu, +20 pts de Contexte complet en tableau ; les candidats tableaux d'autres sociétés provoquent 3 clarifications à tort (`baseline_dev_v4.md`) | Q2 dans `retrieve` ; la clarification est décidée par un nœud dédié, plus par une règle aveugle |
| Clarifications : 7 à tort en v3, 8 en v4. La répartition des sociétés dans les extraits ne sépare pas les justifiées des autres | seuls les indices de la question lèvent l'ambiguïté, croisés avec les affirmations vérifiées ; les sociétés du contexte ne font qu'informer la demande de précision (§ 4) |
| Bruit de génération : environ 6 verdicts sur 40 changent d'un tirage à l'autre (`ctx_ab`) | garde « ne jamais dégrader » : la seconde réponse ne remplace la première que si elle prouve plus |
| tte-17 : la consigne « partial plutôt qu'abstain » fait répondre à une question sans réponse | le second passage ne doit pas transformer une abstention en réponse sans nouvelle preuve ; Abstention Recall à surveiller |

## 2. État

```python
class RAGState(TypedDict, total=False):
    question: str
    companies: list[str]          # detect_companies(question)
    route: str                    # "direct" | "ambigu" (aucune societe citee)
    attempt: int                  # passages retrieval + generation faits (max MAX_ATTEMPTS = 2)
    queries: list[str]            # requetes de la seconde recherche (QR ou DEC)
    hits: list[dict]              # 10 extraits transmis au generateur (passage courant)
    pool: list[dict]              # candidats deja vus (pour fusionner sans perdre le premier contexte)
    result: dict                  # sortie de rag.check du passage courant
    best: dict                    # meilleure reponse retenue jusqu'ici
    decision: str                 # derniere decision de assess : "fin" | "rechercher" | "clarifier"
    trace: list[dict]             # une entree par noeud : noeud, decision, motif, ms, tokens
```

Pas de mémoire de conversation à cette étape : une question est traitée seule. Le choix de l'utilisateur après
une clarification arrive comme une nouvelle question.

## 3. Nœuds (un nœud = une fonction du projet, au plus un appel LLM)

| Nœud | LLM | Ce qu'il fait | Composant réutilisé |
|---|---|---|---|
| `analyser` | non | sociétés citées ; route « ambigu » si aucune | `src.companies.detect_companies` |
| `rechercher` | non | 1er passage : `retrieve(question)` v4 (BM25 + kNN, RRF, Q2, reranker, top 10) | `src.search.retrieve` |
| `generer` | oui (1) | prompt v2, sortie structurée, contrôle du code v2. Les affirmations vérifiées sont gardées, même quand le statut final est « clarify » | `src.rag.build_prompt`, `system_prompt`, `check`, `src.llm` |
| `evaluer` | non | suffisance des preuves, d'après le statut, les affirmations rejetées et les éléments manquants nommés par le générateur (règle 11 du prompt v2) | règles, § 4 |
| `reformuler` | oui (1) | plusieurs éléments manquants : DEC (sous-questions gardées par `check_subs`) ; sinon, ou repli DEC : QR-ajout | `src.query_transform.decompose`, `rewrite` |
| `rechercher_plus` | non | `retrieve` pour chaque requête, puis fusion RRF avec le pool du 1er passage et reranking avec la **question d'origine**, top 10 | `src.search.retrieve`, `fuse`, `rerank`, `table_text` |
| `clarifier` | non | réponse cadrée sur une société ou demande de précision (§ 4) | règles |
| `finaliser` | non | garde la meilleure réponse et ajoute la trace, la latence et les tokens | — |

## 4. Transitions conditionnelles

```mermaid
flowchart TD
    S([START]) --> A[analyser] --> R[rechercher] --> G[generer] --> E{evaluer}
    E -- "fin" --> F[finaliser] --> X([END])
    E -- "clarifier" --> C[clarifier] --> F
    E -- "rechercher (attempt < 2)" --> Q[reformuler] --> RP[rechercher_plus] --> G
```

`evaluer` décide dans cet ordre :

1. **fin** si `status == "answer"` et aucune affirmation rejetée. C'est le cas d'environ 63 % des questions en v4.
   **« answer » ne garantit pas la complétude** : le générateur peut omettre un fait présent dans les extraits
   (en v4, d'après le juge, 19 faits requis présents dans le contexte manquent dans 11 des 125 réponses « answer »). Cette première
   version n'ajoute pas de juge LLM de suffisance : ces omissions ne sont pas rattrapées.
2. **clarifier** si la route est « ambigu » et que le générateur (ou la règle du code) demande une clarification.
3. **rechercher** si `status` est « partial » ou « abstain » (ou « answer » avec des affirmations rejetées) et
   `attempt < MAX_ATTEMPTS`, sauf une abstention sur un 1er contexte faible (meilleur score du reranker sous
   `RAG_WEAK_RERANK_SCORE` = 0,2, seuil fixé avant le graphe) : question probablement sans réponse, **fin** sans
   relance (v2). Choix de la requête dans `reformuler` :
   - au moins 2 éléments manquants nommés dans `reason` : DEC ;
   - sinon : QR-ajout sur la question.
4. **fin** sinon (budget épuisé).

`clarifier` : les indices de la question et les sociétés retrouvées dans le contexte sont distincts.
Seule la question peut lever l'ambiguïté ; le contexte ne sert qu'à informer la demande de précision.

- **Société citée dans la question** : jamais de clarification. Les affirmations vérifiées donnent une réponse
  partial ; s'il n'y en a pas, abstention.
- **Aucune société citée**, indices de la question (`src/cues.py`) : un terme de la question est un indice pour une
  société s'il apparaît dans au moins 5 chunks de son document et dans aucun autre document (ex. « Global Banking »,
  « moteurs LEAP »). Vocabulaire tiré de tout le corpus, indépendant du retrieval.
  - un seul indice, **et** toutes les affirmations vérifiées portent sur cette société : réponse cadrée,
    « Réponse pour X (indice dans la question : « … ») », avec la proposition de préciser ;
  - sinon, même si les affirmations ne portent que sur une société : demande de précision, qui cite les
    sociétés où des éléments ont été trouvés.
- Mesure sur les 53 questions sans société citée (`results/rag_eval/q2_v2/graph_replay.md`) :
  - bonne société pour 22 des 25 questions non ambiguës, jamais la mauvaise ;
  - mais un indice unique pour 8 des 28 questions ambiguës, d'où le croisement obligatoire avec les affirmations.
  - Le seuil est mesuré sur les questions de développement, il n'est pas validé ailleurs.

**Choix de la réponse au 2e passage** (`select_best`) : c'est une heuristique, pas une garantie de non-régression.

- Les faits vérifiés du 1er passage sont gardés.
- Un fait du 2e passage est classé « même fait », « contradiction » ou « nouveau ». La comparaison est lexicale :
  mots communs, et nombres hors années.
- La nouvelle réponse est prise entière si elle couvre tous les faits précédents sans contradiction. Sinon,
  fusion : faits précédents + faits nouveaux compatibles. Les doublons et les contradictions sont écartés, et le
  fait déjà vérifié l'emporte.
- Le statut ne monte (abstention ou clarification → réponse, partial → answer) que si une affirmation cite un
  extrait absent du 1er contexte (protection des questions sans réponse ; le cas partial → answer est ajouté en v2
  après tte-17).
- Limites : deux formulations d'un même fait peuvent passer pour deux faits, et une contradiction exprimée sans
  nombre n'est pas vue.

## 5. Bornes, coûts et traçabilité

- Bornes imposées par le code (`spend` lève une erreur au-delà) :
  - 3 appels LLM au plus : génération, reformulation, génération. Un échec de DEC (exception, ou moins de 2
    sous-questions) compte comme un appel et ne déclenche pas QR : la requête de repli est construite sans LLM
    (question + éléments manquants nommés par le générateur) ;
  - recherches : 1 au 1er passage + 3 au plus au 2e. Au 2e passage, RRF seule, sans reranking ;
  - 2 rerankings au plus : celui du 1er passage et un seul pour la fusion ;
  - `recursion_limit` = 12, alors que le chemin le plus long visite 10 nœuds.
- Fusion (`rechercher_plus`) :
  - la question d'origine sert au reranking et à la génération ; les requêtes reformulées ne servent qu'à chercher ;
  - les extraits du 1er passage cités par une affirmation vérifiée restent dans le contexte, les autres restent candidats ;
  - chaque extrait garde sa provenance (« passe 1 », « passe 2 : requête ») ;
  - contraintes : la société est garantie par le même filtre de recherche. Les nombres de la question (années,
    périodes) sont ajoutés à une requête qui les perd. `check_subs` écarte une requête qui ajoute un nombre ou une
    société. L'unité et le périmètre sont gardés par la génération, faite avec la question d'origine et contrôlée
    par le code.
- Coût attendu, estimé avec les statuts v4 sur les 200 questions :
  - 1er passage pour toutes les questions : comme v4, 4,7 s en médiane ;
  - second passage pour environ 43 questions (16 partial, 6 abstentions à tort, 21 abstentions sur des
    questions sans réponse) : environ +0,6 s de reformulation, +2,9 s de recherche et reranking, +1,4 s de
    génération, et environ 6 000 tokens de plus.
- Trace par question, écrite dans `generations.jsonl` par l'évaluation : nœuds visités, décision et motif
  d'`evaluer`, requêtes de la seconde recherche, ms par nœud, tokens par appel LLM (générateur et transformations),
  et choix de la garde.

## 6. Évaluation prévue (après implémentation, avec ton accord pour les appels API)

- `eval.rag_eval` accepte déjà un `answer_fn` : le graphe s'y branche sans changer le juge.
- Run `adaptive_v1` sur les 200 questions de développement, comparé à `q2_v2` avec `eval.compare_paired` :
  Correctness, Completeness, Faithfulness, citations, Abstention Recall et Precision, clarifications,
  latence et tokens. Le 1er passage est identique à v4 : on peut le reprendre du cache, et seules les
  environ 43 questions relancées et les clarifications coûtent des appels (environ 90 appels de génération
  et de reformulation, et les appels du juge).
- Critère de passage : Completeness en hausse, Faithfulness et Abstention Recall sans baisse, clarifications
  injustifiées en baisse, surcoût limité aux questions relancées.

## 7. Mise en œuvre (étapes 1 à 3 faites)

1. `src.rag.generate(question, hits, companies, llm, keep_verified=False)` : la génération seule. `answer` l'appelle ;
   sa sortie est figée par `tests/data/rag_answer_v4.json` (7 scénarios, identique avant et après l'extraction).
   `keep_verified=True` ajoute `verified_claims` pour le graphe ; la sortie par défaut est inchangée.
2. `src/graph.py` : état, 8 nœuds, `StateGraph`, arêtes conditionnelles. `src/cues.py` : indices de la question.
   Activation : `RAG_ADAPTIVE=true`, `python -m src.rag --adaptive "…"` ou `python -m src.graph "…"`.
   La baseline v4 reste le défaut. Sortie : celle de `answer`, plus `adaptive` (budget, passages, requêtes,
   provenance) et `trace`.
3. `tests/test_graph.py` (15 tests, sans réseau) :
   - premier passage identique à v4 ;
   - seconde recherche et fusion, extrait cité gardé ;
   - échec de DEC et exception sans 4e appel ;
   - budget ;
   - protection des abstentions ;
   - doublons et contradictions ;
   - contraintes de nombres ;
   - les 4 cas de clarification ;
   - indices.
   Un essai de bout en bout, avec le vrai retrieval, le reranker et les tableaux mais un LLM factice, passe.
4. Cache (`eval/graph_replay.py`) : la sortie v4 est le 1er passage du graphe.
   - 125 questions finissent au 1er passage : on reprend la sortie v4 ;
   - 43 demandent une seconde recherche : 2 appels chacune ;
   - 32 clarifications ne sont pas rejouables, car leurs affirmations n'ont pas été gardées : elles sont à régénérer,
     sans reconstruction artificielle.

## 8. Hors périmètre volontaire

Pas de routage LLM en amont : la complexité se lit au résultat du 1er passage, ce qui évite un appel pour
les questions simples. Pas de juge LLM de suffisance : le générateur nomme déjà les manques, et le code vérifie
les preuves. Pas de MQ, pas de Parent-Child, pas de nouvelle expérimentation de retrieval.
