# Evaluation and reproducibility

## Read the archived runs

| Study | Inputs | Original artifacts |
|---|---|---|
| Retrieval | 178 answerable development questions and 534 reformulations of those questions | [Retrieval pipeline study](../results/pipeline_step3.md), [reranker ablation](../results/rerank_rrf.md) |
| Independent v4 and v5 | 100 standalone questions and 243 annotated facts | [Protocol](protocole_eval_finale.md), [v4 metrics](../results/rag_eval/test_v4/metrics.json), [v5 metrics](../results/rag_eval/test_v5/metrics.json), [paired report](../results/rag_eval/test_v5/paired_test_v4_test_v5.md) |
| Oracle diagnostic | 20 selected v5 development failures and five successful controls | [Case analysis](../results/analyse_causale_oracle.md), [fact attributions](../results/oracle_causes/summary.json) |
| Conversation | Separate control conversations with simulated downstream RAG outputs | [Experiment index](experiments.md) |

The independent set is preserved at `test-set-v1`. Its version-controlled hashes cover the original French input files. Questions and annotations were generated under a separate protocol, with the original annotation-validation procedure recorded in the archive. The LLM-as-a-judge review remains incomplete. The stored development reformulations also lack human validation. Treat the independent comparison as a held-out evaluation of this corpus with those limitations.

The independent Hit@10 denominator includes all 80 annotated answer or clarification cases. Fact correctness counts correctly judged facts over correct, incorrect and additional wrong facts on answered cases. Completeness divides correctly covered required facts by required facts on eligible questions, with justified clarifications excluded. Faithfulness averages the supported-statement fraction per answered case that has statements. Abstention recall uses all 20 unanswerable cases. The paired latency row in the README uses the paired report's retrieval-plus-generation timer. The per-run report uses a different total timer and excludes its first query.

## Inspect without API calls

From the repository root:

```bash
shasum -a 256 -c question/SHA256SUMS
python -m pytest -q tests
```

The test files, archived generations, judge outputs and metric JSON are included. For research reproduction, use a separate checkout of the baseline and the matching corpus and indexes. Read the protocol first and use a new run name since the evaluation CLI writes results. Historical assets retain their original wording and file paths.

```bash
git fetch origin --tags
git checkout baseline-dev-v5
RAG_ADAPTIVE=true python -m eval.rag_eval --run rerun_test_v5 --all \
  --annotations question/test_annotations.jsonl --phases generate judge metrics
RAG_ADAPTIVE=false python -m eval.rag_eval --run rerun_test_v4 --all \
  --annotations question/test_annotations.jsonl --phases generate judge metrics
python -m eval.compare_paired rerun_test_v4 rerun_test_v5 \
  --annotations question/test_annotations.jsonl --complete
```

The live reproduction commands use hosted Gemini generation and judging, incur quota usage, and may give different answers. The archived results remain the references for this release. The conversation and table experiments use their own branches and scopes. They do not form part of the frozen RAG evaluation.
