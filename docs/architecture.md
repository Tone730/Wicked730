# Architecture
Wicked730 = abliterated open base + persona + Rafael-data SFT + (re-abliteration if needed) + GGUF quants + AbyssCode integration.
Layers: (1) weights (this repo's pipeline), (2) persona/system prompt, (3) memory/RAG/vault in AbyssCode (not in weights), (4) tools/harness in AbyssCode. Keeping memory out of weights = model stays portable; learning loop exports data -> periodic SFT -> new version (wicked730:v0.1, v0.2...).
Versioning: semver-ish tags; every release ships Modelfile, GGUF quants, model card, eval report vs previous + base.
