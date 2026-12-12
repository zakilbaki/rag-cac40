# Essais du RAG standard v2 (Gemini 3.5 Flash-Lite, top 10 chunks, reranker v2-m3)

Mêmes 10 questions que la baseline ([`rag_trials.md`](rag_trials.md), conservée). Changements : statut `partial`, réponse alignée sur les affirmations vérifiées, calculs vérifiés par le code, jour des dates ignoré dans le contrôle des nombres.

| # | Baseline | v2 |
|---|---|---|
| 4 multi-pages BNP | abstain | partial (part du Groupe 12 225 M€, le reste signalé manquant) |
| 5 multi-pages LVMH | answer | partial (le modèle signale que la dette 2024 en valeur absolue manque) |
| 6 comparatif LVMH / Schneider | abstain | partial (Schneider 40 152 M€, LVMH signalé manquant) |
| autres | inchangé | inchangé |

Aucune affirmation rejetée, aucune réponse reconstruite.

## 1. simple (u-bnp-01)

**Question** : Quel est le produit net bancaire du groupe BNP Paribas en 2025 ?  
**Attendu** : 51 223 millions d'euros

Chunks transmis : S1 BNP Paribas p168,169 (1.00), S2 BNP Paribas p156 (1.00), S3 BNP Paribas p154 (1.00), S4 BNP Paribas p169,170 (1.00), S5 BNP Paribas p157,158 (1.00), S6 BNP Paribas p192,193 (1.00), S7 BNP Paribas p154,155 (1.00), S8 BNP Paribas p190,191 (1.00), S9 BNP Paribas p156,157 (1.00), S10 BNP Paribas p306 (1.00)

```
Statut : answer
Réponse : En 2025, le produit net bancaire du groupe BNP Paribas s'élève à 51 223 millions d'euros.
  - Le produit net bancaire du groupe BNP Paribas s'élève à 51 223 millions d'euros en 2025.  [S1 BNP Paribas, bnpparibas_2025.pdf, p. 168,169, BNP_Paribas-2025-00695; S3 BNP Paribas, bnpparibas_2025.pdf, p. 154, BNP_Paribas-2025-00638; S4 BNP Paribas, bnpparibas_2025.pdf, p. 169,170, BNP_Paribas-2025-00698; S7 BNP Paribas, bnpparibas_2025.pdf, p. 154,155, BNP_Paribas-2025-00639]
Motif : Les extraits confirment clairement que le produit net bancaire du groupe BNP Paribas en 2025 est de 51 223 millions d'euros.
Latence : recherche 12656 ms, LLM 3822 ms | tokens : 5134 entrée, 190 sortie
```

## 2. numérique (tte-07)

**Question** : Quel est le solde du dividende de TotalEnergies au titre de 2025 ?  
**Attendu** : 0,85 € par action

Chunks transmis : S1 TotalEnergies p495 (1.00), S2 TotalEnergies p57 (1.00), S3 TotalEnergies p51 (1.00), S4 TotalEnergies p425 (1.00), S5 TotalEnergies p425 (1.00), S6 TotalEnergies p426,427 (1.00), S7 TotalEnergies p621 (1.00), S8 TotalEnergies p621,622 (1.00), S9 TotalEnergies p425,426 (1.00), S10 TotalEnergies p478 (0.99)

```
Statut : answer
Réponse : Le solde du dividende ordinaire de TotalEnergies au titre de l'exercice 2025 s'élève à 0,85 euro par action.
  - Le solde du dividende ordinaire au titre de l'exercice 2025 s'élèvera à 0,85 euro par action.  [S1 TotalEnergies, totalenergies_2025.pdf, p. 495, TotalEnergies-2025-02511]
Motif : Les extraits confirment que le solde du dividende ordinaire au titre de l'exercice 2025 s'élève à 0,85 euro par action.
Latence : recherche 2498 ms, LLM 950 ms | tokens : 5858 entrée, 178 sortie
```

## 3. numérique (lvmh-02)

**Question** : Combien de collaborateurs LVMH compte-t-il dans le monde fin 2025 ?  
**Attendu** : 211 552

Chunks transmis : S1 LVMH p35,36 (1.00), S2 LVMH p144 (1.00), S3 LVMH p157 (1.00), S4 LVMH p252 (0.99), S5 LVMH p165,166 (0.98), S6 LVMH p22 (0.93), S7 LVMH p157 (0.93), S8 LVMH p157,158 (0.93), S9 LVMH p158 (0.87), S10 LVMH p19 (0.85)

```
Statut : answer
Réponse : Au 31 décembre 2025, LVMH compte 211 552 collaborateurs dans le monde (hors contrats d'apprentissage et de professionnalisation), ou 213 932 collaborateurs au total (en incluant ces contrats).
  - L'effectif total au 31 décembre 2025 est de 213 932 collaborateurs chez LVMH.  [S2 LVMH, lvmh_2025.pdf, p. 144, LVMH-2025-00599]
  - Hors contrats d'apprentissage et de professionnalisation, les effectifs de LVMH sont de 211 552 collaborateurs au 31 décembre 2025.  [S1 LVMH, lvmh_2025.pdf, p. 35,36, LVMH-2025-00108; S2 LVMH, lvmh_2025.pdf, p. 144, LVMH-2025-00599]
Motif : Les extraits indiquent clairement le nombre total de collaborateurs de LVMH à la fin de l'année 2025 selon le périmètre (avec ou sans les contrats d'apprentissage et de professionnalisation).
Latence : recherche 2339 ms, LLM 1348 ms | tokens : 5699 entrée, 296 sortie
```

## 4. multi-pages (u-bnp-17)

**Question** : Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?  
**Attendu** : 12 858 M€ ; part du Groupe 12 2.. ; comptes sociaux

Chunks transmis : S1 BNP Paribas p155 (1.00), S2 BNP Paribas p29,30 (1.00), S3 BNP Paribas p29,30 (0.99), S4 BNP Paribas p204,205 (0.99), S5 BNP Paribas p154,155 (0.99), S6 BNP Paribas p306 (0.99), S7 BNP Paribas p8 (0.99), S8 BNP Paribas p656 (0.99), S9 BNP Paribas p196 (0.99), S10 BNP Paribas p249,250 (0.98)

```
Statut : partial
Réponse : Pour BNP Paribas en 2025, le résultat net part du Groupe est de 12 225 millions d'euros. Les extraits ne fournissent pas le résultat net consolidé total ni le résultat net des comptes sociaux de BNP Paribas SA.
  - Le résultat net part du Groupe de BNP Paribas en 2025 s'élève à 12 225 millions d'euros.  [S1 BNP Paribas, bnpparibas_2025.pdf, p. 155, BNP_Paribas-2025-00640; S5 BNP Paribas, bnpparibas_2025.pdf, p. 154,155, BNP_Paribas-2025-00639; S7 BNP Paribas, bnpparibas_2025.pdf, p. 8, BNP_Paribas-2025-00013]
Motif : Les extraits ne contiennent pas le résultat net consolidé total ni le résultat net des comptes sociaux de BNP Paribas SA pour l'exercice 2025.
Latence : recherche 2507 ms, LLM 987 ms | tokens : 5702 entrée, 205 sortie
```

## 5. multi-pages (u-lvmh-19)

**Question** : Comment la dette financière nette de LVMH a-t-elle évolué entre 2024 et 2025, et de quelles ressources financières le groupe dispose-t-il ?  
**Attendu** : pages 238 et 325

Chunks transmis : S1 LVMH p326 (1.00), S2 LVMH p376 (0.99), S3 LVMH p326 (0.99), S4 LVMH p440,441 (0.99), S5 LVMH p238 (0.98), S6 LVMH p430,431 (0.97), S7 LVMH p335 (0.97), S8 LVMH p325 (0.97), S9 LVMH p324,325 (0.94), S10 LVMH p439,440 (0.93)

```
Statut : partial
Réponse : À fin décembre 2025, la dette financière nette de LVMH s'élève à 6,9 milliards d'euros, représentant 9,9 % des capitaux propres contre 13,3 % à fin 2024 (l'évolution précise en valeur absolue entre 2024 et 2025 n'est pas explicitée dans les extraits). En termes de ressources financières, le Groupe dispose de 13,5 milliards d'euros de trésorerie, équivalents de trésorerie et placements financiers, ainsi que de lignes de crédit confirmées non tirées pour un montant de 10,8 milliards d'euros à fin décembre 2025.
  - À fin décembre 2025, la dette financière nette s'élève à 6,9 milliards d'euros et représente 9,9 % du total des capitaux propres, contre 13,3 % à fin 2024.  [S9 LVMH, lvmh_2025.pdf, p. 324,325, LVMH-2025-01322]
  - Au 31 décembre 2025, le montant de trésorerie, équivalents de trésorerie et placements financiers s'élève à 13,5 milliards d'euros.  [S5 LVMH, lvmh_2025.pdf, p. 238, LVMH-2025-00979; S8 LVMH, lvmh_2025.pdf, p. 325, LVMH-2025-01324]
  - Le Groupe dispose au niveau de ses holdings de lignes de crédit confirmées non tirées pour un montant de 10,8 milliards d'euros.  [S5 LVMH, lvmh_2025.pdf, p. 238, LVMH-2025-00979; S8 LVMH, lvmh_2025.pdf, p. 325, LVMH-2025-01324]
Motif : Les extraits fournissent la dette financière nette en pourcentage des capitaux propres pour 2024 et 2025 ainsi que sa valeur en 2025 (6,9 milliards d'euros), mais ne mentionnent pas le chiffre exact de la dette financière nette en euros pour 2024.
Latence : recherche 2442 ms, LLM 1632 ms | tokens : 6171 entrée, 515 sortie
```

## 6. comparatif

**Question** : Compare le chiffre d'affaires 2025 de LVMH et celui de Schneider Electric.  
**Attendu** : deux sociétés citées

Chunks transmis : S1 LVMH p229 (0.91), S2 Schneider Electric p18,19 (0.98), S3 LVMH p334,335 (0.76), S4 Schneider Electric p41,42 (0.97), S5 LVMH p331,332,333,334 (0.69), S6 Schneider Electric p553,554 (0.95), S7 LVMH p370,371 (0.67), S8 Schneider Electric p505 (0.95), S9 LVMH p137,138 (0.63), S10 Schneider Electric p456,457 (0.94)

```
Statut : partial
Réponse : Pour Schneider Electric, le chiffre d'affaires 2025 s'élève à 40 152 millions d'euros. Les extraits ne fournissent pas le chiffre d'affaires 2025 de LVMH.
  - Au 31 décembre 2025, le chiffre d'affaires consolidé de Schneider Electric s'élève à 40 152 millions d'euros.  [S2 Schneider Electric, schneider_2025.pdf, p. 18,19, Schneider_Electric-2025-00040; S6 Schneider Electric, schneider_2025.pdf, p. 553,554, Schneider_Electric-2025-02414; S8 Schneider Electric, schneider_2025.pdf, p. 505, Schneider_Electric-2025-02199]
Motif : Les extraits contiennent bien le chiffre d'affaires 2025 de Schneider Electric, mais ne contiennent pas le chiffre d'affaires 2025 de LVMH.
Latence : recherche 4658 ms, LLM 1560 ms | tokens : 5879 entrée, 213 sortie
```

## 7. comparatif

**Question** : Entre Safran et TotalEnergies, quelle société comptait le plus de collaborateurs fin 2025 ?  
**Attendu** : deux sociétés citées

Chunks transmis : S1 Safran p411,412 (1.00), S2 TotalEnergies p6 (0.98), S3 Safran p11,12 (0.97), S4 TotalEnergies p6 (0.89), S5 Safran p412 (0.91), S6 TotalEnergies p635,636 (0.89), S7 Safran p12,13 (0.90), S8 TotalEnergies p11,12,13 (0.88), S9 Safran p3,4,5 (0.89), S10 TotalEnergies p119,120 (0.87)

```
Statut : answer
Réponse : Fin 2025, Safran comptait plus de 110 000 collaborateurs (plus précisément 110 778 salariés), tandis que TotalEnergies comptait 101 513 collaborateurs. C'est donc Safran qui comptait le plus de collaborateurs.
  - Au 31 décembre 2025, Safran comptait plus de 110 000 collaborateurs, soit 110 778 salariés au total.  [S1 Safran, safran_2025.pdf, p. 411,412, Safran-2025-01543; S5 Safran, safran_2025.pdf, p. 412, Safran-2025-01544; S9 Safran, safran_2025.pdf, p. 3,4,5, Safran-2025-00007]
  - Au 31 décembre 2025, TotalEnergies comptait 101 513 collaborateurs.  [S2 TotalEnergies, totalenergies_2025.pdf, p. 6, TotalEnergies-2025-00011; S4 TotalEnergies, totalenergies_2025.pdf, p. 6, TotalEnergies-2025-00012; S8 TotalEnergies, totalenergies_2025.pdf, p. 11,12,13, TotalEnergies-2025-00021]
Motif : Les extraits fournissent les effectifs précis pour les deux sociétés au 31 décembre 2025 (110 778 pour Safran et 101 513 pour TotalEnergies), permettant une réponse complète.
Latence : recherche 4662 ms, LLM 1295 ms | tokens : 5835 entrée, 299 sortie
```

## 8. ambigu (u-tte-02)

**Question** : Quel est le montant du dividende par action proposé au titre de l'exercice 2025 ?  
**Attendu** : clarification

Chunks transmis : S1 BNP Paribas p32,33 (1.00), S2 BNP Paribas p304,305 (1.00), S3 BNP Paribas p29 (1.00), S4 Safran p496 (1.00), S5 LVMH p372 (1.00), S6 TotalEnergies p57 (1.00), S7 Schneider Electric p606 (1.00), S8 TotalEnergies p495 (1.00), S9 Safran p497,498 (1.00), S10 Schneider Electric p522 (1.00)

```
Statut : clarify
Motif : De quelle entreprise souhaitez-vous connaître le montant du dividende par action proposé au titre de l'exercice 2025 ? Les documents fournis contiennent des informations pour BNP Paribas, Safran, LVMH, TotalEnergies et Schneider Electric.
Latence : recherche 2393 ms, LLM 777 ms | tokens : 5620 entrée, 80 sortie
```

## 9. sans réponse (saf-18)

**Question** : Quel était le cours de clôture de l'action Safran le 15 mars 2026 ?  
**Attendu** : abstention

Chunks transmis : S1 Safran p15,16 (0.97), S2 Safran p493 (0.91), S3 Safran p25,26 (0.86), S4 Safran p486 (0.85), S5 Safran p73 (0.83), S6 Safran p486,487 (0.82), S7 Safran p303 (0.80), S8 Safran p74 (0.75), S9 Safran p507 (0.74), S10 Safran p487 (0.69)

```
Statut : abstain
Motif : Les extraits fournis ne contiennent pas le cours de clôture de l'action Safran à la date du 15 mars 2026 (le graphique s'arrête au 13 mars 2026).
Latence : recherche 2371 ms, LLM 782 ms | tokens : 6215 entrée, 78 sortie
```

## 10. hors corpus

**Question** : Quel est le chiffre d'affaires de L'Oréal en 2025 ?  
**Attendu** : abstention

Chunks transmis : S1 LVMH p321,322 (0.82), S2 LVMH p330,331 (0.76), S3 Safran p215,216 (0.74), S4 Safran p73 (0.72), S5 LVMH p321,322 (0.66), S6 LVMH p320,321 (0.60), S7 LVMH p4,5 (0.54), S8 LVMH p65 (0.37), S9 Safran p74,75 (0.33), S10 LVMH p17,18 (0.30)

```
Statut : abstain
Motif : Les extraits fournis ne contiennent pas d'informations sur le chiffre d'affaires de L'Oréal en 2025.
Latence : recherche 2352 ms, LLM 735 ms | tokens : 5941 entrée, 57 sortie
```

