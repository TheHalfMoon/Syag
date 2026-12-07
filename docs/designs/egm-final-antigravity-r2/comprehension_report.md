# EGM Stage 6 Report (Cycle 2): Comprehension Test (Strict No-Context Isolation)

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange`: lines `1..66`; `DetailedRange`: lines `67..85`)
**Audited Baseline**: Frozen commit `7d2b02098ea2e1914f931db5d879e20c29e26234` (`feat/morize-graph-evidence`)
**Model**: `pro` (`egm-comprehension`, conversation `483c8b9a-3357-4260-8054-03a40885dd57`)
**Isolation**: `SYAG-MASTER-PLAN-FINAL.md` + `agents/comprehension.md` ONLY (zero `GoldfishContext`, zero companion specs, zero document standards, zero source code reads).

---

## Paraphrase: Feature Design

**How the existing system works, per this document:**
Syag (`TheHalfMoon/Syag`, Apache-2.0) was derived from MIT-licensed `Graphify-Labs/graphify` and currently operates as a local Python CLI (`syag`) and stdio MCP server (`syag-mcp` / `python -m syag.serve`, exposing 13 tools; no `syag serve` subcommand exists in `cli.py`). Its core extractor (`syag/extract.py`, `syag/extractors/`) parses source code using Tree-sitter ASTs into a NetworkX graph and atomically writes `syag-out/graph.json` (`"links"` in clustered builds or `"edges"` with `--no-cluster`) and `syag-out/manifest.json` (`ast_hash`, `semantic_hash`) using `os.replace` without `os.fsync()`, while coordinating rebuilds via `syag-out/.rebuild.lock`. Existing modules also handle local PDF/Office parsing (`detect.py`, `sections.py`), URL/Q&A saving (`ingest.py`), experiential decay memory (`reflect.py`), agent installers across 22+ hosts (`install.py`), git hooks (`hooks.py`), path/symlink/512 MiB size checks and secret redaction (`detect.py`, `security.py`), and disabled-by-default query logging (`querylog.py`). Currently, `syag/build.py` emits only 1-based line numbers (`"L<n>"`) without UTF-8 byte spans, `syag/scip_ingest.py` is an unwired JSON skeleton, full JSON + NetworkX loading creates cold-load memory pressure past 200k nodes, Windows NTFS junction/reparse-point tests do not exist in frozen `tests/`, and `PR #12` adds `syag explain --evidence`, `ZERO_COST.md`, and planning specs.

**What this proposes:**
Before modifying any existing retrieval, storage, or indexing code, `Syag 2.0` proposes first running an empirical, offline measurement phase (`M0`) comparing `main`, `PR #12`, `Graphify`, and `ripgrep` under a `$0.00/subscriber-month` infrastructure-cost rule and bounded per-OS security claims. Based on `M0` measurements, the master plan defines a 4-layer architecture and 12 ADRs covering: optional AST span fixes and conditional SCIP overlays (`M1`), an SQLite FTS5 + graph RRF query path (`M2a`) and `ContextPackV1` compiler (`M2b`), local work memory (`M3`), multi-repo locking and opt-in document ingestion (`M4`), and standardized MCP/installer offline guards and cross-OS security qualification (`M5`). Core OSS licensing (Apache-2.0/MIT/NOTICE) is preserved permanently, full database rewrites (`LadybugDB`/`joern`) are excluded unless specific memory/latency triggers trip, and commercial distribution (`M6`) and neural vectors (`M7`) remain deferred until separate proof/authorization.

---

## Paraphrase: Detailed Implementation Plan

**What this proposes:**
The plan authorizes executing only `M0` (`M0A` setup + `M0B` offline verification) with zero modifications to `syag/`, `tests/`, `scripts/`, `README.md`, `AGENTS.md`, `docs/designs/`, or `pyproject.toml`. Once `M0B` completes, `docs/qualification/v3-m0-decision.md` selects at most one next phase empirically (`M1`, or else `M2`), while keeping `M3`–`M5` gated behind post-`M2` readiness audits and `M6`–`M7` deferred out of active scope.

**How the workflow executes, per this document:**
First (`M0A`, online setup), the operator exports read-only snapshots of `main` (`47d5d2a`) and `PR #12` (`2c38fc3`), clones 4 pinned Python/TypeScript corpus repos (`TheHalfMoon/Syag`, `pallets/click`, `colinhacks/zod`, `sindresorhus/ky`) plus a pinned `Graphify` commit, pre-caches runtime + `[all]` + `--group dev` + `build` + `setuptools>=83.0.0` wheels in `$SCRATCH/wheelhouse`, and generates `docs/qualification/v3-m0-corpus.json` and `v3-m0-source-intake.md` for independent audit before `M0B`. Next (`M0B`, offline inside a network-isolated Linux/WSL2 `unshare --user --map-root-user --net --mount` namespace with private `tmpfs` mounts, stripped `/mnt/*`, unset `WSL_INTEROP`, pinned env vars, and native ext4 scratch at `$HOME/syag-m0-<id>`), the harness installs offline from the wheelhouse, runs synthetic tests (`P01`–`U01`, `E01`, `R01`, `S01`, `B01`, `L01`, `C01`), offline pytest and `§3.1` security selectors, 4-repo `Tier S`/`Tier L` evaluations (`token_budget=2000`, `depth=2`), and `Graphify`/`ripgrep` comparisons, outputting strictly 4 files under `docs/qualification/` with embedded `runner_source` and `runner_sha256`. Downstream selection then checks `Tier L` accuracy first (unlocking `M1a`, and `M1b` only if `M1a` misses `>= 0.98 / >= 0.95`), or else `Class R`/`G`/`P` retrieval/citation/resource triggers (unlocking `M2a` -> `M2b` -> conditional `M2c` RFC).

---

## Findings (Severity-Ranked)

### Blockers

1. **Severity**: Blocker
   **Affected Scope**: Core-Rewrite Trigger vs. `M2a`/`M2b`/`M2c` Progression & Undefined `M2c` (`lines 22, 34, 46, 84`)
   **Discrepancy Description & Rationale**: Line 22 prohibits a full core rewrite (`LadybugDB` / JVM `joern`) *"unless measured `M2a` triggers trip (`> 2.0 GiB` Peak `VmHWM` or `> 250 ms` warm `p95`)"*. A naive reader cannot tell whether `> 2.0 GiB` / `> 250 ms` are triggers *into* `M2a` (which are `Class P` on line 34, and line 84 says `Class P` unlocks `M2a` SQLite indexing -> `M2b` -> `M2c` RFC, while `ADR-001` on line 46 lists `LadybugDB/Kuzu` as rejected) OR measurements taken *after* `M2a` (which conflicts with line 84 chaining `M2a -> M2b -> conditional M2c RFC only if M2b fails release gates`). Additionally, `M2c` (`line 84`) appears nowhere else in the document and is completely undefined—the reader cannot tell whether `M2c` is a `LadybugDB`/`joern` rewrite, local vectors, or another architecture.

2. **Severity**: Blocker
   **Affected Scope**: Undefined Decision Path When `M0B` Passes All `M1` & `M2` Gates (`lines 82–85`)
   **Discrepancy Description & Rationale**: Line 82 states `v3-m0-decision.md` selects *"at most ONE empirically justified next phase"*. Branch 1 (`line 83`) unlocks `M1a` if `Tier L` precision `< 0.98` or recall `< 0.95`; Branch 2 (`line 84`) is `Else if M0B triggers Class R, Class G, or Class P` unlocking `M2a`; Branch 3 (`line 85`) states `M3`–`M5` each require *"its own post-M2 readiness audit"*. There is no defined outcome if `M0B` meets all accuracy, citation, retrieval, and resource thresholds (i.e., neither `M1` nor `M2` triggers). A naive reader cannot determine whether `v3-m0-decision.md` stops, marks baseline qualified, or permits a `M3` readiness audit without `M2` having run.

3. **Severity**: Blocker
   **Affected Scope**: Ambiguous Relationship Between `Tier S`, `Tier L`, `M1a`/`M1b`, and Evaluation Units (`lines 28, 33–34, 77, 83`)
   **Discrepancy Description & Rationale**: Multiple critical evaluation concepts do not connect clearly for a standalone reader:
   - **Unclear unit of measurement (`lines 28, 33, 77`)**: `Tier S` evaluates UTF-8 byte spans (`ABSTENTION -> FN`), while `Tier L` *"projects `graph.json` (`"links"`/`"edges"`) and deterministic `_query_graph_text` text matches without inventing offsets"*. Neither `_query_graph_text` nor "projects ... without inventing offsets" is defined, and line 33 counts `>= 100 occurrences/language` without stating whether an occurrence is a symbol definition, call edge, reference, or query citation. Line 77 runs `Tier S & Tier L` with `(token_budget=2000, depth=2)` (retrieval/traversal parameters), making it unclear how `Tier S`/`Tier L` map to `Symbol Accuracy` (`line 33`) vs. `Recall@10` / `citation_precision` (`line 34`).
   - **Unclear `M1a -> M1b` gate (`line 83`)**: `Tier L` (line+symbol, no byte spans) triggers `M1a` (which adds Tree-sitter UTF-8 byte spans), and *"Only if `M1a` still misses `>= 0.98 / >= 0.95`, unlock conditional `M1b`"*. Because `M1a` adds UTF-8 byte spans (which only `Tier S` tests), a reader cannot tell whether `M1a` is re-scored on `Tier S` or `Tier L`, nor what `Tier S` gates during `M0B` (since current `build.py` lacks UTF-8 byte spans per `line 18`, implying 100% `ABSTENTION` under `Tier S`).
   - **Undefined retrieval metrics in "Standalone Reference" (`lines 33–34`)**: `supported_only_recall` (what does "supported" exclude?), `Recall@10` (top-10 files, graph nodes, or pack items?), `citation_precision`, `pack > 2.0 s`, and `Class G`'s `achieves >= 0.98 (> 0 lower CI)` (`> 0` lower CI of paired *gain*, not raw `citation_precision`) are not defined.

---

### Majors

4. **Severity**: Major
   **Affected Scope**: Unexplained Milestone Taxonomy `M0`–`M7` Across Feature Design (`lines 6, 18, 21–22, 30–31, 33, 39–42, 46–57, 61–63`)
   **Discrepancy Description & Rationale**: Phase identifiers `M0`, `M0A`, `M0B`, `M1`, `M1a`, `M1b`, `M2`, `M2a`, `M2b`, `M3`, `M4a`, `M4b`, `M5`, `M6`, and `M7` are used heavily starting on `line 6` (`govern M0 execution`) and throughout Sections 1–3, yet no milestone overview or glossary defines `M0`–`M7` in `lines 1..66`. `M0` is only expanded at `line 69`, `M0A` at `line 73`, and `M1`–`M7` at `lines 83–85`, forcing a fresh reader to read the entire document out of order to piece together what each code means.

5. **Severity**: Major
   **Affected Scope**: Dangling Section Citation `§3.1`, Unlinked `SYAG-TECHNICAL-DECISIONS.md`, and Unqualified `README.md` Parity (`lines 18, 44, 77`)
   **Discrepancy Description & Rationale**:
   - `Line 77` requires `verified §3.1 security selectors` without naming which document contains `§3.1` (unlike `lines 74, 78, 83`, which explicitly cite `SYAG-BENCHMARK-PROTOCOL.md §4`, `§6`, and `§5.2`). Section 3 of `SYAG-MASTER-PLAN-FINAL.md` (`lines 59–63`) has no `3.1` subsection, leaving the reader unable to tell whether `§3.1` is in `SYAG-BENCHMARK-PROTOCOL.md` or `SYAG-SECURITY-AND-PRIVACY.md`.
   - `Line 44` names `SYAG-TECHNICAL-DECISIONS.md` in plain text without a hyperlink (all other companion docs in `lines 5, 39–42, 78, 85` are linked).
   - `Line 18` states `README.md scopes initial parity ahead of new subsystems` without linking `README.md` or stating parity with *what* (e.g., `Graphify` CLI/output parity).

6. **Severity**: Major
   **Affected Scope**: `M0B` Offline Execution Conflict (`_check_skill_version`), Undocumented Env Vars, and Harness Origin (`lines 62, 71, 76`)
   **Discrepancy Description & Rationale**:
   - **Unresolved `M0B` offline conflict (`lines 62, 76`)**: `Line 62` classifies `SYAG_OFFLINE=1 gh PR tool refusal + full _check_skill_version suppression (M5)` as *"Planned `M1`–`M5` Security Controls (Not Active in `M0`)"*, yet `line 76` runs `M0B` offline with `SYAG_OFFLINE=1` inside `unshare --net` + `ENETUNREACH` controls. Neither `_check_skill_version` nor the `gh` PR tool is explained in Section 1.1, and a naive reader cannot tell whether `_check_skill_version` attempts network calls or breaks during `M0B` while suppression is inactive.
   - **Undocumented `M0B` env vars & network checks (`line 76`)**: `127.0.0.1 + ENETUNREACH controls`, `SYAG_BACKEND=none` (what backends exist?), `SYAG_NO_AUTO_REFRESH=1`, `SYAG_MAX_WORKERS=1`, and `SYAG_PY_FACT_WORKERS=1` are never defined anywhere in the document.
   - **Unclear `runner_source` origin & write boundary (`lines 71, 78`)**: `Line 71` forbids modifications to `syag/`, `tests/`, `scripts/`, etc., while embedding `runner_source` and `runner_sha256` inside `docs/qualification/v3-m0-baseline.json`, and `line 78` writes 4 deliverables to `docs/qualification/`. It is never explicitly stated whether the measurement runner already exists or is authored ad-hoc in `$HOME/syag-m0-<id>`, nor is `docs/qualification/` explicitly stated in `line 71`'s Authorization Boundary as the sole permitted repo output directory.

7. **Severity**: Major
   **Affected Scope**: Unexplained Project-Specific Terms, Acronyms, and Internal Symbols (`lines 1, 3, 5, 15, 17–18, 26, 29–30, 48, 50–51, 56–57, 62–63, 74, 77, 83`)
   **Discrepancy Description & Rationale**: Despite `§1.3` being titled `(Standalone Reference)`, numerous project-specific terms and internals are neither defined inline nor self-contained:
   - **Process/version labels**: `Cycle 2 Remediated Candidate` and `morize` (`line 3`), `EGM` (`line 5` — acronym never expanded), `d607f7f` (`lines 5, 18, 30` — not identified as a prior plan/code commit), and the unexplained version mismatch between `Syag 2.0` (`lines 1, 18`) and `v3` artifacts (`egm-v3-...`, `v3-m0-*` in `lines 5, 71, 74, 78, 82`).
   - **Existing codebase concepts**: `"clustered builds"` vs `--no-cluster` and why it changes `graph.json` schema (`"links"` vs `"edges"`, `line 15`); `semantic_hash` vs `ast_hash` (`line 15`); `experiential decay memory` (`line 15`) and `normative memory` (`line 62`); what `syag explain --evidence` / `format_edge_evidence` outputs (`lines 17, 29`); `~/.syag/global-graph.json` + `repo_tags[]` (`line 62`, first/only mention of global multi-repo state); and `excluding PolyForm-Noncommercial gitnexus` (`line 63`, abrupt mention of an unexplained external tool `gitnexus`).
   - **Architecture/ADR/benchmark terms**: `RRF` (`line 26` — acronym never expanded, and `shortest weighted hop + BM25 score` leaves edge weights and the two fused lists unspecified); `ContextPackV1` fields `classification` and `AST-aligned rank-1 windowing` (`line 50`); `Canonical IDs`, `EXTRACTED`/`INFERRED`/`AMBIGUOUS`, `also_seen`, `transient local_alias (extract.py:15224)` (`line 48`); `module-scope dispatch`, `LanguageConfig.function_types`, and `build.py:268,2484-2536 also_seen preservation` (`line 83`); `TH-1 injection risk` (`line 51`); `ceiling-paradox statistical holes` (`line 30`); `L01 trigram "_" blowup` (`line 30`, unexplained alongside FTS5 `unicode61`) and `fn{hash16(i)}` (`line 77`); `negative audit scopes` (`line 74`); `scripts/verify_zero_cost.py` (`line 57`, unexplained script and rationale for excluding from `M0`); `M1 > M2 tie-break` (`line 56`, unexplained in Feature Design); and `with positional . into separate --out dirs` (`line 77`, omits which `syag` subcommand is invoked).

---

### Nits

8. **Severity**: Nit
   **Affected Scope**: Commercial/Subscriber Context Without Inline Product Framing (`lines 21–22, 27, 42, 55, 85`)
   **Discrepancy Description & Rationale**: `Line 21` introduces `$0.00/subscriber-month founder infra cost` and `line 22` references `commercial payment/DRM deployment (M6)` before `MoR` (`line 27`) or `ADR-010` (`line 55`) appears. Although `COMMERCIAL-BOUNDARY.md` and `SYAG-ZERO-COST-ARCHITECTURE.md` are linked, a naive reader reading an Apache-2.0 local CLI plan is not told in a brief phrase what a "subscriber" or `M6` commercial distribution would actually purchase.

9. **Severity**: Nit
   **Affected Scope**: Synthetic Suite Range Notation `P01–U01` (`line 29`)
   **Discrepancy Description & Rationale**: `Synthetic Suite Overview (P01–U01, R01, S01, E01, B01, L01, C01)` uses `P01–U01` as a shorthand for `P01/P02`, `T01/T02`, and `U01`, even though `P..U` spans `Q`, `R`, `S`, `T`, `U` and `R01`, `S01` are listed separately afterward.

10. **Severity**: Nit
    **Affected Scope**: Unit-Inconsistent Token Formula & Label Wording (`lines 32–33`)
    **Discrepancy Description & Rationale**: `Line 32` compares `len(text)//4` (characters-to-tokens) against `legacy _subgraph_to_text uses token_budget * 3` without stating `* 3` converts tokens to characters. `Line 33` titles the threshold `Symbol Accuracy (M1 Trigger / Target)` while displaying only the passing targets (`>= 0.98`, `>= 0.95`) rather than distinguishing trigger (`<`) from target (`>=`).

11. **Severity**: Nit
    **Affected Scope**: Scratch Env Name Mismatch, Forward-Referenced `tmpfs` Explanation, and Awkward Phrasing (`lines 22, 29, 61–62, 71, 74, 77`)
    **Discrepancy Description & Rationale**:
    - `Line 71` names the scratch directory `$HOME/syag-m0-<id>`, whereas `line 74` writes `$SCRATCH/wheelhouse` without defining `$SCRATCH`.
    - `Line 71` warns that `mount -t tmpfs tmpfs /tmp wipes /tmp` before `line 76` explains that `M0B` runs inside `unshare ... --mount` with a private `tmpfs` on `/tmp`.
    - `Line 77` writes `(NOT RUN/UNQUALIFIED where absent in Windows/reparse M0)`, awkwardly implying a Windows `M0` mode rather than Windows/reparse tests being absent/unrunnable in `M0`.
    - `Line 22` mentions `untrusted repository scripts` without stating which Syag capability could run repo scripts, and `lines 29, 62` mention `# NOTE: injection framing` / `untrusted_repo_text: true` without briefly noting the prompt-injection threat vector.
    - `Line 61` says `S01 isolated roots verify scope` without clarifying whether `scope` is a CLI/MCP parameter or logical root isolation.
