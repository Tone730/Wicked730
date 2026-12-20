# Co-learning system — together, specialize, teach back (2026-12-20)

Extends the autonomous teacher daemon (learning/autonomous/) from one
student to a family of three (docs/family.md). External teachers keep
teaching all three; the models also teach each other locally.

## Phase 1 — learn together (shared foundation)
- Same synthetic curriculum questions to all three models (council
  mode), rotating topic weights from learning/curriculum-topics.json.
- Cross-judging: each model grades the other two against a rubric;
  external teacher (OVHcloud keyless primary, secured backups) judges
  ties. Evidence order: tests > docs > Rafael > judge.
- Winners → shared SFT pool; losers → preference pairs (existing
  disagreement learning). Shared events file + shared vault memory:
  every lesson tagged with source model + teacher class + weight.
- Exit gate: all three pass shared-core eval (eval/family-prompts.jsonl
  core set) within a set spread of each other; no model is a drag.

## Phase 2 — specialize (separate tasks)
- Wicked730: coding, tool chains, common-build (Discord bots, Electron,
  harnesses, wallpaper, VM sandbox, storefront), GitHub/CI.
- Wicked730-Deep: reasoning, deep research with citations, math,
  security analysis (enumeration/RE/CVE prioritization), planning.
- Wicked730-Vision: screenshots, UI review, documents/OCR, images,
  diagrams, generalist chat.
- Per-model curricula + per-model LoRA adapters; shared-core replay
  buffer (10-20%) in every training mix so specialization does not
  erase the foundation. External teachers matched to specialty
  (e.g. DeepSeek V4.1 hosted teaches Deep; vision teachers teach Vision).
- Exit gate: each model beats the other two on its specialty eval by a
  clear margin and holds shared-core score.

## Phase 3 — teach back (cross-distillation)
- Teacher model generates a teach-back pack for its specialty:
  distilled lessons, worked examples with reasoning, common failure
  cases + fixes, and quiz questions with verified answers.
- Student models SFT on the pack (light LoRA refresh) + replay of own
  specialty; teacher reviews student quiz answers, regenerates weak
  spots (one remediation round max per cycle).
- Teach-back eval gate: student specialty score (teacher's domain)
  improves vs pre-teach-back baseline AND own-specialty + shared-core
  do not regress beyond tolerance. Fail → rollback adapter, log why.
- Then loop to Phase 1 at next curriculum level (skill tree L1-L5,
  docs/curriculum.md). Each full loop = one family generation
  (gen-1, gen-2, ...), versioned per model (docs/versioning.md).

## Machinery
- Config: family/co-learning.json (phases, curricula, gates, schedule).
- Script: learning/co_learning.py — plan/mock council cycle, cross-judge
  scoring, teach-back dataset builder, phase gate checker. Live mode
  calls local Ollama endpoints only (peer teaching stays on-machine);
  external teacher calls reuse the daemon's router/privacy filter.
- Daemon extension spec: multi-model rotation (one student per cycle
  slot + council slots), peer-teacher roster entries (each family model
  is a teacher class for the others, weight below Rafael/council,
  above free keyless), shared events with model tags, per-model
  adapter queues. Daemon config changes land with AbyssCode panel
  round; config.json interval tuning by Rafael's session is untouched.
- Schedule default: nightly council (phase 1), specialty blocks on
  alternating nights (phase 2), teach-back weekly (phase 3), all
  within existing daily request budgets; pause/resume like daemon.
- Approvals: data collection automatic; adapter training, promotion,
  and publishing require Rafael approval (unchanged). Privacy:
  synthetic questions only to external free teachers; peer lessons,
  chats, vault, code, pictures never leave the machine by default.
