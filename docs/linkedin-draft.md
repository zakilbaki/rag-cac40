# LinkedIn draft

I’m releasing RAG CAC 40, a French-language question-answering app for five FY2025 annual reports.

The demo starts with a balance-sheet question. You can open the report at the cited page, ask “Et pour Safran ?” to switch companies, and see an abstention when the retrieved passages cannot support a LEAP-1A unit price.

Under the hood, the project combines BM25 and BGE-M3 retrieval, cross-encoder reranking, a LangGraph workflow, Gemini generation and a Streamlit interface. The repository includes native Mac and Docker setup instructions, a reproducible way to build the two index families, and the evaluation reports.

I evaluated v4 and v5 on 100 held-out questions. measured completeness rose from 65% with v4 to 70% with v5, with median retrieval and generation latency rising from 4.4 to 7.5 seconds. The LLM judge has yet to be validated through human review, so those answer-quality figures are indicative.

The most useful debugging step was opening the page behind a failed answer. It helped identify whether evidence was missing from retrieval, where a table lost its structure, or where the generated answer omitted a fact.

The README includes the demo and verified PDF references. [RAG CAC 40 v1.0.0](https://github.com/zakilbaki/rag-cac40/tree/v1.0.0)
