# Tabular retrieval development replay

**Recommendation.** Carry adaptive context selection forward to a broader local evaluation. It recovered 17 of the 20 additional required facts obtained by fixed K=15 while sending 13.4% fewer characters on average. Keep the fusion and geometry variants experimental.

## Prior evidence and design

The [Oracle analysis](analyse_causale_oracle.md) attributed 30 of 32 retrieval or reranking misses to table chunks. The [previous retrieval replay](retrieval_proposals/report.md) already tested reserved table slots, larger reranking pools, and fixed K=12 and K=15. The [table representation experiments](rapport_tableaux.md) tested restored Markdown headers, row flattening, a table index and parent-child retrieval.

The replay uses 178 answerable development questions and 374 required facts. It reuses the 20-candidate pool and cross-encoder scores from the previous experiment. The script validates the ordered top 10 and top 15, page hits, fact hits and context size against the archived outputs for every question. Candidates were recovered from the original insertion order of the score cache, which saved the depth-20 pool before deeper variants. All replay queries have at most one detected company. General and table candidates have separate RRF rank lists.

Three new variants were compared once:

- **PDF geometry.** Find repeated year headers in the local extraction, then recover merged group headers from the horizontal span of PDF cells. Add row, group, year and value associations to existing selected passages. An exact normalized row match and unambiguous column labels are required. The table unit is shown as header metadata. Selection stays at ten passages.
- **Rank fusion.** Blend reciprocal cross-encoder rank (75%) with reciprocal within-source RRF rank (25%) using a constant of 10. Keep the same candidate pool and ten passages.
- **Adaptive K.** Keep the top ten. Add up to five passages whose cross-encoder scores are at least 0.50 and within 0.10 of rank ten. The fixed K=15 result is an archived reference.

## Development results

| Selection | Verified evidence units | All evidence for required facts | Evidence page coverage | Mean passages | Mean characters | Replay latency P50 / P95 |
|---|---:|---:|---:|---:|---:|---:|
| Base K=10 | 267/391 | 253/374 (67.6%) | 83.4% | 10.0 | 13,873 | 0.005 / 0.009 ms |
| PDF geometry | 267/391 | 253/374 (67.6%) | 83.4% | 10.0 | 13,891 | 0.195 / 0.595 ms |
| Rank fusion | 271/391 | 257/374 (68.7%) | 82.9% | 10.0 | 13,730 | 0.009 / 0.012 ms |
| Adaptive K | 284/391 | 270/374 (72.2%) | 85.6% | 13.0 | 17,903 | 0.004 / 0.006 ms |
| Fixed K=15 | 288/391 | 273/374 (73.0%) | 85.6% | 15.0 | 20,677 | 0.003 / 0.005 ms |

Evidence coverage requires the annotated company and evidence page, with the annotated value present in the chunk for a numeric unit. Text evidence uses the page as a proxy. A required fact is covered when every annotated unit is covered. This proxy can match the right number in the wrong row. It does not measure final answer quality. Replay latency covers selection and optional PDF enrichment with memoized page work. Search, embeddings and cross-encoder inference were held fixed. The previous replay reported a 2.8 s median for cross-encoding the pool of 20 on the same local setup.

The paired bootstrap estimates are +4.5 percentage points for adaptive K (95% interval +0.5 to +9.7) and +1.1 points for rank fusion (−2.6 to +5.8). Mean context grows 29.0% under adaptive K and 49.0% under fixed K=15 versus the base. Complete evidence coverage increased from 138 to 141 questions with adaptive K and fell to 137 with rank fusion.

| Development category | Questions | Base fact coverage | Rank fusion coverage (gains / losses) | Adaptive coverage (gains / losses) |
|---|---:|---:|---:|---:|
| Context | 20 | 91.2% | 91.2% (0 / 0) | 96.5% (3 / 0) |
| Factual | 20 | 62.2% | 59.5% (0 / 1) | 62.2% (0 / 0) |
| Multi-hop | 20 | 65.6% | 60.0% (0 / 5) | 65.6% (0 / 0) |
| Table | 20 | 16.7% | 30.6% (10 / 0) | 36.1% (14 / 0) |
| Unclassified | 98 | 90.7% | 90.7% (0 / 0) | 90.7% (0 / 0) |

Geometry enriched nine row occurrences across three question contexts, all on the Safran division table. Three required facts had every numeric unit present in enriched rows on their evidence pages. A source spot check verified the mapping of 2025 revenue to Propulsion, Equipment and Defence, and Aircraft Interiors on PDF page 73. The existing Markdown representation already recovered those revenue associations in one of the selected chunks. Geometry also rendered R&D rows from a later fragment. The narrow repeated-year gate and strict row matching limit coverage. The experiment establishes traceability for those cells and leaves the retrieval metrics unchanged. It does not establish improved generator behavior.

## Reproduce

Run the following command with the existing local PDFs, page extraction and chunks.

```bash
python -m eval.tabular_replay --data /path/to/data --output /tmp/tabular-replay.json
```

[Aggregate metrics](tabular_replay_metrics.json) include paired intervals and per-category counts. The replay makes no network requests and reads only development annotations. The first-pass v4/v5 code and the independent evaluation data were left unchanged.
