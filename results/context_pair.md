# Follow-up resolution on development conversations

**Decision.** Keep A as the quality benchmark. B is the default on this branch, but the measured regressions argue against promoting it to production. B handled the old reference and one corrupted history well. It missed both cases requiring clarification and cost about 3.7 times as many tokens on the main sample.

## Paired results

| Metric | A, conditional model | B, initial | B, revised |
|---|---:|---:|---:|
| Turns passing the annotation checks | 19/19 | 5/19 | 12/19 |
| Expected searches passing all checks | 17/17 | 4/17 | 12/17 |
| Exact company set on expected searches | 17/17 | 4/17 | 14/17 |
| Exact years on searches with year labels | 13/13 | 4/13 | 12/13 |
| Expected clarifications requested | 2/2 | 1/2 | 0/2 |
| Unjustified clarifications | 0/17 | 12/17 | 0/17 |
| Context latency P50 | 2.81 ms | 418.64 ms | 448.26 ms |
| Context latency P95 | 57.72 s | 58.79 s | 58.56 s |
| Groq attempts | 5 | 19 | 19 |
| Input tokens | 4,774 | 14,067 | 17,433 |
| Output tokens including reasoning | 510 | 1,308 | 1,947 |

The [first paired run](context_pair.json) used the same Groq model, temperature zero, low reasoning effort and 4,000-token history setting. The two arms alternated order by excerpt. The first B prompt repeatedly asked for a company already specified. A single [B-only recheck](context_pair_recheck.json) used the same sample after clarifying focus, message precedence and replies to pending questions. Summary validation also began restoring omitted company and year identifiers from the cited turns. This is a development iteration on observed cases. It is not independent confirmation. A was not rerun.

The nearest-rank P95 is the maximum of 19 measurements. Times include quota waits, simulation and scoring. One A turn and three turns in each B pass took over 57 seconds. Both arms shared the minute budget during the first pass, so a preceding B call can delay A. These tails cannot isolate provider inference speed. First turns, quota checks and separate diagnostic probes are excluded.

## What the scores miss

- **A can pass with a dangling reference.** In L4 starting at turn 5, the final fallback asks “Pourquoi a-t-il baissé pour LVMH en 2025 ?” without naming net income. The annotated keyword, company and period still match. The automatic score overstates standalone quality.
- **A clarification can target the wrong field.** The initial B clarification counted as correct asks for a year when the missing choice is a company. The metric checks the decision to clarify. Neither version of B resolved that ambiguity correctly in a qualitative review.
- **Revised B loses context.** It omitted 2025 from the Safran headcount question, TotalEnergies from the cash break-even question and Safran from both division questions. One follow-up still contains “cette division”. After an ambiguous comparison, the next company choice also lost the request to explain the decline. A schema-valid question can be semantically incomplete.
- **Propagation probe.** After a user explicitly switched to LVMH, we changed the previous rewrite to Safran and mirrored that change in A's active state. On the next year change, A repeated Safran, initial B asked for the company and revised B recovered LVMH. This single injected case does not estimate a general error rate.
- **Compression probe.** We copied the state before L1 turn 12 and reduced the budget to 90% of the measured history. Initial B rejected the summary at 507 tokens and made no search. Revised B reduced the 501-token history under a 450-token ceiling, folded eight turns and kept three recent turns intact. It recovered Schneider Electric's 2025 operating margin from the first topic, using two calls, 1,869 input tokens and 374 output tokens in 1.28 s. The summary still lacked the previously omitted headcount year. No main-sample turn needed compression at 4,000.

## Scope and accounting

The [runner](../eval/context_pair.py) replays four excerpts from the frozen construction-only long conversations, L1 turns 1 through 12 and 13 through 15, and L4 turns 5 through 8 and 24 through 27. Each excerpt starts a fresh session. The 19 subsequent messages include full topic changes. The test replays the annotated RAG status with fixed development answers where available and derives source companies from the generated question. It never feeds expected entities into a session. Each arm carries its own mistakes forward.

The automatic scorer checks action, exact company and annotated year sets, and required normalized terms. A was developed on construction data. The sample is small and correlated. The replay measures the context layer only. It cannot establish changes in retrieval recall, citation quality or final answer accuracy. Neither the independent questions nor the conversational control split were used.

Before each pass, the runner checked the local journal and made one metered quota probe. The organization reported 99 then 72 daily requests remaining and 7,894 minute tokens after each probe. Daily token availability was estimated locally. The HTTP ledger reserved every attempt before sending, including retries. The first pass used 27 attempts and the recheck used 23. Across **50 of 60 allowed attempts**, the provider reported 40,539 input and 4,545 output tokens. The totals include two quota probes, two model-based propagation checks and three calls for compression diagnostics. No retries were needed.

Run `python -m eval.context_pair` for a dry sample check. A new live campaign requires explicit `--live`, a configured Groq key and local development chunks for A's company cues. The runner writes its ledger and reports under `.cache/llm`. The optional `--live --recheck-b` shares that ledger. The checked-in JSON files are snapshots. The original prompts are included with the first snapshot. No classifier, grid or end-to-end generation was run.
