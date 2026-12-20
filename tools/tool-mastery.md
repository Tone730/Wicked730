# Tool mastery pack

Goal: Wicked730 calls AbyssCode tools correctly the first time, recovers from
errors without looping, and verifies results — learned from schemas, examples,
and every real tool trace (successes and failures) via the learning pipeline.

## Contents
- `schemas.json` — registry format for tool schemas the harness injects
  (name, description, JSON-schema parameters, read/write class, examples).
  AbyssCode exports its live tool list into this format; Wicked730 never
  hard-codes a stale copy.
- `examples.jsonl` — gold tool-use traces: task → call → result → next step,
  including error-recovery traces. Seed set in repo; grows from real sessions
  (accepted tasks = positive traces, corrected calls = preference pairs).

## Usage patterns taught
1. Discovery before writes; read-back after writes.
2. Independent calls batched; dependent calls sequenced.
3. Strict JSON, exact parameter names, no invented fields.
4. Error → specific fix → one retry → strategy change.
5. Empty/partial results treated as information, not failure or success.
6. Destructive actions confirmed; approvals respected, never bypassed.

## Learning loop
Every AbyssCode tool trace becomes a learning event (learning/). Successful
traces → SFT/few-shot candidates. Failed-then-fixed traces → error-recovery
examples. Rafael-corrected calls → preference pairs. The tool-calling LoRA
adapter (adapters/tool-calling.yml) distills the best of these periodically.
