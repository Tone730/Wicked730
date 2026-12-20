# Self-teaching loops — Wicked730 studies on its own

Between Rafael's sessions, Wicked730 improves itself from material it
already has. All loops emit learning events (channel `self-study`) and feed
the same filter → dataset → adapter pipeline. Local-first, toggleable,
compute-capped (idle time / scheduled), approval mode respected.

## 1. Self-questioning (from vault/code/corpus)
- Generator (extraction-prompts.md) turns vault notes, code files, knowledge
  packs, and past lessons into questions with verifiable answer keys.
- Wicked730 answers cold (no RAG), then grades against the key / source.
- Misses become lessons + drill data; hits retire the question (spaced
  repetition: re-ask at growing intervals, Anki-style scheduling).
- Runnable starter: `scripts/self_study.py` builds question tasks from
  knowledge corpus headings; AbyssCode/vault sources plug into same format.

## 2. Error-driven curriculum (weakness → targeted data)
- Inputs: eval results by skill/level (docs/curriculum.md), correction
  events, council losses, tool failures, disagreement resolutions.
- Weakest skills get: generated practice tasks, teacher-model worked
  examples (distillation), few-shot additions, knowledge-pack gaps filled.
- Drill sets versioned like datasets; improvement measured by re-eval, not
  by drill completion. No teaching to the eval set — drills use fresh items.

## 3. Tool-exploration practice (sandbox)
- Safe sandbox tasks per AbyssCode tool: file ops in scratch dir, git in
  throwaway repo, SQL on sample DB, DNS/OSINT on own domains, RE on CTF
  samples, design tokens on sample pages.
- Each task: goal, allowed tools, verifier (tests/checks), time/step budget.
- Successful traces -> tool-calling SFT; failures -> error-fix events with
  recovery path. Difficulty ladder per tool, tied to curriculum levels.

## 4. Rejection-sampling gym
- Standing task bank (coding, debugging, tool chains) with automatic
  verifiers. Wicked730 generates N candidates offline; winners become SFT,
  losers become preference-rejected. Cheapest capability amplifier we have.

## 5. Research sprints
- Scheduled frontier checks (new models/tools/techniques) -> research
  digest to vault + knowledge-pack updates + idea backlog. Sources cited;
  claims verified before entering packs (learning/resource-map.md rules).

## Guardrails
- No self-modification of weights without eval gate + Rafael-visible version.
- Self-generated data capped as a fraction of any dataset (avoid echo
  chamber); teacher/Rafael data always outranks self-data.
- Secrets/private data never enter self-study material; exclusion filters
  run before generation, not after.
- Compute budget in loop.yaml; stop conditions on battery/thermal/user active.
