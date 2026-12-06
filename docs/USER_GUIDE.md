# Syag user guide

Syag turns a local project into a navigable knowledge graph for people and coding assistants. This guide describes the public local 0.1.0 preview. It does not claim the hosted service, PyPI distribution or every optional integration has been qualified.

## 1. Install

Install Git and uv, and use Python 3.12 for the currently tested path. From a terminal:

```sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
syag-mcp --help
```

For a reproducible source checkout instead:

```sh
git clone https://github.com/TheHalfMoon/Syag.git
cd Syag
uv sync --locked --python 3.12 --extra mcp --extra ollama --extra watch --extra pdf --extra office --extra svg --extra sql
uv run --no-sync syag --help
```

The examples below assume the tool installation is on PATH. For a source checkout, use its environment's syag executable or uv run --project with the absolute checkout path. Do not install a bare syag registry name before official publication. Optional extras add dependencies, not automatic permission to transmit data.

## 2. Your first graph (no model calls)

Change into a project containing source files. Set the backend explicitly to none before extraction, including community naming.

macOS/Linux (Bash or Zsh):

```sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
```

Windows PowerShell:

```powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
```

Inspect syag-out/graph.json, GRAPH_REPORT.md and graph.html. The graph contains nodes and relationships with source locations and confidence tags. Open graph.html in your browser. To generate additional offline views:

```sh
syag tree
syag export callflow-html
```

EXTRACTED means directly extracted; INFERRED is a reasoned relation; AMBIGUOUS needs verification. A graph is an index, not a substitute for reading relevant source.

## 3. Ask questions, explore architecture and preserve work memory

From the indexed project:

```sh
syag query "authentication" --budget 1500
syag explain "authentication"
syag path "login" "validate_token"
syag affected "validate_token"
syag god-nodes --top 10
syag cycles
syag benchmark
```

Use names that actually exist in your graph. Query/path/explain report exit 3 for ambiguity and 4 when no match exists. Use --graph to target a different graph. Query budgets limit output; benchmark is a token comparison, not an independently measured model accuracy score. The CLI uses built-in sample questions (including authentication); on a graph with no matching concepts, it prints a benchmark error rather than a measurement. Use a representative graph, or supply domain-specific questions to the Python run_benchmark API.

After checking an answer against source, save a verified result and optionally reflect on accumulated outcomes:

```sh
syag save-result --question "Where is authentication checked?" --answer "Verified answer from source" --type query --outcome useful
syag reflect
```

Do not put credentials, private answers or sensitive data into work memory. Review syag-out/memory before sharing.

## 4. Local semantic extraction

AST extraction handles code. For supported documents, papers and other content, semantic extraction uses a configured model. Install Ollama separately, start its local server, and pull a model that fits your computer. Example tested model:

```sh
ollama pull qwen2.5:3b
```

Bash/Zsh:

```sh
export OLLAMA_BASE_URL=http://127.0.0.1:11434/v1
export SYAG_BACKEND=ollama
syag extract . --backend ollama --model qwen2.5:3b --max-workers 1 --max-concurrency 1 --api-timeout 180
```

PowerShell:

```powershell
$env:OLLAMA_BASE_URL = 'http://127.0.0.1:11434/v1'
$env:SYAG_BACKEND = 'ollama'
syag extract . --backend ollama --model qwen2.5:3b --max-workers 1 --max-concurrency 1 --api-timeout 180
```

Verify that the Ollama server and model are local; the first model download requires internet. Small local models can miss or mislabel relationships. A successful request does not certify semantic accuracy. For strict deterministic usage keep SYAG_BACKEND=none and --code-only. Other configured providers can incur costs and receive file content; never rely on automatic backend selection for a private or zero-cost workflow.

## 5. Connect coding assistants

In the indexed project, install a project-scoped integration, for example:

```sh
syag install --project --platform codex
syag install --project --platform claude
syag install --project --platform opencode
```

Run only the relevant integration. Inspect the created skills, instructions and hooks before allowing your assistant to execute them. Supported installation targets also include kilo, aider, copilot, claw, droid, trae, trae-cn, hermes, kiro, pi, codebuddy, antigravity, antigravity-windows, windows, kimi, minimax, amp, agents, devin, gemini and cursor. Installation support is distinct from end-to-end model/session qualification.

Native plugins pin the official release tag; the v0.1.0 tag is now available. Project-scoped installation is also supported. To remove Syag from a project use syag uninstall --project. Do not pass --purge unless you intend to delete its generated graph.

## 6. MCP

Use the absolute syag-mcp executable path and absolute graph.json path in the client's configuration. A stdio configuration fragment (adapt the format for your client):

```json
{
  "mcpServers": {
    "syag": {
      "command": "/absolute/path/to/syag-mcp",
      "args": ["--graph", "/absolute/project/syag-out/graph.json"]
    }
  }
}
```

On Windows use the actual .exe path and JSON-escaped backslashes, or forward slashes. The client launches stdio; do not launch a separate stdio server manually. For a local HTTP client:

```sh
syag-mcp --transport http --host 127.0.0.1 --port 8080 --graph syag-out/graph.json
```

The default path is /mcp. Non-loopback binding requires a nonblank API key; authentication alone is not encryption. Prefer loopback and do not expose private graphs to untrusted clients.

## 7. Keep graphs current

```sh
syag update .
syag watch .
syag check-update .
```

Watch is a long-running local process; stop with Ctrl+C. Install the watch extra first. Updates can need semantic re-extraction for modified documents. Use syag extract . --code-only --force only when intentionally rebuilding the code-only graph. A force rebuild can replace richer prior output. Back up valuable graphs first.

Optional git hooks: syag hook install, syag hook status, syag hook uninstall. Review existing hooks before installation and do not overwrite a team's custom setup.

## 8. Cross-project graphs

Generate graphs separately for each project before merging. Example:

```sh
syag merge-graphs project-a/syag-out/graph.json project-b/syag-out/graph.json --out merged.json
syag query "authentication" --graph merged.json
```

The global add/list/remove/path commands maintain a per-user graph under ~/.syag. Global indexing is opt-in; do not combine unrelated or confidential projects without checking access boundaries.

## 9. Export and integrations

From an indexed project:

```sh
syag export html
syag tree
syag export callflow-html
syag export wiki
syag export obsidian
syag export graphml
syag export svg
syag export neo4j
syag export falkordb
```

SVG needs the svg extra. Neo4j/FalkorDB pushes require separate configured databases and corresponding extras; generating local Cypher is not a database connectivity test. PostgreSQL schema introspection needs the postgres extra and read-only credentials. Prefer a protected environment/configuration instead of embedding secrets in shell history. The office, pdf and video extras enable additional converters. Live services, external ingestion, cloud providers and database writes are opt-in.

## 10. Privacy, limits and troubleshooting

- Use .syagignore to exclude sensitive or irrelevant input. Syag also respects applicable git ignore rules by default; exclusion is not a guarantee against accidentally indexing secrets.
- Review graph JSON, reports and exported HTML before sharing; they contain derived source information.
- Local code-only extraction requires no model or paid API. Standalone graph, tree and call-flow HTML embed their visualization scripts.
- For missing dependencies, install the appropriate extra from the official source in the same environment as Syag; see pyproject.toml for the complete extra list.
- For a missing executable, check uv tool list and uv tool dir, then verify PATH. Do not install unrelated packages.
- Use syag --help and syag-mcp --help for current syntax. See [architecture](../ARCHITECTURE.md) and [how it works](how-it-works.md) for implementation details.

The website and hosted service are deferred. No hosted account or subscription is required for the local workflow.
