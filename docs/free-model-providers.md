# Free Model Providers — Easy-Signup Research

**Date-stamped: 2026-12-20.** Verified against official provider pages/docs and
dated third-party trackers citing them (Nov–Dec 2026 checks). Free tiers change
fast — re-verify limits on the provider page before depending on any number here.

Goal: free, no-card, quick-signup model APIs like Groq / Google AI Studio /
OpenRouter, usable day-to-day in AbyssCode and as Wicked730 backup teachers.

Already have (not duplicated here): OVHcloud keyless (primary teacher), Groq,
Google Gemini, OpenRouter (keys secured), Pollinations keyless, LLM7 anonymous,
AI Horde opt-in. See `docs/keyless-teachers.md`.

---

## Ranked shortlist — worth Rafael's time (top 8)

### 1. Z.ai (Zhipu GLM) — permanently free Flash models ⭐ best value
- **Signup:** https://z.ai/model-api — email or Google/GitHub, verify email,
  profile menu → API Keys → Add API Key (Standard key, not Coding Plan key).
- **Card:** No. No top-up needed for the free models.
- **Free:** `glm-4.7-flash` (text/coding, ~200K context), `glm-4.5-flash`,
  `glm-4.6v-flash` (vision) priced $0 input/output on the official pricing
  page — a standing free tier, not trial credits, no expiry published.
- **Limits:** concurrency-based, ~1 concurrent request / ~1 req/sec on free
  accounts; long-context (>8K) requests throttled harder under load. Fine for
  single-user AbyssCode + sequential teacher calls.
- **OpenAI-compatible:** Yes — base `https://api.z.ai/api/paas/v4`, Bearer key.
- **Privacy:** Zhipu infrastructure is China-operated. Synthetic curriculum /
  general coding only; do not send personal data, vault contents, or secrets.
- **Ease:** High. **Regular use:** Yes — this is the closest thing to a
  permanent free daily driver in this round.

### 2. Cloudflare Workers AI — daily free allowance, best privacy
- **Signup:** https://dash.cloudflare.com/sign-up (Rafael already has a
  Cloudflare account connected in Muse) → Workers AI page →
  "Use REST API" → Create a Workers AI API Token; also copy the **Account ID**
  (second value, goes in the URL).
- **Card:** No for Workers Free. Overage on Free = errors, not a bill.
- **Free:** **10,000 Neurons/day**, resets 00:00 UTC. Models on the free
  allowance include gpt-oss-20b, gpt-oss-120b, Gemma 4 26B, Llama 3.3 70B
  (some catalog models are Workers Paid only).
- **OpenAI-compatible:** Yes — base
  `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1`, Bearer.
- **Privacy:** Best in this list. Official data-usage page (updated
  2026-10-16): no training on Customer Content, zero data retention for
  standard inference (AI Gateway logging / batch / storage excepted — don't
  put a logging gateway in front of it).
- **Ease:** Medium (two values). AbyssCode PR #12 already supports the
  account-ID field. **Regular use:** Yes, daily-reset allowance.

### 3. NVIDIA NIM (build.nvidia.com) — highest free rate, prototyping terms
- **Signup:** https://build.nvidia.com — create/sign in to NVIDIA Developer
  account (possible SMS phone verification), open any model page →
  Generate API Key.
- **Card:** No.
- **Free:** Official FAQ: all models free to prototype, **up to 40 RPM** for
  most models, no per-token billing, no credits anymore. ~33–38 free-endpoint
  models (Nemotron, Kimi, Mistral Large, MiniMax Flash, GLM Flash, embeddings,
  reranking, vision — roster rotates).
- **OpenAI-compatible:** Yes — base `https://integrate.api.nvidia.com/v1`.
- **Terms/privacy caveat:** prototyping/development/research/evaluation only —
  not production serving of real end users. Trial terms allow recording
  prompts to improve products. Synthetic teacher use fits; no personal data.
- **Ease:** High (if no SMS friction). **Regular use:** Yes for personal
  dev/teacher work within the prototyping terms.

### 4. Cohere Trial key — Embed/Rerank + North Mini Code
- **Signup:** https://dashboard.cohere.com/api-keys — sign up (email/Google/
  GitHub); a trial key named **default** is auto-created, just copy it.
- **Card:** No.
- **Free:** **1,000 API calls/month total**, Chat 20 RPM/model, Embed text
  2,000 inputs/min, Rerank 10 RPM. Models: Command A/A+/A Reasoning/A Vision,
  Command R/R+/R7B, North Mini Code (coding), Embed, Rerank, Transcribe.
- **OpenAI-compatible:** Yes — base `https://api.cohere.com/compatibility/v1`
  (native API `https://api.cohere.com/v2`), Bearer key.
- **Terms/privacy caveat:** trial keys are non-commercial / evaluation only.
  One tracker flags data-training on trial keys — treat as synthetic-only.
- **Ease:** Very high. **Regular use:** Light — 1,000 calls/mo is a supplement,
  but Embed/Rerank are genuinely useful for Wicked730 RAG/vault search.

### 5. Baseten — ~$30 starter credit, no card, zero retention
- **Signup:** https://app.baseten.co — email/Google/GitHub, create workspace,
  then keys at https://app.baseten.co/settings/api_keys (inference-scoped key
  is enough).
- **Card:** No to receive/use starter credits; card only to continue after.
- **Free:** starter credits auto-applied to every new workspace — widely
  reported as **$30** (Baseten no longer publishes the exact amount; the
  workspace billing view is authoritative). One-time, no published expiry.
  Covers Model APIs per-token and dedicated GPU/training per-minute.
- **Models:** DeepSeek, GLM (e.g. `zai-org/GLM-5.3`), Kimi, gpt-oss-120b, Qwen.
- **OpenAI-compatible:** Yes — base `https://inference.baseten.co/v1`, Bearer.
- **Privacy:** Model APIs run under Baseten's zero-data-retention policy.
- **Ease:** High. **Regular use:** Until the credit burns down — spend it on
  flagship-model teacher bursts / evals, not daily chat.

### 6. Nebius AI Builder Program — $25 Token Factory + partner credits
- **Signup:** https://dev.nebius.com/builders — free program; form asks name,
  email, company/university, role, country, what you're building; double
  opt-in email verification. Then redeem credit codes, create API key.
- **Card:** No — official program page says "No credit card required."
- **Free:** **$25 Nebius Token Factory credit** + $25 Tavily + $25 AI Cloud
  (GPU) credit; promotional credits **expire 90 days** from issuance.
  (Direct Token Factory signup without the program is only ~$1 and requires a
  bank card — use the Builder Program route.)
- **OpenAI-compatible:** Yes — Token Factory base
  `https://api.tokenfactory.nebius.com/v1`, Bearer key. 60+ open models.
- **Ease:** Medium (form + verification, possible review wait).
  **Regular use:** 90-day burst; Tavily credit also feeds AbyssCode research.

### 7. SambaNova Cloud — tiny but truly no-card
- **Signup:** https://cloud.sambanova.ai/apis — create account, create key
  (shown once).
- **Card:** No payment method linked = free tier (official rate-limit docs;
  plans page wording conflicts — real signup settles it).
- **Free:** **20 RPM / 20 RPD / 200K tokens/day per model**. Free-table models
  as of 2026-12-01: `gpt-oss-120b`, `gemma-4-31B-it` only (DeepSeek/Llama
  left SambaCloud in Nov 2026). All models labeled Preview/evaluation.
- **OpenAI-compatible:** Yes — base `https://api.sambanova.ai/v1`.
- **Ease:** High signup, low daily value (~40 requests/day total).
  AbyssCode PR #12 already has the provider; update its free-model list.

### 8. Pollinations key tier (Quest Pollen) — media + variety
- **Signup:** https://enter.pollinations.ai/keys — sign in with GitHub/Google,
  create secret key (`sk_…`, budget/expiry/model allowlist supported).
- **Card:** No for Quest Pollen. Free balance comes from setup quests
  (~3 Pollen total ≈ $3: first key, try text/image/audio/video, app, agent,
  CLI, Discord, old GitHub account, …). Paid-only models need Paid Pollen.
- **OpenAI-compatible:** Yes — base `https://gen.pollinations.ai/v1`.
  (Classic anonymous tier is legacy and was broken in round-5 live tests.)
- **Privacy:** unclear/conflicting — synthetic only.
- **Ease:** High signup, quest grind for balance. **Regular use:** image/media
  generation and model variety, not a core teacher.

**Bonus (not a teacher): Replicate "Try for Free"** — https://replicate.com ,
GitHub/Google/email, no card; a limited one-time set of free runs on select
image/video models (FLUX, Imagen, Ideogram, upscalers…), ~50 predictions
estimated, no published amount, ~6 req/min cardless. Fun for media, useless
as a daily LLM API. Token format `r8_…`.

---

## Full verified table (everything researched)

| Provider | Card? | Free offer | OpenAI-compat base | Verdict |
|---|---|---|---|---|
| Z.ai GLM | No | 3 Flash models $0 standing, ~1 conc. | `api.z.ai/api/paas/v4` | ✅ Shortlist #1 |
| Cloudflare Workers AI | No | 10K Neurons/day | `api.cloudflare.com/client/v4/accounts/{id}/ai/v1` | ✅ #2 |
| NVIDIA NIM | No (maybe SMS) | 40 RPM prototyping | `integrate.api.nvidia.com/v1` | ✅ #3 |
| Cohere Trial | No | 1,000 calls/mo | `api.cohere.com/compatibility/v1` | ✅ #4 |
| Baseten | No | ~$30 one-time (amount unpublished) | `inference.baseten.co/v1` | ✅ #5 |
| Nebius Builder | No | $25 Token Factory + $25 Tavily + $25 cloud, 90d | `api.tokenfactory.nebius.com/v1` | ✅ #6 |
| SambaNova | No | 20 RPD/model × 2 models | `api.sambanova.ai/v1` | ✅ #7 |
| Pollinations key | No | ~3 Quest Pollen via quests | `gen.pollinations.ai/v1` | ✅ #8 |
| Replicate | No | One-time free runs, media models | native API | Bonus only |
| Fireworks | No | $1 starter, 10 RPM, then suspended | `api.fireworks.ai/inference/v1` | Tiny one-off; already in AbyssCode |
| SiliconFlow | No card, but ID verification | $1 global credit; ¥0 models behind real-name verification (foreign passports not accepted online) | `api.siliconflow.com/v1` | ⚠️ Friction; skip unless wanted |
| Qwen DashScope | Unclear | 1M tokens/model, 90 days, Singapore region only, separate regional keys | `dashscope-intl.aliyuncs.com/compatible-mode/v1` | ⚠️ One-time burst, medium-low ease |
| Scaleway | **Yes** (card + KYC for official limits; €100 credit is Business/professional + valid payment method, 30d) | First 1M tokens free in theory | `api.scaleway.ai` | ❌ Not no-card easy |
| LLM7 key tier | — | Free plan no longer published (checked 2026-12-04: pay-as-you-go, limits page 404); anonymous already have, unreliable 429s | `api.llm7.io/v1` | ❌ Don't sign up |
| GitHub Models | — | **RETIRED 2026-07-30** (official changelog; closed to new customers 2026-06-16). Playground/catalog/inference API/BYOK gone for everyone | was `models.github.ai` | ❌ Dead — remove from AbyssCode |
| Mistral La Plateforme | Prepaid required | Free API tier removed early Nov 2026; keys return HTTP 402 until credits/paid plan | `api.mistral.ai/v1` | ❌ Not free |
| Hugging Face Inference | Credits required | Free accounts get no monthly inference credits; calls 402 until purchased (PRO $9/mo incl. $2 credits) | `router.huggingface.co/v1` | ❌ Token useful for downloads only |
| ModelScope | Real-name (mainland) | Daily Magicube credits, but requires binding Alibaba Cloud China account + real-name verification | `api-inference.modelscope.cn/v1` | ❌ Blocked for Rafael |
| Chutes | Prepaid | No free tier since 2026-03-15 (official FAQ) | `llm.chutes.ai/v1` | ❌ |
| Kluster AI | — | Inference API shut down / pivoted to code review | — | ❌ Dead |
| DeepInfra | **Card/prepay required** | Official docs: add card or pre-pay or can't use services; "$5 signup" claims are third-party only | `api.deepinfra.com/v1/openai` | ❌ Not free |
| Novita | Prepaid >$10 | No free model-API tier ($100 Agent Sandbox credit is sandbox-only) | `api.novita.ai/openai` | ❌ |
| Hyperbolic | **$5 min funded balance** | Official docs: personal inference needs ≥$5 balance; "$1 phone credit" outdated | `api.hyperbolic.ai/inference/v1` | ❌ Not reliably free |
| Together | **$15 first purchase** | No trial/signup credits; zero balance suspends | `api.together.xyz/v1` | ❌ |
| Venice | API is paid | Free app tier 10 text + 15 image prompts/day, but API needs purchased credits; free accounts hold 0 | `api.venice.ai/api/v1` | ❌ Not a free API |
| Lambda | **Card mandatory** | No signup credit; credits only via Inception/YC/research-grant gates; Inference API winding down | — | ❌ |
| Crusoe | **Non-prepaid card required** | $5 serverless inference/fine-tuning credit only; "$300" claims unofficial | `api.inference.crusoecloud.com/v1` | ❌ Card gate |
| Parasail | **Card + $25 charge** | No free plan; adding card charges $25 starting credit, auto-recharge at $5 | `api.parasail.io/v1` | ❌ |
| GMI Cloud | Unclear | "Free endpoints/$5" claims are old own-blog marketing; current trackers: no free tier, add credit | `api.gmi-serving.com/v1` | ❌ Unverified — don't waste time |

---

## Wicked730 teacher-bench additions

Current chain: OVHcloud keyless (primary) → Groq → Gemini → OpenRouter →
Pollinations/LLM7/AI Horde → local self-study. Add, in order, once keys exist:

1. **Z.ai `glm-4.7-flash`** — high-volume synthetic curriculum teacher
   (standing $0, 200K context). Serialize calls (~1 concurrency); backoff on
   throttle. Synthetic prompts only (China-operated infra).
2. **Cloudflare Workers AI** (gpt-oss-120b / Llama 3.3 70B) — daily-reset
   teacher; best privacy (ZDR, no training), so it is the first backup
   allowed non-synthetic-but-non-sensitive prompts. Track Neurons/day budget.
3. **NVIDIA NIM** — 40 RPM burst teacher for judge/verification passes;
   prototyping terms + prompt recording ⇒ synthetic only.
4. **Cohere** — Embed/Rerank for knowledge-pack retrieval quality; North Mini
   Code as an occasional coding teacher within 1,000 calls/mo. Non-commercial.
5. **Baseten + Nebius credits** — spend-down flagship bursts (GLM-5.3,
   DeepSeek, Kimi) for evals/distillation sprints before expiry; Nebius
   90-day clock starts at issuance, so claim when ready to use.
6. **SambaNova** — last-resort 40 req/day trickle.

Router rules: per-provider health check + cooldown on 429, Retry-After
backoff, quota/budget tracking per provider, privacy label per teacher
(`synthetic-only` vs `zdr`), catalog re-verification (`--reverify`) must
auto-demote dead endpoints — GitHub Models and LLM7 key tier are the cautionary
examples. Personal data (chats, vault, code, pictures) still never goes to
free teachers by default.

## AbyssCode catalog spec (stack rounds)

Already present (update badges/limits/models/privacy labels, don't duplicate):
Cloudflare (account-ID field exists), NVIDIA NIM, Cohere, SambaNova,
DeepInfra, Novita, Hyperbolic, Together, Fireworks, Venice, Pollinations.

Add new presets:
- **Z.ai** — base `https://api.z.ai/api/paas/v4`, Bearer, free models
  `glm-4.7-flash` / `glm-4.5-flash` / `glm-4.6v-flash`, badge
  "Free · No card", concurrency note, synthetic-only privacy label.
- **Baseten** — base `https://inference.baseten.co/v1`, Bearer, badge
  "~$30 starter · No card", ZDR label, credit-balance warning.
- **Nebius Token Factory** — base `https://api.tokenfactory.nebius.com/v1`,
  Bearer, badge "Builder Program $25 · 90 days", expiry countdown in UI.
- **Pollinations key tier** — base `https://gen.pollinations.ai/v1`, `sk_` key,
  Quest/Paid Pollen balance note (separate from keyless Classic).
- Optional: **SiliconFlow** / **DashScope** presets flagged
  "ID verification / region-locked — advanced", **Replicate** as media-only
  preset (Try-for-Free runs), **Fireworks** $1-starter note.

Fix/remove:
- **Remove/disable GitHub Models preset** — retired 2026-07-30; endpoint dead.
- Mark Mistral, Hugging Face Inference, Chutes, Kluster, DeepInfra, Novita,
  Hyperbolic, Together, Venice, Lambda, Crusoe, Parasail, GMI, Scaleway,
  ModelScope, LLM7-key as **not free / card required** in the catalog so
  nobody wastes signup time. Dead endpoints must not ship as "free".

Every preset: verified base URL + auth placement, free-tier badge
("No install / No key / Free tier / Starter credit"), quota tracking,
rate-limit-aware rotation/failover without context loss, privacy label.

## Secure-capture readiness (for parent agent)

All shortlist keys are Bearer tokens except Cloudflare (Bearer + non-secret
Account ID second value). Present one signup at a time; Rafael pastes the same
key into AbyssCode Settings → Connection. Keys never in chat.

Sources: official pages/docs for GitHub (changelog 2026-07-01/07-30),
Cloudflare (data-usage updated 2026-10-16), NVIDIA FAQ, Cohere rate limits,
Nebius Builder terms (Sep 2026) + dev.nebius.com/builders, Scaleway
model-as-a-service page, Baseten docs; dated tracker checks Nov–Dec 2026 for
the rest. All findings date-stamped 2026-12-20.
