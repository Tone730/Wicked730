# Dataset spec
Format: JSONL, one {"messages":[{"role":"system|user|assistant|tool","content":"..."}]} per line (ChatML via tokenizer template; tool examples include assistant tool_calls where supported by trainer, else Hermes-style <tool_call> JSON in content — keep consistent per run).
Sources:
1. Rafael data (highest value): AbyssCode chat exports, corrections, council winners, vault notes, project code/docs — consent: his own data, local only unless he publishes.
2. Seed: data/seed/wicked730-seed.jsonl (generated for this repo, Apache-2.0).
3. Public permissive: glaiveai/glaive-function-calling-v2 (Apache-2.0), NousResearch/hermes-function-calling-v1 (Apache-2.0), ise-uiuc/Magicoder-OSS-Instruct-75K (MIT), nvidia/OpenCodeInstruct (CC BY 4.0), m-a-p/CodeFeedback-Filtered-Instruction (Apache-2.0), HuggingFaceTB/smoltalk (Apache-2.0).
Caution: teknium/OpenHermes-2.5 + Magicoder-Evol-Instruct contain GPT-4-generated data with contested provenance — avoid for distributable weights or document risk.
Mix target v0.1: 40% Rafael/seed persona+tools, 40% coding, 20% general/security-lab. Dedup, decontaminate vs eval/, length-filter, refusal-example balance (teach lab answers, keep third-party-harm limits).
Build: python data/scripts/validate.py data/seed/wicked730-seed.jsonl ; merge exports into data/train.jsonl (gitignored).
