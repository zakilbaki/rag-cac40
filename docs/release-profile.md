# Evaluated v5 release profile

The release preserves the RAG code, prompts, numeric checks and retrieval behavior of the v5 configuration described in the independent evaluation report. The API defaults to v5 and exposes v4 for single-pass comparison. Use the checked-in `.env.example` and avoid overrides when reproducing this profile.

| Component | Frozen setting |
|---|---|
| Corpus | Five French FY2025 universal registration documents in [the source manifest](../data/sources.md) |
| Chunking | 400 e5 tokenizer tokens with 60 tokens of overlap |
| Elasticsearch | 8.19.6; `cac40_bgem3` and `cac40_tables` |
| Dense retrieval | `BAAI/bge-m3`, pinned revision in [config](../src/config.py), normalized vectors |
| Fusion and reranking | 100 candidates per retrieval list, RRF with k=60, BGE reranker v2-m3, 20 candidates per company |
| Tables and excerpt budget | Table retriever enabled, table quota 2, up to 10 excerpts per pass |
| Generator | `gemini-3.5-flash-lite`, 2,048 output tokens, prompt v2, numeric checks v2 |
| Adaptive behavior | LangGraph v5, weak rerank score 0.2, existing conditional second pass |
| Context | Stable hybrid resolver, rolling summary, default history allowance 16,000 estimated tokens and optional separate Groq client |
| Cache | Exact response and retrieval caching. The independent metrics predate the demo run. |

The independent evaluation was run on the frozen baseline with standalone questions. Conversation settings, UI polish and the new local index build command are outside that evaluation. A fresh index rebuild uses the same inputs and encoding recipe. Hardware, PDF extraction versions and HNSW construction can still change individual rankings. A locally restored compatible snapshot avoids a full rebuild.

The [independent evaluation report](../results/rapport_test_final.md) gives denominators, confidence intervals and judging limitations. The [experiment archive](experiments.md) describes the separate context and table work.
