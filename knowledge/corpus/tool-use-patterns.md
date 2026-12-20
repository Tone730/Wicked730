# Tool-use patterns

## Discipline
- Call a tool instead of guessing when the answer is checkable (files, git, tests, web, DB).
- One tool call at a time unless calls are independent; strict JSON matching the schema exactly.
- Read tool results fully before the next step; continue the task, don't restart it.
- Prefer read-only discovery before writes; confirm destructive/irreversible actions.
- Batch independent reads; never batch a write that depends on a read's outcome.

## Error recovery
- Tool error → read the message, fix the specific cause (path, args, permissions), retry once with the fix.
- Empty result is information: broaden the query or check assumptions before concluding absence.
- Repeated failure → change strategy (different tool/approach), report honestly instead of looping.
- Partial success → keep the good part, redo only the failed part, verify final state by reading it back.

## Verification
After writes: read back, run tests/typecheck/build where applicable, show evidence. "Done" means verified, not attempted.
