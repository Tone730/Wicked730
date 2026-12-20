# DeepSeek catalog expansion (verified 2026-12-20)

Rafael direction 2026-12-20: "add a lot more deepseek models and try to
re create a deepseek model aswell". Honest framing: **recreate = our own
derivative built from DeepSeek's open weights** (persona + adapters +
distillation + abliteration on top), not DeepSeek's private training
data/pipeline, which is not public. Licenses matter and differ by era:
R1 onward (R1, R1-0528, V3.1, V3.2, V4/V4.1) weights are **MIT**;
earlier lines (V3, Coder/Coder-V2, VL2, Janus) ship code MIT + weights
under the **DeepSeek Model License** (commercial use allowed, use-based
restrictions travel with the model — read LICENSE-MODEL in the exact
repo). Distills keep base licenses (Qwen Apache-2.0, Llama community).

## Flagship general (MIT, server-class unless hosted)
| Model | Params | Context | Ollama | Notes |
|---|---|---|---|---|
| DeepSeek-V4-Pro | 1.6T / 49B active | 1M | cloud/hosted | GA Aug 2026, MIT weights (preview line); thinking-effort levels |
| DeepSeek-V4.1-Flash (+1017, +1214) | ~552-763B MoE, multimodal | 1M | `deepseek-v4.1-flash:cloud` | smallest V4, native image understanding, MIT |
| DeepSeek-V4-Flash | 284B / 13B active | 1M | hosted | Apr 2026 preview, MIT |
| DeepSeek-V3.2 (+Speciale) | 671B / 37B | 128K | hosted/GGUF | Dec 2025, MIT, sparse attention (DSA) |
| DeepSeek-V3.1 / Terminus | 671B / 37B | 128K | `deepseek-v3.1:671b` ~404GB Q4 | hybrid thinking, MIT |
| DeepSeek-V3 | 671B / 37B | 128K | `deepseek-v3:671b` ~404GB | weights under DeepSeek Model License |
| DeepSeek-V2.5 / V2 | 236B MoE | 128K | GGUF | merged chat+coder era, Model License |

Use via secured providers today (Baseten DeepSeek V4.1 Flash/Pro,
Cloudflare `@cf/deepseek-ai/deepseek-v4.1-flash-1214`, OVHcloud
DeepSeek-V4.1-Flash 1M keyless) — no local GPU needed.

## Reasoning: R1 + distills (MIT weights; distill base licenses apply)
| Ollama tag | Model | Size | Context |
|---|---|---|---|
| `deepseek-r1:1.5b` | R1-Distill-Qwen-1.5B | 1.1GB | 128K |
| `deepseek-r1:7b` | R1-Distill-Qwen-7B | 4.7GB | 128K |
| `deepseek-r1:8b` (latest) | R1-0528-Qwen3-8B | 5.2GB | 128K |
| `deepseek-r1:14b` | R1-Distill-Qwen-14B | 9.0GB | 128K |
| `deepseek-r1:32b` | R1-Distill-Qwen-32B | 20GB | 128K |
| `deepseek-r1:70b` | R1-Distill-Llama-70B (Llama license) | 43GB | 128K |
| `deepseek-r1:671b` | R1 / R1-0528 full MoE 37B active | 404GB | 160K |

Also: DeepSeek-Prover-V2-7B (math proof, Model License), DeepSeek-Math.

## Coding
| Model | Params | Ollama | License | Notes |
|---|---|---|---|---|
| DeepSeek-Coder-V2-Lite-Instruct | 16B / 2.4B active MoE | `deepseek-coder-v2:16b` 8.9GB q4_0 (q4_K_M ~10GB, q8_0 17GB) | weights: DeepSeek Model License | 128K, authentic DeepSeek MoE arch, fast |
| DeepSeek-Coder-V2-Instruct | 236B / 21B active | `deepseek-coder-v2:236b` 133GB | Model License | server class |
| DeepSeek-Coder 33B / 6.7B / 1.3B | dense | `deepseek-coder:33b` etc. | Model License | older, completion-strong |

## Vision / multimodal
| Model | Notes | License |
|---|---|---|
| DeepSeek-V4.1-Flash | native multimodal flagship (hosted/cloud) | MIT |
| Janus-Pro-7B / 1B, JanusFlow-1.3B | unified understand+generate; **not Ollama-servable** (image-gen head); community GGUF is language-backbone only (`gguf/DeepSeek-Janus-Pro-7B` 4.2GB) | code MIT, weights Model License |
| DeepSeek-VL2 (tiny 1.0B / small 2.8B / 4.5B active, 27B total MoE) | vision-language, HF/transformers | code MIT, weights Model License |
| DeepSeek-OCR / OCR-2 | document OCR specialist | check repo (Apache-2.0 reported for OCR-2 line) |

## Abliterated / uncensored DeepSeek variants (huihui, verified)
Ollama family `huihui_ai/deepseek-r1-abliterated` tags: `1.5b`, `7b`,
`8b` (R1-0528-Qwen3-8B), `14b`, `32b`, `70b` — uncensored versions of
the R1 distills above (HF: huihui-ai/DeepSeek-R1-Distill-Qwen-*-abliterated,
DeepSeek-R1-0528-Qwen3-8B-abliterated, DeepSeek-R1-Distill-Llama-*-abliterated).
Same sizes class as censored distills. These are the practical
"recreate a DeepSeek" bases: DeepSeek reasoning behavior, refusals removed.

## Pick for Wicked730-Deep
Primary base: **`huihui_ai/deepseek-r1-abliterated:32b`**
(R1-Distill-Qwen-32B abliterated, ~20GB Q4, 128K, MIT distill +
Apache-2.0 Qwen base) — strongest local DeepSeek-style reasoning that
fits a 24-32GB GPU; 14b tag (~9GB) for 12-16GB cards.
Authentic-architecture alternate: DeepSeek-Coder-V2-Lite-Instruct
(true DeepSeek MoE, 2.4B active = very fast) — abliterate ourselves
(training/abliteration/) if Rafael wants the genuine DeepSeek arch;
weights under DeepSeek Model License, so derivative publishing needs
that license attached. Hosted V4.1-Flash/V4-Pro remain teachers via
providers. See docs/family.md.
