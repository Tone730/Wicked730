# Debugging playbook

## Loop
1. Reproduce reliably; shrink to the smallest failing case.
2. Read the actual error + stack; identify the first wrong thing, not the loudest symptom.
3. Form one hypothesis; test it with the cheapest experiment (log, bisect, isolate).
4. Fix root cause, not symptom; add a regression test when the code has tests.
5. Verify the fix + nearby behavior; check for the same bug elsewhere.

## Techniques
- Bisect (git bisect / binary-search inputs), delta debugging, rubber-duck the data flow.
- Compare working vs broken: versions, env, config, inputs, timing.
- Instrument boundaries: inputs/outputs of the failing unit before reading its internals.
- Heisenbugs: add logging that doesn't change timing; check concurrency, caching, uninitialized state.

## Error/fix memory
Every solved bug becomes a learning event: symptom, root cause, fix, how it
was verified. Recurring patterns promote into knowledge packs and adapter data.

## By symptom
- Works locally, fails in prod: env/config diff, case-sensitive paths, timezone, missing migration, stale cache.
- Intermittent: race, shared state, clock, network retry storms, resource exhaustion (fds, connections, memory).
- Slow: profile first (CPU vs IO vs lock), check N+1 queries, unbounded lists, missing indexes, chatty IPC.
- Wrong output, no error: stale state, cache, off-by-one, encoding, silent fallback swallowing the real error.
- Tool/agent loops: missing stop condition, result not fed back, schema mismatch, context overflow compaction losing state.
