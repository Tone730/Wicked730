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
