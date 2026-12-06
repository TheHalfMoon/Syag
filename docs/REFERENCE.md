# Syag technical reference

Local open-source product. Install from the verified GitHub release; external service features are opt-in and may incur costs. Use `SYAG_BACKEND=none` for strictly deterministic code-only use. The examples refer to the licensed source snapshot, adapted to Syag. No inherited benchmark or hosted-service achievement is claimed.

## What it does

What you get out of the box:

| Capability | What you get |
|---|---|
| **Most-connected components** | The concepts everything flows through, the hubs of the graph (also called *god nodes*) |
| **Subsystems** | The graph split into cohesive groups (Leiden *communities*), each with an LLM-free label |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` resolved across ~40 languages via tree-sitter AST |
| **Query, path, explain** | Ask a question, trace the path between two things, or explain one concept, all against `graph.json` |
| **Rationale + doc refs** | `# NOTE:` / `# WHY:` comments and ADR/RFC citations become first-class nodes linked to the code |
| **Beyond code** | Docs, PDFs, images, and video/audio all map into the same graph |
| **Local-first** | Code is parsed locally with tree-sitter (no LLM, nothing leaves your machine); only the semantic pass over docs/media calls a backend, when you select or auto-detect a backend |

---

## When to reach for Syag

Reach for the graph when you need to understand a codebase, not just read through it:

| Situation | What to ask Syag |
|---|---|
| Joining an unfamiliar project | "Explain how the main components connect." |
| Changing a shared component | "Trace its callers and dependencies." |
| Investigating a bug | "Show the path between this endpoint and storage." |
| Revisiting previous work | "Find the relevant design decisions and notes." |

---

## Prerequisites

| Requirement | Minimum | Check | Install |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**macOS quick install (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows quick install:**
```powershell
winget install astral-sh.uv
```

**Ubuntu/Debian:**
```bash
# uv manages its own Python, so this is the only step you need:
curl -LsSf https://astral.sh/uv/install.sh | sh
# or use the system Python with pipx:
sudo apt install python3 python3-pip pipx
```

---

## Install

> Official source: [TheHalfMoon/Syag](https://github.com/TheHalfMoon/Syag). Use the tagged Git source or [verified release assets](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0). PyPI is not published.

```bash
uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"   # recommended, isolated env (if 'syag' isn't found after, run: uv tool update-shell)
pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"      # alternative
pip install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"       # may need PATH setup, see Troubleshooting below
```

Then run `syag install --platform <name>` for the assistant you use (the bare command defaults to Claude Code). Open your AI assistant and type `/syag .`

To install the assistant skill into the current repository instead of your user
profile, add `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Project-scoped installs write under the current directory, for example
`.claude/skills/syag/SKILL.md` or `.agents/skills/syag/SKILL.md` (plus a
`references/` sidecar the skill loads on demand), and
print a `git add` hint for files that can be committed.
Per-platform commands that support project-scoped installs accept the same flag,
for example `syag claude install --project` or `syag codex install --project`.

> [!TIP]
> Hitting `command not found`, a `pip`-on-Mac/Windows issue, PowerShell quoting, `uvx` usage, git-hook PATH quirks, or strict mode? See **[Installation](USER_GUIDE.md)** and **[Troubleshooting](USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (invoke with `$syag`) |
| OpenCode | `syag install --platform opencode` |
| Kilo Code | `syag install --platform kilo` |
| GitHub Copilot CLI | `syag install --platform copilot` |
| VS Code Copilot Chat | `syag vscode install` |
| Aider | `syag install --platform aider` |
| OpenClaw | `syag install --platform claw` |
| Factory Droid | `syag install --platform droid` |
| Trae | `syag install --platform trae` |
| Trae CN | `syag install --platform trae-cn` |
| Gemini CLI | `syag install --platform gemini` |
| Hermes | `syag install --platform hermes` |
| Kimi Code | `syag install --platform kimi` |
| MiniMax Code | `syag install --platform minimax` |
| Amp | `syag amp install` |
| Agent Skills (cross-framework) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` for the native guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |
| Google Antigravity (Windows) | `syag antigravity install` (auto-detected on Windows) |

Codex users also need `multi_agent = true` under `[features]` in `~/.codex/config.toml` for parallel extraction. CodeBuddy uses the same Agent tool and PreToolUse hook mechanism as Claude Code. Factory Droid uses the `Task` tool for parallel subagent dispatch. OpenClaw and Aider use sequential extraction (parallel agent support is still early on those platforms). Trae uses the Agent tool for parallel subagent dispatch and does **not** support `PreToolUse` hooks, so AGENTS.md is the always-on mechanism.

`--platform agents` (alias `--platform skills`) targets the generic cross-framework [Agent-Skills](https://github.com/anthropics/skills) locations: the spec's user-global `~/.agents/skills/` (read by `npx skills` and spec-compliant frameworks) for a global install, and `./.agents/skills/` for a project (`--project`) install. The bare `syag install` stays single-platform (Claude Code) by design: use the named `agents` platform when you want the skill discoverable by any framework that reads `.agents/skills`.

Claude Code's `syag install --project --strict` makes Read and dedicated Grep share one denial per session unless a recent graph query has oriented the agent (default 30 minutes). A Grep over a directory needs no indexed-file match; a Grep pinned to a single file is denied only when the graph indexes that file, as with Read. External and graph-output Grep targets produce neither a deny nor a nudge, in soft mode as well as strict mode, matching Read's scope. A graph marked `needs_update` never triggers a Grep denial. Bash searches and Glob stay advisory. `SYAG_HOOK_STRICT=1` enables the policy without reinstalling; `SYAG_HOOK_STRICT=0` disables it even when installed with `--strict`. Existing strict installs need a reinstall to add the search hook's `--strict` flag, or the environment override. Soft nudges are capped per session (`SYAG_HOOK_NUDGE_CAP`, default 5). After a context compaction, a `SessionStart` hook (matcher `compact`) resets that budget, the subagents' budgets and the strict denial, since the compacted context no longer holds the earlier nudges.

Pi has no `PreToolUse` hook, so `syag pi guard install` registers a native Pi extension (via Pi's own `pi install <package directory>`) that runs the installed `syag hook-guard` before Pi's `read`, `grep`, `find` and search-style `bash` calls. Fresh/stale graph decisions and the `SYAG_HOOK_STRICT=1` once-per-session denial shared by indexed Read and dedicated Grep come from that same policy, so Pi matches Claude Code's hook behavior; Bash and file listing remain advisory. Guidance arrives as a `<system-reminder source="syag">` steering message. It needs Pi 0.58.4 or newer: earlier versions let a steering message skip the rest of a parallel tool-call batch. The package ships inside the Syag installation, so install Syag persistently (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` or `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, not `uvx`), restart Pi after installing or upgrading, and remove it with `syag pi guard uninstall`. Only local file targets are inspected; the hook needs `syag` on an absolute `PATH` entry outside the project, is bounded to a two-second, 256 KiB-in/64 KiB-out call, and fails open. The same package also loads in [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. The registered path contains the Python version and venv, so re-run `syag pi guard install` after changing either, and remove the old entry with `pi remove <old path>`.

> Codex uses `$syag` instead of `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | What it adds | Install |
|---|---|---|
| `pdf` | PDF extraction | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx` and `.xlsx` support | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets rendering | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Video/audio transcription (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `watch` | Auto-rebuild on file changes (`syag watch`) | `uv tool install "syag[watch] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j push support | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB push support | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG graph export | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden community detection (graspologic on Python < 3.13; native backend on 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama local inference | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-compatible APIs | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, uses `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (uses IAM, no API key) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, uses `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL schema extraction | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live PostgreSQL introspection (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST extraction (may need a C compiler + `python3-dev` if no wheel matches your platform) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST extraction | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST extraction (more accurate `calls`/`inherits` edges; falls back to a regex extractor when absent) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST extraction | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST extraction | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource` extraction (suites, test cases, keywords, keyword-call and resource/library import edges) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Chinese query segmentation (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Everything above | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Make your assistant always use the graph

Run this once in your project after building a graph:

Run `syag <platform> install` once in your project, for example `syag claude install` or `syag codex install` (or `syag install --platform <name>`).

This writes a small config file that tells your assistant to consult the knowledge graph for codebase questions, preferring scoped queries like `syag query "<question>"` over reading the full report or grepping raw files.

- **Hook platforms** (Claude Code, Gemini CLI): a hook fires automatically before search-style tool calls (and, on Claude Code, before reading source files one by one via the Read/Glob tools, or via `cat`, `head`, `tail`, `sed -n` and similar readers in Bash) and nudges your assistant toward the graph path.
- **Instruction-file platforms** (Codex, OpenCode, Cursor, etc.): persistent instruction files (`AGENTS.md`, `.cursor/rules/`, etc.) provide the same query-first guidance.

`GRAPH_REPORT.md` is still available for broad architecture review.

Exactly which files each platform writes (CodeBuddy's `CODEBUDDY.md` + `PreToolUse` hooks, Codex's `AGENTS.md`, Kilo's native `.kilo` plugin, Cursor's `alwaysApply` rule, and so on) is covered in **[Always-on setup](USER_GUIDE.md)**.

To remove syag from all platforms at once: `syag uninstall` (add `--purge` to also delete `syag-out/`). Or use the per-platform command (e.g. `syag claude uninstall`).

### CLI skills or MCP instructions?

The instructions installed by `syag install` and those supplied with a Syag MCP connection describe different ways to query a graph:

| Setup | Guidance to use | Query access |
|---|---|---|
| Local CLI and installed assistant skill | The platform instructions written by `syag install` | Run `syag query`, `syag path`, and `syag explain` against the local graph (`syag-out/` by default). |
| Connected Syag MCP server | The connection's instructions and the tools listed by that server | Call the listed MCP tools against the graph served by that connection. Tool names and descriptions come from the server. |

Both encourage scoped graph queries before broad source searches. Choose the instructions that match the tools your assistant can actually access; neither block establishes a universal precedence rule for your assistant's instruction files. If you use both integrations, identify which graph each queries and choose a primary query path instead of copying two unconditional instruction blocks into `AGENTS.md`.

`syag install` installs the local assistant integration; it does not establish an MCP connection. An MCP client does not need to run local CLI queries to use its connected server. A locally hosted server still needs its own Syag installation and graph, while a hosted connection may serve a graph that is not present in the client's working directory. If the expected tools are missing, check the relevant CLI installation or MCP connection rather than treating the other setup's instructions as interchangeable.

---

## Connect your agent over MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Tool | What it does |
|---|---|
| `query_graph` | Ask a question in natural language, get back the relevant subgraph; pass `seeds` to start from known nodes |
| `affected` | Reverse traversal: what breaks if you change a node, symbol, or file |
| `shortest_path` | Trace how two nodes connect |
| `get_node` / `get_neighbors` | Look up a node and what it touches |
| `get_community` / `god_nodes` | Detected clusters and the most-connected hubs |
| `get_section` | Read a labeled region of the graph |
| `graph_stats` | Size, languages, and edge breakdown of the graph |

The server also exposes PR tooling (`list_prs`, `get_pr_impact`, `triage_prs`) so your agent can review pull requests with graph context.

---

## What's in the report

`GRAPH_REPORT.md` summarizes the most-connected components, subsystems, and key paths for broad architecture review. How the graph is built and what it contains: **[How syag works](USER_GUIDE.md)**.

---

## What files it handles: ~40 languages

syag parses ~40 programming languages locally with tree-sitter AST, and maps docs, PDFs, images, and audio/video through an optional semantic pass. Full list: **[Supported inputs](USER_GUIDE.md)**.

---

## Common commands

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # more granular subsystems
/syag . --cluster-only --exclude-hubs 99     # suppress utility super-hubs from most-connected-component rankings
/syag . --no-viz               # skip the HTML, just the report + JSON
/syag . --wiki                 # build a markdown wiki from the graph
syag export callflow-html      # Mermaid architecture/call-flow HTML (auto-regenerates on every git commit if hook is installed)

/syag query "what connects auth to the database?"
/syag path "UserService" "DatabasePool"
/syag explain "RateLimiter"

/syag add https://arxiv.org/abs/1706.03762   # fetch a paper and add it
/syag add <youtube-url>                       # transcribe and add a video

syag hook install              # auto-rebuild on commit + branch checkout (run `syag update .` after `git pull`: see "Recommended workflow" below)
syag merge-graphs a.json b.json              # combine two graphs

syag prs                       # PR dashboard: CI state, review status, worktree mapping
syag prs 42                    # deep dive on PR #42 with graph impact
syag prs --triage              # AI ranks your review queue (uses whatever backend is configured)
syag prs --conflicts           # PRs sharing graph subsystems: merge-order risk
```

See the [full command reference](#full-command-reference) below.

---

## Labeling and rendering limits

- **`--batch-size`**: 100 communities per labeling call by default, sized for a ~16k-token context (~150 tokens/community). Use `--batch-size 40` for an 8k window. Context overflow is not split-retried; failed batches keep hub-derived names.
- **`--missing-only`**: `label --missing-only` keeps existing labels and names only unnamed / `Community N` entries. Use `label` (full relabel) to refresh names after the community set changes.
- **`.syag_labels.json.sig`**: records the community membership signature; labels survive a re-cluster only while it matches.
- **`export html`**: 5,000-node default; above it syag renders an aggregated community view. Use `--node-limit N`. `SYAG_VIZ_NODE_LIMIT` / `.syagrc` `viz_node_limit=N` apply to `cluster-only`, `update`, `watch`, and hooks, not `export html`.
- **Leiden fallback**: without the `leiden` extra, clustering silently uses networkx Louvain. Switching later reshuffles every community, so plan a full relabel.

---

## Ignoring files

syag honors `.gitignore` and supports `--exclude` patterns and a project `.syagignore`. Details: **[Configuration](USER_GUIDE.md)**.

`syag extract` reports paths skipped by ignore rules, with up to three sorted examples relative to
the scan root. Each pruned directory counts once; its contents are not enumerated. Default noise
directories such as `node_modules` are excluded from this summary. If source is missing, review the
ignore rules. `--no-gitignore` bypasses VCS ignore rules only; `.syagignore` and `--exclude`
remain effective.

In an npm monorepo, each scanned `package.json` can contribute dependency nodes
to the graph, including in code-only mode. To leave those manifests out of the
graph while keeping workspace source files, run
`syag extract . --code-only --exclude 'package.json'`. For a shared project
rule, add `package.json` on its own line in the root `.syagignore`.
The basename matches both the root manifest and manifests in nested packages.
Syag already skips `package-lock.json`, `pnpm-lock.yaml`, and `yarn.lock` as graph inputs.

## Project configuration

Create a `.syagrc` in the scan root for settings that belong to the project rather than to one run. One `key=value` per line; lines beginning with `#` are comments.

Smarty templates (`.tpl`) enter the document pipeline by default. If your project
uses that suffix for source code, set its language as shown below.

**Ambiguous extensions.** Some extensions mean different languages in different projects: `.inc` is PHP on pfSense, Pascal in a Delphi tree, SQL or assembly elsewhere; `.h` is C or C++; `.m` is Objective-C or MATLAB. syag has to pick one global default, and when it picks wrong the file does not fail: it parses as the wrong language and yields a handful of incidental nodes, so the graph looks populated while the real symbols are missing. Declare what the extension means in your repo:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

The declaration flows through classification, extractor selection, grammar and resolution, imports, `syag watch`, and the AST cache (a file re-parsed under a different language never reuses the old entry), and the same `.syagrc` is read by `extract`, `update`, the hooks, the MCP server, and the `/syag` skill. A typo is reported once on stderr and the scan continues with the defaults. How declarations interact with caching, incremental rebuilds, and import resolution: **[Configuration](USER_GUIDE.md)**.

**Query defaults.** Set `query_budget` to a positive integer and `query_depth` to an integer from 1 to 6:

```ini
query_budget=4000
query_depth=3
```

For `syag query`, explicit `--budget N` / `--budget=N` and `--depth N` / `--depth=N` override these settings independently. Without a project setting or explicit option, the defaults remain budget 2000 and depth 2. These keys do not change the MCP server's defaults.

Set `demote_docs=false` (alias `query_demote_docs`; accepts `true`/`false`, `1`/`0`, `yes`/`no`, `on`/`off`) to turn off document demotion in `syag query` by default. `--demote-docs` / `--no-doc-demotion` on the command line override it.

To exclude test files and generated sources from a traversal, run
`syag query "transport" --no-tests --exclude '^src/generated/'`.
`--no-tests` uses Syag's test-path conventions. Each `--exclude` is a
regular expression matched against the source path with forward slashes.
Excluded nodes cannot serve as seeds or connect other results.

Settings come from the project owning the selected `--graph`, even when the command runs from another directory. An existing absolute directory in the graph's sibling `.syag_root` marker identifies that project. Otherwise a matching relative `SYAG_OUT` suffix identifies it; absolute, empty, traversal-containing or nonmatching output paths fall back to the graph file's directory. Relative markers are ignored.

The query command always reads that project's `.syagrc`. An invalid recognized setting or an unreadable file produces one stderr warning and discards all project settings for that query; explicit options still apply. The settings parser stays strict for its other callers. Existing explicit budget values retain their behavior; persisted `query_budget` values must be positive.

---

## Team setup

Commit or share the graph so your whole team queries the same context, and review pull requests with graph context. See **[Share context with your team](USER_GUIDE.md)** and **[Review pull requests](USER_GUIDE.md)**.

---

## Using the graph directly

Beyond your AI assistant, query `graph.json` straight from the CLI with `syag query`, `syag path`, and `syag explain`. A name that matches several nodes is refused with the candidates listed rather than guessed. Scripts can read the outcome from the exit code: `0` an answer, `3` an ambiguous name, `4` no matching node. See **[Ask better graph questions](USER_GUIDE.md)** and the **[query reference](USER_GUIDE.md)**.

---

## Environment variables

Backends, API keys, hook behavior, and tuning are controlled by environment variables. Full table: **[Configuration](USER_GUIDE.md)**.

- **Claude API prompt caching**: `SYAG_CLAUDE_PROMPT_CACHE` controls system-prompt caching for `--backend claude`. Unset or blank keeps caching enabled; `1`, `true`, `yes`, or `on` explicitly enables it, and `0`, `false`, `no`, or `off` disables it (case-insensitive, surrounding whitespace ignored). Invalid values raise an error before sending a request. For example, run `SYAG_CLAUDE_PROMPT_CACHE=0 syag extract . --backend claude` when an Anthropic-compatible endpoint rejects `cache_control`. Disabling sends the original plain-text system prompt. The setting applies equally to official Anthropic and custom `ANTHROPIC_BASE_URL` / `ANTHROPIC_MODEL` endpoints, including deep mode; it does not affect Bedrock, Claude CLI, or Syag's local extraction cache. Enabling requests caching but cannot guarantee cache hits: the endpoint/model must support it and the prompt must meet its minimum length. Unsupported caching errors are not silently retried without caching.
- **Claude CLI model**: `SYAG_CLAUDE_CLI_MODEL` overrides the model for the `claude-cli` backend (default: Opus). `haiku` or `sonnet` are usually enough for community naming; the semantic extraction pass benefits from a larger model.
- **Claude CLI arguments** — Set `SYAG_CLAUDE_CLI_ARGS` to pass additional flags during extraction and labeling. Use shell-style quoting inside the value to keep an argument together. For example, the value `--strict-mcp-config --mcp-config '{"mcpServers":{}}'` runs with an empty MCP server list.

---

## Privacy

- **Code files**: processed locally via tree-sitter. Nothing leaves your machine. A code-only corpus requires no API key: `syag extract` runs fully offline. On a mixed repo, add `--code-only` to index just the code and skip the docs/PDFs/images that would otherwise need an LLM.
- **Video / audio**: transcribed locally with faster-whisper. Nothing leaves your machine.
- **Docs, PDFs, images**: sent to your AI assistant for semantic extraction (via the `/syag` skill, using whatever model your IDE session runs). Headless `syag extract` requires `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), a running Ollama instance (`OLLAMA_BASE_URL`), AWS credentials via the standard provider chain (Bedrock - no API key needed, uses IAM), or the `claude` CLI binary (Claude Code - no API key needed, uses your Claude subscription). The `--dedup-llm` flag uses the same key.
- **Data residency**: `syag extract` auto-detects which provider to use based on which API key is set (priority: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). When it auto-detects, it prints the exact environment variable that chose the provider, so a run is never a surprise. To choose explicitly, pass `--backend`, or set `SYAG_BACKEND=<name>`; set `SYAG_BACKEND=none` to disable all LLM backends (semantic extraction and the `claude -p` labeling fallback) and keep a code-only graph. For code with data-residency requirements, use `SYAG_BACKEND=ollama` / `--backend ollama` (fully local). Kimi (`MOONSHOT_API_KEY`) routes to Moonshot AI servers in China.
- **Local engine:** no built-in telemetry; optional external providers and clients have separate policies.
- **Query logging**: every `syag query`, `syag path`, `syag explain`, and MCP `query_graph` call is logged to `~/.cache/syag-queries.log` in JSON Lines format (timestamp, question, corpus, nodes returned, duration). Full subgraph responses are **not** stored by default. Set `SYAG_QUERY_LOG_DISABLE=1` to opt out, or `SYAG_QUERY_LOG=/dev/null` to silence without disabling the code path.

---

## Troubleshooting

Common install and extraction issues and their fixes: **[Troubleshooting](USER_GUIDE.md)**.

---

## Full command reference

Every command and flag, with examples: **[CLI reference](USER_GUIDE.md)**.

---

## Additional optional dependency groups

These groups complete the package's optional dependency inventory. Install only what you need; external services remain opt-in.

| Extra | Capability | Install from official source |
| --- | --- | --- |
| `erlang` | Erlang grammar from the shared language pack. | `uv tool install "syag[erlang] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `kimi` | Kimi-compatible semantic backend (external provider; may incur charges). | `uv tool install "syag[kimi] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `r` | R grammar from the shared language pack. | `uv tool install "syag[r] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `solidity` | Solidity grammar. | `uv tool install "syag[solidity] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `vbnet` | Visual Basic .NET tree-sitter grammar. | `uv tool install "syag[vbnet] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

## Further local documentation

- [Architecture](../ARCHITECTURE.md)
- [How it works](how-it-works.md)
- [Docker MCP and SQLite](docker-mcp-sqlite.md)
- [Qualification evidence](qualification/product-completion.md)
