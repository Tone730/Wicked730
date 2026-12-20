# Baked-in models — keyless, abliterated/uncensored, open-source, Qwen, DeepSeek

**Verified 2026-12-20** (primary sources: provider docs + live minimal tests,
Ollama library/namespace tag pages, Hugging Face model cards/LICENSE files,
WebLLM/wllama/Transformers.js upstream). Rafael's direction: way more than 8
keyless no-signup models, more abliterated/uncensored baked in usable right
away, a few open-sourced models, Qwen featured, lots more DeepSeek.

## Counts at a glance

| Shelf | Count |
|---|---|
| Keyless no-signup hosted gateways (documented anonymous, live-tested) | **11** (OVHcloud, Pollinations, LLM7, AI Horde + Kilo, BlockRun, VLM Run, Vireonix, JarvisClaw, flm, mlvoca) + HF public Spaces class |
| Keyless hosted model IDs | **~60+** (OVH 33 + Kilo 14 free + BlockRun 9 + routers/tiny ~8) |
| Local abliterated/uncensored core catalog (Ollama pull tags) | **80** (19 tiny <4GB, 19 small, 18 medium, 24 large) + ~102-package huihui namespace appendix |
| In-app zero-install | WebLLM **177 prebuilt** + community uncensored MLC; Transformers.js ONNX incl. Dolphin/abliterated; **wllama loads any GGUF** (entire uncensored GGUF ecosystem) |
| Open-source / open-weights families | **36** (17 truly/mostly open, 19 permissive/restricted open-weights) |
| Qwen featured | Qwen3 dense+MoE, Qwen3-Coder, Qwen2.5-Coder, Qwen3-VL, QwQ, embeddings/rerankers, huihui abliterated |
| DeepSeek featured | V3→V4.1, R1+distills, Coder/Coder-V2, VL/Janus/OCR, Math/Prover, huihui abliterated |

Honest headline on keyless hosted: the legitimate documented-anonymous
universe is small — every tracker converges on the same short list. We add
all of it, label privacy, and make up the volume with local + in-app models
that need no signup and no key at all. **Every anonymous free route may log
prompts; some train on them. Route only public/non-sensitive work there.
Private code/secrets stay on keyed providers or local models.**

---

## 1. Keyless no-signup hosted endpoints

### Already verified (see `keyless-teachers.md`)
OVHcloud AI Endpoints anonymous (33 models, 2 req/min/IP **per model**,
EU, no store/share in use — **primary**), Pollinations Classic (fallback,
chat currently broken upstream), LLM7 (last resort, 429 quota), AI Horde
(anonymous key `0000000000` officially documented, volunteer hardware,
synthetic only, opt-in).

### New finds, live-tested 2026-12-20 (one tiny request each, honest UA)

| Gateway | Endpoint | Models | Live result | Limits | Privacy |
|---|---|---|---|---|---|
| **Kilo Gateway** ⭐ best find | `POST https://ai-gateway.kilo.ai/api/v1/chat/completions`, catalog `GET .../api/v1/models` no auth. Docs: "unauthenticated access for free models only" | **14 free IDs**: `kilo-auto/free`, `openrouter/free` routers, Nemotron-3-Ultra-550B:free, Nemotron-3.5-Super-VL:free, Nemotron-3.5-Lightning:free, Nemotron-3-Nano-Omni:free, Intellect-4:free, GLM-class via routers, Solar-Mini-4.5-free, Toolcall:free, Flint-v1.1:free, LFM-3-1.7B:free, stealth/glyph-cluster | ✅ 200, 9.0s, cost 0 | ~100–200 req/hr/IP (unpublished; secondary sources conflict) | ⚠️ All free models `mayTrainOnYourPrompts: true`. No private code |
| **BlockRun** | `POST https://blockrun.ai/api/v1/chat/completions`; "Free LLM API. No key. No wallet." | **9 free**: Nemotron-3-Ultra-550B, Super-120B, Nano-Omni-30B, Lightning, Bolt, MiniMax-M3.1-Flash, Step-5-Preview, Laguna-XS-2.1, Inkling-2-Small (131K–1M ctx) | Catalog ✅ 200; chat ⚠️ 429 "capacity exhausted" ×2 — needs retry/backoff. May silently substitute another free model (check response `model`) | No published cap | ⚠️ Free-tier hosts may improve service with prompts |
| **VLM Run Gateway** | `POST https://gateway.vlm.run/v1/openai/chat/completions`, omit auth (or `Bearer vlmrun`) | 1 anonymous chat verified: `qwen/qwen3.5-0.8b` (34 catalog, most now paid) | ✅ 200, 17.3s | 10/min, 30/hr, 100/day per IP; $2/IP/day shared cap | Terms not located — non-sensitive only |
| **Vireonix** | `POST https://vireonix.ai/v1/chat/completions`, no key/account; commercial+resale explicitly allowed | 1 opaque router `auto` (pool: MiniMax/Nemotron/GLM/Gemma/Llama/Qwen/gpt-oss…), ctx up to 1M by route | ✅ 200, 13.2s (trivial prompt answered locally — quality unproven) | 20M in / 200K out tokens/hr/IP | 🔴 Worst terms: prompts/outputs/traces may be retained + trained on, perpetual license. Never secrets/private code |
| **JarvisClaw** | `POST https://api.jarvisclaw.ai/v1/chat/completions`, model `auto/free`, send **no** Authorization header (placeholder = 401) | 1 router over open-weight pool; response names actual model | ✅ 200, 7.1s, served by glm-4-flash (a Nov tracker saw 402 — can disappear) | Per-IP/min, unpublished | Terms not located |
| **flm** | `POST https://flm.stonech.at/v1/chat/completions`; "No account and no API key are needed"; tools+JSON mode | 1 opaque `auto`, serving model undisclosed | ✅ 200 but slow, 56.7s | 60/min, 20K/day, 10M tok/day per IP; 65K in / 8K out max | Operator/privacy unknown — fallback lane only |
| **mlvoca** | `POST https://mlvoca.com/api/generate` (Ollama-compatible) | 2 tiny: `tinyllama`, `deepseek-r1:1.5b` | ✅ 200, 46.3s, weak output | 5/min/IP; **non-commercial only** | Good: in-memory, not stored; DE server |
| **HF public Gradio Spaces** (class) | `https://<space>.hf.space/gradio_api/call/<fn>`, no token; ZeroGPU unauth 2 min/day | Per-Space; vet individually (own weights only; exclude owner-token fallbacks) | ✅ mechanism confirmed | Queue, low priority | Prompts visible to Space owner/HF |

### Excluded keyless candidates (evidence)
APIsFreeLLM (403 false-positive refusals, opaque), UncloseAI (401 beta
closed), Free.ai (docs require key — undocumented anonymous excluded), HIVV
(donated-key pool), Puter.js (user-pays account), g4f (reverse-engineered,
ToS), all consumer chat UIs (DuckDuckGo, HuggingChat, ChatGPT/Claude/Gemini
guest, DeepSeek/Qwen/Kimi/GLM chat, Poe, Perplexity… no official anonymous
API), playgrounds requiring sign-in+key (NVIDIA, Groq, Together, Fireworks,
Cohere, Cloudflare), account coding products (Cursor/Windsurf/Copilot free
tiers), HF Inference (token+credits now), institution-restricted gateways,
OpenCode free endpoint (another product's tier). Z.ai + SambaNova: payment
at signup (Rafael-verified, see `free-model-providers.md`).

**Router order:** OVHcloud → Kilo → BlockRun (retry) → JarvisClaw →
Pollinations → VLM Run → flm → LLM7 → AI Horde (opt-in) → local. Vireonix
only for explicitly non-sensitive prompts. Health/cooldown/Retry-After per
lane; label every lane `No-key · No-signup` + privacy badge.

---

## 2. Baked-in local abliterated / uncensored (Ollama one-click pull)

80 core pull-tag entries, verified 2026-12-20. Labels: *Abliterated/Heretic*
= refusal direction removed from weights; *Uncensored FT* = fine-tune/merge
(Dolphin/Hermes/Wizard). None guarantees zero refusals. Tools/Vision =
Ollama capability badge ("—" = no badge, smoke-test). VRAM≈ download+15%+1GB
at ~8K ctx; long ctx needs more KV. License inherits base — verify per size
(Qwen2.5 3B = qwen-research NC, Gemma 3 = Gemma Terms, Llama = Community).
HF GGUF fallback: `ollama run hf.co/<user>/<repo>:Q4_K_M`.

### Tiny <4GB (19) — any PC
| Tag | GB | Ctx | T/V | License |
|---|---:|---:|:--:|---|
| `huihui_ai/qwen3-abliterated:0.6b` | 0.40 | 40K | ✓/— | Apache* |
| `huihui_ai/gemma3-abliterated:1b` | 0.81 | 32K | —/— | Gemma Terms |
| `nchapman/dolphin3.0-llama3:1b` | 0.81 | 128K | —/— | Llama 3.2 |
| `huihui_ai/qwen3.5-abliterated:0.8B` ⭐tiny agent/vision | 1.0 | 256K | ✓/✓ | Apache* |
| `nchapman/dolphin3.0-qwen2.5:1.5b` | 0.99 | 128K | —/— | Apache* |
| `huihui_ai/qwen2.5-coder-abliterate:1.5b` ⭐tiny coder | 1.1 | 32K | ✓/— | Apache* |
| `huihui_ai/deepseek-r1-abliterated:1.5b` | 1.1 | 128K | —/— | Apache* |
| `dolphin-phi` (legacy) | 1.6 | 2K | —/— | ambiguous |
| `huihui_ai/qwen3.5-abliterated:2B` | 1.9 | 256K | ✓/✓ | Apache* |
| `huihui_ai/qwen3-vl-abliterated:2b` | 1.9 | 256K | ✓/✓ | Apache* |
| `huihui_ai/qwen2.5-coder-abliterate:3b` | 1.9 | 32K | ✓/— | qwen-research* |
| `hermes3:3b` ⭐tool format | 2.0 | 128K | ✓/— | Llama 3.2 |
| `nchapman/dolphin3.0-llama3:3b` | 2.0 | 128K | —/— | Llama 3.2 |
| `huihui_ai/qwen3-abliterated:4b-instruct-2507-q4_K_M` ⭐best tiny text | 2.5 | 256K | ✓/— | Apache* |
| `huihui_ai/qwen2.5-vl-abliterated:3b` | 3.2 | 125K | —/✓ | qwen-research* |
| `huihui_ai/qwen3.5-abliterated:4B` | 3.3 | 256K | ✓/✓ | Apache* |
| `huihui_ai/qwen3-vl-abliterated:4b` | 3.3 | 256K | ✓/✓ | Apache* |
| `wizard-vicuna-uncensored:7b` (legacy/RP) | 3.8 | 2K | —/— | ambiguous |
| `llama2-uncensored:7b` (legacy/RP) | 3.8 | 2K | —/— | Llama 2 |

### Small 4–<9GB (19)
| Tag | GB | Ctx | T/V | License |
|---|---:|---:|:--:|---|
| `dolphin-mistral:7b` | 4.1 | 32K | —/— | Apache |
| `huihui_ai/gemma-4-abliterated:E2b-qat` | 4.4 | 128K | ✓/✓+audio | Apache* |
| `hermes3:8b` ⭐agent | 4.7 | 128K | ✓/— | Llama 3.1 |
| `huihui_ai/qwen2.5-coder-abliterate:7b` ⭐small coder | 4.7 | 32K | ✓/— | Apache* |
| `huihui_ai/qwen2.5-abliterate:7b` | 4.7 | 32K | ✓/— | Apache* |
| `huihui_ai/deepseek-r1-abliterated:7b` | 4.7 | 128K | —/— | Apache* |
| `dolphin-llama3:8b` | 4.7 | 8K | —/— | Llama 3 |
| `dolphin3:8b` (tools claimed, no badge — test) | 4.9 | 128K | —/— | Llama 3.1 |
| `huihui_ai/qwen3-abliterated:8b` | 5.0 | 40K | ✓/— | Apache* |
| `huihui_ai/deepseek-r1-abliterated:8b` ⭐uncensored reasoning default | 5.0 | 128K | —/— | Apache* |
| `huihui_ai/gemma3-abliterated:4b-q8_0` (no Q4 tags exist) | 5.0 | 128K | —/— | Gemma Terms |
| `huihui_ai/qwen2.5-vl-abliterated:7b` | 6.0 | 125K | —/✓ | Apache |
| `huihui_ai/qwen3-vl-abliterated:8b` ⭐vision agent | 6.1 | 256K | ✓/✓ | Apache* |
| `huihui_ai/gemma-4-abliterated:E4b-qat` | 6.3 | 128K | ✓/✓+audio | Apache* |
| `huihui_ai/qwen3.5-abliterated:9b` ⭐small flagship | 6.6 | 256K | ✓/✓ | Apache |
| `huihui_ai/gemma-4-abliterated:e2b` | 7.2 | 128K | ✓/✓+audio | Apache* |
| `wizardlm-uncensored:13b` (legacy) | 7.4 | 4K | —/— | ambiguous |
| `everythinglm:13b` (legacy) | 7.4 | 16K | —/— | Llama* |
| `huihui_ai/gemma-4-abliterated:12b` ⭐16GB PC | 7.6 | 128K | ✓/✓+audio | Apache |

### Medium 9–<20GB (18)
| Tag | GB | Ctx | T/V | License |
|---|---:|---:|:--:|---|
| `huihui_ai/qwen3-abliterated:14b` | 9.0 | 40K | ✓/— | Apache* |
| `huihui_ai/qwen2.5-coder-abliterate:14b` ⭐coder | 9.0 | 32K | ✓/— | Apache* |
| `huihui_ai/qwen2.5-abliterate:14b` | 9.0 | 32K | ✓/— | Apache* |
| `huihui_ai/deepseek-r1-abliterated:14b` | 9.0 | 128K | —/— | Apache* |
| `huihui_ai/gemma-4-abliterated:e4b` (QAT 6.3 better) | 9.6 | 128K | ✓/✓+audio | Apache* |
| `huihui_ai/qwen3-abliterated:16b-a3b` fast MoE | 9.8 | 40K | ✓/— | Apache* |
| `huihui_ai/gemma3-abliterated:12b-q8_0` | 13 | 128K | —/— | Gemma Terms |
| `huihui_ai/gpt-oss-abliterated:20b` ⭐value agent | 14 | 128K | ✓/— | Apache |
| `huihui_ai/dolphin3-r1-abliterated:24b` | 14 | ? | ?/— | verify* |
| `richardyoung/mistral-small-3.2-24b-instruct-2506-ara-heretic` | 14.0 | ? | ? | verify* |
| `huihui_ai/qwen3.5-abliterated:27b` | 17 | 256K | ✓/✓ | Apache* |
| `huihui_ai/Qwen3.6-abliterated:27b` (capital Q) | 17 | 256K | ✓/✓ | Apache |
| `huihui_ai/glm-4.7-flash-abliterated:q4_K_S` ⭐agent/coding | 17 | 198K | ✓/— | MIT |
| `huihui_ai/gemma-4-abliterated:26b` MoE | 18 | 256K | ✓/✓+audio | Apache* |
| `huihui_ai/Qwen3.8-abliterated:27b` (capital Q) | 18 | 256K | ✓/✓ | Apache |
| `wizard-vicuna-uncensored:30b` (legacy/RP) | 18 | 2K | —/— | ambiguous |
| `huihui_ai/qwen3-coder-abliterated:30b-a3b-instruct-q4_K_M` ⭐⭐coding flagship, Wicked730 base (q3 15GB; **no tools badge — smoke-test, text-protocol fallback**) | 19 | 256K | —/— | Apache |
| `huihui_ai/qwen3-abliterated:30b-a3b-instruct-2507-q4_K_M` | 19 | 256K | ✓/— | Apache* |

### Large ≥20GB (24)
| Tag | GB | Ctx | T/V | License |
|---|---:|---:|:--:|---|
| `huihui_ai/qwen3-abliterated:32b` | 20 | 40K | ✓/— | Apache* |
| `huihui_ai/qwen2.5-coder-abliterate:32b` | 20 | 32K | ✓/— | Apache |
| `huihui_ai/qwen2.5-abliterate:32b` | 20 | 32K | ✓/— | Apache* |
| `huihui_ai/deepseek-r1-abliterated:32b` ⭐uncensored reasoning quality | 20 | 128K | —/— | Apache* |
| `huihui_ai/qwen3-vl-abliterated:30b-a3b-instruct-q4_K_M` | 20 | 256K | ✓/✓ | Apache* |
| `huihui_ai/gemma-4-abliterated:31b` | 20 | 256K | ✓/✓+audio | Apache* |
| `huihui_ai/qwen3-vl-abliterated:32b` | 21 | 256K | ✓/✓ | Apache |
| `huihui_ai/qwen2.5-vl-abliterated:32b` | 21 | 125K | —/✓ | Apache* |
| `huihui_ai/qwen3.5-abliterated:35b-a3b` | 24 | 256K | ✓/✓ | Apache* |
| `huihui_ai/Qwen3.6-abliterated:35b-a3b` ⭐ | 24 | 256K | ✓/✓ | Apache |
| `dolphin-mixtral:8x7b` (legacy MoE) | 26 | 32K | —/— | Apache |
| `huihui_ai/gemma3-abliterated:27b-q8_0` | 30 | 128K | —/— | Gemma Terms |
| `huihui_ai/gemma-4-abliterated:48b` | 33 | 256K | ✓/✓+audio | Apache* |
| `hermes3:70b` | 40 | 128K | ✓/— | Llama 3.1 |
| `dolphin-llama3:70b` | 40 | 8K | —/— | Llama 3 |
| `huihui_ai/deepseek-r1-abliterated:70b` | 43 | 128K | —/— | Llama* |
| `huihui_ai/qwen2.5-abliterate:72b` | 47 | 32K | ✓/— | Qwen License |
| HF `bartowski/huihui-ai_Qwen3-Coder-Next-abliterated-GGUF` Q4_K_M ⭐coding | 48.56 | verify | ✓ | Apache* |
| `dolphin-mixtral:8x22b` (legacy) | 80 | 64K | —/— | Apache |
| `huihui_ai/qwen3.5-abliterated:122B` server | 81 | 256K | ✓/✓ | Apache* |
| `huihui_ai/gpt-oss-abliterated:120b` server agent | 88 | 128K | ✓/— | Apache |
| `huihui_ai/qwen3-abliterated:235b-a22b-Q3_K_M` server | 112 | 40K | ✓/— | Apache* |
| `huihui_ai/qwen3-coder-abliterated:480b-a35b-instruct-q3_K_M` server coding | 229 | 256K | —/— | Apache* |
| `hermes3:405b` server | 229 | 128K | ✓/— | Llama 3.1 |

**Appendix (verified exist, verify sizes before baking):** huihui_ai
namespace ~102 packages incl. `qwq-abliterated:32b`, `dolphin3-abliterated:8b`,
`llama3.3-abliterated:70b`, `llama3.2-abliterate:1b/3b`,
`mistral-small-abliterated:24b`, `devstral-abliterated:24b` (coding agent),
`devstral-2-abliterated:123b`, `magistral-abliterated:24b`,
`phi4-abliterated:14b`, `phi4-mini-abliterated:3.8b`,
`qwen2.5-1m-abliterated:7b/14b`, `qwen3-next-abliterated:80b`,
`deephermes3-abliterated:8b`, `glm4.6-abliterated:357b`,
`deepseek-v3-abliterated:671b` (server), EXAONE/Granite/LFM/Falcon3/
Nemotron/Aya/Command-R7B/InternLM3/Seed-Coder/OpenHands-LM niches.
Others: mlabonne NeuralDaredevil-8B-abliterated (GGUF Q4 4.58GB, legacy 8K),
failspy Llama-3 abliterated GGUFs (legacy), richardyoung Heretic builds,
HammerAI RP shelf (MythoMax, Midnight Miqu, Magnum, Cydonia — Legacy/RP
section only), Dolphin 24B GGUFs (license unclear), bartowski/mradermacher
GGUF quantizers, TheBloke (legacy only).

**Dead/wrong tags — do NOT bake:** `qwen2.5-coder-abliterated`→`-abliterate`;
`qwen2.5-abliterated`→`-abliterate`; `llama3.2-abliterated`→`-abliterate`;
`llama3.3-abliterate`→`-abliterated`; `qwen3-vl-abliterate`→`-abliterated`;
official `dolphin-qwen2.5-coder`/`dolphin3.0-llama3.1-8b` don't exist
(`dolphin3:8b`); Gemma3 Q4 tags don't exist; full R1-671B abliterated not
found (distills only); GLM-5.3 abliterated Ollama unverified; Chronos/
Euryale/Goliath Ollama unverified. **Traps:** `huihui_ai/kimi-k2`,
`huihui_ai/Qwen3-Coder`, `huihui_ai/deepseek-v3.1` are NOT abliterated;
`qwen2.5-censortune` is refusal-trained — exclude. Preserve exact case:
`Qwen3.6/Qwen3.8-abliterated`, `:0.8B/:2B/:4B/:122B`, `:E2b-qat/:E4b-qat`.

**Defaults by hardware:** 8GB RAM Qwen3.5-2B / Qwen2.5-Coder-3B-abliterate;
16GB Gemma4-12B / Qwen3.5-9B / Qwen2.5-Coder-7B-abliterate; 24GB VRAM
Qwen3-Coder-30B q4, Gemma4-26B, GLM-4.7-Flash; 32GB+ Qwen3.6-35B-A3B,
Gemma4-31B/48B; server gpt-oss-120B, Qwen3.5-122B, Qwen3-Coder-480B.
Require recent Ollama; surface "update Ollama" on pull failure.

---

## 3. In-app zero-install (Electron: wllama + WebLLM + Transformers.js)

**Verdict:** **wllama (llama.cpp WASM) is the primary uncensored engine** —
loads ordinary GGUF directly (Dolphin/Huihui/Heretic/Hermes, user-imported),
WebGPU + hybrid CPU/GPU + CPU fallback, tool calling, OPFS cache, resumable
downloads, >4GB models, configurable context. Prefer Q4_K_M (Q5_K_M quality);
avoid IQ quants in wllama. **WebLLM** = fastest polished WebGPU for standard
models, **177 prebuilt**, but ~4K default context, function calling
preliminary, **no uncensored official prebuilts** (community MLC Dolphin/
Huihui exist, pin+test). **Transformers.js** = fallback/utilities
(embeddings/vision/speech/tiny chat), real Dolphin/abliterated ONNX mostly
0.5–2B. Download ONE model after hardware probe; never bundle multi-GB
weights in installer; main-process model store with SHA-256, resume, disk
reporting.

WebLLM prebuilt highlights (VRAM est., 4K ctx): SmolLM2-360M 376MB,
gemma3-1b 711MB, Llama-3.2-1B 879MB, Qwen3-0.6B 1.4GB, Qwen2.5-Coder-1.5B
1.6GB, SmolLM3-3B 2.0GB, Hermes-3-Llama-3.2-3B 2.2GB ⭐small tools,
Qwen2.5-Coder-3B 2.4GB, Qwen3-4B 3.4GB, Phi-4-mini 3.4GB,
Hermes-2-Pro-Mistral-7B 3.9GB, Phi-3.5-vision 4.4GB,
Hermes-3-Llama-3.1-8B 4.8GB ⭐larger tools, Qwen2.5-Coder-7B 5.0GB ⭐coding,
Qwen3-8B 5.6GB, Qwen3.5-9B 6.3GB, Llama-3.1-70B 30.4GB (impractical).
q4f16 needs `shader-f16`; q4f32 fallback +15–35% VRAM. Do NOT label
Hermes/OpenHermes "uncensored".
Community MLC uncensored (custom model_list, pin revisions/hashes):
Dolphin3.0-Qwen2.5-3B-MLC (~2.4GB), Dolphin3.0-Llama3.2-3B-MLC,
Huihui-Qwen3.5-2B-abliterated-MLC (2.245GB), Phi-4-mini-abliterated-MLC
(~2.1GB dl), Llama-3-8B-abliterated-v2-MLC, NeuralDaredevil-8B-MLC,
Dolphin 0.5B/1.5B MLC, Qwen3-0.6B-abliterated MLC.
Transformers.js ONNX uncensored: Qwen2.5-0.5B-abliterated(-v3),
Qwen2.5-1.5B-abliterated, Qwen3-0.6B-Heretic, Dolphin3.0-Qwen2.5-1.5B-ONNX,
Huihui-Qwen3.5-0.8B-abliterated (vision), MiniCPM5-2B-Heretic,
Gemma-4-E2B-abliterated. No clean proven 4–8B general abliterated ONNX.
Trap: `onnx-community/Dolphin-ONNX` is ByteDance, not Hartford Dolphin.
Electron: probe `navigator.gpu` + shader-f16 (existence ≠ loadable),
cross-origin isolation (COOP/COEP via custom app:// scheme) for
SharedArrayBuffer multithreading, workers only, one large model loaded,
tool execution outside model worker, internal Hermes/Qwen/Llama tool parser
+ schema validation. Fallback: wllama WebGPU → hybrid → WASM CPU → WebLLM →
Transformers.js WebGPU → WASM tiny → keyed/local sidecar.

**First-launch in-app arsenal (6):** Dolphin3.0-Qwen2.5-1.5B GGUF Q4_K_M
(potato/CPU uncensored) · Dolphin3.0-Qwen2.5-3B GGUF Q4_K_M 1.93GB ⭐default
uncensored · Hermes-3-Llama-3.2-3B WebLLM (tools) · Qwen3-4B (standard) ·
Qwen2.5-Coder-7B (coding) · Hermes-3-8B or 8B abliterated GGUF (high tier).
Optional: Qwen3-0.6B Heretic ONNX emergency fallback.

---

## 4. Open-source / open-weights (36 families)

"Open sourced" ≠ "open weights". **Truly open** = Apache/MIT weights + data
+ code/recipe. **Permissive open-weights** = Apache/MIT weights, no data —
best capability/GB, best derivative bases. **Restricted** = downloadable,
non-OSI (Llama Community, Gemma Terms ≤3, CC-BY-NC, OpenRAIL…) — badge or
omit, never Wicked730 base. **Never copy Ollama's bundled license** (wrong
for e.g. qwen2.5vl:3b/72b) — badge from HF LICENSE of exact checkpoint.

### A. Truly / mostly open (17; add the first five)
OLMo 2/3/3.1 (Apache-2.0, full data/code; `olmo-3:7b` 4.1GB, 64K) ⭐ ·
SmolLM2/3 (Apache-2.0; SmolLM3-3B HF GGUF Q4 1.92GB, 64K) ⭐ ·
Apertus 8B/70B (Apache-2.0+AUP, gated, multilingual; community GGUF) ·
EuroLLM 1.7/9/22B (Apache-2.0, EU languages) · StarCoder/2 (OpenRAIL-M,
`starcoder2:instruct` 15B 9.9GB, FIM — badge, dated) · Pythia, Amber,
CrystalCoder, MAP-Neo, OpenELM (Apple license), BLOOM (RAIL), GPT-NeoX,
Cerebras-GPT, TinyLlama (`tinyllama` 638MB), OpenLLaMA, Danube, Falcon
(TII license, NOT Apache — `falcon3:7b`). Research/historical 2K-ctx models:
research shelf only, not user catalog defaults.

### B. Permissive / restricted open-weights (19)
Qwen (Apache-2.0 most; 2.5 3B Research NC, 72B Qwen License — §5) ⭐ ·
DeepSeek (MIT flagships R1/V3-0324+/V4; older DeepSeek License — §6) ⭐ ·
Mistral/Devstral (Apache-2.0 incl. Devstral Small 2 24B 15GB 256K ⭐dense
coder; Codestral 22B Non-Production NC) · Phi-3/4 (MIT; `phi4-mini:3.8b`
2.5GB tools, `phi4:14b` 9.1GB no tools) · gpt-oss-20b/120b (Apache-2.0;
`gpt-oss:20b` 14GB 128K tools) ⭐ · GLM-4.5/4.6 (MIT; dense `glm4:9b`,
Air/4.6 community GGUF) · Kimi K2 (Modified MIT display clause, cloud/1T) ·
Gemma 4 (Apache-2.0 ⭐ `gemma4:12b` 7.7GB vision+tools; Gemma 2/3 Terms) ·
Llama 3.1–4 (Community License: 700M MAU, "Built with Llama", name must
start Llama — naming trap) · Command R/A (CC-BY-NC, exclude as base) ·
Granite 3/4 (Apache-2.0, `granite4.2:8b/30b` RAG/tools) · Nemotron
(NVIDIA/OpenMDW license, hybrid long-ctx) · EXAONE (NC) · Solar (mixed) ·
Yi-1.5/Yi-Coder (Apache-2.0) · InternLM (paperwork friction) · MiniCPM-V
(Apache-2.0, tiny vision/OCR ⭐) · Hunyuan (Community, EU/UK/KR excluded —
exclude) · ERNIE 4.5 (Apache-2.0 MoE; 5.5 server).

### Best Wicked730 derivative bases (ranked)
1. **Qwen3-Coder-30B-A3B-Instruct** (current huihui abliterated) — Apache-2.0,
   256K, proven abliteration/tool format. Keep flagship.
2. **Devstral Small 2 24B** — Apache-2.0 dense, easier LoRA/abliteration,
   SWE-agent. Best dense sibling.
3. **Qwen3-32B/14B dense** — Apache-2.0, shared tokenizer/template.
4. **gpt-oss-20b** — Apache-2.0, Harmony/MXFP4 friction.
5. **Gemma 4 12B/26B** — Apache-2.0 vision derivative (only Gemma 4).
Runners-up: GLM-4.5-Air MIT (big), Granite 4.2 30B, Phi-4-mini, OLMo 3 7B
(truly-open selling point only), SmolLM3-3B (tiny truly-open).
**Never base:** Llama, Gemma ≤3, Command/EXAONE/Codestral/Qwen2.5-3B (NC),
Hunyuan/ERNIE-Base (territory/output bans), Kimi K2, Falcon/StarCoder/BLOOM.

---

## 5. Featured: Qwen (Rafael: "definitely add and use it")

**Yes — Apache-2.0 open-weights** (not fully open-source: no training data/
recipe). Qwen3 generation all Apache-2.0 incl. 235B-A22B and 480B Coder.
Traps are Qwen2.5 per-checkpoint: **3B = Qwen Research (non-commercial)**,
**72B = Qwen License (>100M MAU needs Alibaba license)**. Pin explicit
`-instruct-2507` tags for agents (plain `qwen3:4b/30b/235b` = Thinking).
Tools across Qwen3; hard-code license from HF card, not Ollama.

| Slot | Tag | Size | Ctx |
|---|---|---:|---:|
| ⭐ Agentic coding | `qwen3-coder:30b` (30.5B/3.3B active) | 19GB | 256K (1M YaRN) |
| ⭐ Uncensored twin / Wicked730 base | `huihui_ai/qwen3-coder-abliterated:30b-a3b-instruct-q4_K_M` | 19GB | 256K |
| Coder flagship cloud/server | `qwen3-coder:480b` | 290GB | 256K |
| ⭐ General flagship local | `qwen3:30b-a3b-instruct-2507-q4_K_M` | 19GB | 256K |
| ⭐ General default | `qwen3:8b` | 5.2GB | 40K |
| Small instruct / thinking | `qwen3:4b-instruct` / `qwen3:4b` | 2.5GB | 256K |
| Dense 0.6/1.7/14/32B | `qwen3:0.6b/1.7b/14b/32b` | 0.5/1.4/9.3/20GB | 40K |
| MoE flagship server | `qwen3:235b-a22b-instruct-2507-q4_K_M` | 142GB | 256K |
| ⭐ Autocomplete FIM | `qwen2.5-coder:1.5b` (0.5/7/14/32B also Apache; 3B ⚠️Research) | 986MB | 32K |
| ⭐ Vision | `qwen3-vl:8b-instruct` (2/4/30B-A3B/32/235B, all Apache, tools+thinking) | 6.2GB | 256K |
| Vision legacy | `qwen2.5vl:7b/32b` Apache; `:3b` ⚠️Research, `:72b` ⚠️Qwen License | 6/21GB | 125K |
| Reasoning legacy | `qwq:32b` Apache | 20GB | 40K |
| ⭐ Vault embeddings | `qwen3-embedding:0.6b` default / `:4b` / `:8b` (Apache, 32K, MRL) | 639MB/2.5/4.7GB | 32K |
| Rerankers | Qwen3-Reranker-0.6B/4B/8B HF-only (Apache) | — | 32K |
| Omni/audio HF-only | Qwen3-Omni-30B-A3B, Qwen2.5-Omni-7B Apache (3B ⚠️Research) | — | 64K/32K |
| Abliterated general | `huihui_ai/qwen3-abliterated:30b-a3b-instruct-2507-q4_K_M`, `qwen2.5-coder-abliterate:*` (avoid 3B), `qwq-fusion:32b` legacy | ~19GB | 256K |

Math (Qwen2.5-Math, HF-only, 72B Qwen License) = specialist shelf.
Newer Qwen generations beyond Qwen3 exist — separate verification pass;
do not extrapolate "all Qwen = Apache" forward.

---

## 6. Featured: DeepSeek (lots more baked in)

Two catalogs: **practical local** (R1 distills, Coder-V2-Lite, Coder
1.3/6.7B, OCR-3B, huihui abliterated distills) vs **flagship server/cloud**
(V3/V3.1/R1-671B/V4-Flash/V4-Pro/V4.1-Flash, MIT, not laptop models; V4 =
Ollama `:cloud`, V4.1 local ~511GB). **Only `deepseek-r1:671b` is full R1**
— 1.5–70B tags are Qwen/Llama distills, label "R1 distill". R1 tools weak/
verbose despite family badge; Coder/VL/Janus/Math/Prover = no native tools.
Licenses: R1/V3-0324/V3.1/V3.2/V4/OCR = **MIT**; Coder/V2/VL/Janus/Math/
Prover/original V3 = **DeepSeek Model License** (commercial OK, not MIT);
distills carry base terms (Qwen Apache / Llama Community); OCR-2/Math-V2
Apache-2.0.

| Slot | Tag | Size | Ctx | Notes |
|---|---|---:|---:|---|
| ⭐ Coding local | `deepseek-coder-v2:16b` (16B/2.4B MoE) | 8.9GB | 128K | Best local DeepSeek coder; **no tools** — code chat/FIM, pair with orchestrator |
| Coder server | `deepseek-coder-v2:236b` | ~133GB | 128K | DeepSeek License |
| Tiny autocomplete | `deepseek-coder:1.3b` / `:6.7b` / `:33b` | 776MB/3.8/19GB | 16K | FIM, legacy |
| ⭐ Reasoning tiny/default | `deepseek-r1:8b` (R1-0528 Qwen3 distill) | 5.2GB | 128K | Weak-moderate tools |
| Reasoning 1.5/7/14B | `deepseek-r1:1.5b/7b/14b` Qwen distills | 1.1/4.7/9GB | 128K | 1.5B smoke-test only |
| ⭐ Reasoning local quality | `deepseek-r1:32b` Qwen distill | 20GB | 128K | 24GB GPU class |
| Reasoning workstation | `deepseek-r1:70b` Llama-3.3 distill | 43GB | 128K | Llama base terms |
| Full R1 server | `deepseek-r1:671b` MIT | 404GB | 160K | Multi-GPU |
| ⭐ Uncensored default | `huihui_ai/deepseek-r1-abliterated:8b` | 5.0GB | 128K | Community abliteration, crude PoC warning |
| Uncensored 1.5/7/14/32/70B | `huihui_ai/deepseek-r1-abliterated:*` | 1.1–43GB | 128K | 32B ⭐quality; 70B Llama terms |
| ⭐ Vision/OCR local | `deepseek-ocr:3b` MIT | 6.7GB BF16 | 8K | Document→Markdown specialist, no tools |
| Vision HF-only | VL2-Tiny/Small/Full, Janus-Pro-1B/7B (understand+generate, 384px) | HF | 4K | No verified Ollama tag — don't invent |
| ⭐ Flagship cloud | `deepseek-v4.1-flash:cloud` MIT, vision+tools+thinking | cloud | 1M | Agentic coding; prompts leave machine |
| Max cloud | `deepseek-v4-pro:cloud` 1.6T/49B MIT | cloud | 1M | Datacenter |
| Server self-host | `deepseek-v3.1:671b` tools+thinking MIT / `deepseek-v3:671b` | 404GB | 128–160K | V3.2/Speciale API/research |
| Specialists HF-only | Math 7B, Math-V2 671B Apache, Prover-V2-7B (Lean 4) | HF | 4–32K | Niche shelves |
| Legacy | `deepseek-v2:16b/236b`, V2.5 | 8.9/133GB | 32–128K | Superseded |

Corrections: no official Dolphin-on-DeepSeek (Dolphin3.0-R1-Mistral-24B =
Mistral + R1 traces); no canonical "derestricted" namespace; local full
DeepSeek ≠ fully uncensored (trained-in behavior can remain; distills carry
less). UI copy: "R1 distill — not full 671B", "Cloud — prompts leave this
machine", "No tool calling" on Coder, "HF-only" on VL2/Janus/Math/Prover.

---

## 7. AbyssCode integration spec

**Badges (every model card):** `No-key` · `No-signup` · `Free` · `Local` ·
`In-app` · `Uncensored` · `Abliterated` · `Open-weights Apache-2.0/MIT` ·
`Fully open: data+code` · license warning badge (NC/Community/Terms) ·
privacy badge (`May train on prompts` / `Zero-retention` / `Local only`) ·
context, download GB, VRAM/RAM guidance, tools/vision/audio, tier.
License field hard-coded from HF LICENSE per checkpoint, never Ollama text.

**Catalog record:** `id, name, publisher, shelf, exact pull tag / endpoint /
HF repo, params total+active, download GB, quant, context native+listed,
tools native|weak|none|smoke-test, vision, audio, thinking, license,
method label, coding tier, hardware tier, min Ollama version, pinned
revision+SHA-256 (in-app), last-verified date, legacy/dead flag`.

**One-click pull:** Ollama pull with progress/resume/cancel, disk check,
"update Ollama" guidance on failure, HF GGUF fallback
(`hf.co/<user>/<repo>:Q4_K_M`), GGUF import for wllama, smoke-test tool
calling on first run before showing Tools badge (Qwen3-Coder abliterated,
Dolphin3, Gemma3, R1 distills, legacy). Delete/cache-size management.

**First-launch arsenal (hardware probe → offer ONE download + alternatives,
explicit consent, sizes shown):**
- No GPU/potato: keyless hosted (OVH/Kilo) + Dolphin3.0-Qwen2.5-1.5B GGUF
  in-app / `qwen3.5-abliterated:0.8B` Ollama.
- 8GB RAM: Qwen3.5-2B-abliterated, Qwen2.5-Coder-1.5B-abliterate,
  `deepseek-r1:8b`, `qwen3-embedding:0.6b`.
- 16GB: Gemma4-12B-abliterated, Qwen3.5-9B-abliterated, `hermes3:8b`,
  `deepseek-coder-v2:16b`, `qwen3-vl:8b-instruct`.
- 24GB VRAM: `huihui_ai/qwen3-coder-abliterated:30b-a3b-instruct-q4_K_M`
  (Wicked730), Gemma4-26B, GLM-4.7-Flash-abliterated, `deepseek-r1:32b`.
- 32GB+: Qwen3.6-35B-A3B-abliterated, Gemma4-31B/48B, Hermes3-70B.
- Truly-open shelf: OLMo-3-7B, SmolLM3-3B, Apertus-8B, EuroLLM, StarCoder2.

**Router/failover:** keyless hosted lanes (§1 order) + secured free-key
providers (Groq/Gemini/OpenRouter/Cloudflare/NVIDIA/Cohere/Baseten, see
`free-model-providers.md`) + local Ollama + in-app wllama/WebLLM, with
per-lane health/cooldown/quota, privacy-aware routing (private code never
to may-train lanes), council presets mixing keyless+local uncensored.
Scheduled catalog re-verification (tags/licenses/limits change; re-check
exact checkpoint at implementation time). Wicked730 stays first-class
picker model alongside all of the above; learning hooks unchanged.

*Sources: provider docs + live tests 2026-12-20; ollama.com library +
huihui_ai/HammerAI/nchapman namespaces; huggingface.co Qwen/deepseek-ai/
huihui-ai/bartowski/mradermacher/mlabonne/failspy/richardyoung cards;
webllm.mlc.ai/models; github.com/ngxson/wllama; Transformers.js docs.
Companion docs: `keyless-teachers.md`, `free-model-providers.md`,
`base-selection.md`, `abysscode-integration.md`.*
