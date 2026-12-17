"""Appel LLM independant du fournisseur (Gemini ou Claude).

    llm = get_llm()                      # LLM_PROVIDER dans .env, gemini par defaut
    r = llm.generate("question", system="consignes", max_tokens=512)
    r.text, r.input_tokens, r.output_tokens

Ce module gere :
- les quotas (requetes/minute, tokens/minute, requetes/jour), avant chaque appel ;
- les erreurs 429 et 5xx : nouvel essai avec attente exponentielle, ou le delai
  demande par l'API s'il est donne ;
- le suivi des tokens : une ligne par appel dans .cache/llm/usage.jsonl (hors git).

La cle API est lue dans l'environnement au moment de creer le client et n'est
gardee nulle part ailleurs : ni dans les objets, ni dans les logs, ni dans les erreurs.

    python -m src.llm ping       # verifie le modele et fait un appel de test
    python -m src.llm usage      # consommation du jour
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import random
import re
import time
from collections import deque
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from src.config import (ANSWER_MODEL, CONTEXT_MODEL, CONTEXT_USAGE_PATH, OPENAI_COMPAT, context_limits, context_provider,
                        GEMINI_LIMITS, GEMINI_MODEL, GEMINI_RPD, GEMINI_RPM, GEMINI_TPM, LLM_PROVIDER, LLM_USAGE_PATH)

PACIFIC = ZoneInfo("America/Los_Angeles")  # le quota journalier Gemini repart a minuit, heure du Pacifique
RETRY_CODES = {429, 500, 502, 503, 504, 529}
MAX_ATTEMPTS = 5
BASE_DELAY = 2.0  # secondes ; 2, 4, 8, 16... plafonne a MAX_DELAY
MAX_DELAY = 60.0

log = logging.getLogger("llm")


class QuotaExceeded(RuntimeError):
    """Quota journalier atteint : inutile de reessayer avant minuit (Pacifique)."""


@dataclass
class LLMResponse:
    text: str
    provider: str
    model: str
    input_tokens: int
    output_tokens: int  # reponse + reflexion eventuelle (facturees en sortie)
    latency_ms: float
    attempts: int
    parsed: object = None  # objet pydantic quand un schema de sortie est demande


class RetryableError(Exception):
    """Erreur passagere (429, 5xx) normalisee par un fournisseur."""

    def __init__(self, code: int, retry_after: float | None = None):
        super().__init__(f"erreur {code}")
        self.code, self.retry_after = code, retry_after


def estimate_tokens(text: str) -> int:
    """Estimation prudente (environ 3 caracteres par token en francais) pour le quota par minute."""
    return len(text) // 3 + 1


def backoff(attempt: int, retry_after: float | None, rng: random.Random = random.Random()) -> float:
    """Attente avant l'essai attempt + 1 (attempt commence a 1)."""
    if retry_after is not None:
        return min(retry_after + 1.0, MAX_DELAY)
    return min(BASE_DELAY * 2 ** (attempt - 1), MAX_DELAY) * (1 + 0.25 * rng.random())


# ---------- quotas ----------

class RateLimiter:
    """Fenetre glissante de 60 s pour les requetes et les tokens ; compteur journalier relu dans le journal.

    Un limiteur par modele : Gemini compte les quotas separement pour chaque modele.
    model=None compte toutes les requetes du fournisseur (ancien comportement).
    """

    def __init__(self, rpm: int, tpm: int, rpd: int, usage_path: Path, provider: str = "gemini",
                 model: str | None = None, clock=time.time, sleep=time.sleep, tpd: int | None = None):
        self.rpm, self.tpm, self.rpd, self.tpd, self.provider, self.model = rpm, tpm, rpd, tpd, provider, model
        self.path, self.clock, self.sleep = usage_path, clock, sleep
        self.window: deque[tuple[float, int]] = deque()  # (instant, tokens estimes)
        self.day = self._day()
        self.today, self.tokens_today = self._count_today()

    def _day(self) -> str:
        return datetime.fromtimestamp(self.clock(), PACIFIC).date().isoformat()

    def _count_today(self) -> int:
        """(requetes, tokens) du jour pour ce fournisseur et ce modele, relus dans le journal."""
        if not self.path.exists():
            return 0, 0
        n = k = 0
        for line in self.path.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if (r.get("day") == self.day and r.get("provider") == self.provider
                    and (self.model is None or r.get("model") == self.model)):
                n += 1
                k += r.get("input_tokens", 0) + r.get("output_tokens", 0)
        return n, k

    def acquire(self, tokens: int) -> None:
        """Bloque jusqu'a ce que l'appel tienne dans les quotas, puis le compte."""
        if self._day() != self.day:
            self.day, self.today, self.tokens_today = self._day(), 0, 0
        if tokens > self.tpm:  # ne tiendrait jamais dans la fenetre : attendre serait infini
            raise ValueError(f"requete estimee a {tokens} tokens, au-dela du quota de {self.tpm} tokens/minute")
        if self.tpd is not None and self.tokens_today + tokens > self.tpd:
            raise QuotaExceeded(f"{self.model or self.provider} : {self.tokens_today}/{self.tpd} tokens aujourd'hui")
        if self.today >= self.rpd:
            raise QuotaExceeded(f"{self.model or self.provider} : {self.today}/{self.rpd} requetes aujourd'hui "
                                f"(jour Pacifique {self.day})")
        while True:
            now = self.clock()
            while self.window and now - self.window[0][0] >= 60:
                self.window.popleft()
            used = sum(t for _, t in self.window)
            if len(self.window) < self.rpm and used + tokens <= self.tpm:
                break
            wait = 60 - (now - self.window[0][0]) + 0.1 if self.window else 1.0
            log.info("quota par minute atteint, attente %.1f s", wait)
            self.sleep(wait)
        self.window.append((self.clock(), tokens))
        self.today += 1
        self.tokens_today += tokens

    def status(self) -> dict:
        now = self.clock()
        recent = [(t0, t) for t0, t in self.window if now - t0 < 60]
        return {"model": self.model, "day": self.day, "requests_today": self.today, "rpd": self.rpd,
                "requests_last_min": len(recent), "tokens_last_min_est": sum(t for _, t in recent)}


# ---------- fournisseurs ----------

class GeminiProvider:
    name = "gemini"

    def __init__(self, model: str, key_env: str = "GEMINI_API_KEY"):
        from google import genai
        from google.genai import types

        key = os.environ.get(key_env, "").strip()
        if not key:
            raise RuntimeError(f"{key_env} absente : la renseigner dans .env (voir .env.example)")
        # retries du SDK coupes : ils sont faits ici, une seule fois, avec le suivi des quotas
        self._client = genai.Client(api_key=key, http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=1)))
        self._types = types
        self.model = model

    def __repr__(self) -> str:
        return f"GeminiProvider(model={self.model!r})"

    def call(self, prompt: str, system: str | None, max_tokens: int, temperature: float, schema=None) -> tuple[str, int, int]:
        from google.genai import errors

        json_out = {"response_mime_type": "application/json", "response_schema": schema} if schema else {}
        if schema and self.model == "gemini-3.5-flash-lite" and getattr(self, "context_request", False):
            json_out = {"response_mime_type": "application/json",
                        "response_json_schema": schema.model_json_schema(),
                        "thinking_config": self._types.ThinkingConfig(thinking_level="MINIMAL")}
        if self.model.startswith("gemma"):  # ni consigne systeme ni JSON contraint : tout passe dans le message
            prompt = "\n\n".join(x for x in (system, json_instruction(schema) if schema else None, prompt) if x)
            system, json_out = None, {}
            max_tokens += GEMMA_OUTPUT_RESERVE  # sorties tronquees au plafond lors de la validation (253/256, 1597/1600)
        cfg = self._types.GenerateContentConfig(system_instruction=system, max_output_tokens=max_tokens,
                                                temperature=temperature, **json_out)
        try:
            r = self._client.models.generate_content(model=self.model, contents=prompt, config=cfg)
        except errors.APIError as e:
            if e.code in RETRY_CODES:
                raise RetryableError(e.code, gemini_retry_delay(e.details)) from None
            raise RuntimeError(f"Gemini {e.code} {e.status} : {e.message}") from None
        u = r.usage_metadata
        out = (u.candidates_token_count or 0) + (u.thoughts_token_count or 0) if u else 0
        return r.text or "", (u.prompt_token_count or 0) if u else 0, out

    def models(self) -> list[str]:
        return [m.name.removeprefix("models/") for m in self._client.models.list()]


def gemini_retry_delay(details) -> float | None:
    """Lit le delai conseille ("retryDelay": "17s") dans le corps d'une erreur 429."""
    m = re.search(r"'retryDelay': '([\d.]+)s'|\"retryDelay\": \"([\d.]+)s\"", str(details))
    return float(m.group(1) or m.group(2)) if m else None


GEMMA_OUTPUT_RESERVE = int(os.getenv("GEMMA_OUTPUT_RESERVE", "2048"))  # tokens de sortie en plus pour Gemma


def json_instruction(schema) -> str:
    """Sortie JSON demandee par consigne (modeles sans JSON contraint), validee ensuite par parse_json."""
    return ("Réponds uniquement par un objet JSON conforme à ce schéma, sans texte autour :\n"
            + json.dumps(schema.model_json_schema(), ensure_ascii=False))


class OpenAICompatProvider:
    """Tout fournisseur a l'API OpenAI Chat Completions (Groq, etc.) : httpx, sans SDK supplementaire.

    Sortie structuree : mode JSON (response_format json_object) et schema dans la consigne, valide ensuite par
    parse_json ; extra : parametres propres au modele (ex. effort de raisonnement), ajoutes au corps de la requete.
    """

    def __init__(self, name: str, model: str, base_url: str, key_env: str, extra: dict | None = None, timeout: float = 60.0):
        import httpx

        key = os.environ.get(key_env, "").strip()
        if not key:
            raise RuntimeError(f"{key_env} absente : la renseigner dans .env (voir .env.example)")
        self._http = httpx.Client(base_url=base_url, timeout=timeout, headers={"Authorization": f"Bearer {key}"})
        self.name, self.model, self.extra = name, model, extra or {}

    def __repr__(self) -> str:
        return f"OpenAICompatProvider(name={self.name!r}, model={self.model!r})"

    def call(self, prompt: str, system: str | None, max_tokens: int, temperature: float, schema=None) -> tuple[str, int, int]:
        import httpx

        if schema:
            system = ((system + "\n\n") if system else "") + json_instruction(schema)
        messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        body = {"model": self.model, "messages": messages, "max_tokens": max_tokens, "temperature": temperature,
                **({"response_format": {"type": "json_object"}} if schema else {}), **self.extra}
        try:
            r = self._http.post("/chat/completions", json=body)
        except httpx.TransportError as e:
            raise RetryableError(503) from e
        if r.status_code in RETRY_CODES:
            ra = r.headers.get("retry-after")
            raise RetryableError(r.status_code, float(ra) if ra and ra.replace(".", "", 1).isdigit() else None)
        if r.status_code != 200:
            msg = (r.json().get("error") or {}).get("message", "") if "json" in r.headers.get("content-type", "") else ""
            raise RuntimeError(f"{self.name} {r.status_code} : {msg[:300]}")
        data = r.json()
        u = data.get("usage") or {}
        return (data["choices"][0]["message"].get("content") or "", u.get("prompt_tokens", 0),
                u.get("completion_tokens", 0))


# parametres propres a certains modeles OpenAI-compatibles (raisonnement court : sortie JSON dans le plafond)
OPENAI_COMPAT_EXTRA = {"openai/gpt-oss-120b": {"reasoning_effort": "low"}, "openai/gpt-oss-20b": {"reasoning_effort": "low"},
                       "qwen/qwen3.8-27b": {"reasoning_effort": "none"}}


class ClaudeProvider:
    name = "claude"

    def __init__(self, model: str):
        import anthropic

        key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        if not key:
            raise RuntimeError("ANTHROPIC_API_KEY absente : la renseigner dans .env")
        self._client = anthropic.Anthropic(api_key=key, max_retries=0)
        self.model = model

    def __repr__(self) -> str:
        return f"ClaudeProvider(model={self.model!r})"

    def call(self, prompt: str, system: str | None, max_tokens: int, temperature: float, schema=None) -> tuple[str, int, int]:
        import anthropic

        if schema:  # sortie JSON demandee par consigne, validee ensuite par LLM.generate
            system = (system or "") + "\n\n" + json_instruction(schema)
        kw = {"system": system} if system else {}
        try:
            r = self._client.messages.create(model=self.model, max_tokens=max_tokens, temperature=temperature,
                                             messages=[{"role": "user", "content": prompt}], **kw)
        except anthropic.APIStatusError as e:
            if e.status_code in RETRY_CODES:
                ra = e.response.headers.get("retry-after")
                raise RetryableError(e.status_code, float(ra) if ra and ra.replace(".", "", 1).isdigit() else None) from None
            raise RuntimeError(f"Claude {e.status_code} : {e.message}") from None
        text = "".join(b.text for b in r.content if b.type == "text")
        return text, r.usage.input_tokens, r.usage.output_tokens


# ---------- interface commune ----------

class LLM:
    def __init__(self, provider, limiter: RateLimiter | None = None, usage_path: Path = LLM_USAGE_PATH, sleep=time.sleep,
                 request_budget=None):
        self.request_budget = request_budget
        self.provider, self.limiter, self.usage_path, self.sleep = provider, limiter, usage_path, sleep

    def generate(self, prompt: str, system: str | None = None, max_tokens: int = 1024, temperature: float = 0.0,
                 tag: str = "", schema=None) -> LLMResponse:
        """schema : classe pydantic ; la reponse est alors du JSON valide, lu dans LLMResponse.parsed."""
        reserve = GEMMA_OUTPUT_RESERVE if self.provider.model.startswith("gemma") else 0
        est = estimate_tokens(prompt + (system or "")) + max_tokens + reserve
        if self.request_budget is not None:
            est = self.request_budget(prompt, system, schema, max_tokens)
        elif isinstance(self.provider, OpenAICompatProvider) and self.provider.name == "groq":
            from .context_tokens import request_tokens
            est = request_tokens(prompt, system, schema, max_tokens)
        t0 = time.perf_counter()
        for attempt in range(1, MAX_ATTEMPTS + 1):
            if self.limiter:
                self.limiter.acquire(est)
            try:
                extra = {"schema": schema} if schema else {}
                text, n_in, n_out = self.provider.call(prompt, system, max_tokens, temperature, **extra)
            except RetryableError as e:
                self._log(tag, attempt, e.code, 0, 0)
                if attempt == MAX_ATTEMPTS:
                    raise RuntimeError(f"{self.provider.name} : erreur {e.code} apres {attempt} essais") from None
                wait = backoff(attempt, e.retry_after)
                log.warning("%s : erreur %s, nouvel essai dans %.1f s (%d/%d)", self.provider.name, e.code, wait, attempt, MAX_ATTEMPTS)
                self.sleep(wait)
                continue
            self._log(tag, attempt, 200, n_in, n_out)
            return LLMResponse(text, self.provider.name, self.provider.model, n_in, n_out,
                               (time.perf_counter() - t0) * 1000, attempt, parse_json(text, schema) if schema else None)
        raise AssertionError("inatteignable")

    def _log(self, tag: str, attempt: int, status: int, n_in: int, n_out: int) -> None:
        """Une ligne par requete envoyee (y compris les echecs, qui comptent dans le quota journalier)."""
        self.usage_path.parent.mkdir(parents=True, exist_ok=True)
        now = datetime.now(PACIFIC)
        rec = {"ts": now.isoformat(timespec="seconds"), "day": now.date().isoformat(), "provider": self.provider.name,
               "model": self.provider.model, "status": status, "attempt": attempt, "input_tokens": n_in,
               "output_tokens": n_out, "tag": tag}
        with self.usage_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec) + "\n")


def parse_json(text: str, schema):
    """Valide la reponse contre le schema ; tolere un bloc ```json autour (Claude)."""
    from pydantic import ValidationError

    m = re.search(r"\{.*\}", text, re.S)
    try:
        return schema.model_validate_json(m.group(0) if m else text)
    except ValidationError as e:
        raise ValueError(f"sortie structuree invalide : {e.error_count()} erreur(s)") from None


def get_llm(provider: str = LLM_PROVIDER, model: str | None = None) -> LLM:
    """model : GEMINI_MODEL (generation) par defaut, JUDGE_MODEL pour le juge ; quotas propres a chaque modele."""
    if provider == "gemini":
        model = model or GEMINI_MODEL
        rpm, tpm, rpd = GEMINI_LIMITS.get(model, (GEMINI_RPM, GEMINI_TPM, GEMINI_RPD))
        return LLM(GeminiProvider(model), RateLimiter(rpm, tpm, rpd, LLM_USAGE_PATH, model=model))
    if provider == "claude":
        return LLM(ClaudeProvider(ANSWER_MODEL))  # quotas Anthropic geres par l'API (429 + retry-after)
    raise ValueError(f"fournisseur inconnu : {provider}")


def get_context_llm(model: str | None = None, *, gemini_test: bool = False) -> LLM:
    """Client secondaire du contexte conversationnel (reformulation, compression, etat) : cle CONTEXT_API_KEY, modele
    CONTEXT_MODEL (ou model : Gemini ou Gemma de l'API Gemini Developer), limites propres au modele (context_limits),
    journal d'usage propre (CONTEXT_USAGE_PATH, compte par modele). Le client de la generation ne change pas."""
    model = model or CONTEXT_MODEL
    try:
        name = context_provider(model)
    except ValueError as e:
        raise RuntimeError(str(e)) from None
    from .config import CONTEXT_GEMINI_TEST_MODEL
    from .context_tokens import gemini_request_tokens

    if gemini_test and model != CONTEXT_GEMINI_TEST_MODEL:
        raise ValueError("The test key is reserved for Gemini 3.5 Flash-Lite")
    if name == "gemini":
        if model == CONTEXT_GEMINI_TEST_MODEL:
            provider = GeminiProvider(model, key_env="CONTEXT_GEMINI_TEST_API_KEY")
        else:
            provider = GeminiProvider(model, key_env="CONTEXT_API_KEY")
        provider.context_request = model == CONTEXT_GEMINI_TEST_MODEL
    else:
        provider = OpenAICompatProvider(name, model, **OPENAI_COMPAT[name], extra=OPENAI_COMPAT_EXTRA.get(model))
    rpm, tpm, rpd, tpd = context_limits(model)
    limiter = RateLimiter(rpm, tpm, rpd, CONTEXT_USAGE_PATH, provider=name, model=model, tpd=tpd)
    return LLM(provider, limiter, usage_path=CONTEXT_USAGE_PATH,
               request_budget=gemini_request_tokens if model == CONTEXT_GEMINI_TEST_MODEL else None)


def usage_today(path: Path = LLM_USAGE_PATH) -> dict:
    day = datetime.now(PACIFIC).date().isoformat()
    rows = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []
    rows = [r for r in rows if r["day"] == day]
    by_model = {}
    for r in rows:
        by_model[r.get("model", "?")] = by_model.get(r.get("model", "?"), 0) + 1
    return {"day": day, "requests": len(rows), "requests_by_model": by_model, "errors": sum(r["status"] != 200 for r in rows),
            "input_tokens": sum(r["input_tokens"] for r in rows), "output_tokens": sum(r["output_tokens"] for r in rows)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["ping", "usage"])
    ap.add_argument("--provider", default=LLM_PROVIDER, choices=["gemini", "claude"])
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(name)s : %(message)s")
    for noisy in ("httpx", "httpx2", "httpcore", "google_genai", "anthropic"):
        logging.getLogger(noisy).setLevel(logging.WARNING)  # ces logs peuvent contenir des en-tetes HTTP
    if args.cmd == "usage":
        print(json.dumps(usage_today(), indent=1))
        return
    llm = get_llm(args.provider)
    if args.provider == "gemini":
        found = [m for m in llm.provider.models() if "flash-lite" in m]
        print("modeles flash-lite disponibles :", ", ".join(found) or "aucun")
        if llm.provider.model not in found:
            raise SystemExit(f"{llm.provider.model} absent de la liste : verifier GEMINI_MODEL")
    r = llm.generate("Réponds uniquement par le mot : OK", max_tokens=64, tag="ping")
    print(f"{r.provider} {r.model} : {r.text.strip()!r} | entree {r.input_tokens} tok, sortie {r.output_tokens} tok, "
          f"{r.latency_ms:.0f} ms, essais {r.attempts}")
    print("aujourd'hui :", usage_today())


if __name__ == "__main__":
    main()
