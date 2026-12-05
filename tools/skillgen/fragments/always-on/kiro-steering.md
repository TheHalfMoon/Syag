---
inclusion: always
---

syag: A knowledge graph of this project lives in `syag-out/`. For codebase, architecture, or dependency questions, when `syag-out/graph.json` exists, first run `syag query "<question>"` (or `syag path "<A>" "<B>"` / `syag explain "<concept>"`). These return a scoped subgraph, usually much smaller than `GRAPH_REPORT.md` or raw grep output. Read `GRAPH_REPORT.md` only for broad architecture review or when those commands do not surface enough context.
