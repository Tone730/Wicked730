# Usage examples

## 1. Quick start (Ollama)
```bash
ollama pull huihui_ai/qwen3-coder-abliterated:30b-a3b-instruct-q4_K_M
ollama create wicked730 -f ../serving/Modelfile
ollama run wicked730 "Who are you? Then write a log IP counter in Python."
```

## 2. Coding agent prompt
"Read src/api.ts, add retry with backoff to the fetch helper, run tests,
report the diff and test output. Minimal change, match existing style."

## 3. Security-lab prompt
"Enumerate my lab VM at 192.168.1.10: passive checks first, then nmap
service/version, map to CVE/EPSS/KEV, rank fixes, give retest steps."

## 4. Council question
Ask Wicked730 + two other models: "REST field-selection vs GraphQL
migration for this API — argue, then judge with evidence."

## 5. Learning loop in action
Use any model in AbyssCode normally. Shadow learning extracts lessons;
weekly adapter refresh behind eval gate; growth dashboard shows skill
levels (docs/curriculum.md). Nothing extra for Rafael to do.

## 6. API call
See docs/api-serving.md (OpenAI-compatible curl with tool calling).
