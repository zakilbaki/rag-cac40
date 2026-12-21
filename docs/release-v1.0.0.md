# RAG CAC 40 v1.0.0

This release packages the evaluated v5 RAG workflow for reproducible local use. It combines lexical and dense retrieval with table-aware reranking, cited answers, PDF page inspection and conversational follow-ups.

- The main README documents the stable v5 profile, native macOS setup and Docker operation.
- The new index build command prepares both indexes from the official FY2025 reports and generated chunks.
- Streamlit keeps advanced controls together and distinguishes cited answers from insufficient evidence.
- The repository includes a live-demo script, five screenshots and source verification notes.

The independent evaluation covered 100 questions. Answer-quality metrics are indicative because the LLM judge has not been validated by human review. Research on systematic contextualization and adaptive table retrieval remains available on the experimental branches. [Evaluation and installation](https://github.com/zakilbaki/rag-cac40/blob/v1.0.0/README.md)
