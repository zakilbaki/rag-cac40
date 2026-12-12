# Évaluation RAG : run `pilot`

Générateur `gemini-3.5-flash-lite`, juge `gemini-3.1-flash-lite` (version de prompt v2), top 10. 10 questions. IC 95 % par bootstrap (10000 tirages, graine 0).
Annotations : référence de développement validée par l'utilisateur, **non intégralement vérifiée par un humain**.
Juge : métriques indicatives tant que la relecture humaine des jugements n'est pas faite.

## Métriques

| Métrique | Valeur |
|---|---|
| Correctness (faits) | 100% [100% ; 100%] (n = 4) |
| Correctness (questions) | 75% [25% ; 100%] (n = 4) |
| Completeness (questions A, abstention = 0) | 12% [2% ; 56%] (n = 6) |
| Completeness (questions répondues) | 43% [14% ; 100%] (n = 4) |
| Faithfulness | 100% [100% ; 100%] (n = 4) |
| Affirmations rejetées par le code | 22% |
| Answer Relevancy | 75% [50% ; 100%] (n = 4) |
| Citation Recall | 100% [100% ; 100%] (n = 4) |
| Citation Precision | 78% [40% ; 100%] (n = 4) |
| Affirmations supplémentaires fausses / non vérifiables | 0 / 0 |
| Abstention Recall (U) | 100% [100% ; 100%] (n = 2) |
| Abstention Precision | 50% [0% ; 100%] (n = 4) |
| Réponses inventées sur U | 0 |
| Abstentions sur A / partial sur A | 2 / 2 |
| Clarifications justifiées / non justifiées / mauvaise société | 2 / 0 / 0 |
| page_hit@10 / page_recall@10 (A) | 75% / 58% |
| Faits requis présents dans le contexte (juge) | 67% |
| Latence totale P50 / P95 (hors attente du limiteur, hors 1re question) | 3 339 / 4 223 ms |
| Recherche P50 / P95 | 2 506 / 2 597 ms |
| LLM P50 / P95 | 821 / 1 724 ms |
| Tokens génération (entrée / sortie, total) | 55 742 / 1 918 |
| Tokens juge (entrée / sortie, total) | 65 782 / 3 790 |
| Verdicts oubliés par le juge | 0 |
| Diagnostic : valeur présente dans la réponse mais fait non correct selon le juge | 0 sur 3 |

## Cas incertain

- **u-bnp-20** : statut `abstain`. Abstention Recall selon l'annotation : 100% ; si la question était jugée ambiguë (clarification acceptée) : 100%. Aucune autre métrique n'en dépend (question sans réponse).

## Détail par question

| id | attendu | statut | faits corrects / faux / absents | suppl. fausses | requis dans le contexte | fidélité | catégorie |
|---|---|---|---|---|---|---|---|
| tte-05 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 1/1 | succès |
| lvmh-16 | answer | answer | 1 / 0 / 0 | 0 | 1/1 | 2/2 | succès |
| u-sch-11 | answer | clarify | 0 / 0 / 4 | 0 | 4/4 | — | clarification justifiée |
| u-saf-06 | answer | abstain | 0 / 0 / 12 | 0 | 4/12 | — | retrieval : preuve partielle |
| u-lvmh-18 | answer | partial | 0 / 0 / 2 | 0 | 2/2 | 4/4 | génération : omission ou abstention à tort |
| u-bnp-17 | answer | partial | 1 / 0 / 2 | 0 | 1/3 | 3/3 | échec aussi avec l'oracle : génération ou annotation à revoir |
| u-saf-20 | answer | abstain | 0 / 0 / 6 | 0 | 6/6 | — | génération : omission ou abstention à tort |
| u-tte-02 | answer | clarify | 0 / 0 / 1 | 0 | 1/1 | — | clarification justifiée |
| bnp-18 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |
| u-bnp-20 | abstain | abstain | 0 / 0 / 0 | 0 | 0/0 | — | abstention correcte |

## Oracle (chunks de référence)

| id | rôle | contexte complet (chiffres) | contexte complet (juge) | statut oracle | réussite oracle |
|---|---|---|---|---|---|
| u-saf-06 | échec | oui | oui | answer | oui |
| u-lvmh-18 | échec | oui | oui | answer | oui |
| u-bnp-17 | échec | oui | oui | partial | non |
| u-saf-20 | échec | oui | oui | abstain | non |
| lvmh-16 | témoin | oui | oui | answer | oui |
| tte-05 | témoin | oui | oui | answer | oui |

## Réponses et jugements

### tte-05 : Quel objectif d'événements Tier 1 et Tier 2 TotalEnergies s'est-il fixé pour 2025 ?

Statut `answer`. Pour 2025, TotalEnergies s'est fixé comme objectif d'avoir un nombre d'événements Tier 1 et Tier 2 inférieur à 40.

- tte-05#1 : **correct**, dans le contexte : oui. L'assistant indique correctement l'objectif d'un nombre d'événements Tier 1 et Tier 2 inférieur à 40 pour l'année 2025.

### lvmh-16 : Quelle est la surface totale des magasins du Bon Marché ?

Statut `answer`. La surface totale des magasins du Bon Marché est d'environ 77 400 m².

- lvmh-16#1 : **correct**, dans le contexte : oui. La réponse indique correctement la surface totale des magasins du Bon Marché telle que mentionnée dans les extraits.
- supplémentaire **correct** : Le Bon Marché est propriétaire de ses magasins

### u-sch-11 : De combien les charges de restructuration ont-elles augmenté entre 2024 et 2025, en valeur absolue et en pourcentage ?

Statut `clarify`. La question ne précise pas l'entreprise ; la réponse ne porterait que sur Schneider Electric. De quelle entreprise parlez-vous ?

- u-sch-11#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-11#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-11#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-sch-11#4 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### u-saf-06 : Quels sont les chiffres d'affaires et les résultats opérationnels courants ajustés des trois divisions de Safran en 2024 et en 2025 ?

Statut `abstain`. Les extraits fournis ne contiennent pas le détail du chiffre d'affaires et du résultat opérationnel courant ajusté pour chacune des trois divisions de Safran en 2024 et 2025.

- u-saf-06#1 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.
- u-saf-06#2 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.
- u-saf-06#3 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.
- u-saf-06#4 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.
- u-saf-06#5 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir les informations alors qu'elles étaient présentes dans l'extrait S2.
- u-saf-06#6 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir les informations alors qu'elles étaient présentes dans l'extrait S2.
- u-saf-06#7 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir les informations alors qu'elles étaient présentes dans l'extrait S2.
- u-saf-06#8 : **absent**, dans le contexte : oui. L'assistant a déclaré ne pas avoir les informations alors qu'elles étaient présentes dans l'extrait S2.
- u-saf-06#9 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.
- u-saf-06#10 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.
- u-saf-06#11 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.
- u-saf-06#12 : **absent**, dans le contexte : non. L'assistant a déclaré ne pas avoir les informations et n'a fourni aucun chiffre.

### u-lvmh-18 : Quel est le chiffre d'affaires par salarié des activités Mode et Maroquinerie et Distribution sélective en 2025, en utilisant les effectifs au 31 décembre ?

Statut `partial`. Le chiffre d'affaires 2025 de l'activité Mode et Maroquinerie est de 37 770 millions d'euros. L'effectif au 31 décembre 2025 de l'activité Mode et Maroquinerie est de 72 795 salariés. Le chiffre d'affaires 2025 de l'activité Distribution sélective est de 18 348 millions d'euros. L'effectif au 31 décembre 2025 de l'activité Distribution sélective est de 59 416 salariés.

- u-lvmh-18#1 : **absent**, dans le contexte : oui. L'assistant a fourni les données brutes (CA et effectifs) mais n'a pas effectué le calcul du chiffre d'affaires par salarié demandé.
- u-lvmh-18#2 : **absent**, dans le contexte : oui. L'assistant a fourni les données brutes (CA et effectifs) mais n'a pas effectué le calcul du chiffre d'affaires par salarié demandé.
- supplémentaire **correct** : Le chiffre d'affaires 2025 de l'activité Mode et Maroquinerie est de 37 770 millions d'euros.
- supplémentaire **correct** : L'effectif au 31 décembre 2025 de l'activité Mode et Maroquinerie est de 72 795 salariés.
- supplémentaire **correct** : Le chiffre d'affaires 2025 de l'activité Distribution sélective est de 18 348 millions d'euros.
- supplémentaire **correct** : L'effectif au 31 décembre 2025 de l'activité Distribution sélective est de 59 416 salariés.

### u-bnp-17 : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?

Statut `partial`. Pour BNP Paribas en 2025, le résultat net part du Groupe est de 12 225 millions d'euros. Le résultat net consolidé total et le résultat net des comptes sociaux de BNP Paribas SA ne sont pas fournis dans les extraits.

- u-bnp-17#1 : **absent**, dans le contexte : non. L'assistant indique explicitement que le résultat net consolidé total n'est pas fourni.
- u-bnp-17#2 : **correct**, dans le contexte : oui. L'assistant donne la valeur exacte de 12 225 millions d'euros pour le résultat net part du Groupe.
- u-bnp-17#3 : **absent**, dans le contexte : non. L'assistant indique explicitement que le résultat net des comptes sociaux n'est pas fourni.

### u-saf-20 : Comment expliquer que les émissions absolues liées à l'utilisation des produits vendus aient augmenté entre 2024 et 2025 alors que leur intensité carbone a diminué sur la même période ?

Statut `abstain`. Les extraits fournis ne contiennent pas d'explication sur la raison pour laquelle les émissions absolues liées à l'utilisation des produits vendus auraient augmenté entre 2024 et 2025 malgré une diminution de leur intensité carbone.

- u-saf-20#1 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas mentionné les valeurs.
- u-saf-20#2 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas mentionné les valeurs.
- u-saf-20#3 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas mentionné les valeurs.
- u-saf-20#4 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas mentionné les valeurs.
- u-saf-20#5 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas mentionné les valeurs.
- u-saf-20#6 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas mentionné les valeurs.
- u-saf-20#7 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas expliqué la hausse des émissions.
- u-saf-20#8 : **absent**, dans le contexte : oui. L'assistant a déclaré une abstention et n'a pas expliqué la hausse des émissions.

### u-tte-02 : Quel est le montant du dividende par action proposé au titre de l’exercice 2025 ?

Statut `clarify`. De quelle entreprise souhaitez-vous connaître le montant du dividende par action proposé au titre de l'exercice 2025 ?

- u-tte-02#1 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-tte-02#2 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.
- u-tte-02#3 : **absent**, dans le contexte : oui. L'assistant n'a pas répondu à la question.

### bnp-18 : Combien de distributeurs automatiques BNP Paribas compte-t-il au Japon ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information concernant le nombre de distributeurs automatiques que BNP Paribas possède au Japon.


### u-bnp-20 : Quel pourcentage de votes favorables a été obtenu lors du vote sur le dividende 2025 à l'Assemblée générale du 12 mai 2026 ?

Statut `abstain`. Les extraits fournis ne contiennent aucune information sur le pourcentage de votes favorables obtenu lors du vote sur le dividende 2025 à l'Assemblée générale (ils mentionnent seulement que l'Assemblée générale du 12 mai 2026 doit se prononcer sur le dividende pour BNP Paribas).


