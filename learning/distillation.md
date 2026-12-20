# Teacher distillation — learn from stronger/working models

Wicked730 improves by studying verified-good outputs from other models and
from itself, instead of long training on raw data.

## Sources of teacher signal
1. **Council winners** — multi-model answers Rafael (or a judge model) picked;
   winner = chosen, losers = rejected (preference pairs + SFT).
2. **Corrections** — a stronger model or Rafael fixes a Wicked730 answer;
   fixed version = SFT target, original = rejected.
3. **Accepted work** — diffs Rafael merged, answers he kept, code that passed
   tests/CI. Outcome-verified = highest weight.
4. **Rejection sampling (self-distillation)** — Wicked730 generates N
   candidates for a task; automatic verification (tests, typecheck, tool
   success, judge model) keeps only winners as training data. This is the
   cheapest capability amplifier: generation is local, filtering is CPU.
5. **Tool traces** — successful multi-step tool sequences from any model.

## Pipeline (scripts/)
`ingest.py` normalize → `distill_filter.py` dedup/quality/verification gate →
`preference_builder.py` pairs → `dataset_version.py` version + replay buffer.
Quality gates: verified outcome > Rafael acceptance > judge score > raw text.
Near-duplicates removed; length/format sanity; secrets/private data excluded;
license/provenance tagged per example (teacher model recorded).

## Honesty rule
Distillation data is for Rafael's own model training from his own usage.
Teacher outputs are stored with source attribution; public release of weights
trained on third-party model outputs follows those providers' terms — check
before publishing, keep private otherwise.
