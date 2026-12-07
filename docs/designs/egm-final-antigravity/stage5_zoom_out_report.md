# Stage 5 — Initial Zoom-Out & Inventive Catalyst Review (Cycle 1)

**Target Document**: `docs/designs/SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange` 10–55, `DetailedRange` 56–88)
**Frozen Commit**: `7b55a9db480ef061d070193f9188057aafe014d4`
**Reviewers (Fresh-Context `Model="pro"` Goldfish Subagents)**:
- `egm-zoom-out` (`dcebd1f8-3b04-4844-b279-117da356c1a5`, 47 files read) -> `0 Blocker`, `4 Major`, `1 Nit`
- `egm-inventive-catalyst` (`2b8d9b46-80a4-4170-b03c-31f6118369ac`, 11 files read) -> `0 Blocker`, `3 Major`, `1 Nit`

---

## Verbatim Report A — `egm-zoom-out` (`dcebd1f8-3b04-4844-b279-117da356c1a5`)

# Stage 5 Initial Zoom-Out Review (`Mode: REVIEW`) — `SYAG-MASTER-PLAN-FINAL.md`

**Target Document**: [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md) (`## Feature Design` lines 10–55; `## Detailed Implementation Plan` lines 56–88)
**Frozen Commit**: `7b55a9db480ef061d070193f9188057aafe014d4` (`D:\Syag-morize-evidence`)
**Standard**: [zoom-out-standard.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/resources/document_standards/zoom-out-standard.md)

### High-Altitude Summary
* **Context Sufficiency (`Zoom-Out §0`)**: **PASS.** [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L12-L32) defines the four root navigation failures, local-first boundary, quantitative acceptance targets, and core terminology.
* **`M0` Immediate vs. `M1`–`M7` Scope Discipline**: **PASS on Authorization Boundary / NEEDS SIMPLIFICATION on Gated `## Feature Design` Commitments.** `§4` ([L60](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L60)) isolates `M0` (`M0A` + `M0B`) to read-only frozen inputs and 4 `docs/qualification/v3-m0-*` receipts with zero edits to runtime code or tests, and `§5` ([L80-L88](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L80-L88)) gates `M1a`–`M7`. However, `## Feature Design` and `§5` pre-commit to heavy post-`M0` rewrites (`index.sqlite` retrieval replacement, parallel `memory.sqlite` store, `[docs]`/`[docs-heavy]` on `ingest.py`, `M1b` SCIP protobuf, and `M6` Polar.sh commercial licensing) before `M0B` measurements exist and without reusing existing Syag subsystems.
* **Totals**: **0 Blocker**, **4 Major**, **1 Nit**.

---

### Findings

#### Finding 1
1. **Severity**: Major
2. **Affected Scope**: `## Feature Design` §2 (`ADR-001`, `ADR-004`, [L39](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L39), [L41](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L41)) & `## Detailed Implementation Plan` §5 (`M2a`–`M2c`, [L85](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L85)); companion specs [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L22-L32), [L106](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L106), [SYAG-TECHNICAL-DECISIONS.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L38), [L62-L64](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L62-L64), and [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L19), [L46](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L46).
3. **Simplicity Rationale**: **Premature replacement of working retrieval ranking and internal data-flow contradiction in `index.sqlite` vs. `nx.Graph`.**
   * [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L16) commits to *"without rewriting existing working code unless profiling dictates otherwise."* Yet `ADR-004` ([L41](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L41)) and `M2a` ([L85](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L85)) pre-commit to replacing [syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L347-L1150)'s test-backed retrieval pipeline (`_QUERY_STOPWORDS`, `_QUALIFIED_MATCH_BONUS`, `_QUERY_DEMOTE_WEIGHT`, `_score_query`, `_trigram_candidates`) with a duplicated SQLite database (`syag-out/index.sqlite` FTS5 BM25 + 2-hop CTE + RRF `k=60`) **before `M0B` has measured any deficit on `L01` or the 4-repo corpus**. Even if `M0B` triggers only `Class G` (citation grounding) or `Class P` (CLI cold load), a full retrieval ranking rewrite into FTS5 + RRF is unnecessary (`Zoom-Out §2` Premature Optimization).
   * Furthermore, the proposed data flow is internally incoherent: [SYAG-TECHNICAL-DECISIONS.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L38) and [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L106) claim SQLite `index.sqlite` lets cold CLI queries run in `< 20 ms` / `< 50 ms` without loading the 200k-node trigram dict in RAM, yet [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L29-L30) feeds **both** `GraphTruth` and `SqliteIdx` into `Compiler`, and [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L46) gives `compile_context_pack(graph, *, sqlite_path: Path | None, ...)` a loaded in-memory `nx.Graph` as its mandatory first argument. If CLI invocations still parse `graph.json` into `nx.Graph` in RAM before calling `compile_context_pack`, `index.sqlite` duplicates every node/edge on disk without removing the JSON/NetworkX cold-load cost; conversely, long-lived MCP processes ([syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L142-L252)) already cache `_trigram_index` in `_GraphContextCache`.

#### Finding 2
1. **Severity**: Major
2. **Affected Scope**: `## Feature Design` §2 (`ADR-006`, `ADR-007`, [L43-L44](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L43-L44)) & `## Detailed Implementation Plan` §5 (`M3`, `M4b`, `M5`, [L86-L88](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L86-L88)); companion specs [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L22-L25) and [SYAG-AGENT-INTEGRATION-PLAN.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-AGENT-INTEGRATION-PLAN.md#L18-L63).
3. **Simplicity Rationale**: **Reinventing and misplacing capabilities that already exist in the codebase (`Zoom-Out §3` Right Placement & `§4` Codebase Reuse).**
   * **Document Parsing (`ADR-007`, `M4b`)**: The plan anchors `[docs]` (`markitdown`, `pdfplumber`, `pypdfium2`) and `[docs-heavy]` (`docling`) onto *"Existing `syag/ingest.py` default"* ([L44](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L44)). In the codebase, [syag/ingest.py](file:///D:/Syag-morize-evidence/syag/ingest.py#L1-L350) is a **URL capture and Q&A saver** (`ingest(url, target_dir)`, `save_query_result`), not a local file extractor. Local document parsing **already exists in [syag/detect.py](file:///D:/Syag-morize-evidence/syag/detect.py#L600-L880)** (`extract_pdf_text`, `docx_to_markdown` with `_zip_within_caps` zip-bomb defense, `xlsx_to_markdown`, `xlsx_extract_structure`, `convert_office_file`) backed by existing extras `pdf = ["pypdf>=6.21.4", "markdownify"]` and `office = ["python-docx", "openpyxl"]` in [pyproject.toml](file:///D:/Syag-morize-evidence/pyproject.toml#L78-L86), plus Markdown heading slicing in [syag/sections.py](file:///D:/Syag-morize-evidence/syag/sections.py#L1-L204). Introducing `[docs]` + `[docs-heavy]` on `ingest.py` misplaces local file extraction and duplicates `[pdf]`/`[office]` without justifying why existing parsers fall short.
   * **Agent Host Installers (`M5`)**: [L88](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L88) targets *"Complete 7-host idempotent installer & `verify_agent_host_contract.py` gates (`M5`)"* (and [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L25) schedules creating `.cursor/` and `.gemini/` templates). Yet [syag/install.py](file:///D:/Syag-morize-evidence/syag/install.py#L750-L2933) **already implements** lock-guarded, backup-safe, idempotent `--project` and global install/uninstall for **20+ platforms**—including all 7 listed hosts (`claude`, `codex`, `antigravity`, `cursor`, `opencode`, `gemini`, `agents`)—[syag/__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L430-L431) already enforces `SYAG_NO_AUTO_REFRESH`, and [scripts/verify_agent_host_contract.py](file:///D:/Syag-morize-evidence/scripts/verify_agent_host_contract.py#L1-L244) already exists. `M5` should scope strictly to missing MCP config writes (e.g., where Cursor/Antigravity only write rules/skills today) and contract test expansion rather than building a redundant installer/template layer.
   * **Project Memory (`ADR-006`, `M3`)**: Proposes a brand-new 5-table SQLite database (`syag-out/memory.sqlite` + `memory_export.json` with `Scope`, `Assertion`, `EvidenceRef`, `Relation`, `MutationLog` and `propose`/`approve`/`list`/`forget`/`restore` commands) while keeping Syag's existing deterministic work-memory subsystem ([syag/reflect.py](file:///D:/Syag-morize-evidence/syag/reflect.py#L1-L800), [syag/ingest.py](file:///D:/Syag-morize-evidence/syag/ingest.py#L322-L350), `syag-out/memory/*.md`, `LESSONS.md`, `.syag_learning.json`) running independently. [syag/reflect.py](file:///D:/Syag-morize-evidence/syag/reflect.py#L327-L363), [L717-L740](file:///D:/Syag-morize-evidence/syag/reflect.py#L717-L740) already handles outcome aggregation, `contested` conflict verdicts, and SHA-256 `_code_fingerprint` staleness checks. Splitting project memory into two unintegrated stores in `syag-out/` (`memory/*.md` vs. `memory.sqlite`) duplicates staleness tracking and complicates the UX without evaluating whether extending `syag-out/memory/*.md` + `reflect.py` solves the need far more simply.

#### Finding 3
1. **Severity**: Major
2. **Affected Scope**: `## Feature Design` §1–§2 (Glossary `MoR` [L24](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L24), `ADR-010` [L45](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L45)) & `## Detailed Implementation Plan` §5 (`M1b` [L84](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L84), `M6` [L88](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L88)).
3. **Simplicity Rationale**: **YAGNI violations on unvalidated `M6` commercial licensing mechanics and unconditional sequencing of `M1b` SCIP protobuf ingestion.**
   * **Commercial Entitlement Infrastructure (`M6`)**: [README.md](file:///D:/Syag-morize-evidence/README.md#L5), [L37](file:///D:/Syag-morize-evidence/README.md#L37) states Syag's initial goal is OSS feature parity and no paid plan exists, and [COMMERCIAL-BOUNDARY.md](file:///D:/Syag-morize-evidence/docs/designs/COMMERCIAL-BOUNDARY.md#L4), [L20](file:///D:/Syag-morize-evidence/docs/designs/COMMERCIAL-BOUNDARY.md#L20) explicitly directs *"Validate demand and terms before implementing enforcement"* and *"No payment setup until separately authorized."* Baking **Polar.sh** REST endpoints (`/v1/customer-portal/license-keys/*`), **Saudi Stripe Connect Express** settlement details, **Ed25519 14-day offline lease files** (`~/.syag/license.lease.json`), and a private-repo plugin loader interface into the master engineering architecture (`ADR-010`, Glossary, `M6`) violates `Zoom-Out §2` (YAGNI) while the core OSS engine has not yet passed `M0`–`M2` or validated commercial demand.
   * **Unconditional `M1b` SCIP Sequencing**: [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L82-L84) presents post-`M0B` delivery as strictly sequential (`M1a -> M1b -> M2a-M2c...`), omitting the conditional gate recorded in [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L18) (*"TypeScript overload/cross-file gap remaining"* after `M1a`). Wiring `scip.proto` bindings (`_scip_pb2.py`), a new `protobuf>=5.29,<7` dependency, UTF-16/UTF-8 coordinate conversion, and external Node.js/Pyright indexers (`scip-typescript`, `scip-python`) onto [syag/scip_ingest.py](file:///D:/Syag-morize-evidence/syag/scip_ingest.py#L1-L363) is substantial complexity that should remain explicitly conditional on `M1a` (enhanced Tree-sitter + [syag/extractors/resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py)) failing the `>= 0.98` precision / `>= 0.95` recall gate.

#### Finding 4
1. **Severity**: Major
2. **Affected Scope**: `## Feature Design` §1–§3 ([L25](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L25), [L39-L46](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L39-L46), [L51-L52](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L51-L52)) & `## Detailed Implementation Plan` §4.2–§5 ([L73-L78](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L73-L78), [L83](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L83)).
3. **Simplicity Rationale**: **Altitude drops into code/protocol weeds (`Zoom-Out §3`) and speculative retention of transient `local_alias` in `graph.json`.**
   * **Weeds & Spec Duplication**: `## Feature Design` drops into private internal function names (`_query_graph_text`, `_subgraph_to_text`), exact source line references (`syag/build.py:2336`), SQLite tokenizer string arguments (`unicode61 tokenchars '_.'`, BM25 weights `10 / 4 / 1`), and Linux namespace socket/env literals (`192.0.2.1:443`, `2001:db8::1:443`, `SYAG_PY_FACT_WORKERS=1`, `PYTHONHASHSEED=0`). Likewise, `§4.2` ([L73-L78](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L73-L78)) duplicates micro-level runner details (`[54, 59) -> [22, 27)`, `z=1.959963984540054`, `[250] / [9749]`, `pip wheel --no-deps --no-build-isolation`) that already belong in [SYAG-BENCHMARK-PROTOCOL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md), creating dual-maintenance drift risk across documents. Keep the Master Plan at component, interface, and gate altitude and link to [SYAG-BENCHMARK-PROTOCOL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md) for exact fixture/statistical constants.
   * **Speculative `local_alias` Persistence ([L75](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L75), [L83](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L83))**: The plan blames [syag/build.py](file:///D:/Syag-morize-evidence/syag/build.py#L2336) for stripping `local_alias` and schedules `M1a` to *"stop discarding `local_alias`"*. In reality, [syag/extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L15214-L15225) explicitly explains that `local_alias` is only a transient internal hint for Python submodule member calls (`from pkg import submod as alias`), popped by `extract()` itself (`e.pop("local_alias", None)` at [L15224](file:///D:/Syag-morize-evidence/syag/extract.py#L15224))—and not even populated for function aliases (`from auth import authenticate as login_check` in `P01`). Moreover, [SYAG-BENCHMARK-PROTOCOL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L110) already disambiguates same-line calls cleanly without `local_alias`. Persisting a transient extractor-internal hint in canonical `graph.json` ([SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L81)) adds schema bloat for no architectural consumer.

#### Finding 5
1. **Severity**: Nit
2. **Affected Scope**: Companion specs cited by [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L6), [L31](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L31) ([SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L5), [L181](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L181); [SYAG-SECURITY-AND-PRIVACY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SECURITY-AND-PRIVACY.md#L28); [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L35); [SYAG-ZERO-COST-ARCHITECTURE.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L11), [L17](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L17), [L39-L41](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L39-L41)).
3. **Simplicity Rationale**: **Cross-document factual/symbol drift against verified codebase.**
   * [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L181) and [SYAG-SECURITY-AND-PRIVACY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SECURITY-AND-PRIVACY.md#L28) claim `write_text_atomic` / `write_json_atomic` call `os.fsync()`, whereas [syag/paths.py](file:///D:/Syag-morize-evidence/syag/paths.py#L195-L205) explicitly documents *"there is no fsync (matching the rest of the codebase)"*.
   * [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L35) names `_collect_python_facts_for_path` and `_js_extra_walk` for `M1a`'s module-scope walker, whereas module-scope dispatch in [syag/extractors/engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L14886-L14941) already uses `_scan_module_dispatch` and `_scan_js_module_dispatch` (and symbol-resolution fact collection in [syag/extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L140-L141) uses `_collect_js_symbol_resolution_facts` and `_collect_python_symbol_resolution_facts`).
   * [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L31) and [SYAG-ZERO-COST-ARCHITECTURE.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L11) contain escaped `\$0.00` Markdown literals instead of `$0.00`.

### Complete List of Files Read by `dcebd1f8` (47 Files)
1. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\resources\document_standards\zoom-out-standard.md` (lines 1–60)
2. `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (lines 1–88)
3. `D:\Syag-morize-evidence\README.md` (lines 1–54)
4. `D:\Syag-morize-evidence\ARCHITECTURE.md` (lines 1–629)
5. `D:\Syag-morize-evidence\docs\ZERO_COST.md` (lines 1–45)
6. `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md` (lines 1–129)
7. `D:\Syag-morize-evidence\docs\designs\SYAG-ARCHITECTURE-FINAL.md` (lines 1–185)
8. `D:\Syag-morize-evidence\docs\designs\SYAG-SOURCE-ACQUISITION-FINAL.md` (lines 1–139)
9. `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md` (lines 1–171)
10. `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md` (lines 1–75)
11. `D:\Syag-morize-evidence\docs\designs\SYAG-SECURITY-AND-PRIVACY.md` (lines 1–76)
12. `D:\Syag-morize-evidence\docs\designs\SYAG-AGENT-INTEGRATION-PLAN.md` (lines 1–63)
13. `D:\Syag-morize-evidence\docs\designs\SYAG-ZERO-COST-ARCHITECTURE.md` (lines 1–70)
14. `D:\Syag-morize-evidence\docs\designs\COMMERCIAL-BOUNDARY.md` (lines 1–20)
15. `D:\Syag-morize-evidence\docs\designs\egm-v3-d607f7f-antigravity-recheck.md` (lines 1–258)
16. `D:\Syag-morize-evidence\pyproject.toml` (lines 1–222)
17. `D:\Syag-morize-evidence\syag\scip_ingest.py` (lines 1–363)
18. `D:\Syag-morize-evidence\syag\build.py` (lines 240–360, 2280–2400)
19. `D:\Syag-morize-evidence\syag\reflect.py` (lines 1–800)
20. `D:\Syag-morize-evidence\syag\global_graph.py` (lines 1–218)
21. `D:\Syag-morize-evidence\syag\evidence.py` (lines 1–39)
22. `D:\Syag-morize-evidence\syag\paths.py` (lines 1–800)
23. `D:\Syag-morize-evidence\syag\security.py` (lines 1–518)
24. `D:\Syag-morize-evidence\syag\__main__.py` (lines 430–480, 765–880)
25. `D:\Syag-morize-evidence\syag\cli.py` (lines 1–550, 550–950, 1000–1800, 2100–2960, 2961–3400, 3500–4200, 5350–5600, 6150–6556)
26. `D:\Syag-morize-evidence\syag\serve.py` (lines 1–500, 550–1150, 1550–2100, 3380–3700)
27. `D:\Syag-morize-evidence\syag\sections.py` (lines 1–204)
28. `D:\Syag-morize-evidence\syag\ingest.py` (lines 1–350)
29. `D:\Syag-morize-evidence\syag\extract.py` (lines 1–150, 1350–2210, 14950–15374)
30. `D:\Syag-morize-evidence\syag\extractors\models.py` (lines 1–149)
31. `D:\Syag-morize-evidence\syag\extractors\engine.py` (lines 1–200, 12450–13300, 14650–15311)
32. `D:\Syag-morize-evidence\syag\extractors\resolution.py` (lines 1–750, 1500–2200)
33. `D:\Syag-morize-evidence\syag\benchmark.py` (lines 1–121)
34. `D:\Syag-morize-evidence\syag\querylog.py` (lines 1–80)
35. `D:\Syag-morize-evidence\syag\install.py` (lines 1–250, 650–3049)
36. `D:\Syag-morize-evidence\syag\cache.py` (lines 1–200)
37. `D:\Syag-morize-evidence\syag\rcfile.py` (lines 1–301)
38. `D:\Syag-morize-evidence\syag\ids.py` (lines 1–254)
39. `D:\Syag-morize-evidence\syag\export.py` (lines 420–560)
40. `D:\Syag-morize-evidence\syag\validate.py` (lines 1–111)
41. `D:\Syag-morize-evidence\syag\watch.py` (lines 1–250, 2500–3100)
42. `D:\Syag-morize-evidence\syag\detect.py` (lines 1–500, 550–1200, 2300–2600)
43. `D:\Syag-morize-evidence\scripts\verify_agent_host_contract.py` (lines 1–244)
44. `D:\Syag-morize-evidence\tests\test_architecture_doc.py` (lines 1–87)
45. `D:\Syag-morize-evidence\docs\qualification\agent-host-contracts.md` (lines 1–46)
46. `D:\Syag-morize-evidence\docs\qualification\local-parity.md` (lines 1–32)
47. `D:\Syag-morize-evidence\docs\qualification\product-completion.md` (lines 1–36)

---

## Verbatim Report B — `egm-inventive-catalyst` (`2b8d9b46-80a4-4170-b03c-31f6118369ac`)

### Stage 5 Strategic Review (`Mode: REVIEW`) — `SYAG-MASTER-PLAN-FINAL.md` (Commit `7b55a9db480ef061d070193f9188057aafe014d4`)

#### Finding 1
1. **Severity**: Major
2. **Affected Scope**: `## Feature Design` -> `### 2. Core Architectural Choices & Rejected Alternatives` (`ADR-001`), `### 3. Security, Privacy & Open-Source Invariants` (`512 MiB` graph cap), and `## Detailed Implementation Plan` -> `### 5. Post-M0 Phased Delivery & Verification Chain` (`M1a`–`M2c`); cross-referenced in `SYAG-TECHNICAL-DECISIONS.md` (`ADR-001`, `ADR-003`), `SYAG-ARCHITECTURE-FINAL.md` (§2.1–2.2), and `SYAG-IMPLEMENTATION-ROADMAP.md` (§2.3).
3. **False Compromise**: The architecture accepts a false binary between **(A)** stuffing all `M1a`/`M1b` byte-span occurrence records (`span_utf8`, `target_span_utf8`, `source_sha256`, `local_alias`, `also_seen` / `evidence_records`) into a single monolithic `syag-out/graph.json` keyed globally by `sha256(graph.json)`—explicitly anticipating a `> 500 MiB JSON cap` failure in `ADR-003`, forcing `sync_fts_index` to perform full `DELETE` + `executemany` + `FTS5 'optimize'` rebuilds on any single-file `update`, and keeping the in-memory NetworkX `graph` as a positional input to `compile_context_pack`—versus **(B)** an immediate rewrite onto an embedded C++ graph engine (`LadybugDB/Kuzu`). This creates an avoidable contradiction between **occurrence richness + fast incremental updates (`M1a`/`M1b`)** and **bounded peak RSS (`<= 2.0 GiB` on `L01` 100k files) + cold CLI query latency (`<= 250 ms` warm `p95`) + `512 MiB` JSON cap safety**.
4. **Proposed Resolution**: Apply **Segmentation** + **Extraction / Taking Out** + **Inversion** using the pure-stdlib SQLite layer already adopted for `M2a`:
   * **Extraction / Segmentation (Tiered Persistence Split Upfront)**: Keep `graph.json` strictly as a compact canonical topological summary (`nodes` + `links` preserving Graphify backward compatibility) and extract high-cardinality byte-span/SCIP occurrence arrays (`also_seen` / `evidence_records`) directly into indexed SQLite occurrence tables (or sharded occurrence storage) starting in `M1a`/`M1b`, rather than waiting for `graph.json` to breach the `500–512 MiB` cap.
   * **Segmentation (Per-File Delta Invalidation)**: Key `index.sqlite` synchronization by per-file `(source_file, source_sha256)` deltas from `manifest.json` instead of global `sha256(graph.json)`, limiting single-file `syag update` syncs to changed rows.
   * **Inversion (SQLite-First Read Path)**: Allow `compile_context_pack` and read-only CLI queries (`query`, `explain`, `path`, `affected`) to resolve 1–2 hop neighborhoods directly via `index.sqlite` CTEs without requiring `json.load` + NetworkX graph materialization in RAM (reserving NetworkX loads for clustering/`god_nodes` or missing-SQLite fallback).
   * **Secondary Operational Trade-offs**:
     * Splitting occurrence payloads out of `graph.json` creates two physical persistence artifacts that require a shared generation stamp / atomic commit ordering to prevent cross-artifact drift after interrupted writes, plus join overhead when full provenance is requested.
     * Incremental per-file FTS5 deletions/insertions fragment inverted lists across frequent `syag update` cycles, requiring deferred or threshold-triggered `FTS5 'optimize'` compaction.
     * Decoupling read paths from NetworkX introduces dual query engines (SQLite CTE vs. NetworkX fallback), requiring differential parity tests to prevent ranking or tie-break drift.

#### Finding 2
1. **Severity**: Major
2. **Affected Scope**: `## Feature Design` -> `### 1. Problem, Vision & Success Criteria` (`Zero-Cost Commercial Compliance`), `### 2. Core Architectural Choices & Rejected Alternatives` (`ADR-010`), and `## Detailed Implementation Plan` -> `### 5. Post-M0 Phased Delivery & Verification Chain` (`M6`); cross-referenced in `ZERO_COST.md`, `COMMERCIAL-BOUNDARY.md`, `SYAG-TECHNICAL-DECISIONS.md` (`ADR-010`), and `SYAG-ZERO-COST-ARCHITECTURE.md` (§4.2).
3. **False Compromise**: `ADR-010` and `M6` combine **Polar.sh** (`POST /v1/customer-portal/license-keys/{activate,validate,deactivate}`) with an **Ed25519-signed 14-day renewable offline lease** (`~/.syag/license.lease.json`) while asserting **`$0.00/subscriber-month` mandatory founder infrastructure from 1 to 1,000,000 subscribers** and rejecting self-hosted license auth servers. As acknowledged in `SYAG-ZERO-COST-ARCHITECTURE.md` (§4.2, line 60), Polar's standard customer-portal license API does **not** issue standalone Ed25519-signed offline JWTs, forcing the spec to introduce `"an optional tiny stateless signing edge action/release keypair"` to mint short-lived leases. At scale (up to ~71k renewals/day at 1M subscribers), a stateful/edge signing service holding the private Ed25519 signing key and proxying Polar validations IS a founder-operated auth/signing backend—directly contradicting `ZERO_COST.md` ("Do not require a Syag-hosted API... Do not make a payment integration, signing service, webhook endpoint, or account backend a release dependency"). Conversely, dropping the signing service without changing the design breaks Ed25519 verification against the bundled public key.
4. **Proposed Resolution**: Apply **Extraction / Taking Out** + **Preliminary Action** + **Beforehand Cushioning**:
   * **Preliminary Action + Extraction (Distribution-Time Gating & Static Air-Gapped Certs)**: Separate Pro software delivery from continuous 14-day runtime lease signing. Rely on Polar's native File Downloads / private `syag-pro` GitHub repository access benefits to gate distribution at acquisition/update time with zero founder runtime infrastructure; for air-gapped enterprise deployments requiring cryptographic offline verification, issue long-lived static signed entitlement files (`Preliminary Action`) at purchase/manual renewal time via offline release tooling rather than an online 14-day signing endpoint.
   * **Beforehand Cushioning (Explicit Non-Cryptographic Polar Cache)**: When using Polar's unauthenticated `/v1/customer-portal/license-keys/*` endpoints for online Pro activation, cache Polar's JSON validity timestamp locally for a 14-day offline travel grace buffer without claiming Ed25519 cryptographic tamper-proofing (aligning directly with `ZERO_COST.md`: "Do not claim tamper-proof local licensing").
   * **Secondary Operational Trade-offs**:
     * Distribution-time gating forfeits runtime expiry enforcement on already-downloaded Pro wheels/binaries, and static annual offline enterprise certificates cannot be instantaneously revoked on mid-term refunds/cancellations and require manual re-download on renewal.
     * Unsigned local caching of Polar's TLS response can be bypassed locally by editing `~/.syag/license.lease.json`, and online activations remain bounded by Polar's public endpoint rate limit (`3 req/s`).

#### Finding 3
1. **Severity**: Major
2. **Affected Scope**: `## Feature Design` -> `### 2. Core Architectural Choices & Rejected Alternatives` (`ADR-005`) and `## Detailed Implementation Plan` -> `### 5. Post-M0 Phased Delivery & Verification Chain` (`M2b`); cross-referenced in `SYAG-TECHNICAL-DECISIONS.md` (`ADR-005`), `SYAG-ARCHITECTURE-FINAL.md` (§2.3), and `SYAG-BENCHMARK-PROTOCOL.md` (`B01`).
3. **False Compromise**: `ADR-005` frames `ContextPackV1` budget enforcement as a binary choice between **(A)** raw character slicing mid-identifier (`_subgraph_to_text`) and **(B)** atomic whole-item greedy exclusion (`SYAG-ARCHITECTURE-FINAL.md` line 157: `"an item exceeding remaining budget - overhead_tokens is excluded (never half-chopped mid-identifier) and counted in budget_truncated_count"`). Under tight budgets (`--budget 200` in `B01`, or default `budget=2000` on large real-world functions/classes in corpus repos like `pallets/click` or `Syag`), a rank-1 symbol whose full body exceeds `budget - overhead_tokens` is dropped completely—starving top-1 recall or inverting retrieval results in favor of lower-ranked small snippets.
4. **Proposed Resolution**: Apply **Segmentation** (Progressive AST-Aligned Elision / Windowing):
   * Leverage `M1a` Tree-sitter AST node/span metadata to segment oversized `evidence_items` into syntax-intact progressive tiers rather than atomic all-or-nothing units: (1) symbol signature + docstring + matched call/reference window (`[span_utf8 ± k lines]`), (2) AST-folded body outline (`# ... [N lines elided]`), and (3) full symbol body when budget permits. This preserves identifier/syntactic integrity while ensuring rank-1 matches always emit grounded file/span coordinates even at `--budget 200`.
   * **Secondary Operational Trade-offs**:
     * AST-tiered folding adds either Tree-sitter re-parse latency during `compile_context_pack` or extra precomputed signature/window byte offsets in `index.sqlite`.
     * Partially elided snippets increase `ContextPackV1` schema surface (`elided: true` / multi-window `line_range`) so downstream coding agents do not mistake a folded window for the entire function body.

#### Finding 4
1. **Severity**: Nit
2. **Affected Scope**: `## Feature Design` -> `### 2. Core Architectural Choices & Rejected Alternatives` (`ADR-002`) and `## Detailed Implementation Plan` -> `### 5. Post-M0 Phased Delivery & Verification Chain` (`M1b`); cross-referenced in `SYAG-ARCHITECTURE-FINAL.md` (§1, §2.5) and `SYAG-TECHNICAL-DECISIONS.md` (`ADR-002`).
3. **False Compromise**: Merging fast per-file incremental Tree-sitter AST updates (`syag update`) with whole-project batch compiler `index.scip` ingestion (`scip-typescript` / `scip-python`) into a single unified `graph.json` (`_origin`) without specifying cross-layer invalidation semantics creates an unexamined tension between **stale compiler edges surviving single-file edits** vs. **silent precision degradation back to AST-only heuristics** whenever `syag update` runs without re-invoking batch `scip-*`.
4. **Proposed Resolution**: Apply **Extraction / Taking Out** + **Dynamics**:
   * Treat `index.scip` ingestion as a distinct `source_sha256`-stamped overlay (`_origin="scip"`) layered over the always-fresh Tree-sitter AST base; on incremental `syag update`, invalidate SCIP edges touching modified `source_sha256` files, fall back cleanly to AST edges flagged with `scip_stale: true` / `uncertainty_notes`, and optionally trigger scoped/debounced SCIP re-indexing (`Dynamics`) only when exported signatures or imports change (keeping function-body edits non-blocking).
   * **Secondary Operational Trade-offs**:
     * Maintaining overlaid AST and SCIP layers increases edge merge/conflict-resolution complexity and requires tracking compiler-input dependencies (`tsconfig.json`, transitive imports) so downstream caller edges referencing an altered signature are also marked stale.

### Files Read by `2b8d9b46` (11 Files)
* `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (lines 1–88)
* `D:\Syag-morize-evidence\docs\ZERO_COST.md` (lines 1–45)
* `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md` (lines 1–129)
* `D:\Syag-morize-evidence\docs\designs\SYAG-ARCHITECTURE-FINAL.md` (lines 1–185)
* `D:\Syag-morize-evidence\docs\designs\SYAG-SOURCE-ACQUISITION-FINAL.md` (lines 1–139)
* `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md` (lines 1–171)
* `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md` (lines 1–75)
* `D:\Syag-morize-evidence\docs\designs\SYAG-ZERO-COST-ARCHITECTURE.md` (lines 1–70)
* `D:\Syag-morize-evidence\docs\designs\SYAG-SECURITY-AND-PRIVACY.md` (lines 1–76)
* `D:\Syag-morize-evidence\docs\designs\SYAG-AGENT-INTEGRATION-PLAN.md` (lines 1–63)
* `D:\Syag-morize-evidence\docs\designs\COMMERCIAL-BOUNDARY.md` (lines 1–20)
