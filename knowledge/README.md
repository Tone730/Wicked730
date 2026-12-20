# Knowledge packs — capability without training

Curated retrieval corpus Wicked730 reads at answer time (RAG). Updating a
pack = edit Markdown + re-run the builder (minutes, CPU). No GPU, no training.

## Layout
- `corpus/` — pack source documents (Markdown, one topic per file)
- `manifest.json` — pack registry: id, title, topics, task types, source, license
- `build_pack.py` — chunks corpus → `dist/chunks.jsonl` in the shared
  embedding-index format AbyssCode/vault already serve (id, pack, title,
  heading path, text, token estimate, metadata). Embedding itself is done by
  the host (AbyssCode: nomic-embed-text / mxbai-embed-large / bge-m3 via
  Ollama or transformers.js) so packs stay model-agnostic.

## Starter packs (seed corpus in repo)
- `coding-cheatsheet.md` — patterns, gotchas, verification habits
- `security-lab-methodology.md` — enumeration/RE/vuln methodology (lab/CTF/defense)
- `debugging-playbook.md` — error → hypothesis → fix loops
- `tool-use-patterns.md` — tool-calling discipline + error recovery

## Growing packs
Any learning event (learning/) tagged `knowledge` can be promoted into a pack:
shadow lessons, vault notes, research digests, doc extracts. Rafael approves
promotions in approval mode. Packs are versioned with the dataset manifest
(learning/scripts/dataset_version.py) so a model version knows which pack
version it shipped with.
