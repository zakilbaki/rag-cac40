"""GPT-OSS token accounting shared by planning and Groq's per-attempt limiter."""
from functools import lru_cache

from .llm import json_instruction

# Reserve space for role markers and the provider's hidden chat template.
CHAT_OVERHEAD = 128


@lru_cache(maxsize=1)
def encoding():
    import tiktoken
    return tiktoken.get_encoding("o200k_harmony")


def count(text: str) -> int:
    return len(encoding().encode_ordinary(text))


def gemini_text_budget(text):
    """Conservative local reservation for text, without a countTokens request."""
    return len(text.encode("utf-8"))


def gemini_request_tokens(prompt, system, schema, output):
    import json

    schema_text = json.dumps(schema.model_json_schema(), ensure_ascii=False) if schema else ""
    return sum(map(gemini_text_budget, (prompt, system or "", schema_text))) + CHAT_OVERHEAD + output


def request_tokens(prompt, system, schema, output):
    if schema:
        system = ((system + "\n\n") if system else "") + json_instruction(schema)
    return count(system or "") + count(prompt) + CHAT_OVERHEAD + output
