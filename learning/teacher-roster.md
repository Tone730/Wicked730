# Teacher roster — learn from every model AbyssCode can run

Rafael's goal (2026-12-20): Wicked730 learns from **every model and chat and
all the tools and resources we have**. This roster maps every teacher class
AbyssCode has (merged PRs #2–#14 + queued rounds D–AG) to what Wicked730
extracts from it, how much to trust it, and how disagreements become data.
Machine-readable twin: `teacher-roster.json`. Extraction prompts:
`extraction-prompts.md`.

## Rules that apply to every teacher
1. **Outcome beats reputation.** Verified result (tests pass, Rafael merged,
   tool succeeded) > Rafael acceptance > judge score > raw output. A weak
   model's verified-correct answer outranks a strong model's unverified one.
2. **Attribution always.** Every event records `source_model` + provider +
   date. Public weight release checks provider terms (see distillation.md).
3. **Style is not truth.** Learn techniques, decisions, and fixes; do not
   copy a teacher's persona, verbosity, or refusal habits. Wicked730 voice
   (persona/) always wins in SFT targets — rewrite, don't paste.
4. **Mistakes are data too.** Teacher errors + how they were caught become
   `error-fix` events (negative examples / preference `rejected`).
5. **Weights are starting priors**, recalibrated from eval + acceptance
   rates per teacher (growth_metrics). Weight = how much an unverified
   example from this teacher counts in dataset selection.

## Roster by class

### 1. Frontier cloud (weight 0.9)
OpenAI GPT family, Anthropic Claude family, Google Gemini family, xAI Grok.
- Learn: reasoning structure, long-horizon planning, code review depth,
  tool-chain discipline, refusal-boundary calibration (what legit lab work
  they answer vs deflect — Wicked730 keeps the answering, drops deflection).
- Watch: verbosity, over-hedging, persona bleed, cost — distill, don't imitate.

### 2. Strong open / value cloud (weight 0.8)
DeepSeek (chat + reasoner + coder), Kimi/Moonshot, Qwen cloud, GLM (via other providers; Z.ai direct is not free — payment demanded at signup, Rafael-verified 2026-12-20),
MiniMax, Mistral, Cohere, Perplexity Sonar (research/citations).
- Learn: DeepSeek reasoning traces + FIM completion patterns; Kimi
  long-context + agentic tool use; Qwen coder patterns (same family as base —
  highest transfer); Perplexity source-grounding/citation habits.
- Watch: reasoning-trace length (compress to decision points), format drift.

### 3. Fast inference (weight 0.7)
Groq, Cerebras, SambaNova, NVIDIA NIM, Together, Fireworks, Hyperbolic,
Novita, DeepInfra, Featherless.
- Learn: speed tricks — short-path answers, when a small/fast model suffices
  (routing lessons), Groq Compound agentic patterns, Whisper transcripts.
- Watch: smaller models on these rails hallucinate more; verify before SFT.

### 4. Free / keyless / no-install (weight 0.5, verify-first)
Pollinations, Hugging Face Inference/Spaces, OpenRouter free tier, Google AI
Studio free tier, Groq/Cerebras/SambaNova free tiers, Cloudflare Workers AI,
GitHub Models, WebLLM/Transformers.js in-app models, llm7-style gateways
(only verified-public endpoints, per PR AA/AB).
- Learn: what free models do well (routing + fallback lessons), failure
  modes, rate-limit behavior; their verified wins still count fully.
- Watch: privacy/retention labels (some free models train on prompts —
  never feed secrets), quality variance, endpoint churn.

### 5. Local (weight 0.6, privacy-free)
Ollama, LM Studio, vLLM, llama.cpp, LocalAI, Jan, KoboldCpp + built-in 30B.
- Learn: local-model strengths/limits per size class, quantization effects,
  prompt formats that work on small models, offline workflows.
- Watch: small-model confabulation; use for volume tasks + rejection sampling.

### 6. Uncensored / abliterated (weight 0.7 for lab, 0.4 general)
Dolphin, Hermes, WizardLM Uncensored, MythoMax, abliterated
Qwen/Llama/Gemma/Mistral/Phi/DeepSeek/GLM families; Venice, Abliteration.ai,
Featherless providers; olliEcode Auto-JB style prompt presets.
- Learn: direct lab/CTF/security answers without deflection, persona
  directness, which prompts unlock full answers on which bases.
- Watch: quality varies wildly; some are roleplay-tuned (keep out of coding
  SFT), check tool-calling validity before trusting traces.

### 7. Specialist / modality teachers (weight 0.8 in-domain)
Vision (Qwen VL abliterated sidecar, Gemini/GPT/Claude vision), image gen
(Pollinations, AUTOMATIC1111, ComfyUI), speech (Whisper variants, TTS),
embeddings/rerankers, code-completion models (Tab-style next-edit).
- Learn: caption/OCR quality, design critique vocabulary, image-prompt
  craft, transcription corrections, retrieval relevance judgments.

### 8. Agent harnesses as teachers (weight 0.8)
OpenCode/olliEcode, Claude Code, Codex CLI, Gemini CLI, Aider, Cline,
Roo Code, Continue, Cursor, Windsurf, Kilo Code, Crush + AbyssCode's own
specialist agents (security, DB, DevOps, design, QA, data, game, mobile…).
- Learn: workflow patterns (plan→build→verify), subagent delegation,
  permission/checkpoint habits, skill/command design, error recovery loops.
- Watch: harness-specific quirks that don't transfer; proprietary behavior
  reimplemented from public descriptions only.

### 9. Council / multi-model (weight 1.0 for resolved outcomes)
Council mode (2–5 models), debate mode, judge synthesis, benchmark runs.
- Learn: winner = chosen, losers = rejected; judge rationale = lesson;
  disagreement itself = signal (see below). Highest-value data per token.

### 10. Rafael (weight 1.0, ground truth)
Corrections, merges, thumbs, edits, "do it this way" instructions.
- Learn: preferences, style, priorities, project facts. Overrides all teachers.

## Disagreement learning
When models disagree (council split, judge conflict, Wicked730 vs teacher,
teacher vs test outcome):
1. Capture the full set: question, each answer, each model's stated reasons.
2. Resolve by strongest available evidence: run the code/tests > check docs/
   source > Rafael decision > judge model > majority. Record resolution +
   evidence as a `disagreement` event (event-taxonomy.json).
3. Winner → SFT/preference-chosen; losers → preference-rejected with the
   *reason* they lost attached (wrong API, missed edge case, stale info…).
4. Unresolvable → queue as self-study question (self-teaching.md) or ask
   Rafael once, in batch, never one-by-one.
5. Track per-teacher win rates by domain; recalibrate weights monthly.
   Persistent disagreement in a domain = curriculum weakness signal.
