# Run RAG CAC 40 locally

Both runtime modes use the same RAG settings and the same two Elasticsearch indexes. Native macOS can use Apple's MPS acceleration. The Docker image runs the embedding and reranking models on CPU.

## Docker with an existing snapshot

Install Docker Desktop with Compose v2 and allocate about 8 GB of memory. Copy [the environment template](../.env.example) to `.env` and set `GEMINI_API_KEY`. Place the PDFs under `data/pdfs/` and include `data/chunks.jsonl` and `data/extracted/` from the matching extraction. Use real paths within the mounted directory or bind the corpus directory explicitly when the host uses absolute symlinks.

Copy your existing Elasticsearch 8.19.6 snapshot repository into `.es/snapshots/`. Then run:

```bash
docker compose config --quiet
make restore
make up
make ps
```

`make restore` can replace existing indexes with those in the snapshot. Use it when initializing or deliberately restoring a local instance. A regular startup only requires `make up`.

## Docker without a snapshot

Use the release Python environment described in the [README](../README.md) to create the indexes in the Docker Elasticsearch volume. The first run downloads the pinned model weights. All other setup uses the same standard Compose file.

```bash
docker compose up -d --wait elasticsearch
python -m src.extract
python -m src.chunk
python -m src.build_indexes
HF_HUB_OFFLINE=0 make up
```

Once both runtime models are cached, `make up` can use the offline cache. Set `HF_CACHE` if your Hugging Face cache is somewhere other than `~/.cache/huggingface`; use a directory writable by the Docker service if it needs to download models. Use `make down` when you finish. The Elasticsearch volume and model cache persist.

The API reads the private `.env` through Compose. Docker excludes the file and local documents from its build context. Streamlit receives the internal API URL. All published ports bind to loopback. Change the host ports if running alongside a native instance.

```bash
ES_PORT=19200 API_PORT=18000 UI_PORT=18501 make up
curl -fsS http://127.0.0.1:18000/health
curl -fsS http://127.0.0.1:18501/_stcore/health
```

## Native macOS

Use Python 3.12 and the matching corpus and indexes. The first command starts the local Elasticsearch distribution. The next two run in separate terminals from the checkout.

```bash
make native-es
make native-api
make native-ui
```

Use [Streamlit on port 8501](http://127.0.0.1:8501) and [the OpenAPI page on port 8000](http://127.0.0.1:8000/docs). The API health endpoint reports the model device. The native Elasticsearch script accepts `ES_HOME` if an existing installation is outside the checkout.

## Release smoke checks

The release images built successfully on Docker Desktop 28.5.1 with Compose 2.40.2. Elasticsearch, API and Streamlit reached healthy status. The Docker instance reused the matching existing index volume with 14,036 general chunks and 6,313 table chunks. The API rendered LVMH PDF page 325 from the mounted source corpus. The separate native Apple Silicon run loaded the models on MPS and exercised the live walkthrough. A full rebuild of the corpus vectors was outside the release smoke test. [Verified walkthrough](../demo/README.md)
