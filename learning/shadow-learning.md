# Shadow learning — grow from chats run on other models

Whenever Rafael works with another model in AbyssCode (Claude, GPT, DeepSeek,
Kimi, council mode, any provider), Wicked730 learns from it in the background.
No extra effort from Rafael; the session itself is the teacher.

## How it works
1. AbyssCode emits the finished session (messages, tool traces, outcomes,
   Rafael's reactions) as learning events, channel `shadow-chat`.
2. An extractor pass (Wicked730 itself, or any cheap/fast model) reads the
   session with the extractor prompt below and emits structured lessons.
3. Lessons land in memory/knowledge immediately (RAG) and queue as dataset
   candidates for the relevant adapter after filtering/approval.

## Extractor prompt (template)
```
You are Wicked730's shadow learner. Read this session Rafael had with
{source_model}. Extract only durable, reusable items as JSON lines:
{"kind":"lesson|decision|correction|error-fix|pattern","text":"...",
 "evidence":"short quote or file/tool reference","adapter_targets":[...],
 "confidence":0.0-1.0}
Capture: decisions and why, Rafael's preferences/corrections, techniques that
worked, mistakes the model made and how they were caught, project facts.
Skip: one-off chatter, secrets/private data, anything not reusable.
```

## What gets captured
- Decisions + rationale (architecture, tools, tradeoffs) → project memory
- Rafael corrections/preferences → persona adapter + preference pairs
- Working techniques/code patterns → coding-style/security adapters, knowledge packs
- Other models' mistakes + fixes → error-fix memory (Wicked730 avoids repeating them)
- Council disagreements + winner → distillation/preference data

## Guardrails
Local-first; exclusion filters for secrets/private data; approval mode
available; shadow extraction can be toggled per provider/chat; lessons carry
source attribution so Rafael can audit or delete them.
