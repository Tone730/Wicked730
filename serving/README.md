# Serving presets
Ollama: `ollama pull huihui_ai/qwen3-coder-abliterated:30b-a3b-instruct-q4_K_M && ollama create wicked730 -f Modelfile && ollama run wicked730`
Smaller: `:30b-a3b-instruct-q3_K_M` (~15GB). Best quality: `:30b-a3b-instruct-q8_0` (~32GB). Raise num_ctx toward 262144 only with RAM/VRAM headroom (KV cache grows fast).
LM Studio: load mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF Q4_K_M (18.7GB), ChatML/Qwen template, system prompt from persona/, temp 0.7 top_p 0.8, context 65536.
llama.cpp: `llama-server -hf mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF:Q4_K_M -c 65536 --jinja` (jinja for tool template).
vLLM: `vllm serve huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated --enable-auto-tool-choice --tool-call-parser hermes --max-model-len 65536`
Sampling: coding temp 0.6-0.7; deterministic edits temp 0.2; creative temp 0.9. Non-thinking model: do not expect <think> blocks.
