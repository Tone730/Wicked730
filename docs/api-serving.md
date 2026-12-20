# API serving — use Wicked730 from anything

## Ollama (OpenAI-compatible)
```bash
ollama serve   # http://localhost:11434
curl http://localhost:11434/v1/chat/completions -H 'Content-Type: application/json' -d '{
  "model": "wicked730",
  "messages": [{"role":"user","content":"Write a Python IP counter for a log file."}],
  "tools": [{"type":"function","function":{"name":"get_weather",
    "description":"Weather by city","parameters":{"type":"object",
    "properties":{"city":{"type":"string"}},"required":["city"]}}}]
}'
```
Native API: POST /api/chat with model/messages/tools; embeddings via
/api/embed with nomic-embed-text for knowledge-pack RAG.

## llama.cpp
`llama-server -hf <gguf-repo>:Q4_K_M -c 65536 --jinja --port 8080`
OpenAI-compatible at http://localhost:8080/v1. --jinja required for the
Qwen tool template.

## vLLM (GPU server)
`vllm serve <hf-repo> --enable-auto-tool-choice --tool-call-parser hermes
--max-model-len 65536` — OpenAI-compatible, high throughput, batching.

## LM Studio
Load GGUF, start local server (OpenAI-compatible), select Wicked730
preset: ChatML/Qwen template, persona system prompt, temp 0.7 top_p 0.8.

## AbyssCode
First-class picker entry via existing Ollama/LM Studio/llama.cpp/vLLM
providers (docs/abysscode-integration.md); council-compatible; learning
hooks emit events per learning/event-taxonomy.json.

## Sampling guide
Coding 0.6-0.7 · deterministic edits 0.2 · security-lab analysis 0.5 ·
creative 0.9. Non-thinking base: no <think> blocks expected.
