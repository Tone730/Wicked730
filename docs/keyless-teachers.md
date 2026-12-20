# Keyless / free teacher APIs — research + live verification (2026-12-20)

Goal (Rafael): a keyless free API Wicked730 can connect to so it constantly
learns and grows on its own, automatically. Registry: `learning/teachers.json`.
Daemon: `learning/autonomous/daemon.py`.

## Verified keyless teachers (live-tested 2026-12-20, honest UA, 1 request each)

| Teacher | Keyless? | Live result | Documented limit | Verdict |
|---|---|---|---|---|
| **OVHcloud AI Endpoints** | Yes, anonymous | `Qwen3.8-27B` HTTP 200 in 29.3s (262K ctx, correct answer); `gpt-oss-20b` HTTP 200 in 1.0s; `/models` lists 33 models (Qwen3.5-397B, DeepSeek-V4.1-Flash 1M ctx, Llama-3.3-70B, Mistral-Small-24B, gemma-4, gpt-oss-120b, embeddings, Whisper, TTS…) | 2 req/min per IP **per model** anonymous; 400/min per project+model with key + payment method. EU-hosted; docs say data not stored/shared in use | **Primary teacher.** Model rotation within the per-model limit gives a deep bench of strong teachers. Treat anonymous as a trial route: respect limits, health-check, expect change |
| **Pollinations Classic** | Yes | `/models` HTTP 200 (1 anonymous model: `openai-fast`); chat HTTP 400 `Invalid model or alias "openai/gpt-6-luna:classic"` (GET + POST, spaced correctly); HTTP 402 + `Retry-After` when <45s apart | 1 reply/45s per IP, 100/day, prompt ≤16k chars, reply ≤1500 tokens; legacy API, deprecation planned | Fallback only — currently broken upstream for chat. Router health-checks and cools down |
| **LLM7.io** | Claimed | `/models` HTTP 200; `codestral-latest` HTTP 400 model_unavailable; `gpt-oss:20b` HTTP 429 `quota_exceeded`, `retry_after=11473s` on first keyless chat | No free limit published (limits page 404 since Nov 2026); published model is pay-as-you-go | Last-resort only, long backoff. Do not depend on it |
| **AI Horde** | Yes, anonymous key `0000000000` (officially documented) | Heartbeat HTTP 200; text model pool live and dynamic | No quota; priority queue, anonymous = lowest priority, may be restricted under load | Optional slow background teacher, **disabled by default**. Prompts run on volunteer hardware — synthetic/public questions only |

## Free-tier backups (key required, clearly labeled)

Groq, Cerebras, OpenRouter `:free`, Google AI Studio, Scaleway (1M-token
trial, card/billing), Pollinations key. Router uses them only when the env
var in `teachers.json` is present. Privacy notes per provider are in the
registry (e.g. Google free-tier content may improve products; OpenRouter
free routes may train unless opted out; Groq retains little by default).

## Excluded, with evidence

- **Hugging Face Inference** — no free inference tier anymore (free accounts
  get no Inference Providers credits); anonymous router call verified
  HTTP 401 on 2026-12-20. Hub downloads still free.
- **ApiFreeLLM** — directory only; its own API/keys discontinued
  (terms updated 2026-12-14).
- **DuckDuckGo AI Chat** — no official public API; scraping the consumer
  chat would break terms. Skipped.
- **OpenCode free models** — only work inside OpenCode; using that endpoint
  elsewhere abuses another product's free tier. Skipped.

## How the daemon uses them

Fallback chain: OVH anonymous → Pollinations → LLM7 → free-tier keys (if
present) → AI Horde (opt-in) → local Ollama self-study. Per-model spacing,
daily budgets, cache (never pay twice for the same question), Retry-After
backoff, health cooldowns, quota tracking in `state/state.json`.

Legitimacy rules: documented limits only; rotation is across
providers/models **within** published per-model limits; no identity/IP
evasion, no shared/leaked keys, no unofficial endpoints. If a provider
changes terms, remove it from `teachers.json` — the daemon degrades to the
next teacher, then to local self-study. Wicked730 keeps learning either way.

## Privacy guarantees

- Only synthetic curriculum questions leave the machine by default.
- Privacy filter blocks secrets/emails/cards/personal patterns before send.
- Chats, vault, code, pictures: **never** sent to free teachers by default
  (`allow_personal_data_to_teachers: false`); those learn locally via
  shadow learning / vision sidecar (rounds 2–3).
- AI Horde prompts are readable by volunteers — synthetic only, opt-in.
