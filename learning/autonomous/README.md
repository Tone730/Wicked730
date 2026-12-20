# Autonomous learning daemon — 24/7 teacher-powered growth (round 5)

Wicked730 learns constantly on its own, apart from learning from Rafael's
chats: verified keyless/free teacher APIs teach it around the clock.

## Teacher redundancy (no single point of failure)
Primary + backups across different providers/infrastructure, automatic
failover mid-session (events are written incrementally, cursor persists,
progress is never lost):
1. **OVHcloud anonymous** (primary; strong models, per-model limits, model rotation)
2. Pollinations Classic (fallback; currently broken upstream, health-gated)
3. LLM7 keyless (last resort, long backoff)
4. Free-tier keys if present: Groq / Cerebras / OpenRouter free / Google AI
   Studio / Scaleway / Pollinations key
5. AI Horde anonymous (opt-in, slow volunteer queue, synthetic only)
6. Local Ollama self-study (always available, fully private)

Health monitoring: per-teacher ok/fail, cooldowns, Retry-After backoff,
alerts in state, `--reverify` catalog checks (dead teachers auto-demoted,
router fails over), `--status`, `--coverage`. Registry + evidence:
`learning/teachers.json`, `docs/keyless-teachers.md`.

## 24/7 design
- Modes: `always-on` (default), `scheduled`, `manual` (config.json).
- Full curriculum rotation + frontier expansion topics (new domains beyond
  current skills) + knowledge-corpus questions + weakness drills.
- Pacing: requests spread across the day within documented limits, slower
  at night, aggressive caching (same question never asked twice), daily
  budget caps. Background priority: never blocks Rafael's own use; local
  fallback is idle-only self-study.
- Resume after restart: state/cursor/quota/coverage persist in `state/`.
- Pause/resume: `daemon.py --pause|--resume` (or AbyssCode toggle later).

## Knowledge expansion tracking
Coverage map per skill/topic (events, verified, last learned), frontier
covered vs pending, weakest skills, growth log (`state/growth.jsonl`):
`daemon.py --coverage`.

## Run
```bash
python3 daemon.py --once              # one cycle now
python3 daemon.py --loop              # 24/7 autonomous learning
python3 daemon.py --once --mock       # offline test
python3 daemon.py --status|--coverage|--reverify|--pause|--resume
python3 ../scripts/distill_filter.py state/events.jsonl -o state/sft.jsonl
```
Data collection is automatic. Adapter training/promotion requires Rafael
approval by default (`approval_required_for_training: true`).

Privacy: synthetic curriculum questions only leave the machine; secrets/
personal patterns blocked; chats/vault/code/pictures never sent to free
teachers by default. See docs/keyless-teachers.md.
