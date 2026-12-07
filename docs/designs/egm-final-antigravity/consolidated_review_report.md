# Syag 2.0 Master Plan Consolidated EGM Review Report — Cycle 1

**Target Freeze**: Commit `7b55a9db480ef061d070193f9188057aafe014d4` (`feat/morize-graph-evidence`, `D:\Syag-morize-evidence`)
**Primary Target**: [SYAG-MASTER-PLAN-FINAL.md](../SYAG-MASTER-PLAN-FINAL.md) (`FeatureRange` L10–55, `DetailedRange` L56–88) & Companion Specifications
**Review Standard**: Google Elephant-Goldfish Model `0.2.0` (`C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0`)
**Cycle 1 Aggregate Verdict**: **NO-GO / REVISIONS REQUIRED** (Cycle 2 remediation & independent verification required before execution sign-off)

---

## 1. Stage Execution Inventory (All 9 Disciplines Run as Fresh `Model="pro"` Goldfish Contexts)

| Stage | Reviewer Type | Subagent Conversation ID | Raw Finding Counts | Verdict |
| :-: | :--- | :--- | :--- | :--- |
| 5 | `egm-zoom-out` | `dcebd1f8-3b04-4844-b279-117da356c1a5` | `0 Blocker, 4 Major, 1 Nit` | Revisions Needed |
| 5 | `egm-inventive-catalyst` | `2b8d9b46-80a4-4170-b03c-31f6118369ac` | `0 Blocker, 3 Major, 1 Nit` | Architecture Refinements |
| 6 | `egm-comprehension` (strict no-context isolation) | `959dac1c-fed6-466e-adf3-9225af6709ed` | `3 Blocker, 7 Major, 2 Nit` | Standalone Clarity Gaps |
| 7 | `egm-design` | `4f1ded73-d5a5-4e23-8efb-2563842880f6` | `5 Blocker, 8 Major, 3 Nit` | `REJECT / BLOCKED` |
| 7 | `egm-structural` | `ec4b5a98-6120-47cd-9d1c-cd11aa394bd1` | `2 Blocker, 6 Major, 3 Nit` | `REVISIONS REQUIRED` |
| 7 | `egm-style` | `6e24246e-e7ba-4797-aed3-1c076df31074` | `0 Blocker, 7 Major, 11 Nit` | Copy & Calibration Fixes |
| 8 | `egm-zoom-out` (Final Strategic) | `c2022f8a-43ea-4996-8de6-f250a10a1334` | `3 Blocker, 4 Major, 2 Nit` | `REJECT / DO NOT APPROVE` |
| 9 | `egm-implementation-readiness` | `4d9b968d-1fe9-4833-90d4-4f7a9b7b1f9f` | `4 Blocker, 4 Major, 3 Nit` | `M0 NO-GO` |
| 9 | `egm-codebase-details` | `cc63007f-2bf5-430b-b788-6b98e65d61e5` | `4 Blocker, 8 Major, 2 Nit` | `NOT READY` |
| 9 | `egm-style` (Detailed Plan) | `fc86f313-3124-458a-941d-e2a4bde02a50` | `3 Blocker, 12 Major, 3 Nit` | Unambiguous Spec Fixes |

---

## 2. Inter-Reviewer Disagreement Preserved

* **`syag serve` Subcommand Existence (`Stage 7` Conflict Resolved by `Stage 8` & `Stage 9`)**:
  - `egm-structural` (`ec4b5a98`, `Finding M-4`) asserted `syag serve` is a live `syag/cli.py` command.
  - `egm-design` (`4f1ded73`, `Finding 12`), `egm-zoom-out` (`c2022f8a`, Stage 8 §1.2), and `egm-codebase-details` (`cc63007f`, `Blocker 1`) independently inspected `syag/__main__.py:871-1105`, `syag/cli.py:6553-6556`, `syag/serve.py:4364-4434`, and `pyproject.toml:151` and confirmed **no `serve` or `mcp` subcommand exists on `syag`** (`syag-mcp` console script and `python -m syag.serve` are the shipped MCP entrypoints). Resolved in favor of direct codebase evidence.

---

## 3. Deduplicated Cycle 1 Issue Register (Target for Cycle 2 Resolution)

### 3.1 Critical Blockers (Must Resolve Before Cycle 2 Verification)

1. **`C1-B1`: Self-Destructing `/tmp` Namespace Mount & Missing Env/Runner Controls (`M0B`)**
   - `SYAG-BENCHMARK-PROTOCOL.md:145` mounts `tmpfs` over `/tmp` while `$SCRATCH=/tmp/syag-m0-*` sits inside `/tmp`, immediately hiding `$SCRATCH_VENV` and `$SCRATCH_RUNNER`; handle non-symlink `/var/run`, restricted `unprivileged_userns`, define `$SCRATCH_HOME`/`$SCRATCH_VENV`/`$SCRATCH_RUNNER` consistently under `$HOME/syag-m0-<id>`, and save `runner_source` + `runner_sha256` inside `M0BaselineV1` for reproducibility.
2. **`C1-B2`: Inverted Query Log Env Var (`SYAG_QUERY_LOG=0`)**
   - `syag/querylog.py:24-28` treats `SYAG_QUERY_LOG` as a file path (`"0"` writes `./0`!). Use `SYAG_QUERY_LOG_DISABLE=1` (`XDG_STATE_HOME` is unused).
3. **`C1-B3`: Invalid `.[all,dev]` Dependency Group & Missing `--no-build-isolation` / Dependency Wheels (`M0B` / `C01`)**
   - `pyproject.toml:153-173` puts `dev` (`pytest`, `build`, `bandit`) in PEP 735 `[dependency-groups]`, not `[project.optional-dependencies]`; Step C needs `--no-build-isolation`, `[all]` + `--group dev`, and pre-cached dependency/setuptools wheels (`>=83.0.0`). `C01` must wheel both `.` and its runtime deps for clean offline venv installs.
4. **`C1-B4`: Five Non-Working Security Certifying Commands in `SYAG-SECURITY-AND-PRIVACY.md` §3.1**
   - Four `pytest -k` filters exit `5` (`0` collected tests), `scripts/verify_local_parity.py --offline` exits `2`, and `mklink /J` has no fixture spec. Replace strictly with verified existing test IDs + explicit `NOT_COVERED_IN_M0` honest disclosure where no automated unit test exists in frozen `tests/`.
5. **`C1-B5`: Nonexistent `syag serve` / `syag mcp` & Broken `install.py` / `hooks.py` Claims**
   - Reconcile across `Master Plan`, `Architecture`, `ADR-008`, `Agent Integration Plan`, and `Roadmap`: use `syag-mcp` / `python -m syag.serve`, fix `uninstall` (not `--remove`), accurate `install.py` per-host file actions, `hooks.py` = git hooks, `verify_agent_host_contract.py` = `gemini`+`droid`, and guard `serve.py` `gh` PR tools (`list_prs`/`get_pr_impact`/`triage_prs`) when offline.
6. **`C1-B6`: `L01` Positional Path, 32-bit Hash Collision, Query Expansion, `token_budget`, & `--out` Reuse**
   - Add `.` positional path to `extract . --code-only ...` (`cli.py:4570`); use 64-bit hash `fn{hash16(i)}` (`0` collisions at `N=100k`); specify exact even/odd file content & 30-query formula; require distinct empty `--out` dirs (`cli.py:4805`); pass `token_budget=2000` (not `budget=2000`, `serve.py:2016`); handle `--no-cluster` `"edges"` key (`cli.py:6061`).
7. **`C1-B7`: `M0A` Holdout Counts, AST Oracle Construction, `_query_graph_text` Parser, `citation_precision`, & `"M1 rule"` Ambiguity**
   - Pin exact per-repo sample sizes `k`, exact Tree-sitter node types, deterministic prompt/target rules, `(node <-> expected_span)` relevance rule, complete container extension set, `0/0` & micro/macro `citation_precision` handling with symbol/subgraph grounding verification, `"actionable"` boolean rule on `Tier L` vs `Tier S`, and micro-pooled bootstrap formula.
8. **`C1-B8`: Speculative `M6` Polar.sh/Ed25519 Violations & Unmeasured Waterfall Overreach (`M1`–`M7`)**
   - Excise runtime Polar.sh/Saudi payout/Ed25519 edge-signer claims (`ZERO_COST.md` + `COMMERCIAL-BOUNDARY.md` violations) into deferred candidate notes pending explicit demand/eligibility proof; excise speculative `[vectors]`/`[docs-heavy]` pre-commitments from Master Plan; mark `ADR-001`–`ADR-008`/`ADR-010`/`ADR-012` post-`M0` design changes as `Proposed (Gated on M0B)`; fix `M0B` single-choice decision vs sequential contradiction; decouple Windows/macOS cross-OS qualification from `M7`; remove `scripts/verify_zero_cost.py` from `M0 CI`.
9. **`C1-B9`: Unsafe `M3` Agent Memory Self-Approval & Redundant Subsystems (`M1a`/`M2a`/`M3`/`M4b`/`M5`)**
   - Require human-only confirmation for `syag memory approve` (`TH-1` prompt-injection defense; no `agent` actor or `'STALE'` SQL state); evaluate extending existing `reflect.py` + `syag-out/memory/*.md` vs `memory.sqlite`; anchor future document work on `syag/detect.py` (`[pdf]`/`[office]`) + `sections.py` (not `ingest.py`); keep `M1b` SCIP strictly gated on `M1a` failure + define AST<->SCIP ID merge; fix `M1a` to deduplicate `file_hashes` instead of per-node/link 64B SHA-256 + drop `local_alias` persistence while fixing `build.py:268,2484-2536`; fix `M2a` SQLite-first read path without `nx.Graph` cold load & escape FTS5 `MATCH`.
10. **`C1-B10`: `SYAG-MASTER-PLAN-FINAL.md` Standalone & Structural Compliance (`Stage 6`, `Stage 7 B-1`, `Stage 8`)**
    - Elevate `§4.2` micro-trivia into `SYAG-BENCHMARK-PROTOCOL.md` while adding `Goals & Non-Goals`, baseline `main` vs `PR #12` vs `Graphify` summary, high-level component & data-flow architecture linking all companion docs, inline definitions (`Class R/G/P`, `ABSTENTION`, `Tier S/L`, synthetic fixtures, `d607f7f` summary, token units, all 12 ADRs), explicit `Feature`/`Detailed` prose separation, and operational/scalability risks.

### 3.2 Remaining Majors & Nits Preserved for Cycle 2 Resolution
- Reconcile all schema keys across companion specs (`also_seen` + `references` plural, single `ContextPackV1` field set using `classification`/`score`/`budget_truncated_count`/`mode`, `M0BaselineV1` nested keys & `engine_sha_main`/`engine_sha_branch`, exact `v3-m0-*.md` section headings, `U01` `src_unicode_café`, `R01` `ast_hash`/`semantic_hash`, `E01` `evidence.py` keys + `stdout`).
- Fix all remaining codebase citations (`write_json_atomic` no `os.fsync()`, `syag-out/.rebuild.lock`, `SYAG_MAX_GRAPH_BYTES`, `detect.py:_resolves_under_root`, no `_validate_out_base`, `_TS_CONFIG.function_types` dataclass/frozenset, `_source_location` / `resolution.py:3848` / `_scan_js_module_dispatch`, `_RATIONALE_PREFIXES` with `# TODO:` & `file_type="rationale"`, `SYAG_NO_AUTO_REFRESH=1` vs `_check_skill_version` at `__main__.py:862-863`, `512 MiB` uniform cap, `global_graph.py` locking/`repo_tags`, `SYAG-SOURCE-ACQUISITION-FINAL.md` 30-entry/dossier numbering alignment, `\$0.00` -> `$0.00`, remove `!` and filler adverbs).
