# Experimental branches

The v1.0.0 release uses the evaluated v5 RAG configuration with the existing hybrid conversation layer. The following branches preserve separate research results.

## Systematic conversation resolution

[Branch](https://github.com/zakilbaki/rag-cac40/tree/codex/systematic-context) · [Development replay](https://github.com/zakilbaki/rag-cac40/blob/8e1f8ed9f04230b9e8903a2934391db4c4c238ea/results/context_pair.md) · [Frozen control report](https://github.com/zakilbaki/rag-cac40/blob/8e1f8ed9f04230b9e8903a2934391db4c4c238ea/results/context_gemini_control.md)

The rules baseline scored 19/19 by the development checks. Revised systematic GPT-OSS-20B scored 12/19 and missed both ambiguities. A full fixed-history Gemini development replay passed 16/19. Fixed prefixes control for history differences and cannot measure propagation. The frozen Gemini control pass replayed 15 full conversations and passed 40/46 automatic checks and 37/46 semantic checks. The review found missing referents, two invalid outputs and errors that carried across later turns. The control run did not exercise compression.

## Tabular retrieval

[Branch](https://github.com/zakilbaki/rag-cac40/tree/codex/tabular-retrieval) · [Development report](https://github.com/zakilbaki/rag-cac40/blob/c839703e877bcd959497922ddfcdc84efc7e5e20/results/tabular_replay.md)

The replay held the retrieval candidate pool and model scores fixed on 178 answerable development questions. Adaptive selection recovered 17 additional required facts and increased average context by 29%. Rank fusion helped table queries but lost evidence for some factual and multi-hop questions. Geometry recovered explicit row and column associations on selected Safran passages with unchanged aggregate recall. Coverage is based on evidence pages and annotated values. Final answers and latency through the full RAG were outside the replay.

## Evaluation boundaries

The conversation control, retrieval development and independent RAG evaluation answer different questions. Their figures have different units, denominators and acceptance criteria. The independent judge-based scores remain indicative pending human validation.
