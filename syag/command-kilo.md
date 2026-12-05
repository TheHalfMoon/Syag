---
description: Build or query a syag knowledge graph
---

Invoke the `syag` skill immediately.

Pass the full `/syag` argument string through unchanged.
If no arguments were supplied, treat the target path as `.`.

Examples:
- `/syag`
- `/syag src --update`
- `/syag query "what connects auth to billing?"`

Do not answer from raw files before handing off to the `syag` skill.
