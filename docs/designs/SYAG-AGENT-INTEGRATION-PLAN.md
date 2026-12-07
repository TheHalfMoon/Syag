# Syag 2.0 Developer & Coding Agent Integration Plan

**Status**: Candidate Agent Host & MCP Contract Specification (`feat/morize-graph-evidence`)
**Verified Existing Baseline**: `syag/serve.py` (`syag-mcp` / `python -m syag.serve`), `syag/install.py` (`24` host targets across `_PLATFORM_CONFIG`, `gemini`, `cursor`), `syag/hooks.py` (git hooks), `syag/__main__.py`, `scripts/verify_agent_host_contract.py` (`gemini` & `droid`), `docs/qualification/agent-host-contracts.md`
**Upstream Protocol Source**: `modelcontextprotocol/python-sdk@77001c96f9507be0f4d009b83210a384a5e08bda` (`MIT`)

---

## 1. Current Shipped Baseline vs. Post-`M0` Hardening (`M0H`) & Gated `M5`

1. **Current MCP Entrypoints (`M0`)**: Syag does **not** have a `syag serve` or `syag mcp` CLI subcommand (`cli.py:6553-6556` exits `1`). The shipped MCP server runs via console script **`syag-mcp`** (`pyproject.toml:151`) or **`python -m syag.serve`** (`syag/serve.py:4364-4434`) over **stdio** (default) or **Streamable HTTP** (`serve_http` / `--transport http`, `serve.py:4387`, documented in [README.md](../../README.md)), registering **13 MCP tools** (`serve.py:3393-3595`). Three PR tools (`list_prs`, `get_pr_impact`, `triage_prs`) invoke `subprocess.run(["gh", ...])` (`syag/prs.py:149`) with no offline guard today. In **`M0H` (Post-`M0` Hardening)**, filter these 3 network-bound PR tools out of `list_tools()` when `SYAG_OFFLINE=1` AND enforce call-time offline refusal in `prs.py`/`call_tool`; adding an optional `syag serve` CLI alias remains a later gated **`M5`** task.
2. **Current Platform Installers (`M0`)**: `syag/install.py` (`2767-3085`) implements lock-guarded installers/uninstallers across **24 targets** (`22` entries in `_PLATFORM_CONFIG` plus `gemini` and `cursor`) via `syag install <host>`, `syag uninstall`, `syag <host> install`, and `syag <host> uninstall`. `--project` is accepted on project-capable targets and rejected on `codebuddy`, `cursor`, `vscode`, `kilo`, `kiro`; `antigravity`, `amp`, `agents`, `devin`, `pi`, and `vscode` default to global user-scope writes unless `--project` is supplied (`vscode` always writes `~/.copilot/skills/syag/SKILL.md`). `syag uninstall --remove` rejects `--remove` and exits `1` (`install.py:2878-2880`), whereas per-host `syag <host> uninstall` parsers ignore trailing unknown args (`install.py:2899-3066`). Verified file writes in frozen code:
   * `antigravity` (`1543-1562, 2225-2231, 3070-3076`): global `syag antigravity install` writes `~/.gemini/config/skills/syag/SKILL.md` (`install.py:259-260`) plus `.agents/{rules,workflows}/syag.md` and prints a manual snippet for `~/.gemini/antigravity/mcp_config.json`; `--project` writes `.agents/skills/syag/SKILL.md` + `.agents/{rules,workflows}/syag.md`.
   * `cursor` (`1624-1638, 2925-2930`): writes `.cursor/rules/syag.mdc` (does not write `.cursor/mcp.json`).
   * `codex` (`2116-2141, 3053-3059`): writes `AGENTS.md` + `.codex/hooks.json` (does not write `~/.codex/config.toml`).
   * `claude` (`2392-2450`): writes `CLAUDE.md`/`AGENTS.md` + `.claude/settings.json` (does not write `~/.claude.json`/`.mcp.json`).
   * `gemini` (`1191-1280`): writes `GEMINI.md` + `<project>/.gemini/settings.json` (`hooks.BeforeTool` only, no `mcpServers`).
   * `opencode` (`install.py:1135-1136, 1995-2007, 2137-2138`; `__main__.py:389-431, 858`): `syag opencode install` writes `.opencode/plugins/syag.js`; during normal CLI runs, `_opencode_loads_current_plugin` / `_refresh_v1_opencode_plugins` skips probes when `SYAG_NO_AUTO_REFRESH=1`, while `__main__.py:862-863` still calls `_check_skill_version` across `$HOME` `_skill_platforms()`. **`M0H` Task**: gate `__main__.py:862-863` `_check_skill_version` behind `SYAG_NO_AUTO_REFRESH=1` (Cross-Cutting CLI Hardening).
   * Generic MCP: `.codex-plugin/plugin.json` / `.claude-plugin/plugin.json` / `syag-mcp`.
3. **Current Hook & Contract Scopes (`M0`)**: `syag/hooks.py` implements **git hooks** (`post-commit`, `post-checkout`, `post-merge`, `post-rewrite`), whereas Claude Code `PreToolUse` hooks live in `syag/install.py` (`570-623`) & `syag/cli.py` (`3738-3756`). `scripts/verify_agent_host_contract.py` currently verifies `gemini` and `droid` only.

---

## 2. Target Host Surface Matrix (`7` Priority Target Surfaces + Existing `18` `install.py` Hosts)

The 7 priority agent host surfaces referenced across this plan are **Generic MCP (`stdio` default + HTTP)** plus **6 Coding Agents (`Codex`, `Claude Code`, `Antigravity`, `Cursor`, `OpenCode`, `Gemini CLI`)**, while keeping all 18 additional `install.py` / `tools/skillgen` platforms intact.

| Coding Agent / Host | Current Baseline (`M0` Verified) | `M0H` Hardening vs. Gated `M5` Enhancement (`M5` Triggered Only by Documented Host Friction RFC) | Primary Transport |
| :--- | :--- | :--- | :--- |
| **1. Generic MCP & CLI** | `.codex-plugin/`, `.claude-plugin/`, `syag-mcp` / `python -m syag.serve` (`stdio` + `--transport http`) | **`M0H`**: Gate `_check_skill_version` (`__main__.py:862-863`) behind `SYAG_NO_AUTO_REFRESH=1`; filter & refuse `gh` PR tools under `SYAG_OFFLINE=1`. **`M5`**: Optional `syag serve` CLI alias routing to `syag.serve:_main` | Stdio MCP (`--transport http` optional) |
| **2. Codex CLI & App** | `AGENTS.md`, `.codex/hooks.json`, skill files | **`M5` (Optional `--write-mcp-config`)**: Print snippet by default, or append an isolated `[mcp_servers.syag]` TOML block to `~/.codex/config.toml` only when absent (zero external TOML writer dependency beyond stdlib) | Stdio MCP + CLI `--json` (`M2b`) |
| **3. Claude Code** | `CLAUDE.md`, `.claude/settings.json` (`PreToolUse`) | **`M5`**: Optional idempotent `.mcp.json` helper + startup latency check (`< 150 ms`) | Stdio MCP + `PreToolUse` hook |
| **4. Antigravity (IDE/CLI)** | Global `~/.gemini/config/skills/syag/SKILL.md` + `.agents/{rules,workflows}`; `--project` `.agents/skills`; manual MCP snippet | **`M5`**: Preserve snippet-first default; opt-in `--write-mcp-config` idempotent `~/.gemini/antigravity/mcp_config.json` JSON patcher (`python -m syag.serve`) | Stdio MCP + skill workflow |
| **5. Cursor** | `.cursor/rules/syag.mdc` | **`M5`**: Opt-in idempotent `.cursor/mcp.json` JSON patcher preserving existing servers | Stdio MCP + `.mdc` rule |
| **6. OpenCode** | `.opencode/plugins/syag.js` + v1/v2 auto-refresh | Remains `.opencode/plugins/syag.js`-based (no separate MCP JSON patcher planned; global `_check_skill_version` fixed in row 1 **`M0H`**) | Stdio MCP + JS plugin shim |
| **7. Gemini CLI** | `GEMINI.md`, `.gemini/settings.json` (`BeforeTool`), verified in `verify_agent_host_contract.py` | **`M5`**: Opt-in idempotent `mcpServers.syag` JSON merge preserving existing keys & hooks | Stdio MCP + `BeforeTool` hook |

---

## 3. MCP Tool Inventory & Gated Evolution

### 3.1 Existing Verified 13 MCP Tools (`syag/serve.py:3393-3595`)
All 13 shipping tools remain backward-compatible in online mode:
* Core graph & search (8): `query_graph` (default `depth=3`, `token_budget=2000`; CLI `query` defaults `depth=2`), `affected`, `get_node`, `get_section`, `get_neighbors`, `get_community`, `god_nodes`, `graph_stats`.
* Structure & PR utilities (5): `shortest_path`, `import_cycles`, plus `list_prs`, `get_pr_impact`, `triage_prs` (spawning `gh` CLI in `prs.py:149`; in **`M0H`**, omitted from `list_tools()` AND refused in `call_tool` when `SYAG_OFFLINE=1`).

### 3.2 Gated Structured Additions (`M2b` & Conditional `M3`)
1. **`compile_context` (`M2b` MCP tool / CLI `query --json --read-only`)**: Accepts `question`, `budget` (`2000` default), `depth` (`2` default), `mode` (`"hybrid"` FTS5+graph when `M2a` SQLite exists, or `"bfs"`), `tokenizer` (`"approx_char4"` default), `include_stale` (`false` default), and `read_only` (`true` default). Emits `ContextPackV1` ([SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md) §2.3). *(Suppressing `<graph_parent>/cache/last_query_stamp` on `--read-only` is handled independently in **`M0H`** at `cli.py:1187-1196`.)*
2. **`memory_query` (`M3` MCP tool, conditional on `M3` RFC)**: Read-only access to active workspace architectural memory (`CANDIDATE` vs `NORMATIVE` vs `NEEDS_REVALIDATION`). **Safety Invariant (`ADR-006`)**: No MCP tool or unconfirmed agent CLI call may promote assertions to `NORMATIVE` (human TTY confirmation required).

---

## 4. `M0H` & `M5` Host Conformance & Zero Side-Effect Verification Contract

Extending `scripts/verify_agent_host_contract.py`:
1. **`M0H` Zero Side-Effect Discovery (`SYAG_NO_AUTO_REFRESH=1`)**: With `SYAG_NO_AUTO_REFRESH=1`, CLI read/index commands (`extract`, `update`, `query`, `explain`, `path`, `affected`) execute zero `$HOME` scans (fixing `__main__.py:862-863`) and zero `opencode` probes; `--read-only` query skips writing `last_query_stamp`.
2. **`M0H` Offline MCP Tool Loop**: Automated `stdio` round-trip (`initialize` -> `tools/list` -> `tools/call query_graph`) runs inside the Linux net/mount namespace (`SYAG_OFFLINE=1 SYAG_BACKEND=none`), confirming `list_prs`, `get_pr_impact`, and `triage_prs` are absent from `tools/list` AND fail closed if directly called without spawning `gh`.
3. **`M5` Round-Trip Install / Uninstall Idempotency**: Running `syag <host> install` twice against an isolated temp `HOME` & project root produces byte-identical config files on the second run; running `syag <host> uninstall` restores exact pre-install state.
4. **Skillgen Sync Check**: Preserve `python -m tools.skillgen --check` parity across all `install.py` / `skills/` targets.
