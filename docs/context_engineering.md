# Conversational context

The [API](../src/api.py) resolves user references before looking up an answer. The RAG receives only the resulting question. Retrieval, citations, Gemini generation, the adaptive v5 graph and both application caches keep their existing contracts. The graph's own query reformulation after a weak retrieval pass is independent of conversation handling.

## Request flow

1. A request without a session or the first message in a session bypasses the context model. The pipeline sees the exact question accepted by FastAPI.
2. On every subsequent turn, [the resolver](../src/conversation.py) sends the rolling summary, recent exchanges and new message to Gemini 3.5 Flash-Lite by default. Complete questions, topic changes and replies to clarifications all follow this path.
3. The model returns a standalone question or a request for clarification. The latter is displayed directly with HTTP 200, `status=clarify` and an empty retrieval question. The user can answer in the same session.
4. Only a validated question proceeds to the existing answer cache and RAG. The service records the new turn and any staged summary after the pipeline succeeds. A context error leaves the previous session intact.

Each turn includes the original message, resolved question, status and any pending clarification. The model sees no answer prose, claims, retrieved fragments or citation numbers. This prevents a wrong earlier figure from becoming an allowed number in a new question. A reference that depends on information found only in an old answer can require clarification. Past rewrites can still be wrong. Explicit user messages have priority.

## History and request limits

| Setting | Default | Scope |
|---|---:|---|
| `CONTEXT_HISTORY_TOKENS` | 4,000 | Serialized summary and recent turns |
| `CONTEXT_KEEP_RECENT` | 3 | Minimum intact suffix when compressing |
| `CONTEXT_SUMMARY_TOKENS` | 500 | Maximum serialized topic list |
| `CONTEXT_RAW_MAX_TURNS` | 50 | Raw turn storage |
| `CONTEXT_RAW_MAX_CHARS` | 200,000 | Raw character budget |

The API uses rolling summaries. Only the experimental baseline uses the older strategy selector. A dedicated compression prompt merges the existing summary and the oldest contiguous prefix that fits into a single request. Topic entries retain turn IDs, companies, periods, metrics, comparisons, constraints and references. Validation checks turn coverage, allowed numbers, company sets and explicit years within each topic. It cannot certify semantic equivalence. After folding a prefix, the service measures the new view again. It blocks the request if even the recent suffix cannot fit.

The [token counter](../src/context_tokens.py) uses a UTF-8 byte estimate for Gemini and `o200k_harmony` for GPT-OSS. The provider limit applies separately to compression and rewriting. Each reservation includes the actual system instructions, JSON Schema instruction, serialized user payload, a 128-token allowance for the chat template, and the maximum completion including reasoning. The allowance is an estimate. The limiter reserves this full amount on every attempt. The model context window and the minute throughput limit are different constraints.

Install dependencies and cache the vocabulary once before going offline.

```bash
pip install -r requirements.txt
python -c "import tiktoken; tiktoken.get_encoding('o200k_harmony')"
```

Set `CONTEXT_GEMINI_TEST_API_KEY` in the local environment. For GPT-OSS, set `CONTEXT_MODEL=openai/gpt-oss-20b` and `GROQ_API_KEY`. Existing environment values override the new defaults. In particular check for a previous `CONTEXT_HISTORY_TOKENS=16000` setting. The Docker image caches the tokenizer at build time. The unit suite substitutes an offline encoder and fake clients.

## Errors and instrumentation

| HTTP | Code | Meaning |
|---|---|---|
| 422 | `context_budget` | No valid summary or request fits the configured limits |
| 429 | `context_quota` | Context quota exhausted or rate limited |
| 502 | `context_invalid` | Invalid schema or a failed provenance check |
| 503 | `context_unavailable` | Missing client, unavailable service or transport failure |

No context error triggers a search on the raw follow-up. The interface also stops on session expiry instead of replaying the follow-up as an isolated first message. Ordinary RAG errors keep their existing codes.

`context.llm` separates rewrite and compression usage. The RAG's own `usage` remains separate, including on an answer-cache hit. `/health` reports local estimates only. [Groq's rate limits](https://console.groq.com/docs/rate-limits) are shared by the organization. The remaining-request header reports daily requests and the remaining-token header reports minute tokens. Neither provides the organization's remaining daily tokens.

## Evaluation

[Baseline A](../eval/conversation_baseline.py) preserves the rule router, conditional model calls, fallback and original memory strategies for offline experiments. The earlier design and historical results are available in the [pre-change documentation](https://github.com/zakilbaki/rag-cac40/blob/8cef2bbd4e300747e61aaf5c0f236a44ba734fd8/docs/context_engineering.md). The API never imports that router.

Run `python -m pytest -q tests` for offline tests and `python -m eval.context_pair` to validate the paired sample without API calls. See the [development report](../results/context_pair.md) for the measured trade-offs and limits of this comparison.

## Gemini development comparison

The dedicated evaluation client uses Gemini 3.5 Flash-Lite and reads
`CONTEXT_GEMINI_TEST_API_KEY` from the selected local environment file. Set
`CONTEXT_MODEL=gemini-3.5-flash-lite` to select Gemini for API follow-ups with
its dedicated `CONTEXT_GEMINI_TEST_API_KEY` configuration.

Both models use the same resolver, French prompts, recent turns and summary
schema. The Gemini adapter uses native JSON Schema and minimal thinking.
Planning and rate limiting use a conservative UTF-8 byte estimate for the
history and the complete request, including system prompt, schema, framing and
output reserve. Reporting uses the provider's actual token usage, including
reasoning. This estimate can trigger compression earlier than the Groq
tokenizer. The runner checks that all 19 fixed histories fit before starting.
Groq's token counter is unchanged.

Run `python -m eval.context_gemini` to verify the sample offline. The live
command uses `--live --env-file PATH`. It performs one structured key check
before replaying the 19 annotated follow-ups with the recorded prefixes from
the revised GPT-OSS run. Fixed prefixes control for accumulated conversation
differences, so this measures per-turn quality rather than propagation.
Every attempt, including the key check and retries, shares a persistent
30-attempt cap. The run exercises the context provider only. Gemini quotas
vary by project and can be checked in [AI Studio](https://aistudio.google.com/rate-limit).

## Frozen control replay

The control runner replays all 15 existing control conversations in order with
one fresh session per conversation. Each subsequent turn sees the earlier
decisions from the same run. The simulated RAG returns only annotated status
and a generic clarification when applicable. It sends no evidence or model
answer into the context history. References that require a specific fact from
an earlier answer can only be resolved when the earlier turns define an
independent selection criterion or the user supplies the fact.

The runner requires the development fingerprint, checks the local quota
estimate, then makes one structured Gemini availability probe. Google quotas
are shared by project. The probe verifies current access to the model, while
the exact organization-wide daily balance is unavailable to the runner.
The control ledger allows at most 60 attempts, including the probe, compression
and retries. The raw control output stays in the ignored cache directory.

Semantic review checks whether a question is understandable in isolation,
keeps the intended change and all relevant slots, and preserves the direction
and scope of comparisons. It checks which detail a clarification asks for.
A turn that matches the automatic labels can still fail this review.
