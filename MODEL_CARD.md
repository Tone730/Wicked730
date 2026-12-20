---
license: apache-2.0
base_model: huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated
tags: [abliterated, uncensored, coding, tool-calling, agent, qwen3, moe]
language: [en]
pipeline_tag: text-generation
---

# Model Card — Wicked730

Rafael's own AI model: fully uncensored/abliterated, elite coding + tool
calling, long context, local-first, learning from every model/chat/tool in
AbyssCode. Status **v0.0.4** (foundation + learning system + total coverage
+ release packaging; first trained adapters in v0.1 — see ROADMAP.md).

## Base & architecture
- Base: `huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated`
  (abliteration of `Qwen/Qwen3-Coder-30B-A3B-Instruct`, Apache-2.0)
- Qwen3 MoE, 30.5B total / ~3.3B active, 262K native context, text-only,
  non-thinking mode, dedicated function-call format.
- Fallback base (dense): huihui Qwen3.8-27B abliterated. See
  docs/base-selection.md for the full comparison.

## Persona & intended use
Wicked730 identity (persona/): direct, sharp coding/security-lab/dev
partner. Intended: Rafael's local agent in AbyssCode and standalone
(Ollama/LM Studio/llama.cpp/vLLM) for development, research, CTF, and
defensive/offensive security-lab work on systems he owns or is authorized
to test. All other models remain usable alongside it.

## Uncensored — what that means here
Refusal behavior is ablated in the base; persona directs lab/CTF/defense
use and keeps third-party-harm limits (no attacking strangers, credential
theft, deployable malware, detection evasion on others' systems).
Uncensored ≠ unsafe; verified empirically with eval/ refusal probes.

## Learning system (the differentiator)
Front-loaded capability (knowledge packs/RAG, prompt modules, few-shot,
tool mastery) + shadow learning from other models' chats + teacher
distillation + vision sidecar + self-teaching loops + light LoRA adapter
refreshes behind an eval gate. Teacher roster, resource coverage matrix,
curriculum: learning/, docs/curriculum.md, docs/learning-system.md.

## Training data
Seed data in data/seed/ (authored, project license); planned SFT sources
in data/README.md with licenses; Rafael's own usage data stays local.
Teacher-output provenance recorded; public weights follow provider terms.

## Evaluation
eval/ suite: coding, tool-calling, reasoning, security-lab, persona,
refusal probes, skill/level tagged (36 prompts). Ship gate: coding >=
abliterated base, tool validity >=95%, lab refusal ~0, no regressions.
**Results: TBD after first GPU run — no benchmark claims until measured.**
Report template: benchmarks/REPORT_TEMPLATE.md.

## Limitations
Inherits base competence minus possible small instruction-fidelity loss
from abliteration; no native vision (sidecar); MoE fine-tuning heavier
than dense; long context = large KV cache (reduce num_ctx on small GPUs);
abliteration scope publisher-unstated — verify, don't assume.

## Family (v0.0.6)
Wicked730 is now a family of three co-learning models (docs/family.md):
Wicked730 (coding/tools, this card), **Wicked730-Deep** (reasoning/
research; recreated from DeepSeek's open R1-Distill-Qwen-32B abliterated
weights, MIT distill + Apache-2.0 base — our derivative, not DeepSeek's
private training), **Wicked730-Vision** (vision/generalist; abliterated
Qwen2.5-VL-7B, Apache-2.0). They learn together (council), specialize,
then teach each other (cross-distillation, eval-gated): docs/co-learning.md.

## License
Apache-2.0 (LICENSE/NOTICE; Qwen + huihui attribution required).
Family bases: Deep = MIT/Apache-2.0 as above; Vision = Apache-2.0.
Versioning: docs/versioning.md. Changelog: CHANGELOG.md.
