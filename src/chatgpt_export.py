"""Prepare les messages a envoyer dans le chat ChatGPT pour generer les contextes.

Le rapport est coupe en N lots de chunks consecutifs. Les chunks sont
numerotes sur tout le rapport (chunk 1 a chunk 2099 pour LVMH) : une ligne
"chunk 437 : ..." se retrouve sans ambiguite, quel que soit le fichier.

On envoie lot_01.md dans le chat, on telecharge le fichier Markdown rendu
dans data/chatgpt/<societe>/reponses/, puis : python -m src.chatgpt_import

Usage :
    python -m src.chatgpt_export                     # LVMH, 20 lots
    python -m src.chatgpt_export --company Safran      # environ 105 chunks par lot
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .config import CHUNKS_PATH, ROOT

OUT_DIR = ROOT / "data" / "chatgpt"

# Sommaire de chaque rapport, en pages du PDF (les memes que dans les en-tetes
# des chunks). Le sommaire imprime du rapport LVMH est decale de 2 : la page
# imprimee 57 (debut d'Environnement) est la page 59 du PDF. On convertit ici
# pour que ChatGPT n'ait pas a le faire.
SOMMAIRES = {
    "LVMH": """\
- Historique, chiffres clés, organes de direction, organigramme : p. 3 à 10
- Présentation des activités, faits marquants et perspectives : p. 11 à 26
- Rapport de durabilité : p. 27 à 226
  - Informations générales : p. 29 à 58
  - Environnement : p. 59 à 140
  - Social : p. 141 à 188
  - Gouvernance : p. 189 à 204
  - Annexes : p. 205 à 220
  - Rapport de certification des informations en matière de durabilité et de taxonomie : p. 221 à 226
- Facteurs et gestion des risques : p. 227 à 264
- Gouvernement d'entreprise : p. 265 à 318
- Commentaires sur les résultats et la situation financière de l'exercice : p. 319 à 336
  - Le Groupe : p. 319 à 332
  - La société LVMH Moët Hennessy Louis Vuitton : p. 333 à 336
- États financiers : p. 337 à 454
  - Comptes consolidés : p. 337 à 416
  - Comptes de la société LVMH Moët Hennessy Louis Vuitton : p. 417 à 454
- Informations sur l'émetteur : p. 455 à 476
- Informations complémentaires : p. 477 à 492
  - Responsable du document et politique d'information : p. 477 à 480
  - Responsables du contrôle des comptes : p. 481 à 482
  - Tables de concordance : p. 483 à 492""",
    # Decalage de 2 (page imprimee 38 = page 40 du PDF).
    "BNP Paribas": """\
- 1. Présentation du Groupe BNP Paribas (chiffres clés, historique, pôles et métiers, actionnaires) : p. 5 à 38
- 2. Gouvernement d'entreprise et contrôle interne : p. 39 à 152
  - Rapport sur le gouvernement d'entreprise : p. 40 à 131
  - Rapport des Commissaires aux comptes, Comité Exécutif : p. 132 à 133
  - Le contrôle interne : p. 134 à 152
- 3. Activités et éléments de l'année 2025 : p. 153 à 198
  - Résultats consolidés : p. 154 à 155
  - Résultats par pôle/métier : p. 156 à 164
  - Bilan, compte de résultat : p. 165 à 172
  - Réalisations RSE : p. 173 à 178
  - Événements récents, perspectives, structure financière : p. 179 à 183
  - Indicateurs alternatifs de performance : p. 184 à 198
- 4. États financiers consolidés au 31 décembre 2025 : p. 199 à 344
  - États financiers (compte de résultat, bilan, flux de trésorerie, capitaux propres) : p. 202 à 207
  - Notes annexes aux états financiers (IFRS) : p. 208 à 337
  - Rapport des Commissaires aux comptes sur les comptes consolidés : p. 338 à 344
- 5. Risques et adéquation des fonds propres - Pilier 3 : p. 345 à 654
  - Synthèse des risques annuels : p. 350 à 376
  - Gestion du capital et adéquation des fonds propres : p. 377 à 412
  - Gestion des risques : p. 413 à 421
  - Risque de crédit : p. 422 à 514
  - Titrisation en portefeuille bancaire : p. 515 à 527
  - Risque de contrepartie : p. 528 à 544
  - Risque de marché : p. 545 à 563
  - Risque de liquidité : p. 564 à 584
  - Risque opérationnel : p. 585 à 594
  - Risques liés aux activités d'assurance : p. 595 à 598
  - Risques environnementaux, sociaux et de gouvernance : p. 599 à 625
  - Annexes du Pilier 3 : p. 626 à 654
- 6. Informations sur les comptes sociaux de BNP Paribas SA : p. 655 à 700
- 7. Une banque engagée : informations sur la responsabilité sociale et environnementale : p. 701 à 896
  - États de durabilité : p. 702 à 869
  - Plan de vigilance : p. 870 à 891
  - Normes SASB et TCFD : p. 892 à 896
- 8. Informations générales (implantations, statuts, conventions réglementées, responsables) : p. 897 à 926
- Tables de concordance : p. 927 à 936""",
    # Decalage de 2 (page imprimee 79 = page 81 du PDF).
    "Safran": """\
- Introduction (Safran en un clin d'œil, éditorial, profil, stratégie, ambitions finance, politique RSE, gouvernance) : p. 3 à 24
- 1. Présentation générale du Groupe, activités en 2025 et perspectives 2026 : p. 25 à 80
  - Présentation de Safran : p. 26 à 30
  - Les activités : p. 31 à 60
  - Investissements, actifs immobiliers : p. 61 à 66
  - Commentaires sur la performance 2025 en données ajustées et perspectives 2026 : p. 67 à 74
  - Commentaires sur les comptes consolidés et sociaux : p. 75 à 80
- 2. Gouvernement d'entreprise : p. 81 à 198
  - Structure de gouvernement d'entreprise : p. 83 à 87
  - Composition du Conseil d'administration : p. 88 à 131
  - Fonctionnement et activités du Conseil et de ses comités : p. 132 à 151
  - Code AFEP/MEDEF, participation au capital : p. 152 à 154
  - Politiques de rémunération et rémunérations des mandataires sociaux : p. 155 à 198
- 3. États financiers : p. 199 à 310
  - Comptes consolidés du Groupe : p. 201 à 268
  - Rapport des commissaires aux comptes sur les comptes consolidés : p. 269 à 274
  - Comptes annuels de la société Safran SA : p. 275 à 303
  - Rapport des commissaires aux comptes sur les comptes annuels : p. 304 à 307
  - Autres informations : p. 308 à 310
- 4. Facteurs de risques : p. 311 à 338
- 5. État de durabilité et plan de vigilance simplifié : p. 339 à 474
  - État de durabilité : p. 340 à 471
  - Plan de vigilance (synthèse) : p. 472 à 474
- 6. Information sur la société, le capital et l'actionnariat : p. 475 à 494
- 7. Assemblée générale (ordre du jour, résolutions, conventions réglementées) : p. 495 à 516
- 8. Informations complémentaires : p. 517 à 522
- 9. Annexes : p. 523 à 540""",
    # Pages imprimees = pages du PDF.
    "Schneider Electric": """\
- Rapport intégré (modèle économique, messages des dirigeants, performance financière, perspectives, gouvernance) : p. 4 à 47
- Chapitre 1 – Stratégie du Groupe : p. 48 à 74
- Chapitre 2 – Développement durable : p. 75 à 358
  - Vision du développement durable : p. 76 à 99
  - États de durabilité (CSRD) : p. 100 à 277
  - Un impact durable pour tous, au-delà de la CSRD : p. 278 à 313
  - Méthodologie, assurance externe et indicateurs : p. 314 à 358
- Chapitre 3 – Comment nous gérons les risques et les impacts : p. 359 à 402
  - Gestion des risques d'entreprise : p. 361 à 393
  - Plan de vigilance : p. 394 à 402
- Chapitre 4 – Rapport sur le gouvernement d'entreprise : p. 403 à 491
  - Rapport sur le gouvernement d'entreprise : p. 404 à 455
  - Rapport sur les rémunérations : p. 456 à 491
- Chapitre 5 – Comptes consolidés au 31 décembre 2025 : p. 492 à 557
  - États financiers consolidés : p. 494 à 497
  - Annexes aux comptes consolidés : p. 498 à 545
  - Rapport des commissaires aux comptes sur les comptes consolidés : p. 546 à 550
  - Extrait du rapport annuel d'activité : p. 551 à 557
- Chapitre 6 – Comptes sociaux : p. 558 à 583
- Chapitre 7 – Informations sur la Société et son capital (actionnariat, capital, bourse) : p. 584 à 601
- Chapitre 8 – Assemblée générale (résolutions, rapports spéciaux des commissaires aux comptes) : p. 602 à 627
- Chapitre 9 – Responsables du document et du contrôle des comptes, tables de concordance, glossaire : p. 628 à 640""",
    # Pages imprimees = pages du PDF.
    "TotalEnergies": """\
- 1. Présentation de la Compagnie – Rapport intégré : p. 5 à 72
  - TotalEnergies en un coup d'œil : p. 6 à 13
  - Stratégie de transition : p. 14 à 25
  - Climat et énergie durable : p. 26 à 35
  - Politique d'investissement, innovation, atouts, gouvernance : p. 36 à 50
  - Performances financières : p. 51 à 72
- 2. Présentation des activités pour l'exercice 2025 : p. 73 à 128
  - Activités oil & gas Amont : p. 74 à 84
  - Secteur Exploration-Production : p. 85 à 92
  - Secteur Integrated LNG : p. 93 à 100
  - Secteur Integrated Power : p. 101 à 110
  - Secteur Raffinage-Chimie : p. 111 à 121
  - Secteur Marketing & Services : p. 122 à 128
- 3. Risques et contrôle : p. 129 à 184
  - Facteurs de risque : p. 130 à 138
  - Pays sous sanctions économiques : p. 139 à 141
  - Contrôle interne et gestion des risques, assurance, procédures judiciaires : p. 142 à 149
  - Plan de vigilance : p. 150 à 184
- 4. Rapport sur le gouvernement d'entreprise : p. 185 à 272
  - Organes d'administration et de direction : p. 186 à 234
  - Rémunération des organes d'administration et de direction : p. 235 à 265
  - Informations complémentaires, conventions réglementées : p. 266 à 272
- 5. Climat et Développement durable : p. 273 à 420
  - Notre démarche et nos progrès : p. 274 à 293
  - Informations en matière de durabilité (CSRD) : p. 294 à 419
- 6. TotalEnergies et ses actionnaires (cotation, dividende, rachats, actionnariat) : p. 421 à 438
- 7. Renseignements généraux (capital social, statuts) : p. 439 à 446
- 8. Comptes consolidés : p. 447 à 566
  - Rapport des commissaires aux comptes : p. 448 à 452
  - États financiers consolidés : p. 453 à 457
  - Annexe aux comptes consolidés : p. 458 à 566
- 9. Informations complémentaires sur l'activité d'hydrocarbures (non auditées), paiements aux gouvernements : p. 567 à 612
- 10. Comptes sociaux de TotalEnergies SE : p. 613 à 638
- Glossaire, tables de concordance, avertissement : p. 639 à 666""",
}

PLAN = """Plan du document (les numéros de page sont ceux indiqués dans l'en-tête de chaque chunk) :

{sommaire}

Sers-toi de ce plan pour nommer le bon chapitre, même pour les premiers chunks du lot.

"""

PROMPT = """Tu m'aides à construire un moteur de recherche sur le Document d'enregistrement universel {year} de {company}.

{plan}Ci-dessous, les chunks {a} à {b} du document (pages {first} à {last}), dans l'ordre. Pour CHAQUE chunk, écris un contexte de 1 à 2 phrases (50 mots maximum) qui le situe dans le document : le chapitre ou le sujet traité, et la nature du contenu (tableau de chiffres, texte réglementaire, commentaire de gestion, description d'activité).

Règles :
- Reprends les termes du document.
- Ne résume pas le chunk. Ne décris pas {company} en général.
- N'ajoute AUCUN chiffre qui ne figure pas dans le chunk.
- Traite les {n} chunks, du chunk {a} au chunk {b}, sans en sauter aucun et sans abréger la liste.

Donne ta réponse sous forme d'un fichier Markdown à télécharger, nommé {answer}, avec une ligne par chunk et rien d'autre :

chunk {a} : <contexte>
chunk {a1} : <contexte>
...
chunk {b} : <contexte>

Exemple de bonne ligne :
chunk 420 : Tableau des indicateurs eau (consommation, recyclage, intensité hydrique) du chapitre environnement de la déclaration de durabilité de {company} pour l'exercice {year}.

{extracts}
"""

GUIDE = """# Contextes avec ChatGPT : {company}

{lots} lots, chunks 1 à {chunks}.

1. Ouvre `lot_01.md`, copie tout, colle dans le chat ChatGPT, envoie.
   (Si le chat refuse un message aussi long : glisse le fichier `lot_01.md`
   dans le chat et écris « Suis les instructions du fichier joint ».)
2. Télécharge le fichier `contextes_lot_01.md` qu'il te rend, et mets-le dans
   le dossier `reponses/`. S'il ne donne pas de fichier, copie sa réponse dans
   un fichier texte de ce dossier, peu importe le nom.
3. Nouvelle conversation, `lot_02.md`, et ainsi de suite.
4. Quand tu veux, même à moitié : `python -m src.chatgpt_import`
   Il dit quels lots restent, et met les chunks sautés dans `lot_manquants.md`.
"""


def slug(company: str) -> str:
    return company.lower().replace(" ", "_")


def load(company: str) -> list[dict]:
    """Chunks de la societe dans l'ordre du rapport ; chunk n = liste[n - 1]."""
    return [
        c
        for c in map(json.loads, CHUNKS_PATH.open(encoding="utf-8"))
        if c["company"] == company
    ]


def split(n: int, lots: int) -> list[range]:
    """Coupe 1..n en `lots` tranches consecutives de tailles presque egales."""
    size, extra = divmod(n, lots)
    out, start = [], 1
    for i in range(lots):
        end = start + size + (1 if i < extra else 0)
        out.append(range(start, end))
        start = end
    return out


def write_lot(path: Path, chunks: list[dict], numbers: list[int], answer: str) -> None:
    picked = [chunks[n - 1] for n in numbers]
    pages = [p for c in picked for p in c["pages"]]
    extracts = "\n\n".join(
        f"=== chunk {n} (page {c['page']}) ===\n{c['text']}" for n, c in zip(numbers, picked)
    )
    path.write_text(
        PROMPT.format(
            company=picked[0]["company"],
            year=picked[0]["year"],
            plan=PLAN.format(sommaire=SOMMAIRES[picked[0]["company"]])
            if picked[0]["company"] in SOMMAIRES
            else "",
            a=numbers[0],
            a1=numbers[1] if len(numbers) > 1 else numbers[0],
            b=numbers[-1],
            n=len(numbers),
            first=min(pages),
            last=max(pages),
            answer=answer,
            extracts=extracts,
        ),
        encoding="utf-8",
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--company", default="LVMH")
    ap.add_argument("--lots", type=int, help="defaut : environ 105 chunks par lot")
    args = ap.parse_args()

    chunks = load(args.company)
    if not chunks:
        raise SystemExit(f"aucun chunk pour {args.company}")
    args.lots = args.lots or -(-len(chunks) // 105)

    out = OUT_DIR / slug(args.company)
    (out / "reponses").mkdir(parents=True, exist_ok=True)
    for old in list(out.glob("lot_*.md")) + [out / "reponses.md"]:
        old.unlink(missing_ok=True)

    for k, r in enumerate(split(len(chunks), args.lots), 1):
        write_lot(out / f"lot_{k:02d}.md", chunks, list(r), f"contextes_lot_{k:02d}.md")

    (out / "LISEZMOI.md").write_text(
        GUIDE.format(company=args.company, lots=args.lots, chunks=len(chunks)),
        encoding="utf-8",
    )
    sizes = sorted(p.stat().st_size for p in out.glob("lot_*.md"))
    print(
        f"{args.lots} lots dans {out.relative_to(ROOT)}, chunks 1 à {len(chunks)}, "
        f"{len(chunks) // args.lots} à {-(-len(chunks) // args.lots)} chunks par lot, "
        f"{sizes[0] // 1000} à {sizes[-1] // 1000} Ko par fichier"
    )


if __name__ == "__main__":
    main()
