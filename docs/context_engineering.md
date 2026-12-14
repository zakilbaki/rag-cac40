# Context engineering : conversations multi-tours

Statut :
- **proposition**, en attente de validation ; aucun code écrit ;
- aucun appel d'API ni nouvelle expérimentation pour la rédiger ; les chiffres cités viennent de mesures déjà
  enregistrées dans `results/` ;
- le jeu de test indépendant (`question/`) n'a servi à rien ici et ne servira pas au développement.

## 0. En bref

- **Un contextualiseur en amont du RAG.** Il transforme le message de l'utilisateur en **question autonome**.
  v4 et v5 reçoivent cette question comme aujourd'hui. Le graphe, les prompts, le retrieval et les seuils ne
  changent pas.
- **Approche hybride.** Des règles déterministes et un état structuré traitent les suites fréquentes :
  - changement de société ;
  - changement de période ;
  - changement d'indicateur ;
  - réponse à une demande de précision.

  Le LLM n'est appelé, une fois au plus, que pour une référence que les règles ne savent pas résoudre. Si le
  référent est ambigu, on demande une précision sans appeler le RAG.
- **Pas d'historique dans la génération.** Les anciennes réponses ne sont jamais des preuves : chaque tour refait
  la recherche et la vérification des citations.
- **Pas de réécriture en chaîne.** La question autonome est reconstruite à chaque tour à partir de la dernière
  question complète écrite par l'utilisateur et de l'état courant, pas à partir de la réécriture précédente.
- **Sans session, rien ne change.** Le paramètre `session_id` de `/ask` est optionnel. Sans lui, ou au premier tour
  d'une session, la question transmise au RAG est le message tel quel : les baselines restent identiques.

## 1. Existant

| Élément | Où | Conséquence pour le multi-tours |
|---|---|---|
| API sans état | `src/api.py` : `/ask` (question de 3 à 1 000 caractères, `mode`, `include_excerpts`, `include_trace`) ; `Backend.answer(question, mode)` | Aucune notion de session. Un point d'entrée unique, à envelopper sans le modifier. |
| Interface | `ui/app.py` : historique dans la session du navigateur | Un seul cas multi-tours aujourd'hui : après une demande de précision, l'interface compose une question complète (`compose_question`) et l'envoie seule. |
| Sociétés | `src/companies.py` : `detect_companies`, alias sans LLM | Réutilisable tel quel pour l'état. La recherche filtre sur les sociétés **détectées dans le texte de la question** : la question autonome doit donc nommer la société. |
| Indices de société | `src/cues.py` : termes propres à un seul document | Utiles pour relier « moteurs LEAP » à Safran sans société citée. |
| Analyse v5 | `src/graph.py`, nœud `analyser` : sociétés et indices ; nœud `clarifier` | Une question sans société débouche sur une réponse cadrée ou une demande de précision. Aujourd'hui, « Et sa marge ? » ne peut donc pas viser la société du tour précédent, et « Et pour LVMH ? » lance une recherche sur LVMH sans indicateur. |
| Contrôle des citations | `src/rag.py`, `check` : `allowed = numbers(question)` | **Les nombres présents dans la question sont acceptés sans citation.** Un chiffre tiré d'une ancienne réponse et glissé dans la question autonome échapperait donc à la vérification. C'est le risque principal à verrouiller. |
| Réécriture de requête | `src/query_transform.py` : QR, DEC, MQ et garde-fou `check_subs` (rejette une requête qui ajoute un nombre ou une société) | Le garde-fou se réutilise. Le nœud `reformuler` (QR) dure 568 ms en médiane et 713 ms au 90e centile (44 appels, `results/rag_eval/adaptive_v2`). |
| Coûts actuels | `results/rapport_test_final.md`, `adaptive_v2` | Génération : environ 5 800 tokens d'entrée en médiane. v5 fait en moyenne 1,44 appel LLM par question sur le dev (44 relances sur 200). Latence médiane : 4,4 s (v4), 7,5 s (v5). Compteur local : 500 requêtes par jour. |
| Données de développement | `eval/rag_annotations.jsonl` (200 questions) ; `eval/questions_paraphrases.jsonl` (534 paraphrases de 178 questions du dev) | Détail ci-dessous. |

Détail des données de développement :
- 53 questions ne citent pas de société, dont 28 ambiguës qui acceptent une demande de précision ;
- 126 questions donnent une année : 2025 dans 112 cas, puis 2024, 2026 et 2030 ;
- **aucune question ne porte sur plusieurs sociétés** ;
- il n'existe aucune donnée multi-tours ;
- aucune question n'est identique à une question du jeu de test (vérifié).

## 2. Principes

1. **Baselines intactes.** `src/graph.py`, `src/rag.py`, `src/search.py`, les prompts et les seuils ne changent pas.
   Un premier tour, ou une requête sans `session_id`, transmet le message à l'identique ; un test le vérifie sur
   les 200 questions du dev.
2. **L'historique ne va jamais au générateur.** Seule la question autonome entre dans le RAG.
3. **Le message explicite prime.** Les sociétés, périodes et indicateurs écrits dans le nouveau message remplacent
   ceux de l'état. Ni une règle ni le LLM ne peuvent les retirer ou les changer : le code le vérifie.
4. **Aucun nombre venu d'une réponse.** Les nombres de la question autonome doivent figurer dans les messages de
   l'utilisateur, ou dans une période déduite par une règle (« l'année précédente » donne 2024). Les résumés de
   réponses montrés au LLM ont leurs nombres masqués.
5. **Transparence.** L'API renvoie la question autonome, la route suivie et ce qui a été repris du contexte ;
   l'interface l'affiche.
6. **Hors périmètre** : le cache et la mémoire à long terme.

## 3. Architecture proposée

```
Streamlit ── message + session_id ──> POST /ask
  API  sessions.get(session_id) ──> état
       conversation.resolve(message, état) ──> résolution
         ├─ autonome      : question = message (premier tour, question complète)
         ├─ règles        : question = question de base + emplacements de l'état
         ├─ llm           : 1 appel, garde-fous ; en cas d'échec, repli déterministe
         └─ clarification : réponse « clarify » sans appel au RAG
       graph.answer(question) ou rag.answer(question)   (inchangés)
       conversation.update(état, résolution, sortie) ──> sessions.save
```

Fichiers nouveaux :
- `src/conversation.py` : état, emplacements, règles, appel LLM, garde-fous ; fonctions pures, testables sans
  serveur ;
- `src/sessions.py` : stockage en mémoire, avec SQLite en option ;
- `eval/conversations_dev.jsonl` : conversations de développement ;
- `eval/conversation_eval.py` : mesures.

Aucune nouvelle dépendance : la persistance utilise `sqlite3` de la bibliothèque standard.

### 3.1 Sessions et isolation (point 1)

- **Identifiant.** Il est créé par le serveur (`secrets.token_urlsafe(16)`, 128 bits) et sert de secret au porteur.
  Il n'apparaît pas en clair dans les journaux, seulement sous forme d'empreinte courte.
- **Isolation.** Un état et un historique par identifiant, aucune lecture d'une autre session. Dans Streamlit,
  chaque onglet a sa propre session.
- **Un tour à la fois par session.** Un verrou par session ; une seconde requête simultanée reçoit
  `409 session_busy`. La file globale de l'API (1 calcul, 4 en attente) ne change pas.
- **Bornes.**
  - Durée de vie de 2 h sans activité (`SESSION_TTL_S`).
  - 500 sessions au plus, les plus anciennes évincées en premier.
  - 20 tours conservés par session : l'état garde les emplacements, les tours anciens sont oubliés.
- **Atomicité.** L'état n'avance que si le tour produit une réponse, quel que soit son statut. Une erreur ou un
  délai dépassé laisse l'état inchangé, et l'utilisateur peut renvoyer le même message.

### 3.2 État conversationnel structuré (point 2)

```json
{
  "companies": ["Safran"],
  "periods": ["2025"],
  "indicator": "marge opérationnelle",
  "topic": "rentabilité",
  "base_question": "Quelle est la marge opérationnelle de Safran en 2025 ?",
  "pending_clarification": null,
  "turn": 3
}
```

- **`companies`, `periods`, `indicator`** : uniquement des valeurs **écrites par l'utilisateur**, déduites par une
  règle, ou choisies en réponse à une demande de précision. Jamais tirées d'une réponse.
- **`topic`** : famille de l'indicateur (rentabilité, activité, bilan, actionnaires, climat, effectifs…), tirée du
  lexique.
- **`base_question`** : la dernière question complète écrite par l'utilisateur. Elle sert de gabarit aux règles et
  évite les réécritures en chaîne.
- **`pending_clarification`** : `{"question": …, "options": [sociétés]}` quand le dernier tour a demandé une
  précision. Les options viennent des sources du tour : ce sont des métadonnées, pas des faits.
- **Historique.** Chaque tour garde :
  - le message ;
  - la question autonome ;
  - la route suivie ;
  - le statut ;
  - les sociétés des affirmations vérifiées ;
  - un résumé de 200 caractères au plus, fait des affirmations vérifiées, nombres masqués.

**Lexique d'indicateurs.** Une quarantaine d'entrées construites à partir des questions du dev : chiffre
d'affaires, ventes, résultat net part du Groupe, résultat opérationnel courant, marge opérationnelle, EBITDA, dette
nette, cash-flow libre, capitaux propres, dividende, ROTE, CET1, PNB, coût du risque, émissions de scope 1 à 3,
effectifs… Chaque entrée a ses variantes et sa famille. Sa couverture se mesure sur le dev (part des questions où un
indicateur est reconnu).

**Périodes.**
- Années (`20\d\d`), semestres et trimestres (« premier semestre 2025 », « S1 2025 », « T4 »).
- Périodes relatives, calculées depuis la période active : « l'année précédente » ou « N-1 » donne l'année moins 1,
  « l'année suivante » l'année plus 1.
- Sans période dans le message ni dans l'état, rien n'est ajouté : le corpus porte sur 2025 et la baseline le gère
  déjà.

### 3.3 Références implicites et changements (points 3 et 4)

Pour chaque message, le code extrait ses emplacements (sociétés, périodes, indicateur) et ses marques de suite. Il
les compare ensuite à l'état.

| Changement | Détection | Effet sur l'état |
|---|---|---|
| Nouvelle société | Le message nomme une ou plusieurs sociétés | Elles remplacent les sociétés actives |
| Société ajoutée | Société nommée avec une marque de comparaison (« compare », « par rapport à », « aussi », « également », « vs ») | Union avec les sociétés actives |
| Nouvelle période | Année ou période relative dans le message | Remplace la période active |
| Nouvel indicateur | Terme du lexique dans le message | Remplace l'indicateur ; `topic` suit sa famille |
| Nouveau sujet | Question complète (indicateur présent, sans marque de suite) | Devient `base_question` ; la période n'est plus reprise |
| Remise à zéro | « nouvelle question », « autre sujet », ou « Nouvelle conversation » dans l'interface | État vidé |

Un message est **elliptique** si l'une de ces conditions est vraie :
- **marque de suite** en tête : « et », « et pour », « et chez », « et en », « même question », « idem »,
  « qu'en est-il » ;
- **reprise anaphorique** : il, elle, son, sa, ses, leur(s), celui-ci, ce chiffre, cette activité, ce segment, ce
  dernier. Un pronom d'inversion (« Safran a-t-il… ») ne compte pas quand le message nomme une société ;
- **message court sans indicateur** : 6 mots pleins au plus.

Sinon le message est **autonome**. Chaque tour renvoie la liste des changements, par exemple
`["société : Safran -> LVMH", "période reprise : 2025"]`, pour l'affichage et l'évaluation.

### 3.4 Routage et reformulation (point 5)

Les routes sont essayées dans l'ordre.

1. **Autonome.** C'est le cas du premier tour, d'une session vide, ou d'un message autonome qui nomme sa société.
   La question transmise au RAG est le message, à l'octet près.
2. **Règles.** Gabarits déterministes, sans appel LLM :

| Message | Condition | Question autonome |
|---|---|---|
| « LVMH », « chez LVMH » | Précision en attente | `compose_question(question en attente, "LVMH")`, la règle déjà utilisée par l'interface |
| « Et pour LVMH ? », « Même question pour LVMH » | Seulement une société et une marque de suite | Question de base, société remplacée (substitution de l'alias, sinon ajout de « pour LVMH ») |
| « Et en 2024 ? », « Et l'année précédente ? » | Seulement une période | Question de base, année remplacée (sinon ajout de « en 2024 ») |
| « Et la marge opérationnelle ? », « Et son résultat net ? » | Indicateur sans société, une seule société active | Message nettoyé (« et » retiré, possessif remplacé par l'article : son → le, sa → la, l' devant une voyelle) + « de Safran » + la période active si la base en avait une |
| « Compare avec Safran », « Et par rapport à Safran ? » | Société et marque de comparaison | Question de base pour « LVMH et Safran » |
| « Quel est le résultat net part du Groupe en 2025 ? » | Question complète sans société, une seule société active | Société reprise et affichée (décision D1, section 8) |

3. **LLM.** Un appel unique, seulement si l'état n'est pas vide, que le message est elliptique et qu'aucune règle
   ne s'applique. Exemples :
   - « Pourquoi a-t-elle baissé ? » ;
   - « Et ce segment, quelle marge ? » ;
   - « Détaille ses composantes ».
4. **Clarification.** Le référent est ambigu (« son dividende » avec deux sociétés actives), ou le LLM le signale.
   La réponse a le statut `clarify` et propose les sociétés actives, sans recherche ni LLM. La précision est mise
   en attente et la règle 1 du tableau la résout au tour suivant.

### 3.5 Recours au LLM : entrée, sortie, garde-fous

**Entrée** :
- consignes en français :
  - produire une question autonome qui reprend les mots de l'utilisateur et résout les références ;
  - ne pas répondre ;
  - n'ajouter aucun nombre absent des messages de l'utilisateur ;
  - ne rien tirer des réponses précédentes, sinon pour identifier un référent ;
  - signaler un référent ambigu ;
- état structuré ;
- échanges retenus (section 3.6) ;
- nouveau message.

**Sortie** : `{"question": str, "needs_clarification": bool}`, en JSON contraint. Les appels se font avec
`llm.generate(schema=..., temperature=0, max_tokens=256, tag="ctx")`, comme `query_transform`.

**Garde-fous** (code) :
1. Les sociétés du message sont toutes dans la question.
2. Les sociétés de la question sont dans le message ou l'état.
3. Les nombres de la question figurent dans les messages de l'utilisateur ou les périodes déduites ; les années
   explicites du message sont présentes.
4. La question n'est pas vide et fait 1 000 caractères au plus.
5. Si `needs_clarification` vaut vrai, la route 4 s'applique, avec les options de l'état et un texte fixe : le
   texte généré n'est pas montré.

**Repli** : si l'appel échoue (erreur passagère après les essais du client) ou si un garde-fou est violé, le code
fait un enrichissement déterministe signalé :
- avec une seule société active, le message reçoit la société et la période actives ;
- sinon, une demande de précision.

`QuotaExceeded` n'a pas de repli : le tour renvoie l'erreur de quota, comme aujourd'hui, puisque la génération
échouerait aussi.

**Budget** : 1 appel au plus par tour, en plus des 3 du graphe. Le contextualiseur s'exécute dans le même calcul
que le RAG : le délai `API_TIMEOUT_S` le couvre.

### 3.6 Sélection des échanges et budget de tokens (points 6 et 7)

Seule la route LLM lit l'historique : les autres routes lisent l'état. Le générateur ne lit jamais l'historique, son
budget ne change donc pas.

**Sélection** : 3 échanges au plus, du plus ancien au plus récent :
- toujours le dernier tour ;
- les tours où la société ou l'indicateur actifs ont été posés explicitement ;
- les tours qui partagent un emplacement avec le message (même indicateur, même société).

Chaque tour est présenté ainsi :
- message ;
- question autonome ;
- statut ;
- résumé des affirmations vérifiées, nombres masqués, 200 caractères au plus.

**Budget** : 600 tokens d'historique (`CONTEXT_HISTORY_TOKENS`), estimés à 4 caractères par token, sans
dépendance de tokenizer. Au-delà, le code retire d'abord les tours les plus anciens, puis les résumés, puis tronque
les questions.

Taille totale attendue de l'appel :
- environ 450 tokens de consignes, 100 d'état, 600 d'historique au plus et 50 de message, soit **1 000 à 1 300
  tokens d'entrée** et moins de 100 en sortie ;
- c'est un peu plus d'un cinquième d'une génération (5 800 en médiane).

Les tokens réels (`resp.input_tokens`) sont renvoyés pour recaler l'estimation.

### 3.7 Intégration (point 8)

**FastAPI**
- `AskRequest.session_id: str | None = None`. Sans lui, le comportement est celui d'aujourd'hui : les tests
  existants le garantissent.
- Nouvelles routes :
  - `POST /sessions` renvoie `{session_id, expires_at}` ;
  - `GET /sessions/{id}` renvoie l'état et les tours, sans extraits ;
  - `DELETE /sessions/{id}` renvoie 204.

  Une session inconnue ou expirée donne `404 session_not_found`.
- Nouveau champ de réponse `context` (null sans session) :
  `{session_id, turn, message, question, route, inherited: {companies, periods, indicator}, changes, llm: {calls,
  input_tokens, output_tokens, ms}}`.
  - `question` est la question autonome effectivement envoyée au RAG.
  - `usage` compte tout le tour, appel de contextualisation compris.
- **Journaux** : route, numéro de tour, durées et tokens. Jamais le message ni la question.
- **`/health`** : nombre de sessions et type de stockage.

**LangGraph**
- Le graphe v5 n'est pas modifié. Le contextualiseur n'est pas un nœud du graphe : l'y ajouter changerait le graphe
  compilé de la baseline et sa trace. De plus, il ne fait qu'un choix parmi quatre branches, en Python simple.
- Une étape `{"noeud": "contextualiser", ...}` est ajoutée en tête de la trace renvoyée, pour l'interface.
- Option écartée pour l'instant : un graphe parent qui enchaîne le contextualiseur et le sous-graphe v5. Il ne
  servirait que si des boucles apparaissaient, par exemple un nouveau passage après une précision.

**Streamlit**
- **Session** : créée au premier message ; « Nouvelle conversation » supprime la session et en crée une autre.
- **Bascule « Contexte conversationnel »**, active par défaut. Désactivée, l'interface n'envoie plus de
  `session_id` : on retrouve le fonctionnement actuel.
- **Sous la question** : quand la route n'est pas « autonome », une ligne discrète « Interprétée comme : … » avec ce
  qui a été repris (« société reprise : Safran ») et la mention « reformulée par le modèle » pour la route LLM.
- Les pastilles de précision restent ; une précision tapée en texte libre (« LVMH ») est résolue par le serveur.
- **Détails techniques** : route, changements, coût de la contextualisation.

### 3.8 Persistance SQLite (point 9)

La persistance est optionnelle : `SESSION_STORE=memory` par défaut, `sqlite` à la demande, base dans
`SESSION_DB=data/sessions.sqlite`, fichier non versionné.

```sql
CREATE TABLE sessions (id TEXT PRIMARY KEY, created_at REAL, updated_at REAL, state TEXT NOT NULL);
CREATE TABLE turns (session_id TEXT REFERENCES sessions(id) ON DELETE CASCADE, n INTEGER, at REAL,
                    message TEXT, question TEXT, route TEXT, status TEXT, summary TEXT, PRIMARY KEY (session_id, n));
```

- **Fonctionnement.** Une connexion protégée par un verrou (l'API n'a qu'un processus), mode WAL, purge des sessions
  expirées au démarrage puis périodiquement.
- **Ce qui n'est pas stocké** : extraits et réponses complètes.
- **Confidentialité.** Les questions de l'utilisateur sont conservées. C'est pour cela que le stockage en mémoire
  est le défaut, avec une durée limitée et la suppression par `DELETE`.

## 4. Comparaison des trois approches

Le surcoût est compté par **tour de suite** (2e tour et suivants). Les latences LLM reprennent la mesure du nœud
`reformuler`, même modèle et sortie JSON courte : 568 ms en médiane, 713 ms au 90e centile. Lors du test de bout en
bout de l'API, 4 des 9 requêtes Gemini étaient des erreurs 503 passagères, réessayées par `src/llm.py` (22,2 s pour
u-lvmh-02) : chaque appel ajouté expose aussi à ces queues de latence.

| Critère | A. Règles et état | B. LLM systématique | C. Hybride (proposé) |
|---|---|---|---|
| Couverture | Ellipses de société, de période et d'indicateur ; réponse à une précision. Ni pronoms complexes, ni références à une réponse (« ce segment ») | Large, y compris les tournures libres | Celle de A, plus celle de B sur les tours que A ne résout pas |
| Tokens par tour de suite | 0 | Environ 1 000 à 1 300 en entrée et moins de 100 en sortie, à chaque tour | Les mêmes, seulement sur la part *f* de tours qui vont au LLM |
| Requêtes de quota par tour de suite | +0 | +1 : en v5, 1,44 devient 2,44 (+69 %) ; en v4, +100 % | +*f*, de 0,2 à 0,35 si *f* vaut 20 à 35 % (hypothèse à mesurer) |
| Latence ajoutée | Moins de 5 ms (le nœud `analyser` actuel prend 0,1 ms) | +0,57 s en médiane, +0,71 s au 90e centile, plus les erreurs 503 | 0 sur les tours à règles ; environ +0,6 s sur les tours LLM ; de +0,1 à +0,2 s en moyenne |
| Déterminisme, tests | Total : tests unitaires exhaustifs | Faible : variations même à température 0 ; tests seulement avec un LLM factice | Total sur les routes fréquentes ; LLM isolé derrière des garde-fous testés |
| Propagation d'erreurs | Un emplacement faux persiste jusqu'à ce qu'un message le remplace. Effet borné : la question est reconstruite depuis le texte de l'utilisateur, et l'erreur est affichée | Forte : chaque réécriture s'appuie sur la précédente (dérive de tour en tour). Un chiffre d'une ancienne réponse peut entrer dans la question et passer la vérification (nombres de la question acceptés) | Faible : pas de chaîne de réécritures, nombres masqués dans l'historique, garde-fous sur les sociétés et les nombres, repli déterministe |
| Risque d'injection de faits | Nul | Réel sans garde-fous ; avec garde-fous, B coûte plus cher que C pour une couverture proche | Bloqué par le code |
| Complexité | Un module et un lexique | Un prompt, mais des garde-fous tout aussi nécessaires | Un module, un lexique, un prompt ; aucune dépendance |
| Échec type | Message non reconnu : demande de précision (friction, pas d'erreur silencieuse) | Mauvaise réécriture plausible, peu visible | Comme A sur les règles ; repli signalé sinon |

**Pourquoi l'hybride.**
- Les suites typiques de l'analyse financière (même question pour une autre société, une autre année, un autre
  indicateur) ont une forme de gabarit : les règles les traitent exactement, sans coût ni latence.
- Le LLM ne sert qu'aux vraies anaphores, où il apporte de la couverture.
- Les garde-fous sont de toute façon nécessaires dès qu'un LLM réécrit : B les paie aussi, sur chaque tour.

L'hybride ne vaut que si *f* reste bas et si les règles sont exactes. Ces deux points sont mesurés avant
l'intégration (section 5, niveaux 1 et 3).

## 5. Évaluation multi-tours (point 10)

### 5.1 Données

`eval/conversations_dev.jsonl` est construit **uniquement** à partir du dev : questions annotées et paraphrases.
Cible : environ 45 conversations, soit environ 45 premiers tours et 140 tours de suite. La question attendue de chaque tour de suite est, si possible,
une question annotée du dev. Ses annotations (faits clés, statut attendu, sociétés acceptées) servent alors sans
nouvelle annotation.

```json
{"conv": "c-saf-01", "turn": 2, "message": "Et sa marge opérationnelle ?", "category": "indicateur",
 "gold": {"question": "Quelle est la marge opérationnelle de Safran en 2025 ?", "dev_id": "saf-05",
          "companies": ["Safran"], "periods": ["2025"], "indicator": "marge opérationnelle",
          "expect": "question"}}
```

| Catégorie | Tours de suite | Rôle |
|---|---|---|
| Changement de société | 20 | Règle |
| Changement de période (absolue et relative) | 15 | Règle |
| Changement d'indicateur, possessifs | 20 | Règle |
| Pronoms et anaphores | 20 | LLM attendu |
| Référence à la réponse précédente (« ce segment ») | 10 | LLM ; nombres masqués |
| Comparaison ajoutée | 10 | Règle (cas absent du dev mono-tour : mesuré à part) |
| Réponse à une précision, en texte libre | 10 | Règle |
| Question complète après un contexte (contrôle négatif : rien à hériter) | 20 | Mesure des fuites de contexte |
| Question complète sans société après un contexte (D1) | 10 | Héritage affiché |
| Référent ambigu | 5 | Clarification attendue |

- **Partage.** Deux tiers des conversations servent à écrire les règles et le lexique. Le dernier tiers, de
  contrôle, est gelé par empreinte SHA-256 avant l'écriture des règles et mesuré une seule fois, à la fin.
- **Relecture.** Je rédige les conversations, tu les relis avant le gel (D5).

### 5.2 Mesures

**Niveau 1 : résolution, hors ligne, sans API.**
- Exactitude par tour : sociétés (ensemble exact), périodes, indicateur.
- **Fuites de contexte** : un emplacement hérité alors que le message le contredisait ou le rendait inutile ; cible
  0 sur les contrôles négatifs.
- **Omissions** : un emplacement nécessaire non hérité.
- Clarifications : précision et rappel sur les référents ambigus, et nombre de clarifications injustifiées.
- Violations des garde-fous : nombres et sociétés ; cible 0.
- Répartition des tours par route, d'où *f*.

**Niveau 2 : recherche, avec Elasticsearch local, sans LLM.**
- Pour chaque tour qui a une question annotée, on compare les 10 premiers extraits obtenus avec la question
  autonome à ceux obtenus avec la question annotée : rappel et recouvrement.
- Variantes comparées :
  - message brut (borne basse) ;
  - concaténation naïve (question précédente + message) ;
  - règles seules ;
  - hybride, sur les tours à règles.

**Niveau 3 : avec appels LLM, après ton accord sur le budget.**
1. **B contre C sur la reformulation seule**, partie construction (environ 95 tours de suite).
   - B : environ 95 appels courts ; C : environ 30, si *f* est proche de 30 %.
   - Sociétés et nombres vérifiés par le code ; questions relues à la main.
2. **Bout en bout sur la variante retenue.**
   - v5 sur la question autonome des tours de suite qui ont une question annotée du dev : environ 100 tours × 1,44,
     soit environ 145 appels.
   - Comparaison avec les sorties déjà enregistrées pour les questions annotées (`results/rag_eval/adaptive_v2`) :
     statut et faits clés, avec le protocole et le juge de `eval/rag_eval.py`. Le mono-tour sert de borne haute.
3. **Propagation d'erreurs.**
   - Conversations dont un tour a échoué (abstention, mauvaise réponse) : la résolution du tour suivant ne doit pas
     changer.
   - Faute injectée : un faux chiffre dans le résumé montré au LLM ne doit jamais apparaître dans la question
     autonome. C'est d'abord un test unitaire avec un LLM factice, puis quelques appels réels.
4. **Coût** : appels par tour, tokens, latence du contextualiseur (médiane et 90e centile).

5. **Tiers de contrôle**, mesuré une seule fois à la fin avec la variante retenue : environ 15 appels de reformulation.

Au total, environ 285 requêtes, à répartir sur deux jours à cause du quota de 500 par jour.

**Non-régression, sans API.**
- Les 200 questions du dev, en premier tour, donnent une question autonome identique au message.
- Sans `session_id`, les réponses de l'API ne changent pas (tests existants).

### 5.3 Critères d'acceptation proposés

| Critère | Seuil |
|---|---|
| Fuites de contexte sur les contrôles négatifs | 0 |
| Violations des garde-fous | 0 |
| Exactitude société et période sur les tours résolus | ≥ 95 % chacune |
| Clarification sur les référents ambigus | 100 % |
| Part des tours de suite traités par le LLM (*f*) | ≤ 35 % |
| Latence médiane ajoutée sur les tours sans LLM | < 50 ms |
| Recouvrement de la recherche, question autonome contre question annotée | ≥ 0,8 |

## 6. Plan d'implémentation

Chaque étape est livrée avec ses tests, puis commit, push et vérification de la CI. Les étapes 1 à 6 se font sans
appel d'API.

1. **`src/conversation.py`, routes autonome, règles et clarification.**
   - Contenu : état, extraction des emplacements, lexique, détection des changements, gabarits.
   - Tests (`tests/test_conversation.py`) : chaque gabarit, priorité du message explicite, pronoms d'inversion,
     périodes relatives, précision en texte libre.
   - Non-régression : les 200 questions du dev en premier tour restent identiques.
2. **Conversations du dev et mesures hors ligne.**
   - `eval/conversations_dev.jsonl`, avec relecture puis gel du tiers de contrôle.
   - `eval/conversation_eval.py`, niveaux 1 et 2.
   - Rapport `results/conversation_dev.md`.
3. **Route LLM.**
   - Prompt, sélection des échanges, budget, masquage des nombres, garde-fous, repli.
   - Tests avec un LLM factice : nombre injecté, société retirée, sortie invalide, exception, quota.
4. **Sessions et API.**
   - `src/sessions.py` : mémoire, durée de vie, éviction, verrou.
   - API : `session_id`, routes `/sessions`, champ `context`, erreurs 404 et 409.
   - Tests : isolation, concurrence, expiration, sans session inchangé.
5. **Streamlit.**
   - Session, ligne « Interprétée comme », bascule, détails techniques.
   - Tests AppTest avec l'API et un faux RAG.
6. **SQLite, si validé.** Stockage alternatif ; tests d'aller-retour, de purge et de redémarrage.
7. **Mesures avec appels LLM** (niveau 3), après ton accord sur le budget (environ 285 requêtes).
   - Rapport, puis choix final et réglage de *f*.
   - Les réglages se font seulement sur la partie construction ; le tiers de contrôle est mesuré une fois.

Ce qui ne change pas :
- `src/graph.py`, `src/rag.py`, `src/search.py` ;
- les prompts et les seuils de `src/config.py` ;
- les résultats du benchmark, les annotations et `question/`.

`src/query_transform.py` est seulement importé (`numbers_in`, `detect_companies`).

## 7. Risques et limites

- **Lexique incomplet.** Un message classé elliptique à tort part au LLM ou en clarification : cela coûte, mais
  l'erreur n'est pas silencieuse. La couverture se mesure sur le dev.
- **Héritage d'une société par une question complète (D1).** Si l'utilisateur change implicitement de sujet, la
  mauvaise société est reprise. Le risque est atténué par l'affichage de l'interprétation et mesuré par la catégorie
  dédiée.
- **Comparaisons multi-sociétés.** Elles sont absentes du dev mono-tour (0 sur 200) : le comportement du RAG sur ces
  questions n'est pas encore évalué.
- **Questions construites par gabarit.** Elles sont parfois moins naturelles (« … pour Safran en 2025 ? ») ; l'effet
  sur la recherche et la génération est mesuré aux niveaux 2 et 3.
- **Sessions en mémoire.** Elles sont perdues au redémarrage, ce qui est acceptable pour un outil local ; SQLite est
  disponible en option.
- **Données personnelles.** Les questions sont conservées le temps de la session, ou dans SQLite si activé. La durée
  est limitée, la suppression possible, et rien n'est journalisé.
- **Quota.** La route LLM consomme le même quota que la génération.

## 8. Décisions à valider

| # | Question | Proposition | Alternative |
|---|---|---|---|
| D1 | Question complète sans société après une conversation sur une seule société | Reprendre la société et l'afficher | Laisser la baseline demander une précision |
| D2 | Repli si le LLM échoue ou viole un garde-fou | Enrichissement déterministe signalé (une seule société active), sinon précision | Toujours demander une précision |
| D3 | Persistance | Mémoire par défaut, SQLite en option | SQLite par défaut |
| D4 | Modèle de la reformulation | Même modèle que la génération (`GEMINI_MODEL`), quota partagé | Modèle distinct, avec son propre quota |
| D5 | Jeu de conversations | Rédigé par moi à partir du dev, relu par toi avant le gel | Rédigé par toi |
