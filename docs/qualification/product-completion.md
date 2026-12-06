# Local product completion ledger

Baseline integrated into main: 2fb7859fadd92b49731e2475f245c8f1ce139774.
Baseline local qualification: Windows nonserial 12,649 passed (275 skipped, 5 xfailed), Windows serial 280 passed (13 skipped), native Linux targeted 460 passed, Apple Silicon macOS targeted 545 passed (1 skipped). Counts overlap. Independent installed wheel CLI, 13 MCP tools, 24 project-scoped installation targets, and two local Ollama executions were exercised. Local model accuracy remains unqualified. GitHub Actions were disabled.

## Historical product-completion branch

- b2a1582: pin D3 7.9.0 from the npm tarball, verify SHA-512 archive integrity and SHA-256 JS bytes (f2094bbf6141b359722c4fe454eb6c4b0f0e42cc10cc7af921fc158fceb86539), retain original license. 171 focused tests pass. Real isolated Edge offline: expand 5 nodes, collapse 3, reset 3; no page HTTP requests or JS exceptions. New wheel still needs final qualification.
- d547cdc: official Git source in optional dependency hints, regenerate 134 skill artifacts, synchronize 13 native plugin files. First focused run had one native plugin snapshot mismatch; after sync, 226 passed and 3 xfailed, exit zero.
- User guide and Arabic quickstart: documented local deterministic workflow, Ollama, agents, MCP, watch, memory, cross-project graphs and exports. Independent synthetic Windows source smoke: extraction, clustering, query, explain, path, affected, god-nodes, cycles, save-result, reflect, tree, eight export commands, Codex project install/uninstall and incremental update/query passed (exit 0). Initial benchmark sample had no matching concepts; a separate authentication fixture produced an estimated 1.6x token reduction and exit 0. This is not a representative performance claim. Live watch, actual agent sessions and external database pushes were not part of this smoke.

- 69bb708: quote persisted interpreter command substitutions in POSIX skill templates, preserving the PowerShell translator and frozen baseline comparison. Regenerated 134 artifacts; synchronized native plugin files. Generator check, monolith roundtrip, coverage, schema and always-on guards passed. Windows focused 250 passed, 32 skipped (including POSIX-only tests); real spaced-path execution remains to be qualified on a POSIX host.
- Localized documentation: 31 quickstarts now replace placeholders. These are concise localized entry points to the full English guide, not full-length or independently native-reviewed translations.
- Identity: unreferenced inherited community banner removed; graph hero replaced with the screenshot from the baseline installed-wheel offline browser test on synthetic source. Original material is retained in the source archive. Legal attribution preserved.

## Historical acceptance gates (superseded in part by the published preview)

| Area | Evidence / remaining gate |
| --- | --- |
| Source parity | Two exact donor fixture comparisons passed; expand capability-by-capability comparison. |
| Code extraction | Baseline full Windows suite and targeted Linux/macOS tests pass; retest current exact candidate. |
| Local semantic | Execution passed; evaluate relation correctness, document model limitations. |
| Agent integrations | 24 installed; real host sessions and native tag-dependent plugins remain separate gates. |
| HTML views | Graph and call flow qualified on baseline; tree qualified on source branch; installed final artifact and JS license/dependency audit required. |
| Watch, hooks, memory, cross-repo, exports | Unit coverage exists; fresh installed workflow smoke required. |
| Optional providers, media, databases | Separate real dependency/service tests where available; do not imply live service parity from mocked tests. |
| Packaging | Build and inspect exact candidate wheel/sdist; independent installation and checksums. |
| Docs | English user guide and 31 localized quickstarts written; full-length native-language review and truthful release notes remain. |
| Publication | No tag, GitHub release or PyPI publication; namespace ownership/trusted publishing not verified. |
| Platform scope | Windows, native Linux and Apple Silicon tested; Intel macOS not physically qualified. |

Website and hosted platform are out of this release scope. The public source does not contain the hosted implementation. Do not mark full product parity or publication complete until evidence supports the claim.

## Current status

The v0.1.0 public preview is published at https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0. See its release notes for the exact tested revision, qualified workflows and limitations. For the newer direct reference comparison, see [Local product parity](local-parity.md). The historical gates above are retained as engineering history, not as the current release state.
