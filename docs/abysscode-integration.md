# AbyssCode integration plan (later, via Model Foundry round — do not edit AbyssCode from here)
1. Catalog entry: Wicked730 as first-class local model (Ollama tag wicked730 + HF GGUF), badges: uncensored/abliterated, tools, 256K, local/free.
2. Provider wiring: reuse existing Ollama/LM Studio/llama.cpp/vLLM providers; Wicked730 preset sets persona system prompt + sampling (serving/) + context defaults; other models untouched and still selectable per-chat/council.
3. Learning loop: AbyssCode exports (chats, corrections, council winners, vault) -> data/ format -> SFT -> new Wicked730 version -> picker update prompt.
4. Safety/UX: uncensored badge + plain-English note; per-model system prompt override still respected; no default-model hijack — Rafael chooses.
5. Acceptance: tool-calling smoke tests in harness, context-switch handoff test, council comparison vs Qwen3-Coder base + Dolphin.

## Round 2 additions — learning hooks (docs/learning-system.md)
6. Event hooks: every chat (any model), council result, tool trace, terminal
   session, document/vault change, image, audio/video, feedback action, and
   test outcome emits a learning event (learning/event.schema.json) to a
   local store. Toggleable per channel; privacy exclusions at ingest.
7. Shadow learning service: background extractor over other models' sessions
   (learning/shadow-learning.md) writing lessons to memory + dataset queue.
8. Vision sidecar service: images → abliterated Qwen VL caption/OCR
   (learning/vision-sidecar.md); audio/video → Whisper + frames.
9. Prompt assembly: system-prompt-v2 + task module + few-shot + knowledge
   pack RAG + memory (persona/prompt-modules.json, knowledge/).
10. Adapter management: per-task LoRA adapter selection/swap, version pins
    from dataset manifest, eval-gated promotion, one-click rollback.
11. Growth dashboard: learning/scripts/growth_metrics.py JSON → panel showing
    events per channel, dataset growth, adapter versions, eval trend.
12. Approval mode UI: review queue for privacy-flagged / approval-held events.

## Round 3 additions — total coverage
13. Teacher wiring: every provider/model/harness in the picker maps to a
    teacher class (learning/teacher-roster.json); events carry
    teacher_class + weight; council emits disagreement events with
    resolution evidence.
14. Coverage checklist: any new AbyssCode feature adds a resource-map row
    + taxonomy entry + event hook before merge; growth dashboard flags
    channels at zero while their feature is used.
15. Curriculum hooks: eval runner reports skill/level report card
    (docs/curriculum.md); weakness drills + self-study scheduler run in
    idle time (learning/self-teaching.md, loop.yaml budgets).
16. Knowledge packs ship with app (12 packs); RAG retrieval tagged by
    skill; pack updates via research sprints land as digest + diff.

## Round 5 additions — autonomous 24/7 teacher learning
17. Daemon control panel: start/pause/resume autonomous learning, mode
    (always-on/scheduled/manual), budget caps, approval gate for training.
18. Teacher status: health/quota/cooldown per teacher (learning/teachers.json),
    failover alerts, re-verify button, add free-tier keys (encrypted).
19. Learning activity feed + coverage map: topics learned, frontier
    covered/pending, weakest skills, growth metrics (daemon --coverage).
20. Curriculum weights UI: common-build/tools/breadth/frontier/generalist
    sliders (learning/curriculum-topics.json); weakness drills from evals.
21. Privacy panel: what leaves the machine (synthetic questions only by
    default), per-teacher data notes, personal-data toggle default off.

## v0.0.6 additions — Wicked730 family (docs/family.md)
22. Family picker group: Wicked730 (Code/Tools), Wicked730-Deep
    (Deep Reasoning, DeepSeek R1-distill abliterated recreate),
    Wicked730-Vision (Vision) — role/size/context/license/uncensored
    badges, one-click pull + create from family/ Modelfiles.
23. Council presets: Family Council (all three + judge), Code+Deep,
    Vision+Code; disagreement events feed co-learning.
24. Task router: code/tools → Wicked730, reasoning/research → Deep,
    image/document → Vision, uncertain → council; decisions logged.
25. Co-learning panel: phase (together/specialize/teach-back), adapter
    versions, teach-back queue + eval deltas, approval gates.
26. Shared memory: one vault store, per-model views, source-model tags.
