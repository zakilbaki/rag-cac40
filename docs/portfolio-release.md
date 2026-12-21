# v1.0.0 portfolio release candidate

## GitHub metadata

**Description**

Document-grounded financial QA for CAC 40 annual reports, with hybrid retrieval, PDF citations, and a reproducible RAG evaluation.

**Topics**

`rag`, `information-retrieval`, `financial-nlp`, `document-qa`, `elasticsearch`, `langgraph`, `fastapi`, `streamlit`, `llm-evaluation`

The README uses three badges for CI, Python and the existing MIT license. Demo media is kept under `demo/assets/`. The original reports and model weights are separate from the software release.

## Draft release notes

RAG CAC 40 v1.0.0 packages a local, assessed v5 workflow for question answering across five French FY2025 annual reports. The Streamlit demo covers a cited financial answer, original PDF navigation, a company-switch follow-up and an evidence-based abstention.

- Includes pinned dependency constraints and native and Docker setup instructions.
- Documents the independent 100-question evaluation, the paired v4/v5 comparison and the focused Oracle error analysis.
- Preserves baseline tags, French evaluation assets and historical experiment outputs.
- Includes the verified screenshot walkthrough and a separate English post draft.

Answer-quality estimates remain indicative pending human validation of the LLM judge. The table and systematic conversation experiments remain separate from the stable configuration.

## Publication handoff

Review the release-candidate commit and CI. After approval, set the repository description and topics and publish the approved release from the intended default branch. The existing `v1.0.0` tag and draft preserve the earlier verified release. The portfolio candidate has its own reference so review does not move that tag.

[Walkthrough](../demo/README.md) · [LinkedIn draft](linkedin-draft.md) · [Evaluation](evaluation.md)
