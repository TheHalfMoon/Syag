# Syag 2.0 Final Technical Architecture Specification

**Status**: Final Unified Architecture Specification (`feat/morize-graph-evidence`)
**Key Decisions**: [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md) (`ADR-001`–`ADR-012`)
**Existing Verified Modules**: `syag/__main__.py`, `syag/cli.py`, `syag/extract.py`, `syag/build.py`, `syag/export.py`, `syag/serve.py`, `syag/detect.py`, `syag/sections.py`, `syag/paths.py`, `syag/security.py`, `syag/reflect.py`, `syag/ingest.py`, `syag/global_graph.py`, `syag/scip_ingest.py`, `syag/evidence.py`, `syag/validate.py`, `syag/watch.py`, `syag/querylog.py`, `syag/install.py`, `syag/hooks.py`

---

## 1. System Component Overview

```mermaid
flowchart TD
    Repo["Target Workspace (git repo + docs)"] --> Watch["Incremental Watcher / CLI (syag extract . | update .)"]
    Watch --> AstPass["Tree-sitter AST + UTF-8 Byte Spans (M1a)"]
    Watch --> ScipPass["Conditional SCIP Protobuf Overlay scip.proto (M1b if M1a fails gate)"]
    Watch --> DocPass["Local Doc Extraction detect.py + sections.py + opt-in docs (M4b)"]

    AstPass --> GraphTruth["Canonical Truth: syag-out/graph.json + manifest.json (file_hashes)"]
    ScipPass -. source_sha256 overlay .-> GraphTruth
    DocPass --> GraphTruth

    GraphTruth -->|Derived sync on stat/hash delta| SqliteIdx["Derived Index: syag-out/index.sqlite (WAL + FTS5 BM25, M2a)"]
    GraphTruth -. Explicit --repos only .-> GlobalReg["Opt-in Multi-Repo Registry: ~/.syag (M4a)"]

    SqliteIdx -->|SQLite-only read path, zero NetworkX load| Compiler["Deterministic Context Compiler ContextPackV1 (M2b)"]
    GraphTruth -. Fallback when SQLite absent or clustering/god_nodes .-> Compiler
    MemStore["Work & Project Memory: reflect.py / memory/*.md + optional memory.sqlite (M3 RFC)"] --> Compiler

    Compiler --> SecGate["Security Filter: redact_secrets + untrusted_repo_text delimiter"]
    SecGate --> CLIOut["CLI (query --json / explain / path / affected)"]
    SecGate --> MCPOut["Stdio MCP Server (syag-mcp / python -m syag.serve)"]
```

### 1.1 Architectural Invariants
1. **Single Canonical Truth & SQLite-First Read Path (`ADR-001`)**: `syag-out/graph.json` + `syag-out/manifest.json` remain the canonical graph persistence store (`file_type`, `nodes`, `links`, `hyperedges`, `built_at_commit`, plus additive top-level `file_hashes` map in `M1a`). In `M2a`, derived `syag-out/index.sqlite` serves cold CLI `query` and `compile_context` requests directly without loading `graph.json` into NetworkX RAM (`GraphTruth` loads only when rebuilding stale `index.sqlite` or running global clustering/`god_nodes`).
2. **Zero Mandatory Inference or Network (`ADR-009`, `ADR-010`, `ADR-012`)**: All Tier 0 paths operate offline (`SYAG_BACKEND=none`, provider keys scrubbed, `SYAG_NO_AUTO_REFRESH=1`, `SYAG_QUERY_LOG_DISABLE=1`, `SYAG_OFFLINE=1` blocking `gh` PR MCP calls in `M5`).
3. **Explicit Epistemic Classification (`ADR-003`)**: Edges distinguish `EXTRACTED` (`>= 0.90`), `INFERRED` (`0.50–0.89`), and `AMBIGUOUS` (`< 0.50`).

---

## 2. Canonical Data Schemas & File Contracts

*Normative Span Representation Note*: Whenever serialized JSON arrays contain `"span_utf8": [start, end]` or `"target_span_utf8": [start, end]`, both integers ALWAYS denote **zero-based half-open UTF-8 byte offsets `[start, end)`** matching `tree_sitter.Node.{start_byte, end_byte}`.

### 2.1 `graph.json` Additive Provenance Extensions (`M1a`, Conditional)
Preserve top-level `"directed": false`, `"multigraph": false`, `"graph": {...}`, `"nodes": [...]`, `"links": [...]` (plus `--no-cluster` compatibility via `syag/paths.py:load_node_link_graph` normalizing `"edges"|"links"`), `"hyperedges": [...]`, and add compact per-file SHA-256 deduplication (`"file_hashes"`) rather than duplicating 64-character hex digests across every node and link (`512 MiB` `SYAG_MAX_GRAPH_BYTES` safety):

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
      "symbol_uri": "syag://py/src/auth.py#authenticate",
      "_origin": "ast",
      "community": 0
    }
  ],
  "links": [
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
          "source_location": "L1",
          "span_utf8": [17, 29],
          "target_span_utf8": [4, 16],
          "confidence": "EXTRACTED",
          "confidence_score": 1.0
        }
      ]
    }
  ]
}
```
* **Fixes Applied to `build.py` & `extract.py`**:
  1. **No `local_alias` Persistence**: Transient `local_alias` hints popped in `syag/extract.py:15224` (`e.pop("local_alias", None)`) and filtered in `syag/build.py:2336` stay internal-only; same-line multi-call disambiguation relies on explicit `span_utf8` + `target` coordinates.
  2. **Preserve `also_seen` Across Specific & Generic Relations (`build.py:268, 2484-2536`)**: Extend `_EVIDENCE_KEYS` (`build.py:268`) to preserve `"relation"`, `"span_utf8"`, `"target_span_utf8"`, and stop popping `also_seen` when overwriting generic `_GENERIC_RELATIONS` (`references`, `uses`, `mentions`) edges (`build.py:2533-2535`), keeping `references` plural (`engine.py:60`) intact alongside `calls`.
  3. **Module-Scope Top-Level Facts**: Top-level calls/references (`T02` `src/use.ts:2-4`, `U01` `src/unicode.py:4`) attach to the enclosing module file node (`src_use`, `src_unicode`), with non-call bindings emitted as `relation="references"` (never `calls` or `indirect_call`).

### 2.2 Derived Local Search Index (`syag-out/index.sqlite`, `M2a` Conditional)
Configured with `PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL; PRAGMA foreign_keys=ON;`:
* **`meta(key TEXT PRIMARY KEY, value TEXT NOT NULL)`**: Stores `schema_version="2"`, `graph_mtime_ns`, `graph_size_bytes`, `graph_sha256`, `tokenizer_spec="unicode61 tokenchars '_.' remove_diacritics 0"`.
* **`files(source_file TEXT PRIMARY KEY, sha256 TEXT NOT NULL)`**: Single authoritative per-file hash table.
* **`nodes(node_id TEXT PRIMARY KEY, label TEXT, split_tokens TEXT, file_type TEXT, source_file TEXT, source_location TEXT, span_start INT, span_end INT, origin TEXT, community INT, docstring TEXT)`**
* **`edges(id INTEGER PRIMARY KEY, src_id TEXT, tgt_id TEXT, relation TEXT, confidence TEXT, score REAL, source_file TEXT, source_location TEXT, span_start INT, span_end INT, target_span_start INT, target_span_end INT, origin TEXT)`** with covering indexes `(src_id, tgt_id)` and `(source_file, span_start)`.
* **`nodes_fts`**: `CREATE VIRTUAL TABLE nodes_fts USING fts5(node_id UNINDEXED, exact_name, split_name, path_and_docs, tokenize='unicode61 tokenchars "_." remove_diacritics 0')`.
* **Freshness & Incremental Sync Rule**: Cold CLI read queries stat `graph.json` (`< 0.1 ms`); if `(st_mtime_ns, st_size)` matches `meta` (falling back to `sha256` verification only on size/mtime drift), `index.sqlite` executes escaped FTS5 `bm25(nodes_fts, 10.0, 4.0, 1.0)` + recursive 1–2 hop SQLite CTE **zero NetworkX JSON deserialization**. Escaping quotes every user token containing non-word punctuation (`::`, `-`, `/`, `*`) or FTS5 boolean operators (`AND`, `OR`, `NOT`, `NEAR`). File updates modify only changed `files` / `nodes` / `edges` rows via per-file `file_hashes` deltas and defer `FTS5 'optimize'` to threshold-triggered maintenance (`> 5%` updated files).

### 2.3 Deterministic Context Compiler (`ContextPackV1`, `M2b` Conditional)
Unified canonical schema across CLI `--json`, `syag.compiler.compile_context_pack`, and MCP `compile_context`:
```json
{
  "schema_version": "ContextPackV1",
  "mode": "hybrid",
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
* **Progressive AST-Aligned Budget Windowing (`ADR-005`)**: Items are packed in RRF/confidence order after overlapping per-file `[span_start, span_end)` interval merge. When a high-ranked symbol exceeds remaining `budget - overhead_tokens`, `compile_context_pack` attempts a progressive syntax-intact folded view (`signature + matched span_utf8 ± 2 lines` with `"elided": true`) before counting it in `budget_truncated_count`. `overhead_tokens` is computed from the serialized envelope metadata; `tokenizer_id == "approx_char4"` ALWAYS sets `exact: false`.

### 2.4 Local Project Memory Store (`syag-out/memory.sqlite`, `M3` Conditional RFC)
Only materialized if `M3` evaluation determines extending `syag/reflect.py` + `syag-out/memory/*.md` is insufficient. **Five tables (4 domain tables + immutable `mutation_log`)**:
1. `scopes(scope_id TEXT PRIMARY KEY, kind TEXT CHECK(kind IN ('repo','module','symbol','workspace')), target_ref TEXT NOT NULL)`
2. `assertions(assertion_id TEXT PRIMARY KEY, scope_id TEXT, kind TEXT CHECK(kind IN ('decision','constraint','pattern','incident')), summary TEXT NOT NULL, body TEXT NOT NULL, state TEXT CHECK(state IN ('CANDIDATE','NORMATIVE','NEEDS_REVALIDATION','SUPERSEDED','QUARANTINED')), valid_from TEXT, valid_to TEXT, superseded_by TEXT, confidence_score REAL, created_at TEXT NOT NULL, approved_by TEXT, approved_at TEXT)`
3. `assertion_evidence(id INTEGER PRIMARY KEY, assertion_id TEXT, path TEXT NOT NULL, span_start INT, span_end INT, file_sha256 TEXT, git_commit TEXT, valid_on_disk INT NOT NULL DEFAULT 1)`
4. `assertion_relations(src_id TEXT, tgt_id TEXT, relation TEXT CHECK(relation IN ('SUPPORTS','CONTRADICTS','SUPERSEDES','DERIVED_FROM')), PRIMARY KEY(src_id, tgt_id, relation))`
5. `mutation_log(seq INTEGER PRIMARY KEY AUTOINCREMENT, assertion_id TEXT, prev_state TEXT, next_state TEXT, actor TEXT, reason TEXT, ts TEXT NOT NULL)`

#### 2.4.1 Memory Lifecycle & Privilege Rules
1. Creating an assertion that conflicts with an active `NORMATIVE` assertion sharing a `scope_id` records `CONTRADICTS` and exposes both until human resolution.
2. `syag update .` checks modified/deleted files against `assertion_evidence.file_sha256` and transitions affected `NORMATIVE` assertions to `NEEDS_REVALIDATION` (`valid_on_disk=0`), logging `actor="syag_update"`.
3. `syag memory approve <id>` MUST execute only under interactive human TTY confirmation (rejecting non-TTY/agent/MCP invocations). `syag memory forget <id> [--purge-hard]` defaults to reversible `QUARANTINED` unless `--purge-hard` is explicitly passed.

### 2.5 Conditional SCIP Binary Ingestion & AST Reconciliation (`syag/scip_ingest.py`, `M1b`)
* Parses `index.scip` via generated `scip-code/scip@33ef15c4` schema enforcing `SYAG_MAX_SCIP_BYTES = 268435456` (`256 MiB`) and rejecting escaping `Document.relative_path` (`/`, `..`, `//`, drive prefixes, out-of-root symlinks).
* Converts `UTF16` / `UTF8` `Occurrence.range` into exact UTF-8 byte bounds `[start, end)`.
* **AST <-> SCIP Identity Merge Contract**: Maps SCIP definitions onto existing AST symbol nodes by exact match on `(normalized_relpath, ast_def_span_overlap)` + canonical symbol name/URI, enriching `scip_symbol` rather than creating duplicate nodes; un-matched external SCIP symbols retain canonical `scip_<hash12>` IDs. Incremental `syag update` invalidates `_origin="scip"` edges touching changed `file_hashes` entries and marks AST fallbacks with `scip_stale: true` until next SCIP pass.

---

## 3. Failure, Concurrency & Durability Semantics

| Failure Scenario | Deterministic Handling | Actual Disk / State Guarantees |
| :--- | :--- | :--- |
| Interrupted `extract` / `update` write | `syag/paths.py:write_text_atomic` / `write_json_atomic` (`195-257, 328-343`) writes sibling temp + `os.replace()`. **Process-kill atomic safety; NOT power-loss durable** (`paths.py:201-203` performs zero `os.fsync()`; Windows `WinError 5/32/17` fallback rename window documented). SQLite WAL rolls back uncommitted transactions | Committed `graph.json` and SQLite database remain valid on process kill |
| Concurrent writers (`update` lock) | Advisory lock at **`syag-out/.rebuild.lock`** (`syag/watch.py:741`). Blocking `syag update` (`cli.py:3719`) serializes cleanly; non-blocking contended rebuilds queue `.pending_incremental` / `.pending_full` markers | Zero torn concurrent rebuilds |
| Stale `index.sqlite` (`graph.json` changed) | Stat tuple `(st_mtime_ns, st_size)` mismatch triggers `sync_fts_index` per-file delta/rebuild; explicit fallback to `_read_graph` | Zero silent stale FTS5 hits |
| Missing optional `[scip]`, `[docs]`, `[vectors]` | Tier 0 deterministic pipeline executes normally, noting missing optional capabilities in `uncertainty_notes` | Zero crashes or network prompts |
| Input `graph.json` > `512 MiB` | `security.py:check_graph_file_size_cap` (`SYAG_MAX_GRAPH_BYTES` at `security.py:49`) aborts read (`exit 1`) | Protects host process from unbounded JSON allocation |
