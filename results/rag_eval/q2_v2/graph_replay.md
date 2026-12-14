# Rejeu du graphe adaptatif depuis `q2_v2` (sans appel API)

- Générations : 200 ; champs nécessaires absents : aucun.
- Le premier passage du graphe appelle `src.rag.generate` sur le même contexte que v4 (même retrieval, même prompt, même contrôle) : la sortie v4 en cache est son premier passage, sauf `verified_claims`.

| Décision d'`evaluer` au premier passage | questions | attendu answer | attendu abstain | rejouable depuis le cache |
|---|---|---|---|---|
| fin | 125 | 125 | 0 | oui : réponse finale = sortie v4 |
| rechercher | 43 | 22 | 21 | oui pour le 1er passage (contexte : ids et pages ; textes relus dans l'index ; affirmations vérifiées gardées) ; la suite demande 1 reformulation et 1 génération |
| clarifier | 32 | 31 | 1 | non : affirmations vérifiées retirées du cache (et motif du modèle remplacé si la règle du code a décidé) ; question à régénérer |

Clarifications : 32, dont 13 décidées par la règle du code (le modèle avait répondu) et 19 demandées par le modèle. Aucune n'a conservé d'affirmation.

Appels LLM maximum pour une évaluation complète du graphe : 43 × 2 (reformulation, génération) + 32 régénérations, plus le juge ; le reste vient du cache.

## Indices de société dans la question (53 questions sans société citée, seuil 5)

| Cas | questions |
|---|---|
| non ambiguë, bon indice | 22 |
| non ambiguë, mauvais indice | 0 |
| non ambiguë, pas d'indice | 3 |
| ambiguë, un seul indice (désambiguïsée à tort si seul) | 8 |
| ambiguë, pas d'indice unique | 20 |

Mesure sur les questions de développement : le seuil n'est pas validé sur des questions indépendantes. Le graphe ne cadre la réponse que si l'indice et les affirmations vérifiées désignent la même société.
