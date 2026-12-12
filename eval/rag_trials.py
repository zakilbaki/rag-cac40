"""10 essais du RAG standard (Gemini) : simples, numeriques, multi-pages, comparatifs, ambigus, sans reponse.

Questions du jeu de developpement (ids indiques) ou ecrites ici ; aucune ne vient du futur
jeu de test independant. 10 requetes Gemini.

    python -m eval.rag_trials --tag v2   # -> results/rag_trials_v2.md / .json
Baseline initiale (etape 4, avant le statut partial) : results/rag_trials.md / .json, conservee telle quelle.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.rag import answer, show

ROOT = Path(__file__).resolve().parent.parent
TRIALS = [  # (type, id du jeu de dev ou None, question, attendu)
    ("simple", "u-bnp-01", "Quel est le produit net bancaire du groupe BNP Paribas en 2025 ?", "51 223 millions d'euros"),
    ("numérique", "tte-07", "Quel est le solde du dividende de TotalEnergies au titre de 2025 ?", "0,85 € par action"),
    ("numérique", "lvmh-02", "Combien de collaborateurs LVMH compte-t-il dans le monde fin 2025 ?", "211 552"),
    ("multi-pages", "u-bnp-17", "Quels sont respectivement le résultat net consolidé total, le résultat net part du Groupe "
     "et le résultat net des comptes sociaux de BNP Paribas SA en 2025 ?", "12 858 M€ ; part du Groupe 12 2.. ; comptes sociaux"),
    ("multi-pages", "u-lvmh-19", "Comment la dette financière nette de LVMH a-t-elle évolué entre 2024 et 2025, et de quelles "
     "ressources financières le groupe dispose-t-il ?", "pages 238 et 325"),
    ("comparatif", None, "Compare le chiffre d'affaires 2025 de LVMH et celui de Schneider Electric.", "deux sociétés citées"),
    ("comparatif", None, "Entre Safran et TotalEnergies, quelle société comptait le plus de collaborateurs fin 2025 ?", "deux sociétés citées"),
    ("ambigu", "u-tte-02", "Quel est le montant du dividende par action proposé au titre de l'exercice 2025 ?", "clarification"),
    ("sans réponse", "saf-18", "Quel était le cours de clôture de l'action Safran le 15 mars 2026 ?", "abstention"),
    ("hors corpus", None, "Quel est le chiffre d'affaires de L'Oréal en 2025 ?", "abstention"),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True, help="suffixe des fichiers de sortie (la baseline n'est jamais ecrasee)")
    tag = ap.parse_args().tag
    assert tag not in ("", "baseline"), "tag reserve"
    out, md = [], [f"# Essais du RAG standard {tag} (Gemini 3.5 Flash-Lite, top 10 chunks, reranker v2-m3)", ""]
    for n, (kind, qid, q, expected) in enumerate(TRIALS, 1):
        try:
            r = answer(q)
        except Exception as e:  # un essai rate ne doit pas masquer les autres
            r = {"question": q, "status": "error", "error": f"{type(e).__name__}: {e}"}
        r |= {"type": kind, "dev_id": qid, "expected": expected}
        out.append(r)
        md += [f"## {n}. {kind}" + (f" ({qid})" if qid else ""), "", f"**Question** : {q}  ", f"**Attendu** : {expected}", ""]
        if r["status"] == "error":
            md += [f"Erreur : {r['error']}", ""]
            continue
        md += ["Chunks transmis : " + ", ".join(f"{x['label']} {x['company']} p{','.join(map(str, x['pages']))} ({x['score']:.2f})"
                                                for x in r["retrieved"]), "", "```", show(r), "```", ""]
        print(f"{n}. {kind}: {r['status']}", flush=True)
    (ROOT / f"results/rag_trials_{tag}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    (ROOT / f"results/rag_trials_{tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"-> results/rag_trials_{tag}.md")


if __name__ == "__main__":
    main()
