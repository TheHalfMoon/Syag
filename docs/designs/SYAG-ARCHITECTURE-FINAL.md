# Syag 2.0 Final Technical Architecture Specification

**Status**: Final Reference Architecture (`feat/morize-graph-evidence`)
**Key Decisions**: [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md) (`ADR-001` through `ADR-012`)
**Existing Verified Modules**: `syag/__main__.py`, `syag/cli.py`, `syag/extract.py`, `syag/build.py`, `syag/export.py`, `syag/serve.py`, `syag/paths.py`, `syag/security.py`, `syag/reflect.py`, `syag/global_graph.py`, `syag/scip_ingest.py`, `syag/evidence.py`, `syag/validate.py`

---

## 1. System Component Overview

```mermaid
flowchart TD
    Repo["Target Workspace (git repo + docs)"] --> Watch["Incremental Watcher / CLI (syag extract | update)"]
    Watch --> AstPass["Tree-sitter AST Extractor + UTF-8 Byte Spans (M1a)"]
    Watch --> ScipPass["SCIP Protobuf Ingester scip.proto (M1b, Optional CLI)"]
    Watch --> DocPass["Document Extractor syag ingest / opt-in docs (M4b)"]

    AstPass --> GraphTruth["Canonical Truth: syag-out/graph.json + manifest.json (SHA-256)"]
    ScipPass --> GraphTruth
    DocPass --> GraphTruth

    GraphTruth --> SqliteIdx["Derived Index: syag-out/index.sqlite (WAL + FTS5 BM25, M2a)"]
    GraphTruth --> GlobalReg["Opt-in Multi-Repo Registry: ~/.syag (M4a)"]
    SqliteIdx -. Optional CPU Vectors .-> VecExt["sqlite-vec + FastEmbed (M7 Gated)"]

    UserMem["Approved User Decisions / Constraints"] --> MemStore["Project Memory: syag-out/memory.sqlite + memory_export.json (M3)"]
    GraphTruth -. Staleness Hook .-> MemStore

    SqliteIdx --> Compiler["Deterministic Context Compiler ContextPackV1 (M2b)"]
    GraphTruth --> Compiler
    MemStore --> Compiler
    VecExt -. RRF Blend .-> Compiler

    Compiler --> SecGate["Security Filter: redact_secrets + untrusted framing"]
    SecGate --> CLIOut["CLI (--json / explain / path / affected)"]
    SecGate --> MCPOut["Stdio MCP Server (syag serve -> Coding Agents)"]
```

### 1.1 Architectural Invariants
1. **Single Canonical Graph Truth (`ADR-001`)**: `syag-out/graph.json` (`nodes`, `links`, `hyperedges`, `graph`, `built_at_commit`) and `syag-out/manifest.json` remain the sole canonical code-graph persistence format. `syag-out/index.sqlite` is strictly a derived rebuildable index keyed to the exact SHA-256 of `graph.json`.
2. **Zero Mandatory Inference or Network (`ADR-010`, `ADR-012`)**: All Tier 0 paths (`extract --code-only`, `update`, `query`, `explain`, `path`, `affected`, `serve`, `memory query`) run offline with `SYAG_BACKEND=none` and all provider API keys unset.
3. **Explicit Epistemic Classification (`ADR-003`)**: Every edge and evidence item separates `EXTRACTED` (`score >= 0.90`: direct AST scope or `scip.proto` compiler match), `INFERRED` (`0.50 <= score < 0.90`), and `AMBIGUOUS` (`< 0.50` or multi-candidate tie).

---

## 2. Canonical Data Schemas & File Contracts

### 2.1 `graph.json` Backward-Compatible Additive Schema (`M1a` & `M1b`)
Existing top-level keys (`"directed": false`, `"multigraph": false`, `"graph": {...}`, `"nodes": [...]`, `"links": [...]`, `"hyperedges": [...]`) stay invariant so `paths.py:load_node_link_graph(..., edges="links")` and `serve.py:_read_graph` never break existing callers.

* **Node Extensions (Additive, Optional for `M0`, Populated in `M1a`/`M1b`)**:
  ```json
  {
    "id": "src_auth_authenticate",
    "label": "authenticate()",
    "file_type": "code",
    "source_file": "src/auth.py",
    "source_location": "L1",
    "span_utf8": [4, 16],
    "symbol_uri": "syag://py/src/auth.py#authenticate",
    "scip_symbol": "scip-python ... authenticate().",
    "source_sha256": "c16f61b374271909...",
    "_origin": "ast",
    "community": 0
  }
  ```
* **Link & Preserved Directed Evidence Extensions (`M1a` Fix for `build.py:2336` & `cli.py:6173`)**:
  Instead of discarding `local_alias` and dropping `references` when `calls` exists, `build_from_json` preserves an array of directional occurrence records inside each link (`"evidence_records"` plus legacy compatibility fields `"relation"`, `"source_location"`, `"also_seen"` consumed by `build.py:edge_evidence` and `evidence.py:format_edge_evidence`):
  ```json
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
    "source_sha256": "2a5abdda1145acbd...",
    "local_alias": "login_check",
    "directed_pair": ["src_api_handle_login", "src_auth_authenticate"],
    "_origin": "ast",
    "also_seen": [
      {
        "relation": "reference",
        "source_location": "L1",
        "span_utf8": [17, 29],
        "target_span_utf8": [4, 16],
        "local_alias": "authenticate",
        "confidence": "EXTRACTED",
        "confidence_score": 1.0
      }
    ]
  }
  ```
* **Module-Scope Anchor Handling (`M1a` Fix for `Finding 5`)**: Top-level module expressions outside `def`/`function` blocks (such as `T02` `src/use.ts:2-4` and `U01` `src/unicode.py:4`) attach with `source` = enclosing file module node (`src_use`, `src_unicode`), carrying exact `span_utf8`, without requiring a wrapper function. Non-call references (`const fn = pick;`) emit `relation="references"` (`INFERRED` or `EXTRACTED` if SCIP-backed), **never** `relation="calls"` or `"indirect_call"`.

### 2.2 Derived Local Search Index (`syag-out/index.sqlite`, `M2a`)
Configured with `PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL; PRAGMA foreign_keys=ON;`:
* **`meta(key TEXT PRIMARY KEY, value TEXT NOT NULL)`**: Stores `schema_version = "2"`, `graph_sha256`, `built_at_commit`, `tokenizer_spec = "unicode61 tokenchars '_.'"`.
* **`nodes(node_id TEXT PRIMARY KEY, label TEXT, split_tokens TEXT, file_type TEXT, source_file TEXT, source_location TEXT, span_start INT, span_end INT, source_sha256 TEXT, origin TEXT, community INT, docstring TEXT)`**.
* **`edges(id INTEGER PRIMARY KEY, src_id TEXT, tgt_id TEXT, relation TEXT, confidence TEXT, score REAL, source_file TEXT, source_location TEXT, span_start INT, span_end INT, target_span_start INT, target_span_end INT, local_alias TEXT, source_sha256 TEXT)`** + covering indexes `(src_id, tgt_id)` and `(source_file, span_start)`.
* **`nodes_fts` (`CREATE VIRTUAL TABLE nodes_fts USING fts5(...)`)**:
  Columns: `node_id UNINDEXED`, `exact_name` (weight `10.0`), `split_name` (camelCase + snake_case tokens, weight `4.0`), `path_and_docs` (file path + rationale/docstring, weight `1.0`); `tokenize = 'unicode61 tokenchars "_." remove_diacritics 0'` (preserving accents like `café` cleanly while tokenizing `snake_case` + dotted identifiers cleanly!).
* **In-Process & Cold Latency**: Querying `nodes_fts` via `bm25(nodes_fts, 10.0, 4.0, 1.0)` + recursive 1-2 hop SQLite CTE on `edges` avoids allocating the 200k-node trigram Python dictionary on CLI one-shot runs.

### 2.3 Deterministic Context Compiler (`ContextPackV1`, `M2b`)
Both `syag query --json` and MCP `compile_context` emit:
```json
{
  "schema_version": "ContextPackV1",
  "workspace_root": "<repo-relative-or-explicit-label>",
  "git_head": "<40-hex-commit-or-null>",
  "graph_sha256": "<64-hex-sha256>",
  "token_accounting": {
    "tokenizer_id": "approx_char4",
    "exact": false,
    "budget": 2000,
    "used": 412,
    "overhead_tokens": 64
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
* **Token Budget Enforcement**: Items are added greedily in fused RRF/confidence rank order after per-file overlapping `[span_start, span_end)` interval merge; an item exceeding remaining `budget - overhead_tokens` is excluded (never half-chopped mid-identifier) and counted in `budget_truncated_count`.

### 2.4 Local Project Memory Store (`syag-out/memory.sqlite`, `M3`)
Four normalized tables + immutable mutation log + deterministic atomic JSON export (`syag-out/memory_export.json`):
* **`scopes(scope_id TEXT PRIMARY KEY, kind TEXT CHECK(kind IN ('repo','module','symbol','workspace')), target_ref TEXT NOT NULL)`**
* **`assertions(assertion_id TEXT PRIMARY KEY, scope_id TEXT, kind TEXT CHECK(kind IN ('decision','constraint','pattern','incident')), summary TEXT NOT NULL, body TEXT NOT NULL, state TEXT CHECK(state IN ('CANDIDATE','NORMATIVE','NEEDS_REVALIDATION','SUPERSEDED','QUARANTINED')), valid_from TEXT, valid_to TEXT, superseded_by TEXT, confidence_score REAL, created_at TEXT NOT NULL, approved_by TEXT, approved_at TEXT)`**
* **`assertion_evidence(id INTEGER PRIMARY KEY, assertion_id TEXT, path TEXT NOT NULL, span_start INT, span_end INT, file_sha256 TEXT, git_commit TEXT, valid_on_disk INT NOT NULL DEFAULT 1)`**
* **`assertion_relations(src_id TEXT, tgt_id TEXT, relation TEXT CHECK(relation IN ('SUPPORTS','CONTRADICTS','SUPERSEDES','DERIVED_FROM')), PRIMARY KEY(src_id, tgt_id, relation))`**
* **`mutation_log(seq INTEGER PRIMARY KEY AUTOINCREMENT, assertion_id TEXT, prev_state TEXT, next_state TEXT, actor TEXT, reason TEXT, ts TEXT NOT NULL)`**

#### Memory Lifecycle Rules
1. Contradiction check: Creating/proposing an `Assertion` against an active `NORMATIVE` assertion sharing a `scope_id` adds a `CONTRADICTS` candidate edge and surfaces both in `memory_query` until explicitly superseded (`SUPERSEDES`) via `syag memory approve <new_id> --supersedes <old_id>`.
2. Staleness invalidation: `syag update .` checks `assertion_evidence.file_sha256` for modified/deleted paths; mismatched/missing files flip `valid_on_disk = 0` and transition linked `NORMATIVE` assertions to `NEEDS_REVALIDATION`, logging `MutationLog` with actor `"syag_update"`.
3. Forgetting & recovery: `syag memory forget <id>` moves state to `QUARANTINED` (never silent data destruction unless `--purge-hard` is passed); `syag memory restore <id>` restores prior state with audit entry.

### 2.5 SCIP Protobuf Ingestion Pipeline (`syag/scip_ingest.py`, `M1b`)
* Parses binary `index.scip` via generated protobuf schema (`scip-code/scip@33ef15c4` `scip.proto`), enforces `SYAG_MAX_SCIP_BYTES = 268435456` (256 MiB), normalizes `Document.relative_path` (rejects `/`, `..`, `//`, symlinks), decodes `[startLine, startChar, endChar]` / 4-element `Occurrence.range` using `Metadata.text_document_encoding` (`UTF8` or `UTF16` surrogate conversion to exact UTF-8 file byte offsets!), maps `SymbolInformation.relationships` (`is_definition`, `is_reference`, `is_implementation`, `is_type_definition`) + `SymbolRole` bitmasks (`Definition=0x1`, `Import=0x2`, `ForwardDefinition=0x40`) into `EXTRACTED` Syag nodes/links, and merges cleanly with Tree-sitter AST structure without breaking non-SCIP languages in multi-language repositories.

---

## 3. Failure, Concurrency & Recovery Semantics

| Failure Scenario | Deterministic Handling | State Left on Disk |
| :--- | :--- | :--- |
| Interrupted `extract` / `update` / `memory` write | Write-temp + `fsync` + `os.replace` (`syag/paths.py:write_json_atomic`); SQLite WAL uncommitted frame rollbacks cleanly | Previous committed `graph.json`, `index.sqlite`, and `memory.sqlite` remain byte-consistent |
| Concurrent writers (`update` while MCP `serve` reads) | Advisory file lock on `syag-out/cache/build.lock` (`test_update_lock_contention.py`); SQLite WAL snapshot isolation for concurrent readers | Reader sees consistent prior snapshot; second writer fails cleanly with exit `1` or waits per lock policy |
| Stale `index.sqlite` (`graph.json` manually replaced) | `meta.graph_sha256 != sha256(graph.json)` triggers automatic derived rebuild or explicit fallback to `_read_graph` | Zero silent stale FTS5 hits |
| Missing optional `[docs]` / `[vectors]` / `scip-*` binaries | Core `Tier 0` continues cleanly using Tree-sitter AST + SQLite FTS5 + `ContextPackV1`, annotating `uncertainty_notes` where optional enrichment was unavailable | Exit `0` for supported core operations; zero crashes |
| Malformed `graph.json` > 512 MiB or corrupt `index.scip` | `check_graph_file_size_cap` / SCIP stream guard aborts before memory allocation (`exit 1`) | Existing files untouched |
