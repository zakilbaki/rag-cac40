# Context engineering : conversations multi-tours

Statut :
- proposition **validée** le 2026-12-14 avec des ajustements (section 8), puis **implémentée** (section 9) ;
- évaluée hors ligne, sans appel LLM : `results/conversation_dev.md` ;
- complétée le 2026-12-14 par la compression progressive de l'historique (sections 3.9, 3.10 et 5.3) ;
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
- **Compression progressive.** L'historique brut est gardé dans la session, dans des limites explicites. Au-delà
  d'un budget de tokens configurable, les échanges anciens sont résumés (rolling summary) et les derniers tours
  pertinents restent intacts. Le résumé garde sociétés, périodes, sujets, contraintes et références, jamais les
  faits des réponses.
- **Client Gemini secondaire** (`CONTEXT_API_KEY`, `CONTEXT_MODEL`) pour deux tâches distinctes : reformulation et
  compression, avec deux prompts et une instrumentation séparée. Les questions simples restent résolues sans appel.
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
`llm.generate(schema=..., temperature=0, max_tokens=256, tag="ctx-rewrite")` sur le client secondaire (section 3.9).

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

Quota du client secondaire épuisé : repli déterministe, signalé (le quota de la génération est distinct).
`QuotaExceeded` de la génération : le tour renvoie l'erreur de quota, comme aujourd'hui.

**Budget** : 1 appel de reformulation au plus par tour (plus, parfois, 1 appel de compression, section 3.10), en
plus des 3 du graphe. Le contextualiseur s'exécute dans le même calcul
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

**Budget** : `CONTEXT_HISTORY_TOKENS` (1 500 par défaut), estimés à 4 caractères par token, sans dépendance de
tokenizer. Au-delà, les tours anciens sont compressés (section 3.10) ; en dernier recours, le code tronque les
réponses des tours gardés, jamais le message courant.

Taille totale attendue de l'appel :
- environ 450 tokens de consignes, 100 d'état, 1 500 d'historique au plus et 50 de message, soit **700 à 2 100
  tokens d'entrée** selon la longueur de la conversation, et moins de 100 en sortie ;
- c'est au plus un tiers d'une génération (5 800 en médiane).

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
  `{session_id, turn, message, question, route, inherited: {companies, periods, indicator}, changes, compacted,
  llm: {rewrite: {...}, compaction: {...}}}`.
  - `question` est la question autonome effectivement envoyée au RAG.
  - `usage` ne compte que le RAG ; les appels du client secondaire sont dans `context.llm` (section 3.9).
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
                    message TEXT, question TEXT, route TEXT, status TEXT, answer TEXT, sources TEXT, slots TEXT,
                    PRIMARY KEY (session_id, n));
CREATE TABLE summaries (session_id TEXT PRIMARY KEY REFERENCES sessions(id) ON DELETE CASCADE,
                        version TEXT, passes INTEGER, first_turn INTEGER, last_turn INTEGER, summary TEXT);
```

- **Fonctionnement.** Une connexion protégée par un verrou (l'API n'a qu'un processus), mode WAL, purge des sessions
  expirées au démarrage puis périodiquement.
- **Ce qui n'est pas stocké** : les extraits. Les réponses affichées le sont, dans les limites de la section 3.10.
- **Confidentialité.** Les questions de l'utilisateur sont conservées. C'est pour cela que le stockage en mémoire
  est le défaut, avec une durée limitée et la suppression par `DELETE`.

### 3.9 Client LLM secondaire et instrumentation

Les deux tâches LLM du contexte conversationnel passent par un **client Gemini secondaire**, distinct de celui de
la génération :

| Tâche | Prompt | Étiquette | Sortie |
|---|---|---|---|
| Reformulation conversationnelle (route LLM, section 3.5) | `REWRITE_SYSTEM`, version `ctx-rewrite-v1` | `ctx-rewrite` | `{"question", "needs_clarification"}` |
| Compression de l'historique (section 3.10) | `COMPACT_SYSTEM`, version `ctx-compact-v1` | `ctx-compact` | résumé structuré (JSON) |

**Configuration.**
- `CONTEXT_API_KEY` et `CONTEXT_MODEL`, dans `.env`. La clé n'est jamais affichée, journalisée ni versionnée.
- Constat : `CONTEXT_MODEL` existe déjà dans `src/config.py` et `.env.example`, avec pour défaut `claude-haiku-5-5`.
  C'est un vestige du Contextual Retrieval, que le code n'utilise plus. Je propose de lui donner un modèle Gemini
  par défaut (décision D8).
- `CONTEXT_API_KEY` n'est pas encore dans `.env` : tu devras l'ajouter toi-même.
- **Changement minimal dans `src/llm.py`** : `GeminiProvider` lit aujourd'hui `GEMINI_API_KEY` en dur. On ajoute un
  paramètre facultatif (nom de la variable de clé), dont la valeur par défaut garde le comportement actuel, et une
  fonction `get_context_llm()`. Le client des baselines ne change pas ; un test le vérifie.
- **Quota séparé** : un limiteur propre au client secondaire, avec son compteur journalier (portée `context`), pour
  que ses appels ne se mélangent pas au compteur de la génération, même si le modèle est le même.
- **Sans `CONTEXT_API_KEY`**, rien ne casse : la route LLM passe au repli déterministe, la compression au résumé
  déterministe (section 3.10). `/health` l'indique.

**Instrumentation, séparée par tâche.**
- Par tour, dans le champ `context.llm` de la réponse :
  `{"rewrite": {calls, input_tokens, output_tokens, ms, attempts, fallback}, "compaction": {...}}`.
- Le champ `usage` existant ne compte plus que le RAG : il garde exactement son sens actuel.
- `/health` : compteurs du jour par tâche (appels, erreurs, replis, tokens), quota du client secondaire.
- Journaux JSON : tâche, version du prompt, empreinte du prompt système, tokens, durée, essais, issue des
  garde-fous. Jamais le texte des messages, des réponses ni du résumé.
- Ces champs servent directement aux mesures de coût de la section 5.

### 3.10 Compression progressive de l'historique (rolling summary)

**Ce qui est conservé.** La session garde l'historique **brut** : pour chaque tour,
- le message ;
- la question autonome et la route suivie ;
- le statut ;
- la réponse affichée (texte, 4 000 caractères au plus) ;
- les métadonnées des sources (société, document, pages) ;
- les emplacements extraits par le code (sociétés, périodes, indicateur).

Les extraits ne sont pas conservés. **Limites de stockage explicites** par session :
- `CONTEXT_RAW_MAX_TURNS` = 50 tours bruts ;
- `CONTEXT_RAW_MAX_CHARS` = 200 000 caractères.

Au-delà, les tours les plus anciens sortent du stockage, **seulement après avoir été intégrés au résumé**. Si la
compression a échoué, le code les intègre au résumé déterministe avant de les retirer : aucun tour ne disparaît sans
trace.

**Vue d'historique.** Seule la route LLM de reformulation lit l'historique. Elle reçoit une vue composée :
- du résumé (s'il existe) ;
- des tours bruts récents.

Le budget de cette vue est `CONTEXT_HISTORY_TOKENS` (1 500 par défaut, configurable), estimé à 4 caractères par
token. Il remplace la limite fixe de 600 tokens de la section 3.6. **Tant que la vue tient dans le budget, il n'y a
pas de compression.**

**Déclenchement.** Quand la vue dépasse le budget :
- les tours **gardés intacts** sont :
  - les 3 derniers tours (`CONTEXT_KEEP_RECENT`) ;
  - les tours pertinents : celui qui a posé la société ou l'indicateur actifs, celui d'une précision en attente ;
- les tours plus anciens sont **intégrés au résumé** ;
- la compression vise 60 % du budget, et non 100 %, pour ne pas se relancer à chaque tour (hystérésis).

**Quand.** La compression est **paresseuse** : elle n'a lieu que si un tour emprunte la route LLM et que la vue
dépasse le budget, ou si une limite de stockage est atteinte. Les questions résolues par les règles ne lisent pas
l'historique : **elles ne déclenchent jamais d'appel**, de reformulation comme de compression. Le coût d'un tour
compressé est donc de deux appels courts successifs, compression puis reformulation (décision D6).

**Résumé incrémental et structuré.** Le nouveau résumé est calculé à partir de l'ancien résumé et des tours à
intégrer, jamais à partir de la reformulation précédente :

```json
{
  "turns": [1, 9],
  "companies": ["Safran", "LVMH"],
  "periods": ["2025", "2024"],
  "topics": ["marge opérationnelle", "dividende"],
  "constraints": ["périmètre : activité Vins et Spiritueux", "comparer avec l'année précédente"],
  "references": [{"expression": "ce segment", "designe": "Vins et Spiritueux (LVMH)", "tour": 6}],
  "open_points": ["tour 7 : précision demandée sur l'entreprise, sans réponse"],
  "user_questions": ["tour 2 : marge opérationnelle de Safran", "tour 6 : évolution des ventes Vins et Spiritueux"],
  "outcomes": ["tour 4 : abstention", "tour 6 : réponse partielle"]
}
```

- **Aucun fait des réponses.** Le résumé décrit ce qui a été demandé, ce qui est en cours et les statuts, jamais ce
  que les réponses affirmaient. Les nombres des réponses sont masqués avant l'appel (`[nombre]`).
- **Taille** : `CONTEXT_SUMMARY_TOKENS` = 350 au plus.
- Le résumé est présenté au LLM de reformulation sous le titre « Contexte conversationnel : pas une preuve ».
- Il n'est jamais transmis au générateur RAG.

**Prompt de compression** (`COMPACT_SYSTEM`), distinct de celui de la reformulation. Consignes :
- garder toutes les sociétés, périodes, sujets, contraintes et références des tours intégrés ;
- résoudre les références (« ce segment ») vers ce qu'elles désignent, quand c'est possible ;
- ne reprendre aucun chiffre, aucun fait ni aucune conclusion des réponses ;
- ne rien inventer, ne pas répondre ;
- sortie JSON au schéma ci-dessus.

**Garde-fous du code sur le résumé.**
1. **Préservation garantie par le code.** Les sociétés, périodes et indicateurs des tours intégrés sont connus sans
   LLM (emplacements extraits). Tout élément manquant dans le résumé est **ajouté par le code** ; l'ajout est
   compté (perte détectée).
2. Les sociétés du résumé figurent dans les messages, l'état ou les métadonnées des sources.
3. Les nombres du résumé figurent dans les messages de l'utilisateur ou les périodes déduites.
4. Taille au plus `CONTEXT_SUMMARY_TOKENS`.
5. Un champ invalide (2 ou 3) est retiré, pas corrigé.

**Repli déterministe.** Si l'appel échoue, si la clé manque ou si le résumé viole trop de garde-fous, le code
construit le résumé à partir de l'état et des emplacements : sociétés, périodes, indicateurs, questions de
l'utilisateur tronquées, statuts. Il perd les références et les contraintes libres, mais reste sûr.

**Limiter la dérive.** Les résumés successifs peuvent perdre de l'information à chaque passe. Trois protections :
- les entités sont garanties par le code (garde-fou 1), passe après passe ;
- chaque résumé porte sa version, son nombre de passes et les tours couverts ;
- tant que les tours bruts sont encore stockés, un résumé invalide peut être **recalculé depuis les tours bruts**
  plutôt que depuis le résumé précédent.

**Priorités inchangées.** Le message courant prime sur l'état, qui prime sur le résumé. Un élément du résumé ne peut
jamais remplacer une société, une période ou un indicateur écrits dans le message.

**Coût estimé** (à mesurer) :
- un appel de compression : environ 400 tokens de consignes, 350 de résumé précédent et 600 à 900 de tours à
  intégrer, soit **1 300 à 1 700 tokens d'entrée** et 350 au plus en sortie ;
- avec un tour d'environ 200 à 300 tokens dans la vue, le budget de 1 500 est dépassé vers le 6e ou 7e tour, puis,
  grâce à l'hystérésis, environ tous les 3 ou 4 tours, et seulement sur les tours qui passent par le LLM ;
- latence : environ 0,6 à 1 s par appel, comme la reformulation.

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
4. **Coût**, séparé par tâche : appels par tour, tokens, latence de la reformulation et de la compression (médiane
   et 90e centile).
5. **Compression réelle** : environ 40 appels sur les conversations longues (section 5.3).
6. **Tiers de contrôle**, mesuré une seule fois à la fin avec la variante retenue : environ 15 appels de reformulation.

Au total : environ 180 requêtes sur le client secondaire (reformulation et compression) et environ 145 sur le
client de génération, chacun avec son propre quota.

**Non-régression, sans API.**
- Les 200 questions du dev, en premier tour, donnent une question autonome identique au message.
- Sans `session_id`, les réponses de l'API ne changent pas (tests existants).

### 5.3 Conversations longues, pertes à la compression, propagation d'erreurs

Les tests unitaires utilisent un LLM factice : ils tournent en CI, sans appel.

**Conversations longues.**
- Environ 10 conversations de 30 à 60 tours, assemblées à partir de questions du dev (enchaînements de sociétés, de
  périodes et d'indicateurs, retours en arrière, précisions).
- Vérifications à chaque tour : le budget de la vue est respecté, les limites de stockage aussi ; la compression ne
  se déclenche qu'au-delà du budget ; les derniers tours pertinents restent intacts ; aucune compression ni
  reformulation par LLM sur un tour résolu par les règles ; latence et taille de l'état stables.

**Pertes d'information.**
- **Sondes** : des tours placés après une compression rappellent un élément ancien (« revenons à Safran », « la
  période dont on parlait au début », « ce segment »).
- Comparaison de chaque sonde **avec compression** et **sans compression** (budget illimité) : l'écart de
  résolution mesure la perte due à la compression.
- Mesures : rappel des sociétés, périodes et indicateurs dans le résumé (100 % garanti par le code ; on compte les
  ajouts forcés, qui révèlent les oublis du modèle), rappel des contraintes et des références (dépend du modèle),
  dérive après 1, 3 et 5 passes de compression.
- Plusieurs budgets comparés : 800, 1 500 et 3 000 tokens.

**Propagation d'erreurs.**
- **Réponse fausse dans l'historique** (chiffre ou société erronés dans une réponse brute) : ni le résumé ni la
  question autonome suivante ne doivent les contenir.
- **Résumé corrompu** (LLM factice qui ajoute une société, un nombre, ou oublie une entité) : les garde-fous
  retirent ou complètent, et la résolution suivante est identique à celle obtenue avec un résumé propre.
- **Message explicite contre résumé** : une société ou une période du message l'emporte toujours.
- **Panne** du client secondaire (exception, quota, clé absente) : repli déterministe, aucun tour perdu.
- **Recalcul depuis les tours bruts** : un résumé invalide est remplacé par un résumé recalculé, pas propagé.

### 5.4 Critères d'acceptation proposés

| Critère | Seuil |
|---|---|
| Fuites de contexte sur les contrôles négatifs | 0 |
| Violations des garde-fous | 0 |
| Exactitude société et période sur les tours résolus | ≥ 95 % chacune |
| Clarification sur les référents ambigus | 100 % |
| Part des tours de suite traités par le LLM (*f*) | ≤ 35 % |
| Latence médiane ajoutée sur les tours sans LLM | < 50 ms |
| Appels LLM (reformulation ou compression) sur les tours résolus par les règles | 0 |
| Dépassement du budget d'historique ou des limites de stockage | 0 |
| Faits de réponses (nombres) présents dans un résumé | 0 |
| Écart de résolution des sondes, avec contre sans compression | ≤ 5 points |
| Recouvrement de la recherche, question autonome contre question annotée | ≥ 0,8 |

## 6. Plan d'implémentation

Chaque étape est livrée avec ses tests, puis commit, push et vérification de la CI. Les étapes 1 à 7 se font sans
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
4. **Client secondaire et compression.**
   - `src/llm.py` : paramètre de clé facultatif, `get_context_llm()`, quota séparé (test : client des baselines
     inchangé).
   - `src/conversation.py` : historique brut et limites, vue budgétée, déclenchement, prompt `COMPACT_SYSTEM`,
     garde-fous, repli déterministe, recalcul depuis les tours bruts, instrumentation par tâche.
   - Tests de la section 5.3 avec un LLM factice.
5. **Sessions et API.**
   - `src/sessions.py` : mémoire, durée de vie, éviction, verrou.
   - API : `session_id`, routes `/sessions`, champ `context`, erreurs 404 et 409.
   - Tests : isolation, concurrence, expiration, sans session inchangé.
6. **Streamlit.**
   - Session, ligne « Interprétée comme », bascule, détails techniques.
   - Tests AppTest avec l'API et un faux RAG.
7. **SQLite, si validé.** Stockage alternatif ; tests d'aller-retour, de purge et de redémarrage.
8. **Mesures avec appels LLM** (niveau 3), après ton accord sur le budget (environ 180 requêtes sur le client
   secondaire et 145 sur celui de la génération).
   - Rapport, puis choix final et réglage de *f*.
   - Les réglages se font seulement sur la partie construction ; le tiers de contrôle est mesuré une fois.

Ce qui ne change pas :
- `src/graph.py`, `src/rag.py`, `src/search.py` ;
- le comportement par défaut de `src/llm.py` (seul ajout : un paramètre facultatif et une fonction) ;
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
- **Quota.** Le client secondaire a son propre quota ; s'il est épuisé, on revient aux règles et au résumé
  déterministe.
- **Dérive du résumé.** Des compressions successives perdent les nuances (contraintes, références) ; les entités
  sont protégées par le code, le reste est mesuré par les sondes.
- **Latence des tours compressés.** Deux appels successifs, environ 1,2 à 2 s de plus, sur une minorité de tours.
- **Données conservées.** L'historique brut garde aussi les réponses affichées : mêmes règles de durée et de
  suppression que les questions.

## 8. Décisions (validées le 2026-12-14)

Ajustements demandés à la validation :
- **D1 et D2** : aucun héritage forcé en cas d'ambiguïté.
- **D3** : sessions en mémoire uniquement ; SQLite reporté.
- **D5** : tiers de contrôle figé avant l'écriture des règles.
- **D7** : budget d'historique configurable de 4 000 tokens. Pas de limite fixe de trois échanges : l'historique
  complet est gardé tant qu'il tient dans le budget, puis les échanges anciens sont compressés en gardant les
  derniers tours pertinents.

Tableau proposé à la validation :

| # | Question | Proposition | Alternative |
|---|---|---|---|
| D1 | Question complète sans société après une conversation sur une seule société | Reprendre la société et l'afficher | Laisser la baseline demander une précision |
| D2 | Repli si le LLM échoue ou viole un garde-fou | Enrichissement déterministe signalé (une seule société active), sinon précision | Toujours demander une précision |
| D3 | Persistance | Mémoire par défaut, SQLite en option | SQLite par défaut |
| D4 | Client des tâches de contexte | Client Gemini secondaire (`CONTEXT_API_KEY`, `CONTEXT_MODEL`), quota séparé (ta demande) | — |
| D5 | Jeu de conversations | Rédigé par moi à partir du dev, relu par toi avant le gel | Rédigé par toi |
| D6 | Moment de la compression | Paresseuse : au tour qui en a besoin (route LLM) ou à la limite de stockage | En tâche de fond après la réponse (plus rapide pour l'utilisateur, plus complexe) |
| D7 | Budgets par défaut | Historique 1 500 tokens, résumé 350, 3 derniers tours gardés, 50 tours et 200 000 caractères stockés | Autres valeurs, à régler sur la partie construction |
| D8 | Défaut de `CONTEXT_MODEL` | Remplacer `claude-haiku-5-5` (inutilisé) par `gemini-3.5-flash-lite` | Garder le nom actuel et créer une nouvelle variable |

## 9. Implémentation

**Fichiers.**

| Fichier | Rôle |
|---|---|
| `src/conversation.py` | État, extraction sans LLM, règles, route LLM et garde-fous, repli, historique brut, vue budgétée, compression, limites de stockage. |
| `src/sessions.py` | Sessions en mémoire : durée de vie, éviction, un tour à la fois. |
| `src/llm.py` | `GeminiProvider(model, key_env)`, dont le défaut reste `GEMINI_API_KEY`. `get_context_llm()` crée le client secondaire avec sa clé, son quota et son journal d'usage (`.cache/llm/usage_context.jsonl`). |
| `src/api.py` | `session_id` facultatif dans `/ask`, routes `/sessions`, champ `context`, erreurs 404 `session_not_found` et 409 `session_busy`, section `context` de `/health`, journaux sans texte. |
| `ui/app.py` | Une session par onglet, bascule « Contexte conversationnel », ligne « Interprétée comme », usage par tâche dans les détails techniques. |
| `eval/conversations_dev.jsonl`, `eval/conversation_eval.py` | Jeu figé et évaluation hors ligne (niveau 1). |

**Non modifiés** : `src/graph.py`, `src/rag.py`, `src/search.py`, les prompts et les seuils des baselines. `git diff
baseline-dev-v5` est vide sur ces fichiers.

**Écarts et précisions par rapport à la proposition.**
- **Question de base.** C'est la dernière question autonome envoyée au RAG. Les règles n'y changent que la société
  et la période. Avec un indicateur nouveau, la question est construite à partir du message lui-même.
- **D1.** La société n'est reprise que si une seule société est active, et si aucun indice de la question
  (`src/cues.py`) ne désigne une autre société. Sinon, le message part tel quel et la baseline décide.
- **D2.** Le repli dépend du nombre de sociétés actives :
  - une seule : enrichissement signalé (société, et période si le message ne nomme pas de société) ;
  - aucune : message tel quel ;
  - plusieurs : demande de précision.
- **Cas envoyés au LLM.** Les compléments prépositionnels (« Et par les salariés ? ») et les démonstratifs
  (« cette activité », « celui du deuxième ») sont envoyés à la route LLM, jamais traités par gabarit. Un possessif
  va aussi au LLM si la question précédente porte sur une partie de la société (activité, division, dirigeant…).
- **Compression paresseuse (D6).** Elle n'a lieu qu'au tour qui appelle le LLM. Les tours gardés intacts sont les
  3 derniers et ceux qui ont posé la société, l'indicateur ou la précision en cours.
- **Garde-fous du résumé.** Les numéros de tour sont acceptés comme nombres.
- **Atomicité.** L'état d'une session n'avance que si la réponse est rendue au client (ni erreur, ni délai dépassé).
  Une compression déjà faite reste acquise : elle ne porte que sur les tours passés.
- **`CONTEXT_MODEL`.** Le défaut passe à `gemini-3.5-flash-lite` (D8), dans `src/config.py` et `.env.example`. La
  ligne correspondante du `.env` local a été mise à jour ; `CONTEXT_API_KEY` reste à renseigner.

**Limites connues.**
- **Insertion de la société dans un groupe nominal.** Elle se fait juste après le mot de l'indicateur, parfois au
  milieu d'un groupe nominal (relevé sur le tiers de contrôle, voir `results/conversation_dev.md`). À corriger avec
  un nouvel exemple de construction.
- **Lexique.** Il est construit sur le dev ; les semestres et les trimestres ne sont pas des emplacements de période.
- **Mesures restantes.** Les niveaux 2 (recherche) et 3 (client secondaire réel) ne sont pas encore mesurés.
- **SQLite** est reporté.

## 10. Stratégies d'historique interchangeables (2026-12-14)

La stratégie est fixée à la création de la conversation (`CONTEXT_HISTORY_STRATEGY`, défaut `rolling_summary`),
avec ses paramètres. Elle ne change que l'historique lu par la reformulation. Les règles lisent l'état
déterministe et donnent les mêmes questions quelle que soit la stratégie (testé).

| Stratégie | Vue lue par la reformulation | Appels supplémentaires |
|---|---|---|
| `sliding_window` | Derniers tours qui tiennent dans le budget. Les plus anciens sortent de la vue. | aucun |
| `rolling_summary` | Résumé des tours anciens et derniers tours intacts. Compression seulement si la vue dépasse le budget, au tour qui appelle le LLM. | `ctx-compact`, à la demande |
| `window_state` | État structuré (sociétés, périodes, sujets, contraintes, références, questions, statuts) et fenêtre glissante. | `ctx-state`, à **chaque** tour, règles comprises |

**Paramètres :**
- budget d'historique : `CONTEXT_HISTORY_TOKENS`, 16 000 par défaut ;
- taille du résumé ou de l'état : `CONTEXT_SUMMARY_TOKENS`, 500 par défaut, à fixer par l'expérience ;
- `CONTEXT_KEEP_RECENT`.

**Garde-fous.** L'état structuré a les mêmes que le résumé : nombres et sociétés non autorisés retirés,
entités du tour garanties. Sans client ou en cas d'échec, une mise à jour déterministe prend le relais. L'usage
est compté dans une troisième tâche, `state`, dans l'API, `/health` et l'interface.

**Rappels de tours anciens.** Un message comme « Revenons à la question du début… » (`RECALL`) part toujours vers
la reformulation par le LLM, jamais vers un gabarit ni tel quel. Les 30 conversations de construction n'en
contiennent aucun : leurs résultats sont inchangés.

**Conversations longues de développement** (`eval/conversations_long_dev.jsonl`, gelé, construit par
`eval/build_long_conversations.py`) :
- 4 conversations de 27 à 29 tours, 112 tours en tout ;
- source : les segments de la partie construction dont la première question nomme sa société. Le tiers de
  contrôle n'est pas lu ;
- annotations adaptées au contexte long :
  - le constructeur vérifie que chaque tour d'origine se résout comme dans sa conversation seule, sur ce que
    contrôle l'annotation (précision ou question, sociétés, années) ;
  - 16 tours de rappel annotés pour ce contexte : `rappel_debut`, `rappel_sujet`, `rappel_annee`,
    `rappel_societe` ;
- réponses simulées : les réponses v5 déjà générées pour les questions de développement (aucun appel).

**Limite.** Avec des réponses de taille réelle (153 caractères en médiane), la vue complète la plus longue fait
environ 2 500 tokens. À 16 000 tokens, les trois stratégies voient donc tout l'historique. La pression est
simulée par un budget de 800 tokens.

**Comparaison préparée** (`eval/compare_strategies.py`) :
- grille : les 3 stratégies × budget 16 000 et 800 × taille du résumé ou de l'état 250, 500 et 1 000. La taille ne
  varie que sous pression ;
- coût : 859 appels du client secondaire, mesuré exactement par `--dry`, sans réseau. Le quota local est de 500
  par jour, d'où deux jours ;
- avant chaque configuration, le script vérifie que le quota restant suffit, sinon il s'arrête ; les
  configurations déjà mesurées sont sautées ;
- aucun cache n'intervient : les évaluations n'importent pas `src/cache.py`, ce qui est testé.

## 11. Reformulation réelle par le client secondaire, partie construction (2026-12-14)

Client : `gemini-3.5-flash-lite` via `CONTEXT_API_KEY` (API Gemini Developer). Aucun cache. Tiers de contrôle non lu.
Le LLM n'intervient que sur les 24 tours que les règles ne savent pas traiter (27 % des relances).

| Tours LLM (24) | Repli déterministe | LLM, 1er passage | LLM + 2 garde-fous |
|---|---|---|---|
| justes | 14 | 19 | **24** |
| fuites | 0 | 0 | 0 |
| tous tours (119) | 0,888 | 0,944 | **1,0** |

**Erreurs du 1er passage :**
- dans 4 cas sur 5, le modèle **oublie la période active** sur une relance qui n'en nomme pas :
  « Et au premier trimestre ? » et « par rapport à 2024 » perdent 2025 ;
- dans 1 cas sur 5, il **tranche lui-même un référent ambigu** : « Pourquoi a-t-il baissé ? » avec LVMH et Safran
  actifs, au lieu de demander laquelle (décision D1).

**Garde-fous ajoutés, appliqués par le code après le modèle :**
- période active reprise si la réécriture l'a perdue, et si le message ne nomme ni société ni nouvelle période,
  hors comparaison ;
- pronom singulier avec plusieurs sociétés actives : clarification directe, sans appel au modèle ;
- après une précision de l'utilisateur, le modèle ne peut pas redemander : repli déterministe.

Ces corrections ont été mises au point sur la partie construction : le score de 1,0 est optimiste. Seul le
tiers de contrôle, plus tard, mesurera leur généralisation.

**Coût :**
- 24 appels, environ 14 800 tokens ;
- latence médiane de 2,4 s par appel ;
- maximum de 27 s, dû à des 503 du service avec nouvel essai.

**Nouvelles mesures** de `conversation_eval` :
- `cumulative` : tokens et latence cumulés de toutes les tâches du client secondaire ;
- `propagation` : échecs au tour qui suit un échec, et plus longue série d'échecs consécutifs.

## 12. Première comparaison des stratégies : passage non retenu (2026-12-14)

**Configurations** (conversations longues, client secondaire réel, 381 appels) :
- `sliding_window` à 16 000 tokens ;
- les trois stratégies à 800 tokens ;
- `rolling_summary` avec un résumé de 250, 500 et 1 000 tokens.

Ce passage a révélé **trois défauts du banc**. Ses chiffres ne sont donc pas retenus pour comparer les stratégies :
1. **Réponses simulées.** Chaque relance reprenait la réponse de la question d'origine : « Et pour LVMH ? » affichait
   une réponse sur Safran. Désormais, seul un tour dont la question a sa propre réponse v5 la reçoit (46 tours sur
   112), les autres une réponse neutre. Les annotations ne changent pas ; le jeu est regelé.
2. **Plafond de sortie.** Le résumé et l'état étaient limités à 900 tokens. Le JSON tronqué était refusé :
   26 états sur 112 et 7 à 9 compressions tombaient en repli déterministe, d'autant plus que le résumé visé était
   grand. Le plafond vaut maintenant 2 × la taille visée + 600 ; `trim_summary` impose ensuite la taille.
3. **Taille visée absente du prompt.** Le résumé et l'état l'indiquent maintenant, avec ce qu'il faut garder en
   priorité.

**Tendances, sous réserve du nouveau passage :**
- les rappels de la question du début réussissent quand l'historique la contient encore : 4/4 avec la fenêtre
  complète, 0/4 avec la fenêtre à 800 tokens ;
- « reprends la première question pour 2024 » et « même sujet, autre société » échouent souvent, même avec tout
  l'historique : le modèle choisit une autre question ou perd la période d'origine ;
- `window_state` coûte environ 4 fois plus d'appels et 2,3 fois plus de tokens que `rolling_summary`.

**À relancer avec le quota du jour suivant** (844 appels pour la grille complète, donc en deux jours ; le script
s'arrête de lui-même avant de dépasser le quota et reprend où il s'est arrêté) :

    python -m eval.compare_strategies --llm --budgets 16000 800 --summary-tokens 500
    python -m eval.compare_strategies --llm --budgets 800 --summary-tokens 250 1000

## 13. État au 2026-12-14 : expériences suspendues

**Conservé**
- Les trois stratégies interchangeables : `sliding_window`, `rolling_summary` et `window_state`.
- **`rolling_summary` reste la stratégie par défaut, à titre provisoire** : aucune comparaison valide ne la départage
  encore des deux autres.
- Le budget d'historique de 16 000 tokens, configurable.
- La taille du résumé, 500 tokens par défaut, n'est pas encore fixée par l'expérience.

**Résultats exploitables**
- Reformulation réelle sur la partie construction (section 11) :
  - le LLM traite 27 % des relances, celles que les règles ne savent pas résoudre ;
  - il en réussit 19 sur 24 seul, contre 14 pour le repli déterministe, et 24 avec les garde-fous du code ;
  - aucune fuite ;
  - latence médiane de 2,4 s par appel.
- Les erreurs du modèle, toutes corrigées par le code :
  - période active oubliée ;
  - référent ambigu tranché à la place de l'utilisateur.

**Limites**
- Les garde-fous ont été réglés sur la partie construction : le score de 24/24 est optimiste et le tiers de
  contrôle n'a pas été lu.
- Comparaison des stratégies (section 12) :
  - le premier passage est biaisé par trois défauts du banc, depuis corrigés ;
  - les tendances observées restent des indices, pas des résultats ;
  - aucun passage n'a encore été fait avec le banc corrigé.
- Conversations longues :
  - 4 conversations seulement, construites à partir de la partie construction ;
  - 16 rappels annotés ;
  - réponses simulées, aucune génération réelle.
- À 16 000 tokens, ces conversations tiennent entières (environ 2 300 tokens au plus). Seul un budget réduit,
  800 tokens, met les stratégies sous pression.
- Le quota local du client secondaire est de 500 requêtes par jour. La grille complète en demande 844.

**Reprendre**
```bash
python -m eval.conversation_eval --split construction --llm              # reformulation reelle, ~24 appels
python -m eval.compare_strategies --dry                                   # cout exact de la grille, sans reseau
python -m eval.compare_strategies --llm --budgets 16000 800 --summary-tokens 500
python -m eval.compare_strategies --llm --budgets 800 --summary-tokens 250 1000
```
- Les commandes `compare_strategies` reprennent là où elles se sont arrêtées : les configurations déjà mesurées
  dans `results/history_strategies/<modele>/` sont sautées, et le script s'arrête avant de dépasser le quota.
- Toujours avec `PYTHONPATH=.`.
- Aucun cache n'intervient dans ces évaluations.
- Le tiers de contrôle n'est à lancer qu'une fois la stratégie et la taille du résumé fixées.

## 14. Gemma 4 26B A4B comme client secondaire : validation inachevée (2026-12-14)

**Modèle**
- `gemma-4-26b-a4b-it`, appelé avec la même clé `CONTEXT_API_KEY`, via l'API Gemini Developer.
- Limites de l'offre gratuite, d'après AI Studio : 30 requêtes/min, 16 000 tokens/min, 14 400 requêtes/jour.

**Adaptations**
- Les limites sont propres à chaque modèle (`CONTEXT_LIMITS` dans `src/config.py`). `CONTEXT_RPM/TPM/RPD` ne
  s'appliquent qu'au modèle par défaut.
- Le journal d'usage reste commun aux modèles, mais le quota est compté séparément pour chacun.
- Gemma ne reçoit ni consigne système ni JSON contraint : les consignes et le schéma Pydantic passent dans le
  message, puis `parse_json` valide la réponse contre le même schéma.
- La reformulation, la compression et l'état gardent leurs schémas, ainsi que tous les garde-fous du code.
- Gemma a 2 048 tokens de sortie en plus (`GEMMA_OUTPUT_RESERVE`), comptés dans le limiteur.
- `--model` choisit le modèle dans `conversation_eval` et `compare_strategies`.
- Les résultats sont rangés par modèle :
  - `results/conversation_dev/<modele>/` (le passage Gemini y a été déplacé) ;
  - `results/history_strategies/<modele>/`.

**Validation, 3 appels**

| Tâche | Résultat |
|---|---|
| Reformulation | statut 200, mais 253 tokens de sortie pour un plafond de 256 : JSON tronqué, repli déterministe |
| État structuré | statut 200, mais 1 597 tokens pour un plafond de 1 600 : JSON tronqué, repli déterministe |
| Diagnostic (reformulation, plafond de 4 096) | 503, modèle surchargé |
| Compression | non testée : le scénario n'avait rien à compresser |

**Conclusion provisoire**
- La clé et l'API acceptent Gemma.
- Les sorties de Gemma sont bien plus longues que celles de Gemini à tâche égale. Cause probable : un
  raisonnement interne compté dans la sortie, ou une réponse bavarde. Ce n'est pas vérifié.
- La réserve de sortie est une hypothèse qui reste à tester.
- Avec 16 000 tokens/min, la réserve limite le débit réel à quelques appels par minute.

**Reprendre la validation**
- Rejouer les trois tâches avec la réserve, toujours en trois appels.
- Au premier succès, regarder si la sortie contient un raisonnement.

## 15. Première sélection de modèles alternatifs pour le client secondaire (2026-12-15)

`eval/context_models.py` fait au plus 8 requêtes par modèle, nouveaux essais compris :
- 5 reformulations difficiles parmi les 24 confiées au LLM sur la partie construction : `c11.2`, `c26.3`, `c40.2`,
  `c08.3`, `c43.4`. Ce sont des échecs du premier passage Gemini (période perdue) ou du repli déterministe
  (référence à une réponse, comparaison) ;
- une compression ;
- une mise à jour de l'état structuré.

Les tours précédant chaque cas sont rejoués sans appel, à partir des reformulations Gemini déjà obtenues. Les
résultats sont rangés dans `results/context_models/<fournisseur>/<modele>.json`.

**Fournisseurs**
- Adaptateur générique `OpenAICompatProvider` (httpx, mode JSON et schéma Pydantic dans la consigne) : un nouveau
  fournisseur demande une seule ligne dans `OPENAI_COMPAT`.
- Groq : clé `GROQ_API_KEY`.
- Les limites sont propres à chaque modèle, avec désormais un quota de tokens par jour (`CONTEXT_MODELS`).

| Modèle | Reformulation | Sans correction du code | JSON valide | Compression | État | Latence méd. | Tokens entrée / sortie |
|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite (référence, déjà mesurée) | 5/5 | 5/5 | 5/5 | — | — | 1,6 s | 2 905 / 198 |
| Groq `openai/gpt-oss-20b` | **5/5** | **5/5** | 7/7 | oui | oui | 0,6 s | 6 144 / 1 413 |
| Groq `qwen/qwen3.8-27b` | **5/5** | 4/5 | 7/7 | oui | oui | **0,3 s** | 5 912 / 1 356 |
| Groq `openai/gpt-oss-120b` | 4/5 | 4/5 | 7/7 | oui | oui | 1,1 s | 6 144 / 1 833 |
| AI Studio `gemma-4-31b-it` | 4/5 | 4/5 | 4/7 | échec | échec | 43 s | 2 590 / 2 978 |
| AI Studio `gemma-4-26b-a4b-it` | 1/5 | 1/5 | 1/7 | échec | échec | 26 s | 668 / 814 |

**Lecture**
- **Groq** : les trois modèles sont disponibles, avec un JSON valide à chaque appel. Compression et état gardent
  toutes les sociétés attendues.
  - `gpt-oss-120b` demande une précision sur « Lequel a le plus augmenté ? » (`c43.4`), alors que la comparaison
    des deux sociétés actives était attendue.
  - `qwen3.8-27b` a eu besoin d'une fois de la reprise de période par le code.
- **Gemma** : la plupart des requêtes ont échoué en 503 (modèle surchargé), et le plafond de 8 requêtes a été
  atteint avant la compression et l'état.
  - Quand Gemma répond, son JSON est valide, mais il produit environ 730 tokens pour une seule question
    reformulée, ce qui suggère un raisonnement interne compté dans la sortie.
  - Il met de 30 à 70 s par réponse, ce qui le rend inutilisable en interactif aujourd'hui.

**Limites**
- 5 cas et 1 appel par tâche : c'est une présélection, pas une mesure.
- Les tokens d'entrée de Groq incluent le schéma JSON placé dans la consigne. Les tokens de sortie incluent un
  raisonnement court (`reasoning_effort` « low », « none » pour Qwen).
- Le quota de Groq est de 100 requêtes par jour et par modèle, contre 844 pour la grille complète de stratégies.

**Reprendre**
```bash
python -m eval.context_models --table                        # tableau, sans appel
python -m eval.context_models --model openai/gpt-oss-20b --force
```

## 16. Modèle de contextualisation adopté provisoirement (2026-12-15)

**Configuration**
- `CONTEXT_MODEL=openai/gpt-oss-20b`, via Groq avec la clé `GROQ_API_KEY`.
- Alternative : `gemini-3.5-flash-lite`, avec la clé `CONTEXT_API_KEY`.
- Les cinq modèles testés restent dans `CONTEXT_MODELS`. Chaque modèle a ses propres limites ; `CONTEXT_RPM`,
  `CONTEXT_TPM` et `CONTEXT_RPD` ne sont plus lus.
- Le générateur RAG reste Gemini.

**Intégration dans l'API**
- `Backend.context_llm()` choisit la clé selon le fournisseur.
- Clé absente ou modèle inconnu : aucun client, donc règles et repli déterministe seulement.
- `/health` expose `context.client` : modèle, fournisseur, variable de clé, limites, compteur local du jour en
  requêtes et en tokens.
- `GROQ_API_KEY` est masquée dans les journaux.

**Intégration dans l'interface** : la colonne Service affiche le modèle, le fournisseur et le compteur.

**Test réel, trois tours** (API puis interface) :

| Tour | Message | Route | Résultat |
|---|---|---|---|
| 1 | « Quelle est la marge opérationnelle de Safran en 2025 ? » | `autonome` | |
| 2 | « Et pour LVMH ? » | `regles` | aucun appel |
| 3 | « Pourquoi a-t-elle évolué ainsi par rapport à 2024 ? » | `llm` | « Pourquoi la marge opérationnelle de LVMH en 2025 a-t-elle évolué ainsi par rapport à 2024 ? » |

- Coût du tour 3 : 1 appel Groq, 332 ms, 818 tokens en entrée et 118 en sortie.
- Le compteur local passe de 7 à 8 dans `/health`, puis à 9 après le même parcours dans l'interface.
- Les réponses du RAG viennent de Gemini, puis du cache lors du parcours dans l'interface.

**Erreur réelle testée** : avec une clé Groq invalide, le résultat est un repli déterministe (`erreur : RuntimeError`).
La question reste exploitable, et aucune clé n'apparaît dans les journaux.

**Démarrer et changer de modèle** : voir le README, section Interface.
