# Syag 2.0 Architecture Decision Records (`ADR-001` through `ADR-012`)

**Status Overview**: Policy & `M0` measurement decisions (`ADR-009`, `ADR-011`, `ADR-012`) are **Accepted for Immediate Enforcement**. Architectural changes (`ADR-001`–`ADR-008`, `ADR-010`) are **Proposed / Conditional (Gated on `M0B` empirical selection or explicit demand/RFC approval)** so unmeasured rewrites are never committed prematurely.

---

## 1. Decision Summary Matrix

| ADR | Topic | Status | Proposed / Active Decision | Primary Rejected Alternative & Rationale | Reversal / Unlock Trigger |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `ADR-001` | Core Graph Storage & Read Path | Proposed (`M2a` if triggered) | Keep NetworkX + Atomic `graph.json` (`links` in clustered, `edges` normalized) with file-level `file_hashes`; `M2a` queries read `index.sqlite` directly without loading NetworkX | Immediate `LadybugDB/Kuzu` C++ rewrite (adds native wheel/ABI risk across 3 OSes before measuring bottlenecks); repeating 64B digests per node/link | Measured `VmHWM > 2.0 GiB` or warm `p95 > 250 ms` persists after `M2a` SQLite projection |
| `ADR-002` | Code Intelligence & SCIP | Proposed (`M1a` active if `M1` triggers; `M1b` conditional) | `M1a`: Tree-sitter UTF-8 `[start, end)` byte spans + module-scope calls/references + TS `function_signature`. `M1b` ONLY if `M1a` misses `>= 0.98 / >= 0.95`: `scip.proto` overlay | `stack-graphs` (high per-language `.tsg` Rust maintenance); `joern` (heavy JVM heap); live `multilspy` daemon (`0.1.1` pre-alpha hangs) | `M1a` satisfies `>= 0.98 / >= 0.95` on 4-repo holdout -> defer `M1b` SCIP protobuf |
| `ADR-003` | Symbol Identity & Confidence | Proposed (`M1a`) | Canonical URI + deterministic hash ID (`ids.py`); explicit `EXTRACTED` (`>= 0.90`) / `INFERRED` (`0.50–0.89`) / `AMBIGUOUS` (`< 0.50`); file-level `file_hashes` + `also_seen` preservation (`build.py`) | Persisting internal `local_alias` (`extract.py:15224`); inflating `graph.json` past `512 MiB` (`SYAG_MAX_GRAPH_BYTES`) cap | Occurrence counts risk `512 MiB` JSON cap -> spill high-cardinality occurrences to `index.sqlite` |
| `ADR-004` | Local Retrieval | Proposed (`M2a` if `M2` triggers) | Escape FTS5 `MATCH` queries over `unicode61 tokenchars '_.'` + BM25 + 1–2 hop graph RRF (`k=60`); `ripgrep` raw fallback; neural `[vectors]` deferred RFC | Replacing `serve.py` ranking unconditionally prior to `M0B`; `bm25s` in-memory arrays duplicate disk FTS5; hosted/cloud vectors violate `ZERO_COST.md` | FTS5 + graph RRF fails `Class R` post-`M2b` -> trigger `[vectors]` RFC |
| `ADR-005` | Deterministic Context Compiler | Proposed (`M2b` if `M2` triggers) | `ContextPackV1` JSON (`classification`, `score`, `budget_truncated_count`, `overhead_tokens`, progressive AST-aligned windowing, explicit `tokenizer_id` honesty) | Raw slicing (`_subgraph_to_text`); dropping oversized rank-1 items wholesale; claiming exact token counts using character division | Client hosts require streamed partial chunks > `128 KiB` |
| `ADR-006` | Local Project Memory | Proposed (`M3` RFC) | First evaluate extending `syag/reflect.py` + `syag-out/memory/*.md`; if typed graph store approved, use SQLite `memory.sqlite` with human-only TTY `approve` | `graphiti`/`mem0` runtime deps (mandate `neo4j`/`qdrant` + `posthog` telemetry); allowing agent CLI/MCP auto-approval (`TH-1` prompt-injection risk) | Evaluation shows markdown/sidecar extensions suffice cleanly without SQLite |
| `ADR-007` | Document Parsing | Proposed (`M4b` RFC) | Anchor extensions on `syag/detect.py` (`[pdf]`/`[office]` extras) + `syag/sections.py`; optional `[docs]` (`markitdown`/`pdfplumber`/`pypdfium2`); defer `docling` `[docs-heavy]` | Modifying `syag/ingest.py` URL saver; bundling multi-hundred-MB PyTorch/OCR layout weights into base Syag wheel | Base wheel size exceeds `25 MiB` or cold import exceeds `500 ms` |
| `ADR-008` | Agent Host & MCP Integration | Proposed (`M5`) | Standardize on `syag-mcp` / `python -m syag.serve` (`13` existing tools + optional `syag serve` alias); targeted MCP JSON/TOML config writers in `install.py`; offline `gh` guard | Rewriting existing `install.py` (already supports 22+ platforms) or allowing `list_prs` to invoke `gh` under `SYAG_OFFLINE=1` | Host environments restrict stdio MCP transport |
| `ADR-009` | Security, Privacy & Capability Bounds | **Accepted Baseline (`M0`–`M7`)** | Bounded 3x8 per-OS capability reporting (`PASS` / `NOT RUN/UNQUALIFIED` / `BLOCKED`); `detect.py:_resolves_under_root`; `512 MiB` `SYAG_MAX_GRAPH_BYTES`; non-`fsync` honesty (`paths.py:201`) | Claiming universal cross-OS isolation from Linux namespace checks; guessing test coverage where unit tests do not exist | Cross-OS automation (`M4`/`M5`) converts `NOT RUN/UNQUALIFIED` rows to `PASS` |
| `ADR-010` | Commercial Boundary & Zero-Cost Compliance | **Deferred Candidate (`M6` Demand Gate)** | Apache-2.0 OSS core permanently local/free (`LICENSE-MIT`, `NOTICE` preserved); `M6` payment/entitlement mechanics deferred pending `COMMERCIAL-BOUNDARY.md:20` proof & zero runtime edge signers | Client-embedded private keys (`COMMERCIAL-BOUNDARY.md:16`); founder-hosted signing edge action (`ZERO_COST.md:15-16`); assuming Polar.sh Saudi eligibility unverified | Written MoR eligibility & user demand validation unlocks `M6` RFC |
| `ADR-011` | Reproducible Benchmark & Decision Protocol | **Accepted for `M0`** | Dual `Tier S` / `Tier L` scoring, 4 pre-pinned repos (`Syag`, `click`, `zod`, `ky`), `M1 > M2` tie-break, headroom-safe `Class R/G/P`, `ABSTENTION` in `FN`, Linux `$HOME/syag-m0-<id>` namespace | Single-repo TS evaluation (`N_repo=1`); `/tmp` mounts overwritten by `tmpfs`; `SYAG_QUERY_LOG=0` path bug; `.[all,dev]` extra bug | Upstream repo license change or benchmark contamination discovered |
| `ADR-012` | Phased Gated Delivery & CI | **Accepted Governance** | Strictly empirically unlocked progression: `M0` -> single `M0B`-selected next phase -> each phase gated by receipt + readiness review | Unmeasured waterfall commits; adding `scripts/verify_zero_cost.py` inside read-only `M0` | None; phased measurement governs all work |

---

## 2. Detailed Architecture Decision Records

### `ADR-001` — Core Graph Storage Engine & Single Canonical Source of Truth
* **Status**: Proposed (`M2a` conditional if `M2` deficit triggers in `M0B`).
* **Context**: Syag currently persists its NetworkX graph atomically in `syag-out/graph.json` and rebuilds an in-memory `_trigram_index` lazily in `_query_graph_text` (or eagerly in MCP `_GraphContextCache`). Rewriting storage onto an embedded C++ graph engine (`LadybugDB/Kuzu`) adds multi-platform wheel fragility before profiling baseline latency/memory. However, loading full JSON + NetworkX in RAM on cold CLI `query` runs and repeating 64-character SHA-256 digests on every node/link creates memory bloat near the `512 MiB` `SYAG_MAX_GRAPH_BYTES` limit (`syag/security.py:49`).
* **Decision**:
  1. `syag-out/graph.json` remains canonical truth across `M0`–`M1`, storing per-file SHA-256 digests once in top-level `file_hashes` (or `manifest.json`), never repeated per node/link.
  2. When `M2a` triggers, introduce strictly derived `syag-out/index.sqlite` (WAL mode), keyed cleanly via fast stat check `(st_mtime_ns, st_size)` + `graph_sha256` fallback and per-file delta updates. Cold CLI read queries (`query`, `compile_context`) MUST query `index.sqlite` directly without loading `graph.json` into NetworkX RAM; NetworkX loads only when `index.sqlite` is absent/stale or for global topology (`god_nodes`, clustering).
* **Rejected Alternative**: Immediate rewrite onto `LadybugDB/Kuzu` (`befee31d`) rejected under YAGNI and binary packaging complexity unless SQLite + NetworkX fails post-`M2a` triggers.
* **Reversal Trigger**: Measured `VmHWM > 2.0 GiB` or warm `p95 > 250 ms` persists after `M2a`.

### `ADR-002` — Code Intelligence, AST Spans & Conditional SCIP Overlay
* **Status**: Proposed (`M1a` active if `M1` triggers; `M1b` conditional on `M1a` post-test metrics).
* **Context**: Current `syag/extractors/engine.py` emits line-only `"L<n>"` strings, skips module top-level calls (`U01`, `T02`), omits TS `function_signature` nodes (`syag/extract.py:1616`), and `syag/scip_ingest.py` is an unwired JSON skeleton (`363` lines).
* **Decision**:
  1. **`M1a` (First AST Step)**: Capture zero-based half-open UTF-8 byte spans `span_utf8: [start, end]` via `tree_sitter.Node.{start_byte, end_byte}`, extend module-scope walkers (`engine.py` `_scan_module_dispatch` / `_scan_js_module_dispatch`, `resolution.py:3848` `_collect_python_facts_for_path`), update `_TS_CONFIG` (`LanguageConfig` dataclass `frozenset`, `extract.py:1601,1616`), and fix `syag/build.py:268,2484-2536` cross-relation `also_seen` folding.
  2. **`M1b` (Strictly Conditional SCIP)**: Unlock ONLY if `M1a` held-out TypeScript or Python accuracy remains `< 0.98` precision or `< 0.95` recall. Generate `syag/_scip_pb2.py` from `scip-code/scip@33ef15c4` (`[scip]` extra with `protobuf>=5.29,<7`), convert `UTF16`/`UTF8` ranges to UTF-8 byte offsets, stamp `_origin="scip"` overlay edges with file `source_sha256` invalidating stale SCIP edges on `syag update`, and reconcile AST<->SCIP nodes deterministically via `(normalized_relpath, ast_def_span_overlap)` + canonical URI so duplicate nodes are never created (`scip_ingest.py:330-345` fix).
* **Rejected Alternative**: `github/stack-graphs` rejected for high Rust rule engineering burden; `joern` rejected for JVM RAM cost; `multilspy` rejected as pre-alpha `0.1.1`.

### `ADR-003` — Symbol Identity, Confidence & Occurrence Storage
* **Status**: Proposed (`M1a`).
* **Decision**: Maintain `EXTRACTED` (`>= 0.90`), `INFERRED` (`0.50–0.89`), and `AMBIGUOUS` (`< 0.50`) edge separation and preserve `references` edges alongside `calls` inside `also_seen` (`syag/build.py:268,2484-2536`). Do NOT persist transient internal `local_alias` (`syag/extract.py:15224` pops it intentionally; `Tier L` disambiguates without it). Deduplicate file hashes via top-level `file_hashes` map to stay well below `512 MiB` (`SYAG_MAX_GRAPH_BYTES`).
* **Rejected Alternative**: Duplicating 64-byte digests across every edge record or flattening multi-relation evidence.

### `ADR-004` — Local Retrieval Architecture
* **Status**: Proposed (`M2a` conditional on `M0B`).
* **Decision**: Use stdlib SQLite FTS5 (`tokenize = 'unicode61 tokenchars "_." remove_diacritics 0'`, column weights `(10.0, 4.0, 1.0)`) ONLY if `M0B` triggers `M2` (`Class R/G/P`). Explicitly escape user query tokens before FTS5 `MATCH` execution (stripping/quoting `::`, `-`, `/`, `*`, `AND`/`OR`/`NOT`/`NEAR` keywords) so arbitrary symbol queries never raise `sqlite3.OperationalError`. Rank 1–2 hop neighborhoods via Reciprocal Rank Fusion (`1 / (60 + rank_i)` ordered by normalized BM25 rank + shortest weighted graph hop distance). Keep `ripgrep` (`--json`) for unindexed/raw regex fallback. Neural vectors (`sqlite-vec`, `fastembed`) remain deferred to a post-`M2` RFC (`[vectors]`).
* **Rejected Alternative**: `bm25s` dense RAM arrays; mandatory neural embeddings violating `ZERO_COST.md`.

### `ADR-005` — Deterministic Context Compiler (`ContextPackV1`)
* **Status**: Proposed (`M2b` conditional).
* **Decision**: Standardize ONE field schema across `SYAG-ARCHITECTURE-FINAL.md`, CLI `--json`, and MCP `compile_context`: `classification` (`EXTRACTED`/`INFERRED`/`AMBIGUOUS`), `score`, `budget_truncated_count`, `overhead_tokens` (measured serialized JSON envelope tokens), `mode` (`"hybrid"`/`"bfs"`), and `untrusted_repo_text: true`. For rank-1 matches exceeding remaining token budget, use **progressive AST-aligned windowing** (signature + matched `[span_utf8 ± k lines]` + folded body summary) so rank-1 citations survive `--budget 200` without mid-identifier truncation. Reconcile legacy `_subgraph_to_text` (`token_budget * 3` at `serve.py:1629`) vs `benchmark.py` / `ContextPackV1` (`len(text) // 4`, `tokenizer_id: "approx_char4"`, `exact: false`).
* **Rejected Alternative**: All-or-nothing whole-body drop (`budget 200` starvation) or uncalibrated exact-token claims.

### `ADR-006` — Project Memory & Human-Only Governance
* **Status**: Proposed (`M3` RFC).
* **Decision**: Before introducing a separate 5-table SQLite database, `M3` MUST first evaluate extending Syag's existing deterministic memory (`syag/reflect.py`, `syag/ingest.py:322-393`, `syag-out/memory/*.md`, `LESSONS.md`, `.syag_learning.json` `_code_fingerprint` staleness). Any typed SQLite extension (`memory.sqlite`) uses strictly five tables (`scopes`, `assertions`, `assertion_evidence` with `span_start INT, span_end INT`, `assertion_relations`, `mutation_log`) with SQL state enum `('CANDIDATE','NORMATIVE','NEEDS_REVALIDATION','SUPERSEDED','QUARANTINED')` (no `'STALE'` alias). **Privilege Boundary**: `syag memory approve` requires interactive human TTY confirmation (prohibiting `--by agent` or MCP auto-promotion to stop `TH-1` prompt-injection elevation).
* **Rejected Alternative**: Importing `graphiti`/`mem0` (`neo4j`/`qdrant`/`posthog`) or unauthenticated agent self-approval.

### `ADR-007` — Document & Multimodal Extraction
* **Status**: Proposed (`M4b` RFC).
* **Decision**: Anchor local document enhancements directly inside **`syag/detect.py`** (`extract_pdf_text`, `docx_to_markdown`, `xlsx_to_markdown`) + `syag/sections.py` using existing `[pdf]`/`[office]` extras cleanly—never overloading `syag/ingest.py` (URL capture + Q&A saver). Add `[docs]` (`markitdown`, `pdfplumber`, `pypdfium2`) only as opt-in extra with `untrusted_repo_text: true` tagging; defer `docling` (`[docs-heavy]`) out of base wheels.
* **Rejected Alternative**: Overloading `ingest.py` or bundling PyTorch OCR weights in base wheels.

### `ADR-008` — Agent Host & MCP Integration
* **Status**: Proposed (`M5`).
* **Decision**: Preserve `syag-mcp` (`pyproject.toml:151`) / `python -m syag.serve` (`serve.py:4364-4434`, `13` tools) and add an optional `syag serve` CLI alias in `M5`. Retain `syag/install.py`'s existing 22+ host install/`uninstall` CLI (`--remove` is rejected), extending targeted JSON/TOML MCP config patchers for the 7 priority targets (`Generic MCP` + `Codex`, `Claude Code`, `Antigravity`, `Cursor`, `OpenCode`, `Gemini CLI`), gating `__main__.py:862-863` `_check_skill_version` behind `SYAG_NO_AUTO_REFRESH=1`, and gating PR MCP tools (`list_prs`, `get_pr_impact`, `triage_prs` spawning `gh`) behind `SYAG_OFFLINE=1` offline refusal.
* **Rejected Alternative**: Rewriting `install.py` from scratch or running unguarded `gh` subprocesses during offline certification.

### `ADR-009` — Security, Privacy & Bounded Cross-OS Claims
* **Status**: **Accepted Baseline (`M0`–`M7`)**.
* **Decision**: Enforce bounded 3-OS × 8-capability reporting (`PASS` / `NOT RUN/UNQUALIFIED` / `BLOCKED`) tied to exact collected tests (`SYAG-SECURITY-AND-PRIVACY.md` §3.1). Document honestly that `syag/paths.py:201-203` performs `os.replace` without `os.fsync()`, symlink traversal containment lives in `syag/detect.py:2506-2510` (`_resolves_under_root`), graph size cap (`512 MiB`) reads `SYAG_MAX_GRAPH_BYTES` (`security.py:49`), and query logs use `SYAG_QUERY_LOG_DISABLE=1` (`querylog.py:24`). Promote Windows/macOS cross-OS qualification into `M0`–`M5` core tracks rather than hiding it inside deferred `M7`.

### `ADR-010` — Commercial Boundary & Deferred Licensing
* **Status**: **Deferred Candidate (`M6` Demand Gate)**.
* **Decision**: Preserve Apache-2.0 OSS core and upstream MIT `NOTICE` / `LICENSE-MIT` attributions. Do not implement payment verification, client DRM, or Polar.sh licensing until demand and seller eligibility (`COMMERCIAL-BOUNDARY.md:20`, written/sandbox Saudi verification) are approved. Prohibit client-embedded private keys and founder-hosted online lease-signing endpoints (`ZERO_COST.md:15-16,34-36`); prefer distribution-time portal gating or static release-time enterprise certificates with explicit expiry/clock-rollback/refund rules (`SYAG-ZERO-COST-ARCHITECTURE.md` §4.2).

### `ADR-011` — Reproducible Benchmark & Statistical Governance
* **Status**: **Accepted for `M0`**.
* **Decision**: Execute `M0A` -> audit -> `M0B` across the 4 pre-pinned repositories (2 Python + 2 TypeScript) and synthetic suite (`P01–U01, R01–C01`) inside hardened Linux/WSL2 namespaces rooted outside `/tmp` (`$HOME/syag-m0-<id>`), recording `runner_source` + `runner_sha256` inside `M0BaselineV1`, using `SYAG_QUERY_LOG_DISABLE=1`, `.[all]` + `--group dev`, `fn{hash16(i)}` (`0` collisions), dual `Tier S` / `Tier L` scoring, `M1 > M2` tie-break, headroom-safe `Class R/G/P`, `ABSTENTION` in `FN`, and micro-pooled file-clustered bootstrap (`seed 42`).

### `ADR-012` — Gated Empirical Milestone Delivery
* **Status**: **Accepted Governance**.
* **Decision**: `M0B` authorizes **at most one** empirically triggered next gap (`M1a` if `M1` triggers, else `M2` if `Class R/G/P` triggers, else `NONE`). Subsequent milestones unlock strictly via prior phase receipts and independent readiness reviews; keep `scripts/verify_zero_cost.py` out of `M0`.
