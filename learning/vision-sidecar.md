# Vision sidecar — learn from pictures (and audio/video)

Wicked730's base is text-only, so pictures learn through a vision companion:
caption + OCR + structured extraction → text lessons Wicked730 can use
immediately (RAG/memory) and train on later. No multimodal training needed
for v0-v1; image dataset spec below keeps the door open.

## Verified abliterated vision options (checked 2026-12-20)
- `huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated` — Ollama:
  `huihui_ai/qwen3-vl-abliterated:8b-instruct`. Note: some reports of Ollama
  crashing on Qwen3-VL vision; llama.cpp `llama-mtmd-cli` + mmproj is the
  reliable path.
- `huihui-ai/Huihui-Qwen3-VL-30B-A3B-Instruct-abliterated` — Ollama:
  `huihui_ai/qwen3-vl-abliterated:30b-a3b-instruct` (bigger, MoE).
- `huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated` (Apache-2.0) — Ollama:
  `huihui_ai/qwen2.5-vl-abliterated:7b`; 3B variant for small machines.
  Text tower abliterated, vision tower intact.
Default sidecar: Qwen2.5-VL-7B abliterated via Ollama (reliable), upgrade to
Qwen3-VL-8B via llama.cpp when wanted. Any AbyssCode vision model can also
serve as captioner; sidecar choice is config, not architecture.

## Picture pipeline
screenshot/diagram/UI/photo → sidecar produces {caption, OCR text, structured
facts (UI elements, error text, diagram nodes/edges, code in image)} →
learning event (channel image, kind caption) → memory/embeddings + dataset
candidate. Screenshots of errors pair with the eventual fix = error-fix data.
Design/UI images → design lessons. Photos → context memory with Rafael's note.

## Audio/video
Audio → Whisper (whisper.cpp / faster-whisper, local) transcript with
timestamps → lessons. Video → transcript + sampled frames → vision sidecar →
combined lesson. Meeting/demo recordings become searchable memory + data.

## Future multimodal fine-tune spec
Keep (image, caption/instruction, response) triples with provenance; when a
Qwen-VL-class base becomes Wicked730's base, this dataset trains the vision
side directly. Until then caption-then-learn gives ~all the practical value
at zero training cost.
