# LoRA adapter strategy — small, hot-swappable, cheap to refresh

Instead of one giant fine-tune, Wicked730 grows as small adapters on the
abliterated base. Each trains on a filtered slice of the dataset in ~1-3 h
QLoRA, can be enabled/disabled/swapped per task, rolled back independently,
and merged into a release only after passing the eval gate.

| Adapter | Learns | Data source | Config |
|---|---|---|---|
| persona | Wicked730 voice, Rafael's style/preferences | seed + accepted chats + corrections | persona.yml |
| coding-style | Rafael's codebases: patterns, naming, structure | repos, git history, accepted diffs | coding-style.yml |
| security | lab methodology, enumeration/RE/vuln depth | security chats, CTF writeups, knowledge pack | security.yml |
| tool-calling | AbyssCode tool mastery + error recovery | tool traces, corrected calls | tool-calling.yml |

Serving: llama.cpp/vLLM support LoRA adapters at load/swap time; Ollama via
merged Modelfile per release (ADAPTER directive where supported, else merge
then quantize — training/quantize/). Adapter versions are pinned in the
dataset manifest so any Wicked730 version is reproducible:
base + adapter set + pack version + prompt version.

Refresh cadence: when an adapter's data slice grows by ~25% or weekly,
whichever first (learning/loop.yaml). Replay buffer slice in every run
prevents forgetting. Eval gate compares adapter-on vs adapter-off vs previous
adapter; promote only on win, rollback is deleting a file.
