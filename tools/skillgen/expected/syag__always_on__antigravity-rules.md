---
trigger: always_on
description: Consult the syag knowledge graph at syag-out/ for codebase and architecture questions.
---

## syag

This project has a syag knowledge graph at syag-out/.

Rules:
- For codebase or architecture questions, when `syag-out/graph.json` exists, first run `syag query "<question>"` (CLI) or `query_graph` (MCP). Use `syag path "<A>" "<B>"` / `shortest_path` for relationships and `syag explain "<concept>"` / `get_node` for focused concepts. When the answer is under a Markdown heading, `syag section "<heading>"` / `get_section` returns that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than `GRAPH_REPORT.md` or raw grep output.
- If syag-out/wiki/index.md exists, navigate it instead of reading raw files
- Read syag-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context
- After modifying code files in this session, run `syag update .` to keep the graph current (AST-only, no API cost)
