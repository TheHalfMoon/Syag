# Stage 9 — Implementation Readiness, Codebase Details & Style Reports (Cycle 1)

**Target Document**: `docs/designs/SYAG-MASTER-PLAN-FINAL.md` (`DetailedRange`: lines 56–88; full `1–88`) & Execution/Architecture Specs
**Frozen Commit**: `7b55a9db480ef061d070193f9188057aafe014d4`
**Reviewers (3 Parallel Fresh-Context `Model="pro"` Goldfish Subagents)**:
- `egm-implementation-readiness` (`4d9b968d-1fe9-4833-90d4-4f7a9b7b1f9f`) -> **Verdict: `M0 NO-GO`** (`4 Blocker`, `4 Major`, `3 Nit`)
- `egm-codebase-details` (`cc63007f-2bf5-430b-b788-6b98e65d61e5`) -> **Verdict: `NOT READY`** (`4 Blocker`, `8 Major`, `2 Nit`)
- `egm-style` (`fc86f313-3124-458a-941d-e2a4bde02a50`) -> **Verdict**: `3 Blocker`, `12 Major`, `3 Nit`

---

## Verbatim Report A — `egm-implementation-readiness` (`4d9b968d-1fe9-4833-90d4-4f7a9b7b1f9f`)

Stage 9 Implementation Readiness Review (`Mode: REVIEW`) — EGM 0.2.0
Target Workspace: `D:\Syag-morize-evidence` (requested frozen commit `7b55a9db480ef061d070193f9188057aafe014d4`)
Target Document: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`DetailedRange`: lines 56-88; context: lines 1-88)
Companion Execution Targets:
- `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md` (lines 1-171)
- `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md` (lines 1-75)
Target Standard: `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\resources\document_standards\implementation-readiness-standard.md` (lines 1-37)

Note on Verification Scope: Strictly read-only static audit of workspace files on disk. `read_file` on `D:\Syag-morize-evidence\.git\HEAD` returned `file does not exist` and no shell/git tool is available, so frozen SHA membership and command exit codes (`pytest` exit `5` / `argparse` exit `2`) are inferred from direct file/code inspection rather than live execution.

### VERDICT
- `M0` Immediate Execution Readiness (`M0A` Freeze + `M0B` Baseline Execution): **NO-GO** (`4 Blocker`, `3 M0-affecting Major`, `3 Nit`)
- Gated `M1`–`M7` Boundaries: **STRUCTURALLY GATED, NOT YET READY TO UNLOCK** (`Major 4`)

### FINDINGS (`Blocker` | `Major` | `Nit`)

#### 1. [Blocker] Broken Certifying Commands & Missing Windows Fixture Spec in `SYAG-SECURITY-AND-PRIVACY.md` §3.1
- **Affected Scope**: `SYAG-SECURITY-AND-PRIVACY.md:63-65,67,69`, `SYAG-MASTER-PLAN-FINAL.md:50,68-71`, `SYAG-BENCHMARK-PROTOCOL.md:151,169`, `scripts/verify_local_parity.py:63-68`, `tests/test_paths.py`, `tests/test_security.py`, `tests/test_scip_ingest.py`.
- **Finding & Guidance**: `tests/test_paths.py -k "traversal or outside or contain"`, `tests/test_paths.py tests/test_security.py tests/test_scip_ingest.py -k "symlink"`, `tests/test_paths.py tests/test_security.py -k "reparse or junction"`, and `tests/test_paths.py -k "atomic"` each collect 0 tests (`exit 5`); `scripts/verify_local_parity.py --offline` fails `argparse` (`exit 2`, requires `--reference-root`, `--reference-module`, `--output`). Replace with verified selectors/commands or explicitly mark uncovered rows `NOT_COVERED_IN_M0` / `NOT RUN/UNQUALIFIED`.

#### 2. [Blocker] Invalid `.[all,dev]` Extra & Broken Offline Wheelhouse/Install Commands (`C01` and `M0B` Step C)
- **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:78`, `SYAG-BENCHMARK-PROTOCOL.md:92-93,151`, `SYAG-IMPLEMENTATION-ROADMAP.md:66`, `pyproject.toml:2,63-147,153-173`.
- **Finding & Guidance**: `dev` is in PEP 735 `[dependency-groups]`, not `[project.optional-dependencies]`; Step C omits `--no-build-isolation` while `pyproject.toml:2` requires `setuptools>=83.0.0`; `C01`'s `--no-deps` builds only `syag-*.whl` without runtime deps. Specify exact PEP 735 `--group dev`, `--no-build-isolation`, and runtime+build-backend wheel pre-caching.

#### 3. [Blocker] `_query_graph_text` Parser, `Tier L` Contract, & `citation_precision` Metric Ambiguities
- **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:106-118` (`§3.2`), `SYAG-MASTER-PLAN-FINAL.md:78`, `SYAG-IMPLEMENTATION-ROADMAP.md:65`.
- **Finding & Guidance**: Missing `node <-> expected_span` relevance predicate for `Recall@10`/`MRR`/`nDCG@10`; regex ignores captured `label` and misses `.mts/.cts/.mjs/.cjs/.jsx`; `citation_precision` omits `0/0` handling and micro-vs-macro averaging; `Tier L` omits `also_seen` vs single-link rule, `L1` file-container predicate, and `--no-cluster` `"edges"` key handling.

#### 4. [Blocker] `M0A` Holdout Sampling, Oracle Construction, & Orphaned `"per M1 rule"` Predicate Are Underspecified
- **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:136,155,168`, `SYAG-MASTER-PLAN-FINAL.md:65-71`, `SYAG-IMPLEMENTATION-ROADMAP.md:63-66`.
- **Finding & Guidance**: Pin exact integer sample counts `k`, AST node filters, deterministic/adjudicated target+prompt+negative rules, explicit boolean `"actionable"` rule, and `Tier L` vs `Tier S` trigger scope.

#### 5. [Major] `L01` Synthetic Scale Fixture Self-Contradictions, 32-Bit Hash Collisions, Undefined Query Expansion, & `--out` Reuse
- **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:84-90`, `syag/cli.py:4805-4808,6057-6065`.
- **Finding & Guidance**: Unify on 64-bit hex `fn{hash16(i)}` (`0` collisions at `N=100k`), give complete even/odd file templates, define exact `30` queries, require distinct empty `--out` directories.

#### 6. [Major] Incorrect `U01` Symbol-ID Transliteration Note & Unpinned Frozen Branch Target Across M0 Docs
- **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:12,71`, `SYAG-MASTER-PLAN-FINAL.md:65`, `SYAG-IMPLEMENTATION-ROADMAP.md:63`, `syag/ids.py:105-114`.
- **Finding & Guidance**: `normalize_id` preserves Unicode `é` -> `src_unicode_café` (not `src_unicode_cafe`). Pin single immutable SHA across all three docs.

#### 7. [Major] Missing Nested Schemas (`M0CorpusV1`, `M0BaselineV1`, `capability_matrix`) & Unspecified Bootstrap Pooling Math
- **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:154-162,168-171`, `SYAG-IMPLEMENTATION-ROADMAP.md:63-66`.

#### 8. [Major] Gated `M1`–`M7` Cross-Document Boundary, Budget, Dependency, & File-Allowlist Contradictions
- **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:30,60-71,80-88`, `SYAG-IMPLEMENTATION-ROADMAP.md:14-54`, `SYAG-ZERO-COST-ARCHITECTURE.md:67`, `SYAG-AGENT-INTEGRATION-PLAN.md:1-63`, `syag/evidence.py`, `syag/watch.py`, `syag/scip_ingest.py`, `tools/skillgen/gen.py`.

#### 9–11. [Nit] POSIX `/tmp` assumptions, missing normative precedence order, `i = (j * (N - 1)) // 9` integer division precondition.

### Files Read by `4d9b968d`:
Full suite of 16 design/policy/qualification docs + `pyproject.toml`, `ARCHITECTURE.md`, `verify_*.py`, `tools/skillgen/gen.py`, 24 `syag/` modules, and 15 `tests/` modules.

---

## Verbatim Report B — `egm-codebase-details` (`cc63007f-2bf5-430b-b788-6b98e65d61e5`)

Verdict: **NOT READY (`4 Blocker`, `8 Major`, `2 Nit`)**

1. **[Blocker]** Nonexistent `syag serve` / `syag mcp` CLI subcommand (`cli.py:6553-6556` exits `1`); shipped MCP is `python -m syag.serve` (`serve.py:4364-4434`) or `syag-mcp` (`pyproject.toml:151`).
2. **[Blocker]** `SYAG_QUERY_LOG=0` (`SYAG-BENCHMARK-PROTOCOL.md:145`, `SYAG-SECURITY-AND-PRIVACY.md:41`) writes logs to `./0` (`syag/querylog.py:24-28`); opt-out var is `SYAG_QUERY_LOG_DISABLE=1` (`XDG_STATE_HOME` unused).
3. **[Blocker]** Five broken §3.1 security certifying commands (`SYAG-SECURITY-AND-PRIVACY.md:63-65,67,69`: 4 zero-match pytest `-k` filters exiting `5`, plus `verify_local_parity.py --offline` exiting `2`).
4. **[Blocker]** `SYAG-AGENT-INTEGRATION-PLAN.md` mismatches (`--remove` unknown option exit `1`, host config paths differ from `install.py`, `_opencode_loads_current_plugin` only during auto-refresh, `syag/hooks.py` is git hooks not Claude hooks, `verify_agent_host_contract.py` covers `gemini`+`droid`).
5. **[Major]** `syag/paths.py` has no `os.fsync()` (`paths.py:201-203`) and no directory symlink/junction walk (`detect.py:2506-2510` holds `_resolves_under_root`; no `FILE_ATTRIBUTE_REPARSE_POINT` check exists; no `cli.py:_validate_out_base`).
6. **[Major]** Nonexistent `SYAG_MAX_GRAPH_MB` (`security.py:49` uses `SYAG_MAX_GRAPH_BYTES`), and `256 MiB` SCIP cap framed as current in `Master Plan:52`.
7. **[Major]** Missing `syag/extract.py:15224` `e.pop("local_alias", None)`, wrong `cli.py:6173`, nonexistent `engine.py:_loc` (actual: `_source_location`), and mislocated `_collect_python_facts_for_path` (`resolution.py:3848`) / `_scan_js_module_dispatch` (`engine.py:14921`).
8. **[Major]** Lock path `syag-out/cache/build.lock` -> actual `syag-out/.rebuild.lock` (`watch.py:741`).
9. **[Major]** `_RATIONALE_PREFIXES` (`extract.py:1987`) is `NOTE:, IMPORTANT:, HACK:, WHY:, RATIONALE:, TODO:, FIXME:` (not `WARNING:/SAFETY:/INVARIANT:`), emits `file_type="rationale"` node, no `untrusted_repo_text: true` in `serve.py`.
10. **[Major]** `U01` node ID is `src_unicode_café`, not `src_unicode_cafe` (`ids.py:101-114`).
11. **[Major]** `serve.py:3393-3595` has 13 MCP tools (omitted `shortest_path`, `import_cycles`, `list_prs`, `get_pr_impact`, `triage_prs`); `SYAG_LOG_STDERR` nonexistent.
12. **[Major]** `SYAG_NO_AUTO_REFRESH=1` does not stop `_check_skill_version` scan at `__main__.py:862-863` (`HOME` isolation required); `_pin_hash_seed_if_needed` spans `__main__.py:735-785`.
13–14. **[Nit]** `cli.py:2935/2937`, `conftest.py:34-47`, `--no-cluster` `"edges"`, `relation: reference` vs `references`, `V3` vs `Final` fixture literal differences, `R01` `ast_hash`.

---

## Verbatim Report C — `egm-style` (`fc86f313-3124-458a-941d-e2a4bde02a50`)

Stage 9 Implementation Style Review (`Mode: REVIEW`) against `7b55a9db480ef061d070193f9188057aafe014d4`:
1. **[Blocker]** Nonexistent `.[all,dev]` extra (`pyproject.toml` `[dependency-groups].dev` requires `--group dev` and explicit wheelhouse caching).
2. **[Blocker]** `SYAG-MASTER-PLAN-FINAL.md:75` / `Roadmap:37` miss `syag/extract.py:15224` `e.pop("local_alias", None)` and misquote comprehension at `build.py:2336`.
3. **[Blocker]** `L01` `extract --code-only ...` omits positional `<path>` (`.` before options), failing `cli.py:4570-4572, 4725-4727` with exit `1`.
4. **[Major]** `_TS_CONFIG["function_types"]` -> `_TS_CONFIG.function_types` dataclass with immutable `frozenset` (`extract.py:1601,1616`, `models.py:14-20`).
5. **[Major]** `_query_graph_text` takes `token_budget=2000`, NOT `budget=2000` (`serve.py:2016-2022`).
6. **[Major]** Scratch workspace variable drift (`$SCRATCH_HOME`, `$SCRATCH_VENV`, `$SCRATCH_RUNNER` undefined vs `$SCRATCH/home` etc.).
7. **[Major]** `engine_sha` vs `engine_sha_main`/`branch` and 3 different branch target strings.
8. **[Major]** Uncached Graphify comparator + SHA truncation drift + missing `scip-python` command & `M0BaselineV1` comparator keys.
9. **[Major]** `E01` `"handle_login"` not in `evidence {json}` (`evidence.py:23-36` keys only `classification`, `source_file`, `source_location`, `confidence_score`); circular wording on `--evidence`.
10. **[Major]** Undefined `pallets/click` `B01` truncation query string.
11. **[Major]** `L01` double naming template (`fn_{hash8}` vs `fn{hash8}`) + `!` exclamation.
12. **[Major]** `R01` `"content/ast hash"` -> exact manifest keys `ast_hash` & `semantic_hash` (`detect.py:3222-3227`).
13. **[Major]** Mislocated `engine.py _loc` (`_source_location`), `_collect_python_facts_for_path` (`resolution.py:3848`), `_scan_js_module_dispatch` (`engine.py:14921`).
14. **[Major]** `NODE`/`EDGE` parser regex crashes on empty `loc=None`, space-containing paths, or `0`-byte files (`total_lines == 0`).
15. **[Major]** `serve` nonexistence, `cold query < 50 ms`, `compile_context`/`compile_context_pack`, `install/remove` vs `uninstall`, `pytest -n auto` & duplicate architecture doc run.
16–18. **[Nit]** Filler adverbs (`cleanly`, `honestly`, `!`), interval notation `[start, end)` vs `[start, end]`, `40+`/`>= 40` precision.
