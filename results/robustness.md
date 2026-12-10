# Robustesse sémantique du retrieval aux reformulations

Script : `eval/robustness.py` (indépendant, pipeline et index ES inchangés). Tables complètes : `results/robustness/tables.md`.

## Protocole

- 178 questions (80 Claude + 98 utilisateur, jeu de développement) × 3 reformulations : `syn` (synonymes), `syntax` (ordre des mots), `concept` (idée dite autrement, sans le jargon). Fichier : `eval/questions_paraphrases.jsonl` (534 lignes). Même réponse et mêmes pages attendues que l'originale.
- Même corpus pour toutes les configs : 14 036 chunks des 5 rapports, variante `raw` (chunk seul) et `ctx` (contexte LLM + chunk). Aucun filtre entreprise.
- BM25 (k1 1,2, b 0,75, analyseur français d'ES), e5-small, e5-base, BGE-M3 (dense seul), RRF (k 60, 50 candidats). Recherche cosinus exacte.
- Métriques page : Hit@K, Recall@K, MRR@20, nDCG@K. IC 95 % : bootstrap groupé par question originale (les 3 reformulations moyennées par question, 10 000 tirages).

## Résultats clés (Hit@10)

| Config | Originale | Moy. reform. | Concept | Dégradation |
|---|---|---|---|---|
| BM25 raw | 0.831 | 0.627 | 0.388 | -0.204 [-0.243, -0.165] |
| BM25 ctx | 0.860 | 0.616 | 0.365 | -0.243 [-0.285, -0.202] |
| e5-base raw | 0.730 | 0.646 | 0.528 | -0.084 [-0.120, -0.047] |
| BGE-M3 raw | 0.764 | 0.708 | 0.635 | -0.056 [-0.094, -0.021] |
| BGE-M3 ctx | 0.758 | 0.706 | 0.629 | -0.052 [-0.082, -0.022] |
| RRF BGE-M3 raw | 0.865 | 0.725 | 0.567 | -0.140 [-0.178, -0.103] |
| RRF BGE-M3 ctx | 0.876 | **0.743** | 0.601 | -0.133 [-0.174, -0.094] |

Recouvrement lexical requête / chunk pertinent : 0.78 (originale), 0.63 (syn), 0.73 (syntax), 0.46 (concept). BM25 : Hit@10 0.21 si recouvrement < 0,5, 0.81 sinon.

## Conclusions

1. **Le soupçon est confirmé.** Les questions originales partagent beaucoup de mots avec les pages. BM25 perd 20 points de Hit@10 en moyenne et 44 points sur les reformulations conceptuelles. Le dense perd 5 à 11 points.
2. **Sur les originales, BM25 reste meilleur que tout dense seul** (BGE-M3 -0.067 [-0.135, -0.005]). On l'assume.
3. **Sur les reformulations, BGE-M3 seul dépasse BM25** (+0.081 [+0.022, +0.137]). e5-base est à égalité, e5-small en dessous.
4. **La RRF BM25 + BGE-M3 est la plus robuste au global.** Elle égale BM25 sur les originales (+0.017, IC qui contient 0) et le bat sur les reformulations (+0.127 [+0.086, +0.169]). Sur les reformulations conceptuelles seules, BGE-M3 seul fait mieux que la RRF (0.635 contre 0.601) : BM25 ajoute alors du bruit.
5. **Le contexte LLM n'aide pas la robustesse.** ctx − raw sur les reformulations : tous les IC contiennent 0.
6. **Latence P50 :** BM25 0,9 ms, e5-small 7 ms, e5-base 12 ms, BGE-M3 33 ms (encodage MPS + cosinus exact). Tous acceptables.

## Où le dense résiste mieux

BGE-M3 raw trouve 70 requêtes reformulées que BM25 rate alors que BM25 trouvait l'originale. L'inverse arrive 16 fois. Ce sont surtout des reformulations conceptuelles où le mot-clé du rapport disparaît :

- « collaborateurs » devient « personnes qui travaillent » (lvmh-02) ;
- « garanties » devient « somme engagée à couvrir si les prêts n'étaient pas remboursés » (tte-12) ;
- « scope 3 » devient « pollution liée aux fournisseurs et à l'usage des produits » (u-saf-10) ;
- « nommé » devient « désigné » (sch-10, syn).

Dans l'autre sens, BM25 garde l'avantage quand un nom propre ou un chiffre précis reste dans la question (Coursera pour sch-09, montants BNP). Le dense dilue alors ce signal.

## Limites

- **Reformulations écrites par Claude**, sans regarder les pages sources. Pour les 80 questions Claude, Claude avait vu les passages plus tôt dans le projet, donc une fuite de vocabulaire est possible. Les tendances sont les mêmes sur les 98 questions utilisateur (voir `tables.md`).
- Les reformulations conceptuelles sont plus vagues par nature. Certaines sont peut-être un peu plus dures qu'une vraie question d'utilisateur. Elles mesurent un pire cas, pas la distribution réelle des questions.
- Pas de validation humaine des 534 reformulations : à relire avant tout usage comme jeu de test.
- BGE-M3 en dense seul : pas de sortie sparse ni multi-vecteurs (il faudrait FlagEmbedding).
- 178 questions = jeu de développement. Aucun choix de modèle ne doit être figé sur ce seul jeu.
- Sans filtre entreprise : environ 22 % d'erreurs viennent de la mauvaise entreprise (voir `ablation_ctx.md`).
