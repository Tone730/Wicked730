# Wicked730 family — three models that learn together (2026-12-20)

Rafael: "build and make 2-3 different models and have them start
learning off each other then later on they will learn separate task and
then come back and teach each other". This is that design. All three
are derivatives of open weights (persona + adapters + distillation);
none is a from-scratch pretrain, and Wicked730-Deep is our recreate
from DeepSeek's open R1-distill weights, not DeepSeek's private
training. Catalog evidence: docs/deepseek-catalog.md.

## The three
| Model | Role | Base (verified) | Ollama | Size class |
|---|---|---|---|---|
| **Wicked730** | coding + tool calling (existing) | huihui Qwen3-Coder-30B-A3B abliterated, Apache-2.0 | `wicked730` from serving/Modelfile | ~19GB Q4, 262K |
| **Wicked730-Deep** | reasoning + deep research | huihui DeepSeek-R1-Distill-Qwen-32B abliterated (MIT distill, Apache-2.0 base) | `wicked730-deep` from family/wicked730-deep/Modelfile | ~20GB Q4, 128K; 14b fallback ~9GB |
| **Wicked730-Vision** | vision + generalist | huihui Qwen2.5-VL-7B-Instruct abliterated, Apache-2.0 | `wicked730-vision` from family/wicked730-vision/Modelfile | 6.0GB Q4, 125K; 32b tag exists for bigger GPUs |

Why these bases: all abliterated already, permissive licenses, one
consumer GPU each, complementary strengths (tools / think / see).
Authentic DeepSeek-arch alternate for Deep (Coder-V2-Lite MoE,
self-abliterate) documented in docs/deepseek-catalog.md.
Machine-readable roster: family/family.json.

Run today (Rafael's GPU):
```bash
ollama pull huihui_ai/deepseek-r1-abliterated:32b   # or :14b
ollama create wicked730-deep -f family/wicked730-deep/Modelfile
ollama pull huihui_ai/qwen2.5-vl-abliterated:7b
ollama create wicked730-vision -f family/wicked730-vision/Modelfile
ollama run wicked730-deep
ollama run wicked730-vision
```

## Co-learning: together → specialize → teach back
Full design: docs/co-learning.md. Config: family/co-learning.json.
Script: learning/co_learning.py (mock-tested; live mode talks to local
Ollama only — peer teaching never leaves the machine).

- **Phase 1 — learn together.** Shared curriculum (existing weighted
  topics); all three answer the same synthetic questions (council),
  cross-judge each other + external teacher judge, disagreement
  learning picks winners by evidence (tests > docs > Rafael > judge).
  Shared events + shared vault memory; every model sees every lesson.
- **Phase 2 — specialize.** Separate curricula: Wicked730 = coding/
  tools/common-build; Deep = reasoning/research/math/security analysis;
  Vision = screenshots/UI/documents/images/generalist. Per-model
  adapters trained only on its specialty + shared core replay.
- **Phase 3 — teach back.** Each model distills its specialty into
  teach-back datasets (lessons, worked examples, failure cases) for
  the other two; cross-distillation SFT with small replay of own
  specialty; teach-back eval gate must show the student improved on
  the teacher's specialty without regressing its own. Then loop:
  phases repeat at higher difficulty (curriculum skill tree L1-L5).

Promotion gates unchanged: eval-gated, Rafael approves training/
promotion/publishing. Privacy unchanged: only synthetic curriculum
questions go to free external teachers; peer teaching, chats, vault,
code, pictures stay local.

## AbyssCode integration spec (family)
Extends docs/abysscode-integration.md items 1-21:
22. Family picker group "Wicked730 Family": three entries with role
    badges (Code/Tools, Deep Reasoning, Vision), size/VRAM, context,
    license, uncensored badge; one-click pull + create from Modelfiles
    in family/; other models untouched.
23. Council presets: "Family Council" (all three + judge = Deep or
    external), "Code+Deep" (build + verify), "Vision+Code"
    (screenshot → implement). Disagreement events feed co-learning.
24. Task router: code/tool tasks → Wicked730; hard reasoning/research/
    planning → Deep; image/screenshot/document → Vision; uncertain →
    council. Router decisions logged as learning events.
25. Co-learning panel: phase indicator (together/specialize/teach-back),
    per-model adapter versions, teach-back queue + eval deltas,
    start/pause, approval gates. Daemon multi-model rotation status.
26. Shared memory: one vault/memory store, per-model views; lessons
    tagged source-model so teach-back provenance is visible.
