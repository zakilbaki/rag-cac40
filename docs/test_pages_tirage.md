# Tirage des pages de départ du jeu de test indépendant

Généré par `eval/draw_test_pages.py` (graine 20261214). Protocole : `docs/protocole_eval_finale.md`.
Numéros de page du PDF (ceux du lecteur), pas les folios imprimés. Pages exclues : celles du dev et leurs
voisines. Une page sans matière (sommaire, illustration) se remplace par la première page de réserve.

## BNP Paribas (`data/pdfs/bnpparibas_2025.pdf`)

821 pages candidates sur 934.

| Rôle | Pages |
|---|---|
| A, société nommée | 115, 368, 412, 95, 59, 291, 215, 806, 104, 359, 640, 83 |
| A, sans société | 762, 634, 46, 144 |
| réserve | 140, 717, 720, 845 |

## LVMH (`data/pdfs/lvmh_2025.pdf`)

399 pages candidates sur 492.

| Rôle | Pages |
|---|---|
| A, société nommée | 376, 32, 345, 273, 126, 492, 56, 119, 86, 127, 30, 435 |
| A, sans société | 348, 409, 54, 481 |
| réserve | 149, 427, 137, 374 |

## Safran (`data/pdfs/safran_2025.pdf`)

436 pages candidates sur 531.

| Rôle | Pages |
|---|---|
| A, société nommée | 413, 94, 202, 286, 448, 401, 470, 151, 136, 534, 419, 191 |
| A, sans société | 50, 196, 239, 147 |
| réserve | 436, 446, 400, 218 |

## Schneider Electric (`data/pdfs/schneider_2025.pdf`)

540 pages candidates sur 638.

| Rôle | Pages |
|---|---|
| A, société nommée | 231, 259, 619, 479, 175, 322, 195, 428, 418, 98, 265, 407 |
| A, sans société | 232, 434, 134, 241 |
| réserve | 30, 621, 392, 436 |

## TotalEnergies (`data/pdfs/totalenergies_2025.pdf`)

550 pages candidates sur 666.

| Rôle | Pages |
|---|---|
| A, société nommée | 341, 336, 508, 302, 386, 312, 132, 448, 334, 328, 524, 235 |
| A, sans société | 596, 156, 583, 544 |
| réserve | 314, 79, 375, 493 |

## Saisie

Une ligne JSON par question dans `eval/test_questions.jsonl` (à créer par vous). Les 20 questions sans réponse
(4 par société, dont 5 en tout proches d'un sujet traité) ne partent pas d'une page : `pages` vide.

```json
{"id": "t-saf-01", "company": "Safran", "company_in_question": true, "category": "factuel", "expected": "answer", "question": "...", "answer": "...", "pages": [123]}
```

- `category` : factuel, tableau, contexte ou multi-hop (15 de chaque sur les 60 questions avec société nommée).
- `expected` : answer, abstain (sans réponse) ou clarify (sans société, vraiment ambiguë).
- Les faits clés sont proposés ensuite à partir des pages, puis validés par vous (`validated: true`).
