---
name: Analyse documentaire · CAC 40
description: Assistant de recherche financière sur les DEU 2025, chaque réponse adossée à ses sources.
colors:
  ink: "#15191e"
  ink-muted: "#454d59"
  ink-faint: "#5f6773"
  paper: "#ffffff"
  panel: "#f6f7f9"
  rule: "#e3e6ea"
  rule-strong: "#cbd1d8"
  prussian: "#1c4a73"
  prussian-deep: "#143757"
  prussian-tint: "#eef3f8"
  verified: "#17703f"
  verified-tint: "#eef6f1"
  partial: "#8a5a00"
  partial-tint: "#fbf5e6"
  absent: "#525b67"
  absent-tint: "#f3f4f6"
  error: "#a32020"
  error-tint: "#fbeeee"
typography:
  title:
    fontFamily: "Source Sans 3, -apple-system, Segoe UI, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "-0.01em"
  section:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "0.06em"
  question:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.45
  body:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: "tnum"
  meta:
    fontFamily: "Source Sans 3, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 400
    lineHeight: 1.45
    fontFeature: "tnum"
  label-mono:
    fontFamily: "Source Code Pro, SFMono-Regular, Menlo, monospace"
    fontSize: "0.75rem"
    fontWeight: 500
    lineHeight: 1.4
rounded:
  sm: "3px"
  md: "4px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "24px"
  xxl: "32px"
components:
  button-primary:
    backgroundColor: "{colors.prussian}"
    textColor: "{colors.paper}"
    rounded: "{rounded.md}"
    padding: "6px 14px"
  button-primary-hover:
    backgroundColor: "{colors.prussian-deep}"
  button-secondary:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "6px 12px"
  page-link:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.prussian}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  verdict-line:
    textColor: "{colors.ink-faint}"
    typography: "{typography.meta}"
  ledger-row:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.meta}"
    padding: "6px 0"
  note-partial:
    backgroundColor: "{colors.partial-tint}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "10px 14px"
  chip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "3px 10px"
---

# Design System: Analyse documentaire · CAC 40

## Overview

**Creative North Star: « Le registre annoté »**

L'interface se lit comme le dossier d'un analyste : une question, une réponse brève, puis le registre des
sources qui la justifient, page par page. L'autorité vient de la traçabilité, pas du décor. Tout ce qui n'aide
pas à vérifier un chiffre recule : la navigation est standard, les couleurs sont rares, les informations
techniques restent repliées.

Le monde visuel emprunte aux logiciels institutionnels de recherche financière et à Linear : fond papier blanc,
encre presque noire, filets fins, une seule couleur d'action (bleu de Prusse), des chiffres en tabulaires. Il
refuse les dégradés, le verre dépoli, les grilles de cartes, les badges en série, les grands rayons, les emojis,
les titres d'affiche et le texte promotionnel.

La signature est le **registre des sources** : sous chaque réponse, une ligne par source citée, réglée comme un
tableau (libellé en chasse fixe, société, document, pages), avec l'accès direct aux pages du PDF à droite.

**Key Characteristics:**
- Une colonne de lecture, des filets de 1 px, aucun ombrage hors fenêtre modale.
- Un statut par réponse, posé sur une ligne de verdict : carré de couleur, libellé, métadonnées.
- Couleur réservée à l'action (bleu de Prusse) et aux quatre statuts.
- Chiffres tabulaires partout où il y a des données.

## Colors

Palette restreinte : neutres froids légèrement bleutés, une couleur d'action, quatre couleurs de statut.

### Primary
- **Bleu de Prusse** (#1c4a73) : bouton principal, sélection, focus, liens de page, libellés de source, statut
  « Précision nécessaire » (la réponse attend une action de l'utilisateur). Survol : #143757. Fond teinté :
  #eef3f8.

### Neutral
- **Encre** (#15191e) : texte principal, questions, réponses.
- **Encre atténuée** (#454d59) : texte secondaire, extraits.
- **Encre légère** (#5f6773) : métadonnées, libellés de section ; 5,7:1 sur blanc, 5,3:1 sur le panneau.
- **Papier** (#ffffff) : zone de travail.
- **Panneau** (#f6f7f9) : barre latérale, en-têtes de tableau, fond des notes.
- **Filet** (#e3e6ea) : séparateurs et bordures ; **Filet appuyé** (#cbd1d8) : bordures de champs.

### Statuts
- **Vérifiée** (#17703f, fond #eef6f1) : `answer`.
- **Partielle** (#8a5a00, fond #fbf5e6) : `partial` et avertissements passagers.
- **Absente** (#525b67, fond #f3f4f6) : `abstain`.
- **Erreur** (#a32020, fond #fbeeee) : erreurs du service.

### Named Rules
**The One Accent Rule.** Le bleu de Prusse signale ce qui se clique ou ce qui attend l'utilisateur ; jamais un
décor, jamais un fond de section.

**The Never Color Alone Rule.** Un statut porte toujours son libellé en toutes lettres à côté de sa couleur.

## Typography

**Police unique :** Source Sans 3 (livrée avec Streamlit), repli système. **Données et références :** Source Code
Pro, uniquement pour les libellés de source (S4), les noms de fichiers et les identifiants.

### Hierarchy
- **Title** (600, 1,25rem, interligne 1,3, -0,01em) : titre de la page, une fois.
- **Section** (600, 0,75rem, capitales, +0,06em) : « Sources », « Exemples de questions », groupes de la barre
  latérale. Jamais au-dessus d'un autre titre.
- **Question** (600, 1,0625rem, 1,45) : la question posée, en tête de chaque échange.
- **Body** (400, 1rem, 1,6, mesure 72ch au plus) : réponses et notes.
- **Meta** (400, 0,8125rem, 1,45, tabulaires) : ligne de verdict, registre, légendes.
- **Label mono** (500, 0,75rem) : S1, S2…, fichiers, identifiants de requête.

## Layout

- Colonne de contenu de 920 px au plus, centrée ; barre latérale Streamlit à gauche (repliable sur mobile).
- Marge haute de 2rem ; pas de grand en-tête.
- Échanges séparés par un filet et 24 px ; à l'intérieur d'un échange, pas de 8 à 12 px.
- Accueil : une liste réglée d'exemples (société, thème, question), pas de grille de cartes.
- Rythme de 4 px : 4, 8, 12, 16, 24, 32.

## Elevation & Depth

À plat. Profondeur par filets et par le panneau gris clair. Seule la fenêtre de consultation des pages garde
l'ombre de Streamlit, parce qu'elle passe au-dessus du contenu.

## Shapes

Rayons de 3 à 4 px (`baseRadius` 4px) sur les boutons, champs, puces et notes ; tableaux et registre sans rayon,
seulement des filets. Aucune forme en pilule.

## Components

- **Ligne de verdict** : carré de 8 px dans la couleur du statut, libellé en capitales 600 dans la même couleur,
  puis mode, durée et nombre de sources en encre légère, séparés par « · ».
- **Registre des sources** (signature) : section « Sources », une ligne par source citée entre filets ;
  libellé mono bleu de Prusse, société en encre, fichier et pages en encre légère, liens « p. 15 » alignés à
  droite (bordure filet, texte bleu, survol teinté).
- **Note « Ce qui manque »** : bordure 1 px #ecd9a6, fond #fbf5e6, rayon 4 px ; jamais de barre latérale colorée.
- **Demande de précision** : cadre filet ; puces de société rectangulaires (rayon 3 px), champ de question
  complète, bouton principal.
- **Boutons** : principal plein bleu de Prusse ; secondaire blanc à filet appuyé ; tertiaire texte seul. Focus :
  anneau 2 px bleu de Prusse.
- **Alertes** (erreurs, délais, quota) : bordure 1 px et fond teinté du statut, texte en encre.
- **Volets repliés** : « Affirmations et extraits », « Détails techniques » ; titre 0,875rem, filet, sans fond.
- **Métriques techniques** : libellé meta, valeur 1rem 600 tabulaire.

## Do's and Don'ts

### Do:
- **Do** garder un seul statut visible par réponse, sur la ligne de verdict.
- **Do** afficher les extraits en texte brut échappé, jamais interprétés comme du Markdown.
- **Do** utiliser les chiffres tabulaires (`tnum`) pour toute valeur, durée ou page.
- **Do** laisser les informations techniques repliées par défaut.

### Don't:
- **Don't** utiliser de dégradé, de verre dépoli, d'ombre décorative ou de rayon supérieur à 4 px.
- **Don't** aligner des badges en série ni empiler des cartes ; préférer une liste réglée.
- **Don't** ajouter d'emoji, d'icône décorative ou de titre au-dessus de 1,25rem.
- **Don't** écrire de texte promotionnel : chaque phrase décrit le corpus, l'état ou l'action.
