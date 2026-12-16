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


def request_tokens(prompt, system, schema, output):
    if schema:
        system = ((system + "\n\n") if system else "") + json_instruction(schema)
    return count(system or "") + count(prompt) + CHAT_OVERHEAD + output
