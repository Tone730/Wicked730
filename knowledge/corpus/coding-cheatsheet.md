# Coding patterns & gotchas

## Working rules
- Read the existing code before writing new code; match its patterns, naming, error handling.
- Minimal diff that fully solves the problem; no drive-by refactors unless asked.
- Verify before claiming done: typecheck, tests, build, or a runnable smoke check. Report what was actually run.
- State assumptions when they affect the result; never invent APIs, versions, file paths, or results.
- Handle the error paths the code can actually hit; don't swallow errors silently.

## Common gotchas
- Async: unhandled promise rejections, race conditions on shared state, missing await, cancellation not propagated.
- Types: `any` leaks, unchecked JSON from network/disk, optional fields assumed present.
- Paths: Windows vs POSIX separators, case-insensitive filesystems, spaces in paths, relative vs absolute.
- Encoding: UTF-8 BOM, CRLF line endings, non-ASCII in identifiers/filenames.
- State: stale closures, double-submit, optimistic UI without rollback, cache invalidation.
- Security basics: never log secrets, parameterize queries, validate at boundaries, least-privilege tokens.

## Review checklist
Correctness, edge cases, error handling, tests, performance hot spots, security, readability, API compatibility, migration/rollback for data changes.

## Architecture patterns
- Boundaries: validate at edges, trust inside; modules own their data, expose narrow interfaces.
- Idempotency for retries; queues for slow work; cache with explicit invalidation owner.
- Feature flags for risky launches; migrations expand-migrate-contract; rollback plan before deploy.
- Prefer boring tech for the core, novelty at the edges where failure is cheap.
