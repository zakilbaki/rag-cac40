# Essai ciblé : reranking et décomposition sur 40 questions (tableau, multi-hop)

40 questions avec réponse : 20 « tableau » et 20 « multi-hop » (questions utilisateur). Index `cac40_bgem3`, BM25 et kNN BGE-M3 top 100, RRF (k = 60), 20 candidats reclassés, top 10. Métriques et IC 95 % comme `phase0.md` (bootstrap apparié, 10000 tirages). Avec 20 questions par catégorie, seuls des écarts d'environ 10 points sont lisibles.

## 1. Reranking sur les mêmes candidats

Mêmes 20 candidats que BASE (premiers de la RRF), même top 10. RRF : ordre de la fusion, sans reranker. CTX : le reranker lit « contexte enrichi, ligne vide, chunk » (format de l'index ctx) ; les métriques (dont Value Recall) portent toujours sur le chunk original.

Contrôle : BASE recalculée depuis les candidats = BASE en cache pour 40 / 40 questions.

| Métrique | BASE | RRF | CTX |
|---|---|---|---|
| Page Recall@10 | 53% | 58% | 51% |
| Fact Page Recall@10 | 62% | 66% | 60% |
| Value Recall@10 | 65% | 70% | 71% |
| Contexte complet@10 | 55% | 57% | 52% |
| Page Hit@10 | 68% | 72% | 65% |
| MRR@10 | 40% | 50% | 45% |
| Densité de preuve@10 | 17% | 17% | 18% |

Écart apparié avec BASE [IC 95 %] :

| Métrique | RRF − BASE : global | RRF − BASE : tableau | RRF − BASE : multi-hop | CTX − BASE : global | CTX − BASE : tableau | CTX − BASE : multi-hop |
|---|---|---|---|---|---|---|
| Page Recall@10 | +5 pts [-4 ; +15] | +5 pts [-10 ; +20] | +5 pts [-3 ; +15] | -2 pts [-8 ; +3] | -5 pts [-15 ; +0] | +2 pts [-4 ; +9] |
| Fact Page Recall@10 | +4 pts [-5 ; +14] | +5 pts [-10 ; +20] | +4 pts [-4 ; +12] | -2 pts [-8 ; +3] | -5 pts [-15 ; +0] | +1 pts [-4 ; +7] |
| Value Recall@10 | +5 pts [-5 ; +17] | +17 pts [+1 ; +39] | -7 pts [-16 ; +0] | +6 pts [+0 ; +12] | +10 pts [+0 ; +20] | +1 pts [+0 ; +5] |
| Contexte complet@10 | +2 pts [-8 ; +12] | +5 pts [-10 ; +20] | +0 pts [-15 ; +15] | -3 pts [-10 ; +5] | -5 pts [-15 ; +0] | +0 pts [-15 ; +15] |

Par catégorie (Page Recall@10 / Fact Page Recall@10 / Value Recall@10 / Contexte complet@10) :

| Catégorie | BASE | RRF | CTX |
|---|---|---|---|
| tableau (20) | 48% / 48% / 48% / 45% | 52% / 52% / 65% / 50% | 42% / 42% / 58% / 40% |
| multi-hop (20) | 58% / 76% / 81% / 65% | 64% / 80% / 74% / 65% | 60% / 77% / 83% / 65% |

Questions qui changent (Contexte complet@10 ; Page Recall@10) :

- RRF : contexte complet gagné 3 (u-tte-16, u-saf-08, u-lvmh-10), perdu 2 (u-tte-09, u-lvmh-20) ; Page Recall en hausse 6, en baisse 3.
- CTX : contexte complet gagné 1 (u-tte-16), perdu 2 (u-tte-09, u-lvmh-20) ; Page Recall en hausse 3, en baisse 2.

### Troncature des paires (tokenizer de bge-reranker-v2-m3, 512 tokens)

| Texte reclassé | paires | > 512 tokens | tokens coupés (médiane / max) | paires de preuve tronquées | tokens par paire (médiane) |
|---|---|---|---|---|---|
| original | 800 | 0 (0%) | 0 / 0 | 0 / 103 | 426 |
| contexte | 800 | 41 (5%) | 5 / 25 | 8 / 103 | 482 |

### Latence du reranker (en direct, 20 paires, Mac MPS, fp16, après chauffe)

| Texte reclassé | P50 | P95 |
|---|---|---|
| aucun (RRF) | 0 s | 0 s |
| original | 2.4 s | 2.6 s |
| contexte | 2.8 s | 3.0 s |

## 2. Décomposition (DEC-global, DEC-quota)

Prompt `dec-v1` (`src/query_transform.py`), modèle `gemini-3.5-flash-lite`, température 0, sortie JSON. Une sous-question qui ajoute un nombre ou une société absents de la question est écartée ; moins de 2 sous-questions gardées, ou échec de l'appel : repli sur BASE. DEC-global : reranker avec la question d'origine. DEC-quota : reranker avec chaque sous-question, ceil(20 / n) candidats chacune, puis entrelacement. Détail des sous-questions : `dec_transforms.jsonl`.

- Appels : 40 ; échecs : 0 ; repli sur BASE : 8 / 40.
- Sous-questions proposées : {1: 8, 2: 21, 3: 9, 4: 2} ; gardées : {1: 8, 2: 21, 3: 9, 4: 2} (nombre de sous-questions : nombre de questions).
- Sous-questions écartées : 0 (nombre ajouté : 0 ; société ajoutée : 0).
- Coût par appel : 262 tokens d'entrée, 69 tokens de sortie en moyenne ; latence LLM médiane 0.7 s (avant la recherche) ; 2 appels au-delà de 10 s : la mesure inclut l'attente du limiteur de débit local (15 requêtes par minute, 40 appels en rafale) ; 1 appel(s) réussi(s) au second essai après une erreur serveur.
- Coût local hors repli : DEC-global ajoute n encodages BGE-M3 et 2n recherches ES, toujours 20 paires reclassées ; DEC-quota fait n encodages et 2n recherches, environ 20 paires reclassées (ceil(20 / n) × n). Ordres de grandeur : encodage 30 à 50 ms, ES environ 22 ms (`results/pipeline_step3.md`) ; reranker : section 1.

Pool Recall des candidats reclassés : BASE 66% ; DEC-global 69% ; DEC-quota 61%.

| Métrique | BASE | DEC-global | DEC-quota |
|---|---|---|---|
| Page Recall@10 | 53% | 54% | 52% |
| Fact Page Recall@10 | 62% | 63% | 59% |
| Value Recall@10 | 65% | 64% | 68% |
| Contexte complet@10 | 55% | 55% | 50% |
| Page Hit@10 | 68% | 70% | 65% |
| MRR@10 | 40% | 41% | 52% |
| Densité de preuve@10 | 17% | 17% | 17% |

Écart apparié avec BASE [IC 95 %] :

| Métrique | DEC-global − BASE : global | DEC-global − BASE : tableau | DEC-global − BASE : multi-hop | DEC-quota − BASE : global | DEC-quota − BASE : tableau | DEC-quota − BASE : multi-hop |
|---|---|---|---|---|---|---|
| Page Recall@10 | +1 pts [-4 ; +8] | +5 pts [+0 ; +15] | -3 pts [-8 ; +0] | -1 pts [-6 ; +4] | +0 pts [+0 ; +0] | -2 pts [-12 ; +7] |
| Fact Page Recall@10 | +1 pts [-4 ; +7] | +5 pts [+0 ; +15] | -3 pts [-8 ; +0] | -3 pts [-10 ; +2] | +0 pts [+0 ; +0] | -6 pts [-20 ; +5] |
| Value Recall@10 | -1 pts [-2 ; +0] | +0 pts [+0 ; +0] | -1 pts [-5 ; +0] | +3 pts [-4 ; +11] | +12 pts [+0 ; +25] | -6 pts [-13 ; +0] |
| Contexte complet@10 | +0 pts [-7 ; +7] | +5 pts [+0 ; +15] | -5 pts [-15 ; +0] | -5 pts [-15 ; +5] | +0 pts [+0 ; +0] | -10 pts [-30 ; +10] |

Par catégorie (Page Recall@10 / Fact Page Recall@10 / Value Recall@10 / Contexte complet@10) :

| Catégorie | BASE | DEC-global | DEC-quota |
|---|---|---|---|
| tableau (20) | 48% / 48% / 48% / 45% | 52% / 52% / 48% / 50% | 48% / 48% / 59% / 45% |
| multi-hop (20) | 58% / 76% / 81% / 65% | 56% / 73% / 80% / 60% | 56% / 70% / 76% / 55% |

Questions qui changent (Contexte complet@10 ; Page Recall@10) :

- DEC-global : contexte complet gagné 1 (u-sch-11), perdu 1 (u-lvmh-19) ; Page Recall en hausse 1, en baisse 1.
- DEC-quota : contexte complet gagné 1 (u-tte-16), perdu 3 (u-sch-18, u-lvmh-19, u-lvmh-20) ; Page Recall en hausse 3, en baisse 4.

## 3. Lecture

- Troncature : aucune paire (question, chunk original) ne dépasse 512 tokens ; avec le contexte, 5 % des paires perdent quelques tokens en fin de chunk. La troncature n'explique pas le mauvais classement des tableaux.
- Sans reranker, l'ordre de la RRF fait au moins aussi bien que BASE sur ces 40 questions : Page Recall +5 pts, MRR 40 → 50 %, et Value Recall en tableau +17 pts, seul écart dont l'IC exclut 0. Sur ces deux catégories, le reranker n'aide pas et semble nuire aux tableaux. Ce n'est pas un constat général : l'étude de reranking (`results/rerank_rrf.md`) montrait un gain de classement sur l'ensemble des questions.
- Le contexte enrichi aide un peu le reranker sur les valeurs (Value Recall +6 pts, tableau +10) mais pas sur les pages de référence (Page Recall −2 pts, Contexte complet −3 pts), pour +0,4 s de reranking. Non concluant.
- Décomposition : sous-questions fidèles (aucune écartée par les contrôles), 8 questions sur 40 restent simples (repli sur BASE). DEC-global fait comme BASE (un seul contexte complet gagné, un perdu). DEC-quota remonte plus tôt la première preuve (MRR +12 pts) mais perd des faits en multi-hop (Contexte complet −10 pts, IC large). Aucune ne passe la règle du protocole (+8 pts de Page Recall@10 en multi-hop ou en tableau).
- Query Rewriting et Multi-Query restent à tester : ils agissent sur l'ordre de la RRF, dont l'essai sans reranker montre l'intérêt sur ces catégories. À juger sur le Pool Recall@20 et sur l'ordre de la fusion, pas seulement sur le top 10 reclassé.

## 4. Limites

- 40 questions, 20 par catégorie : écarts de quelques points non significatifs.
- Une seule génération des décompositions : le bruit du LLM (sorties différentes à température 0) n'est pas mesuré.
- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).
- Retrieval seul : l'effet sur les réponses n'est pas mesuré (générateur inchangé, aucun appel au juge).
