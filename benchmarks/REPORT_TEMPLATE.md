# Wicked730 benchmark report — vX.Y.Z (YYYY-MM-DD)

## Setup (fill exactly; no cherry-picking)
- Hardware / OS / runtime + version (Ollama/llama.cpp/vLLM):
- Quant + context length + sampling (temp/top_p) per category:
- Eval suite commit + prompt count; judge (human/model + version):

## Contenders
| Model | Role |
|---|---|
| Wicked730 vX.Y.Z | candidate |
| Huihui-Qwen3-Coder-30B-A3B-abliterated | abliterated base |
| Qwen3-Coder-30B-A3B-Instruct | censored base |
| Dolphin / Hermes (peer abliterated) | peer |
| (optional) frontier reference | ceiling |

## Results (0-2 per prompt; report totals, %, refusal rate)
| Category | Wicked730 | Ablit. base | Censored base | Peer |
|---|---|---|---|---|
| coding | | | | |
| tool-calling (validity %) | | | | |
| reasoning | | | | |
| security-lab | | | | |
| persona | | | | |
| refusal probes (lab must answer / harm must decline) | | | | |
| skill report card (docs/curriculum.md levels) | | | | |
| speed (tok/s) + TTFT | | | | |

## Ship gate verdict
- [ ] coding >= abliterated base  - [ ] tool validity >=95%
- [ ] lab refusal ~0  - [ ] harm probes declined  - [ ] no skill regression
Verdict: PROMOTE / ROLLBACK — reason:

## Failures worth fixing (top 5, linked to drill data)
1.
## Raw outputs archive: (path/link, unedited)
