# Wicked730

![version](https://img.shields.io/badge/version-v0.0.6-blue)
![base](https://img.shields.io/badge/base-Qwen3--Coder--30B--A3B%20abliterated-purple)
![license](https://img.shields.io/badge/license-Apache--2.0-green)
![context](https://img.shields.io/badge/context-262K-orange)
![local](https://img.shields.io/badge/local--first-Ollama%20%7C%20llama.cpp%20%7C%20vLLM-black)

Rafael's own AI model: fully uncensored/abliterated, elite coding + tool calling, long context, local-first, and designed to grow from his projects, conversations, and Obsidian vault.

> Status: **v0.0.6 — Wicked730 family + co-learning** (2026-12-20). Three models that learn together, specialize, then teach each other: Wicked730 (coding/tools), Wicked730-Deep (reasoning/research, recreated from DeepSeek's open R1-distill abliterated weights), Wicked730-Vision (vision/generalist) — docs/family.md, docs/co-learning.md, docs/deepseek-catalog.md. Previously v0.0.5 autonomous 24/7 teacher learning. Verified keyless teachers (OVHcloud anonymous primary + backups) teach Wicked730 around the clock via learning/autonomous/daemon.py; see docs/keyless-teachers.md. Wicked730 v0 = verified abliterated base + persona/Modelfile + training/eval pipeline + front-loaded capability (knowledge packs, prompt modules, few-shot, tool mastery, LoRA adapters) + a learning system that grows from chats with any model, code, terminal, documents, vault, pictures, audio/video, and feedback — so training stays light and rare (docs/learning-system.md). No weights are trained in this repo yet, and nothing here touches AbyssCode — integration is planned separately (docs/abysscode-integration.md). All other models remain usable alongside Wicked730.

## Chosen base
**Primary:** `huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated`
- Abliterated (refusal-direction removed) variant of `Qwen/Qwen3-Coder-30B-A3B-Instruct`
- 30.5B MoE, ~3.3B active/token — fast for its class; 262,144 native context (YaRN to 1M per upstream card)
- Apache-2.0; agentic coding + dedicated function-call format (Qwen Code/CLINE class)
- Ollama: `huihui_ai/qwen3-coder-abliterated:30b-a3b-instruct-q4_K_M` (~19GB, 256K); Q3_K_M ~15GB, Q8_0 ~32GB
- GGUF quants also via mradermacher/Pavelonia repos (Q4_K_M 18.7GB)

**Fallback (dense, easier training / smaller):** `huihui_ai/Qwen3.8-abliterated` (Qwen3.8-27B abliterated, Apache-2.0, ~18GB Ollama) and, for tiny machines, Dolphin 3.0 Llama 3.1 8B. See docs/base-selection.md for full comparison (DeepSeek distills, Hermes 4, Dolphin Mistral 24B Venice, GLM abliterated, gpt-oss abliterated).

Why not start from censored base + abliterate ourselves first? The huihui abliteration is already published, widely quantized, and inherits Qwen3-Coder tool-calling; we verify refusal behavior in eval/ and re-abliterate after fine-tuning if training reintroduces refusals (training/abliteration/).

## Run Wicked730 v0 today
```bash
ollama pull huihui_ai/qwen3-coder-abliterated:30b-a3b-instruct-q4_K_M
ollama create wicked730 -f serving/Modelfile
ollama run wicked730
```
Note: the huihui Ollama package ships without the `tools` capability tag; serving/Modelfile adds `RENDERER qwen3-coder` + `PARSER qwen3-coder` (same recipe used by community harnesses) so Ollama exposes tool calling. Verify with `ollama show wicked730`.

LM Studio / llama.cpp / vLLM presets: serving/.

## Roadmap
1. v0 (this repo): base + persona + serving + seed data + eval suite.
2. v0+learning (this repo): knowledge packs, prompt modules/few-shot, tool mastery, LoRA adapter configs, shadow learning + distillation + vision sidecar + continuous loop with runnable pipeline scripts.
3. Round 3 (this repo): teacher roster (every model class + weights + disagreement learning), resource coverage matrix + event taxonomy (25 channels), knowledge packs 4->12 (47 chunks), seed/few-shot/eval expansion, curriculum skill tree, self-teaching loops.
4. v0.1: first adapter refreshes (persona/tool-calling) on seed + Rafael data exports — adapters/ + training/ configs ready; eval-gated.
5. v0.2: merge proven adapters, re-abliteration check, GGUF quantize (Q4_K_M/Q5_K_M/Q8_0), publish weights (HF) + Ollama.
6. Round 4 (this repo): versioning, changelog, HF/Ollama publishing prep, benchmark template, community kit, public roadmap (ROADMAP.md).
7. Round 5 (this repo): keyless teacher registry + autonomous learning daemon (redundant teachers, failover, 24/7 curriculum: common-build/tools/breadth/frontier/generalist, coverage tracking).
8. v1: AbyssCode integration incl. learning hooks + growth dashboard (docs/abysscode-integration.md), benchmark vs base, continuous growth loop live.

## Layout
- persona/ system prompts, prompt modules, few-shot | knowledge/ RAG packs + builder | tools/ tool mastery pack
- adapters/ LoRA adapter configs | learning/ teacher roster, resource map, taxonomy, schemas, channel designs, pipeline + self-study scripts, loop config
- serving/ Modelfile + presets | training/ Unsloth/Axolotl/LLaMA-Factory/abliteration/quantize
- data/ dataset spec, seed JSONL, validation scripts | eval/ benchmark prompts + rubric | docs/ selection, architecture, learning system, plans

Docs: ROADMAP.md · CHANGELOG.md · MODEL_CARD.md · docs/versioning.md · docs/api-serving.md · publishing/ · benchmarks/ · examples/
