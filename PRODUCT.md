# Product

<!-- impeccable:product-schema 1 -->

<!-- Rédigé à partir du dépôt et de la demande de refonte visuelle (2026-12-14), sans entretien séparé.
Les points marqués « (déduit) » sont des hypothèses à confirmer. -->

## Platform

web

## Users

Analystes financiers et chercheurs qui interrogent les documents d'enregistrement universel (DEU) 2025 de cinq
sociétés du CAC 40. Ils travaillent à leur bureau, sur un grand écran, en journée (déduit), et vérifient chaque
chiffre avant de le reprendre ailleurs.

## Product Purpose

Répondre à des questions financières précises en s'appuyant uniquement sur les DEU, avec des citations vérifiées
et l'accès aux pages d'origine. Une bonne réponse est exacte, sourcée et vérifiable en quelques secondes ; quand
les documents ne suffisent pas, l'assistant le dit (réponse partielle, abstention) ou demande une précision.

## Positioning

Chaque affirmation est rattachée à un extrait cité, dont le libellé et l'identifiant sont contrôlés par l'API ;
la page du PDF s'ouvre en un clic, passage surligné. L'assistant préfère s'abstenir plutôt que deviner.

## Operating Context

- Corpus : DEU 2025 de BNP Paribas, LVMH, Safran, Schneider Electric et TotalEnergies.
- Interface Streamlit (`ui/app.py`) qui parle uniquement à l'API FastAPI (`src/api.py`) ; l'API est sans état.
- Deux moteurs : v5 (graphe adaptatif LangGraph, par défaut) et v4 (passage unique).
- Quatre statuts de réponse : `answer`, `partial`, `abstain`, `clarify`.

## Capabilities and Constraints

- Historique de conversation dans la session du navigateur seulement ; pas de mémoire conversationnelle.
- Une question calculée à la fois côté API ; quota Gemini journalier estimé par un compteur local.
- Les baselines v4 et v5, les résultats du benchmark et les annotations ne changent pas pour des raisons d'interface.
- Dépendances : celles du projet (Streamlit, httpx) ; pas de nouvelle bibliothèque ni de police téléchargée.

## Brand Commitments

Pas de marque existante. Références données : Linear, Koyfin, logiciels institutionnels d'analyse financière.
Anti-références données : dégradés violets et bleus, glassmorphism, accumulation de cartes et de badges, coins
très arrondis, emojis décoratifs, titres surdimensionnés, animations inutiles, textes marketing, vide sans fonction.

## Evidence on Hand

- Exemples de questions : jeu de développement (`eval/rag_annotations.jsonl`), jamais le jeu de test.
- Générations réelles du jeu de développement (`results/rag_eval/adaptive_v2/generations.jsonl`) pour les essais
  visuels, rejouées sans appel Gemini.

## Product Principles

- La source avant la prose : une réponse ne vaut que par ses citations.
- Dire ce qui manque : les statuts partiel, abstention et précision sont des résultats, pas des échecs.
- L'outil s'efface devant la tâche : densité maîtrisée, composants standard, aucun décor.

## Accessibility & Inclusion

Contraste WCAG AA (4,5:1 pour le texte courant), navigation au clavier, statut jamais porté par la couleur seule.
