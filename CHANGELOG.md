# Changelog

## v0.0.6 — 2026-12-20 (family round: DeepSeek expansion + co-learning)
- DeepSeek catalog (docs/deepseek-catalog.md): V4-Pro/V4.1-Flash/V3.2/
  V3.1/V3, R1 + distills, Coder-V2 (Lite 16B MoE), Janus-Pro/VL2/OCR,
  huihui abliterated R1 distills; MIT vs DeepSeek Model License eras.
- Wicked730 family (docs/family.md, family/family.json): Wicked730
  (coding/tools), Wicked730-Deep (reasoning/research, recreated from
  DeepSeek open R1-distill abliterated weights), Wicked730-Vision
  (vision/generalist, abliterated Qwen2.5-VL). Personas + Modelfiles.
- Co-learning (docs/co-learning.md, family/co-learning.json,
  learning/co_learning.py mock-tested): phase 1 learn together
  (council + cross-judging), phase 2 specialize (per-model curricula/
  adapters), phase 3 teach back (cross-distillation packs + eval
  gates + rollback). Peer teaching local-only; approvals unchanged.
- Eval: eval/family-prompts.jsonl (core/specialty/teach-back sets).
- AbyssCode spec items 22-26: family picker, council presets, router.

## v0.0.5 — 2026-12-20 (round 5: autonomous 24/7 teacher learning)
- Keyless teacher research + live verification: OVHcloud anonymous primary
  (Qwen3.8-27B/gpt-oss verified), Pollinations fallback (broken upstream),
  LLM7 last-resort, AI Horde opt-in; HF/ApiFreeLLM/DDG/OpenCode excluded
  with evidence. Registry: learning/teachers.json, docs/keyless-teachers.md.
- Autonomous daemon (learning/autonomous/): teacher router with redundancy
  + per-model/provider failover, health/cooldowns/alerts, re-verification,
  cache, budgets, pause/resume, judge verification, coverage tracking.
  24/7 always-on/scheduled/manual modes, night pacing, resume after restart.
- Weighted curriculum (learning/curriculum-topics.json): common-build 35%
  (Discord bots, Electron, harnesses, wallpaper, VM sandbox, storefront,
  GitHub/CI, Windows), tools 25% (every AbyssCode tool), breadth 25%,
  frontier 10%, generalist 5% + corpus headings + weakness drills.
- Privacy: synthetic questions only leave the machine by default; filter
  blocks secrets/personal data; training promotion needs Rafael approval.
- Tested: mock cycle + live OVH teacher/judge cycle end-to-end.

## v0.0.4 — 2026-12-20 (round 4: release + growth packaging)
- Versioning, publishing prep (HF/Ollama), benchmark report template,
  community kit, public roadmap.

## v0.0.3 — 2026-12-20 (round 3: total learning coverage)
- Teacher roster: 10 teacher classes (frontier/open/fast/free/local/
  abliterated/specialist/harnesses/council/Rafael) with trust weights,
  per-class extraction prompts, disagreement learning.
- Resource coverage matrix: every AbyssCode tool mapped to learning
  channels/kinds/skills; event taxonomy (25 channels, 12 kinds, 28 skills);
  event schema extended backwards-compatibly.
- Knowledge packs 4 → 12 (47 chunks): languages/frameworks, RE/enumeration/
  CVE, design/UI, DevOps/databases, game/business/writing, AI agents/models,
  data/APIs, OSINT/networking + expanded originals.
- Seed SFT +18 (36 total), few-shot +10 (18 total), eval +26 skill/level
  prompts (36 total), all validated.
- Curriculum: 6 stages, skill tree L1–L5 with measurement.
- Self-teaching loops: self-questioning, weakness drills, sandbox tool
  practice, rejection gym, research sprints + runnable task generator.

## v0.0.2 — 2026-12-20 (round 2: learning from everything)
- Knowledge packs + builder, prompt modules/few-shot, tool mastery pack,
  4 LoRA adapter configs.
- Shadow learning, teacher distillation, vision sidecar, continuous loop
  with runnable pipeline scripts (tested end-to-end).

## v0.0.1 — 2026-12-20 (v0 foundation)
- Base selected: huihui abliterated Qwen3-Coder-30B-A3B (Apache-2.0).
- Persona, Ollama Modelfile (tool-calling fix), serving presets,
  training configs (Unsloth/Axolotl/LLaMA-Factory), seed data, eval suite.
