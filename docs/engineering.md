# Engineering guide

## Runtime boundaries

The web application in `ui/app.py` exchanges JSON with `src/api.py`. The API owns in-memory conversation sessions, exact caching and a bounded request queue. `src/conversation.py` turns follow-ups into standalone questions or requests clarification. `src/graph.py` implements v5's adaptive workflow and `src/rag.py` implements the single-pass path and evidence checks. Both use `src/search.py`. PDF page rendering reads the original file under the corpus directory.

`src/extract.py`, `src/chunk.py` and `src/build_indexes.py` are the fresh-checkout ingestion commands. v5 uses two Elasticsearch indexes. The historical e5, contextual retrieval and experimental table utilities stay in place to preserve their evaluation entry points.

## Configuration and security

`src/config.py` provides runtime defaults and loads the repository's private `.env`. Existing environment variables take precedence. Start from `.env.example` and keep the settings in the [release profile](release-profile.md) for reproduction. Docker mounts the corpus and caches while building from an allowlist that excludes credentials and raw reports. The native UI and API should bind to loopback for local demos. Elasticsearch's local single-node setup disables authentication.

The exact answer cache depends on the pipeline fingerprint, which includes relevant source files. A source change can invalidate local cached answers even when prompts and runtime behavior are equivalent. Conversation state is held in the API process. The optional context provider has its own local quota counter.

## Project records

The original technical notes and result reports preserve their historical French wording. For current operation, start with the [local setup](docker.md), [release profile](release-profile.md), [evaluation guide](evaluation.md) and [demo](../demo/README.md). Historical detail is available in the [API design](api_architecture.md), [adaptive RAG design](rag_adaptatif.md), [conversation record](context_engineering.md), and [cache design](caching.md).
