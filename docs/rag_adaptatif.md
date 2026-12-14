# RAG adaptatif avec LangGraph : architecture proposée

Statut : conception, rien n'est implémenté. Point de départ : `baseline-dev-v4` (`results/baseline_dev_v4.md`).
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
| Clarifications : 7 à tort en v3, 8 en v4. La répartition des sociétés dans les extraits ne sépare pas les justifiées des autres | décision sur les affirmations vérifiées, pas sur les extraits (§ 4) |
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
2. **clarifier** si la route est « ambigu » et que le générateur (ou la règle du code) demande une clarification.
3. **rechercher** si `status` est « partial » ou « abstain » (ou « answer » avec des affirmations rejetées) et
   `attempt < MAX_ATTEMPTS`. Choix de la requête dans `reformuler` :
   - au moins 2 éléments manquants nommés dans `reason` : DEC ;
   - sinon : QR-ajout sur la question.
4. **fin** sinon (budget épuisé).

`clarifier` (aucune société dans la question) :

- les affirmations vérifiées portent sur **une seule** société et sont tirées d'extraits de cette société :
  réponse cadrée, « Réponse pour X, seule société pour laquelle les documents répondent », avec la proposition
  de préciser. C'est ce qui corrige sch-02, u-saf-13 et u-bnp-06 sans retirer Q2 ;
- des affirmations vérifiées sur **plusieurs** sociétés, ou aucune affirmation vérifiée : demande de précision
  qui liste les sociétés trouvées dans les extraits ;
- si une société est citée dans la question, jamais de clarification (cas bnp-06 en v3).

Cette politique est la seule hypothèse nouvelle du graphe. Elle doit se mesurer sur les 53 questions sans société
citée (clarifications justifiées, injustifiées, réponses sur la mauvaise société).

**Garde « ne jamais dégrader »** (dans `generer` au 2e passage) : la nouvelle réponse remplace `best` seulement
si elle a plus d'affirmations vérifiées, ou un meilleur statut (abstain < partial < answer) sans perdre
d'affirmation. Une abstention ne devient une réponse que si au moins une affirmation cite un extrait nouveau,
absent du premier contexte (protection pour tte-17 et les 22 questions sans réponse).

## 5. Bornes, coûts et traçabilité

- Au plus 2 passages retrieval + génération et 1 appel de reformulation : au maximum 3 appels LLM par question.
  Le graphe est acyclique hors de la boucle unique, qui est bornée par `attempt`, et `recursion_limit` est fixé bas.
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

## 7. Mise en œuvre prévue (petites étapes, chacune testée et commitée)

1. Sortir de `src.rag.answer` une fonction `generate(question, hits, companies, llm)` qui garde les affirmations
   vérifiées d'une clarification. `answer` garde son comportement : la baseline v4 ne change pas.
2. `src/graph.py` (environ 150 lignes) : état, 8 nœuds, `StateGraph` et arêtes conditionnelles. Installer
   `langgraph` (déjà dans `requirements.txt`, absent du venv).
3. Tests sans API : LLM et `retrieve` factices. On vérifie les chemins (fin directe, seconde recherche, budget
   épuisé, clarification cadrée ou demandée, garde), la borne d'itérations et la trace.
4. Évaluation du § 6.

## 8. Hors périmètre volontaire

Pas de routage LLM en amont : la complexité se lit au résultat du 1er passage, ce qui évite un appel pour
les questions simples. Pas de juge LLM de suffisance : le générateur nomme déjà les manques, et le code vérifie
les preuves. Pas de MQ, pas de Parent-Child, pas de nouvelle expérimentation de retrieval.
