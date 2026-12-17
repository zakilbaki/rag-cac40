# RAG CAC 40

A French-language question-answering app for the FY2025 annual reports of BNP Paribas, LVMH, Safran, Schneider Electric and TotalEnergies. Ask a financial question, inspect the cited excerpts, and open the original PDF page directly in Streamlit. The app can ask for clarification, provide a partial answer or abstain when the available evidence is insufficient.

![A cited LVMH equity answer in Streamlit](docs/images/answer.png)

[Run the app](#quick-start-on-macos) · [Evaluation](#evaluation) · [90-second demo](docs/demo.md) · [Docker setup](docs/docker.md)

## Architecture

```mermaid
flowchart LR
    PDF["Five FY2025 PDFs"] --> Extract["PyMuPDF extraction and chunking"]
    Extract --> Index["Elasticsearch<br/>General and table indexes"]
    Chat["Streamlit"] --> API["FastAPI"]
    API --> Context["Session context<br/>Resolve follow-ups"]
    Context -->|Clarification needed| Output
    Context --> Cache["Exact answer cache"]
    Cache -->|Miss| Search["Company-aware BM25 + BGE-M3<br/>RRF and cross-encoder reranking"]
    Index --> Search
    Search --> Graph["LangGraph v5<br/>Gemini answer and evidence checks"]
    Graph -->|Weak first pass| Search
    Graph --> Output["Answer, partial, clarify or abstain"]
    Cache -->|Hit| Output
    Output --> Chat
    Chat -->|Open citation| Page["FastAPI PDF page rendering"]
    PDF --> Page
```

- **Retrieval** combines lexical and dense search, then reranks up to 20 candidates per company. The stable profile can reserve up to two candidate slots for table hits and passes up to ten excerpts per pass.
- **Generation** checks structured claims, references and numeric support against retrieved evidence. The adaptive graph can make a second search pass.
- **Conversation** resolves follow-ups such as `Et pour Safran ?` in an in-memory session. The stable contextualizer uses deterministic rules with an optional secondary model for unresolved references and rolling summaries. Each answer uses document evidence.
- **Stack** uses Python 3.12, PyMuPDF, Elasticsearch 8.19.6, BGE-M3, BGE reranker v2-m3, Gemini, LangGraph, FastAPI and Streamlit. Docker runs the local stack on CPU. Apple Silicon can use MPS in native mode.

## Quick start on macOS

Clone the repository and prepare Python. The dependency constraints record the package versions used for the release checks.

```bash
git clone https://github.com/zakilbaki/rag-cac40.git
cd rag-cac40
git checkout v1.0.0
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -c docker/constraints.txt
cp -n .env.example .env
```

Set `GEMINI_API_KEY` in `.env`. Basic conversational follow-ups work with the built-in rules. Set `GROQ_API_KEY` to enable the optional secondary client in the default context configuration. Download the five official PDFs with the expected filenames under `data/pdfs/`. [Corpus manifest and publisher links](data/sources.md)

On an empty Elasticsearch instance, prepare the corpus and build the two indexes used by v5. The first run downloads the embedding weights and builds vectors locally. It can take substantial time and memory.

```bash
make native-es
python -m src.extract
python -m src.chunk
python -m src.build_indexes
```

If you already have both v5 indexes from the matching corpus, reuse them. The original PDFs and prebuilt snapshots are supplied separately from the Git checkout. See the [Docker and snapshot guide](docs/docker.md) for a clean Docker build or restoration from an existing snapshot.

Start the API and UI in separate terminals from the repository root.

```bash
make native-api
make native-ui
```

Open [Streamlit](http://127.0.0.1:8501) or [FastAPI OpenAPI](http://127.0.0.1:8000/docs). Ask in French. Select a page button in the **Sources** section to open the corresponding PDF. Leave **v5 · adaptatif** and conversation mode enabled for the demo.

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/ask \
  -H 'Content-Type: application/json' \
  -d '{"mode":"v5","question":"Quel est le total des capitaux propres de LVMH fin 2025 ?"}'
python -m pytest -q tests
```

## Stable v5 profile

The checked-in [environment template](.env.example) matches the evaluated first-pass configuration. Existing environment variables override the template. The [release profile](docs/release-profile.md) lists the model identifiers, retrieval settings and evaluation scope. v4 remains available for single-pass comparison. The experimental branch changes are referenced below.

## Evaluation

### Independent RAG evaluation

The original v4/v5 comparison used **100 held-out questions and 243 annotated facts**, with 70 answerable, 10 ambiguous and 20 unanswerable questions. The following figures are historical measurements from the frozen baseline. The LLM judge **has not been validated by human review**, so judge-derived figures are indicative. Fact correctness is conditional on answered facts, with different denominators. [Full evaluation report and protocol](results/rapport_test_final.md) · [v4 metric counts](results/rag_eval/test_v4/metrics.json) · [v5 metric counts](results/rag_eval/test_v5/metrics.json)

| Layer | Metric | v4 | v5 |
|---|---|---:|---:|
| Retrieval | Page hit@10 | 91% | 91% |
| Retrieval | Evidence-page recall per fact | 88% | 88% |
| Generation | Fact correctness on answered facts | 94% (134/142) | 92% (146/158) |
| Generation | Question correctness on answered questions | 90% (53/59) | 85% (56/66) |
| Generation | Completeness on answerable questions | 65% | 70% |
| Generation | Faithfulness | 100% (61) | 98% (68) |
| Generation | Correct abstentions on unanswerable questions | 18/20 | 18/20 |
| Runtime | Median retrieval + generation | 4.4 s | 7.5 s |

The paired completeness difference was +5 percentage points, with a reported 95% interval of +0 to +10 points. The report also records lower conditional question correctness for v5 and more generator calls. These scores assess standalone RAG questions. Conversational resolution has a separate evaluation.

### Separate experiments

| Study | Finding | Scope |
|---|---|---|
| Tabular retrieval | Adaptive selection increased complete evidence coverage from 67.6% to 72.2%. Mean context rose from 13,873 to 17,903 characters. | Cached first-pass replay on 178 development questions. Evidence coverage is a proxy for what the model can answer. |
| Contextualization | Frozen systematic Gemini achieved 40/46 automatic passes and 37/46 semantic passes. Two clarifications were justified, two were unnecessary and one was missed. | 15 control conversations with simulated RAG outputs. The experiment tracked error propagation, including errors in previous resolutions. |

The tabular alternatives and systematic contextualizer are preserved on their experimental branches. See the [experiment archive](docs/experiments.md) for immutable links, comparisons and observed limitations.

## Limitations

- Coverage is limited to five French FY2025 reports. Some table headers, merged cells and charts are difficult to extract reliably.
- A citation gives a reader an evidence trail. Automated checks can still accept a value from the wrong row or miss a semantic error.
- An abstention describes the evidence available to the system. It cannot establish the absence of a fact everywhere.
- Sessions are local to the API process. Model service behavior, quotas, hardware and index reconstruction can affect outputs and latency.
- The API and Elasticsearch settings are intended for a local demonstration.

## Demo and license

[Recording script and verified source pages](docs/demo.md) · [Home screen](docs/images/home.png) · [PDF citation](docs/images/citation.png) · [Follow-up](docs/images/follow-up.png) · [Abstention](docs/images/abstention.png)

The code is available under the [MIT License](LICENSE). The original reports belong to their publishers.
