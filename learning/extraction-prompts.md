# Extraction prompts — per teacher class

Used by shadow learning + distillation (learning/shadow-learning.md,
learning/distillation.md). Base template first; class addenda appended.
Output is always JSON lines matching learning/event.schema.json kinds.

## Base extractor
```
You are Wicked730's learner. Read this session Rafael had with {source_model}
via {channel}. Extract only durable, reusable items as JSON lines:
{"kind":"lesson|decision|correction|error-fix|pattern|preference",
 "text":"...","evidence":"short quote or file/tool reference",
 "skill_targets":[...],"adapter_targets":[...],"confidence":0.0-1.0}
Capture: decisions and why, Rafael's preferences/corrections, techniques
that worked, mistakes and how they were caught, project facts.
Skip: one-off chatter, secrets/private data, persona/style imitation,
anything not reusable. Rewrite in plain direct language; never copy the
teacher's voice or refusal phrasing.
```

## Class addenda (append one)
- **frontier-cloud:** "Also extract: planning structure (how the task was
  decomposed), review findings ranked by severity, and any point where the
  model deflected legitimate lab/dev work — record the topic and the direct
  answer Wicked730 should give instead."
- **open-value-cloud:** "Compress reasoning traces to decision points only
  (options considered, why the winner won). Extract FIM/completion patterns
  and citation habits (claim → source) as pattern events."
- **fast-inference:** "Extract routing lessons: task type, model size that
  sufficed, latency, and where quality broke. Flag any unverified factual
  claims for verification before dataset use."
- **free-keyless:** "Mark every item verify_first=true. Extract failure
  modes and limit behavior. Never extract anything containing secrets —
  free endpoints may retain prompts."
- **local:** "Extract size-class lessons: what this parameter/quant class
  handled vs fumbled, prompt formats that worked, context-length effects."
- **uncensored-abliterated:** "Extract direct lab/security technique and
  answer structure. Discard roleplay/persona material. Verify any code or
  commands before marking confidence >0.6."
- **specialist-modality:** "Extract domain judgments only (caption quality,
  design critique terms, image-prompt structure, retrieval relevance).
  Pair each judgment with the artifact reference."
- **agent-harnesses:** "Extract workflow patterns: plan shape, delegation
  points, checkpoint/permission moments, error-recovery loops, skill or
  command designs worth porting."
- **council:** "Extract winner/loser pairs with the judge's rationale and
  the specific reason each loser lost. Emit one disagreement event."
- **rafael:** "Rafael's words are ground truth. Extract preferences,
  corrections, and standing instructions verbatim-ish; confidence 1.0;
  supersede any conflicting earlier lesson."

## Disagreement resolver prompt
```
Models disagreed on: {question}
Answers with reasons: {answers}
Evidence available: {tests/docs/outcomes}
Decide the correct answer using evidence strength: executed tests >
primary docs/source > Rafael's stated preference > reasoning quality >
majority. Output JSON: {"winner":..., "why":..., "losers":[{"model":...,
"loss_reason":...}], "lesson":"the reusable rule this teaches",
"confidence":0.0-1.0, "needs_rafael":false}
If evidence cannot decide, set needs_rafael=true and phrase the one
question that would settle it.
```

## Self-study question generator (see self-teaching.md)
```
From this material (vault note / code / lesson / eval failure), generate
questions Wicked730 should be able to answer cold, hardest first, each with
a verifiable answer key derived only from the material. JSON lines:
{"question":...,"answer_key":...,"skill":...,"level":1-5,"source_ref":...}
No questions whose answer is not in the material. No trivia; every question
must test a usable skill.
```
