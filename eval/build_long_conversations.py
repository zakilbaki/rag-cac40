"""Conversations longues de developpement pour comparer les strategies d'historique (docs/context_engineering.md).

Construction, deterministe et rejouable :
- source : la partie construction de eval/conversations_dev.jsonl (gelee) ; le tiers de controle n'est pas lu ;
  les conversations dont la premiere question ne nomme pas de societe sont ecartees ;
- 5 conversations longues de 6 segments ; un segment = une conversation courte d'origine, qui commence par une
  question complete (societe nommee) : ses suites restent annotees comme a l'origine ;
- annotations adaptees au contexte long : (1) verification automatique que chaque tour d'origine se resout a
  l'identique dans la conversation longue et seul (regles, sans LLM) ; (2) quatre tours de rappel par conversation,
  annotes pour ce contexte, qui renvoient a un segment ancien (la verification compare ce que l'annotation
  controle : precision ou question, societes, annees) :
    rappel_debut   « Revenons à la toute première question de la conversation : et pour X ? »
    rappel_sujet   « Revenons à la question sur « <indicateur> » de tout à l'heure : et en 2024 ? »  (societe a retrouver)
    rappel_annee   « Revenons à la première question : reprends-la pour 2024. »  (societe et indicateur a retrouver)
    rappel_societe « Revenons à la question sur « <indicateur> » de tout à l'heure : et pour X ? »
- reponses simulees realistes : texte de la reponse v5 deja generee pour la question dev du segment
  (results/rag_eval/adaptive_v2/generations.jsonl) ; aucun appel LLM.

    python -m eval.build_long_conversations      # ecrit eval/conversations_long_dev.jsonl et son empreinte
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from eval import conversation_baseline as cv
from src.companies import detect_companies
from src.config import REPORTS

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "eval" / "conversations_dev.jsonl"
ANSWERS = ROOT / "results" / "rag_eval" / "adaptive_v2" / "generations.jsonl"
OUT = ROOT / "eval" / "conversations_long_dev.jsonl"
SHA = ROOT / "eval" / "conversations_long_dev.sha256"
COMPANIES = [r["company"] for r in REPORTS]
SEGMENTS = 6


def label(message: str) -> str | None:
    """Indicateur tel qu'ecrit par l'utilisateur dans la question d'origine (accents compris)."""
    spans = cv.indicator_spans(message)
    return message[spans[0][0]:spans[0][1]] if spans else None


def other_company(exclude: list[str], k: int) -> str:
    pool = [c for c in COMPANIES if c not in exclude]
    return pool[k % len(pool)]


def recall(category: str, message: str, companies: list[str], periods: list[str] | None, contains: list[str],
           target: int) -> dict:
    return {"message": message, "category": category, "rag_status": "answer", "recall_of": target,
            "gold": {"companies": companies, "periods": periods, "contains": contains, "expect": "question", "dev_id": None}}


def resolve_alone(turns: list[dict]) -> list[tuple[str, str]]:
    conv, out = cv.new_conversation(), []
    for t in turns:
        res = cv.resolve(conv, t["message"])
        cv.record(conv, t["message"], res, cv.clarify_output(res) if res["route"] == "clarification" else
                  {"status": t["rag_status"], "answer": "", "retrieved": [{"company": c} for c in t["gold"]["companies"]]})
        q = res["question"]  # ce que l'annotation verifie : precision ou question, societes, annees
        out.append(("clarify", (), ()) if res["route"] == "clarification" else
                   ("question", tuple(sorted(detect_companies(q))), tuple(sorted(cv.years(q)))))
    return out


def build() -> list[dict]:
    src = [json.loads(x) for x in SOURCE.read_text(encoding="utf-8").splitlines()]
    # un segment doit commencer par une question qui nomme sa societe : sinon son premier tour heriterait du
    # segment precedent et son annotation ne vaudrait plus (conversations ecartees, listees par main)
    src = [r for r in src if r["split"] == "construction" and detect_companies(r["turns"][0]["message"])]
    answers = {}
    for x in ANSWERS.read_text(encoding="utf-8").splitlines():
        g = json.loads(x)
        answers[g["id"]] = g.get("answer") or g.get("reason") or ""
    convs = []
    for i in range(0, len(src) - SEGMENTS + 1, SEGMENTS):
        group, turns, firsts = src[i:i + SEGMENTS], [], []
        for k, seg in enumerate(group, 1):
            first = seg["turns"][0]
            assert first["category"] == "initial" and first["gold"]["companies"], seg["conv"]
            firsts.append(first)
            for t in seg["turns"]:  # reponse v5 deja generee pour la question du tour lui-meme, sinon aucune
                ans = answers.get(t["gold"].get("dev_id"), "") if t["rag_status"] in ("answer", "partial") else ""
                turns.append(t | {"segment": k, "source": seg["conv"], "sim_answer": ans})
            labelled = [j for j, f in enumerate(firsts) if label(f["message"])]
            n = len(group)
            if k == 3:  # rappel du tout premier tour, autre societe
                f = firsts[0]
                c = other_company(f["gold"]["companies"], i)
                turns.append(recall("rappel_debut", f"Revenons à la toute première question de la conversation : et pour {c} ?",
                                    [c], cv.years(f["message"]) or None, f["gold"]["contains"], 1) | {"segment": k})
            if k == 5 and len(labelled) > 1:  # rappel d'un sujet ancien par son indicateur : societe a retrouver
                j = labelled[1]
                f = firsts[j]
                turns.append(recall("rappel_sujet", f"Revenons à la question sur « {label(f['message'])} » de tout à l'heure : et en 2024 ?",
                                    f["gold"]["companies"], ["2024"], f["gold"]["contains"], j + 1) | {"segment": k})
            if k == n:  # fin : premier tour, autre annee ; puis un sujet du milieu, autre societe
                f = firsts[0]
                turns.append(recall("rappel_annee", "Revenons à la première question : reprends-la pour 2024.",
                                    f["gold"]["companies"], ["2024"], f["gold"]["contains"], 1) | {"segment": k})
                mid = [j for j in labelled if 2 <= j <= 3] or labelled[-1:]
                j = mid[0]
                f = firsts[j]
                c = other_company(f["gold"]["companies"], i + 1)
                turns.append(recall("rappel_societe", f"Revenons à la question sur « {label(f['message'])} » de tout à l'heure : et pour {c} ?",
                                    [c], cv.years(f["message"]) or None, f["gold"]["contains"], j + 1) | {"segment": k})
        for x in turns:  # reponse simulee d'un rappel : celle de la question rappelee
            if "recall_of" in x:
                x["sim_answer"] = ""  # aucune reponse generee pour cette nouvelle question
        # annotations d'origine valables dans le contexte long : resolution identique, tour par tour (sans LLM)
        long_res = resolve_alone(turns)
        for seg in group:
            idx = [j for j, t in enumerate(turns) if t.get("source") == seg["conv"]]
            assert [long_res[j] for j in idx] == resolve_alone(seg["turns"]), seg["conv"]
        convs.append({"conv": f"L{len(convs) + 1}", "split": "construction", "sources": [s["conv"] for s in group],
                      "turns": turns})
    return convs


def main() -> None:
    convs = build()
    text = "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in convs)
    OUT.write_text(text, encoding="utf-8")
    SHA.write_text(f"{hashlib.sha256(text.encode()).hexdigest()}  {OUT.name}\n")
    n = sum(len(c["turns"]) for c in convs)
    rec = [t for c in convs for t in c["turns"] if "recall_of" in t]
    print(f"{len(convs)} conversations, {n} tours (de {min(len(c['turns']) for c in convs)} à "
          f"{max(len(c['turns']) for c in convs)}), {len(rec)} rappels annotés")


if __name__ == "__main__":
    main()
