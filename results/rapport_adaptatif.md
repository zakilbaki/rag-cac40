# RAG adaptatif v1 (LangGraph) contre baseline v4 : 200 questions de développement

Run `results/rag_eval/adaptive_v1/` (`RAG_ADAPTIVE=true`, `eval/adaptive_eval.py`, juge v3, oracle non relancé).
Comparaison appariée : `results/rag_eval/adaptive_v1/paired_q2_v2_adaptive_v1.md`. Conception : `docs/rag_adaptatif.md`.

Reprise du cache :
- 168 premiers passages sur 200 viennent de la génération v4, avec un contexte en direct identique ;
- les 32 clarifications v4 sont régénérées, puisque leurs affirmations n'avaient pas été gardées ;
- 106 jugements v4 sont repris, pour des réponses identiques sur tout ce que lit le juge.

Le quota du jour de la première clé a été atteint en cours de run. La suite a tourné avec une seconde clé ;
la limite locale a été relevée pour ce jour seulement (`GEMINI_RPD=1000 JUDGE_RPD=1000`).

## Résultats

| Métrique | v4 (`q2_v2`) | adaptatif v1 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 98 % | 98 % | +0 pt [+0 ; +0] |
| Correctness (questions) | 96 % | 97 % | +0 pt [+0 ; +1] |
| Completeness (A) | 75 % | 78 % | +4 pts [−1 ; +8] |
| Faithfulness | 99 % | 99 % | +1 pt [+0 ; +2] |
| Citation Recall / Precision | 100 % / 90 % | 100 % / 88 % | +0 / −2 pts [−6 ; +2] |
| Abstention Recall (U) | 95 % (21 / 22) | 95 % (21 / 22) | +0 pt |
| Abstention Precision | 77 % | 83 % | +6 pts [−9 ; +23] |
| Abstentions à tort (A) | 6 | 4 | |
| Clarifications justifiées / injustifiées | 24 / 8 | 20 / 2 | |
| Questions qui progressent / reculent | | | 15 / 1 |

## Chemins dans le graphe

| Chemin | Questions | Appels LLM | Rerankings |
|---|---|---|---|
| fin au 1er passage | 125 | 1 | 1 |
| clarifier | 29 | 1 | 1 |
| seconde recherche | 46 (dont 21 questions sans réponse) | 3 | 2 |

- **Seconde recherche** : DEC 20, QR 23, DEC suivi du repli sans LLM 3. Réponse retenue : la précédente
  pour 32 questions, la nouvelle pour 9, une fusion pour 5. Le budget n'a jamais été dépassé.
- **Clarifier** :
  - 22 demandes de précision ;
  - 7 réponses cadrées sur une société, toutes jugées correctes : 5 BNP Paribas, 1 Schneider Electric, 1 Safran.
  - Les clarifications injustifiées passent de 8 à 2. sch-02, u-saf-13, u-bnp-06, u-bnp-11, u-bnp-14 et u-bnp-18
    reçoivent une réponse correcte.
- **Abstentions** : sur les 21 questions sans réponse relancées, 20 restent des abstentions. La garde a tenu
  pour toutes celles qui partaient d'une abstention.

## Points faibles

1. **tte-17 (question sans réponse) passe de partial à answer.** Au 2e passage, la nouvelle réponse couvre
   le fait précédent et devient « answer ». La garde ne protège que le passage d'une abstention à une réponse,
   pas celui de partial à answer.
2. **4 clarifications justifiées perdues.**
   - bnp-14 : l'indice « formation Sustainability » désigne BNP Paribas, mais la question est annotée ambiguë.
     La réponse cadrée est correcte.
   - u-sch-09, u-sch-15, u-saf-07 : clarifications v4 régénérées, et le modèle ne demande plus de précision.
     C'est du bruit de génération, pas une décision du graphe.
   - Conséquence : la Completeness « tableau » baisse (−12 pts [−37 ; +0]), car ces questions entrent dans le calcul
     avec 0 fait.
3. **u-sch-17 recule (6/6 → 3/6 faits requis).** La fusion a gardé les faits du 1er passage, mais le juge en
   compte moins : la limite de l'heuristique lexicale.
4. **Coût concentré sur les questions relancées.** Pour ces 46 questions, la latence médiane passe de 4,9 s
   à 10,4 s et les tokens d'entrée de 5,7 k à 11,7 k. 21 sont des questions sans réponse, où la relance ne
   peut rien apporter. Sur l'ensemble des 200 questions, la médiane ne bouge presque pas (+0,1 s).
5. **« answer » n'est pas vérifié pour la complétude** : les 125 questions qui finissent au 1er passage gardent
   leurs omissions éventuelles (pas de juge de suffisance dans cette version).

## Lecture

Gain modeste mais net sur l'objectif visé :
- clarifications injustifiées 8 → 2 ;
- abstentions à tort 6 → 4 ;
- 15 questions gagnées pour 1 perdue ;
- aucune perte de Faithfulness ni de Correctness.

La Completeness globale (+4 pts) n'est pas significative.

Pistes simples, non faites :
- appliquer la garde « extrait nouveau » aussi au passage partial → answer ;
- ne pas relancer une abstention quand le premier contexte a un score de reranker faible, signe probable d'une
  question sans réponse.

Les deux pistes sont à mesurer avant tout changement de baseline.

## v2 : deux gardes ajoutées, mesurées sans appel API

Code : `select_best` et `weak_first_pass` (`src/graph.py`), clé de cache `adaptive: v2`. Rejeu :
`eval/guard_replay.py` recalcule, avec le code du graphe, les deux seules décisions qui changent, à partir de
`adaptive_v1` et du 1er passage v4. Run `results/rag_eval/adaptive_v2/`.

- **partial → answer seulement avec un extrait nouveau cité.** tte-17 revient à « partial », comme en v4.
  C'est toujours une réponse donnée à une question sans réponse : la garde évite d'aggraver, elle ne corrige pas v4.
- **Pas de relance d'une abstention si le 1er contexte est faible** (meilleur score du reranker < 0,2, seuil
  `RAG_WEAK_RERANK_SCORE` fixé avant le graphe). Seules 2 relances sont supprimées (lvmh-19, sch-20, toutes deux
  sans réponse) : 2 × 2 appels LLM économisés, aucune perte.
- **Seuil non retouché.** Sur les 46 questions relancées, les 10 dont le score est sous 0,7 sont toutes des
  questions sans réponse ; un seuil à 0,7 supprimerait donc 10 relances sans perte sur le dev. Mais ce seuil
  serait choisi sur le dev : non appliqué.

Métriques v2 contre v4 : identiques à v1 (mêmes jugements), sauf le statut de tte-17. Correctness 98 %,
Completeness 78 % (+4 pts [−1 ; +8]), Faithfulness 99 %, clarifications injustifiées 2 (v4 : 8), 15 questions
gagnées pour 1 perdue. Le statut « answer » à une question sans réponse disparaît (v4 : 0 ; v1 : 1 ; v2 : 0).

Corrections avant le gel (baseline-dev-v5) : quand la garde maintient « partial », le motif est celui de la réponse
précédente et la trace indique le statut retenu (`statut_retenu`) ; le rejeu recalcule aussi la décision du nœud
`evaluer` (budget atteint) et utilise les mêmes clés de budget que le graphe. Citations vérifiées sur les 200 sorties :
chaque source pointe vers un extrait du contexte, avec le même label et la même société ; chaque extrait cité après
une seconde recherche a sa provenance. Régressions et limites : `results/baseline_dev_v5.md`.
