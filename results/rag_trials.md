# Essais du RAG standard (Gemini 3.5 Flash-Lite, top 10 chunks, reranker v2-m3)

Code : `src/rag.py`. Essais : `python -m eval.rag_trials` (questions du jeu de développement ou écrites ici, pas du futur jeu de test).

## Bilan

| # | Type | Attendu | Obtenu | Verdict |
|---|---|---|---|---|
| 1 | simple | 51 223 M€ | 51 223 M€, 4 citations | ok |
| 2 | numérique | 0,85 € | 0,85 €, 3 citations | ok |
| 3 | numérique | 211 552 | 211 552 (et 213 932 avec les apprentis) | ok |
| 4 | multi-pages | 3 résultats nets | abstention | **erreur** |
| 5 | multi-pages | pages 238 et 325 | réponse complète, p. 238, 325, 324-325 | ok |
| 6 | comparatif | LVMH et Schneider | abstention | **erreur** |
| 7 | comparatif | Safran et TotalEnergies | Safran 110 778 contre TotalEnergies 101 513 | ok |
| 8 | ambigu | clarification | clarification (le modèle l'a demandée de lui-même) | ok |
| 9 | sans réponse | abstention | abstention | ok |
| 10 | hors corpus | abstention | abstention | ok |

- **Citations** : 0 citation inventée, 0 chiffre absent des extraits cités. Chaque affirmation donne la société, le document, les pages et l'identifiant du chunk.
- **Coût** : médiane de 5 700 tokens d'entrée et 120 de sortie par question. 11 requêtes au total aujourd'hui (1 de test et 10 essais).
- **Latence** : LLM médiane 0,95 s. Recherche médiane 2,4 s, dont le reranker 2,3 s. 4,5 s pour une comparaison (deux reclassements). 13 s au premier appel (chargement des modèles).

## Erreurs

- **Essai 4, abstention à tort.**
  - **Recherche** : la page 202 (comptes consolidés) n'est pas dans le top 10. La page 656 (comptes sociaux) y est.
  - **Modèle** : il s'abstient de tout au lieu de donner la partie prouvée. La règle 6 du prompt système (réponse partielle) n'est pas suivie.
- **Essai 6, comparaison incomplète.**
  - **Recherche** : la recherche filtrée sur LVMH, faite avec la question comparative entière, ne remonte pas le chunk du chiffre d'affaires de LVMH. Les scores LVMH vont de 0.63 à 0.91 seulement.
  - **Modèle** : il s'abstient au lieu de donner Schneider et de signaler que LVMH manque.
- **Pistes, non appliquées** :
  - ajouter un statut de réponse partielle dans la sortie structurée ;
  - pour une comparaison, interroger chaque société avec une question réduite à cette société. C'est une forme de réécriture de requête, à décider plus tard.


## 1. simple (u-bnp-01)

**Question** : Quel est le produit net bancaire du groupe BNP Paribas en 2025 ?  
**Attendu** : 51 223 millions d'euros

Chunks transmis : S1 BNP Paribas p168,169 (1.00), S2 BNP Paribas p156 (1.00), S3 BNP Paribas p154 (1.00), S4 BNP Paribas p169,170 (1.00), S5 BNP Paribas p157,158 (1.00), S6 BNP Paribas p192,193 (1.00), S7 BNP Paribas p154,155 (1.00), S8 BNP Paribas p190,191 (1.00), S9 BNP Paribas p156,157 (1.00), S10 BNP Paribas p306 (1.00)

```
Statut : answer
Réponse : Le produit net bancaire du groupe BNP Paribas s'élève à 51 223 millions d'euros en 2025.
  - Le produit net bancaire du groupe BNP Paribas en 2025 est de 51 223 millions d'euros.  [S1 BNP Paribas, bnpparibas_2025.pdf, p. 168,169, BNP_Paribas-2025-00695; S3 BNP Paribas, bnpparibas_2025.pdf, p. 154, BNP_Paribas-2025-00638; S4 BNP Paribas, bnpparibas_2025.pdf, p. 169,170, BNP_Paribas-2025-00698; S7 BNP Paribas, bnpparibas_2025.pdf, p. 154,155, BNP_Paribas-2025-00639]
Motif : Le produit net bancaire pour 2025 est directement fourni par les documents financiers de BNP Paribas.
Latence : recherche 13223 ms, LLM 992 ms | tokens : 5001 entrée, 160 sortie
```

## 2. numérique (tte-07)

**Question** : Quel est le solde du dividende de TotalEnergies au titre de 2025 ?  
**Attendu** : 0,85 € par action

Chunks transmis : S1 TotalEnergies p495 (1.00), S2 TotalEnergies p57 (1.00), S3 TotalEnergies p51 (1.00), S4 TotalEnergies p425 (1.00), S5 TotalEnergies p425 (1.00), S6 TotalEnergies p426,427 (1.00), S7 TotalEnergies p621 (1.00), S8 TotalEnergies p621,622 (1.00), S9 TotalEnergies p425,426 (1.00), S10 TotalEnergies p478 (0.99)

```
Statut : answer
Réponse : Le solde du dividende ordinaire au titre de l'exercice 2025 de TotalEnergies s'élèvera à 0,85 euro par action (sous réserve de la décision de l'Assemblée générale du 29 mai 2026).
  - Le solde du dividende ordinaire au titre de l'exercice 2025 s'élèvera à 0,85 euro par action.  [S1 TotalEnergies, totalenergies_2025.pdf, p. 495, TotalEnergies-2025-02511; S3 TotalEnergies, totalenergies_2025.pdf, p. 51, TotalEnergies-2025-00208; S4 TotalEnergies, totalenergies_2025.pdf, p. 425, TotalEnergies-2025-02184]
Motif : L'information sur le solde du dividende 2025 de TotalEnergies est clairement indiquée dans plusieurs extraits des documents 2025.
Latence : recherche 2421 ms, LLM 914 ms | tokens : 5725 entrée, 197 sortie
```

## 3. numérique (lvmh-02)

**Question** : Combien de collaborateurs LVMH compte-t-il dans le monde fin 2025 ?  
**Attendu** : 211 552

Chunks transmis : S1 LVMH p35,36 (1.00), S2 LVMH p144 (1.00), S3 LVMH p157 (1.00), S4 LVMH p252 (0.99), S5 LVMH p165,166 (0.98), S6 LVMH p22 (0.93), S7 LVMH p157 (0.93), S8 LVMH p157,158 (0.93), S9 LVMH p158 (0.87), S10 LVMH p19 (0.85)

```
Statut : answer
Réponse : Fin 2025, LVMH compte 211 552 collaborateurs dans le monde hors contrats d'apprentissage et de professionnalisation (ou 213 932 collaborateurs en incluant ces contrats).
  - L'effectif total de LVMH au 31 décembre 2025 est de 213 932 collaborateurs.  [S2 LVMH, lvmh_2025.pdf, p. 144, LVMH-2025-00599]
  - Hors contrats d'apprentissage et de professionnalisation, les effectifs de LVMH sont de 211 552 collaborateurs au 31 décembre 2025.  [S1 LVMH, lvmh_2025.pdf, p. 35,36, LVMH-2025-00108; S2 LVMH, lvmh_2025.pdf, p. 144, LVMH-2025-00599]
Motif : Les extraits fournissent explicitement le nombre total de collaborateurs au 31 décembre 2025 avec et sans les contrats d'apprentissage et de professionnalisation.
Latence : recherche 2359 ms, LLM 1158 ms | tokens : 5566 entrée, 250 sortie
```

## 4. multi-pages (u-bnp-17)

**Question** : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?  
**Attendu** : 12 858 M€ ; part du Groupe 12 2.. ; comptes sociaux

Chunks transmis : S1 BNP Paribas p155 (1.00), S2 BNP Paribas p29,30 (1.00), S3 BNP Paribas p29,30 (0.99), S4 BNP Paribas p204,205 (0.99), S5 BNP Paribas p154,155 (0.99), S6 BNP Paribas p306 (0.99), S7 BNP Paribas p8 (0.99), S8 BNP Paribas p656 (0.99), S9 BNP Paribas p196 (0.99), S10 BNP Paribas p249,250 (0.98)

```
Statut : abstain
Motif : Les extraits fournis ne contiennent pas l'information concernant le résultat net consolidé total (résultat net global incluant les intérêts minoritaires) ni le résultat net des comptes sociaux de BNP Paribas SA pour l'exercice 2025.
Latence : recherche 2407 ms, LLM 1022 ms | tokens : 5569 entrée, 80 sortie
```

## 5. multi-pages (u-lvmh-19)

**Question** : Comment la dette financière nette de LVMH a-t-elle évolué entre 2024 et 2025, et de quelles ressources financières le groupe dispose-t-il ?  
**Attendu** : pages 238 et 325

Chunks transmis : S1 LVMH p326 (1.00), S2 LVMH p376 (0.99), S3 LVMH p326 (0.99), S4 LVMH p440,441 (0.99), S5 LVMH p238 (0.98), S6 LVMH p430,431 (0.97), S7 LVMH p335 (0.97), S8 LVMH p325 (0.97), S9 LVMH p324,325 (0.94), S10 LVMH p439,440 (0.93)

```
Statut : answer
Réponse : À fin décembre 2025, la dette financière nette de LVMH s'élève à 6,9 milliards d'euros, représentant 9,9 % du total des capitaux propres contre 13,3 % à fin 2024 (soit une baisse de 3,4 points). En ce qui concerne ses ressources financières, le groupe dispose de 13,5 milliards d'euros de trésorerie, équivalents de trésorerie et placements financiers, ainsi que de 10,8 milliards d'euros de lignes de crédit confirmées non tirées au 31 décembre 2025.
  - À fin décembre 2025, la dette financière nette s’élève à 6,9 milliards d’euros et représente 9,9 % du total des capitaux propres, contre 13,3 % à fin 2024, soit une baisse de 3,4 points.  [S9 LVMH, lvmh_2025.pdf, p. 324,325, LVMH-2025-01322]
  - Au 31 décembre 2025, le montant de dette financière à moins d’un an avant prise en compte des instruments dérivés, soit 7,9 milliards d’euros, est inférieur au solde de 13,5 milliards d’euros de trésorerie et équivalents, et placements financiers.  [S5 LVMH, lvmh_2025.pdf, p. 238, LVMH-2025-00979]
  - Au 31 décembre 2025, en complément du montant de 13,5 milliards d’euros de trésorerie, équivalents de trésorerie et placements financiers, le Groupe dispose d’un montant de lignes de crédit confirmées non tirées de 10,8 milliards d’euros.  [S8 LVMH, lvmh_2025.pdf, p. 325, LVMH-2025-01324]
Motif : Tous les éléments demandés sur l'évolution de la dette financière nette de LVMH entre 2024 et 2025 et sur ses ressources financières sont disponibles dans les extraits.
Latence : recherche 2396 ms, LLM 1770 ms | tokens : 6038 entrée, 492 sortie
```

## 6. comparatif

**Question** : Compare le chiffre d'affaires 2025 de LVMH et celui de Schneider Electric.  
**Attendu** : deux sociétés citées

Chunks transmis : S1 LVMH p229 (0.91), S2 Schneider Electric p18,19 (0.98), S3 LVMH p334,335 (0.76), S4 Schneider Electric p41,42 (0.97), S5 LVMH p331,332,333,334 (0.69), S6 Schneider Electric p553,554 (0.95), S7 LVMH p370,371 (0.67), S8 Schneider Electric p505 (0.95), S9 LVMH p137,138 (0.63), S10 Schneider Electric p456,457 (0.94)

```
Statut : abstain
Motif : Les extraits fournis ne contiennent pas le chiffre d'affaires 2025 de LVMH.
Latence : recherche 4562 ms, LLM 709 ms | tokens : 5746 entrée, 52 sortie
```

## 7. comparatif

**Question** : Entre Safran et TotalEnergies, quelle société comptait le plus de collaborateurs fin 2025 ?  
**Attendu** : deux sociétés citées

Chunks transmis : S1 Safran p411,412 (1.00), S2 TotalEnergies p6 (0.98), S3 Safran p11,12 (0.97), S4 TotalEnergies p6 (0.89), S5 Safran p412 (0.91), S6 TotalEnergies p635,636 (0.89), S7 Safran p12,13 (0.90), S8 TotalEnergies p11,12,13 (0.88), S9 Safran p3,4,5 (0.89), S10 TotalEnergies p119,120 (0.87)

```
Statut : answer
Réponse : Fin 2025, Safran comptait le plus de collaborateurs avec plus de 110 000 salariés (ou 110 778 salariés selon les détails du rapport), tandis que TotalEnergies en comptait 101 513.
  - Au 31 décembre 2025, Safran compte plus de 110 000 salariés (110 778 salariés au total selon le tableau de l'état de durabilité).  [S1 Safran, safran_2025.pdf, p. 411,412, Safran-2025-01543; S5 Safran, safran_2025.pdf, p. 412, Safran-2025-01544; S9 Safran, safran_2025.pdf, p. 3,4,5, Safran-2025-00007]
  - Au 31 décembre 2025, TotalEnergies compte 101 513 collaborateurs.  [S2 TotalEnergies, totalenergies_2025.pdf, p. 6, TotalEnergies-2025-00011; S4 TotalEnergies, totalenergies_2025.pdf, p. 6, TotalEnergies-2025-00012; S8 TotalEnergies, totalenergies_2025.pdf, p. 11,12,13, TotalEnergies-2025-00021]
Motif : Les effectifs de fin 2025 pour les deux sociétés sont explicitement mentionnés dans les extraits : plus de 110 000 (voire 110 778) pour Safran et 101 513 pour TotalEnergies, ce qui permet d'identifier que Safran a le plus de collaborateurs.
Latence : recherche 4555 ms, LLM 1330 ms | tokens : 5702 entrée, 318 sortie
```

## 8. ambigu (u-tte-02)

**Question** : Quel est le montant du dividende par action proposé au titre de l'exercice 2025 ?  
**Attendu** : clarification

Chunks transmis : S1 BNP Paribas p32,33 (1.00), S2 BNP Paribas p304,305 (1.00), S3 BNP Paribas p29 (1.00), S4 Safran p496 (1.00), S5 LVMH p372 (1.00), S6 TotalEnergies p57 (1.00), S7 Schneider Electric p606 (1.00), S8 TotalEnergies p495 (1.00), S9 Safran p497,498 (1.00), S10 Schneider Electric p522 (1.00)

```
Statut : clarify
Motif : La question ne précise pas l'entreprise pour laquelle vous souhaitez connaître le montant du dividende (BNP Paribas, TotalEnergies, Schneider Electric, LVMH ou Safran). Pour quelle entreprise souhaitez-vous cette information ?
Latence : recherche 2358 ms, LLM 824 ms | tokens : 5487 entrée, 75 sortie
```

## 9. sans réponse (saf-18)

**Question** : Quel était le cours de clôture de l'action Safran le 15 mars 2026 ?  
**Attendu** : abstention

Chunks transmis : S1 Safran p15,16 (0.97), S2 Safran p493 (0.91), S3 Safran p25,26 (0.86), S4 Safran p486 (0.85), S5 Safran p73 (0.83), S6 Safran p486,487 (0.82), S7 Safran p303 (0.80), S8 Safran p74 (0.75), S9 Safran p507 (0.74), S10 Safran p487 (0.69)

```
Statut : abstain
Motif : Les extraits fournis ne contiennent pas l'information sur le cours de clôture de l'action Safran à la date du 15 mars 2026.
Latence : recherche 2292 ms, LLM 890 ms | tokens : 6082 entrée, 65 sortie
```

## 10. hors corpus

**Question** : Quel est le chiffre d'affaires de L'Oréal en 2025 ?  
**Attendu** : abstention

Chunks transmis : S1 LVMH p321,322 (0.82), S2 LVMH p330,331 (0.76), S3 Safran p215,216 (0.74), S4 Safran p73 (0.72), S5 LVMH p321,322 (0.66), S6 LVMH p320,321 (0.60), S7 LVMH p4,5 (0.54), S8 LVMH p65 (0.37), S9 Safran p74,75 (0.33), S10 LVMH p17,18 (0.30)

```
Statut : abstain
Motif : Les extraits fournis ne contiennent aucune information sur L'Oréal ni sur son chiffre d'affaires.
Latence : recherche 2277 ms, LLM 783 ms | tokens : 5808 entrée, 50 sortie
```

