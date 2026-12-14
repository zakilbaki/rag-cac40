# Baseline de développement v4 (tag `baseline-dev-v4`)

Figée le 2026-12-14. Elle remplace `baseline-dev-v3` (`results/rag_eval/full_v3/`, conservée telle quelle)
comme référence de développement. Le jeu de test indépendant n'a jamais été utilisé.

## Configuration (valeurs par défaut de `src/config.py`)

| Élément | v3 (`full_v3`) | v4 (`q2_v2`) |
|---|---|---|
| Retrieval | BM25 + kNN BGE-M3 (`cac40_bgem3`), RRF k = 60, top 20 reclassés par bge-reranker-v2-m3, top 10 | idem + représentation C des tableaux pour le reranker + 2 candidats de `cac40_tables` (`TABLE_RETRIEVER=true`, `TABLE_QUOTA=2`) |
| Générateur | gemini-3.5-flash-lite, prompt v1 | même modèle, prompt v2 (`RAG_PROMPT=v2`) |
| Contrôle du code | nombres v1 | nombres v2 (`NUMERIC_CHECK=v2`, `src/numeric.py`) |
| Juge | gemini-3.1-flash-lite, juge v3 | inchangé |

Reproduire la v3 : `TABLE_RETRIEVER=false NUMERIC_CHECK=v1 RAG_PROMPT=v1` (clés de cache inchangées).
Reproduire la v4 : `python -m eval.rag_eval --run q2_v2 --all --phases generate judge metrics` (tout est en cache).
Les composants testés mais non retenus restent dans le code, hors configuration : Parent Store, Parent-Child,
index `cac40_table_fragments`, contexte enrichi pour le générateur.

## Résultats (200 questions de développement : 178 avec réponse, 22 sans)

Détail : `results/rag_eval/q2_v2/` (`report.md`, `paired_full_v3_q2_v2.md`, `comparison_full_v3_q2_v2.md`),
analyse : `results/rapport_generation.md`. Oracle non relancé pour v4.

| Métrique | v3 | v4 | écart apparié [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 95 % | 98 % | +3 pts [−0 ; +7] |
| Correctness (questions) | 94 % | 96 % | +2 pts [−1 ; +6] |
| Completeness (A) | 68 % | 75 % | +6 pts [−0 ; +13] |
| Faithfulness | 99 % | 99 % | −1 pt [−3 ; +1] |
| Citation Recall / Precision | 99 % / 86 % | 100 % / 90 % | +1 / +3 pts |
| Abstention Recall (U) | 22 / 22 | 21 / 22 | −5 pts [−15 ; +0] |
| Abstention Precision | 65 % | 77 % | +12 pts [−2 ; +28] |
| Abstentions à tort | 12 | 6 | |
| Clarifications justifiées / injustifiées | 21 / 7 | 24 / 8 | |
| Latence retrieval + LLM, médiane | 3,7 s | 4,7 s | |
| Tokens générateur, entrée / sortie (moyenne) | 5 437 / 227 | 5 700 / 233 | |

## Régressions connues (non corrigées)

1. **Clarifications imposées par le code, amplifiées par le retrieval tabulaire.** La règle de `src/rag.check`
   s'applique quand la question ne cite aucune société, que la réponse ne porte que sur une société et que
   les extraits en mélangent plusieurs : la réponse devient alors une demande de clarification.
   - Les 2 candidats de `cac40_tables` ne sont pas filtrés par société quand aucune n'est citée. Ils ajoutent
     une autre société à des extraits jusque-là homogènes : sch-02, u-saf-13 et u-bnp-06 avaient une réponse
     correcte en v3 et reçoivent une clarification en v4.
   - Sur les 53 questions sans société citée, ces 3 sont les seules dont les extraits deviennent mixtes.
     Les 53 n'ont pas été régénérées.
   - La règle elle-même date d'avant v4 : 6 clarifications injustifiées en v3 (u-bnp-10, u-bnp-11, u-bnp-14,
     u-bnp-18, u-lvmh-13, u-lvmh-15). Elle produit aussi des clarifications justifiées, et la répartition des
     sociétés dans les extraits ne permet pas de séparer les deux cas.
   - Correction envisagée, non faite : ne garder que les candidats tableaux des sociétés déjà présentes dans le
     top général quand la question ne cite aucune société. Traitement de fond : le nœud de clarification du graphe
     adaptatif (`docs/rag_adaptatif.md`).
2. **tte-17 (question sans réponse attendue) reçoit une réponse partial.** La réponse cite le plafond du prix
   de l'essence à 1,99 €/l, qui figure dans les extraits, et précise que le prix du SP95 n'y est pas. Ce n'est
   pas une invention, mais la question demandait une abstention. C'est la seule erreur sur les 22 questions
   sans réponse : la consigne « partial plutôt qu'abstain » du prompt v2 en est la cause probable.
3. **Autres reculs, dans le bruit de génération** : u-sch-07 et u-saf-10 (clarification du modèle), u-sch-18
   (abstention alors que 4 faits sur 5 étaient trouvés en v3). Le même contexte régénéré change environ 6 verdicts
   sur 40 (`results/rag_eval/ctx_ab`).
4. **Latence +1 s en médiane** : la recherche dans `cac40_tables` ajoute environ 0,5 s ; le prompt v2, environ
   0,2 s côté LLM et +263 tokens d'entrée.
5. **u-tte-08 (annotée ambiguë)** reçoit une réponse correcte sur TotalEnergies au lieu d'une clarification.
   Elle est comptée comme réussite, mais c'est le même risque que le point 2.

## Limites

- Métriques produites par un juge LLM, sans validation humaine ; un seul tirage par configuration.
- 40 générations de v4 sont reprises de `gen_tables/Q2_v2` (contexte et configuration identiques, `eval/reuse_gens.py`).
  Leur latence LLM vient de ce run-là ; leur latence de retrieval a été mesurée en direct.
