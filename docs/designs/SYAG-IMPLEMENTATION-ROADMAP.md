# Syag 2.0 Implementation Roadmap & Future Implementer Runbook

**Status**: Final Phased Execution Plan (`feat/morize-graph-evidence`)
**Governing Spec**: [SYAG-MASTER-PLAN-FINAL.md](SYAG-MASTER-PLAN-FINAL.md)
**Protocol & Statistics**: [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md)
**Architecture & Decisions**: [SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md), [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md)

---

## 1. Phase Gate & Execution Ownership Overview

No downstream production code phase (`M1a`–`M7`) merges without passing its upstream gate and freezing an objective receipt. Only **`M0` (Verification, Freeze & Baseline Measurement)** touches zero runtime code under `syag/` and is immediately ready for execution on Linux/WSL2 ext4.

| Phase | Authorization Status | File Boundary (`C` Create / `M` Modify / `R` Read-Only Scratch) | Entry Gate | Exit Gate & Receipt |
| :--- | :--- | :--- | :--- | :--- |
| **`M0`** (`M0A` + `M0B`) | **READY TO EXECUTE** | `R`: `47d5d2a` (`main`), `2c38fc3` + current branch (`scratch/`). `C`: `docs/qualification/v3-m0-{corpus.json,baseline.json,source-intake.md,decision.md}`. Zero changes to `syag/`, `tests/`, `docs/designs/` | Current Cycle EGM approval + native Linux/WSL2 ext4 + pre-cached wheelhouse | All 4 `v3-m0-*` receipts complete; Tier S & Tier L metrics computed; `v3-m0-decision.md` names single next gap |
| **`M1a`** (AST Byte Spans, Module Scope, Provenance) | Gated on `M0` | `M`: `syag/extract.py`, `syag/extractors/engine.py`, `syag/extractors/models.py`, `syag/extractors/resolution.py`, `syag/build.py`, `syag/export.py`, `syag/detect.py`. `C`: `tests/test_span_precision.py` | `M0` receipt triggers `M1` (`precision < 0.98` or `recall < 0.95`, or `M1` TS/Py gap) | Synthetic `P01`, `P02`, `T01`, `U01` pass Tier S `1.00`; `T02.noncall` emits zero `calls`/`indirect_call`; SHA-256 provenance populated |
| **`M1b`** (Official `scip.proto` Ingestion) | Gated on `M1a` | `C`: `syag/_scip_pb2.py`, `tests/test_scip_binary_ingest.py`. `M`: `syag/scip_ingest.py`, `syag/cli.py`, `NOTICE`, `pyproject.toml` (`protobuf>=5.29,<7` optional or base if tiny) | `M1a` green + TypeScript overload/cross-file gap remaining on `scip-typescript` baseline | `T02.string` (`overload.ts:1`) & `T02.number` (`overload.ts:2`) exact match on `index.scip`; held-out TS/Py `precision >= 0.98`, `recall >= 0.95` |
| **`M2a`** (Derived SQLite FTS5 Index) | Gated on `M0` / `M1` | `C`: `syag/fts_index.py`, `tests/test_fts_index.py`. `M`: `syag/serve.py`, `syag/build.py`, `syag/watch.py`, `syag/cli.py` | `M1` closed OR `M0` selects `M2` (`M1` already >= threshold) | `index.sqlite` WAL + FTS5 builds deterministically from `graph.json`; 100k-file warm `p95 <= 250 ms` (`depth=2`); cold query `< 50 ms`; peak RSS `<= 2.0 GiB` |
| **`M2b`** (Deterministic `ContextPackV1` Compiler) | Gated on `M2a` | `C`: `syag/compiler.py`, `tests/test_context_pack.py`. `M`: `syag/cli.py` (`--json`, `--read-only`), `syag/serve.py` (`compile_context`), `ARCHITECTURE.md` | `M2a` green | Pack latency `<= 2.0 s`; budget never exceeded; `exact: false` when `tokenizer_id == "approx_char4"`; `citation_precision >= 0.98` |
| **`M2c`** (Conditional Retrieval Tuning / LadybugDB Escalation Gate) | Conditional Only | Triggered ONLY if `M2a` + `M2b` fail `Class R`, `Class G`, or `Class P` thresholds on 4-repo holdout | `M2b` fails M2 statistical release gate (`SYAG-BENCHMARK-PROTOCOL.md` §5.2) | Pre-registered tuning/storage RFC reviewed independently before modifying NetworkX/SQLite contract |
| **`M3`** (Local Project Memory) | Gated on `M2b` | `C`: `syag/memory/__init__.py`, `syag/memory/{store,queries,staleness}.py`, `tests/test_project_memory.py`. `M`: `syag/cli.py` (`memory` subcommand), `syag/watch.py`, `syag/serve.py` (`memory_query`) | `M2b` green | Explicit `approve`, `CONTRADICTS`, `SUPERSEDES`, `NEEDS_REVALIDATION` on `update`, `forget`/`restore` pass offline; `.syag_learning.json` untouched as derived cache |
| **`M4a`** (Multi-Repo Scope & Stale Isolation) | Gated on `M3` | `M`: `syag/global_graph.py`, `syag/serve.py`, `syag/cli.py`, `tests/test_global_graph.py`. `C`: `tests/test_workspace_isolation.py` | `M3` green | Zero cross-workspace leakage by default; explicit `--repos` tags every hit with repo slug & revision SHA |
| **`M4b`** (Opt-in Structured Documents `[docs]`) | Gated on `M3` | `M`: `syag/ingest.py`, `pyproject.toml` (`[docs]` `markitdown`, `pdfplumber`, `pypdfium2`; `[docs-heavy]` `docling`), `syag/security.py`. `C`: `tests/test_docs_extraction.py` | `M3` green | Base install runs cleanly without `[docs]`; PDF/Markdown table chunks carry page/cell coordinates and `untrusted_repo_text: true` |
| **`M5`** (Agent Host Installers & Offline Packaging) | Gated on `M4` | `M`: `syag/install.py`, `syag/hooks.py`, `syag/__main__.py`, `scripts/verify_agent_host_contract.py`, `pyproject.toml`. `C`: `docs/HOST_INTEGRATION.md`, `.cursor/`, `.gemini/` templates | `M4a`/`M4b` green | Idempotent install/remove across all 7 hosts; `SYAG_NO_AUTO_REFRESH=1` spawns 0 probes; offline wheelhouse install clean |
| **`M6`** (Commercial Packaging & Offline Entitlements) | Gated on `M5` + Private Pro repo setup | Separate private commercial repo/extension + OSS interface `M`: optional plugin entry-point loader & `scripts/verify_zero_cost.py` cleanly keeping `TheHalfMoon/Syag` Apache-2.0 | `M5` green + Polar.sh product/key config | Polar `/v1/customer-portal/license-keys/{activate,validate,deactivate}` + 14-day Ed25519 offline lease verified; Apache-2.0 core zero-cost offline guaranteed |
| **`M7`** (Optional Local Vectors `[vectors]` & Windows/macOS Full Cert) | Gated on `M5` | `M`: `pyproject.toml` (`[vectors]` `sqlite-vec`, `fastembed`), `syag/fts_index.py`, `syag/serve.py`. `C`: `syag/vec_index.py`, `tests/test_local_vectors.py` | `M5` green + optional Ollama/ONNX CPU benchmark | Opt-in offline model cache improves semantic recall without degrading deterministic precision or requiring runtime internet |

---

## 2. Detailed Module-Level Specifications (`M1a`–`M3` Key Contracts)

### 2.1 `M1a`: Exact Byte Spans & Preserved Directed Evidence
* **`syag/extractors/engine.py`**: Add UTF-8 byte range extraction `_node_span(node) -> [int, int]` from `tree_sitter.Node.start_byte`, `end_byte` (`engine.py` `_loc` keeps `"L<1-based-line>"` for backward compatibility while emitting `"span_utf8": [node.start_byte, node.end_byte]`).
* **Module-Scope Walker**: Extend Python `_collect_python_facts_for_path` and JS/TS `_js_extra_walk` / `_scan_module_dispatch` to emit facts anchored to enclosing module file node (`src_use`, `src_unicode`) for top-level `call` and bare `identifier` RHS references (`const fn = pick;`). Emit `relation="references"` (NOT `calls` / `indirect_call`) for non-invoked identifier bindings.
* **TypeScript Overloads (`syag/extract.py:1616`)**: Add `"function_signature"` to `_TS_CONFIG["function_types"]` (linking signature nodes deterministically to their enclosing overload group symbol ID while preserving declaration byte span).
* **Directed Link Preservation (`syag/build.py:2336`)**: Stop discarding `local_alias` (`edge.pop("local_alias", None)`); serialize `local_alias`, `span_utf8`, `target_span_utf8`, and `source_sha256` inside edge attributes and `also_seen` records.

### 2.2 `M1b`: Binary SCIP Ingestion (`syag/scip_ingest.py`)
* **Public Entrypoint**: `ingest_scip_bytes(payload: bytes, repo_root: Path, *, max_bytes: int = 268435456) -> dict[str, Any]` and `ingest_scip_index(index_path: Path, repo_root: Path) -> dict[str, Any]`.
* **Coordinate Conversion**: Handle both 3-int (`[line, start_col, end_col]`) and 4-int (`[start_line, start_col, end_line, end_col]`) `Occurrence.range`, converting UTF-16 code-unit columns (`TextEncoding.UTF16`, emitted by TypeScript) into exact file UTF-8 byte offsets `[start_byte, end_byte)`.
* **Validation**: Reject paths with leading `/`, `..`, `//`, Windows drive prefixes, or symlinks escaping `repo_root`.

### 2.3 `M2a` & `M2b`: Derived FTS5 + `ContextPackV1` (`syag/fts_index.py` & `syag/compiler.py`)
* **`sync_fts_index(graph_path: Path, sqlite_path: Path) -> bool`**: Reads `graph_sha256`, compares `meta['graph_sha256']`, skips rebuild if equal (`< 2 ms`), otherwise rebuilds atomically inside a single SQLite WAL transaction (`DELETE` + bulk `executemany` + FTS5 `'optimize'`).
* **`compile_context_pack(graph, *, sqlite_path: Path | None, question: str, budget: int = 2000, depth: int = 2, tokenizer: str = "approx_char4", include_stale: bool = False, read_only: bool = True) -> dict[str, Any]`**: Deterministic BM25 + 2-hop RRF (`k=60`) selection, SHA-256 disk staleness verification on selected spans, interval merge deduplication, and `ContextPackV1` emission.

### 2.4 `M3`: Project Memory CLI & APIs (`syag/memory/`)
* CLI verbs:
  * `syag memory propose --scope <scope> --kind <decision|constraint|pattern|incident> --summary <txt> [--evidence <path:start:end>]` -> inserts `CANDIDATE`, logs `MutationLog`.
  * `syag memory approve <assertion_id> [--supersedes <old_id>] [--by <actor>]` -> promotes to `NORMATIVE`, transitions superseded target cleanly.
  * `syag memory list [--state <state>] [--scope <scope>] [--json]`
  * `syag memory forget <assertion_id>` / `syag memory restore <assertion_id>` -> soft quarantine / recovery.

---

## 3. Future Implementer Handoff Runbook (Ready Now for `M0`)

An engineer picking up `M0` from clean checkout on `feat/morize-graph-evidence` executes these exact steps **without inventing thresholds, paths, or parsers**:

1. **Provision Native Linux / WSL2 Ext4 Workspace**:
   * Create `$SCRATCH=/tmp/syag-m0-run` (native ext4, NOT `/mnt/d`), clean subdir `$SCRATCH/main`, `$SCRATCH/branch`, `$SCRATCH/repos`, `$SCRATCH/wheelhouse`, `$SCRATCH/venv`, `$SCRATCH/home`, `$SCRATCH/out`.
   * Export read-only snapshots via `git archive 47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe | tar -x -C "$SCRATCH/main"` and current frozen branch HEAD into `$SCRATCH/branch`.
   * Shallow-fetch the 4 pinned benchmark repositories at exact SHAs (`TheHalfMoon/Syag@47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`, `pallets/click@08b803cf32ceb2ae6a772c62d5da42757a897d44`, `colinhacks/zod@9758cb66f47e82328f80ca59974dad0707f9ed48`, `sindresorhus/ky@3541888878c4d303a8bc2ad61815f4e048f55a5d`) into `$SCRATCH/repos/<name>`.
2. **Pre-Cache Offline Wheelhouse (Prior to Network Denial)**:
   * Build local venv `$SCRATCH/venv` and populate `$SCRATCH/wheelhouse` with `pip wheel --no-deps --no-build-isolation "$SCRATCH/branch" -w "$SCRATCH/wheelhouse"` plus `.[all,dev]` and `build` wheels from lock/upstream cache.
   * Run **M0A** corpus freeze script under `random.Random(42)` over the pre-pinned holdout splits (`SYAG-BENCHMARK-PROTOCOL.md` §4.2), materialize synthetic fixtures `P01`–`U01`, `S01`, `R01`, `L01` (`N=100..100000`), write `docs/qualification/v3-m0-corpus.json` and `docs/qualification/v3-m0-source-intake.md`, and complete independent read-only corpus audit before `M0B`.
3. **Execute Hardened `M0B` Inside Net/Mount Namespace**:
   * Launch exact `env -i ... unshare --user --map-root-user --net --mount` wrapper (`SYAG-BENCHMARK-PROTOCOL.md` §5.1).
   * Verify ELF binaries, zero `/proc/self/fd` pre-opened sockets, positive loopback (`127.0.0.1`), and negative RFC 5737/3849 `connect_ex` (`ENETUNREACH`).
   * Run pytest offline suite (`pytest -q -m "not serial"`, `pytest -q -m serial`, `pytest -q tests/test_architecture_doc.py`), recording every skipped test against the 8-row OS table.
   * Execute synthetic suite (`P01`, `P02`, `T01`, `T02`, `U01`, `E01`, `R01`, `S01`, `B01`, `L01`, `C01`), comparator baselines (`Graphify@da1245e367`, `ripgrep`), and 4-repo holdout benchmark (`Tier S` + `Tier L`, depth `2`, explicit `_get_trigram_index` warm measurement + `30.0` s timeout + `VmHWM` peak RSS).
4. **Emit Receipts & Check Boundaries**:
   * Compute Wilson + cluster-bootstrap CIs (`seed 42`, `10,000` resamples), apply `M1 > M2` tie-break (`SYAG-BENCHMARK-PROTOCOL.md` §5.2), write `docs/qualification/v3-m0-baseline.json` and `docs/qualification/v3-m0-decision.md`.
   * Verify `git diff --name-only` touches ONLY those four new `docs/qualification/v3-m0-*` artifacts; stop on any unverified gap and do not start `M1` code edits without a separate `M1` readiness sign-off.
