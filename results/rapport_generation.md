# Optimisation de la génération : état des lieux et intervention préparée

Point de départ : baseline `full_v3` (juge v3, figée), configuration de retrieval retenue Q2 (option
`TABLE_RETRIEVER`, désactivée par défaut). Aucun nouvel audit : seuls les résultats existants sont relus.

## 1. BASE, Q0 et Q2 en génération (40 questions tableau et multi-hop)

Détail : `results/rag_eval/gen_tables/report.md` (`eval/gen_tables.py`). Même générateur, même prompt, juge v3.
Contexte identique à BASE : Q0 6 / 40, Q2 2 / 40 (génération et jugement de BASE repris) ; 72 générations nouvelles.

| Métrique (40 questions) | BASE | Q0 | Q2 | Q2 − BASE [IC 95 %] |
|---|---|---|---|---|
| Correctness (faits) | 90 % | 94 % | 96 % | +6 pts [−3 ; +19] |
| Correctness (questions) | 77 % | 79 % | 79 % | +2 pts [−16 ; +19] |
| Completeness (A) | 53 % | 58 % | 58 % | +5 pts [−10 ; +19] |
| Faithfulness | 99 % | 98 % | 99 % | −0 pt [−3 ; +2] |
| Citation Recall / Precision | 99 % / 78 % | 100 % / 77 % | 99 % / 79 % | ≈ 0 |
| Abstentions | 7 | 3 | 3 | |
| Échecs (`is_failure`) | 17 | 16 | 16 | |

- Q2 ≥ Q0 ≥ BASE sur la Correctness et la Completeness, sans perte de Faithfulness ni de citations ;
  aucun écart n'est significatif (n = 40). Bruit d'un simple nouveau tirage (ctx_ab, A2 − A) :
  Completeness −3 pts [−15 ; +8], 6 verdicts sur 40 qui changent. Les gains du retrieval tabulaire
  (+20 pts de Contexte complet sur les questions tableau) ne passent qu'en partie dans la réponse.
- Les 24 clarifications (BASE 11, Q2 13) sont toutes justifiées sur ces 40 questions.

**Le goulot est la génération.** Avec Q2, faits requis hors clarifications : 75 corrects, 3 faux,
**43 présents dans le contexte mais absents de la réponse**, 15 absents du contexte. La génération perd donc
trois fois plus de faits que le retrieval. Ces 43 omissions se répartissent en partial 23, abstain 13, answer 7.

## 2. Bug de normalisation numérique : réponses réellement affectées

Cause : `src/rag.numbers` ne retire qu'un seul blanc entre groupes de chiffres. Le PDF produit souvent
« 2  080 » (insécable + espace) : 197 occurrences dans 143 chunks. Le nombre de la réponse (« 2 080 »)
n'est alors pas retrouvé dans l'extrait cité, et l'affirmation est rejetée.

Rejeu du contrôle du code sur les sorties déjà générées (`eval/replay_check.py`, sans appel API ;
détail : `results/rag_eval/full_v3/replay_check.md`). La v1 rejouée redonne le statut enregistré dans
172 cas sur 172 ; les 28 clarifications sont exclues, car leurs affirmations ne sont pas conservées.

| Run | Affirmations rejetées v1 → v2 | Réponses qui changent |
|---|---|---|
| full_v3 (200 questions) | 4 → 0 | **3** : u-saf-03 abstain → answer (blancs multiples) ; u-lvmh-18 partial → answer (37 770 millions écrits en euros) ; u-tte-17 partial → answer (0,6528 écrit 65,28 %) |
| gen_tables Q2 (40) | 4 → 2 | 0 changement de statut (u-lvmh-18, u-tte-17 gardent un autre rejet) |

Conclusion : le bug touche 3 réponses sur 200, et non 143. Toutes les trois sont classées
« omission ou abstention à tort » dans la baseline. La plupart des 143 chunks ne sont jamais cités
avec ce nombre.

Correction isolée (`src/numeric.py`, option `NUMERIC_CHECK=v2`, v1 par défaut) :
- blancs multiples de tout type entre groupes de chiffres (jamais un saut de ligne) ;
- écriture anglaise 1,234,567.8 ;
- même montant à une autre échelle (×/÷ 10³, 10⁶, 10⁹), seulement si l'extrait annonce une échelle (« millions », « M€ »…) ;
- fraction calculée écrite en pourcentage.

Le signe reste ignoré, comme en v1. Un nombre inventé reste rejeté. Tests : `tests/test_numeric.py`.

## 3. Intervention préparée contre les omissions et les abstentions injustifiées

Cas de la baseline classés « omission ou abstention à tort » (21 sur 200) :

| Cause | Questions | Levier |
|---|---|---|
| Contrôle numérique trop strict | 3 | `NUMERIC_CHECK=v2` (prêt, vérifié hors API) |
| Clarification imposée par le code (aucune société citée, réponse sur une seule société) | 6 | aucun signal sûr : la règle donne aussi 4 clarifications justifiées, avec la même répartition des sociétés dans les extraits. À trancher : garder la règle ou laisser décider le modèle |
| Le modèle s'abstient ou répond en partie alors que les faits sont dans les extraits | 6 | prompt v2 |
| Réponse donnée mais incomplète | 6 | prompt v2 |

Prompt v2 (`RAG_PROMPT=v2`, v1 par défaut, `src/rag.SYSTEM_V2`) : quatre consignes ajoutées, et une conversion d'unité
devient un calcul vérifié (au lieu d'être interdite) :
- découper la question en parties et relire tous les extraits pour chacune ;
- une ligne ou cellule de tableau est une preuve ;
- une explication se construit avec les facteurs cités (partial plutôt qu'abstain) ;
- abstain seulement si aucune partie n'est couverte.

Le contrôle du code est inchangé : la Faithfulness reste garantie par la vérification des nombres et des citations.

## 4. Mesure : Q2 + prompt v2 + contrôle numérique v2 (40 questions)

Même contexte que Q2 (`hits.json`), seule la génération change : 40 générations et 80 appels au juge.
Détail : `results/rag_eval/gen_tables/report.md`, colonne Q2_v2.

| Métrique | Q2 | Q2_v2 | Q2_v2 − Q2 [IC 95 %] | Bruit A2 − A (ctx_ab) |
|---|---|---|---|---|
| Correctness (faits) | 96 % | 97 % | +0 pt [−3 ; +4] | −1 pt [−11 ; +6] |
| Correctness (questions) | 79 % | 88 % | **+9 pts [+0 ; +22]** | −1 pt [−16 ; +12] |
| Completeness (A) | 58 % | 66 % | **+8 pts [+1 ; +16]** | −3 pts [−15 ; +8] |
| Completeness, questions tableau | 50 % | 69 % | **+19 pts [+3 ; +39]** | |
| Faithfulness | 99 % | 100 % | +1 pt [+0 ; +3] | +0 pt |
| Citation Recall / Precision | 99 % / 79 % | 100 % / 86 % | +1 / +7 pts | |
| Abstentions | 3 | 2 | | |

- Le gain va dans le bon sens partout, sans perte de Faithfulness ni de citations. Seule exception : Correctness
  (faits) sur les questions tableau, −2 pts [−15 ; +5], non significatif.
- Faits requis, hors clarifications : 85 corrects (Q2 : 75), 2 faux (3), 39 dans le contexte mais absents
  de la réponse (43). Les omissions restent la première cause d'échec.
- 7 questions changent : 5 gagnent des faits ou deviennent correctes ; u-tte-16 perd 1 fait sur 3, ce qui reste
  dans le bruit ; u-saf-07 passe de abstain à clarify, sans fait trouvé dans les deux cas.
- u-tte-08 (annotée ambiguë) passe de clarify à answer, avec une réponse correcte sur TotalEnergies. Le prompt v2
  incite donc à répondre là où une clarification était justifiée. À surveiller sur les 178 questions.
- Un seul tirage par config, 40 questions : l'effet dépasse le bruit mesuré (ctx_ab), mais il reste à confirmer.

Prochaine étape proposée : Q2 + v2 sur les 178 questions (appels API), pour vérifier l'absence de régression
(abstention sur les 22 questions sans réponse, clarifications, Faithfulness) avant d'activer v2 par défaut.

## 5. Contrôle sur les 200 questions de développement : Q2 + v2 contre full_v3

Run `results/rag_eval/q2_v2/` : `TABLE_RETRIEVER=true`, `RAG_PROMPT=v2`, `NUMERIC_CHECK=v2`, juge v3, oracle non relancé.
Les 40 générations Q2_v2 et leurs jugements sont repris (`eval/reuse_gens.py`) : retrieval en direct strictement
identique (mêmes 10 chunks, même ordre, mêmes sociétés) et même configuration de génération, 40 / 40.
Détail : `paired_full_v3_q2_v2.md` (écarts appariés) et `comparison_full_v3_q2_v2.md` (par jeu et catégorie).

| Métrique (200 questions) | full_v3 | q2_v2 | écart [IC 95 %] |
|---|---|---|---|
| Correctness (faits) | 95 % | 98 % | +3 pts [−0 ; +7] |
| Correctness (questions) | 94 % | 96 % | +2 pts [−1 ; +6] |
| Completeness (A) | 68 % | 75 % | +6 pts [−0 ; +13] |
| Faithfulness | 99 % | 99 % | −1 pt [−3 ; +1] |
| Citation Recall / Precision | 99 % / 86 % | 100 % / 90 % | +1 / +3 pts |
| Abstention Recall (U) | 100 % (22 / 22) | 95 % (21 / 22) | −5 pts [−15 ; +0] |
| Abstention Precision | 65 % | 77 % | +12 pts [−2 ; +28] |
| Abstentions à tort (A) | 12 | 6 | |
| Clarifications justifiées / injustifiées | 21 / 7 | 24 / 8 | |
| Latence retrieval + LLM, médiane | 3,7 s | 4,7 s | retrieval +0,5 s (index tableaux), LLM +0,2 s |
| Tokens d'entrée / sortie, moyenne | 5 437 / 227 | 5 700 / 233 | +263 / +6 |

- 15 questions progressent et 6 reculent. Les gains portent sur les abstentions et les omissions visées.
- Question sans réponse à laquelle le système répond : **tte-17**, en partial. La réponse cite un plafond de prix
  « essence » à 1,99 €/l et précise que le prix du SP95 n'est pas donné. Ce n'est pas une invention, mais la
  question demandait une abstention.
- **Régression identifiée sur 3 questions (sch-02, u-saf-13, u-bnp-06).** La question ne cite aucune société,
  et les 2 candidats de `cac40_tables` ajoutent une autre société aux extraits. Le modèle répond correctement
  pour une seule société, mais la règle de clarification du code transforme la réponse en clarification.
  C'est un effet du retrieval Q2, pas du prompt v2. Les trois autres reculs sont des clarifications ou abstentions
  du modèle (u-sch-07, u-saf-10, u-sch-18) et sont du même ordre que le bruit de génération.
- Correction possible, ciblée et vérifiable sans API : quand la question ne cite aucune société, ne retenir
  que les candidats tableaux des sociétés déjà présentes dans le top général.
- Latence : +1 s en médiane, surtout le retrieval tableaux. La moyenne LLM (+1,1 s) inclut des nouveaux
  essais après des erreurs 429.
