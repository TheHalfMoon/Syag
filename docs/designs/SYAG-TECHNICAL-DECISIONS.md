# Syag 2.0 Architecture Decision Records (`ADR-001` through `ADR-012`)

**Status**: Final Consolidated Decision Record (Target Baseline: `TheHalfMoon/Syag`, Branch `feat/morize-graph-evidence`)
**Supersedes**: Informal or undecided choices flagged in `SYAG-MASTER-PLAN-V2.md`, `SYAG-MASTER-PLAN-V3.md`, and `d607f7f` review audits.
**Related Specs**: [SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md), [SYAG-SOURCE-ACQUISITION-FINAL.md](SYAG-SOURCE-ACQUISITION-FINAL.md), [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md), [SYAG-IMPLEMENTATION-ROADMAP.md](SYAG-IMPLEMENTATION-ROADMAP.md).

---

## Decision Summary Matrix

| ADR | Topic | Decision | Primary Rejected Alternative | Reversal Trigger (Measured) |
| :--- | :--- | :--- | :--- | :--- |
| `ADR-001` | Core Graph Storage | Keep NetworkX + Atomic `graph.json` (`links`) as canonical truth; SQLite `index.sqlite` strictly derived | Rewrite core onto LadybugDB / Kuzu embedded graph DB | Measured > 2.0 GiB RSS or > 250 ms warm p95 after `M2a` SQLite FTS5 projection on 100k-file workload |
| `ADR-002` | Code Intelligence | Dual-layer: Tree-sitter AST with UTF-8 byte spans + official `scip.proto` protobuf ingestion + optional local `scip-*` CLIs | Require Language Server Protocol (`multilspy`) daemon at query time | Official SCIP indexers unavailable for an active target language while LSP achieves >= 0.98 precision without daemon hang |
| `ADR-003` | Symbol Identity & Confidence | Deterministic URI/hash IDs + explicit `EXTRACTED` / `INFERRED` / `AMBIGUOUS` separation + byte-span occurrence records | Heuristic-only string matching or collapsing `calls`/`references` blindly | Byte-span occurrence explosion > 500 MiB JSON cap -> spill occurrence index into `index.sqlite` |
| `ADR-004` | Local Retrieval | SQLite FTS5 (`unicode61` + BM25) + 1-2 hop graph neighborhood + RRF (`k=60`); optional CPU vectors in `M7` | Mandatory dense embeddings / vector DB or external search server | Lexical + graph FTS5 fails `Recall@10` gate (`M2c` conditional vector trigger only after `M2a`/`M2b` measurement) |
| `ADR-005` | Context Compiler (`ContextPackV1`) | Deterministic token budgeter (`approx_char4` or explicit local tokenizer), exact revision & omit reporting | Unbounded plain-text dump (`_subgraph_to_text` raw truncation) | Host MCP clients require streaming chunked responses for packs > 128 KiB |
| `ADR-006` | Project Memory | Clean-room typed local memory tables in SQLite + signed/approved JSON/Markdown export; `.syag_learning.json` kept derived | Hosted Neo4j/FalkorDB Graphiti server or unverified auto-promotion | User teams require Git-committed per-decision YAML files in addition to SQLite store |
| `ADR-007` | Document & Multimodal Parsing | Keep Syag text/Markdown/PDF extractors; add optional `markitdown`/`pdfplumber`/`pypdfium2`; gate `docling` | Bundle full PyTorch/Docling stack in base PyPI wheel | Base wheel size exceeds 25 MiB or cold CLI import exceeds 500 ms |
| `ADR-008` | Agent Host & MCP Integration | Local `stdio` MCP (`modelcontextprotocol/python-sdk`) + structured CLI `--json` across 7 host environments | Per-agent custom forks or background HTTP daemon on fixed shared port | Host environment disallows stdio subprocess spawning |
| `ADR-009` | Security & Privacy Boundary | Fail-closed containment (`paths.py`), sanitization (`security.py`), per-workspace graph binding, bounded OS claims | Universal cross-OS isolation claims from Linux namespace checks | OS capability tests transition from `NOT RUN/UNQUALIFIED` to automated CI pass on Windows/macOS runners |
| `ADR-010` | Commercial Boundary & Licensing | Apache-2.0 OSS core permanently local/free; Pro extensions via Polar.sh MoR + Ed25519 signed offline lease | Hosted API gateway, SaaS license server telemetry, or PolyForm donor imports | Polar.sh discontinues public license-key validation or offline lease standard changes |
| `ADR-011` | Benchmark Statistical Protocol | Dual Tier S / Tier L adapter, 4 pre-pinned repos (2 Python + 2 TS), `M1 > M2` precedence, headroom-safe M2 gates | Ad-hoc runner scripts, `N_repo=1` TS evaluation, uncapped `+0.10` delta | Discovery of upstream licensing change or benchmark contamination in any pre-pinned repo |
| `ADR-012` | Phased Delivery & Zero-Cost CI | Strict phase dependency chain `M0` -> `M1` -> `M2` -> `M3` -> `M4` -> `M5` -> `M6` -> `M7` with AST/network CI guards | Big-bang rewrite merging unmeasured retrieval and memory features at once | None; phased measurement is mandatory under project governance |

---

## Detailed Records

### `ADR-001` — Core Graph Storage Engine & Single Source of Truth

* **Status**: Accepted
* **Context**: Syag builds an atomic `graph.json` (`directed: false`, top-level `links`, restored via `syag/paths.py:load_node_link_graph` / `syag/serve.py:_read_graph`) and stores AST/file cache state in `syag-out/`. Rewriting storage onto an embedded graph engine (`LadybugDB` / `Kuzu`) before measuring bottlenecks would break existing CLI consumers, Graphify compatibility, and `check_graph_file_size_cap`. Meanwhile, repeated 200k-node trigram builds during one-shot queries degrade warm latency when token guards trip.
* **Decision**:
  1. `syag-out/graph.json` (JSON node-link structure + NetworkX in-memory projection) remains the **single canonical source of truth** for the code/knowledge graph across `M0`–`M2`.
  2. In `M2a`, introduce a **strictly derived, rebuildable** SQLite database at `syag-out/index.sqlite` (WAL mode, schema versioned, keyed to `graph.json` SHA-256 and `built_at_commit`) holding FTS5 lexical tables and adjacency indexes.
  3. Any mismatch between `index.sqlite` and `graph.json` SHA-256 triggers deterministic invalidation and rebuild from `graph.json`—never a dual write or split source of truth.
* **Consequences**: Zero breaking format changes for existing `graph.json` tools; cold CLI queries read FTS5 in sub-20 ms without building a 200k-node Python trigram dict in RAM.

### `ADR-002` — Code Intelligence & SCIP Protocol Ingestion

* **Status**: Accepted
* **Context**: Current `syag/extractors/engine.py` emits line-only `"L<n>"` coordinates, skips module-level calls (`T02`, `U01`), omits TypeScript `function_signature` overloads (`syag/extract.py:1616`), strips `local_alias` (`syag/build.py:2336`), and flattens undirected parallel links (`syag/cli.py:6173`). `syag/scip_ingest.py` is currently an unwired JSON skeleton (`ingest_scip_json`) that does not parse binary `scip.proto` (`index.scip`) protobuf files.
* **Decision**:
  1. **M1a (AST Precision Foundation)**: Upgrade Tree-sitter extraction (`engine.py`, `models.py`, `build.py`) to capture exact UTF-8 byte offsets `[start_byte, end_byte)` and 0-based UTF-8 line/column coordinates on declarations and references, parse TS `function_signature` overloads and module-top-level calls/references, preserve directed edge semantics (`src_span`, `local_alias`) inside `evidence` records even when building logical undirected NetworkX views, and hash source files with SHA-256 (`manifest.json` + node/link provenance).
  2. **M1b (Official SCIP Protobuf Ingestion)**: Generate Python bindings from pinned `scip-code/scip@33ef15c4` `scip.proto` (`protobuf` runtime or pure schema decoder), wire `syag/scip_ingest.py` to ingest compiler-accurate `index.scip` files into the unified Syag graph schema with explicit `SymbolRole` mapping (`Definition=0x1`, `Import=0x2`, `WriteAccess=0x4`, `ReadAccess=0x8`, `ForwardDefinition=0x40`) and malformed/oversize protobuf hardening.
  3. **Optional External Indexer Adapters**: Support customer-installed local `scip-typescript` / `scip-python` / `scip-go` / `scip-java` / `rust-analyzer scip` subprocess execution via explicit opt-in (`--scip` / `--scip-index <path>`) with zero automatic downloads or network calls.
* **Qualification Order**: TypeScript (`M1b` Priority 1) -> Python (Priority 2) -> Go/Rust/Java (post-M1).

### `ADR-003` — Symbol Identity, Coordinate Model & Extraction-vs-Inference Separation

* **Status**: Accepted
* **Decision**:
  1. Distinguish **Direct Extraction** (`EXTRACTED`, `score >= 0.90`: binary `scip.proto` `Definition`+`Reference` match, or exact Tree-sitter local scope/import match), **Heuristic Inference** (`INFERRED`, `0.50 <= score < 0.90`: cross-file name matching or dynamic dispatch guess), and **Unresolved Ambiguity** (`AMBIGUOUS`, `score < 0.50` or multi-candidate tie without disambiguator).
  2. Every evidence entry carries `(classification, source_file, source_location, span_utf8: [start, end], target_span_utf8: [start, end], source_sha256, origin)`.
  3. CLI resolution (`explain`, `path`, `affected`) preserves explicit exit code contracts (`EXIT_AMBIGUOUS = 3`, `EXIT_NOT_FOUND = 4`, `EXIT_USAGE = 2`) when ambiguous bare names lack file/ID qualification.

### `ADR-004` — Local Retrieval Architecture

* **Status**: Accepted
* **Decision**:
  1. Replace reliance on full-graph in-memory Python token scanning during one-shot queries with **SQLite FTS5** (`tokenize = 'unicode61 tokenchars "_."'` + Porter disabled for exact symbol preservation; exact identifier boost + camelCase/snake_case split column + docstring/body column with BM25 column weights `(10.0, 4.0, 1.0)`).
  2. Perform bounded 1-hop / 2-hop graph neighborhood expansion around FTS5 top seeds, fusing lexical BM25 rank and structural proximity via Reciprocal Rank Fusion (`RRF(d) = sum(1 / (60 + rank_i(d)))`).
  3. Maintain deterministic `ripgrep` (`rg --json`) or stdlib regex fallback when neither `index.sqlite` nor `graph.json` is built or on exact-literal queries.
  4. **Embeddings / Vector Search (`M7`)**: Strictly optional and disabled by default (`sqlite-vec` + CPU `fastembed` or Ollama HTTP `127.0.0.1`). Core precision, recall, and latency gates must pass without any neural model.

### `ADR-005` — Deterministic Context Compiler (`ContextPackV1`)

* **Status**: Accepted
* **Decision**:
  1. Every retrieval command supporting `--json` or MCP structured responses emits a schema-validated `ContextPackV1` payload containing: `schema_version`, `workspace_root`, `git_head`, `graph_sha256`, `token_accounting` (`tokenizer_id`: `"approx_char4"` or named local tokenizer, `budget`, `used`, `exact`: `bool`), `evidence_items[]` (each with `node_id`, `path`, `span_utf8`, `line_range`, `file_sha256`, `stale`: `bool`, `confidence`, `snippet`), `omitted_summary` (`truncated_count`, `stale_excluded_count`, `ambiguous_candidates[]`), and `uncertainty_notes[]`.
  2. **Honesty Rule**: Whenever using character-division estimation (`len(text) // 4`), `exact` MUST be `false` and `tokenizer_id` MUST equal `"approx_char4"`. Exact token budgets require instantiating a concrete offline tokenizer library (e.g., cached BPE vocab) and setting `exact: true`.
  3. Deduplicate overlapping byte spans within the same file before budget allocation and emit explicit `stale: true` flags whenever current on-disk SHA-256 differs from indexed `file_sha256`.

### `ADR-006` — Project Memory & Temporal Knowledge Architecture

* **Status**: Accepted
* **Context**: Existing `syag/reflect.py` stores query/session observations in `.syag_learning.json` with a 30-day exponential decay (`_DEFAULT_HALF_LIFE_DAYS = 30.0`) and corroboration threshold (`_DEFAULT_MIN_CORROBORATION = 2`), which functions well as derived usage statistics but lacks typed architectural decisions, supersession chains, contradiction handling, or explicit human approval gates. First-party local memory research demonstrated clean separation between **Scope**, **Decision/Claim**, **Evidence Relation**, **State Mutation**, and **Approval/Supersession**.
* **Decision**:
  1. Keep `.syag_learning.json` strictly as derived experiential ranking cache (`syag/reflect.py`).
  2. Add a clean-room local Project Memory store (`syag-out/memory.sqlite`, mirrored on export to human-auditable `syag-out/memory_export.json`) with five explicit entities: `Scope`, `Assertion` (kind: `decision | constraint | pattern | incident`, valid-time `[valid_from, valid_to]`), `Relation` (`SUPPORTS | CONTRADICTS | SUPERSEDES | DERIVED_FROM`), `EvidenceRef` (`path`, `span_utf8`, `file_sha256`, `git_commit`), and `MutationLog` (immutable audit trail with actor and reason).
  3. **Write/Approval Constraint**: Automated extraction may create `CANDIDATE` assertions, never `NORMATIVE` decisions; only an explicit human/agent approval command (`syag memory approve <id>`) promotes an assertion to `NORMATIVE` or marks an older assertion `SUPERSEDED`.
  4. **Staleness & Recovery**: Whenever `syag update` changes or deletes an evidence file referenced by an assertion, affected assertions transition automatically to `NEEDS_REVALIDATION` (or `STALE`), remain excluded from default normative retrieval unless `--include-stale` is passed, and can be forgotten (soft-deleted to quarantine) or restored cleanly.

### `ADR-007` — Documents & Multimodal Knowledge Acquisition

* **Status**: Accepted
* **Decision**:
  1. Retain Syag's zero-heavy-dependency default document path (`syag/ingest.py`) for Markdown, plain text, JSON/YAML, and basic text-layer PDFs.
  2. Add optional Python lightweight document extractors behind `[docs]` (`markitdown`, `pdfplumber`, `pypdfium2`) for structured tables, Office docs (`.docx`/`.xlsx`/`.pptx`), and deterministic UTF-8 page/table coordinates.
  3. Keep heavy ML OCR/layout (`docling`) strictly behind opt-in `[docs-heavy]` extras so base installation stays small, offline, and free of multi-gigabyte model downloads.
  4. Wrap all extracted document prose and table cells inside untrusted-content boundaries before graph storage or agent emission (`sanitize_metadata` + XML/delimiter fencing).

### `ADR-008` — Developer & Agent Integration Contract

* **Status**: Accepted
* **Decision**:
  1. Maintain single core `stdio` MCP server (`syag serve`) compliant with `modelcontextprotocol/python-sdk` and existing tool surface (`query_graph`, `affected`, `get_node`, `get_section`, `get_neighbors`, `get_community`, `god_nodes`, `graph_stats`), plus new `compile_context` and `memory_query` tools introduced in `M2`/`M3`.
  2. Respect `SYAG_NO_AUTO_REFRESH=1` across all installers and CLI invocations to prevent unsolicited filesystem scans or `opencode --version` subprocess calls (`syag/__main__.py:449-456`).
  3. Provide atomic idempotent installer adapters for Codex, Claude Code, Antigravity, Cursor, OpenCode, Gemini CLI, and generic MCP clients, verified offline by `scripts/verify_agent_host_contract.py`.

### `ADR-009` — Security, Trust & Workspace Isolation

* **Status**: Accepted
* **Decision**:
  1. Enforce path containment (`syag/paths.py`, `syag/security.py`), symlink/junction escape rejection, `512 MiB` graph size cap (`SYAG_MAX_GRAPH_BYTES` / `SYAG_MAX_GRAPH_MB`), atomic write-replace (`write_json_atomic`), and secret redaction across CLI/MCP outputs and logs.
  2. Global multi-repo registry (`~/.syag` via `syag/global_graph.py`) stays strictly opt-in; queries execute against an explicitly bound workspace root unless `--global` or `--repos` is specified, and always display source repo tags on every cross-repo hit.
  3. All platform security claims remain explicitly enumerated across 8 capabilities per OS (`PASS`, `NOT RUN/UNQUALIFIED`, `BLOCKED`)—never extrapolated from Linux namespace tests to Windows or macOS.

### `ADR-010` — Commercial Licensing, Zero-Cost Constraint & Offline Entitlement

* **Status**: Accepted
* **Decision**:
  1. Core Syag repository (`TheHalfMoon/Syag`) remains Apache-2.0 open source with full Graphify attribution preserved (`LICENSE-MIT`, `NOTICE`, `SOURCE_PROVENANCE.md`). Zero features already released in OSS are gated or crippled.
  2. Commercial subscriptions fund founder development without creating per-subscriber infra/inference cost: use **Polar.sh** as Merchant of Record (supporting VAT/GST remittance, Stripe Connect Express payouts in Saudi Arabia, downloadable binary/wheel artifacts, private `syag-pro` GitHub repo access, and `/v1/customer-portal/license-keys/{activate,validate,deactivate}` public validation endpoints).
  3. Support air-gapped enterprise or offline developer workstations via an **Ed25519-signed local entitlement lease file** (`~/.syag/license.lease.json`, verified offline with bundled public key) paired with optional periodic Polar customer-portal renewal (14-day local grace window; zero mandatory phone-home on every CLI command).

### `ADR-011` — Benchmark Governance, Dual-Tier Adapter & Statistical Rigor

* **Status**: Accepted
* **Decision**:
  1. Remediate all `d607f7f` audit blockers via [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md): pre-pin 4 repos (`TheHalfMoon/Syag@47d5d2a`, `pallets/click@08b803c`, `colinhacks/zod@9758cb6`, `sindresorhus/ky@3541888`) -> 2 Python + 2 TS repos; define both Tier S (strict byte-span) and Tier L (line+symbol baseline projection); resolve `E01`, `R01`, `S01`, `C01`, `T02.noncall`, `U01`, and `L01` naming/depth/warming bugs; enforce `M1 > M2` tie-break, headroom-safe M2 candidate gates, FN abstention counting, cluster-aware bootstrap (`random.Random(42)`), and Linux/WSL `--net --mount` + `WSLInterop` strip.

### `ADR-012` — Phased Delivery & Zero-Cost CI Gate

* **Status**: Accepted
* **Decision**:
  1. Execute strictly in order: `M0` (re-verified protocol baseline) -> `M1a` (AST spans & provenance) -> `M1b` (SCIP protobuf) -> `M2a` (SQLite FTS5) -> `M2b` (`ContextPackV1`) -> `M2c` (conditional latency/recall remediation if needed) -> `M3` (Project Memory) -> `M4a`/`M4b` (Workspaces & Documents) -> `M5` (Agent Hosts & Packaging) -> `M6` (Commercial Entitlements) -> `M7` (Optional Local Vectors & Cross-OS Polish).
  2. Every PR merges only after passing offline test suite (`SYAG_BACKEND=none`, network namespace where available), static telemetry/external-dependency scan (`ZERO_COST.md`), and `pytest tests/test_architecture_doc.py`.
