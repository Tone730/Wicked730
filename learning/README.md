# Learning pipeline — every input becomes growth

Everything Rafael does in AbyssCode can feed Wicked730: chats with any model,
code, terminal, documents, vault, pictures, audio/video, feedback, test
results. This folder holds the schemas, channel designs, and runnable
data-processing scripts. AbyssCode hooks emit learning events; these scripts
normalize, filter, and version them into memory/knowledge (instant) and
datasets (for cheap adapter refreshes).

- `event.schema.json` — one normalized learning event (all channels)
- `preference-pair.schema.json` — DPO/ORPO pair format
- `shadow-learning.md` — learn from chats run on other models
- `distillation.md` — teacher learning: council winners, corrections, rejection sampling
- `vision-sidecar.md` — pictures → captions/OCR → lessons; future multimodal spec
- `continuous-loop.md` + `loop.yaml` — collect→filter→version→refresh→eval→promote
- `scripts/ingest.py` — normalize raw exports (chat/code/terminal/doc/image-caption/audio/git/feedback) into events
- `scripts/distill_filter.py` — dedup + quality filter + rejection-sampling keeper
- `scripts/preference_builder.py` — feedback/corrections → preference pairs
- `scripts/dataset_version.py` — dataset manifest, replay buffer, version pinning
- `scripts/growth_metrics.py` — counts per channel/adapter, dataset growth, eval history

Privacy: local-first. Exclusion filters (secrets, private data) run at ingest;
approval mode holds events until Rafael approves; anything can be deleted and
datasets rebuilt without it.
