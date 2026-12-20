# DevOps & databases

## Git workflow
- Small commits, imperative messages, PR = one concern; rebase vs merge per team rule, never rewrite shared history.
- Stacked PRs: retarget base after each merge; verify merged state by reading back, not assuming.
- Tags = releases; changelog from commits; signed tags/releases where distribution matters.

## CI/CD
- Pipeline: lint -> typecheck -> test -> build -> package -> sign -> publish. Fail fast, cache deps.
- Secrets in CI secret store only; least-privilege tokens; pin action versions.
- Artifacts versioned + checksummed; rollback = redeploy previous artifact, not hotfix forward blindly.

## Containers / infra
- Dockerfile: multi-stage, slim base, non-root user, .dockerignore, layer-cache friendly order.
- Compose for local stacks; healthchecks; volumes for data, env for config.
- IaC (Terraform/Pulumi): state locked + remote, plan before apply, drift detection.

## Databases
- Model for queries; normalize until it hurts, denormalize where measured.
- Indexes: composite order matters; covering indexes for hot reads; EXPLAIN ANALYZE before/after.
- Transactions: isolation levels trade consistency vs contention; retries on serialization failures.
- Migrations: expand -> migrate -> contract; never destructive in one step; backfill in batches.
- SQLite: WAL mode, single writer; Postgres: connection pooling; Redis: cache with TTL + invalidation plan.
- Backups tested by restore, not by hope; point-in-time recovery where data matters.

## Observability
- Structured logs (JSON, levels, correlation IDs), metrics (RED: rate/errors/duration), traces across services.
- Alerts on symptoms users feel, not causes; runbooks linked from alerts.
