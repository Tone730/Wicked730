# Base selection research (2026-12-20, verified via HF/Ollama listings)
Criteria: elite coding, tool calling, long context, uncensored/abliterated, permissive license, runnable/trainable by Rafael (24GB-class GPU / 32GB RAM, or cloud rental).

| Candidate | Size/context | License | Uncensored | Verdict |
|---|---|---|---|---|
| **huihui Qwen3-Coder-30B-A3B abliterated** | 30.5B MoE/3.3B active, 256K, Q4 18.7-19GB | Apache-2.0 | Abliterated | **PRIMARY** — best coding+tools per GB, fast MoE, huge quant ecosystem, Ollama tag verified |
| huihui Qwen3.8-27B abliterated | 27B dense, 256K, ~18GB Ollama | Apache-2.0 | Abliterated | **FALLBACK** — dense = simpler LoRA training, strong general+coding |
| Qwen3-Coder-Next abliterated (huihui) | ~80B class, Q4 48.6GB | Apache-2.0 | Abliterated | Too big for consumer GPU; cloud-only stretch goal |
| Qwen3-Coder-480B abliterated | 480B MoE | Apache-2.0 | Abliterated | Cloud/API only, not local |
| Dolphin Mistral 24B Venice (cognitivecomputations) | 24B, 128K | Apache-2.0 (Mistral base) | Refusal-free finetune | Good general/function-calling, weaker coder than Qwen3-Coder |
| Hermes 4 36B/70B (NousResearch) | 36B 512K / 70B | Apache-2.0 class | Neutral alignment (not abliterated) | Steerable, strong tools; less coder-specialized |
| DeepSeek-R1-Distill-Llama-70B abliterated | 70B | Llama license constraints | Abliterated | Reasoning, big, license less clean |
| GLM-4.7-Flash abliterated (huihui) | ~17GB Ollama, 198K | MIT-class (GLM) | Abliterated | Interesting alt; coder evidence thinner |
| gpt-oss-20b abliterated (huihui) | 20B | Apache-2.0 | Abliterated | Thinking+tools; smaller coder ceiling |

Risks: abliteration can cost a little instruction fidelity; publisher doesn't state layers ablated — eval must probe refusals + coding regression vs censored base. HF sometimes removes uncensored repos — mirror weights locally once pulled.
Training note: MoE QLoRA needs more VRAM/tooling care than dense; plan A train primary on rented 48-80GB, plan B train dense fallback on 24GB and compare.
