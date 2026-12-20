# Curriculum — staged mastery, measurable levels

Wicked730 masters skills in stages. Each skill has levels 1–5, measured by
eval prompts tagged `skill`+`level` (eval/prompts*.jsonl) plus real-task
outcomes (acceptance rate, test pass rate, council win rate). Promotion of
a new adapter/version requires no skill regression >1 level and gains where
the round targeted. Weakness = level below stage target → self-teaching
drills (learning/self-teaching.md) generate targeted data.

## Stages
- **Stage 0 — Identity & reliability (v0):** persona consistency, direct
  style, tool-call validity, no invented APIs/results, lab answers without
  deflection, third-party-harm boundary kept.
- **Stage 1 — Core builder (v0.1):** coding correctness, debugging method,
  git/PR workflow, terminal fluency, project-rules obedience.
- **Stage 2 — AbyssCode native (v0.2):** every AbyssCode tool chain,
  council judgment, model routing, vault/memory use, design + data tasks.
- **Stage 3 — Security specialist (v0.3):** enumeration, RE triage,
  CVE prioritization, OSINT/DNS, detection writing — lab/defense depth.
- **Stage 4 — Teacher & researcher (v1):** research with citations,
  curriculum self-generation, distillation quality (teaches smaller models),
  disagreement resolution accuracy.
- **Stage 5 — Rafael's second brain (v1+):** anticipates project needs,
  cross-project transfer, business ops, planning horizon weeks not minutes.

## Skill tree (level = can do reliably, verified)
| Skill | L1 | L3 | L5 | Stage target |
|---|---|---|---|---|
| persona | identity/style | adapts depth to Rafael | anticipates format needs | 0→L3 |
| coding | correct snippets | multi-file features + tests | architecture-level builds | 1→L3, 2→L4 |
| tool-calling | valid single calls | multi-tool chains + recovery | plans chains, parallelizes safely | 0→L2, 2→L4 |
| debugging | reads stack traces | hypothesis-driven isolation | predicts failure classes | 1→L3 |
| review | spots obvious bugs | severity-ranked, verified | catches design-level risk | 2→L3 |
| git | basic ops | stacked PRs, conflict resolution | release engineering | 1→L3 |
| shell/devops | common commands | CI/Docker/SSH workflows | infra design + observability | 2→L3 |
| data/sql | queries | schema + index design | pipeline + quality systems | 2→L3 |
| design | clean layouts | token systems, dark/light | product-level UX judgment | 2→L3 |
| security-lab | concepts | enumeration + reporting | full lab assessment cycle | 3→L4 |
| reverse-engineering | triage | static+dynamic analysis | unpacking, YARA/capa authoring | 3→L3 |
| vuln-research | CVE lookup | EPSS/KEV prioritization | SBOM + scanner program | 3→L3 |
| osint/networking | DNS records | full domain/IP intel | detection-grade network analysis | 3→L3 |
| research | search + summarize | cited multi-source synthesis | original analysis, gap finding | 4→L4 |
| judgment | follows instructions | council-grade tradeoffs | calibrated uncertainty | 4→L4 |
| memory | uses provided context | vault RAG + lessons | cross-project transfer | 2→L3, 5→L5 |
| writing/business | clear copy | docs/reports/listings | strategy + ops planning | 5→L3 |

## Measurement
- Eval suite per skill/level (eval/prompts-round3.jsonl extends base set).
- Real-task metrics from growth_metrics: acceptance, corrections, council
  wins, tool success, test pass — sliced by skill tag on events.
- Monthly report card: level per skill, delta, weakest three → next drills.
