# Syag 2.0 — Local-First Code & Document Graph Master Plan

**Status**: Cycle 2.1 Remediated Candidate Specification (`feat/morize-graph-evidence`, PR `#12`)
**Frozen Code Baseline**: `main` `47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe` vs. evidence-display code baseline `2c38fc3dd11c923f533ac64f477b8fad5d645f5d`
**Policy & Audit Anchors**: [README.md](../../README.md) | [ZERO_COST.md](../ZERO_COST.md) | [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md) | [d607f7f EGM Recheck](egm-v3-d607f7f-antigravity-recheck.md)
**Normative Precedence Rule**: Exact fixture bytes, CLI commands, regexes, schemas, and statistical formulas in [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) govern `M0` execution.

---

## Feature Design

### 1. Problem Statement, Baseline, Milestone Map & Decision Criteria

#### 1.1 Existing System & Problem Statement (`main`, `PR #12`, & `Graphify` Origin)
Syag (`TheHalfMoon/Syag`, `Apache-2.0`) originated from `Graphify-Labs/graphify` (`LICENSE-MIT`, `NOTICE`). Today it ships as a local Python CLI (`syag`) and Model Context Protocol (MCP) server (`syag-mcp` / `python -m syag.serve`) supporting `stdio` (default) and Streamable HTTP (`--transport http`) with `13` tools (no `syag serve` subcommand exists yet). Per [README.md](../../README.md), Syag targets feature parity with upstream Graphify across core indexing and graph commands before adding new subsystems.

* **Core Graph & Auxiliary Modules**:
  * **Extraction & Graph Persistence**: Tree-sitter AST parsing writes an atomic NetworkX graph (`os.replace` on process crash, without power-loss `os.fsync()`) to `syag-out/graph.json` (`"links"` in clustered builds; `"edges"` under `--no-cluster`) alongside `syag-out/manifest.json` (`ast_hash` vs `semantic_hash`), serialized against concurrent writers by an advisory rebuild lock.
  * **Auxiliary Subsystems**: Syag also ships local PDF/Office text and section extraction, URL/Q&A saving, experiential decay memory sidecars, `24` host skill/hook installers, git hooks, out-of-root symlink and `512 MiB` default size guards, secret redaction, and disabled-by-default query logging.
* **What `PR #12` Adds Over `main`**: Optional edge evidence display on explain queries, [ZERO_COST.md](../ZERO_COST.md) financial policy commitments, and Syag 2.0 planning documents. *(Qualification receipts retain the `v3-m0-*` naming series from prior V3 drafts for artifact continuity.)*
* **Observed Gaps Requiring Measurement Before Rewrites**: Existing extractors emit 1-based line numbers (`"L<n>"`) without UTF-8 byte spans; SCIP ingestion is an unwired JSON skeleton; full JSON + NetworkX materialization creates cold-load memory pressure around `200k` nodes; home-directory skill checks and MCP GitHub PR tools still lack offline environment guards; and Windows NTFS directory-walk reparse-point tests do not yet exist. Earlier audit `d607f7f` ([egm-v3-d607f7f-antigravity-recheck.md](egm-v3-d607f7f-antigravity-recheck.md)) blocked execution due to undefined span-to-graph projections, single-repo TypeScript corpus bias, failing synthetic CLI specs, trigram index blowups, and incomplete namespace isolation.

#### 1.2 Goals & Explicit Non-Goals
* **Goals**:
  * Measure `main`, `PR #12`, `Graphify`, and `ripgrep` offline (`M0`) before modifying existing retrieval, storage, or extraction code.
  * Close empirically verified symbol-span, retrieval, citation, or cold-load deficits using the simplest change justified by measurements.
  * Guarantee offline deterministic CLI core execution with `$0.00/subscriber-month` founder infrastructure cost and permanent `Apache-2.0` + `MIT`/`NOTICE` open-source preservation.
  * Isolate cross-cutting Tier-0 security and offline-hygiene fixes (`M0H`) from speculative downstream feature tracks and report bounded per-OS capabilities honestly.
* **Non-Goals**:
  * Zero core database rewrites (`LadybugDB`, or JVM-based `joern` which is permanently rejected) unless post-`M2a` resource limits fail and unlock `M2c`.
  * Zero mandatory cloud hosting, hosted vector/graph SaaS, founder inference proxies, telemetry pipelines, or unguarded execution of repository scripts (only opt-in SCIP compiler adapters can invoke language tooling).
  * Zero extrapolating Linux namespace checks to Windows or macOS, zero modifications outside `docs/qualification/` during `M0`, and zero commercial entitlements (`M6`) or local neural vectors (`M7`) until separate demand/eligibility or post-`M2` RFC gates open.

#### 1.3 Milestone Taxonomy (`M0`–`M7`)
| Code | Phase Scope & Authorization Status | Entry / Unlock Rule |
| :---: | :--- | :--- |
| **`M0`** | **`M0A`** corpus freeze + wheelhouse; **`M0B`** offline baseline & `L01` scale benchmark | **Authorized immediately** upon `M0` EGM sign-off (`0` source edits) |
| **`M0H`** | Tier-0 security & offline hardening (home skill scan & offline `gh` guards, Windows reparse tests, global graph lock, read-only stamp skip, zero-cost CI audit) | Independent post-`M0` track via `M0H` readiness review |
| **`M1a` / `M1b`** | **`M1a`**: Tree-sitter UTF-8 byte spans, module scope, TS/TSX overloads, `file_hashes`, evidence folding. **`M1b`**: conditional binary `scip.proto` overlay | `M1a` if `M0B` fails accuracy/non-call gate; `M1b` if `M1a` `Tier S` misses targets |
| **`M2a` / `M2b` / `M2c`** | **`M2a`**: `serve.py` profiling -> unified SQLite FTS5 + RRF read path. **`M2b`**: deterministic `ContextPackV1` compiler. **`M2c`**: Storage escalation RFC (`LadybugDB` vs SQLite) | `M2a` on `Class R`/`P`; `M2b` directly on `Class G` or after `M2a`; `M2c` only if post-`M2a` fails bounds or nears `512 MiB` |
| **`M3` / `M4a` / `M4b` / `M5`** | **`M3`**: memory extension RFC; **`M4a`**: `--repos` provenance filter; **`M4b`**: opt-in `[docs]` PDF/table parsing; **`M5`**: opt-in MCP config writers & `syag serve` | Independent empirical deficit + standalone readiness RFC per phase |
| **`M6` / `M7`** | **`M6`**: commercial packaging/entitlements; **`M7`**: optional local CPU vectors (`[vectors]`) | **Deferred**: requires `COMMERCIAL-BOUNDARY.md` proof (`M6`) or post-`M2` `Class R` RFC (`M7`) |

#### 1.4 Standalone Reference: Terms, Evaluation Units & Release Classes
* **Framework & Algorithms**:
  * **EGM (Elephant-Goldfish Model)**: Google's multi-stage independent reviewer protocol isolating fresh reviewer contexts from drafting bias.
  * **RRF (Reciprocal Rank Fusion)**: Deterministic rank aggregation combining the BM25 lexical ranked list and shortest-weighted-hop 1–2 hop neighbor ranked list.
  * **`SYAG_BACKEND=none`**: Environment flag disabling optional LLM semantic passes so indexing runs purely via deterministic local parsing.
  * **Exclusions (`gitnexus`)**: Noncommercial `PolyForm-Noncommercial-1.0.0` repository permanently barred from code reuse; `M6` commercial releases would package optional subscriber Pro bundles without restricting `Apache-2.0` OSS capabilities.
* **Dual Evaluation Tiers & Statistical Units**:
  * **Symbol Accuracy (`k = 200` Holdout Occurrences, Wilson 95% CIs)**: `Tier S` verifies zero-based half-open `[start, end)` UTF-8 byte spans, recording missing spans as `ABSTENTION` -> `FN`. `Tier L` maps shipped `graph.json` (`"links"`/`"edges"`) line+symbol coordinates and text-rendered node lines to targets without inventing byte offsets. `overall_recall` counts `ABSTENTION` inside `FN`, whereas `supported_only_recall` excludes unemitted occurrences.
  * **Retrieval & Citation Quality (`k = 40` Held-Out Questions, File-Clustered Bootstrap 95% CIs)**: Evaluates top-10 node `Recall@10` alongside **`grounding_validity_precision`** (cited file/line exists on disk; `topical_citation_precision` tracked separately).
* **Empirical Selection Triggers (`M1`, `Class R / G / P`) & Synthetic Overview**:
  * **`M1` Trigger / Target**: Actionable escalation triggers if `Tier L` yields `precision_point < 0.98` or `overall_recall_point < 0.95` across `>= 2` distinct Holdout files with verified errors in either Python (`100` occ) or TypeScript (`100` occ), or `negative_call_fps > 0`; `M1a`/`M1b` target `>= 0.98` precision and `>= 0.95` overall recall on `Tier S`.
  * **`Class R` (`Recall@10 < 0.85`)**: Triggers `M2a`; target paired gain `>= min(0.10, 0.50 * (1 - baseline))`, 95% `lower_ci > 0`, `grounding_validity_precision` non-inferior (`lower_ci >= -0.005`), and zero resource regression.
  * **`Class P` (`N = 100,000` Python modules: cold `p95 > 500 ms`, warm `p95 > 250 ms`, `VmHWM > 2.0 GiB`, or `timeouts > 0`; `pack_p95_ms = null` in `M0B`)**: Triggers `M2a`; targets `cold p95 <= 500 ms`, `warm p95 <= 250 ms`, `VmHWM <= 2.0 GiB`, `timeouts == 0`, `Recall@10` non-inferior (`lower_ci >= -0.02`), and `grounding_validity_precision >= 0.98`.
  * **`Class G` (`Recall@10 >= 0.85`, `Class P` passes, `grounding_validity_precision < 0.98`)**: Triggers **`M2b` directly** (no `M2a` SQLite required); targets `grounding_validity_precision >= 0.98` (`lower_ci > 0` paired gain), `pack_p95_ms <= 2000 ms`, `Recall@10` non-inferior (`lower_ci >= -0.02`), and zero resource regression.
  * **Budget Estimator**: `ContextPackV1` reports character-based token estimates (`approx_char4`, `exact: false`), distinguishing elided rank-1 AST windows from omitted items.
  * **Synthetic Fixtures (`P01, P02, T01, T02, U01, E01, R01, S01, B01, L01, C01`)**: Cover Python aliases & shadowing (`P01, P02`), TS barrels, overloads & non-call bindings (`T01, T02`), multi-byte UTF-8 (`U01`), explain evidence (`E01`), incremental updates (`R01`), root isolation & prompt-injection framing (`S01`), budget clipping (`B01`), 100k scale (`L01`), and offline wheelhouse install (`C01`).

### 2. High-Altitude Architecture & 12-ADR Decision Table

Syag executes locally across four modular layers:
1. **Indexing & Provenance Layer** ([SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md), [SYAG-SOURCE-ACQUISITION-FINAL.md](SYAG-SOURCE-ACQUISITION-FINAL.md)): Canonical `syag-out/graph.json` (`file_hashes` deduplicated) + conditional AST spans / binary SCIP overlay (`M1`) + local document extraction (`M4b`).
2. **Derived Retrieval & Compilation Layer** ([SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md), [SYAG-IMPLEMENTATION-ROADMAP.md](SYAG-IMPLEMENTATION-ROADMAP.md)): `M2a` (`serve.py` profiling -> unified CLI+MCP `index.sqlite`) -> `M2b` progressive AST-windowed `ContextPackV1` compiler (callable directly via `"bfs"` for `Class G`) + work memory (`M3` RFC).
3. **Host Hardening, Integration & Security Layer** ([SYAG-AGENT-INTEGRATION-PLAN.md](SYAG-AGENT-INTEGRATION-PLAN.md), [SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md)): `M0H` offline/reparse/lock hardening + `syag-mcp` / `python -m syag.serve` across `7` priority target surfaces and `24` existing platform installers (`M5` RFC).
4. **Zero-Cost Commercial Boundary** ([SYAG-ZERO-COST-ARCHITECTURE.md](SYAG-ZERO-COST-ARCHITECTURE.md), [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md)): `$0.00/subscriber-month` founder infrastructure cost; deferred `M6` demand/eligibility gate.

| ADR ([SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md)) | Status | Proposed / Accepted Decision | Primary Rejected Alternative & Rejection Rationale |
| :-: | :--- | :--- | :--- |
| `ADR-001` | Proposed (`M2a`) | Keep `graph.json` (`file_hashes`) canonical; `M2a` routes CLI & MCP through unified `index.sqlite` if needed | `LadybugDB` C++ rewrite pre-profiling; split-brain CLI vs MCP stores |
| `ADR-002` | Proposed (`M1a`/`M1b`) | `M1a` AST spans & module scope; `M1b` `scip.proto` if `M1a` `Tier S` misses `>= 0.98` precision / `>= 0.95` recall | `stack-graphs` (Rust rule burden); `joern` (JVM heap); `multilspy` (`0.1.1`) |
| `ADR-003` | Proposed (`M1a`) | Canonical IDs, `EXTRACTED`/`INFERRED`/`AMBIGUOUS`, `also_seen` across both paths, `M2c` on size limit | Persisting internal aliases; per-edge SHA-256 bloat; spilling canonical records |
| `ADR-004` | Proposed (`M2a`) | Profile `serve.py` first; unified escaped `OR` FTS5 + NFKD + fallback + RRF; `ripgrep` fallback; vectors deferred | `bm25s` RAM duplication; mandatory vectors (`qdrant`/`mem0`) violating `ZERO_COST.md` |
| `ADR-005` | Proposed (`M2b`) | `ContextPackV1` decoupled for `Class G` (`"bfs"`), nullable span fallback, safe file slice guards, `approx_char4` | Coupling `Class G` to SQLite FTS5; slicing unverified paths; claiming exact counts |
| `ADR-006` | Proposed (`M3` RFC) | Require measured `reflect.py` deficit first; conditional 5-table SQLite with human-only TTY `approve` | `graphiti`/`mem0` (`neo4j`/`qdrant`/`posthog`); agent self-approval (`TH-1` risk) |
| `ADR-007` | Proposed (`M4b` RFC) | Require measured document deficit first; extend `detect.py` + `sections.py` via opt-in `[docs]` | Overloading URL saver; bundling PyTorch weights in base wheels; coupling to `M3` |
| `ADR-008` | **`M0H`** + `M5` RFC | Ship `M0H` offline `gh` & skill-scan fixes post-`M0`; preserve `syag-mcp`/HTTP & `24` installers; gate `M5` | Holding Tier-0 offline fixes inside `M3`/`M4a`/`M5`; adding TOML writer deps |
| `ADR-009` | **Accepted Baseline** | 3x8 capability matrix (`PASS` / `NOT RUN/UNQUALIFIED` / `BLOCKED`); process-kill `os.replace` (`fsync`-free); `M0H` reparse & lock fixes | Extrapolating Linux namespaces to Windows/macOS; guessing coverage |
| `ADR-010` | **Deferred (`M6`)** | Permanent `Apache-2.0` core (`MIT`/`NOTICE`); commercial `M6` gated on seller/demand proof (`Candidate A` priority) | Client private keys, runtime polling (`Candidate C`), or hosted edge signers |
| `ADR-011` | **Accepted (`M0`)** | 4 pinned repos, `Tier S`/`Tier L`, `grounding_validity_precision`, timeouts fail `Class P`, bind-mounted Linux ext4 namespace | `N_repo=1` TS bias, `/tmp` tmpfs self-erase, skipping `timeouts` in `p95` |
| `ADR-012` | **Accepted Governance** | `M0B` picks at most one engine milestone + independent `M0H` hardening (`scripts/verify_zero_cost.py` included) | Unmeasured waterfall edits or keeping OSS zero-cost CI inside commercial `M6` |

### 3. Security, Privacy, Operational Risks & Scalability Limits

* **Active `M0` Security & Privacy Controls**: Syag enforces symlink traversal pruning during scans, configurable `SYAG_MAX_GRAPH_BYTES` (`512 MiB` default) file caps, graph read path validation, secret redaction, disabled-by-default query logging (`SYAG_QUERY_LOG_DISABLE=1`), and isolated per-root indexes verified in [SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md) §3.1.
* **Post-`M0` Tier-0 Hardening (`M0H`) & Gated Controls (`M1`–`M5`)**: `M0H` closes directory-walk Windows reparse checks, home-directory skill scan suppression under `SYAG_NO_AUTO_REFRESH=1`, offline `gh` MCP filtering/refusal under `SYAG_OFFLINE=1`, multi-repo registry locking, and read-only query timestamp suppression without waiting for `M3`–`M5`. Future phases add `256 MiB` SCIP caps (`M1b`), untrusted-text delimiters and regular-file/SHA-256 slice guards (`M2b`), and human-only TTY approval (`M3`).
* **Operational Durability & Memory Bounds**: Atomic replacement protects against mid-process kills without power-loss `os.fsync()` guarantees; advisory lock files prevent concurrent rebuild corruption; and large-graph cold-load memory pressure (`~200k` nodes) is mitigated via hash deduplication (`M1a`) and unified SQLite reads (`M2a`), with upstream `Apache-2.0`/`MIT` licensing preserved (`gitnexus` excluded).

---

## Detailed Implementation Plan

### 4. Immediate Executable Scope: `M0` (`M0A` Freeze + `M0B` Verification Baseline)

**Authorization & Sole Permitted Write Boundary**: Authorizing execution covers **`M0` (`M0A` + `M0B`) ONLY**, creating strictly the 4 files under `docs/qualification/` (`v3-m0-corpus.json`, `v3-m0-baseline.json`, `v3-m0-source-intake.md`, `v3-m0-decision.md`) with zero modifications to `syag/`, `tests/`, `scripts/`, `README.md`, `AGENTS.md`, `docs/designs/`, `pyproject.toml`, or any other tracked file. Author the ad-hoc measurement harness `$SCRATCH/runner.py` inside native Linux/WSL2 ext4 (`SCRATCH="$HOME/syag-m0-<id>"`, never `/tmp` and never `/mnt/*` DrvFs) and embed complete `runner_source` and `runner_sha256` inside `v3-m0-baseline.json`. Inside `unshare --mount`, bind-mount `$SCRATCH` to `/var/tmp/syag-m0` and mount private `tmpfs` over `/tmp`, `/run`, `/var/run`, real `$HOME`, and `/mnt` (which isolates `_check_skill_version` local `$HOME` reads during `M0B` prior to `M0H` code suppression). Exact CLI syntax, extractor flags, SCIP oracle rules, parser regexes, and schemas in [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) govern execution; operational shell blocks live in [SYAG-IMPLEMENTATION-ROADMAP.md](SYAG-IMPLEMENTATION-ROADMAP.md) §3.

1. **`M0A` Online Corpus Freeze & Wheelhouse Setup -> `v3-m0-corpus.json` & `v3-m0-source-intake.md`**:
   * Export read-only snapshots of `main` (`47d5d2a`) and `PR #12` runtime baseline (`2c38fc3`, confirmed identical to `doc_freeze_sha`); clone the 4 pinned corpus repos (`TheHalfMoon/Syag`, `pallets/click`, `colinhacks/zod`, `sindresorhus/ky`) plus comparator `Graphify-Labs/graphify@da1245e367935c31d41d6ec99d9d9b6f6f213134`.
   * Pre-cache `"pip>=25.1"`, `setuptools>=83.0.0`, `wheel`, `build`, runtime `".[all]"`, exported `dev-reqs.txt`, and Graphify wheels without `-e` on `pip download` ([SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) §2.3 `C01`).
   * Install `scip-python@74d73bd7`, `scip-typescript@a5c1dc2f`, Node.js `>= 20`, and `protobuf` + `scip.proto@33ef15c4` inside `$SCRATCH/m0a_tools` to run deterministic AST sampling (`random.Random(42)`, pre-filtered to in-repo targets) and dual-labeler adjudication producing `docs/qualification/v3-m0-corpus.json` (exact `k = 40` questions, `k = 200` occurrences, `k = 20` negative audit scopes) and `docs/qualification/v3-m0-source-intake.md`. Audit both files read-only before launching `M0B`.
2. **`M0B` Hardened Offline Namespace Execution -> `v3-m0-baseline.json` & `v3-m0-decision.md`**:
   * Execute `$SCRATCH/runner.py` inside `env -i` + `unshare --user --map-root-user --net --mount` per [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) §5.1 (halt with `egress_denial = "BLOCKED"` if kernel userns restriction blocks `unshare`; verify zero `/proc/self/fd` sockets, new `net` ns inode, `127.0.0.1` loopback, `ENETUNREACH`/`EAFNOSUPPORT` controls, and `SYAG_QUERY_LOG_DISABLE=1`).
   * Install offline inside `$SCRATCH_VENV` (`--no-index --find-links ... --no-build-isolation -e ".[all]" -r dev-reqs.txt`) and run synthetic cases (`P01, P02, T01, T02, U01, E01, R01, S01, B01, L01, C01` including clean-wheel CLI test and `L01` cold-CLI + warm queries), offline pytest suites (`-m "not serial"` and `-m serial`), verified selectors from [SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md) §3.1 (recording Windows/POSIX skip conditions as `NOT RUN/UNQUALIFIED`), 4-repo `Tier S` & `Tier L` scoring, and `Graphify`/`ripgrep` comparators.
   * Write `docs/qualification/v3-m0-baseline.json` (`M0BaselineV1` schema) and `docs/qualification/v3-m0-decision.md` (exact headings in [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) §6).

### 5. Empirical `M0B` Decision Tree & Independent Post-`M0` Tracks

Evaluate [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) §5.2 strictly in precedence order to select **at most one** next engine milestone inside `docs/qualification/v3-m0-decision.md`:
1. **Branch 1 (`M1a`, then conditional `M1b`)**: Select **`M1a`** if `Tier L` fails (`precision_point < 0.98` or `overall_recall_point < 0.95` across `actionable_file_count >= 2` Holdout files in either Python or TypeScript) OR `negative_call_fps > 0` (`TS` precedes `Py`). Implement AST UTF-8 spans, module-scope walkers, TS & TSX `function_signature` updates, cross-relation `also_seen` + list span folding (`syag/build.py:268,285,2484-2536`), and `file_hashes` deduplication; then evaluate `M1a` on **`Tier S`**, unlocking **`M1b`** only if `M1a` `Tier S` still misses `precision >= 0.98` or `overall_recall >= 0.95`. Re-run retrieval and scale measurements on the closed `M1` graph before evaluating Branch 2 or 3.
2. **Branch 2 (`M2a`, conditional `M2c`)**: Else if `Class R` (`Recall@10 < 0.85`) or `Class P` (`N = 100,000`: `cold_p95_ms > 500`, `warm_p95_ms > 250`, `VmHWM > 2.0 GiB`, or `timeouts > 0`) triggers, select **`M2a`**: profile/optimize `syag/serve.py` first, introducing derived `index.sqlite` unified across CLI and MCP only if in-place fixes fail bounds. Unlock `M2c` RFC only if post-`M2a` still misses resource bounds or `graph.json` nears `SYAG_MAX_GRAPH_BYTES`.
3. **Branch 3 (`M2b` Direct)**: Else if `Class G` triggers (`grounding_validity_precision < 0.98` while `Recall@10 >= 0.85` and `Class P` passes), select **`M2b`** directly (`ContextPackV1` in `"bfs"` mode over `serve.py` without building `index.sqlite`).
4. **Branch 4 (`NONE`)**: Else select **`NONE`** (baseline meets `M1` and `M2` thresholds).
* **Independent Post-`M0` Hardening & Gated Future Work**: Execute **`M0H`** Tier-0 hardening (`scripts/verify_zero_cost.py`, Windows reparse tests, `gh` offline gating, `$HOME` skill scan suppression, global-graph lock, `--read-only` query stamp skip) via its own readiness gate independent of `M1`–`M5`. Optional milestones **`M3`**, **`M4a`**, **`M4b`**, and **`M5`** (including applicable host cross-OS qualification per [SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md) §3.1) unlock only when empirical deficit evidence and individual readiness RFCs justify them; **`M6`** (commercial packaging) and **`M7`** (local CPU vectors) remain deferred.
