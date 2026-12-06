## syag

This project has a syag knowledge graph at syag-out/.

Rules:
- When working on Syag itself, use the repository's existing Syag guidance. For codebase questions, prefer scoped graph queries where available; use the report for broad orientation. Do not use the graph as evidence when the task concerns the graph's correctness itself.
- If syag-out/wiki/index.md exists, navigate it instead of reading raw files
- After modifying code files in this session, run `syag update .` to keep the graph current (AST-only, no API cost)

## Local-first cost boundary
- Follow docs/ZERO_COST.md for new features, dependencies, tests and release proposals.
- No mandatory maintainer-funded hosting, inference, storage, per-user compute or paid CI.
- Keep deterministic workflows local; optional remote providers must be explicitly user-configured and user-funded.
- Future paid subscriptions may fund distribution or separately licensed value, but must not introduce mandatory operating spend. Do not alter existing license rights.
