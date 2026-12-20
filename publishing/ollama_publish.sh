#!/usr/bin/env bash
# Wicked730 Ollama publish helper. DRY-RUN by default; pass --execute to push.
# Prereqs: ollama installed, Rafael's Ollama account + key configured
# (ollama signin), GGUF + Modelfile ready (serving/Modelfile for v0).
set -euo pipefail
MODEL="${MODEL:-wicked730}"
VERSION="${VERSION:-v0.0.4}"
echo "model=$MODEL version=$VERSION"
echo "1) ollama create $MODEL -f serving/Modelfile"
echo "2) ollama run $MODEL 'Who are you?'   # smoke test"
echo "3) ollama show $MODEL                  # verify tools capability"
echo "4) ollama cp $MODEL $MODEL:$VERSION"
echo "5) ollama push $MODEL:$VERSION"
if [[ "${1:-}" == "--execute" ]]; then
  ollama create "$MODEL" -f serving/Modelfile
  ollama cp "$MODEL" "$MODEL:$VERSION"
  ollama push "$MODEL:$VERSION"
  echo "pushed $MODEL:$VERSION — pull fresh copy to verify before announcing."
else
  echo "DRY RUN — nothing executed. Re-run with --execute after Rafael approves."
fi
