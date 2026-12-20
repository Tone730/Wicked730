# Continuous growth loop

collect → filter → version → light LoRA refresh → eval gate → promote/rollback

1. **Collect** — AbyssCode hooks emit learning events from every channel
   (chat, shadow-chat, council, code, git, terminal, documents, vault, web,
   image, audio, video, feedback, test results, tool traces). Local-first,
   toggleable per channel.
2. **Filter** — dedup, quality gates, privacy exclusions (secrets/private),
   optional Rafael approval. Verified outcomes weigh most.
3. **Version** — dataset manifest pins: base, adapter set, pack version,
   prompt version, dataset hash, counts per channel. Replay buffer (10%
   older high-value data) in every refresh vs catastrophic forgetting.
4. **Refresh** — per-adapter QLoRA, ~1-3 h, consumer GPU or cheap rental.
   Trigger: adapter data +25% or weekly (loop.yaml).
5. **Eval gate** — benchmark vs previous adapter + base (eval/): coding,
   tool calling, reasoning, refusal behavior, persona. Promote only on win.
6. **Promote/rollback** — new adapter file in, old kept; rollback = swap back.
   Release versions (v0.1, v0.2...) merge proven adapters + re-abliteration
   check + GGUF quants + model card + eval report.

## Growth metrics (scripts/growth_metrics.py)
Events per channel, dataset size/growth, adapter versions, eval scores over
time, acceptance rate of Wicked730 output, correction rate trend. Dashboard
spec: AbyssCode panel reading the manifest + metrics JSON — what it learned,
from where, and whether it's actually getting better.

## Privacy controls
Local-first storage; exclusion filters at ingest; approval mode; per-channel
toggles; delete-and-rebuild for any event/source; nothing leaves the machine
except explicit GPU-rental training runs Rafael starts.
