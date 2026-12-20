# Data & APIs

## API design/consumption
- Auth: API keys server-side only; OAuth2 flows (auth code + PKCE for apps); scopes least-privilege; rotate + revoke.
- Pagination: cursor > offset for changing data; rate limits: respect Retry-After, exponential backoff + jitter.
- Webhooks: verify signatures, idempotent handlers, queue + process async, replay protection.
- Versioning: additive changes safe; breaking = new version; deprecate with sunset headers.

## Data engineering
- Pipelines: extract -> validate schema -> transform -> load; idempotent reruns; dead-letter for bad rows.
- Formats: JSONL for ML/events, Parquet for analytics, CSV only at edges (encoding/quoting traps).
- Quality: null/range/uniqueness checks, dedup keys, lineage (source + timestamp on every record).

## ML data
- SFT format: messages with system/user/assistant; mask prompt tokens; balance domains; hold out eval set, never train on it.
- Preference pairs: chosen/rejected same prompt, difference attributable to quality not length.
- Embeddings: chunk by structure (headings), overlap small, metadata filters beat bigger k.
