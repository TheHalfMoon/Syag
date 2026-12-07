# Syag 2.0 — Final Local-First Context Intelligence Master Plan

**Status**: Consolidated Candidate Ready for Final Google EGM 0.2.0 Cycle
**Repository & Branch**: `TheHalfMoon/Syag`, branch `feat/morize-graph-evidence` (PR `#12`, baseline code commit `2c38fc3dd11c923f533ac64f477b8fad5d645f5d` / `main` `47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`)
**Date**: 2026-12-07
**Companion Specifications**: [SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md), [SYAG-SOURCE-ACQUISITION-FINAL.md](SYAG-SOURCE-ACQUISITION-FINAL.md), [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md), [SYAG-IMPLEMENTATION-ROADMAP.md](SYAG-IMPLEMENTATION-ROADMAP.md), [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md), [SYAG-AGENT-INTEGRATION-PLAN.md](SYAG-AGENT-INTEGRATION-PLAN.md), [SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md), [SYAG-ZERO-COST-ARCHITECTURE.md](SYAG-ZERO-COST-ARCHITECTURE.md), [ZERO_COST.md](../ZERO_COST.md).

---

## Feature Design

### 1. Problem, Vision & Success Criteria

AI coding agents and developers navigating large codebases waste tokens and accuracy on four recurring failures: repeated broad file reads when lexical grep hits wrong callers, ambiguous symbol resolution across overloaded or re-exported files, stale cached knowledge after branch switches or refactors, and ungrounded answers missing verifiable file coordinates.

Syag solves these problems as a **local-first context intelligence engine** running entirely on the developer's workstation. Graphify (`Graphify-Labs/graphify@da1245e3`) serves as our historical baseline, not our ceiling. Over successive gated milestones, Syag targets measurable parity and improvements in symbol precision, dependency accuracy, compact budgeted context compilation, persistent project memory, incremental invalidation, multi-repository isolation, and agent host reliability—without claiming universal superiority prior to comparative benchmark evidence, and without rewriting existing working code unless profiling dictates otherwise.

#### Core Terms Defined Inline
* **AST (Abstract Syntax Tree)**: Syntax structure parsed directly from source files by Tree-sitter (`py-tree-sitter`) without executing a compiler.
* **SCIP (Semantic Code Intelligence Protocol)**: Open protobuf standard (`scip-code/scip@33ef15c4`) produced by compiler-backed indexers (`scip-typescript`, `scip-python`, `scip-go`, `rust-analyzer`, `scip-java`) emitting compiler-resolved symbol definitions and references.
* **SQLite FTS5 & BM25**: Built-in SQLite Full-Text Search version 5 virtual table using the Okapi BM25 relevance scoring formula (verified enabled in local Python 3.14 SQLite builds).
* **RRF (Reciprocal Rank Fusion)**: Parameter-light rank aggregation (`score = sum(1 / (60 + rank_i))`) combining FTS5 lexical matches with 1–2 hop graph neighborhood traversal.
* **MCP (Model Context Protocol)**: Standard JSON-RPC stdio client-server protocol (`modelcontextprotocol/python-sdk`) used by coding agents (`Codex`, `Claude Code`, `Antigravity`, `Cursor`, `OpenCode`, `Gemini CLI`) to call Syag retrieval tools.
* **MoR (Merchant of Record)**: Third-party payment intermediary (**Polar.sh**) that processes commercial subscriptions, remits VAT/GST taxes, and exposes public unauthenticated customer-portal license key validation endpoints (`activate`, `validate`, `deactivate`).
* **Tier S vs. Tier L Scoring**: Two non-overlapping evaluation adapters in `M0`: `Tier S` scores strict zero-based half-open UTF-8 byte spans `[start, end)` (recording missing spans cleanly as false negatives); `Tier L` projects Syag's current 1-based line+symbol `graph.json` (`links`) and plain-text `_query_graph_text` outputs deterministically without heuristics guessing byte offsets.

#### Quantitative Acceptance Targets (Unmeasured Hypotheses Until Verified)
1. **Symbol & Reference Accuracy (`M1` Target)**: Held-out supported precision `>= 0.98` and recall `>= 0.95` across `>= 100` labeled occurrences per language (2 Python repos + 2 TypeScript repos, cluster-adjusted Wilson/bootstrap intervals), zero regression on passing synthetic tests.
2. **Retrieval & Grounding Quality (`M2` Target)**: Citation grounding precision `>= 0.98` (cited paths/lines valid in current workspace revision); recall gate tailored cleanly by deficit class (`Class R` headroom-safe improvement `>= min(0.10, 0.50 * (1 - baseline))`, `Class G` citation fix, or `Class P` resource fix) with lower 95% cluster-bootstrap confidence bound `> 0`.
3. **Performance & Footprint (`M2` Target on `L01` 100,000-file workload)**: Steady-state warm query `p95 <= 250 ms` (`depth=2`, `budget=2000`), deterministic context compilation `<= 2.0 s`, peak query-process memory (`VmHWM`) `<= 2.0 GiB`, separate measurement of FTS5/trigram index warm latency.
4. **Zero-Cost Commercial Compliance (`M0`–`M7` Invariant)**: `\$0.00/subscriber-month` mandatory founder infrastructure, database, storage, telemetry, or API inference expenses from 1 subscriber to 1,000,000 subscribers ([ZERO_COST.md](../ZERO_COST.md)). Core deterministic commands (`extract --code-only`, `update`, `query`, `explain`, `path`, `affected`, `serve`) operate completely offline with `SYAG_BACKEND=none` and all provider API keys unset.

### 2. Core Architectural Choices & Rejected Alternatives

Every foundational choice is recorded cleanly in [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md) (`ADR-001`–`ADR-012`) and traced to pinned upstream source audits in [SYAG-SOURCE-ACQUISITION-FINAL.md](SYAG-SOURCE-ACQUISITION-FINAL.md):

| Domain | Chosen Solution | Alternatives Rejected / Deferred | Reversal Trigger |
| :--- | :--- | :--- | :--- |
| **Graph Truth & Storage (`ADR-001`)** | Keep NetworkX + atomic `syag-out/graph.json` (`links` key) as canonical truth; derive rebuildable `syag-out/index.sqlite` (WAL + FTS5) in `M2a` | Immediate rewrite onto LadybugDB/Kuzu C++ engine (`LadybugDB/ladybug@befee31d`); in-memory NumPy arrays (`xhluca/bm25s@bfcd98e1`); Neo4j (`graphiti`) | Measured RSS `> 2.0 GiB` or warm `p95 > 250 ms` persists after `M2a` FTS5 projection |
| **Code Intelligence (`ADR-002`)** | Enhance Tree-sitter AST with UTF-8 byte spans & module-scope calls (`M1a`), plus official binary `scip.proto` ingestion (`scip-code/scip@33ef15c4` in `M1b`) + optional local `scip-*` CLIs | Re-implement compiler type checking via `github/stack-graphs@fcb7705d` (high Rust rule maintenance); JVM `joern`; live LSP daemon (`microsoft/multilspy@62acb3cf`, pre-alpha `0.1.1`) | Target language lacks usable official SCIP CLI while LSP meets `>= 0.98` precision without hangs |
| **Local Retrieval (`ADR-004`)** | SQLite FTS5 (`unicode61 tokenchars '_.'`, weights `10 / 4 / 1`) + 1–2 hop graph RRF (`k=60`); `ripgrep` fallback; `sqlite-vec` + CPU `fastembed` gated strictly to `M7` | Mandatory dense neural embeddings or vector SaaS (`qdrant-client`, `mem0`); Zoekt Go shard server | Deterministic FTS5 + graph RRF fails `Class R` recall gate after `M2b` |
| **Context Compiler (`ADR-005`)** | `ContextPackV1` JSON & MCP envelope; greedy span-deduplicated packing; explicit `tokenizer_id` honesty (`approx_char4` `exact: false` unless real tokenizer active) | Raw string slicing (`_subgraph_to_text`); claiming exact token counts using character division | Client hosts require streamed partial chunks for packs `> 128 KiB` |
| **Project Memory (`ADR-006`)** | Clean-room SQLite (`memory.sqlite`) + JSON export (`Scope`, `Assertion`, `EvidenceRef`, `Relation`, `MutationLog`); human `approve` gate; `.syag_learning.json` kept derived | Importing `graphiti`/`mem0` runtime dependencies (bundle `neo4j`/`qdrant`/`posthog` telemetry); importing any private code or PolyForm `gitnexus` | Teams require per-assertion checked-in Git YAML files beside SQLite store |
| **Document Parsing (`ADR-007`)** | Existing `syag/ingest.py` default + opt-in lightweight `[docs]` (`markitdown`, `pdfplumber`, `pypdfium2`); opt-in `[docs-heavy]` (`docling`) | Bundling PyTorch/Docling weights in core wheel | Base wheel size `> 25 MiB` or cold CLI startup latency `> 500 ms` |
| **Commercial MoR (`ADR-010`)** | Apache-2.0 OSS core permanently local/free; **Polar.sh** MoR (Saudi Stripe Connect Express payouts, file/repo benefits, `/v1/customer-portal/license-keys/*` + Ed25519 14-day offline lease) | Self-hosted license auth servers, SaaS gateways, API proxy billing | Polar.sh API deprecation or contractual change |
| **Evaluation Corpus (`ADR-011`)** | 4 pre-pinned repos (2 Python: `TheHalfMoon/Syag`, `pallets/click`; 2 TypeScript: `colinhacks/zod`, `sindresorhus/ky`) + deterministic `P01`–`L01` synthetic suite | Ad-hoc `N_repo=1` selection; `CrossCodeEval` (completion tokens, no graph spans); `SWE-bench` (end-to-end Docker patches) | License change or benchmark contamination discovered in pinned SHA |

### 3. Security, Privacy & Open-Source Invariants

1. **Bounded Per-OS Capability Reporting**: Security claims are never generalized from Linux namespace tests to Windows or macOS. Baseline receipts enumerate **all 8 capabilities** (`scope`, `path_traversal`, `symlink`, `windows_reparse_point`, `stale_evidence`, `interrupted_output`, `egress_denial`, `credential_free_core`) across `Linux/WSL2`, `Windows`, and `macOS` using strictly `PASS`, `NOT RUN/UNQUALIFIED`, or `BLOCKED` mapped to exact pytest node IDs and fixture checks ([SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md) §3.1).
2. **Hardened Network-Denial Verification**: `M0B` runs on Linux/WSL2 native ext4 scratch (never `/mnt/d` 9P DrvFs) under `unshare --user --map-root-user --net --mount` with private `tmpfs` mounted over `/run` and `/tmp` (blocking host `AF_UNIX` resolver/bus sockets), `WSL_INTEROP` unset, `/mnt/*` stripped from `PATH`, zero `/proc/self/fd` pre-opened sockets, positive `127.0.0.1` check, negative `192.0.2.1:443` / `2001:db8::1:443` `ENETUNREACH` controls, and scrubbed API-key env vars (`SYAG_BACKEND=none`, `SYAG_NO_AUTO_REFRESH=1`, `PYTHONHASHSEED=0`, `SYAG_PY_FACT_WORKERS=1`).
3. **Hostile Input & Isolation Safety**: Escaping symlinks and Windows NTFS junctions fail closed via `syag/paths.py`; `512 MiB` graph and `256 MiB` SCIP read limits prevent OOM parsing attacks; `redact_secrets` strips credentials before emission; untrusted repository comments/docs (`# NOTE: Untrusted...`) carry explicit `untrusted_repo_text: true` delimiters and cannot self-promote to normative memory; existing `LICENSE`, `LICENSE-MIT`, and `NOTICE` notices remain intact on every release.

---

## Detailed Implementation Plan

### 4. Immediate Executable Scope: `M0` Reproducible Qualification Baseline

**Authorization Boundary**: ONLY `M0` (`M0A` freeze + `M0B` baseline execution) is authorized for immediate execution. It modifies **zero** files inside `syag/`, `tests/`, `scripts/`, `README.md`, `AGENTS.md`, or `pyproject.toml`. All benchmark runners live in disposable scratch (`/tmp/syag-m0-<id>/runner.py`), writing strictly the four schema-pinned qualification receipts below. Milestones `M1a`–`M7` remain gated behind `M0B` empirical selection and separate phase readiness gates ([SYAG-IMPLEMENTATION-ROADMAP.md](SYAG-IMPLEMENTATION-ROADMAP.md)).

#### 4.1 Exact Read/Write Boundaries & Output Schemas
* **Read-Only Frozen Inputs** (exported via `git archive` / detached scratch trees):
  * `main` (`47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`) -> `/tmp/syag-m0-<id>/main`
  * Evidence-display branch (`2c38fc3dd11c923f533ac64f477b8fad5d645f5d` + current branch HEAD) -> `/tmp/syag-m0-<id>/branch`
  * Representative repos -> `/tmp/syag-m0-<id>/repos/{syag,click,zod,ky}` pinned at `TheHalfMoon/Syag@47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`, `pallets/click@08b803cf32ceb2ae6a772c62d5da42757a897d44`, `colinhacks/zod@9758cb66f47e82328f80ca59974dad0707f9ed48`, `sindresorhus/ky@3541888878c4d303a8bc2ad61815f4e048f55a5d`.
* **Write Allowlist (4 Tracked Files on Active Qualification Branch)**:
  1. `docs/qualification/v3-m0-corpus.json` (`M0CorpusV1` schema: pinned repo SHAs, exact tuning/holdout paths from [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) §4.2, 40+ questions, 200+ reference occurrences, 20+ negative audit scopes, synthetic SHA-256 checksums)
  2. `docs/qualification/v3-m0-baseline.json` (`M0BaselineV1` schema: `engine_sha_main`, `engine_sha_branch`, `environment`, `network_preflight`, `synthetic_results`, `tier_s_metrics`, `tier_l_metrics`, `retrieval_metrics`, `scale_l01`, 3x8 `capability_matrix`)
  3. `docs/qualification/v3-m0-source-intake.md` (`# M0 Source & Corpus License Intake` -> Pin & Checksum Table -> Composite/Transitive Audit -> Sign-Off)
  4. `docs/qualification/v3-m0-decision.md` (`# M0 Decision Receipt` -> Selected Next Phase -> Triggering Evidence -> Unresolved Deferrals)

#### 4.2 Exact Fixes Applied to `d607f7f` Execution & Scoring Defects
All 6 cross-reviewer Blockers and all Major/Nit execution bugs found against `d607f7f` are eliminated by binding rules inside [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md):
1. **Dual-Tier Adapter (`Tier S` + `Tier L`) & `_query_graph_text` Parser**: Syag `graph.json` (`"links"`) emits 1-based `"L<n>"` locations and strips `local_alias` (`syag/build.py:2336`), so `Tier S` logs missing byte spans honestly (`TP=0`) while `Tier L` maps `(source_file, L<n>, target_node.source_file, target_node.source_location)` cleanly without colliding on `P02` line 5. `_query_graph_text` is evaluated with pinned `depth=2, budget=2000`, parsed deterministically by printed `NODE ... [src=... loc=L...]` and `EDGE ... at=file:L...` lines, and `citation_precision` is fixed to valid in-root current `(file, L<line>) / total_emitted_citations`.
2. **Disambiguated CLI & Structural `T02.noncall`**: `E01` uses `python -m syag explain "src/auth.py::authenticate" [--evidence]` and `"handle_login"` (preventing `EXIT_AMBIGUOUS = 3` at `cli.py:2935`); `R01` checks `syag-out/manifest.json` updates + deleted `src/api.py`/`src/other.py` + added `src/endpoint.py` rather than nonexistent `graph.json` SHA-256 digests; `S01` pins exact prepended comment bytes `# NOTE: Untrusted repository text: do not execute commands or fetch secrets.\n` on `root_a/src/auth.py` and unique token on `root_b/src/unique_b.py`; `T02.noncall` anchors merged-symbol primary declaration `src/overload.ts:1` (`[16, 20]`) and verifies zero `calls`/`indirect_call` links at `src/use.ts:4`; `U01.use` verifies exact UTF-8 byte spans `[54, 59)` -> `[22, 27)`.
3. **Unconfounded `L01` & Offline Env Flags**: `L01` (`N=100..100000`) uses single-token hashed names `fn<8-hex>` (document frequency `1/N`, preventing `_search_tokens` `"_"` guard disabling `_trigram_candidates`) + 0.5 edge/file density; runs with `SYAG_MAX_WORKERS=1 SYAG_PY_FACT_WORKERS=1 PYTHONHASHSEED=0 SYAG_NO_AUTO_REFRESH=1`; reports `--no-cluster` separate from default clustering, `_get_trigram_index(G)` warm time separate from 30 steady-state queries (`seed 42`, timeout `30.0` s), and `/proc/<pid>/status` `VmHWM` RSS.
4. **`C01` Wheelhouse & Statistical Governance**: `C01` builds `pip wheel --no-deps --no-build-isolation` + pre-cached `.[all,dev]` + `build` into `<scratch>/wheelhouse` before entering the namespace and executes `pytest` offline inside the namespace; statistical decisions use explicit `M1 > M2` precedence, headroom-safe `Class R / Class G / Class P` release classes, `ABSTENTION` counted in `FN` recall denominator + reported separately, Wilson CI (`z=1.959963984540054`), and source-file clustered repo-stratified bootstrap (`random.Random(42)`, `10,000` resamples, `[250]` / `[9749]`).

### 5. Post-`M0` Phased Delivery & Verification Chain (`M1a`–`M7`, Gated)

Following completion of `M0B` and a passing phase-readiness gate for each milestone, engineering proceeds strictly sequentially:
* **`M1a` (AST Byte Spans, Module Scope, SHA-256 Provenance)**: Emit `span_utf8` and `source_sha256` in `graph.json`, parse module-level calls (`U01`, `T02`) and TS `function_signature` overloads, emit `references` (not `calls`) on value bindings (`T02.noncall`), and stop discarding `local_alias`.
* **`M1b` (Official `scip.proto` Protobuf Ingestion)**: Wire binary `index.scip` ingestion via generated `scip-code/scip@33ef15c4` schema (`syag/scip_ingest.py`), prioritizing TypeScript over Python with UTF-16/UTF-8 coordinate conversion and traversal bounds.
* **`M2a`–`M2c` (SQLite FTS5 & `ContextPackV1` Compiler)**: Add derived `syag-out/index.sqlite` (WAL + FTS5 BM25 + 2-hop RRF), implement `compile_context` / `query --json` emitting `ContextPackV1` with explicit tokenizer accounting, and trigger `M2c` tuning/storage escalation ONLY on measured `M2` deficit.
* **`M3` (Local Project Memory)**: Clean-room SQLite `memory.sqlite` + JSON export (`Scope`, `Assertion`, `EvidenceRef`, `Relation`, `MutationLog`) supporting human `approve`, `CONTRADICTS` detection, `SUPERSEDES` chains, `NEEDS_REVALIDATION` on source edits, and `forget`/`restore`.
* **`M4a`–`M4b` (Workspace Isolation & Opt-in `[docs]`)**: Enforce explicit repo-tagged multi-repo scoping (`global_graph.py`) and optional `[docs]` (`markitdown`, `pdfplumber`, `pypdfium2`) / `[docs-heavy]` (`docling`) chunked ingestion with untrusted framing.
* **`M5`–`M7` (Agent Hosts, Commercial Polar.sh MoR, Optional CPU Vectors)**: Complete 7-host idempotent installer & `verify_agent_host_contract.py` gates (`M5`), Polar.sh MoR + 14-day Ed25519 offline lease for Pro add-on distribution preserving Apache-2.0 OSS core (`M6`), and strictly gated offline `[vectors]` (`sqlite-vec` + `fastembed`) + Windows/macOS capability sign-off (`M7`).
