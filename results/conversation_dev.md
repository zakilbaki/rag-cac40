# Contexte conversationnel : évaluation hors ligne (niveau 1)

Mesure sans appel LLM ni recherche, avec `eval/conversation_eval.py` (commande en fin de page). Données :
`eval/conversations_dev.jsonl`, 45 conversations écrites à partir des seules questions de développement et
figées par empreinte SHA-256 (`d08a7382…`) avant l'écriture des règles (commit 48e8fae).
- **Partie construction** (30 conversations) : elle a servi à régler les règles.
- **Tiers de contrôle** (15 conversations) : mesuré une seule fois, règles figées.

Le jeu de test indépendant (`question/`) n'a pas été utilisé.

## Protocole

Chaque conversation est rejouée tour par tour :
1. `resolve` : la règle, le repli ou la demande de précision produit la question autonome ;
2. la sortie du RAG est simulée : statut annoté du tour, sociétés des sources, aucun fait ;
3. `record` enregistre le tour.

Le client secondaire est absent. Les tours qui iraient au LLM passent donc par le repli déterministe : leur part
est *f*. Pour chaque tour de suite, on vérifie :
- le résultat attendu : une question, ou une demande de précision ;
- les sociétés de la question (ensemble exact) ;
- les périodes (ensemble exact, quand elles sont annotées) ;
- les termes attendus dans la question.

**Limite.** Les conversations et leurs annotations ont été rédigées par la même personne que les règles (Claude). Le
tiers de contrôle protège contre le réglage sur les exemples, pas contre ce biais d'auteur.

## Résultats

| Mesure | Construction | Contrôle |
|---|---|---|
| Conversations / tours / tours de suite | 30 / 119 / 89 | 15 / 61 / 46 |
| Routes des tours de suite | règles 48, autonome 15, repli 24, précision 2 | règles 28, autonome 6, repli 9, précision 3 |
| Part des tours de suite qui demanderaient le LLM (*f*) | 28,1 % | 19,6 % |
| Tours traités sans LLM (règles ou autonome) justes | 63 / 63 (100 %) | 33 / 34 (97,1 %) |
| dont sociétés exactes / périodes exactes | 100 % / 100 % | 100 % / 100 % |
| Fuites de contexte (société ou période en trop), tous tours | 0 | 0 |
| Omissions (société ou période manquante) | 2 | 0 |
| Référents ambigus : précision demandée | 2 / 2 | 3 / 3 |
| Demandes de précision injustifiées | 0 | 0 |
| Tous tours de suite justes, repli compris | 88,8 % | 87,0 % |

Par catégorie :

| Catégorie | Construction | Contrôle |
|---|---|---|
| société | 12/12 | 7/7 |
| période | 10/11 | 3/3 |
| indicateur | 12/12 | 9/9 |
| comparaison | 5/5 | 3/3 |
| précision | 5/5 | 5/5 |
| question complète sans société (D1) | 11/11 | 2/2 |
| contrôle négatif (rien à hériter) | 12/12 | 6/6 |
| ambigu | 2/2 | 3/3 |
| anaphore (LLM attendu, mesurée ici en repli) | 8/15 | 1/6 |
| référence à une réponse (LLM attendu, mesurée ici en repli) | 2/4 | 1/2 |

## Lecture

- **Règles.** Les règles résolvent sans erreur de société ni de période tous les tours qu'elles traitent, sur la
  construction comme sur le contrôle.
- **Seule erreur de règle, sur le contrôle** (c33.2) : la société est insérée juste après le mot de l'indicateur
  « investissements », au milieu d'un groupe nominal (« investissements de BNP Paribas environnementaux »). La
  société est juste, la formulation non. Elle n'est pas corrigée ici, pour ne pas régler les règles sur le
  contrôle ; voir la section 9 de `docs/context_engineering.md`.
- **Anaphores et références aux réponses** (« Comment a-t-il évolué ? », « Et celui du deuxième ? ») : elles
  demandent le LLM. En repli, la société et la période sont bien reprises, mais le référent (indicateur, segment)
  n'est pas résolu. Leur qualité avec le client secondaire reste à mesurer (niveau 3, avec ton accord).
- ***f* sous le seuil de 35 %** sur les deux parties.
- **Aucune fuite de contexte** sur les contrôles négatifs.

## Non mesuré à cette étape

- **Niveau 2** : recherche avec la question autonome contre la question annotée.
- **Niveau 3** : reformulation et compression avec le client Gemini secondaire, de bout en bout.

Les tests unitaires (`tests/test_conversation.py`) couvrent avec des clients factices :
- les conversations longues ;
- les pertes à la compression ;
- la propagation d'erreurs.

```bash
PYTHONPATH=. .venv/bin/python -m eval.conversation_eval --split construction
```
