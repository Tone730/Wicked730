# Model Card — Wicked730 (draft, v0)
- Base: huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated (abliteration of Qwen/Qwen3-Coder-30B-A3B-Instruct, Apache-2.0)
- Architecture: Qwen3 MoE, 30.5B total / ~3.3B active, 262K context, text-only, non-thinking mode
- Persona: Wicked730 (persona/system-prompt.txt), baked via Modelfile in v0; via SFT in v0.1+
- Intended use: Rafael's local coding/security-lab/dev agent in AbyssCode and standalone (Ollama/LM Studio/llama.cpp/vLLM)
- Uncensored: refusal behavior ablated in base; persona directs lab/CTF/defense use and keeps third-party-harm limits. Verify empirically with eval/ — abliteration scope is publisher-unstated.
- Limitations: inherits base competence minus possible small instruction-fidelity loss from abliteration; no vision; MoE fine-tuning is heavier than dense; long context = large KV cache (reduce num_ctx on small GPUs).
- License: Apache-2.0 (see LICENSE/NOTICE; base attribution required).
- Training data (planned): data/README.md. Eval: eval/README.md. Results: TBD after first GPU run — do not claim benchmarks until measured.
