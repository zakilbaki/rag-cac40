"""Comparaison des trois strategies d'historique sur les conversations longues de developpement.

Grille : strategie x budget d'historique x taille du resume ou de l'etat (sliding_window n'a pas de resume).
- --dry : client factice local (reformulation = message recopie, resume vide), aucun appel reseau ; donne le nombre
  exact d'appels par configuration et sert d'estimation de quota ;
- --llm : client Gemini secondaire reel (CONTEXT_API_KEY). Avant chaque configuration, le quota local restant du jour
  doit couvrir son estimation : sinon arret propre (une configuration a moitie en repli fausserait la comparaison).
Les configurations deja mesurees (fichier present) sont sautees : la grille peut s'etaler sur plusieurs jours.
Aucun cache n'intervient. Seule la partie construction est utilisee ; le tiers de controle n'est pas lu.

    python -m eval.compare_strategies --dry
    python -m eval.compare_strategies --llm --budgets 16000 800 --summary-tokens 250 500
    python -m eval.compare_strategies --llm --model gemma-4-26b-a4b-it --budgets 800 --summary-tokens 500

Resultats : un dossier par modele (results/history_strategies/<modele>/) ; quota compte pour ce modele seulement.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from eval import conversation_eval as ce
from eval import conversation_baseline as cv
from src.llm import LLMResponse

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "history_strategies"
BUDGETS = [16000, 800]  # 16 000 : defaut (aucune pression sur ces conversations) ; 800 : historique sous pression
SUMMARY_TOKENS = [250, 500, 1000]  # taille du resume ou de l'etat, a fixer par l'experience


class DryClient:
    """Compte les appels sans reseau : la reformulation recopie le message, le resume et l'etat sont vides."""

    def __init__(self):
        self.calls = {}

    def generate(self, prompt, system=None, max_tokens=1024, temperature=0.0, tag="", schema=None):
        self.calls[tag] = self.calls.get(tag, 0) + 1
        data = {"question": re.search(r"Nouveau message : (.*)", prompt).group(1)} if tag == "ctx-rewrite" else {}
        return LLMResponse("{}", "dry", "dry", len(prompt) // 4, 0, 0.0, 1, schema.model_validate(data))


def full_view_tokens() -> int:
    """Plus grande vue d'historique complete du jeu long (sans limite de budget)."""
    return ce.run("construction", data="long", strategy="sliding_window", budget=10 ** 9)["summary"]["view_tokens_max"]


def grid(budgets: list[int], sizes: list[int], strategies=cv.STRATEGIES) -> list[tuple[str, int, int]]:
    """La taille du resume ne varie que si le budget met l'historique sous pression ; sinon une seule valeur."""
    full = full_view_tokens()
    out = []
    for b in budgets:
        ns = sizes if b < full else [sorted(sizes)[len(sizes) // 2]]
        out.append(("sliding_window", b, ns[0] if len(ns) == 1 else sorted(sizes)[len(sizes) // 2]))
        out += [(s, b, n) for s in ("rolling_summary", "window_state") for n in ns]
    return [x for x in out if x[0] in strategies]


def estimate(strategy: str, budget: int, size: int) -> int:
    dry = DryClient()
    ce.run("construction", llm=dry, data="long", strategy=strategy, budget=budget, summary_tokens=size)
    return sum(dry.calls.values())


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry", action="store_true")
    mode.add_argument("--llm", action="store_true")
    ap.add_argument("--budgets", type=int, nargs="+", default=BUDGETS)
    ap.add_argument("--summary-tokens", type=int, nargs="+", default=SUMMARY_TOKENS)
    ap.add_argument("--model", default=None, help="modele du client secondaire (defaut : CONTEXT_MODEL)")
    ap.add_argument("--strategies", nargs="+", choices=cv.STRATEGIES, default=list(cv.STRATEGIES))
    args = ap.parse_args()
    digest = ce.check_frozen("long")
    from src.cues import question_cues

    configs = grid(args.budgets, args.summary_tokens, args.strategies)
    if args.dry:
        total = 0
        print(f"{'strategie':16s} {'budget':>7s} {'resume':>7s} {'appels':>7s} {'rappels ok (sans LLM reel)':>28s}")
        for s, b, n in configs:
            dry = DryClient()
            r = ce.run("construction", cues=question_cues, llm=dry, data="long", strategy=s, budget=b, summary_tokens=n)
            calls = sum(dry.calls.values())
            total += calls
            print(f"{s:16s} {b:7d} {n:7d} {calls:7d} {r['summary']['recalls']['ok']:28.3f}")
        from src.config import CONTEXT_MODEL, context_limits
        rpd = context_limits(args.model or CONTEXT_MODEL)[2]
        print(f"total : {total} appels ; quota local de {args.model or CONTEXT_MODEL} : {rpd} par jour")
        return

    from src.config import CONTEXT_USAGE_PATH
    from src.llm import get_context_llm, usage_today

    llm = get_context_llm(args.model)
    model = llm.provider.model
    out = OUT / model
    out.mkdir(parents=True, exist_ok=True)
    for s, b, n in configs:
        path = out / f"{s}_b{b}_s{n}.json"
        if path.exists():
            print(f"deja mesure : {path.name}")
            continue
        need = estimate(s, b, n)
        left = llm.limiter.rpd - usage_today(CONTEXT_USAGE_PATH)["requests_by_model"].get(model, 0)
        if need > left:
            print(f"arret : {path.name} demande environ {need} appels, il en reste {left} aujourd'hui")
            break
        r = ce.run("construction", cues=question_cues, llm=llm, data="long", strategy=s, budget=b, summary_tokens=n)
        r["summary"]["data_sha256"] = digest
        path.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        m = r["summary"]
        print(f"{path.name} : rappels {m['recalls']['ok']}, tous tours {m['ok_all']}, fuites {m['leaks_all']}, "
              f"appels {sum(u['calls'] for u in m['llm_usage'].values())}, tokens {m['cumulative']['tokens']}", flush=True)


if __name__ == "__main__":
    main()
