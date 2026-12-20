# Languages & frameworks cheat sheet

## TypeScript / JavaScript
- Strict mode on; `unknown` over `any` at boundaries; narrow with type guards / zod-style schemas.
- ESM vs CJS interop is the #1 import bug: check package.json `type`, file extensions in ESM imports.
- Async: always handle rejection; `Promise.all` fails fast, `allSettled` collects; AbortController for cancellation.
- Node: streams for big files, worker_threads for CPU, never block the event loop with sync IO in servers.
- React: state colocated, effects for syncing external systems only, keys stable, memoize by measurement not habit.
- Electron: main/renderer split, contextIsolation on, IPC typed channels, never expose raw ipcRenderer.

## Python
- Type hints + dataclasses/pydantic at boundaries; virtualenv per project; pin deps.
- Generators/streaming for large data; `pathlib` over string paths; f-strings; context managers for resources.
- Asyncio: one event loop, don't mix blocking calls; `asyncio.gather` with return_exceptions when partial failure OK.
- Packaging: pyproject.toml, console entry points; test with pytest, fixtures over setup boilerplate.

## Rust / Go / C-family
- Rust: ownership first, clone late; `Result` + `?`, thiserror for libs, anyhow for apps; clippy clean.
- Go: errors are values, wrap with %w; goroutines need cancellation (context); interfaces small and consumer-defined.
- C/C++: RAII, smart pointers, sanitizers (ASan/UBSan) in debug, no raw new/delete in new code.

## Web frameworks
- Next.js: server components by default, client only for interactivity; cache/revalidate deliberately.
- APIs: REST resource nouns, correct status codes, idempotency keys for POST retries, pagination cursors.
- Auth: sessions vs JWT tradeoffs; httpOnly cookies for browsers; never store tokens in localStorage for sensitive apps.
- DB access: parameterized queries always; migrations reversible; indexes match query patterns, EXPLAIN before guessing.

## Shell / PowerShell
- Quote variables; `set -euo pipefail` in bash scripts; check exit codes of pipelines.
- PowerShell: objects not text; `-ErrorAction Stop` where failure matters; execution policy awareness on Windows.
- Cross-platform scripts: detect OS, path separators, line endings; test on Rafael's Windows reality, not just Linux.
