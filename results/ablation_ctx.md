# Ablation du Contextual Retrieval (BM25, 5 rapports)

D'où vient le gain des 14 036 contextes LLM : de l'identification de l'entreprise, de la structure du document, ou d'un vrai enrichissement du contenu ?

Tableaux complets : [`ablation_ctx/tables.md`](ablation_ctx/tables.md). Détail par question : `ablation_ctx/runs/*.jsonl` et `ablation_ctx/summary.json`.

```bash
python -m eval.ablation_ctx
```

## Protocole

- **Corpus et questions** : 14 036 chunks et 178 questions. Ces questions servent de **jeu de développement** : elles ont déjà servi aux choix précédents.
- **Quatre textes indexés par BM25** :
  - `raw` : le chunk seul ;
  - `company` : le nom de la société, puis le chunk ;
  - `meta` : « société, année, chapitre, section », puis le chunk. C'est déterministe, tiré du sommaire en pages PDF de `src/chatgpt_export.py`. 14 004 chunks ont un chapitre et 11 541 une section.
  - `llm` : le contexte ChatGPT existant, puis le chunk. C'est le même texte que l'index `cac40_ctx`.
- **Deux modes de recherche** :
  - `none` : sans filtre ;
  - `oracle` : filtre sur la société du ground truth. **C'est une borne haute**, pas une détection automatique réelle.
- **BM25** : recalculé en Python (k1 = 1,2, b = 0,75) avec l'analyseur français d'Elasticsearch, appelé en lecture seule.
  - Contrôle : `raw_none` donne un Hit@10 de 0,831, exactement comme l'index ES `bm25 · raw` de l'étape 4.
  - Les tokens du préfixe et du chunk sont concaténés ; une vérification sur 20 chunks donne les mêmes tokens que l'analyse du texte entier.
- **Rien n'a été modifié** : aucun contexte régénéré, aucun index ni annotation changé, pipeline intacte.
- **Métriques** : définies dans `eval/metrics.py` et couvertes par des tests (Hit, Recall dédupliqué, MRR@20, nDCG dédupliqué, part de chunks de la mauvaise société). Bootstrap apparié, 10 000 tirages.

## Résultats

| Config | Hit@10 | Recall@10 | Hit@20 | MRR@20 | nDCG@10 | Mauvaise société @10 | Latence P50 (ms) |
|---|---|---|---|---|---|---|---|
| raw · sans filtre | 0.831 | 0.717 | 0.888 | **0.599** | 0.573 | 0.221 | 1.0 |
| company · sans filtre | 0.831 | 0.720 | 0.893 | 0.595 | 0.572 | 0.216 | 1.0 |
| meta · sans filtre | 0.820 | 0.714 | 0.888 | 0.580 | 0.562 | 0.208 | 1.0 |
| **llm · sans filtre** | **0.860** | **0.747** | **0.921** | 0.596 | **0.578** | 0.217 | 1.0 |
| raw · oracle | 0.876 | 0.769 | 0.949 | **0.638** | 0.610 | 0 | 0.5 |
| company · oracle | 0.882 | 0.777 | **0.955** | 0.627 | 0.608 | 0 | 0.5 |
| meta · oracle | 0.871 | 0.764 | 0.944 | 0.617 | 0.597 | 0 | 0.5 |
| **llm · oracle** | **0.904** | **0.794** | 0.944 | 0.628 | **0.611** | 0 | 0.5 |

Comparaisons clés (Δ et IC 95 %) :

| Comparaison | ΔHit@10 | ΔRecall@10 | ΔMRR@20 | ΔMauvaise société @10 |
|---|---|---|---|---|
| company − raw (sans filtre) | +0.000 [−0.017, +0.017] | +0.003 [−0.016, +0.022] | −0.003 [−0.019, +0.014] | −0.006 [−0.015, +0.004] |
| meta − raw (sans filtre) | −0.011 [−0.034, +0.011] | −0.003 [−0.027, +0.020] | −0.019 [−0.040, +0.000] | −0.013 [−0.026, −0.002] |
| llm − raw (sans filtre) | **+0.028 [+0.006, +0.056]** | **+0.030 [+0.006, +0.057]** | −0.003 [−0.027, +0.021] | −0.004 [−0.016, +0.006] |
| llm − meta (sans filtre) | **+0.039 [+0.011, +0.067]** | **+0.033 [+0.006, +0.062]** | +0.017 [−0.010, +0.044] | +0.009 [−0.004, +0.022] |
| llm − company (oracle) | **+0.022 [+0.006, +0.045]** | +0.017 [−0.008, +0.044] | +0.001 [−0.024, +0.026] | — |
| raw oracle − raw sans filtre | **+0.045 [+0.017, +0.079]** | **+0.052 [+0.026, +0.083]** | **+0.039 [+0.023, +0.057]** | −0.221 |

## Conclusions

1. **Le gain des contextes LLM ne vient pas de l'identification de l'entreprise.**
   - Ajouter seulement le nom de la société ne change rien (Δ Hit@10 = 0,000).
   - Le contexte LLM ne réduit pas la part de chunks de la mauvaise société : 21,7 % contre 22,1 %, écart non significatif.
   - Avec le filtre oracle, qui retire toute confusion entre sociétés, le contexte LLM garde un gain : +0,028 en Hit@10 contre `raw` (borne basse de l'IC à 0,000), et +0,022 contre `company` (significatif).
2. **Il ne vient pas non plus de la structure du document.**
   - Société, année, chapitre et section n'apportent rien, et dégradent même un peu le classement (MRR −0,019, à la limite de la significativité).
   - `llm` bat `meta` de +0,039 en Hit@10, ce qui est significatif.
3. **Il vient d'un enrichissement du contenu, sur peu de questions.**
   - Sans filtre, 5 questions sont gagnées et aucune n'est perdue. Avec le filtre oracle, 6 sont gagnées et 1 perdue.
   - Dans les cas gagnés, le contexte **décrit ce que contient le chunk** avec des mots qui n'y figurent pas :
     - pour bnp-06, « coefficient d'exploitation » annonce un tableau de résultats ;
     - pour u-tte-07, « résultat opérationnel net ajusté par secteur » annonce un tableau sectoriel fait de nombres ;
     - pour sch-05, « signalement des comportements non éthiques » ;
     - pour u-bnp-07, « sujets identifiés par l'analyse de double matérialité ».
   - C'est surtout utile pour les **tableaux** et les chunks pauvres en mots.
   - Un des gains, u-sch-20, est fragile : le chunk trouvé est une page d'ouverture de chapitre.
4. **Le gain est modeste et ne touche pas le classement.**
   - Hit@10 et Recall@10 gagnent environ 3 points.
   - MRR@20 et nDCG@10 ne bougent pas de façon significative : le contexte fait entrer des pages dans le top 10 sans faire monter les bonnes en tête.
5. **Le filtre par société vaut plus que le contexte.**
   - L'oracle apporte +0,045 en Hit@10 et +0,039 en MRR, quel que soit le texte indexé.
   - Environ 22 % des chunks du top 10 viennent de la mauvaise société.
   - Une vraie détection de la société dans la question pourrait rapporter plus que les contextes, mais ce n'est qu'une borne haute tant qu'elle n'est pas mesurée.
6. **Les effets s'additionnent à peu près** : `llm · oracle` donne le meilleur Hit@10 (0,904) et le meilleur Recall@10 (0,794).

## Questions ratées par les 8 configurations : ground truth à vérifier

5 questions ne sont trouvées dans le top 20 par aucune configuration. **Aucune annotation n'a été modifiée.** Sur ces 5, 4 semblent incomplètes : la réponse est dans le top 5 d'`llm · oracle`, mais sur une page absente des pages de référence.

| Id | Pages GT | Où la réponse a été trouvée (à confirmer) | Diagnostic |
|---|---|---|---|
| u-tte-01 (résultat net ajusté) | 7 | p. 56 : « résultat net ajusté (part TotalEnergies) s'est établi à 15 587 millions de dollars » | GT incomplet probable |
| u-tte-08 (dettes financières) | 455 | p. 517 : tableau « Dettes financières non courantes » (note annexe) | GT incomplet probable |
| u-tte-17 (électricité renouvelable) | 8, 15 | p. 103 : production renouvelable 31,4 TWh en 2025 ; p. 101 et 20 aussi | GT incomplet probable |
| u-sch-01 (chiffre d'affaires) | 5, 494 | p. 18-19 : « chiffre d'affaires consolidé … 40 152 millions d'euros, en croissance organique » | GT incomplet probable |
| lvmh-01 (ventes LVMH) | 320 | Rien de pertinent dans le top 5. Le montant apparaît sur 13 pages (3, 4, 84, 85, 320, 321…) | Vrai échec du retrieval, et GT incomplet |

Ces cas confirment une limite déjà vue : les chiffres phares apparaissent sur beaucoup de pages, et les annotations n'en gardent qu'une ou deux. Toutes les configurations sont donc sous-estimées, celles qui trouvent « une autre bonne page » plus que les autres.

## Limites

- **Jeu de développement** : les 178 questions ont déjà servi aux choix précédents. Il faut un jeu indépendant pour confirmer.
- **Peu de questions concernées** : le gain du contexte tient à 5 ou 6 questions. Les IC sont serrés en bas (+0,006) ; un autre jeu de questions pourrait donner un effet plus faible.
- **Variante `meta` limitée** : elle dépend d'un sommaire écrit à la main au niveau chapitre et section, sans titre de sous-section ni intitulé de tableau. Ce même sommaire avait été donné à ChatGPT, donc `llm` contient aussi la structure, mais décrite avec ses mots.
- **Oracle** : il utilise la société du ground truth. Ce n'est pas une performance atteignable telle quelle.
- **Pages de référence** : incomplètes (voir ci-dessus), et parfois larges (groupes LVMH, plages Safran).
- **BM25 uniquement** : l'effet du contexte sur la recherche dense a été mesuré à part (`bench_embed.md`). Il était neutre ou négatif sauf pour e5-large.

## Recommandations (avant l'étape 5)

1. Garder `llm` (`cac40_ctx`) pour BM25. Le gain est faible mais réel, sans perte de questions, et sans surcoût de latence.
2. Mesurer une **vraie détection de la société** dans la question, par dictionnaire de noms et de filiales ou par un LLM, en restant BM25. Le potentiel est d'environ +4,5 points de Hit@10, à confirmer car l'oracle est une borne haute.
3. Faire valider par toi les 4 compléments de pages proposés ci-dessus avant de les intégrer, dans une version séparée des annotations.
4. Construire un jeu de test indépendant (pages complètes, questions non ancrées par extrait exact) pour la validation finale.
