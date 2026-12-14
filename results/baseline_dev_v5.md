# Baseline de développement v5 (tag `baseline-dev-v5`) : configuration de développement finale

Figée le 2026-12-14. Elle remplace `baseline-dev-v4` (`results/rag_eval/q2_v2/`, conservée telle quelle).
Le jeu de test indépendant n'a jamais été créé ni utilisé. À partir de ce tag, plus aucun seuil, prompt,
retrieval ni stratégie de transformation n'est modifié avant l'évaluation finale.

## Configuration (valeurs par défaut de `src/config.py`)

| Élément | v4 (`q2_v2`) | v5 (`adaptive_v2`) |
|---|---|---|
| Orchestration | `src.rag.answer` (un passage) | graphe LangGraph `src/graph.py` (`RAG_ADAPTIVE=true`) : 1er passage = v4, puis intervention conditionnelle |
| Retrieval, reranking | BM25 + BGE-M3, RRF, bge-reranker-v2-m3, + 2 candidats tableaux | inchangé au 1er passage ; seconde recherche RRF sans reranking, un reranking de fusion avec la question d'origine |
| Transformation de requête | aucune | au 2e passage seulement : DEC si plusieurs parties, QR sinon, repli sans LLM |
| Générateur, prompt, contrôle numérique | gemini-3.5-flash-lite, prompt v2, nombres v2 | inchangés |
| Bornes | — | 3 appels LLM, 4 recherches, 2 rerankings par question, vérifiées par le code |
| Seuils | `RAG_WEAK_RERANK_SCORE` = 0,2 (avertissement) | même seuil, aussi utilisé pour ne pas relancer une abstention |
| Juge | gemini-3.1-flash-lite, juge v3 | inchangé |

- **Revenir à v4** : `RAG_ADAPTIVE=false` (même code et même clé de cache que `q2_v2`).
- **Reproduire v5** : `python -m eval.rag_eval --run adaptive_v2 --all --phases generate judge metrics`.
  Les 200 générations et les jugements sont en cache.
- Conception et décisions : `docs/rag_adaptatif.md`. Analyse : `results/rapport_adaptatif.md`.

## Résultats (200 questions de développement : 178 avec réponse, 22 sans)

Détail : `results/rag_eval/adaptive_v2/` (`report.md`, `paired_q2_v2_adaptive_v2.md`). Oracle non relancé.

| Métrique | v4 | v5 | écart apparié [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98 % | 98 % | +0 pt [+0 ; +0] |
| Correctness (questions) | 96 % | 97 % | +0 pt [+0 ; +1] |
| Completeness (A) | 75 % | 78 % | +4 pts [−1 ; +8] |
| Faithfulness | 99 % | 99 % | +1 pt [+0 ; +2] |
| Citation Recall / Precision | 100 % / 90 % | 100 % / 88 % | +0 / −2 pts [−6 ; +2] |
| Abstention Recall (U) | 21 / 22 | 21 / 22 | +0 pt |
| Abstention Precision | 77 % | 83 % | +6 pts [−9 ; +23] |
| Abstentions à tort | 6 | 4 | |
| Clarifications justifiées / injustifiées | 24 / 8 | 20 / 2 | |
| Questions qui progressent / reculent | | | 15 / 1 |
| Latence retrieval + LLM, médiane (moyenne) | 4,7 s (5,9 s) | 4,7 s (6,7 s) | moyenne +0,8 s [+0,4 ; +1,3] |
| Tokens générateur, entrée (moyenne) | 5 700 | 7 038 | +1 338 [+995 ; +1 687] |

Chemins : 125 questions finissent au 1er passage, 29 passent par la clarification, 44 sont relancées
(3 appels LLM chacune) et 2 abstentions sur contexte faible ne sont pas relancées.

## Régressions connues (non corrigées)

1. **4 clarifications justifiées perdues.**
   - bnp-14 : l'indice de la question désigne BNP Paribas alors que la question est annotée ambiguë ; la réponse
     cadrée est correcte, mais une clarification était attendue.
   - u-sch-09, u-sch-15, u-saf-07 : les clarifications v4 sont régénérées (leurs affirmations n'étaient pas
     gardées) et le modèle ne redemande pas de précision. C'est du bruit de génération, pas une décision du graphe,
     mais c'est bien le comportement de v5. Effet : Completeness « tableau » −12 pts [−37 ; +0].
2. **u-sch-17 recule de 6 à 3 faits requis.** La fusion garde les faits du 1er passage, mais deux formulations
   proches ne sont pas reconnues comme le même fait (heuristique lexicale).
3. **tte-17 (question sans réponse attendue) reste « partial ».** La garde v2 empêche le passage à « answer »,
   mais l'erreur héritée de v4 demeure.
4. **Coût des relances.** Sur les questions relancées, la latence médiane double (4,9 s → 10,4 s) et les tokens
   d'entrée aussi. La moitié sont des questions sans réponse : la garde « contexte faible » n'en évite que 2.
5. **Précision des citations −2 pts** (non significatif) : les réponses fusionnées citent plus d'extraits.

## Limites

- **v5 n'a pas été générée de bout en bout en direct.** `adaptive_v1` a été généré et jugé en direct
  (1er passage repris du cache v4 quand le retrieval en direct donnait les mêmes 10 extraits : 168 sur 200).
  Les gardes v2 ont ensuite été appliquées par rejeu (`eval/guard_replay.py`) : seules 3 questions changent
  (tte-17, lvmh-19, sch-20), recalculées avec le code du graphe, et leurs jugements sont repris. Pour la garde
  « contexte faible », le rejeu suppose que tous les extraits du 1er passage ont un score de reranker.
- **Run partagé entre deux clés API** le 2026-12-13 (quota journalier atteint) : même modèle, même configuration.
- **Les latences mélangent des mesures d'origine** (1er passage repris de v4) **et des mesures en direct**.
- Juge LLM sans validation humaine ; un seul tirage par configuration ; régénérer un même contexte change environ
  6 verdicts sur 40.
- **Les seuils ont été posés ou vérifiés sur le dev** (indices de question, comparaison des faits). Seul le seuil
  de reranker date d'avant le graphe. Le jeu de test indépendant est la seule mesure non biaisée.
- « answer » ne garantit pas la complétude : aucun juge de suffisance dans le graphe.
