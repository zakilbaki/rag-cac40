# RAG CAC 40

[![Tests](https://github.com/zakilbaki/rag-cac40/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/zakilbaki/rag-cac40/actions/workflows/tests.yml)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](docs/docker.md)
[![MIT license](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE)

Ask financial questions in French across five FY2025 annual reports and verify answers against the original PDF pages. The project investigates where document-grounded QA breaks down on financial tables, ambiguous questions, and facts the corpus does not support.

![Animated RAG CAC 40 walkthrough showing cited answers and follow-up questions](demo/assets/rag-cac40-demo.gif)

[Open the GIF directly](https://raw.githubusercontent.com/zakilbaki/rag-cac40/main/demo/assets/rag-cac40-demo.gif) · [Recording walkthrough](demo/README.md#record-a-6090-second-walkthrough) · [Run locally](#quickstart) · [Evaluation protocol](docs/evaluation.md) · [Engineering guide](docs/engineering.md)

**Corpus** · 5 issuers · 3,274 PDF pages · 2,420 extracted tables · 14,036 chunks. [Corpus inventory](docs/synthese_projet.md#2-corpus) · [Official sources](data/sources.md)

## Architecture

```mermaid
flowchart LR
    PDF["FY2025 PDFs"] --> Ingest["PyMuPDF<br/>Extraction and chunking"]
    Ingest --> ES["Elasticsearch<br/>General and table indexes"]
    UI["Streamlit"] --> API["FastAPI"]
    API --> Context["Session resolver"]
    Context -->|Standalone question| Cache["Exact cache"]
    Context -->|Clarification| Response
    Cache -->|Miss| Search["BM25 + BGE-M3<br/>RRF and cross-encoder"]
    ES --> Search
    Search --> Graph["LangGraph v5<br/>Gemini and evidence checks"]
    Graph -->|Conditional second pass| Search
    Graph --> Response["Cited answer, partial answer,<br/>clarification, or abstention"]
    Cache -->|Hit| Response
    Response --> UI
    API -->|Page request| PDF
```

- **Traceable answers.** The API checks citation references and numeric support. The UI opens the original physical PDF page and highlights the cited excerpt when it can locate it.
- **Hybrid, table-aware retrieval.** Lexical and dense rankings are combined with reciprocal rank fusion. A cross-encoder reranks up to 20 candidates per company, with up to two table candidates admitted from the specialized index. The stable profile passes up to ten excerpts per pass.
- **Adaptive generation and follow-ups.** v5 can run a second pass after a weak first result. The separate session resolver handles common follow-ups with rules and uses a secondary model when configured. Previous answers provide conversation context. Evidence comes from the reports.
- **Stack.** Python 3.12, PyMuPDF, Elasticsearch 8.19.6, BGE-M3, BGE reranker v2-m3, Gemini, LangGraph, FastAPI, Streamlit and Docker. [Frozen v5 configuration](docs/release-profile.md)

## Evaluation

### Independent RAG evaluation · 100 questions

The held-out set contained 70 answerable, 10 ambiguous and 20 unanswerable questions. Both runs used the frozen baseline. v4 uses one pass and v5 enables adaptive retrieval and generation.

| Layer | Metric | v4 | v5 |
|---|---|---:|---:|
| Retrieval | Page Hit@10 on annotated answer or clarification cases | 91% (73/80) | 91% (73/80) |
| Generation | Fact correctness on answered cases | 94% (134/142) | 92% (146/158) |
| Generation | Mean faithfulness on answers with claims | 100% | 98% |
| Generation | Required-fact completeness | 65% | 70% |
| Abstention | Recall on unanswerable questions | 90% (18/20) | 90% (18/20) |
| Runtime | Median retrieval + LLM latency, paired report | 4.4 s | 7.5 s |

The paired completeness gain was **+5 percentage points** (reported 95% interval +0 to +10). v5 made 172 generation calls versus 100 for v4. The conditional correctness denominators differ because v5 answered more questions. Page Hit@10 checks whether at least one annotated company-page pair was retrieved. Faithfulness is averaged per answer over claims judged supported. It measures support in the retrieved context. **The LLM judge has not been validated by human review**, so the judge-derived scores are indicative. [Independent report](results/rapport_test_final.md) · [Paired comparison](results/rag_eval/test_v5/paired_test_v4_test_v5.md)

### Development studies and error analysis

- **Retrieval and reranking.** On 178 originals and 534 reformulations, raw RRF with depth-20 reranking raised reformulation Hit@10 from 73.6% to 77.9%. Depth 50 reached 79.4% at a higher median latency in that study, 7.7 s versus 3.0 s. These are development results. [Reranking ablation](results/rerank_rrf.md)
- **Oracle RAG.** Tracing 53 missed required facts across 20 selected v5 development failures attributed **39/53 (74%)** to extraction, retrieval or reranking. The verified-evidence Oracle recovered 37 facts with the same generator. The failure-selected sample supports diagnosis of these cases. [Oracle analysis](results/analyse_causale_oracle.md)
- **Separate experiments.** Adaptive table selection improved evidence coverage from 67.6% to 72.2% on a development replay. Systematic Gemini follow-up resolution passed 37/46 by semantic review in 15 control conversations with simulated RAG outputs. Both experiments remain on their own branches. [Experiments and limitations](docs/experiments.md)

## Quickstart

From a fresh checkout, use Python 3.12 and the checked-in dependency constraints.

```bash
git clone https://github.com/zakilbaki/rag-cac40.git
cd rag-cac40
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -c docker/constraints.txt
cp -n .env.example .env
```

Set `GEMINI_API_KEY` in the local `.env`. Basic follow-ups work with the built-in rules. Set `GROQ_API_KEY` to enable the default optional context provider. Download the five original French reports under `data/pdfs/` using the filenames in the [source manifest](data/sources.md).

On an empty Elasticsearch instance, start the service and build the corpus. On macOS use `make native-es`, or use `docker compose up -d --wait elasticsearch` for Docker.

```bash
python -m src.extract
python -m src.chunk
python -m src.build_indexes
```

For native execution, run `make native-api` and `make native-ui` in separate terminals. For Docker, use `HF_HUB_OFFLINE=0 make up` on first boot and `make up` once the models are cached. Existing installations with both matching indexes can reuse them. [Docker, snapshots and native setup](docs/docker.md)

Open [Streamlit](http://127.0.0.1:8501) or the [API console](http://127.0.0.1:8000/docs). The [reproduction guide](docs/evaluation.md) explains how to inspect archived results offline and reproduce runs from the original tags.

## Repository map

| Path | Contents |
|---|---|
| `src/`, `ui/` | Application, retrieval, generation, ingestion and Streamlit |
| `eval/`, `question/` | Evaluation code, development fixtures and frozen independent dataset |
| `results/` | Archived metrics, run outputs and original experimental reports |
| `docker/`, `docker-compose.yml`, `scripts/` | Local deployment, index snapshots and maintenance |
| `tests/`, `.github/` | Unit tests and CI |
| `docs/`, `demo/` | Engineering documentation, walkthrough and real screenshots |

## Limits and license

The corpus covers five annual reports in French. Complex table structure, exact numeric associations and ambiguous follow-ups remain failure modes. Citations help readers audit a response, and an abstention describes the evidence available to the system. The service configuration is intended for local use. Model latency and output can vary with hardware, indexes, quotas and provider updates.

The software is [MIT-licensed](LICENSE). The source reports belong to their publishers and are downloaded separately.
