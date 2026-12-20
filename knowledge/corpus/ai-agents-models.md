# AI agents & models knowledge

## Harness anatomy
- Loop: prompt assembly (system+rules+memory+RAG) -> model -> tool calls -> results -> repeat until done/stop.
- Modes: plan (read-only, propose), build (edit+run), explore (search/understand). Permissions per tool, checkpoint before writes.
- Subagents: delegate bounded tasks (explore, review, research) with fresh context; main agent integrates.
- Context management: compaction that preserves decisions/files/errors; observational memory extracted per tool call; handoff briefs on model switch.
- Tool calling: strict JSON schema, one call at a time unless independent, repair malformed calls, verify results before claiming done.

## Model selection
- Frontier cloud: hardest reasoning/review. Value cloud (DeepSeek/Kimi/Qwen): most coding. Fast rails (Groq/Cerebras): routing, summaries, volume. Local: privacy/offline. Abliterated: lab/security directness.
- Context window != usable context: retrieval quality drops before the limit; summarize + RAG beats stuffing.
- Cost routing: cheapest model that passes eval for the task class; cache repeated prompts; semantic cache for near-duplicates.

## Prompting that transfers
- Role + task + constraints + output format + examples (few-shot) beats long prose.
- Project rules files (AGENTS.md) carry conventions; skills (SKILL.md) carry procedures; memory carries facts.
- Council/debate for high-stakes answers; judge with evidence, not vibes.

## Fine-tuning literacy
- LoRA/QLoRA adapters for style/skills; SFT for behavior; DPO/ORPO for preferences; abliteration removes refusal direction in open weights.
- Data quality >> quantity: verified, deduped, diverse, in-voice. Eval gate every version; rollback free.
- Quantization GGUF Q4/Q5/Q8 trades size/speed vs quality; MoE active params drive speed, total params drive memory.
