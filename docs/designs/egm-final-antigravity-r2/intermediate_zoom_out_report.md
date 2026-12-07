# EGM Stage 8 Report (Cycle 2): Intermediate Zoom Out Review

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (lines `1..85`)
**Audited Baseline**: Frozen commit `7d2b02098ea2e1914f931db5d879e20c29e26234` (`feat/morize-graph-evidence`)
**Model**: `pro` (`egm-zoom-out`, conversation `4564a5dd-def9-4c9a-b322-e9276fa32964`)
**Prior Reports Audited**: Stage 5 `zoom_out_report.md`, Stage 6 `comprehension_report.md`, Stage 7 `critic_report.md`

---

# Stage 8 Intermediate Zoom Out Report (Cycle 2) — Frozen Commit `7d2b02098ea2e1914f931db5d879e20c29e26234`

## Stage 8 Verdict: **NO-GO — TARGETED CYCLE 2.1 REMEDIATION REQUIRED PRIOR TO READINESS APPROVAL**
**Summary**: `3 Blocker`, `4 Major`, `2 Nit`

While Cycle 2 cleanly resolved several Cycle 1 (`d607f7f`) issues—most notably scoping `M0` read-only (`0` edits to `syag/`/`tests/`/`scripts/`), deferring `M6` commercial enforcement behind `COMMERCIAL-BOUNDARY.md` seller/demand proof, deferring `M7` vectors (`sqlite-vec`/`fastembed`), separating `$0.00/subscriber-month` infra limits from business costs (`ZERO_COST.md`), and starting `M1` with AST spans (`M1a`) before `scip.proto` (`M1b`)—**the Master Plan and companion suite CANNOT be cleanly executed as written.**

Cross-auditing Stage 5, Stage 6, and Stage 7 exposes three structural blockers requiring targeted Cycle 2.1 remediation before readiness review:
1. **`M0` itself fails deterministically and has contradictory decision logic** (broken `B01`/`S01`/`§3.1` checks, missing `NONE` terminal branch, undefined `M2c` vs `LadybugDB` trigger, unqualified `citation_precision`, nonexistent `M2b` `pack_p95_ms` gate in `M0B`, and an `L01` scale test that omits cold CLI loading and drops timeouts).
2. **Over-coupling and storage/retrieval split-brain across `M1 -> M2a -> M2b`** (`Class G` citation fixes needlessly force `M2a` SQLite FTS5 despite `"bfs"` mode already planned; `graph.json` vs `index.sqlite` creates dual-ranker divergence and `ADR-001`/`ADR-003` contradiction).
3. **Critical Tier-0 security & offline-hygiene fixes held hostage behind speculative `M3 -> M4a -> M5 -> M6` feature phases** (leaving zero unlock path if `M0B` selects `NONE` or `M1` only, and leaving an active `SYAG_OFFLINE=1` conflict with `_check_skill_version` inside `M0B`).

---

## Severity-Ranked Stage 8 Findings (`Mode: REVIEW`)

### Finding 1 — Unexecutable `M0` Gates & Contradictory `M0 -> M1 / M2 -> M2c / NONE` Decision Logic
1. **Severity**: **Blocker**
2. **Affected Scope**:
   - `SYAG-MASTER-PLAN-FINAL.md`: lines `22, 34, 46, 69-85`
   - `SYAG-BENCHMARK-PROTOCOL.md`: lines `69-76, 90, 94, 97, 110, 121-132, 140`
   - `SYAG-SECURITY-AND-PRIVACY.md`: lines `44-45`
   - Verified frozen code: `syag/serve.py:1629,1754,1808-1904,2013,2064,2132-2147,2654-2673`, `syag/cli.py:1187-1196,2368,2395-2398`, `syag/ids.py:231-254`, `tests/test_detect.py:865,879,3499-3509`, `tests/test_atomic_writes.py:196`.
3. **Simplicity & Architectural Rationale**:
   - **Broken `M0` Decision Tree**: `SYAG-MASTER-PLAN-FINAL.md` has three incompatible stories on core rewrites (`L22` allows `LadybugDB`/JVM `joern` if `M2a` trips `> 2.0 GiB` or `> 250 ms`; `ADR-002` rejects `joern` outright; `L84` chains `M2a -> M2b -> conditional M2c RFC` without defining `M2c` anywhere in the Master Plan). Worse, `L82-L85` omits the terminal `NONE` outcome when `M0B` passes all `M1` and `M2` gates, stranding `M3`–`M5` behind `"post-M2 readiness audit"` even if `M2` never triggers.
   - **Ambiguous/Untestable `M0B` Triggers**: Both `Master Plan:34` and `Protocol:130-132` gate `Class R / G / P` on an unqualified scalar `citation_precision`, whereas `Protocol:97,140` splits citations into `grounding_validity_precision` (~1.0 on depth-2 BFS) vs `topical_citation_precision` (routinely `< 0.98` due to 2-hop context neighbors). Meanwhile, `Class P` (`Master Plan:34`, `Protocol:132,140`) gates on `pack > 2.0 s` / `pack_p95_ms` for `ContextPackV1`, which does not exist in `M0` (`M2b`).
   - **Normative `M0B` Failures on Frozen Code**:
     1. `B01` (`Protocol:70`) asserts `<= 200 * 3` total length and strict shortening on `P01` and `pallets/click` using a `click` query: on `P01`, both `--budget 200` and `2000` emit identical 24-char `_QUERY_NO_MATCH` and exit `4`; on `click`, `_render_query` + `_subgraph_to_text` notices sit outside `char_budget` by design (`serve.py:1891`).
     2. `S01` (`Protocol:69`) runs `query "authenticate"` on `P01`, hitting `_query_name_refusal` (`serve.py:2064`) and exiting `3` (`EXIT_AMBIGUOUS`) before BFS runs.
     3. `L01` (`Protocol:76`) excludes `> 30 s` `TIMEOUT` queries from `p95` percentiles AND never times cold CLI `syag query` load (`cli.py:2368`), measuring only warm in-process `_query_graph_text` after pre-warming `_get_trigram_index`.
     4. `SYAG-SECURITY-AND-PRIVACY.md:44-45` maps `path_traversal` to `-k "outside_root"` (`test_detect.py:3499`, an allowed `--include` fallback) instead of `-k "out_of_root"` (`865,879`), and maps `symlink` to an unconditionally Windows-skipped test (`test_atomic_writes.py:196`) violating `PASS`.
     5. `Protocol:90,94,110,121-122` uses the wrong file-container ID helper (`make_id(Path(...).stem)` vs `_file_stem`), fails `loc=` regex on empty `loc=`, omits `$SCRATCH_VENV/bin` in `env -i PATH=...`, omits parent `ns_inode_diff` plumbing & IPv6 `EAFNOSUPPORT` handling, ignores `cli.py:1187` `last_query_stamp` writes on read-only graphs, and underspecifies `M0A` AST sampling (`scip-python`/`scip-typescript`/member calls/multi-imports).
   - **Cycle 2.1 Action Required**: Fix `B01`, `S01`, `§3.1` selectors, `L01` (add cold-CLI probe + treat `timeouts > 0` as `Class P` failure), `Protocol` wrapper/parser/sampler bugs; bind `Class G` explicitly to `grounding_validity_precision`; drop `pack > 2.0 s` (`pack_p95_ms = null`) from `M0B`; explicitly define `NONE` when `M0B` passes; and remove/define `M2c` consistently.

---

### Finding 2 — Storage/Retrieval Split-Brain & Unnecessary `M2a -> M2b` Coupling (`ADR-001` / `ADR-003` / `ADR-004` / `Class G`)
1. **Severity**: **Blocker**
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:34,40,46,49-50,84`; `SYAG-IMPLEMENTATION-ROADMAP.md:19-21`; `SYAG-ARCHITECTURE-FINAL.md:35,98-106`; `SYAG-TECHNICAL-DECISIONS.md:11-15,28-35,50-53`; `SYAG-AGENT-INTEGRATION-PLAN.md:49`.
3. **Simplicity & Architectural Rationale**:
   - **Over-Coupling `M2b` Behind `M2a` (YAGNI Violation)**: `Master Plan:84` and `Roadmap:19-20` make `M2a green` (`syag/fts_index.py` + `index.sqlite` FTS5 BM25 + SQLite CTE + RRF) a hard prerequisite for `M2b` (`ContextPackV1`). If `M0B` triggers only `Class G` (citation precision `< 0.98` while `Recall@10 >= 0.85` and latency/RAM pass), the plan forces building an entire SQLite search/sync subsystem solely to format grounded citations—even though `SYAG-AGENT-INTEGRATION-PLAN.md:49` already defines `compile_context(..., mode="bfs")` over the existing graph without SQLite.
   - **Dual-Store Split-Brain & In-Place Engine Reinvention**: Cycle 2 dropped Cycle 1's rule to improve `serve.py` before adding SQLite FTS5. As proposed, `M2a` leaves `graph.json` canonical alongside `index.sqlite`, moves ONLY cold CLI `query`/`compile_context` onto `index.sqlite` FTS5 (breaking `serve.py`'s stopword/intent stripping, NFKD diacritic folding, `jieba`, and trigram fallback), and leaves MCP `query_graph`, `explain`, `path`, `affected`, and `god_nodes` on NetworkX RAM + `_score_query`. Meanwhile `ADR-003:13` proposes spilling overflow occurrences into `index.sqlite`, contradicting `ADR-001`.
   - **Cycle 2.1 Action Required**: Decouple `M2b` (`ContextPackV1` over `"bfs"`) from `M2a` so `Class G` never triggers `index.sqlite`; require `M2a` only if cold-CLI / `serve.py` profiling confirms in-place `serve.py` fixes cannot satisfy `Class R`/`Class P`; and resolve the `ADR-001`/`ADR-003` storage boundary.

---

### Finding 3 — Tier-0 Security & Offline Hardening Held Hostage Behind Speculative `M3 -> M4a -> M5 -> M6` Waterfall
1. **Severity**: **Blocker**
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:57,61-62,76,85`; `SYAG-IMPLEMENTATION-ROADMAP.md:22-25,28`; `SYAG-SECURITY-AND-PRIVACY.md:16-20`; `SYAG-AGENT-INTEGRATION-PLAN.md:12,19,46,58-59`; frozen `syag/__main__.py:862-863`, `syag/prs.py:149`, `syag/serve.py:3550-3595`, `syag/cli.py:1187-1196`.
3. **Simplicity & Architectural Rationale**:
   - **False Compromise in Phased Gating (`ADR-012`)**: Five concrete `M0`-surfaced security/offline-hygiene gaps are trapped behind unrelated feature expansions (`M2b -> M3 -> M4a -> M5` and deferred `M6`): `_check_skill_version` `$HOME` scan under `SYAG_NO_AUTO_REFRESH=1` (`__main__.py:862-863`), missing `SYAG_OFFLINE=1` `gh` PR tool refusal (`prs.py:149`), Windows reparse-point check (`detect.py`) + `global_graph.py` file lock, `cli.py:1187-1196` `last_query_stamp` write on read-only graphs, and `scripts/verify_zero_cost.py` inside deferred `M6`. If `M0B` returns `NONE` or `M1`, `M2b`–`M5` have zero unlock trigger.
   - **Cycle 2.1 Action Required**: Extract cross-cutting Tier-0 security & offline-hygiene fixes into an independent post-`M0` hardening track decoupled from `M3`/`M4a`/`M6`.

---

### Finding 4 — `Tier L` Trigger vs. `M1a` Schema Hard-Dependencies & `M1a` Spec Defects
1. **Severity**: **Major**
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:48,83`; `SYAG-BENCHMARK-PROTOCOL.md:127-128`; `SYAG-ARCHITECTURE-FINAL.md:69-96,102-103,132-133,164`; `SYAG-IMPLEMENTATION-ROADMAP.md:17-18,38-39`; frozen `extract.py:1601,1616,1632-1646`, `build.py:268-288,2484-2536`.
3. **Simplicity & Architectural Rationale**: `Protocol:127` triggers `M1a` exclusively via `Tier L` while `M2a`/`M2b`/`M3` depend on `M1a` spans/hashes (`span_start/end`, `file_hashes`); `Master Plan:83` leaves unclear whether `M1a -> M1b` re-evaluates `Tier S` or `Tier L`; and `_TSX_CONFIG`, cross-relation `also_seen` + `_evidence()` list skipping (`build.py:285,2492`), and `P01.import` node anchoring (`src_api` vs `src_api_handle_login`) fail on frozen code.

---

### Finding 5 — Ungated Feature Waterfall & Speculative Tooling (`M3`, `M4b`, `M5`, `M6 Candidate C`)
1. **Severity**: **Major**
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:51-53,85`; `SYAG-IMPLEMENTATION-ROADMAP.md:22-25`; `SYAG-AGENT-INTEGRATION-PLAN.md:25-38`; `syag/install.py:1555-1562`; `pyproject.toml:21`; `SYAG-ZERO-COST-ARCHITECTURE.md:56-59`.
3. **Simplicity & Architectural Rationale**: `M3`, `M4b`, and `M5` config patchers unlock without empirical deficit bars on `reflect.py`/`detect.py`/`install.py`; `M4b` is serialized behind `M3`; `~/.codex/config.toml` patching assumes a missing TOML writer dep; `antigravity_install` prints a snippet deliberately; `M6 Candidate C` conflicts with offline execution (`ZERO_COST.md:31-33`) while `Candidate B` cites an ephemeral monotonic clock across reboots.

---

### Finding 6 — Altitude Discipline Violations (`Anti-Weeds`), Cross-Spec Drift & Standalone Gaps in `SYAG-MASTER-PLAN-FINAL.md`
1. **Severity**: **Major**
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:6,15-18,26-34,44-63,71-85`; `SYAG-ARCHITECTURE-FINAL.md:62`; `SYAG-TECHNICAL-DECISIONS.md:39-77`.
3. **Simplicity & Architectural Rationale**: Private helpers and line numbers inside `Feature Design` (`L15-63`), duplicated protocol constants causing summary drift (`>= 40` vs `k = 40`, omitted `actionable_file_count >= 2` and `zero resource regression`), speculative `symbol_uri`, upfront undefined `M0`–`M7`/`RRF`/`SYAG_BACKEND=none`, bare `§3.1`, unlinked `SYAG-TECHNICAL-DECISIONS.md`, and backtick-broken link (`L30`).

---

### Finding 7 — Normative Table Syntax Break, `ContextPackV1` Safety Gaps & Factual Code Mis-Citations
1. **Severity**: **Major**
2. **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:36,75`; `SYAG-SOURCE-ACQUISITION-FINAL.md:21,51,59`; `SYAG-ARCHITECTURE-FINAL.md:107-158`; `SYAG-MASTER-PLAN-FINAL.md:15,18,61,63`; `SYAG-ZERO-COST-ARCHITECTURE.md:58`; frozen `pyproject.toml:22-29`, `serve.py:4387`, `engine.py:9578,9596`, `paths.py:238,771`, `security.py:32-59`.
3. **Simplicity & Architectural Rationale**: `Protocol:36` unescaped `|`; `tree-sitter >= 0.25,<0.26` vs `0.23.0`; `~2.5 MiB` vs `> 5 MiB`; omitted `--transport http`; `engine.py` vs `build.py` `"L<n>"`; `SYAG_MAX_GRAPH_BYTES` default vs hard limit; `cli.py:6061` vs `paths.py:771`; blank `ZERO_COST.md:19`; premature `"Final"` titles vs `Candidate` status; missing `_resolves_under_root` + regular-file + SHA-256 + budget-clamp guards in `ContextPackV1`.

---

### Finding 8 — `M0B` Mount-Namespace Exposure & Static Offline MCP Tool List
1. **Severity**: **Nit**
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:71,75-76`; `SYAG-BENCHMARK-PROTOCOL.md:119-123`; `SYAG-AGENT-INTEGRATION-PLAN.md:12,46`; `syag/serve.py:3550-3595`.
3. **Simplicity & Architectural Rationale**: Bind-mount `$SCRATCH` to `/var/tmp/syag-m0` and overmount real `$HOME` and `/mnt` inside `unshare --mount`; filter network-bound PR tools out of `list_tools()` under `SYAG_OFFLINE=1`.

---

### Finding 9 — Minor Consistency, `M3` Schema Hygiene & Readability Nits
1. **Severity**: **Nit**
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:15,22,29,34,61-63`; `SYAG-ARCHITECTURE-FINAL.md:160-171`; `SYAG-AGENT-INTEGRATION-PLAN.md:36`.
3. **Simplicity & Architectural Rationale**: Enumerate `P01/P02, T01/T02, U01`; split dense `Feature Design` paragraphs; trim promotional filler (`"cleanly"`, `"Deep"`, `"100%"`); move `_check_skill_version` out of OpenCode row into Cross-Cutting CLI; add `ON DELETE CASCADE` on `--purge-hard` and `restore -> CANDIDATE`.

---

## Recommended Cycle 2.1 Remediation Sequence (Minimal Path to Clean Execution)

1. **Fix Immediate `M0` Execution & Decision Blockers (`Finding 1`, `Finding 7`)**: Repair `B01`, `S01`, `§3.1` selectors, `L01` (cold-CLI probe + timeouts fail `Class P`), `Protocol:36` pipe escape, and `Protocol` wrapper/parser/sampler bugs; bind `Class G` to `grounding_validity_precision`; drop `pack > 2.0 s` (`pack_p95_ms = null`) from `M0B`; explicitly define `NONE` when `M0B` passes; align `M2c` / `LadybugDB` trigger wording.
2. **Simplify & Decouple the Post-`M0` Graph (`Findings 2–5`)**: Decouple `M2b` (`ContextPackV1` over `"bfs"`) from `M2a` (`index.sqlite`) and keep `M2a` strictly gated on measured `serve.py` / cold-CLI inadequacy; extract Tier-0 security & offline-hygiene fixes (`_check_skill_version`, `SYAG_OFFLINE=1` `gh` refusal, Windows reparse check, `global_graph.py` lock, `last_query_stamp` read-only flag, `verify_zero_cost.py`) into an independent post-`M0` hardening track; gate `M3`, `M4b`, and `M5` config patchers behind concrete empirical deficit criteria (decoupling `M4b` from `M3`); fix `M1a` schema triggers & `build.py`/`_TSX_CONFIG`/`P01.import` targets; prune `M6 Candidate C`.
3. **Lift Altitude & Sync Citations (`Findings 6–7`, `Nits 8–9`)**: Strip code-level weeds and duplicate `M0B` constants from `SYAG-MASTER-PLAN-FINAL.md`, add an upfront `M0`–`M7` taxonomy overview, fix broken/bare links (`§3.1`, `SYAG-TECHNICAL-DECISIONS.md`, `L30`), and calibrate codebase citations (`pyproject.toml`, `serve.py`, `paths.py`, `ZERO_COST.md`).
