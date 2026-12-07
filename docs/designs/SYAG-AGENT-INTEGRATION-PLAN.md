# Syag 2.0 Developer & Coding Agent Integration Plan

**Status**: Final Agent Host & MCP Contract Specification (`feat/morize-graph-evidence`)
**Verified Existing Baseline**: `syag/serve.py` (`syag-mcp` / `python -m syag.serve`), `syag/install.py` (22+ platform installers/uninstallers), `syag/hooks.py` (git hooks), `syag/__main__.py`, `scripts/verify_agent_host_contract.py` (`gemini` & `droid`), `docs/qualification/agent-host-contracts.md`
**Upstream Protocol Source**: `modelcontextprotocol/python-sdk@77001c96f9507be0f4d009b83210a384a5e08bda` (`MIT`)

---

## 1. Current Shipped Baseline vs. Planned `M5` Improvements

To avoid breaking existing integrations or overstating current shipping flags:
1. **Current MCP Entrypoints (`M0`)**: Syag does **not** have a `syag serve` or `syag mcp` CLI subcommand (`cli.py:6553-6556` exits `1`). The shipped stdio MCP server runs via console script **`syag-mcp`** (`pyproject.toml:151`) or **`python -m syag.serve`** (`syag/serve.py:4364-4434`), registering **13 MCP tools** (`serve.py:3393-3595`). Notice that 3 existing PR tools (`list_prs`, `get_pr_impact`, `triage_prs`) invoke `subprocess.run(["gh", ...])` (`syag/prs.py:149`) with no offline guard today. Adding an optional `syag serve` CLI alias and gating `gh` PR tools behind `SYAG_OFFLINE=1` / offline refusal are planned **`M5`** tasks.
2. **Current Platform Installers (`M0`)**: `syag/install.py` (`2767-3085`) already implements lock-guarded install/uninstall across 22+ platforms using **`syag install <host>`** / **`syag uninstall`** (global) or **`syag <host> install`** / **`syag <host> uninstall`** (project-scoped; `--remove` does not exist and exits `1`). Exact current writes verified on code:
   * `antigravity` (`1543-1562, 3070-3076`): installs skill to `~/.gemini/config/skills/syag/SKILL.md` (`install.py:259-260`) plus project `.agents/{rules,workflows,skills}`, and prints a manual snippet for `~/.gemini/antigravity/mcp_config.json` (using `-m syag.serve`).
   * `cursor` (`1624-1638, 2925-2930`): writes `.cursor/rules/syag.mdc` (does not write `.cursor/mcp.json`).
   * `codex` (`2116-2141, 3053-3059`): writes `AGENTS.md` + `.codex/hooks.json` (does not write `~/.codex/config.toml`).
   * `claude` (`2392-2450`): writes `CLAUDE.md`/`AGENTS.md` + `.claude/settings.json` (does not write `~/.claude.json`/`.mcp.json`).
   * `gemini` (`1191-1280`): writes `GEMINI.md` + `<project>/.gemini/settings.json` (`hooks.BeforeTool` only, no `mcpServers`).
   * `opencode` (`__main__.py:389-406, 430, 858`): writes `.opencode/plugins/syag.js` unconditionally during install; `_opencode_loads_current_plugin` runs `opencode --version` only during v1-plugin auto-refresh unless `SYAG_NO_AUTO_REFRESH=1` is set. Note: `__main__.py:862-863` still scans `$HOME` skill destinations via `_check_skill_version` even when `SYAG_NO_AUTO_REFRESH=1`.
   * Generic MCP: `.codex-plugin/plugin.json` / `.claude-plugin/plugin.json` / `syag-mcp`.
3. **Current Hook & Contract Scopes (`M0`)**: `syag/hooks.py` implements **git hooks** (`post-commit`, `post-checkout`, `post-merge`, `post-rewrite`), whereas Claude Code `PreToolUse` hooks live in `syag/install.py` (`570-623`) & `syag/cli.py` (`3738-3756`). `scripts/verify_agent_host_contract.py` currently verifies `gemini` and `droid` only.

---

## 2. Target Host Surface Matrix (`7` Priority Target Surfaces + Existing `install.py` Baseline)

The 7 priority agent host surfaces referenced across this plan are **Generic Stdio MCP** plus **6 Coding Agents (`Codex`, `Claude Code`, `Antigravity`, `Cursor`, `OpenCode`, `Gemini CLI`)**, while keeping all 16+ additional `install.py` / `tools/skillgen` platforms intact.

| Coding Agent / Host | Current Baseline (`M0` Verified) | Target MCP / Config Enhancement (`M5` Scope Only) | Stdio Transport Command |
| :--- | :--- | :--- | :--- |
| **1. Generic MCP** | `.codex-plugin/`, `.claude-plugin/`, `syag-mcp` / `python -m syag.serve` | Add optional `syag serve` CLI alias routing to `syag.serve:_main` + offline `gh` guard (`SYAG_OFFLINE=1`) | `python -m syag.serve --graph <path>` / `syag-mcp` |
| **2. Codex CLI & App** | `AGENTS.md`, `.codex/hooks.json`, skill files | Idempotent optional `~/.codex/config.toml` MCP entry patcher + contract verification | Stdio MCP + CLI JSON (`--json` gated `M2b`) |
| **3. Claude Code** | `CLAUDE.md`, `.claude/settings.json` (`PreToolUse` in `install.py`) | Optional `.mcp.json` registration helper + startup latency check (`< 150 ms`) | Stdio MCP + `PreToolUse` hook |
| **4. Antigravity (IDE/CLI)** | `~/.gemini/config/skills/syag/SKILL.md`, `.agents/{rules,workflows,skills}` + manual MCP snippet | Idempotent optional `~/.gemini/antigravity/mcp_config.json` patcher (`python -m syag.serve`) | Stdio MCP + skill workflow |
| **5. Cursor** | `.cursor/rules/syag.mdc` | Idempotent optional `.cursor/mcp.json` patcher preserving existing servers | Stdio MCP + `.mdc` rule |
| **6. OpenCode** | `.opencode/plugins/syag.js` + v1/v2 detection | Gate `_check_skill_version` (`__main__.py:862-863`) behind `SYAG_NO_AUTO_REFRESH=1` | Stdio MCP + JS plugin shim |
| **7. Gemini CLI** | `GEMINI.md`, `.gemini/settings.json` (`BeforeTool`), verified in `verify_agent_host_contract.py` | Optional idempotent `mcpServers.syag` merge preserving existing keys & hooks | Stdio MCP + `BeforeTool` hook |

---

## 3. MCP Tool Inventory & Gated Evolution

### 3.1 Existing Verified 13 MCP Tools (`syag/serve.py:3393-3595`)
All 13 shipping tools remain backward-compatible:
* Core graph & search (8): `query_graph` (default `depth=3`, `token_budget=2000`; CLI `query` defaults `depth=2`), `affected`, `get_node`, `get_section`, `get_neighbors`, `get_community`, `god_nodes`, `graph_stats`.
* Structure & PR utilities (5): `shortest_path`, `import_cycles`, plus `list_prs`, `get_pr_impact`, `triage_prs` (spawning `gh` CLI in `prs.py:149`; MUST fail fast without invoking `gh` when `SYAG_OFFLINE=1` or network isolation is active in `M5`).

### 3.2 Gated Structured Additions (`M2b` & `M3`)
1. **`compile_context` (`M2b` MCP tool / CLI `query --json --read-only`)**: Accepts `question`, `budget` (`2000` default), `depth` (`2` default), `mode` (`"hybrid"` FTS5+graph when `M2a` SQLite exists, or `"bfs"`), `tokenizer` (`"approx_char4"` default), `include_stale` (`false` default), and `read_only` (`true` default—suppressing `<out>/cache/last_query_stamp` mutation currently done unconditionally in `cli.py:1187-1196`). Emits `ContextPackV1` ([SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md) §2.3).
2. **`memory_query` (`M3` MCP tool, conditional on `M3` RFC)**: Read-only access to active workspace architectural memory (`CANDIDATE` vs `NORMATIVE` vs `NEEDS_REVALIDATION`). **Safety Invariant (`ADR-006`)**: No MCP tool or unconfirmed agent CLI call may promote assertions to `NORMATIVE` (human TTY confirmation required).

---

## 4. `M5` Host Conformance & Zero Side-Effect Verification Contract

Extending `scripts/verify_agent_host_contract.py` (`M5` gate):
1. **Round-Trip Install / Uninstall Idempotency**: Running `syag <host> install` twice against an isolated temp `HOME` & project root produces byte-identical config files on the second run; running `syag <host> uninstall` restores the exact pre-install state.
2. **Zero Side-Effect Discovery (`SYAG_NO_AUTO_REFRESH=1`)**: With `SYAG_NO_AUTO_REFRESH=1`, CLI read/index commands (`extract`, `update`, `query`, `explain`, `path`, `affected`) execute zero `$HOME` scans (fixing `__main__.py:862-863`) and zero `opencode` probes.
3. **Offline MCP Tool Loop**: Automated `stdio` round-trip (`initialize` -> `tools/list` -> `tools/call query_graph`) runs inside the Linux net/mount namespace (`SYAG_OFFLINE=1 SYAG_BACKEND=none`), confirming `list_prs` refuses cleanly offline without spawning `gh`.
4. **Skillgen Sync Check**: Preserve `python -m tools.skillgen --check` parity across all `install.py` / `skills/` targets.
