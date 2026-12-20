# Versioning scheme

Wicked730 versions track **weights + persona + data**, not just code.
Format: `vMAJOR.MINOR.PATCH` (+ optional `-adapter.NAME.N` for adapter-only
refreshes, `-gguf.QUANT` for quant builds).

| Version | Meaning | Ship gate |
|---|---|---|
| v0.0.x | Foundation: base + persona/Modelfile + learning system (current) | docs/pipeline verified |
| v0.1.0 | First trained adapters (persona/tool-calling) | eval >= base, tool validity >=95%, lab refusal ~0 |
| v0.2.0 | Merged adapters + re-abliteration check + GGUF release | benchmark report vs base + peers |
| v0.3.0 | Security-specialist stage (curriculum stage 3) | skill report card, no regressions |
| v1.0.0 | AbyssCode-native, continuous growth loop live | integration acceptance tests |
| v1.x | Adapter refreshes, pack updates, skill gains | per-release eval gate |
| v2.0.0 | New base model | full re-benchmark + migration notes |

Rules:
- PATCH: docs/packs/prompts only, no weight change.
- MINOR: adapter refresh or merged weights, eval-gated, rollback artifact kept.
- MAJOR: new base or breaking persona/format change.
- Every weights release: model card updated, benchmark report published,
  dataset manifest version pinned, checksums (SHA256) for every file.
- Tags in git mirror releases (`v0.1.0`); HF/Ollama tags match git tags.
- Never silently replace a published artifact; new version or explicit
  `-rN` revision with changelog entry.
