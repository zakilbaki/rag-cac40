# Désaccords et cas incertains : juge Gemini contre seconde évaluation (Claude)

Mesure d'accord **inter-LLM**, pas une validation humaine. Seconde évaluation faite à l'aveugle (sans les verdicts de Gemini), puis comparée. Unités : faits (Correctness), énoncés (Faithfulness), affirmations (Citation Recall), citations (Citation Precision).

## u-saf-17 — Correctness — u-saf-17#6

- Question : Quels facteurs ont conduit Safran à revoir à la hausse ses ambitions financières pour 2028 et quels sont les nouveaux objectifs de résultat opérationnel courant et de cash-flow libre cumulé ?
- Gemini : **absent** — non jugé : compté absent
- Claude : **correct**
- Preuve et justification : Anciens objectifs (6-6,5 ; 15-17) non cités : absents, optionnels.

## u-tte-04 — Citation Precision — affirmation 3 / citation [S7]

- Question : Quel budget TotalEnergies a-t-elle consacré à la recherche et développement en 2025 ?
- Gemini : **non**
- Claude : **oui**
- Preuve et justification : Affirmations sup. (>1 G$ R&D+innovation+digital ; 72 % bas carbone) correctes.

## u-saf-10 — Faithfulness — 1

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui** — Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 119 352 341 tCO2eq en 2018 (référence)
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Faithfulness — 2

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui** — Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 67 552 741 tCO2eq en 2024
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Faithfulness — 3

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui** — Pour Safran, les émissions indirectes brutes totales du scope 3 s'élevaient à 77 219 205 tCO2eq en 2025
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Faithfulness — 4

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui** — Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de -35,3 % entre 2018 et 2025
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Faithfulness — 5

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui** — Pour Safran, la variation des émissions indirectes brutes totales du scope 3 était de 14,3 % entre 2024 et 2025
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Citation Recall — 1

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui**
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Citation Recall — 2

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui**
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Citation Recall — 3

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui**
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Citation Recall — 4

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui**
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-saf-10 — Citation Recall — 5

- Question : Comment les émissions indirectes brutes du scope 3 ont-elles évolué entre 2018, 2024 et 2025 ?
- Gemini : **oui**
- Claude : **uncertain**
- Preuve et justification : S8 n'a pas les en-têtes de colonnes : l'attribution 2018/2024/2025 et des variations se déduit seulement des chunks voisins (S1, S2, S6). Valeurs justes au regard du PDF. Claims Schneider vrais mais hors périmètre (question ambiguë).

## u-sch-07 — Correctness — u-sch-07#2

- Question : Comment le Groupe adapte-t-il son organisation à la fragmentation géopolitique et aux besoins spécifiques des marchés locaux ?
- Gemini : **correct** — La réponse mentionne le modèle multi-local pour répondre aux besoins des clients et la duplication des ressources pour la résilience.
- Claude : **absent**
- Preuve et justification : Organisation multi-pôle = régionalisation (#1). Proximité client / solutions adaptées (#2) non dite dans la réponse (talents et dirigeants locaux seulement).

## u-lvmh-20 — Correctness — u-lvmh-20#10

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **incorrect** — La réponse présente la part de marché de Hennessy comme étant celle du champagne.
- Claude : **absent**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Correctness — u-lvmh-20#12

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **incorrect** — La réponse présente la part de marché de Hennessy comme étant celle du champagne.
- Claude : **absent**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Correctness — u-lvmh-20#8

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **incorrect** — La réponse ne mentionne pas la valeur correcte de 22,6 % pour 2024.
- Claude : **absent**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Faithfulness — 3

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **oui** — La part de marché de LVMH pour le champagne en France était de 36,8 % en 2023 et de 41,9 % en 2025.
- Claude : **non**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Faithfulness — 4

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **oui** — La part de marché de LVMH pour le champagne à l'export était de 49,0 % en 2023 et de 48,1 % en 2025.
- Claude : **non**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Faithfulness — 5

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **oui** — La part de marché totale de LVMH pour le champagne était de 48,7 % en 2023 et de 47,9 % en 2025.
- Claude : **non**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Citation Recall — 3

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **oui**
- Claude : **non**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Citation Recall — 4

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **oui**
- Claude : **non**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-lvmh-20 — Citation Recall — 5

- Question : Comment ont évolué les ventes, la marge opérationnelle et les parts de marché de l'activité Vins et Spiritueux entre 2023 et 2025, et quelles difficultés sont anticipées pour 2026 ?
- Gemini : **oui**
- Claude : **non**
- Preuve et justification : Erreur de périmètre : S6 est le tableau COGNAC (Hennessy : total 48,7 / 53,7 / 47,9), sans libellé de produit dans le chunk ; le générateur l'attribue au champagne. Champagne réel : 22,9 / 22,6 / 22,1 (S1, non utilisé). Les chiffres Hennessy ne sont pas exprimés comme tels : faits #10-12 absents, faits champagne #7 et #9 faux. Rien sur 2026 dans le contexte : E6 fidèle.

## u-saf-16 — Correctness — u-saf-16#6

- Question : Compare les projets de centres de maintenance des moteurs LEAP à Casablanca et à Hyderabad en matière de superficie, de capacité annuelle et de calendrier opérationnel.
- Gemini : **incorrect** — L'assistant affirme que le calendrier opérationnel n'est pas précisé pour Hyderabad alors que les extraits indiquent qu'il a été inauguré en 2025.
- Claude : **absent**
- Preuve et justification : #6 : la réponse dit « calendrier non précisé » alors que S1/S2 disent « inauguré » (2025). Aucune date fausse n'est affirmée : omission (absent), pas fait faux. Cas limite à signaler.

## u-sch-19 — Correctness — u-sch-19#3

- Question : Comment Schneider Electric prévoit-il de créer de la valeur pour ses actionnaires à horizon 2030, en combinant sa politique de dividendes, ses rachats d’actions et ses objectifs de performance financière ?
- Gemini : **correct** — La réponse mentionne le maintien d'une solide notation de crédit de catégorie A.
- Claude : **uncertain**
- Preuve et justification : « 2026-2030 » n'est pas une erreur de période : p18 (S3) écrit « ambitions à moyen terme pour 2026–2030 » et p25 « TCAC 2025-2030 » (base 2025, années de croissance 2026-2030) ; la conversion du cash-flow libre est « cumulée, 2026-2030 » sur p25 même. #3 non atomique (notation A dite, gestion active du portefeuille non dite).

## Affirmations supplémentaires jugées fausses ou douteuses

- **u-lvmh-20** — Gemini : aucune — Claude : « Part de marché champagne France 36,8 % (2023) → 41,9 % (2025) » (incorrect); « Part de marché champagne export 49,0 % (2023) → 48,1 % (2025) » (incorrect)
- **u-tte-18** — Gemini : aucune — Claude : « Programme de rachats d'actions de 7,5 G$ mené en 2025 » (uncertain)
