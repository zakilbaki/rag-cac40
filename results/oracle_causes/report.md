# Oracle « passages vérifiés » : 20 échecs de v5 sur le jeu de développement

Généré par `eval/oracle_causes.py`. Analyse et propositions : `results/analyse_causale_oracle.md`.

Cas : bnp-02, tte-09, u-saf-09, u-tte-06, u-lvmh-12, u-lvmh-13, u-lvmh-15, u-saf-07, u-saf-20, u-sch-15, u-bnp-17, u-lvmh-20, u-saf-06, u-sch-17, u-tte-18, u-lvmh-09, u-saf-15, u-sch-20, u-tte-16, u-lvmh-01.

Témoins (réussites v5) : u-bnp-14, lvmh-13, saf-14, sch-02, tte-10.

## Mesures (cas en échec)

| Mesure | v4 | v5 | Oracle | Oracle − v5 [IC 95 %] | Oracle − v4 |
|---|---|---|---|---|---|
| Correctness (faits) | 88% [67% ; 98%] (n = 13) | 87% [69% ; 98%] (n = 14) | 99% [96% ; 100%] (n = 19) | +13 pts [+2 ; +31] (n = 14) | +12 pts [+2 ; +33] (n = 13) |
| Correctness (questions) | 69% [46% ; 92%] (n = 13) | 71% [50% ; 93%] (n = 14) | 84% [68% ; 100%] (n = 19) | +14 pts [-14 ; +43] (n = 14) | +15 pts [-15 ; +46] (n = 13) |
| Completeness | 43% [24% ; 57%] (n = 18) | 37% [21% ; 49%] (n = 20) | 74% [55% ; 92%] (n = 20) | +37 pts [+18 ; +60] (n = 20) | +35 pts [+10 ; +62] (n = 20) |
| Réussite (juste et complète) | 1 / 20 | 0 / 20 | 13 / 20 | +65 pts [+45 ; +85] (n = 20) | +60 pts [+35 ; +85] (n = 20) |

## Mesures (témoins)

| Mesure | v4 | v5 | Oracle | Oracle − v5 | Oracle − v4 |
|---|---|---|---|---|---|
| Correctness (faits) | 100% [100% ; 100%] (n = 3) | 100% [100% ; 100%] (n = 5) | 100% [100% ; 100%] (n = 5) | +0 pts [+0 ; +0] (n = 5) | +0 pts [+0 ; +0] (n = 3) |
| Correctness (questions) | 100% [100% ; 100%] (n = 3) | 100% [100% ; 100%] (n = 5) | 100% [100% ; 100%] (n = 5) | +0 pts [+0 ; +0] (n = 5) | +0 pts [+0 ; +0] (n = 3) |
| Completeness | 50% [12% ; 100%] (n = 5) | 100% [100% ; 100%] (n = 5) | 100% [100% ; 100%] (n = 5) | +0 pts [+0 ; +0] (n = 5) | +50 pts [+0 ; +88] (n = 5) |
| Réussite (juste et complète) | 3 / 5 | 5 / 5 | 5 / 5 | +0 pts [+0 ; +0] (n = 5) | +40 pts [+0 ; +80] (n = 5) |

Correctness : questions répondues (écart apparié sur les questions répondues dans les deux runs). Completeness : toutes les questions. Bootstrap apparié, 10 000 tirages, graine 0.

## Causes des faits requis manqués par v5

| Cause | Faits | dont chiffrés | Valeur fausse | Absents | Corrigés par l'Oracle |
|---|---|---|---|---|---|
| abstention | 8 | 5 | 0 | 8 | 6 |
| génération : omission | 5 | 3 | 0 | 5 | 1 |
| extraction des tableaux | 6 | 2 | 2 | 4 | 2 |
| extraction du texte | 1 | 1 | 0 | 1 | 0 |
| retrieval | 15 | 15 | 1 | 14 | 13 |
| reranking | 17 | 12 | 0 | 17 | 15 |
| annotation à revoir | 1 | 1 | 1 | 0 | 0 |
| **Total** | 53 | 39 | 4 | 49 | 37 |

## Questions

| Id | Société | Niveau | Statut v5 → Oracle | Faits requis v5 → Oracle | Cause dominante |
|---|---|---|---|---|---|
| bnp-02 | BNP Paribas | — | answer → answer | 0/1 → 1/1 | retrieval |
| tte-09 | TotalEnergies | — | answer → partial | 0/1 → 0/1 | annotation à revoir |
| u-saf-09 | Safran | tableau | answer → answer | 2/4 → 4/4 | extraction des tableaux |
| u-tte-06 | TotalEnergies | tableau | partial → answer | 0/3 → 3/3 | retrieval |
| u-lvmh-12 | LVMH | contexte | abstain → answer | 0/4 → 4/4 | abstention |
| u-lvmh-13 | LVMH | contexte | clarify → answer | 0/2 → 2/2 | abstention |
| u-lvmh-15 | LVMH | contexte | clarify → partial | 0/2 → 2/2 | abstention |
| u-saf-07 | Safran | tableau | abstain → answer | 0/4 → 3/4 | reranking |
| u-saf-20 | Safran | multi-hop | abstain → abstain | 0/6 → 0/6 | abstention |
| u-sch-15 | Schneider Electric | tableau | abstain → answer | 0/3 → 3/3 | reranking |
| u-bnp-17 | BNP Paribas | — | partial → answer | 1/3 → 3/3 | retrieval |
| u-lvmh-20 | LVMH | multi-hop | partial → partial | 8/15 → 9/15 | génération : omission |
| u-saf-06 | Safran | tableau | partial → answer | 8/12 → 12/12 | retrieval |
| u-sch-17 | Schneider Electric | multi-hop | partial → partial | 3/6 → 0/6 | extraction des tableaux |
| u-tte-18 | TotalEnergies | multi-hop | answer → answer | 2/3 → 3/3 | retrieval |
| u-lvmh-09 | LVMH | tableau | partial → answer | 2/3 → 3/3 | reranking |
| u-saf-15 | Safran | contexte | partial → answer | 1/2 → 1/2 | génération : omission |
| u-sch-20 | Schneider Electric | multi-hop | partial → partial | 1/4 → 3/4 | retrieval |
| u-tte-16 | TotalEnergies | multi-hop | partial → partial | 2/3 → 3/3 | génération : omission |
| u-lvmh-01 | LVMH | factuel | answer → answer | 1/3 → 3/3 | retrieval |

## Faits manqués par v5

| Fait | Type | v5 | Cause retenue (diagnostic automatique) | Trace (valeur : page, chunks, candidat, transmis) | Oracle | Lecture |
|---|---|---|---|---|---|---|
| bnp-02#1 | number | incorrect (juge : dans le contexte) | retrieval | 5 : page text, 4 chunk(s), profond, ailleurs dans le contexte | correct | confirmée (corrigé par l'oracle) |
| tte-09#1 | number | incorrect (juge : dans le contexte) | annotation à revoir (génération : valeur erronée) | 7760062 : page text, 1 chunk(s), candidat, transmis | absent | à relire<br>Relecture : question sans année : la p. 440 liste plusieurs augmentations de capital (7 760 062 et 10 251 337 actions) ; v5 cite celle de juin 2025 (10 572 824), l'Oracle les deux |
| u-saf-09#3 | number | incorrect (juge : dans le contexte) | extraction des tableaux (génération : valeur erronée) | 5.55 : page tables, 1 chunk(s) tableau, profond, ailleurs dans le contexte | correct | confirmée (corrigé par l'oracle)<br>Relecture : deux camemberts côte à côte (p. 235 et 290) aplatis : « 8,57 % Salariés » précède « 5,55 % Salariés » ; v5 inverse capital et droits de vote, l'Oracle (p. 486) non |
| u-saf-09#4 | number | incorrect (juge : dans le contexte) | extraction des tableaux (génération : valeur erronée) | 8.57 : page tables, 1 chunk(s) tableau, profond, ailleurs dans le contexte | correct | confirmée (corrigé par l'oracle)<br>Relecture : idem u-saf-09#3 |
| u-tte-06#1 | number | absent (juge : dans le contexte) | retrieval | 237128 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-tte-06#2 | number | absent (juge : dans le contexte) | retrieval | 214550 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-tte-06#3 | number | absent (juge : dans le contexte) | retrieval | 201196 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-12#1 | number | absent (juge : dans le contexte) | abstention | 5 : page tables/text, 9 chunk(s) tableau, candidat, transmis | correct | corrigé par l'oracle (contexte plus court et ciblé) |
| u-lvmh-12#2 | number | absent (juge : dans le contexte) | abstention | 1 : page tables/text, 12 chunk(s) tableau, candidat, transmis | correct | corrigé par l'oracle (contexte plus court et ciblé) |
| u-lvmh-12#3 | number | absent | reranking | 3 : page tables/text, 13 chunk(s) tableau, candidat, transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-12#5 | text | absent | reranking | texte : page n/a, 15 chunk(s) tableau, candidat, transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-13#1 | number | absent (juge : dans le contexte) | abstention | 19 : page tables, 2 chunk(s) tableau, candidat, transmis | correct | corrigé par l'oracle (contexte plus court et ciblé) |
| u-lvmh-13#2 | number | absent (juge : dans le contexte) | abstention | 9.4 : page tables, 1 chunk(s) tableau, candidat, transmis | correct | corrigé par l'oracle (contexte plus court et ciblé) |
| u-lvmh-15#1 | text | absent (juge : dans le contexte) | abstention | texte : page n/a, 6 chunk(s) tableau, candidat, transmis | correct | corrigé par l'oracle (contexte plus court et ciblé)<br>Relecture : le modèle répond juste (statut answer, 2 affirmations vérifiées sur LVMH) ; le graphe impose une clarification : question sans société, contexte à 4 sociétés |
| u-lvmh-15#3 | number | absent (juge : dans le contexte) | abstention | 1667 : page tables, 2 chunk(s) tableau, candidat, transmis | correct | corrigé par l'oracle (contexte plus court et ciblé)<br>Relecture : idem u-lvmh-15#1 |
| u-saf-07#1 | text | absent | extraction des tableaux (reranking) | texte : page n/a, 6 chunk(s) tableau, candidat, transmis | incorrect | non confirmée (échec aussi avec l'oracle)<br>Relecture : p. 73 : la ligne d'en-tête des divisions est perdue (colonnes « 2024 | 2025 » sans nom) ; l'Oracle désigne Propulsion au lieu d'Équipements & Défense. v5 : passage écarté par le reranking |
| u-saf-07#2 | number | absent | reranking | 569 : page tables, 2 chunk(s) tableau, candidat, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-saf-07#3 | number | absent | reranking | 1093 : page tables, 1 chunk(s) tableau, candidat, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-saf-07#4 | computed | absent | reranking | 1093 : page tables, 1 chunk(s) tableau, candidat, non transmis<br>569 : page tables, 2 chunk(s) tableau, candidat, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-saf-20#1 | number | absent (juge : dans le contexte) | reranking | 63.4 : page text, 1 chunk(s) tableau, candidat, non transmis | absent | non confirmée (échec aussi avec l'oracle) |
| u-saf-20#2 | number | absent (juge : dans le contexte) | reranking | 72.6 : page text, 1 chunk(s) tableau, candidat, non transmis | absent | non confirmée (échec aussi avec l'oracle) |
| u-saf-20#4 | number | absent (juge : dans le contexte) | retrieval | 5.05 : page tables, 1 chunk(s) tableau, profond, non transmis | absent | non confirmée (échec aussi avec l'oracle) |
| u-saf-20#5 | number | absent (juge : dans le contexte) | retrieval | 4.67 : page tables, 1 chunk(s) tableau, profond, non transmis | absent | non confirmée (échec aussi avec l'oracle) |
| u-saf-20#7 | text | absent (juge : dans le contexte) | abstention | texte : page n/a, 34 chunk(s) tableau, candidat, transmis | absent | confirmée (échec aussi avec l'oracle) |
| u-saf-20#8 | text | absent (juge : dans le contexte) | abstention | texte : page n/a, 34 chunk(s) tableau, candidat, transmis | absent | confirmée (échec aussi avec l'oracle) |
| u-sch-15#1 | number | absent | reranking | 198 : page tables, 2 chunk(s) tableau, candidat, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-sch-15#2 | text | absent | reranking | texte : page n/a, 7 chunk(s) tableau, candidat, transmis | correct | confirmée (corrigé par l'oracle) |
| u-sch-15#3 | number | absent | reranking | 62 : page tables, 2 chunk(s) tableau, candidat, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-bnp-17#1 | number | absent (juge : dans le contexte) | reranking | 12858 : page tables, 1 chunk(s) tableau, candidat, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-bnp-17#3 | number | absent (juge : dans le contexte) | retrieval | 10254 : page tables, 1 chunk(s) tableau, hors candidats, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-20#7 | number | absent (juge : dans le contexte) | retrieval | 22.9 : page tables, 2 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-20#10 | number | absent | génération : omission (reranking) | 48.7 : page tables, 1 chunk(s) tableau, candidat, non transmis | absent | confirmée (échec aussi avec l'oracle)<br>Relecture : le chunk LVMH-2025-00021 (p. 12-13, parts de marché Hennessy) est transmis au 1er passage, omis par la réponse (15 faits), puis écarté par la fusion du 2e passage ; l'Oracle l'omet aussi |
| u-lvmh-20#11 | number | absent | génération : omission (reranking) | 53.7 : page tables, 1 chunk(s) tableau, candidat, non transmis | absent | confirmée (échec aussi avec l'oracle)<br>Relecture : idem u-lvmh-20#10 |
| u-lvmh-20#12 | number | absent | génération : omission (reranking) | 47.9 : page tables, 1 chunk(s) tableau, candidat, non transmis | absent | confirmée (échec aussi avec l'oracle)<br>Relecture : idem u-lvmh-20#10 |
| u-lvmh-20#13 | text | absent | reranking | texte : page n/a, 18 chunk(s) tableau, candidat, transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-20#14 | text | absent | reranking | texte : page n/a, 18 chunk(s) tableau, candidat, transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-20#15 | text | absent | reranking | texte : page n/a, 18 chunk(s) tableau, candidat, transmis | correct | confirmée (corrigé par l'oracle) |
| u-saf-06#3 | number | absent | retrieval | 2819 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-saf-06#4 | number | absent | retrieval | 3600 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-saf-06#11 | number | absent | reranking | 27 : page tables, 2 chunk(s) tableau, candidat, ailleurs dans le contexte | correct | confirmée (corrigé par l'oracle) |
| u-saf-06#12 | number | absent | retrieval | 108 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-sch-17#1 | text | absent (juge : dans le contexte) | extraction des tableaux (génération : omission) | texte : page n/a, 6 chunk(s) tableau, candidat, transmis | absent | non confirmée (échec aussi avec l'oracle)<br>Relecture : tableau SSI p. 36 : colonne « Progrès en 2025 » extraite à « 0 % » ; les résultats (862 M, 56 %, 75 %) ne sont que sur la page de chiffres clés, sans libellé apparié |
| u-sch-17#4 | text | absent (juge : dans le contexte) | extraction des tableaux (génération : omission) | texte : page n/a, 6 chunk(s) tableau, candidat, transmis | absent | non confirmée (échec aussi avec l'oracle)<br>Relecture : idem u-sch-17#1 |
| u-sch-17#7 | text | absent (juge : dans le contexte) | extraction des tableaux (génération : omission) | texte : page n/a, 6 chunk(s) tableau, candidat, transmis | absent | non confirmée (échec aussi avec l'oracle)<br>Relecture : idem u-sch-17#1 |
| u-tte-18#2 | number | absent (juge : dans le contexte) | retrieval | 8.1 : page text, 1 chunk(s), hors candidats, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-09#1 | number | absent | reranking | 48.7 : page tables, 1 chunk(s) tableau, candidat, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-saf-15#2 | text | absent (juge : dans le contexte) | génération : omission | texte : page n/a, 7 chunk(s) tableau, candidat, transmis | absent | confirmée (échec aussi avec l'oracle) |
| u-sch-20#2 | number | absent (juge : dans le contexte) | retrieval | 6699 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-sch-20#3 | number | absent (juge : dans le contexte) | extraction du texte | 2472 : page —, 0 chunk(s), hors candidats, non transmis (artefact PDF) | absent | non confirmée (échec aussi avec l'oracle) |
| u-sch-20#5 | number | absent (juge : dans le contexte) | retrieval | 519 : page tables, 1 chunk(s) tableau, profond, non transmis | correct | confirmée (corrigé par l'oracle) |
| u-tte-16#3 | text | absent (juge : dans le contexte) | génération : omission | texte : page n/a, 6 chunk(s) tableau, candidat, transmis | correct | corrigé par l'oracle (contexte plus court et ciblé) |
| u-lvmh-01#3 | number | absent | retrieval | 5 : page tables, 2 chunk(s) tableau, hors candidats, ailleurs dans le contexte | correct | confirmée (corrigé par l'oracle) |
| u-lvmh-01#4 | number | absent | reranking | 1 : page tables/text, 4 chunk(s) tableau, candidat, ailleurs dans le contexte | correct | confirmée (corrigé par l'oracle) |
