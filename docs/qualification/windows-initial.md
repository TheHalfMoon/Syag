# Initial Windows feature-parity qualification

Status: **partial qualification; not release-ready**.

## Environment
- Windows, Python 3.12.13, isolated uv environment.
- Locked dependencies, dev group, MCP and SVG extras.
- No model calls or paid API calls in the code-only parity fixture.

## Results
- Initial source revision: e97548def631dc3464bd9a141165f910894cf304.
- Three identical Python/TypeScript inputs: 7 nodes, 8 edges, 2 communities in each engine. Canonical node, edge and hyperedge arrays matched exactly.
- Local query and shortest path: successful.
- Graph HTML and report generation: successful.
- MCP stdio: initialization, listing 13 tools, and actual query_graph invocation succeeded.
- Project-scoped install: Codex, Claude Code, Antigravity, Cursor succeeded. Actual agent execution has not been qualified.
- Initial targeted test run: 1,142 passed, 13 failed, 16 skipped, 1 xfailed. The failures were 2 missing SVG dependency cases and 11 history-dependent skill generator tests.
- SVG failures rechecked with the locked SVG extra: 2 passed.
- Skill baseline migration: 82 passed.
- After correcting unavailable-hosted-product messaging and regenerating skill artifacts: 335 passed, 5 skipped in the targeted follow-up suite. All 134 generated artifacts passed the byte comparison. These are overlapping suites, not additive pass counts.

## Reproduce the follow-up

    uv sync --locked --extra mcp --extra svg --group dev
    uv run --no-sync python -m tools.skillgen --check
    uv run --no-sync pytest -q tests/test_skillgen.py tests/test_cloud_cta.py tests/test_cli_help.py tests/test_install.py tests/test_export.py

## Remaining gates
- Full test suite on clean installations and supported OS/Python matrix.
- Real agent journeys, larger corpus comparisons, optional semantic/model providers and HTTP MCP.
- Package, CI, security review, independent benchmark, full documentation, marketing site and hosted product.
- No package or release publication until the release gates are satisfied.
