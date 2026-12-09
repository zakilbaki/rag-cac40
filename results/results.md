# Résultats étape 2 : cac40_raw vs cac40_ctx

Index : `cac40_raw` (14 036 chunks bruts) et `cac40_ctx` (14 036 chunks, contexte écrit à la main + chunk).
Mesure : BM25 (match sur `text`), top 5 pages, filtré par société. Score entre parenthèses.

| Société | Requête | cac40_raw | cac40_ctx |
|---|---|---|---|
| TotalEnergies | production d'hydrocarbures 2025 pétrole gaz | p647, p76, p472, p246, p582 | p647, p246, p74, p53, p612 |
| BNP Paribas | produit net bancaire résultat net part du groupe | p187, p189, p306, p172, p168 | p154, p187, p168, p172, p306 |
| Safran | chiffre d'affaires moteurs aéronautique | p11, p212, p270, p13, p31 | p5, p11, p31, p13, p212 |
| LVMH | chiffre d'affaires maroquinerie Mode et Maroquinerie | p52, p50, p50, p101, p102 | p98, p52, p50, p101, p15 |
| Schneider Electric | chiffre d'affaires Energy Management marge | p18, p18, p24, p462, p504 | p18, p20, p18, p462, p552 |

Lecture : pas de gain net de `cac40_ctx` en BM25 sur ces 5 requêtes. Résultats mélangés (gain sur Safran et BNP en tête, perte sur TotalEnergies et LVMH). Échantillon trop petit pour conclure ; l'étape 4 (40 questions, rappel par page) tranchera.
