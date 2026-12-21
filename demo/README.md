# RAG CAC 40 demo

## Demo clip

![RAG CAC 40 session showing cited answers and follow-up questions](assets/rag-cac40-demo.gif)

## Record a 60–90 second walkthrough

Use the native v5 app with the context toggle enabled and a fresh conversation. Keep the **Sources** buttons visible. Open only the app window during capture and keep configuration files and terminals out of frame.

| Time | Action | Narration cue |
|---|---|---|
| 0–12 s | Open the home screen and click the LVMH balance sheet example. | “RAG CAC 40 answers questions across five French annual reports.” |
| 12–33 s | Show the cited answer, then click **p. 325**. Point to the equity row and the highlighted commentary. | “LVMH reports €68.9 billion of equity at year-end 2025. The citation opens the original page.” |
| 33–58 s | Close the PDF and enter `Et pour Safran ?`. Show the interpreted question and the group figure. | “The follow-up retains total equity and the reporting date, then switches to Safran.” |
| 58–85 s | Enter `Quel était le prix catalogue unitaire d’un moteur LEAP-1A de Safran en 2025 ?`. Hold on **Preuves insuffisantes**. | “The report discusses the engine program. The passages available to the system do not establish a unit price.” |

Exact first question: `Quel est le total des capitaux propres de LVMH fin 2025 ?`

### Source verification

- **LVMH.** Physical PDF page 325 gives €68,949 million of total equity for 2025 and reports it as €68.9 billion in the commentary. Page 327 also states €68.9 billion before profit appropriation. [LVMH report source](https://www.lvmh.com/fr/actionnaires)
- **Safran.** The consolidated balance sheet gives €15,461 million of total equity on physical PDF page 203. The company-only accounts give €14,235 million on page 277. Use the consolidated amount in the narration. [Safran report source](https://www.safran-group.com/fr/download/media/450818)
- **LEAP-1A.** Physical PDF pages 9, 33, 38, 72 and 217 mention LEAP-1A in the searchable PDF text. The references describe the program, operations or installation. A targeted price-term check on those pages and inspection of the relevant engine discussion found no list unit price to cite. The app returned an abstention during the recorded-path smoke test. [Safran report source](https://www.safran-group.com/fr/download/media/450818)

The three submissions and the LVMH PDF dialog were verified in Streamlit on macOS using the stable v5 profile. The screenshots are from that live smoke test. Provider latency varies. If an answer takes longer on recording day, trim the spinner in the edit or prewarm the three questions in one disposable conversation and reset the session before recording. Warmed answers may carry the cache indicator.

[Screenshots](assets/home.png) · [Cited answer](assets/answer.png) · [PDF](assets/citation.png) · [Follow-up](assets/follow-up.png) · [Abstention](assets/abstention.png)
