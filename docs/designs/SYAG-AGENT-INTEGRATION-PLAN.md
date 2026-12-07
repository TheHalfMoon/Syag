# Syag 2.0 Developer & Coding Agent Integration Plan

**Status**: Final Agent Host & MCP Contract Specification
**Verified Existing Baseline**: `syag/serve.py` (`mcp` stdio server + `_GraphContextCache`), `syag/install.py`, `syag/hooks.py`, `syag/__main__.py`, `scripts/verify_agent_host_contract.py`, `docs/qualification/agent-host-contracts.md`
**Upstream Protocol Source**: `modelcontextprotocol/python-sdk@77001c96f9507be0f4d009b83210a384a5e08bda` (MIT), `tobi/qmd@335195b753096a232a6a0171ec9c1e11f0d51719` (`src/mcp/server.ts` pattern reference, MIT)

---

## 1. Integration Objectives & Core Principles

Coding agents lose accuracy and burn subscriber token budgets when forced to repeatedly grep/read entire files. Syag integrates with every major local coding agent through **one unified local protocol layer** rather than fragile host-specific forks:
1. **Standardized Local Transport**: Stdio MCP server (`python -m syag serve --graph <path>`) plus deterministic non-interactive CLI flags (`--json`, `--budget`, `--depth`, `--quiet`) for shell-first agents.
2. **Zero Unsolicited Mutations**: Respect `SYAG_NO_AUTO_REFRESH=1` (prevents home-directory scans and `opencode --version` subprocess probes at `syag/__main__.py:449-456, 856-863`), support read-only operation without writing `<out>/cache/last_query_stamp`, and fail closed on ambiguous lookups (`EXIT_AMBIGUOUS = 3`) rather than guessing.
3. **Explicit Provenance & Injection Framing**: Every MCP tool output clearly distinguishes directly observed graph/source evidence (`EXTRACTED`) from heuristics (`INFERRED`) and marks stale revision items.

---

## 2. Target Host Surface Matrix

| Coding Agent / Host | Config & Discovery Path | Transport Used by Syag | Installer / Hook Verification (`syag/install.py` / `hooks.py`) | Required Host-Specific Constraint |
| :--- | :--- | :--- | :--- | :--- |
| **Model Context Protocol (Generic)** | Project `.mcp.json` or host MCP registry | Stdio (`mcp.server.stdio` from `python-sdk`) | `syag mcp` / `syag serve` | Zero stdout logging outside JSON-RPC frames; all diagnostics to `stderr` (`SYAG_LOG_STDERR`). |
| **Codex CLI & App** | `~/.codex/config.toml` / `.codex-plugin/plugin.json` + skill files | Stdio MCP + CLI JSON subcommands (`query`, `explain`, `path`, `affected`) | `syag install codex` (plus `.codex-plugin/` manifest already in repo) | Deterministic non-interactive flags; idempotent config merge preserving user tables. |
| **Claude Code** | `~/.claude.json` / `.mcp.json` + `.claude-plugin/` + pre-tool hooks (`hooks.py`) | Stdio MCP + `PreToolUse` / session guidance hooks | `syag install claude` (`scripts/verify_agent_host_contract.py`) | Bounded startup latency (< 150 ms) on hook invocation; silent no-op if `syag-out/graph.json` is absent. |
| **Antigravity (AGY / IDE)** | `~/.gemini/antigravity/` / workspace MCP config + Skill (`SKILL.md`) | Stdio MCP (`python -m syag serve`) + Agent Skill workflows | `syag install antigravity` (clean extension of `install.py`) | Compatible with plugin bundling (`plugin.json` / `skills/`), zero background HTTP listener conflicts. |
| **Cursor** | `.cursor/mcp.json` & `.cursor/rules/syag.mdc` | Stdio MCP (`mcpServers.syag`) | `syag install cursor` | Idempotent `.cursor/mcp.json` patch; workspace-relative `${workspaceFolder}` args where supported. |
| **OpenCode** | `.opencode/plugins/syag.js` or `~/.config/opencode/plugins/syag.js` + `opencode.json` | Stdio MCP + v1/v2 JS plugin shim (`__main__.py:449`) | `syag install opencode` (checked against `opencode --version` only during explicit install/refresh, bypassed when `SYAG_NO_AUTO_REFRESH=1`) | Preserve existing v1/v2 plugin detection guard; never run version probes inside benchmark or read-only modes. |
| **Gemini CLI** | `~/.gemini/settings.json` / `.gemini/settings.json` | Stdio MCP (`mcpServers.syag`) | `syag install gemini` (`scripts/verify_agent_host_contract.py`) | JSON-safe merging without clobbering unrelated `mcpServers` keys or model preferences. |

---

## 3. MCP Tool & CLI Contract Evolution (`M0` -> `M5`)

### 3.1 Existing Verified MCP Tool Surface (`syag/serve.py:3395-3515`)
All currently shipping tools remain backward-compatible across all minor releases:
* `query_graph` — BFS/DFS lexical + graph neighborhood retrieval (`depth=2` CLI / `depth=3` MCP default; unify/document explicit `depth` param).
* `affected` — Downstream/upstream impact traversal from a symbol/file seed.
* `get_node` — Single node resolution + metadata lookup (respecting cross-file ambiguity refusal).
* `get_section` — File/section slice inspection with line bounds.
* `get_neighbors` — Immediate 1-hop neighborhood inspection.
* `get_community` — Leiden/Louvain module cluster inspection.
* `god_nodes` — High-degree architectural hub listing.
* `graph_stats` — Index summary counts and build timestamp/commit metadata.

### 3.2 New Structured Tools & Flags (`M2b` & `M3` Gated Rollout)
1. **`compile_context` (`M2b`) / `syag query --json`**:
   * Accepts `question`, `budget` (default `2000`), `tokenizer` (`"approx_char4"` default), `include_stale` (`false` default), `mode` (`"hybrid"` FTS5+graph / `"bfs"` legacy), and returns `ContextPackV1` JSON (`ADR-005`).
   * Guarantees every returned snippet includes `(path, span_utf8, line_range, file_sha256, confidence)` and lists omitted/truncated candidates transparently so an agent knows whether to request an expanded slice rather than hallucinating completeness.
2. **`memory_query` & `memory_propose` (`M3`) / `syag memory ...`**:
   * Exposes read access to approved `NORMATIVE` project decisions/constraints scoped to the active repository (`Scope`), visibly separating `CANDIDATE` vs `NORMATIVE` vs `NEEDS_REVALIDATION` items.
   * Never silently promotes unapproved text inside code comments or issues into `NORMATIVE` memory.
3. **Incremental Workspace Guard Hook (`M5`)**:
   * On MCP tool invocation, checks cached `graph.json` mtime/size and SHA-256 of touched candidate files (`len <= top_10` hits, `< 2 ms` stat check), flagging any edited file immediately as `stale: true` rather than returning outdated line numbers.

---

## 4. Installer Idempotency & Host Conformance Contract

Extending `scripts/verify_agent_host_contract.py` (`M5` gate):
1. **Round-Trip Idempotency**: Running `syag install <host>` twice in a temporary fake `HOME` produces byte-identical configuration files on the second run (`mtime` unchanged or identical hash) and never deletes sibling server configs.
2. **Clean Uninstall / Rollback**: `syag install <host> --remove` restores the exact pre-install config minus the `syag` entry cleanly.
3. **Zero Side-Effect Discovery Test**: With `SYAG_NO_AUTO_REFRESH=1`, invoking any read/index CLI command (`extract`, `query`, `explain`, `path`, `affected`) under an isolated `HOME` executes **zero** writes to `HOME` and spawns **zero** `opencode` subprocesses (`strace`/mock subprocess assertion).
4. **Offline Tool Loop**: Automated MCP stdio round-trip (`initialize` -> `tools/list` -> `tools/call query_graph` -> `tools/call compile_context`) succeeds completely inside the offline namespace with `SYAG_BACKEND=none`.
