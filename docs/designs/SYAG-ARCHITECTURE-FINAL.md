# Syag 2.0 Technical Architecture Specification

**Status**: Candidate Architecture Specification (`feat/morize-graph-evidence`)
**Key Decisions**: [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md) (`ADR-001`–`ADR-012`)
**Existing Verified Modules**: `syag/__main__.py`, `syag/cli.py`, `syag/extract.py`, `syag/build.py`, `syag/export.py`, `syag/serve.py`, `syag/detect.py`, `syag/sections.py`, `syag/paths.py`, `syag/security.py`, `syag/reflect.py`, `syag/ingest.py`, `syag/global_graph.py`, `syag/scip_ingest.py`, `syag/evidence.py`, `syag/validate.py`, `syag/watch.py`, `syag/querylog.py`, `syag/install.py`, `syag/hooks.py`

---

## 1. System Component Overview

```mermaid
flowchart TD
    Repo["Target Workspace (git repo + docs)"] --> Watch["Incremental Watcher / CLI (syag extract . | update .)"]
    Watch --> AstPass["Tree-sitter AST + UTF-8 Byte Spans (M1a)"]
    Watch --> ScipPass["Conditional SCIP Protobuf Overlay scip.proto (M1b if M1a fails Tier S gate)"]
    Watch --> DocPass["Local Doc Extraction detect.py + sections.py + opt-in docs (M4b RFC)"]

    AstPass --> GraphTruth["Canonical Truth: syag-out/graph.json + manifest.json (file_hashes)"]
    ScipPass -. source_sha256 overlay .-> GraphTruth
    DocPass --> GraphTruth

    GraphTruth -->|Derived sync on stat/hash delta if M2a needed| SqliteIdx["Derived Index: syag-out/index.sqlite (WAL + FTS5 BM25, M2a)"]
    GraphTruth -. Explicit --repos only .-> GlobalReg["Opt-in Multi-Repo Registry: ~/.syag (M0H Lock / M4a)"]

    SqliteIdx -->|Unified CLI + MCP query_graph / compile_context (M2a)| Compiler["Deterministic Context Compiler ContextPackV1 (M2b)"]
    GraphTruth -. Direct Class G bfs path or M2a fallback .-> Compiler
    MemStore["Work & Project Memory: reflect.py / memory/*.md + optional memory.sqlite (M3 RFC)"] --> Compiler

    Compiler --> SecGate["Security Filter: redact_secrets + untrusted_repo_text delimiter"]
    SecGate --> CLIOut["CLI (query --json --read-only / explain / path / affected)"]
    SecGate --> MCPOut["MCP Server (syag-mcp / python -m syag.serve: stdio default + --transport http)"]
```

### 1.1 Architectural Invariants
1. **Single Canonical Truth & Derived Index Rule (`ADR-001`, `ADR-003`)**: `syag-out/graph.json` + `syag-out/manifest.json` remain canonical storage (`file_type`, `nodes`, `links`/`edges`, `hyperedges`, `built_at_commit`, plus additive top-level `file_hashes` in `M1a`). If `M2a` triggers and in-place `serve.py` improvements prove insufficient, derived `syag-out/index.sqlite` serves **both CLI (`query`, `compile_context`) and MCP (`query_graph`, `compile_context`)** identically without loading `graph.json` into NetworkX RAM (`GraphTruth` loads only when rebuilding stale `index.sqlite` or running global clustering/`god_nodes`). Canonical occurrence records are never split silently into derived `index.sqlite`; approaching the `SYAG_MAX_GRAPH_BYTES` limit (`512 MiB` default) escalates via `M2c` Storage RFC.
2. **Tier-0 Offline & Hardening Boundary (`ADR-008`, `ADR-009`, `ADR-012`)**: Active `M0` CLI paths run deterministically offline (`SYAG_BACKEND=none`, keys scrubbed, `SYAG_NO_AUTO_REFRESH=1`, `SYAG_QUERY_LOG_DISABLE=1`). Cross-cutting Tier-0 fixes (`SYAG_OFFLINE=1` `gh` PR tool filtering/refusal, `_check_skill_version` suppression, Windows `os.walk` reparse checks, `~/.syag/global-graph.json` locking, `--read-only` query stamp skip) execute in post-`M0` hardening **`M0H`**, decoupled from feature milestones `M3`–`M6`.
3. **Explicit Epistemic Classification (`ADR-003`)**: Edges distinguish `EXTRACTED` (`>= 0.90`), `INFERRED` (`0.50–0.89`), and `AMBIGUOUS` (`< 0.50`).

---

## 2. Canonical Data Schemas & File Contracts

*Normative Span & Line Indexing Rule*: Whenever serialized JSON arrays contain `"span_utf8": [start, end]` or `"target_span_utf8": [start, end]`, both integers always denote **zero-based half-open UTF-8 byte offsets `[start, end)`** matching `tree_sitter.Node.{start_byte, end_byte}`. In contrast, `"line_range": [start_line, end_line]` denotes **1-based inclusive line numbers** aligned with `"L<n>"` display markers.

### 2.1 `graph.json` Additive Provenance Extensions (`M1a`, Conditional)
Preserve top-level `"directed": false`, `"multigraph": false`, `"graph": {...}`, `"nodes": [...]`, `"links": [...]` (plus `--no-cluster` compatibility via `syag/paths.py:load_node_link_graph` normalizing `"edges"|"links"`), `"hyperedges": [...]`, and add compact per-file SHA-256 deduplication (`"file_hashes"`) rather than repeating 64-character hex digests across nodes and links (`512 MiB` `SYAG_MAX_GRAPH_BYTES` default safety):

```json
{
  "file_hashes": {
    "src/auth.py": "c16f61b374271909...",
    "src/api.py": "2a5abdda1145acbd..."
  },
  "nodes": [
    {
      "id": "src_auth_authenticate",
      "label": "authenticate()",
      "file_type": "code",
      "source_file": "src/auth.py",
      "source_location": "L1",
      "span_utf8": [4, 16],
      "_origin": "ast",
      "community": 0
    }
  ],
  "links": [
    {
      "source": "src_api",
      "target": "src_auth_authenticate",
      "relation": "references",
      "confidence": "EXTRACTED",
      "confidence_score": 1.0,
      "source_file": "src/api.py",
      "source_location": "L1",
      "span_utf8": [17, 29],
      "target_span_utf8": [4, 16],
      "_origin": "ast"
    },
    {
      "source": "src_api_handle_login",
      "target": "src_auth_authenticate",
      "relation": "calls",
      "confidence": "EXTRACTED",
      "confidence_score": 1.0,
      "source_file": "src/api.py",
      "source_location": "L3",
      "span_utf8": [80, 91],
      "target_span_utf8": [4, 16],
      "_origin": "ast",
      "also_seen": [
        {
          "relation": "references",
          "source_location": "L3",
          "span_utf8": [80, 91],
          "target_span_utf8": [4, 16],
          "confidence": "EXTRACTED",
          "confidence_score": 1.0
        }
      ]
    }
  ]
}
```
* **Fixes Required in `build.py` & `extract.py` (`M1a`)**:
  1. **No `local_alias` Persistence**: Transient `local_alias` hints popped in `syag/extract.py:15224` and filtered in `syag/build.py:2336` stay internal-only; same-line multi-call disambiguation relies on explicit `span_utf8` + `target` coordinates.
  2. **Preserve `also_seen` Across Both Cross-Relation Paths (`build.py:268, 285, 2484-2536`)**: Extend `_EVIDENCE_KEYS` (`build.py:268`) with `"relation"`, `"span_utf8"`, `"target_span_utf8"`; update `_evidence()` (`build.py:285`) to accept 2-element integer span lists `[start, end]`; and invoke `_fold_also_seen` across **both** cross-relation paths—when incoming `_GENERIC_RELATIONS` (`references`, `uses`, `mentions`) meets an existing specific edge (`calls` at `build.py:2492`) AND when incoming specific `calls` overwrites an existing generic edge (`2493-2535`)—stopping `existing_attrs.pop("also_seen", None)`.
  3. **TS & TSX Config parity (`extract.py:1601, 1616, 1632-1646`)**: Update BOTH `_TS_CONFIG` and `_TSX_CONFIG` `function_types` `frozenset` configurations with `"function_signature"` so overload declarations emit exact `span_utf8` in `.ts` and `.tsx` files.
  4. **Module-Scope Top-Level Facts**: Top-level imports/calls/references (`P01.import` `src/api.py:L1`, `T02` `src/use.ts:L2-L4`, `U01` `src/unicode.py:L4`) attach to the enclosing module file node (`src_api`, `src_use`, `src_unicode`), with non-call bindings emitted as `relation="references"` (never `calls` or `indirect_call`).

### 2.2 Derived Local Search Index (`syag-out/index.sqlite`, `M2a` Conditional After `serve.py` Profiling)
Configured with `PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL; PRAGMA foreign_keys=ON;` (and falling back to SQLite URI `?mode=ro&immutable=1` when `syag-out/` is read-only):
* **`meta(key TEXT PRIMARY KEY, value TEXT NOT NULL)`**: Stores `schema_version="2"`, `graph_mtime_ns`, `graph_size_bytes`, `graph_sha256`, `tokenizer_spec="unicode61 tokenchars '_.' remove_diacritics 2"`.
* **`files(source_file TEXT PRIMARY KEY, sha256 TEXT NOT NULL)`**: Derived per-file hash table (mirroring `file_hashes` or `manifest.json` fallback if `M1a` has not run).
* **`nodes(node_id TEXT PRIMARY KEY, label TEXT, split_tokens TEXT, file_type TEXT, source_file TEXT, source_location TEXT, span_start INT, span_end INT, origin TEXT, community INT, community_name TEXT, docstring TEXT, attrs_json TEXT)`**
* **`edges(id INTEGER PRIMARY KEY, src_id TEXT, tgt_id TEXT, relation TEXT, confidence TEXT, score REAL, source_file TEXT, source_location TEXT, span_start INT, span_end INT, target_span_start INT, target_span_end INT, origin TEXT, context TEXT, weight REAL, also_seen_json TEXT)`** with covering indexes `(src_id, tgt_id)` and `(source_file, span_start)`.
* **`nodes_fts`**: `CREATE VIRTUAL TABLE nodes_fts USING fts5(node_id UNINDEXED, exact_name, split_name, path_and_docs, tokenize='unicode61 tokenchars "_." remove_diacritics 2')` (NFKD-folded split tokens + `jieba` Chinese terms in `split_name`).
* **Unified Query Parity & Incremental Sync Rule**: Cold CLI (`query`, `compile_context`) and MCP (`query_graph`, `compile_context`) stat `graph.json` (`< 0.1 ms`); if `(st_mtime_ns, st_size)` matches `meta` (falling back to `sha256` on drift), `index.sqlite` executes unified queries with zero NetworkX JSON deserialization. Query normalization applies `_QUERY_STOPWORDS` and `_RELATIONAL_INTENT_TERMS` filtering, NFKD diacritic folding, punctuation/operator quoting, and explicit **`OR`-joined** weighted FTS5 matching (`bm25(nodes_fts, 10.0, 4.0, 1.0)`), falling back to `_segment_chinese` / `LIKE` substring search when FTS returns `0` hits, then fusing BM25 ranks with recursive 1–2 hop BFS shortest-weighted-hop ranks via RRF (`k = 60`). Updates hook into both clustered `build.py` and `--no-cluster` (`cli.py:6061`), applying per-file deltas and deferring `FTS5 'optimize'` to `> 5%` updated files.

### 2.3 Deterministic Context Compiler (`ContextPackV1`, `M2b` — Direct `Class G` or Post-`M2a`)
Unified canonical schema across CLI `--json`, `syag.compiler.compile_context_pack`, and MCP `compile_context`. When unlocked via `Class G` without `M2a`, executes directly in `mode="bfs"` over `serve.py`:
```json
{
  "schema_version": "ContextPackV1",
  "mode": "bfs",
  "workspace_root": ".",
  "git_head": "<40-hex-or-null>",
  "graph_sha256": "<64-hex-sha256>",
  "token_accounting": {
    "tokenizer_id": "approx_char4",
    "exact": false,
    "budget": 2000,
    "overhead_tokens": 68,
    "used": 412
  },
  "evidence_items": [
    {
      "rank": 1,
      "node_id": "src_auth_authenticate",
      "kind": "code",
      "classification": "EXTRACTED",
      "score": 1.0,
      "path": "src/auth.py",
      "line_range": [1, 2],
      "span_utf8": [4, 16],
      "file_sha256": "c16f61b374271909...",
      "stale": false,
      "untrusted_repo_text": true,
      "elided": false,
      "snippet": "def authenticate(user):\n    return bool(user)",
      "supporting_edges": [
        {
          "source": "src_api_handle_login",
          "target": "src_auth_authenticate",
          "relation": "calls",
          "source_location": "L3",
          "span_utf8": [80, 91]
        }
      ]
    }
  ],
  "omitted_summary": {
    "budget_truncated_count": 0,
    "deduplicated_span_count": 1,
    "stale_excluded_count": 0,
    "ambiguous_candidates": []
  },
  "uncertainty_notes": []
}
```
* **File-Read Security & Budget Windowing Invariants (`ADR-005`)**:
  1. Before reading or slicing any repository file, `compile_context_pack` MUST verify `detect._resolves_under_root`, check `stat.S_ISREG` (rejecting FIFOs, sockets, and special files), and compare current file SHA-256 against `file_sha256` (from `file_hashes` or `manifest.json` fallback). When modified/stale on disk, set `"stale": true`, omit unsafe byte-offset slices (or fall back safely to line-range decode with `errors="replace"` if `include_stale=True` rather than slicing mid-UTF-8).
  2. When `"span_utf8"` is `null` (pre-`M1a` graphs), window using 1-based inclusive `"line_range"`.
  3. Pack items in RRF/confidence order after per-file overlapping `[span_start, span_end)` interval merge; clamp `remaining = max(0, budget - overhead_tokens)` (appending an explicit warning to `uncertainty_notes` if `overhead_tokens >= budget`). When a rank-1 item exceeds `remaining`, attempt AST-aligned windowing (`signature + matched span_utf8 ± 2 lines` with `"elided": true`) without incrementing `budget_truncated_count`; only omitted items increment `budget_truncated_count`. `tokenizer_id == "approx_char4"` always sets `exact: false`.

### 2.4 Local Project Memory Store (`syag-out/memory.sqlite`, `M3` Conditional Deficit + RFC)
Only materialized if an `M3` RFC proves extending `syag/reflect.py` + `syag-out/memory/*.md` cannot meet documented needs. **Five tables**:
1. `scopes(scope_id TEXT PRIMARY KEY, kind TEXT CHECK(kind IN ('repo','module','symbol','workspace')), target_ref TEXT NOT NULL)`
2. `assertions(assertion_id TEXT PRIMARY KEY, scope_id TEXT REFERENCES scopes(scope_id), kind TEXT CHECK(kind IN ('decision','constraint','pattern','incident')), summary TEXT NOT NULL, body TEXT NOT NULL, state TEXT CHECK(state IN ('CANDIDATE','NORMATIVE','NEEDS_REVALIDATION','SUPERSEDED','QUARANTINED')), valid_from TEXT, valid_to TEXT, superseded_by TEXT, confidence_score REAL, created_at TEXT NOT NULL, approved_by TEXT, approved_at TEXT)`
3. `assertion_evidence(id INTEGER PRIMARY KEY, assertion_id TEXT NOT NULL REFERENCES assertions(assertion_id) ON DELETE CASCADE, path TEXT NOT NULL, span_start INT, span_end INT, file_sha256 TEXT, git_commit TEXT, valid_on_disk INT NOT NULL DEFAULT 1)` (nullable `span_start/span_end` supported pre-`M1a`)
4. `assertion_relations(src_id TEXT NOT NULL REFERENCES assertions(assertion_id) ON DELETE CASCADE, tgt_id TEXT NOT NULL REFERENCES assertions(assertion_id) ON DELETE CASCADE, relation TEXT CHECK(relation IN ('SUPPORTS','CONTRADICTS','SUPERSEDES','DERIVED_FROM')), PRIMARY KEY(src_id, tgt_id, relation))`
5. `mutation_log(seq INTEGER PRIMARY KEY AUTOINCREMENT, assertion_id TEXT, prev_state TEXT, next_state TEXT, actor TEXT, reason TEXT, ts TEXT NOT NULL)`

#### 2.4.1 Memory Lifecycle & Privilege Rules
1. Creating an assertion that conflicts with an active `NORMATIVE` assertion sharing a `scope_id` records `CONTRADICTS` and exposes both until human resolution.
2. `syag update .` checks modified/deleted files against `assertion_evidence.file_sha256` and transitions affected `NORMATIVE` assertions to `NEEDS_REVALIDATION` (`valid_on_disk=0`), logging `actor="syag_update"`.
3. `syag memory approve <id>` MUST execute only under interactive human TTY confirmation (rejecting non-TTY/agent/MCP invocations). `syag memory forget <id> [--purge-hard]` defaults to reversible `QUARANTINED` unless `--purge-hard` triggers cascade removal; `syag memory restore <id>` transitions `QUARANTINED -> CANDIDATE` (never directly to `NORMATIVE` without fresh TTY `approve` and evidence hash check).

### 2.5 Conditional SCIP Binary Ingestion & AST Reconciliation (`syag/scip_ingest.py`, `M1b`)
* Parses `index.scip` via generated `scip-code/scip@33ef15c4` schema enforcing `SYAG_MAX_SCIP_BYTES = 268435456` (`256 MiB`) and rejecting escaping `Document.relative_path` (`/`, `..`, `//`, drive prefixes, out-of-root symlinks).
* Converts `UTF16` / `UTF8` `Occurrence.range` into exact UTF-8 byte bounds `[start, end)`.
* **AST-to-SCIP Identity Merge Contract**: Maps SCIP definitions onto existing AST symbol nodes by exact match on `(normalized_relpath, ast_def_span_overlap)` + canonical symbol name, enriching `scip_symbol` rather than creating duplicate nodes; unmatched external SCIP symbols retain canonical `scip_<hash12>` IDs. Incremental `syag update` invalidates `_origin="scip"` edges touching changed `file_hashes` entries and marks AST fallbacks with `scip_stale: true` until next SCIP pass.

---

## 3. Failure, Concurrency & Durability Semantics

| Failure Scenario | Deterministic Handling | Actual Disk / State Guarantees |
| :--- | :--- | :--- |
| Interrupted `extract` / `update` write | `syag/paths.py:write_text_atomic` / `write_json_atomic` (`195-257, 328-343`) writes sibling temp + `os.replace()`. **Process-kill atomic safety; NOT power-loss durable** (`paths.py:201-203` performs zero `os.fsync()`; Windows `os_replace_with_fallback` at `238` documented). SQLite WAL rolls back uncommitted transactions | Committed `graph.json` and SQLite database remain valid on process kill |
| Concurrent writers (`update` lock) | Advisory lock at **`syag-out/.rebuild.lock`** (`syag/watch.py:741`). Blocking `syag update` (`cli.py:3719`) serializes updates; non-blocking contended rebuilds queue `.pending_incremental` / `.pending_full` markers | Prevents torn concurrent rebuilds |
| Stale `index.sqlite` (`graph.json` changed) | Stat tuple `(st_mtime_ns, st_size)` mismatch triggers `sync_fts_index` per-file delta/rebuild; fallback to `_read_graph` when SQLite unavailable | Prevents silent stale FTS5 hits |
| Missing optional `[scip]`, `[docs]`, `[vectors]` | Tier 0 deterministic pipeline executes normally, recording missing optional capabilities in `uncertainty_notes` | Prevents crashes or credential prompts |
| Input `graph.json` > `SYAG_MAX_GRAPH_BYTES` (`512 MiB` default) | `security.py:check_graph_file_size_cap` (`security.py:32-59`) aborts read (`exit 1`) | Protects host process from unbounded JSON allocation |
