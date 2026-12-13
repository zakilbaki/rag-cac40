# Accord inter-LLM sur les 30 jugements de la fiche de relecture

**Statut : mesure d'accord entre deux LLM (juge Gemini `gemini-3.1-flash-lite`, prompt v2, contre une seconde évaluation par Claude). Ce n'est pas une validation humaine.** La relecture humaine de `judge_review.md` reste à faire.

Fichiers :
- [`claude_verdicts.jsonl`](claude_verdicts.jsonl) : les verdicts de la seconde évaluation, avec une note de preuve par question ;
- [`disagreements.md`](disagreements.md) : chaque désaccord et chaque cas incertain (verdict Gemini, verdict Claude, preuve, justification) ;
- [`agreement.json`](agreement.json) : les taux, la matrice de confusion et les métriques de l'échantillon ;
- code : `eval/inter_llm_agreement.py` (`python -m eval.inter_llm_agreement --run full`). Aucun appel API.

## Méthode

1. **Vue aveugle.** Pour chaque question, j'ai lu la question, la réponse et ses citations, les 10 chunks transmis, les faits de référence et les extraits des pages de preuve. Les verdicts de Gemini n'y figuraient pas. J'ai repris le découpage en énoncés de Gemini, sans ses verdicts, pour comparer unité par unité. J'ai vérifié les chunks complets quand c'était nécessaire.
2. **Unités.** Correctness : chaque fait (correct / incorrect / absent). Faithfulness : chaque énoncé. Citation Recall : chaque affirmation. Citation Precision : chaque citation, selon la définition ALCE du protocole (une citation est utile si elle prouve seule l'affirmation, ou si la retirer rend la preuve incomplète).
3. **Comparaison.** J'ai comparé mes verdicts au verdict effectif de Gemini, celui que les métriques utilisent : sans réponse, un fait est absent ; un fait oublié par le juge est compté absent. Les cas où je suis « incertain » sont exclus du taux et listés à part.

**Limite d'ancrage à signaler.** Au tour précédent, j'avais vu les justifications « incorrect » de Gemini pour 5 des questions tirées : bnp-02, u-sch-19, u-saf-16, u-lvmh-14 et u-lvmh-20. Pour ces 5 questions, l'évaluation n'est donc pas totalement aveugle. Sur 3 d'entre elles, mon verdict contredit pourtant Gemini, preuves à l'appui.

## Taux d'accord

| Métrique | Accord | Unités comparées | Incertains |
|---|---|---|---|
| Correctness (tous les faits) | **90 %** | 103 | 1 |
| Correctness (questions répondues seulement : verdicts réellement posés par le juge) | **86 %** | 73 | 1 |
| Faithfulness | **95 %** | 55 | 5 |
| Citation Recall | **94 %** | 49 | 5 |
| Citation Precision | **90 %** | 69 | 0 |

Le 90 % de la Correctness est gonflé par les abstentions et les clarifications, où tous les faits sont absents par règle. Le chiffre utile est **86 %**, sur les questions répondues.

Matrice de confusion de la Correctness (Gemini → Claude) :

| | Claude correct | Claude incorrect | Claude absent |
|---|---|---|---|
| **Gemini correct** | 37 | 0 | 3 |
| **Gemini incorrect** | 3 | 3 | 3 |
| **Gemini absent** | 1 | 0 | 53 |

Sur les 9 faits que Gemini juge « incorrects », je n'en confirme que 3 : bnp-02#1, u-lvmh-20#7 et u-lvmh-20#9.

## Effet sur les métriques de l'échantillon

| Métrique (30 questions) | Gemini | Claude |
|---|---|---|
| Correctness (faits) | 82 % | 93 % |
| Correctness (questions répondues, 19) | 13 / 19 | 16 / 19 |
| Faithfulness | 100 % | 95 % |
| Citation Recall | 100 % | 94 % |
| Citation Precision | 90 % | 100 % |

## Biais systématiques du juge

1. **Omission jugée fausse.** Gemini met « incorrect » sur des faits que la réponse ne donne pas : u-lvmh-20#8, u-lvmh-14#5, et u-saf-16#6, où la réponse dit « non précisé » alors que les chunks disent « inauguré ». Le prompt dit pourtant « absent si la réponse ne le mentionne pas ». Effet : Correctness sous-estimée. Le même biais apparaissait déjà dans environ 5 des 14 « incorrect » du run complet.
2. **Période jugée trop strictement.** u-sch-19#4 à #6 : Gemini refuse « 2026-2030 », alors que le DEU emploie lui-même cette formulation (p18 : « ambitions à moyen terme pour 2026–2030 ») ; p25 écrit « TCAC 2025-2030 », soit les mêmes années de croissance. C'est surtout une limite de l'annotation, qui ne donne qu'une formulation de la période.
3. **Chiffre vérifié, sens non vérifié.** u-lvmh-20 : le chunk S6 est le tableau du cognac (Hennessy : 48,7 / 53,7 / 47,9 %), sans libellé de produit, et la réponse l'attribue au champagne. Gemini valide les faits Hennessy #10 et #12 (« valeur correctement citée ») et juge les énoncés « prouvés » en Faithfulness et en citations. Il ne relève pas non plus les deux affirmations fausses (parts « champagne » France et export). C'est la seule réponse de l'échantillon où Faithfulness et Citation Recall sont fausses. La règle « bon périmètre » du prompt n'a pas été appliquée.
4. **Citation redondante jugée inutile.** Les 7 désaccords de Citation Precision vont tous dans le même sens : la 2e ou la 3e citation d'une affirmation est jugée inutile alors qu'elle prouve seule l'affirmation (bnp-05 S3 et S5, u-bnp-17 S5 et S7, u-tte-04 S7, u-tte-17 S3 et S6). Cela contredit la définition du protocole. Effet : Citation Precision sous-estimée (90 % au lieu de 100 % sur l'échantillon ; 85 % sur le run complet).
5. **Verdict oublié.** u-saf-17#6, fait optionnel, est juste dans la réponse. Le run complet compte 22 verdicts oubliés, tous sur des faits optionnels.
6. **Lecture des chunks à la place de la réponse.** u-sch-07#2 : Gemini juge « correct » un fait (« solutions adaptées aux spécificités locales ») qui est dans le chunk S2, mais pas dans la réponse.

Bilan : sur les faits, le juge est **trop sévère** (biais 1 et 2). Sur le sens des chiffres, il est **trop indulgent** (biais 3 et 6). Les deux erreurs se compensent en partie dans la Correctness, mais pas dans la Faithfulness ni dans les citations. Les métriques jugées publiées restent donc **indicatives**.

## Cas incertains (exclus du taux)

- **u-saf-10, énoncés et affirmations 1 à 5** : le chunk S8 n'a pas les en-têtes de colonnes. L'attribution des valeurs à 2018, 2024 et 2025 ne se déduit que des chunks voisins. Les valeurs sont justes au regard du PDF.
- **u-sch-19#3** : le fait n'est pas atomique (notation A et gestion active du portefeuille) ; la réponse ne donne que la première moitié.
- **u-tte-18, affirmation « 7,5 G$ »** : Gemini la juge fausse, alors que le DEU écrit lui-même « un programme de rachats d'actions de 7.5 G$ a été mené » (p291, p424). Le montant en vue d'annulation est 7,10 G$, et la réponse le donne aussi. Faux ou acceptable : je ne tranche pas.

## Corrections proposées (non appliquées)

Seules les erreurs répétées ou graves les justifient :

1. **Prompt « facts »** : écrire explicitement « un fait que la réponse ne donne pas, ou dont elle dit qu'il n'est pas fourni, est absent, même s'il figure dans les extraits ; incorrect seulement si la réponse affirme une valeur ou un sens faux ». Justification : biais 1, répété.
2. **Prompt « faith »** : écrire « une citation qui prouve seule l'affirmation est utile, même si une autre citation la prouve aussi ». Justification : biais 4, 7 cas sur 7 dans le même sens, contraire à la définition.
3. **Prompts « facts » et « faith »** : écrire « une valeur exacte attribuée à un autre produit, entité ou indicateur n'est ni correcte ni prouvée ». Justification : biais 3. Un seul cas, mais il touche trois métriques.
4. **Annotation u-sch-19#4 à #6** : accepter « 2026-2030 » comme formulation équivalente de la période. C'est une correction d'annotation : elle demande ton accord.

Appliquer 1 à 3 changerait la version du prompt du juge : environ 200 appels juge pour tout rejuger, générations en cache. Aucune correction n'est proposée pour le reste : les cas sont isolés ou incertains.

## Hors juge

u-saf-03 : la bonne valeur (2 080 M€) était dans le chunk S5, mais le générateur a cité S1. Le contrôle du code a donc rejeté l'affirmation et forcé une abstention. C'est une erreur de citation du générateur, pas du juge.
