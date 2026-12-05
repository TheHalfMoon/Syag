## syag

This project has a knowledge graph at syag-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/syag`, use the installed syag skill or instructions before doing anything else.

Rules:
- When syag-out/graph.json exists, run `syag query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `syag path "<A>" "<B>"` for relationships and `syag explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `syag section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- Dirty syag-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip syag. Only skip syag if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If syag-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read syag-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `syag update .` to keep the graph current (AST-only, no API cost).
- A committed syag-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
