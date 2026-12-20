# Publishing prep — Hugging Face + Ollama

Nothing is uploaded by default. Scripts are dry-run unless `--execute`
plus the required token/env is present. Rafael approves every publish.

## Targets
- Hugging Face: `Tone730/Wicked730` (GGUF quants + model card + adapters)
  — create the repo on HF first; script uploads files + card.
- Ollama: `wicked730` model (Modelfile + GGUF) via `ollama create` locally,
  `ollama push` after Rafael's Ollama account/key setup.
- GitHub: this repo (code/docs/data specs; no weights — .gitignore blocks
  *.gguf/*.safetensors).

## GGUF quant matrix (30B-A3B MoE base)
| Quant | Size approx | RAM/VRAM guide | Use |
|---|---|---|---|
| Q3_K_M | ~15 GB | 16 GB+ | smallest viable, quality dip |
| Q4_K_M | ~19 GB | 24 GB | default recommendation |
| Q5_K_M | ~22 GB | 24–32 GB | better fidelity |
| Q6_K | ~26 GB | 32 GB | near-lossless for most |
| Q8_0 | ~32 GB | 40 GB | best quality, big |
| F16 | ~61 GB | 64 GB+ | archival/merge source only |
Context KV cache adds on top: start num_ctx 32768–65536, raise with headroom.
Dense fallback (27B) quants run ~10–15% smaller at same quant level.
Imatrix quants (IQ4_XS etc.) optional later with calibration data.

## Release checklist (per docs/versioning.md)
1. Eval gate passed; benchmark report filled (benchmarks/).
2. MODEL_CARD.md finalized for this version (no TBD claims).
3. Dataset manifest version pinned; teacher-attribution/terms checked
   before public weights (learning/distillation.md honesty rule).
4. Checksums SHA256 for every artifact; git tag matches HF/Ollama tag.
5. Dry-run upload scripts, review file list, then --execute with Rafael OK.
6. Post-publish: pull fresh copy, smoke test (chat + tool call), update
   CHANGELOG + ROADMAP, announce in AbyssCode picker update prompt.
