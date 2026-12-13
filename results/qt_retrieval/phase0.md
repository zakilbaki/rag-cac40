# Query Transformations : phase 0 (retrieval seul, sans appel API)

178 questions avec réponse. Index `cac40_bgem3`, BM25 et kNN BGE-M3 top 100, RRF (k = 60), 20 candidats reclassés par bge-reranker-v2-m3 avec la question d'origine, top 10. Filtre société : question d'origine. Pages de référence : faits requis (couple société-page). IC 95 % par bootstrap (10000 tirages). Protocole : `docs/protocole_query_transformations.md`.

## 1. Contrôle de cohérence avec la baseline `full_v3`

- Top 10 identique (mêmes chunks) : 178 / 178 ; même ordre : 178 / 178.
- Page Hit@10 / Page Recall@10 des chunks transmis dans `full_v3` : 89% / 80% ; BASE refaite ici : 89% / 80%.
- Scores du reranker calculés pendant ce run : 0 paires (le reste vient du cache).

## 2. BASE : métriques de retrieval

| Métrique | BASE |
|---|---|
| Page Hit@10 | 89% [84% ; 93%] (n = 178) |
| Page Recall@10 | 80% [74% ; 84%] (n = 178) |
| Contexte complet@10 | 85% [79% ; 90%] (n = 178) |
| Fact Page Recall@10 | 87% [82% ; 91%] (n = 178) |
| Value Recall@10 | 79% [71% ; 86%] (n = 153) |
| Pool Recall@20 | 84% [80% ; 89%] (n = 178) |
| Pool Recall@max | 97% [95% ; 99%] (n = 178) |
| MRR@10 | 69% [63% ; 75%] (n = 178) |
| Hit@1 | 60% [52% ; 67%] (n = 178) |
| Densité de preuve@10 | 22% [19% ; 24%] (n = 178) |
| Mauvaise société@10 (sans société citée) | 31% [22% ; 39%] (n = 51) |

### BASE par catégorie

| Métrique | non classées (98) | factuel (20) | tableau (20) | contexte (20) | multi-hop (20) |
|---|---|---|---|---|---|
| Page Recall@10 | 90% [84% ; 95%] (n = 98) | 74% [58% ; 88%] (n = 20) | 48% [25% ; 70%] (n = 20) | 88% [77% ; 98%] (n = 20) | 58% [43% ; 72%] (n = 20) |
| Contexte complet@10 | 94% [89% ; 98%] (n = 98) | 85% [70% ; 100%] (n = 20) | 45% [25% ; 65%] (n = 20) | 100% [100% ; 100%] (n = 20) | 65% [45% ; 85%] (n = 20) |
| Value Recall@10 | 94% [88% ; 99%] (n = 90) | 88% [77% ; 100%] (n = 15) | 48% [30% ; 68%] (n = 20) | 85% [70% ; 100%] (n = 8) | 81% [67% ; 93%] (n = 20) |
| Pool Recall@20 | 92% [87% ; 96%] (n = 98) | 81% [68% ; 92%] (n = 20) | 65% [45% ; 85%] (n = 20) | 88% [77% ; 98%] (n = 20) | 67% [52% ; 80%] (n = 20) |
| Pool Recall@max | 100% [100% ; 100%] (n = 98) | 92% [85% ; 100%] (n = 20) | 93% [82% ; 100%] (n = 20) | 95% [88% ; 100%] (n = 20) | 96% [89% ; 100%] (n = 20) |
| Densité de preuve@10 | 25% [22% ; 28%] (n = 98) | 15% [11% ; 19%] (n = 20) | 10% [4% ; 16%] (n = 20) | 24% [17% ; 32%] (n = 20) | 25% [16% ; 35%] (n = 20) |

### BASE par jeu

| Métrique | questions Claude (80) | questions utilisateur (98) |
|---|---|---|
| Page Recall@10 | 90% [84% ; 95%] (n = 80) | 71% [63% ; 78%] (n = 98) |
| Contexte complet@10 | 95% [90% ; 99%] (n = 80) | 77% [68% ; 85%] (n = 98) |
| Value Recall@10 | 98% [94% ; 100%] (n = 80) | 71% [61% ; 81%] (n = 73) |
| Pool Recall@20 | 92% [86% ; 96%] (n = 80) | 78% [71% ; 85%] (n = 98) |
| Pool Recall@max | 100% [100% ; 100%] (n = 80) | 95% [92% ; 98%] (n = 98) |
| Densité de preuve@10 | 24% [21% ; 28%] (n = 80) | 20% [17% ; 24%] (n = 98) |

### BASE par société dans la question

| Métrique | oui (127) | non (51) |
|---|---|---|
| Page Recall@10 | 82% [76% ; 87%] (n = 127) | 74% [63% ; 85%] (n = 51) |
| Contexte complet@10 | 88% [82% ; 94%] (n = 127) | 76% [65% ; 88%] (n = 51) |
| Value Recall@10 | 84% [75% ; 92%] (n = 112) | 70% [54% ; 85%] (n = 41) |
| Pool Recall@20 | 85% [80% ; 90%] (n = 127) | 83% [73% ; 92%] (n = 51) |
| Pool Recall@max | 98% [97% ; 100%] (n = 127) | 94% [89% ; 99%] (n = 51) |
| Densité de preuve@10 | 23% [20% ; 26%] (n = 127) | 20% [15% ; 25%] (n = 51) |

### BASE par statut baseline full_v3

| Métrique | réussite (118) | échec retrieval (9) | échec génération (valeur) (5) | clarification justifiée (21) | autre échec (4) | échec génération (omission) (21) |
|---|---|---|---|---|---|---|
| Page Recall@10 | 89% [84% ; 93%] (n = 118) | 36% [11% ; 67%] (n = 9) | 73% [33% ; 100%] (n = 5) | 60% [38% ; 79%] (n = 21) | 17% [0% ; 33%] (n = 4) | 80% [66% ; 93%] (n = 21) |
| Contexte complet@10 | 95% [91% ; 98%] (n = 118) | 44% [11% ; 78%] (n = 9) | 80% [40% ; 100%] (n = 5) | 62% [43% ; 81%] (n = 21) | 25% [0% ; 75%] (n = 4) | 81% [62% ; 95%] (n = 21) |
| Value Recall@10 | 97% [93% ; 100%] (n = 100) | 37% [12% ; 59%] (n = 9) | 96% [93% ; 100%] (n = 5) | 59% [38% ; 84%] (n = 18) | 43% [15% ; 67%] (n = 4) | 75% [53% ; 94%] (n = 17) |
| Pool Recall@20 | 91% [87% ; 95%] (n = 118) | 58% [28% ; 89%] (n = 9) | 73% [33% ; 100%] (n = 5) | 67% [48% ; 86%] (n = 21) | 38% [12% ; 58%] (n = 4) | 85% [72% ; 95%] (n = 21) |
| Pool Recall@max | 98% [97% ; 100%] (n = 118) | 97% [92% ; 100%] (n = 9) | 100% [100% ; 100%] (n = 5) | 91% [79% ; 100%] (n = 21) | 100% [100% ; 100%] (n = 4) | 96% [90% ; 100%] (n = 21) |
| Densité de preuve@10 | 25% [22% ; 28%] (n = 118) | 11% [2% ; 22%] (n = 9) | 14% [6% ; 22%] (n = 5) | 12% [6% ; 20%] (n = 21) | 10% [0% ; 20%] (n = 4) | 25% [18% ; 33%] (n = 21) |

## 3. Marge : où se perdent les faits requis absents du top 10 (BASE)

Un fait est couvert si une de ses pages de preuve est dans le top 10. Pour chaque fait non couvert : sa meilleure position. « Absent des candidats » : ni BM25 ni le kNN ne le trouvent dans leurs 100 premiers ; c'est le seul cas qu'une transformation de requête peut corriger. Les deux autres relèvent de la profondeur de fusion ou du reranker.

| Catégorie | faits requis | non couverts | reclassés : écarté par le reranker | pool : coupé par la RRF (non reclassé) | absent des candidats |
|---|---|---|---|---|---|
| non classées | 118 | 10 | 2 | 8 | 0 |
| factuel | 37 | 5 | 1 | 3 | 1 |
| tableau | 72 | 34 | 13 | 17 | 4 |
| contexte | 57 | 0 | 0 | 0 | 0 |
| multi-hop | 90 | 19 | 5 | 13 | 1 |
| total | 374 | 68 | 21 | 41 | 6 |

## 4. Profondeur du reranker : 40 candidats reclassés (BASE-40)

Même recherche que BASE (question d'origine, mêmes candidats, même RRF), sans transformation : le reranker note les 40 premiers candidats fusionnés au lieu des 20 premiers, puis on garde le top 10.

| Métrique | BASE | BASE-40 |
|---|---|---|
| Page Hit@10 | 89% [84% ; 93%] (n = 178) | 88% [83% ; 93%] (n = 178) |
| Page Recall@10 | 80% [74% ; 84%] (n = 178) | 79% [74% ; 84%] (n = 178) |
| Contexte complet@10 | 85% [79% ; 90%] (n = 178) | 84% [79% ; 89%] (n = 178) |
| Fact Page Recall@10 | 87% [82% ; 91%] (n = 178) | 86% [81% ; 91%] (n = 178) |
| Value Recall@10 | 79% [71% ; 86%] (n = 153) | 76% [68% ; 84%] (n = 153) |
| MRR@10 | 69% [63% ; 75%] (n = 178) | 70% [64% ; 76%] (n = 178) |
| Hit@1 | 60% [52% ; 67%] (n = 178) | 61% [53% ; 68%] (n = 178) |
| Densité de preuve@10 | 22% [19% ; 24%] (n = 178) | 22% [20% ; 25%] (n = 178) |
| Mauvaise société@10 (sans société citée) | 31% [22% ; 39%] (n = 51) | 30% [22% ; 39%] (n = 51) |

Pool Recall des candidats reclassés : BASE (20) 84% ; BASE-40 (40) 91%.

### Écart apparié BASE-40 − BASE [IC 95 %]

| Métrique | global | non classées (98) | factuel (20) | tableau (20) | contexte (20) | multi-hop (20) |
|---|---|---|---|---|---|---|
| Page Hit@10 | -1 pts [-4 ; +3] | +3 pts [+0 ; +7] | -5 pts [-15 ; +0] | -10 pts [-30 ; +10] | -10 pts [-25 ; +0] | +5 pts [+0 ; +15] |
| Page Recall@10 | -0 pts [-4 ; +3] | +4 pts [+1 ; +9] | -5 pts [-15 ; +0] | -9 pts [-25 ; +5] | -14 pts [-27 ; -4] | +5 pts [+0 ; +11] |
| Contexte complet@10 | -1 pts [-4 ; +3] | +3 pts [+0 ; +7] | -5 pts [-15 ; +0] | -5 pts [-20 ; +10] | -10 pts [-25 ; +0] | +0 pts [+0 ; +0] |
| Value Recall@10 | -3 pts [-7 ; -0] | +0 pts [+0 ; +0] | -4 pts [-10 ; +0] | -7 pts [-23 ; +0] | -5 pts [-16 ; +0] | -1 pts [-5 ; +0] |
| MRR@10 | +1 pts [-0 ; +3] | +2 pts [-0 ; +5] | -1 pts [-2 ; +0] | +3 pts [-4 ; +14] | -1 pts [-3 ; +0] | +1 pts [-2 ; +6] |
| Densité de preuve@10 | +0 pts [-1 ; +1] | +1 pts [+0 ; +3] | -0 pts [-2 ; +2] | -1 pts [-4 ; +2] | -2 pts [-5 ; -0] | -2 pts [-5 ; +2] |
| Mauvaise société@10 (sans société citée) | -1 pts [-4 ; +3] | -3 pts [-7 ; +1] | +7 pts [+0 ; +20] | -1 pts [-8 ; +7] | +5 pts [-2 ; +14] | -7 pts [-17 ; +0] |

### Questions qui changent (BASE → BASE-40)

- Contexte complet : gagnées 4 (saf-02, bnp-02, u-bnp-07, u-lvmh-06) ; perdues 5 (u-tte-09, u-sch-07, u-saf-07, u-saf-11, u-lvmh-02).
- Page Hit : gagnées 5 (saf-02, bnp-02, u-sch-20, u-bnp-07, u-lvmh-06) ; perdues 6 (u-tte-09, u-tte-10, u-sch-07, u-saf-07, u-saf-11, u-lvmh-02).

### Marge avec 40 candidats reclassés

| Catégorie | faits requis | non couverts | reclassés : écarté par le reranker | pool : coupé par la RRF (non reclassé) | absent des candidats |
|---|---|---|---|---|---|
| non classées | 118 | 4 | 2 | 2 | 0 |
| factuel | 37 | 6 | 5 | 0 | 1 |
| tableau | 72 | 41 | 28 | 9 | 4 |
| contexte | 57 | 6 | 6 | 0 | 0 |
| multi-hop | 90 | 16 | 10 | 5 | 1 |
| total | 374 | 73 | 51 | 16 | 6 |

### Latence du reranker (en direct, Mac MPS, fp16)

30 questions tirées au hasard (graine 0), après chauffe, reranker seul.

| Paires reclassées | P50 | P95 |
|---|---|---|
| 20 | 2.2 s | 2.4 s |
| 40 | 4.4 s | 4.7 s |

## 5. Plafond par fuite (requête construite avec les faits de référence)

Pas une technique : la requête contient les réponses. CEIL-ajout = listes de la question + listes de la requête de fuite ; CEIL-remplace = requête de fuite seule. Reranker : question d'origine. Si même ce plafond ne trouve pas une page, aucune transformation ne la trouvera.

| Métrique | BASE | CEIL-ajout | CEIL-remplace |
|---|---|---|---|
| Page Hit@10 | 89% [84% ; 93%] (n = 178) | 90% [86% ; 94%] (n = 178) | 91% [87% ; 95%] (n = 178) |
| Page Recall@10 | 80% [74% ; 84%] (n = 178) | 81% [77% ; 86%] (n = 178) | 82% [77% ; 87%] (n = 178) |
| Contexte complet@10 | 85% [79% ; 90%] (n = 178) | 86% [80% ; 91%] (n = 178) | 85% [80% ; 90%] (n = 178) |
| Fact Page Recall@10 | 87% [82% ; 91%] (n = 178) | 88% [84% ; 93%] (n = 178) | 89% [84% ; 93%] (n = 178) |
| Value Recall@10 | 79% [71% ; 86%] (n = 153) | 85% [78% ; 91%] (n = 153) | 93% [88% ; 97%] (n = 153) |
| Pool Recall@20 | 84% [80% ; 89%] (n = 178) | 91% [88% ; 94%] (n = 178) | 88% [84% ; 92%] (n = 178) |
| Pool Recall@max | 97% [95% ; 99%] (n = 178) | 99% [98% ; 100%] (n = 178) | 99% [98% ; 100%] (n = 178) |
| MRR@10 | 69% [63% ; 75%] (n = 178) | 71% [65% ; 76%] (n = 178) | 68% [62% ; 74%] (n = 178) |
| Hit@1 | 60% [52% ; 67%] (n = 178) | 61% [53% ; 68%] (n = 178) | 57% [50% ; 65%] (n = 178) |
| Densité de preuve@10 | 22% [19% ; 24%] (n = 178) | 24% [21% ; 26%] (n = 178) | 24% [21% ; 26%] (n = 178) |

### Écart apparié avec BASE [IC 95 %]

| Métrique | CEIL-ajout − BASE | CEIL-remplace − BASE |
|---|---|---|
| Page Recall@10 | +2 pts [-0 ; +4] | +3 pts [-2 ; +8] |
| Contexte complet@10 | +1 pts [-2 ; +4] | +1 pts [-4 ; +6] |
| Value Recall@10 | +6 pts [+2 ; +11] | +14 pts [+7 ; +22] |
| Pool Recall@20 | +7 pts [+3 ; +11] | +4 pts [-1 ; +9] |
| Pool Recall@max | +2 pts [+1 ; +4] | +1 pts [-0 ; +3] |
| Densité de preuve@10 | +2 pts [+1 ; +3] | +2 pts [-0 ; +4] |

### Plafond par catégorie (Page Recall@10 / Contexte complet@10 / Value Recall@10 / Pool Recall@20)

| Catégorie | BASE | CEIL-ajout | CEIL-remplace |
|---|---|---|---|
| non classées (98) | 90% / 94% / 94% / 92% | 93% / 96% / 96% / 96% | 93% / 95% / 97% / 95% |
| factuel (20) | 74% / 85% / 88% / 81% | 67% / 75% / 88% / 88% | 68% / 75% / 85% / 75% |
| tableau (20) | 48% / 45% / 48% / 65% | 49% / 50% / 67% / 77% | 69% / 70% / 94% / 87% |
| contexte (20) | 88% / 100% / 85% / 88% | 87% / 100% / 90% / 91% | 76% / 85% / 100% / 77% |
| multi-hop (20) | 58% / 65% / 81% / 67% | 68% / 70% / 83% / 85% | 65% / 65% / 87% / 81% |

## 6. Lecture

- La BASE refaite donne exactement la baseline `full_v3` : le banc d'essai est fiable.
- Les candidats contiennent déjà presque toutes les preuves (Pool Recall@max 97 %). Sur les faits requis absents du top 10, très peu sont hors des candidats : la plupart sont coupés par la RRF (rang > 20) ou écartés par le reranker. Une transformation de requête ne peut agir que par la fusion, en remontant un candidat dans les 20 reclassés ; la décision finale reste au reranker, qui note la question d'origine.
- Même avec les réponses dans la requête, le gain global en Page Recall@10 reste faible : le Pool Recall@20 monte nettement, mais le reranker écarte une bonne partie des candidats remontés. Le goulot est le reranker et la profondeur de fusion, pas la formulation de la requête.
- La marge existe surtout en multi-hop (fusion : Pool Recall@20 et Page Recall@10 en hausse) et en tableau (Value Recall, surtout quand la requête de fuite remplace la question ; cette requête contient les valeurs, un vrai LLM ne les aura pas). Les baisses en factuel et contexte touchent peu de questions et viennent en partie d'autres pages valides, hors référence (la valeur reste trouvée).
- Reclasser 40 candidats au lieu de 20 ne rapporte rien en global (Page Recall@10 stable, Value Recall en légère baisse) et double la latence du reranker. Les preuves entrent bien dans les candidats reclassés (Pool Recall en hausse), mais le reranker les écarte : les faits perdus par le reranker font plus que doubler, surtout en tableau. Petit gain en multi-hop et sur les questions non classées, perte en contexte et en tableau. La profondeur n'est pas le levier : c'est le classement du reranker, en particulier sur les chunks de tableau (hypothèse à vérifier : pas de troncature, les chunks font au plus 512 tokens).
- Conséquence pour la phase 1 : un gain global de 3 points de Page Recall@10 dépasse le plafond « ajout » ; les seuls gains plausibles sont en multi-hop et en tableau, et la variante DEC-quota (reranker par sous-question) est la seule qui contourne le goulot du reranker. La variante MQ-40 perd son intérêt.

## 7. Limites

- Pages de référence incomplètes : une autre page valide n'est pas comptée (Value Recall corrige en partie).
- Le plafond par fuite surestime ce qu'une vraie transformation peut faire : il contient les valeurs.
- Latence : seul le reranker est mesuré en direct (section 4) ; encodage et Elasticsearch : `results/pipeline_step3.md`.
