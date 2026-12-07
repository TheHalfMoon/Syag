# Syag 2.0 Implementation Roadmap & Future Implementer Runbook

**Status**: Final Phased Execution Plan (`feat/morize-graph-evidence`)
**Governing Plan**: [SYAG-MASTER-PLAN-FINAL.md](SYAG-MASTER-PLAN-FINAL.md)
**Normative M0 Protocol**: [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md)
**Architecture & Decisions**: [SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md), [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md)

---

## 1. Phase Gate & Empirical Escalation Chain

Only **`M0` (`M0A` Freeze + `M0B` Baseline Verification)** is authorized for immediate execution (`0` edits inside `syag/`, `tests/`, `scripts/`, or `pyproject.toml`). Upon `M0B` completion, `v3-m0-decision.md` unlocks **at most one** empirically triggered next milestone (`M1a` if `M1` fires per `SYAG-BENCHMARK-PROTOCOL.md` §5.2; else `M2` if `Class R/G/P` fires; else `NONE`).

| Phase | Gate Status | Exact File Boundary (`C` Create / `M` Modify / `R` Read-Only Scratch) | Entry Gate | Exit Criteria & Receipt |
| :-: | :--- | :--- | :--- | :--- |
| **`M0`** | **READY TO EXECUTE** | `R`: `47d5d2a` (`main`), `2c38fc3` (`branch`) exported read-only. `C`: `docs/qualification/v3-m0-{corpus.json,baseline.json,source-intake.md,decision.md}`. Zero `syag/`, `tests/`, `scripts/`, or `docs/designs/` code changes | Cycle 2 EGM approval + `$HOME/syag-m0-<id>` Linux/WSL2 ext4 + pre-cached wheelhouse | All 4 `v3-m0-*` receipts complete (including embedded `runner_source` + `runner_sha256`); `v3-m0-decision.md` picks single next gap |
| **`M1a`** (AST Spans, Module Scope, `file_hashes`, `build.py` Fix) | Gated on `M0B` | `M`: `syag/extract.py`, `syag/extractors/engine.py`, `syag/extractors/models.py`, `syag/extractors/resolution.py`, `syag/build.py`, `syag/export.py`, `syag/detect.py`, `syag/evidence.py`, `syag/watch.py`, `syag/__main__.py`. `C`: `tests/test_span_precision.py` | `M0B` triggers `M1` (`Tier L` `< 0.98` precision or `< 0.95` recall across `>= 2` files/lang) | Tier S `1.00` on `P01`, `P02`, `T01`, `U01`; `T02.noncall` emits `0` `calls`/`indirect_call`; `file_hashes` deduplicated; Windows/Linux core parity tests pass |
| **`M1b`** (Official `scip.proto` Overlay) | Conditional on `M1a` Failure | `C`: `syag/_scip_pb2.py`, `tests/test_scip_binary_ingest.py`. `M`: `syag/scip_ingest.py`, `syag/cli.py`, `syag/watch.py`, `NOTICE`, `pyproject.toml` (`[scip]` optional extra `protobuf>=5.29,<7` when `protobuf` exceeds `5 MiB` wheel size) | `M1a` held-out TS or Py still `< 0.98` precision or `< 0.95` recall | `T02.string` (`overload.ts:1`) & `T02.number` (`overload.ts:2`) exact match on `index.scip`; AST<->SCIP ID merge deduplicated; TS/Py `>= 0.98 / >= 0.95` |
| **`M2a`** (SQLite-First `index.sqlite` FTS5 Read Path) | Gated on `M0B`/`M1` (`M2` trigger) | `C`: `syag/fts_index.py`, `tests/test_fts_index.py`. `M`: `syag/serve.py`, `syag/build.py`, `syag/watch.py`, `syag/cli.py` | `M1` closed/not triggered AND `M0B` triggers `M2` (`Class R/G/P`) | Cold & warm `syag query` read ONLY `index.sqlite` via `(st_mtime_ns, st_size)` stat check (zero NetworkX load); escaped FTS5 `MATCH`; 100k warm `p95 <= 250 ms` (`depth=2`); `VmHWM <= 2.0 GiB` |
| **`M2b`** (`ContextPackV1` + AST-Aligned Windowing) | Gated on `M2a` | `C`: `syag/compiler.py`, `tests/test_context_pack.py`. `M`: `syag/cli.py` (`--json`, `--read-only`), `syag/serve.py` (`compile_context`), `ARCHITECTURE.md` | `M2a` green | `ContextPackV1` pack latency `<= 2.0 s`; budget adhered cleanly (`--budget 200` AST-windowed rank-1 preserved); `approx_char4` `exact: false`; `citation_precision >= 0.98` |
| **`M2c`** (Storage / Ranking Escalation RFC) | Conditional Only | Escalation RFC required prior to modifying NetworkX/SQLite engine (`LadybugDB` / `sparse vector`) | `M2b` fails `Class R`, `Class G`, or `Class P` statistical gate | Separate reviewed RFC approved |
| **`M3`** (Local Work Memory Extension / RFC) | Gated on `M2b` | Evaluate extending `syag/reflect.py` + `syag-out/memory/*.md` FIRST; if SQLite store warranted: `C`: `syag/memory/{__init__,store,queries,staleness}.py`, `tests/test_project_memory.py`; `M`: `syag/cli.py`, `syag/watch.py`, `syag/serve.py` | `M2b` green + `M3` RFC | Human-only TTY `approve`, `CONTRADICTS`, `SUPERSEDES`, `NEEDS_REVALIDATION` (`CHECK` enum exact), `forget [--purge-hard]`/`restore` offline verified |
| **`M4a`** (Multi-Repo Lock & Cross-OS Reparse Guard) | Gated on `M2b`/`M3` | `M`: `syag/global_graph.py`, `syag/detect.py`, `syag/serve.py`, `syag/cli.py`, `tests/test_global_graph.py`. `C`: `tests/test_reparse_guard.py`, `tests/test_workspace_isolation.py` | `M3` / `M2b` green | `~/.syag/global-graph.json` file lock + `repo_tags[]`; automated Windows junction + cross-OS symlink/traversal `PASS` tests |
| **`M4b`** (Opt-in Document Extraction `[docs]`) | Gated on `M3` | `M`: `syag/detect.py` (`[pdf]`/`[office]` anchor), `syag/sections.py`, `syag/security.py`, `pyproject.toml` (`[docs]` `markitdown`, `pdfplumber`, `pypdfium2`). `C`: `tests/test_docs_extraction.py` | `M3` green | Base install unaffected; PDF/table chunks tagged `untrusted_repo_text: true`; `docling` (`[docs-heavy]`) remains separate opt-in RFC |
| **`M5`** (Targeted MCP Config Patchers & Offline `gh` Guard) | Gated on `M4a` | `M`: `syag/install.py` (`antigravity`, `cursor`, `codex`, `claude`, `gemini` MCP JSON/TOML patchers), `syag/__main__.py` (`_check_skill_version` guarded by `SYAG_NO_AUTO_REFRESH=1`), `syag/cli.py` (`serve` alias), `syag/serve.py` (`SYAG_OFFLINE=1` `gh` PR tool refusal), `scripts/verify_agent_host_contract.py` (extend beyond `gemini`/`droid`). `C`: `docs/HOST_INTEGRATION.md` | `M4a` green | Idempotent `install`/`uninstall` (`uninstall`, zero `--remove`), `tools.skillgen --check`, offline `python -m syag.serve` tool loop + `SYAG_OFFLINE=1` PR refusal verified |

**Deferred Out-of-Scope Milestones (Require Explicit Future Authorization RFC)**:
* **Commercial Packaging & Entitlements (`M6`)**: Deferred until [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md) demand and seller-eligibility proof complete (no client keys, no online signing edge action; future `scripts/verify_zero_cost.py` lives here).
* **Optional Local CPU Vectors (`M7` `[vectors]` `sqlite-vec` + `fastembed`)**: Deferred unless a post-`M2` `Class R` deficit triggers an explicit RFC.

---

## 2. Exact Code Targets for `M1a`–`M3` (`Zero-Decision` Symbol Anchors)

### 2.1 `M1a`: AST Byte Spans & Preserved `also_seen` Evidence
* **`syag/extractors/engine.py`**: Use actual `_source_location(line: int | str | None)` helper (`engine.py:41-46`) and inline node/edge emitters (`engine.py:9578,9596`) to attach `"span_utf8": [node.start_byte, node.end_byte]`.
* **Module-Scope Walkers**: Extend Python top-level scan (`engine.py:14895-14917` `_scan_module_dispatch` & **`resolution.py:3848`** `_collect_python_facts_for_path`) and JS/TS walkers (`engine.py:12403` `_js_extra_walk`, `14921-14940` `_scan_js_module_dispatch`) to emit top-level `calls` and un-invoked identifier `references` anchored to enclosing file module node (`src_use`, `src_unicode`). Emit `relation="references"` (never `calls`/`indirect_call`) for non-invoked value bindings (`T02.noncall`).
* **TypeScript Overloads (`syag/extract.py:1601,1616` & `models.py:14-20`)**: `_TS_CONFIG` is a `LanguageConfig` `@dataclass` whose `function_types` is an immutable `frozenset`. Update `LanguageConfig` construction (or via `dataclasses.replace(_TS_CONFIG, function_types=_TS_CONFIG.function_types | {"function_signature"})`) so TypeScript overload declarations emit exact `span_utf8` anchored to the merged overload symbol group.
* **Preserve Cross-Relation Evidence (`syag/build.py:268, 2484-2536`)**: Keep `syag/extract.py:15224` (`e.pop("local_alias", None)`) / `syag/build.py:2336` stripping transient internal `local_alias` hints cleanly; instead fix `_EVIDENCE_KEYS` (`build.py:268`) and `build.py:2484-2536` (`_fold_also_seen` / edge collapse) so overwriting generic `"references"` edges preserves the `"references"` record inside `"also_seen"` with `"span_utf8"` & `"target_span_utf8"`. Keep file digests deduplicated inside top-level `"file_hashes"` (`export.py`, `detect.py`, `watch.py`, `evidence.py`, `__main__.py` explain help sync).

### 2.2 `M2a`–`M2b`: SQLite-First Queries & `compile_context_pack`
* **`sync_fts_index(graph_path: Path, sqlite_path: Path) -> bool`**: Stat-check `(st_mtime_ns, st_size)` before falling back to `file_hashes` delta sync or full rebuild.
* **`compile_context_pack(sqlite_path: Path, *, fallback_graph_path: Path | None = None, question: str, token_budget: int = 2000, depth: int = 2, mode: str = "hybrid", tokenizer_id: str = "approx_char4", include_stale: bool = False, read_only: bool = True) -> dict[str, Any]`**: Queries `index.sqlite` FTS5 + 1–2 hop CTE **without instantiating NetworkX** (`fallback_graph_path` read ONLY when `index.sqlite` is missing/corrupt). Escapes FTS5 `MATCH` queries safely and performs progressive AST-aligned windowing for oversized rank-1 spans.

### 2.3 `M3` Project Memory CLI Contracts (If `M3` RFC Selects SQLite)
* `syag memory propose --scope <scope> --kind <decision|constraint|pattern|incident> --summary <txt> [--evidence <path:start:end>]` -> inserts `CANDIDATE` row.
* `syag memory approve <assertion_id> [--supersedes <old_id>]` -> requires interactive TTY stdin confirmation (`sys.stdin.isatty()`); refuses non-TTY/MCP callers.
* `syag memory query --scope <scope> [--state <state>] [--json]` / `list` / `forget <id> [--purge-hard]` / `restore <id>`.

---

## 3. Future Implementer Handoff Runbook (Ready Now for `M0`)

Execute inside **Linux or WSL2 on native ext4** (`SCRATCH="$HOME/syag-m0-run"`, NEVER `/tmp/...` and NEVER `/mnt/d`):

1. **Initialize Directories & Variables**:
   ```sh
   export SCRATCH="$HOME/syag-m0-run"
   export SCRATCH_HOME="$SCRATCH/home"
   export SCRATCH_VENV="$SCRATCH/venv"
   export SCRATCH_RUNNER="$SCRATCH/runner.py"
   mkdir -p "$SCRATCH"/{main,branch,repos,wheelhouse,wheelhouse_graphify,xdg_cache,xdg_config,home,out}
   ```
2. **Export Frozen Snapshots & Pinned Corpus (`Online M0A Setup`)**:
   - Export `main` (`47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`) -> `"$SCRATCH/main"` and branch `feat/morize-graph-evidence` baseline (`2c38fc3dd11c923f533ac64f477b8fad5d645f5d` or exact frozen qualification commit matching `engine_sha_branch`) -> `"$SCRATCH/branch"`.
   - Clone pinned benchmark repos at exact SHAs into `"$SCRATCH/repos/{syag,click,zod,ky}"` (`TheHalfMoon/Syag@47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`, `pallets/click@08b803cf32ceb2ae6a772c62d5da42757a897d44`, `colinhacks/zod@9758cb66f47e82328f80ca59974dad0707f9ed48`, `sindresorhus/ky@3541888878c4d303a8bc2ad61815f4e048f55a5d`) and pinned comparator `Graphify-Labs/graphify@da1245e367935c31d41d6ec99d9d9b6f6f213134` -> `"$SCRATCH/repos/graphify"`.
3. **Pre-Cache Offline Wheelhouses (`Online M0A Setup`)**:
   - Create venv `$SCRATCH_VENV`, export dev group (`uv export --only-group dev --no-hashes -o "$SCRATCH/dev-reqs.txt"`), and download/wheel Syag + `.[all]` + `dev-reqs.txt` + `setuptools>=83.0.0` + `wheel` + `build` into `"$SCRATCH/wheelhouse"` (plus Graphify + runtime deps into `"$SCRATCH/wheelhouse_graphify"`).
   - Run `M0A` deterministic AST sampler (`random.Random(42)`) + dual-labeler adjudication to generate `docs/qualification/v3-m0-corpus.json` (`k=40` questions, `k=200` occurrences, `k=20` negative audit scopes) and `docs/qualification/v3-m0-source-intake.md`, and complete independent read-only corpus audit BEFORE `M0B`.
4. **Execute Hardened `M0B` Inside Net/Mount Namespace**:
   - Write `"$SCRATCH_RUNNER"` implementing all synthetic cases (`P01`–`U01`, `E01`, `R01`, `S01`, `B01`, `L01` `fn{hash16(i)}` with `python -m syag extract . ...` into distinct `--out` dirs, `C01`), `Tier S` + `Tier L`, comparator baselines, and statistical calculations (`SYAG-BENCHMARK-PROTOCOL.md` §2–§5), embedding its own source + SHA-256 into `M0BaselineV1`.
   - Launch via exact `env -i ... SYAG_QUERY_LOG_DISABLE=1 SYAG_OFFLINE=1 ... unshare --user --map-root-user --net --mount ...` wrapper (`SYAG-BENCHMARK-PROTOCOL.md` §5.1).
   - Inside the namespace, install offline (`--no-index --find-links "$SCRATCH/wheelhouse" --no-build-isolation -e ".[all]" --group dev`) and run `pytest -q -m "not serial" -n auto` (covers `test_architecture_doc.py` cleanly without duplicate invocation), `pytest -q -m serial`, and all verified §3.1 security selectors (`NOT_COVERED_IN_M0` / skipped tests recorded honestly as `NOT RUN/UNQUALIFIED`).
5. **Finalize Receipts & Verify Write Boundary**:
   - Write `docs/qualification/v3-m0-baseline.json` and `docs/qualification/v3-m0-decision.md` matching exact headings (`SYAG-BENCHMARK-PROTOCOL.md` §6).
   - Assert `git status --porcelain` shows ONLY the 4 `docs/qualification/v3-m0-*` files. Do NOT edit `syag/` or `tests/` until an independent readiness review approves the single selected next phase.
