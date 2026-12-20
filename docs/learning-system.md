# Wicked730 Learning System — grow from everything, train as little as possible

Rafael's direction (2026-12-20): front-load as much capability as possible so
training time stays small; multiple ways of learning; learn/analyze whenever
other working models are used; grow off chats, pictures, and every type of
input possible.

## The core idea: four layers, cheapest first

| Layer | What it is | Cost to update | When it changes |
|---|---|---|---|
| 1. Prompt + few-shot | system prompt v2, prompt modules, few-shot library injected per task type | seconds, no training | any time |
| 2. Knowledge packs (RAG) | curated corpus + vault + memory, embedded and retrieved at answer time | minutes to re-index | continuously |
| 3. LoRA adapters | small hot-swappable adapters (persona, coding style, security, tool-calling) | ~1-3 h light QLoRA each | weekly-ish refresh |
| 4. Full SFT / new base | merge adapters, re-abliterate check, new version | hours-days, GPU rental | rare, eval-gated |

Most "learning" lands in layers 1-2 instantly. Layer 3 distills what proved
valuable into weights cheaply. Layer 4 is the exception, not the routine.
That is how training time stays small: we only train on filtered, verified,
high-value data, in small adapters, on a schedule — never giant retrains.

## Data flow

```mermaid
flowchart TD
    subgraph Sources["Every input Rafael touches"]
        CH[Chats - all models incl. council]
        CO[Code / repos / git history]
        TE[Terminal sessions + errors/fixes]
        DO[Documents / PDFs / web research]
        VA[Obsidian vault]
        IM[Pictures - screenshots, diagrams, UI, photos]
        AU[Audio / video]
        FB[Feedback - thumbs, corrections, accepted/rejected]
        TR[Test results / build outcomes]
    end
    IM --> VS[Vision sidecar: abliterated Qwen VL caption + OCR]
    AU --> WH[Whisper transcription + frame sampling]
    CH --> SH[Shadow learning: Wicked730 analyzes other models' chats]
    CH --> DI[Distillation: council winners, corrections, rejection sampling]
    VS --> IN[Ingestion: normalize to learning events]
    WH --> IN
    SH --> IN
    DI --> IN
    CO --> IN
    TE --> IN
    DO --> IN
    VA --> IN
    FB --> IN
    TR --> IN
    IN --> FI[Filter: dedup, quality, privacy exclusions, Rafael approval mode]
    FI --> MEM[(Memory + knowledge packs - RAG, instant)]
    FI --> DS[(Versioned datasets: SFT / preference / replay buffer)]
    MEM --> W730[Wicked730 answering with prompt modules + few-shot + RAG]
    DS --> LO[Periodic light LoRA refresh per adapter]
    LO --> EV{Eval gate vs previous version}
    EV -->|pass| PR[Promote new adapter/version]
    EV -->|fail| RB[Rollback, keep old]
    PR --> W730
    W730 --> CH
```

## Learning channels (all covered)

1. **Chats with Wicked730** — accepted answers, corrections, follow-ups.
2. **Chats with other models (shadow learning)** — Wicked730 reads sessions
   run on Claude/GPT/DeepSeek/etc., extracts lessons, decisions, patterns,
   and mistakes to avoid. See `learning/shadow-learning.md`.
3. **Teacher distillation** — council winners, stronger-model corrections of
   Wicked730, rejection sampling with verification (tests/typecheck).
   See `learning/distillation.md`.
4. **Code + git history** — style, architecture decisions, fix patterns
   (commit diffs paired with messages = ready-made SFT data).
5. **Terminal + errors** — command → error → fix triples; test/build outcomes
   as reward signals.
6. **Documents/PDFs/web/vault** — chunked into knowledge packs + memory.
7. **Pictures** — vision sidecar captions/OCR → text lessons + embeddings;
   image dataset spec kept for a future multimodal fine-tune.
   See `learning/vision-sidecar.md`.
8. **Audio/video** — Whisper transcript (+ sampled frames → vision sidecar)
   → lessons with timestamps.
9. **Feedback** — thumbs up/down, edits, accept/reject of diffs → preference
   pairs (DPO/ORPO) via `learning/scripts/preference_builder.py`.

## Continuous growth loop

collect → filter → version dataset → light LoRA refresh → eval gate →
promote/rollback. Details + config: `learning/continuous-loop.md`,
`learning/loop.yaml`. Forgetting protection: replay buffer mixes a slice of
older high-value data into every refresh. Privacy: local-first, exclusion
filters, optional Rafael-approval mode before anything enters a dataset.

## Training-time savings, concretely

- Capability that can live in prompts/RAG never waits for training.
- Adapters train on thousands of verified examples, not millions of raw ones
  (filtering + rejection sampling do the heavy lifting offline, on CPU).
- MoE base (~3.3B active) + QLoRA = small, fast refresh runs; dense fallback
  trains on a single 24GB GPU.
- Eval gate means no wasted promotion of a worse model; rollback is free.
- Shadow/distillation data arrives as a byproduct of normal AbyssCode use —
  no separate data-collection sessions.

## Round 3 — total coverage
- Teachers: every model/provider/harness class mapped with trust weights
  and per-class extraction prompts (teacher-roster.md, extraction-prompts.md).
- Resources: every AbyssCode tool mapped to channels/kinds/skills with a
  coverage matrix + taxonomy (resource-map.md, event-taxonomy.json).
- Curriculum: staged skill tree with measurable levels (docs/curriculum.md).
- Self-teaching: self-questioning, weakness drills, sandbox tool practice,
  rejection gym, research sprints (self-teaching.md).
