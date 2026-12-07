# EGM Stage 9 Re-Audit Report (Cycle 2.1): Readiness, Codebase Details & Style

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`DetailedRange`: `92..114`) + Companion Specs
**Audited Revision**: Frozen commit `4ed88e53b41953a673f5ae37aee3d151d5f234cf` (`feat/morize-graph-evidence`)
**Model**: `pro` (independent Goldfish contexts)
**Reviewers**:
- `egm-implementation-readiness` (`f51e175d-9069-4d59-accd-dbe0d57ba24b`)
- `egm-codebase-details` (`c9f0a6d8-c88f-43cb-8318-421683c041c1`)
- `egm-style` (`4e821703-a9f5-497b-bb8f-17af8381a87c`)

---

## 1. Implementation Readiness Re-Audit (`egm-implementation-readiness`, `f51e175d-9069-4d59-accd-dbe0d57ba24b`)

### Verdict: **`NO-GO` for `M0` Execution (`3 Blocker`, `2 Major`, `1 Nit`)**

**Resolved from Cycle 2**: `M0BaselineV1` schema + `pack_p95_ms=null` + `NONE` branch + `L01` cold-CLI & timeouts; `Tier L` `_is_file_node_label` predicate & `NODE` regex; `S01` rationale prefix & root isolation; `R01` incremental `ast_hash`/`semantic_hash == ""` & repeat idempotence; `SYAG-SECURITY-AND-PRIVACY.md` §3.1 (`out_of_root` `3`, `symlink` `11`, `NOT_COVERED_IN_M0`, `skipif` distinction); and `B01` Subcase 2 (`pallets/click`).

1. **[Blocker] `B01` Subcase 1 Fails Against `_render_query` Header (`SYAG-BENCHMARK-PROTOCOL.md:73`, `Master Plan:104`, `Roadmap:72`)**: `P01` `BFS depth=2` returns `4` nodes and `5` distinct-pair edges (`resolution.py:1942-1960` adds `imports`), pushing `_subgraph_to_text` over `600` chars into `[i] Complete answer over budget:` (`serve.py:1874-1888`), while `_render_query` (`serve.py:2118-2147`) prepends a `>= 112+` char header outside `char_budget`. Split on first `"\n\n"` and assert body/edges + record `wrapper_overshoot_chars`.
2. **[Blocker] `M0A` `negative_scope_ids[]` Line-Collision & Missing Predicates (`SYAG-BENCHMARK-PROTOCOL.md:119, 135`, `Master Plan:101, 110`)**: Checking `(path, L<line>)` triggers false `negative_call_fps > 0` whenever a sampled comment, string literal, type annotation, or alias shares a physical line with a valid call (`foo()  # note`); exact per-stratum tree-sitter AST predicates (including SCIP callable target for value aliases) and zero-call-on-line pre-filter before `random.Random(42)` selection are needed.
3. **[Blocker] `M0A` SCIP `@<sha>` npm Syntax & Missing `protoc` (`SYAG-BENCHMARK-PROTOCOL.md:115`, `Master Plan:101`, `Roadmap:70`)**: `@sourcegraph/scip-python@74d73bd7` and `@sourcegraph/scip-typescript@a5c1dc2f` fail `npm install` (`ETARGET`); replace with published npm semver tags or git checkout+build, and declare `protoc` (`protobuf-compiler`) preflight.
4. **[Major] `C01` Linux Wheelhouse & Namespace Venv Isolation (`SYAG-BENCHMARK-PROTOCOL.md:82-85, 129-131`, `Roadmap:69, 74`)**: Declare `gcc` + `python3-dev` + non-`$HOME` `/usr/bin/python3` for `M0A`, drop `--no-build-isolation` from online `pip wheel`, and create `/var/tmp/syag-m0/venv` cleanly rather than inheriting `$HOME`-bound paths before `mount -t tmpfs tmpfs "$HOME"`.
5. **[Major] `M0A` `reference_cases[]` / `questions[]` & `Tier L` `FP` Accounting (`SYAG-BENCHMARK-PROTOCOL.md:97-98, 117-118, 147-148`)**: Exclude `module_name`/`alias` from Python `import_from_statement` `"dotted_name leaf"`, specify `"call"`/`"reference"` split & scoring, define SCIP-to-AST enclosing definition span lookup for `questions[]`, and define exact `tier_l_metrics[lang].fp` accounting for wrong-target edges and `negative_call_fps`.
6. **[Nit] Minor Citations (`Protocol:71, 74, 138, 148`, `Security:46`)**: Cite `extract.py:2183-2189`, `serve.py:1874-1888`/`2118-2147`, state `peak_vmhwm_mib > 2048` evaluates `max(cold_vmhwm_mib, warm_vmhwm_mib)`, and note `tests/test_atomic_writes.py:103`.

---

## 2. Codebase Details Re-Audit (`egm-codebase-details`, `c9f0a6d8-c88f-43cb-8318-421683c041c1`)

### Verdict: **`NOT READY` (`3 Blocker`, `3 Major`, `2 Nit`)**

1. 🔴 **[Blocker] `syag/install.py` `--project` & Target Count (`Agent Integration Plan:4,12,24-26`, `Master Plan:15,19,66,78`, `Decisions:18,72`)**: `_project_install()` (`install.py:2194-2238`) accepts `cursor`, `kiro`, `codebuddy`, `kilo`, rejecting only `vscode` (`unknown platform`); per-host CLI ignores trailing args (`2907-2976`), and `vscode` makes total host targets **`25`** (not `24`).
2. 🔴 **[Blocker] `B01` Subcase 1 Assert Breakage (`Protocol:73-74`, `serve.py:1629,1751-1906,1936-1954,2118-2147`)**: `_render_query` external `header` + `4` nodes + `>= 4` edges pushes full `stdout >= ~607–850+` chars (`> 600`).
3. 🔴 **[Blocker] `manifest.json` MD5 vs. SHA-256 Fallback Contradiction (`Architecture:113,171`, `Roadmap:43`, `Decisions:57`, `detect.py:2651-2661,3222-3227`, `cache.py:767-771`)**: `manifest.json` stores 32-hex MD5 digests, not 64-hex SHA-256; pre-`M1a` staleness comparisons must hash MD5 (or tag `md5:` vs `sha256:`).
4. 🟡 **[Major] `SYAG-SECURITY-AND-PRIVACY.md:43` Count & Filename Note**: Reviewer counted `12` (`L853` has `requires_symlinks` fixture param; live `pytest --collect-only` confirmed **`11`** matching node IDs); replace shorthand `atomic_writes.py:196` with `tests/test_atomic_writes.py:196`.
5. 🟡 **[Major] `install.py` Range & Target Notes (`Agent Integration Plan:12,15-18`)**: Note `gemini_install:1194` skill copy, Claude `references/` sidecar (`277-281`), per-host `uninstall` dispatch `2891-3084` (`pi` checks args at `3005`), `codex` `_agents_install` vs `SKILL.md`, and `claude_install` end line `2454`.
6. 🟡 **[Major] Commit Equivalence Wording (`Master Plan:99` vs `Protocol:13`, `Roadmap:66`)**: Restore `"runtime-identical"` across `syag/`, `tests/`, `pyproject.toml`.
7–8. 🟢 **[Nits]**: Line offsets (`security.py:32-66,372-398`, `detect.py:2467-2475,2506-2510`, `__main__.py:409-501`) and `uv.lock` `tree-sitter-dm 0.25.4` + `nuitka 4.3.1` `.tar.gz` note. *(All remaining `build.py`/`extract.py`/`serve.py`/`cli.py`/`paths.py`/byte-span/legal citations verified exact.)*

---

## 3. Stage 9 Style Re-Audit (`egm-style`, `4e821703-a9f5-497b-bb8f-17af8381a87c`)

### Verdict: **`CONDITIONAL / REVISE BEFORE M0 EXECUTION` (`0 Style Blockers`, `5 Major`, `7 Nit`)**

*(Note: Running under strict Goldfish isolation, this reviewer did not read the archived Cycle 2 `critic_report` / `implementation_readiness_report`, so it audited `4ed88e5` directly.)*

1. **[Major] `E01` `"confidence_score": 1.0` Calibration (`Protocol:62`, `extract.py:13487,14426-14432`, `resolution.py:1633-1647`, `evidence.py:30-32`)**: `extract()` runs `_augment_symbol_resolution_edges` before `raw_calls`, emitting `login_check(user)` with `"confidence": "EXTRACTED"` and no `"confidence_score"` key; `format_edge_evidence` omits `confidence_score` when `None`. Assert `{"classification": "EXTRACTED", "source_file": "src/api.py", "source_location": "L3"}`.
2. **[Major] Inside-Namespace `$SCRATCH` vs `/var/tmp/syag-m0` & `uv export` Ordering (`Protocol:58-85,129-131`, `Master Plan:103-104`, `Roadmap:69-74`)**: `env -i` clears `$SCRATCH`/`$SCRATCH_VENV` and `tmpfs` hides `$HOME`; namespace commands must reference `/var/tmp/syag-m0/...`, create `wheel_venv` explicitly, `cd "$SCRATCH/branch"` before `uv export`, and specify that `runner.py` (or wrapper before `exec runner.py`) executes inside-namespace commands.
3. **[Major] `"confirmed identical to doc_freeze_sha"` (`Master Plan:99` vs `Protocol:13`)**: Mark `git diff 2c38fc3..$doc_freeze_sha -- syag/ tests/ pyproject.toml` as an `M0A` verification check and capture `$doc_freeze_sha` via `git rev-parse HEAD`.
4. **[Major] Summary Over-Compression of `skipif` Rules (`Master Plan:104`, `Roadmap:74` vs `Security:33,46`)**: Preserve distinction between foreign-OS `skipif` (valid `PASS`) and capability/missing-test skips (`NOT RUN/UNQUALIFIED`).
5. **[Major] `Roadmap:22` `M2c` Entry Gate vs `ADR-001` / `ADR-004` (`Decisions:11,14,35`)**: Restrict `M2c` to `Class P` / `SYAG_MAX_GRAPH_BYTES`, routing post-`M2b` `Class R` to `M7` `[vectors]`.
6–12. **[7 Nits]**: Exact `test_detect.py -k "symlink"` count verification (`11` collected by `pytest --collect-only` on parameterless node IDs, parameter `in-root-symlink` included), `Security:22` `7b55a9d` heading calibration, explicit boolean grouping at `Master Plan:110` + `peak_vmhwm_mib > 2048 (2.0 GiB)`, drop optional `--group dev` inside-namespace fallback (`Protocol:131`), `"pruned V3 runtime-polling option"` (`Zero-Cost:57`, `Decisions:20,82`), split dense bullets in `Master Plan:96,100,110,114`, and `Decisions:77` `"honestly"` -> `"Document"`.
