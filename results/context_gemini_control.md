# Frozen Gemini context evaluation

Gemini 3.5 Flash-Lite is the provisional default on the experimental branch. The results support keeping it experimental until clarification and reference handling are more reliable.

| Measure | Frozen control replay |
|---|---:|
| Conversations and follow-ups | 15 / 46 |
| Automatic checks passed | 40 / 46 |
| Semantic review passed | 37 / 46 |
| Clarifications justified, unjustified, missed | 2 / 2 / 1 |
| Output or validation errors | 2 |
| Context latency P50 / P95 | 662 ms / 42.86 s |
| Input / output tokens for follow-ups | 40,109 / 2,407 |
| Attempts including probe and retries | 48 / 60 |
| Compression calls | 0 |

## Development and freeze

Seven targeted checks took the original campaign to 28 attempts. Two checks of the final wording took it to 30. The revised prompt recovered both sides of the comparison and eventually asked the correct company clarification for one ambiguous follow-up. The other ambiguity produced an invalid structured result in the final check. The initial comparison rewrite included both companies but reversed the subject and reference company. The frozen wording makes the direction explicit. The four regression cases in the first targeted check preserved sector, metric, company switches and period changes sufficiently for the automatic checks. The division reference was expanded using the preceding selection criterion.

The control run used fingerprint `bb1d9ee0e7276e193f75531ec1536a4b63a5ee1261ede108b7354109e04c85be`. The control responses were reviewed after the run. The state advanced through the model's actual decisions and the simulated RAG status. The attempt count includes the availability probe and one retry. The local allowance before the probe was 471 requests. Gemini returned one 429 later in the run. End-to-end latency includes quota waits. The provider reported 40,863 input and 2,453 output tokens including the probe.

## Semantic findings

The review accepted one automatic failure where the rewrite preserved the executive, employer and compensation question. It rejected four automatic passes. One generalized the insurer's investment target to the entire banking group. Three kept positional references to divisions from a previous answer. This wording is grammatical but lacks a defined ordering for independent retrieval. The simulation provided no previous answer with the ordered list, and the production context deliberately excludes answer prose.

Two cascades followed a rejected rewrite. A rejected relative-year request left the older period active, which caused a wrong period on the next company switch and then an unnecessary clarification. A rejected ambiguity response left no clarification to answer, so the subsequent company choice was interpreted against the previous comparison. Two other ambiguous turns asked which company the user meant and carried the selected company into the next question. The control sample contains no observed compression. The raw control output remains local.
