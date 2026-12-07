# Syag 2.0 Deep Technical Source Acquisition Ledger

**Status**: Final Verified Source & License Screen (`feat/morize-graph-evidence`)
**Governance Rule**: Copy-first ONLY where code is legally compatible (`Apache-2.0`, `MIT`, `BSD-3-Clause`, `Unlicense`) and technically warranted without adding heavy transitive bloat; pattern-study cleanly where dependencies conflict with [SYAG-ZERO-COST-ARCHITECTURE.md](SYAG-ZERO-COST-ARCHITECTURE.md). Never import PolyForm Noncommercial (`gitnexus`) or restricted private source (`TheHalfMoon/Morize` private repository).
**External URL Policy**: Immutable repositories cited via `owner/repo@commit_sha` and backticked URLs for traceability.

---

## 1. Master Screening Summary (28 Candidates Evaluated)

| Category | # | Candidate (`owner/repo@pinned_sha`) | License Audit (Verified Files) | Verdict | Integration Target |
| :--- | :-: | :--- | :--- | :--- | :--- |
| Graph & Code | 1 | `Graphify-Labs/graphify@da1245e367935c31d41d6ec99d9d9b6f6f213134` | `MIT` + `NOTICE` (`Apache-2.0` Syag) | **BASELINE + SELECTIVE SYNC** | `M0` Comparator / `M1` |
| Graph & Code | 2 | `scip-code/scip@33ef15c491cffeb774409e0fbbe78309fde5afd2` | `Apache-2.0` (`LICENSE`) | **ADOPT (`scip.proto`)** | `M1b` (`syag/scip_ingest.py`) |
| Graph & Code | 3 | `sourcegraph/scip-typescript@a5c1dc2f409da61a18923fa064ab984a4afdbe26` | `Apache-2.0` (`LICENSE`) | **OPTIONAL CLI ADAPTER + PATTERN** | `M1b` (TS `tsconfig`/overload semantics) |
| Graph & Code | 4 | `sourcegraph/scip-python@74d73bd7aa428b4cc1774e3d6b2cc3159aa32573` | Composite `MIT` (`LICENSE.txt`, `pyright-scip`) + `Apache-2.0` (`typeshed-fallback/LICENSE`); no copyleft | **OPTIONAL CLI ADAPTER** | `M1b` / Post-`M1b` Python |
| Graph & Code | 5 | `sourcegraph/scip-go@e44a76b2dc575355d159e4a08568cb110442b056` | `Apache-2.0` | **DEFER (Post-M1 CLI Adapter)** | Post-`M1b` Multi-Lang |
| Graph & Code | 6 | `sourcegraph/scip-java@9bc3d4c76537617ae79f84dad926ae3dfb8090e2` | `Apache-2.0` | **DEFER (Post-M1 CLI Adapter)** | Post-`M1b` JVM |
| Graph & Code | 7 | `rust-lang/rust-analyzer@ab4c80c6aaef780c7f046b53bf5ecb54be4715ea` | Dual `Apache-2.0 OR MIT` | **DEFER (User-Installed `rust-analyzer scip`)** | Post-`M1b` Rust |
| Graph & Code | 8 | `CodeGraphContext/CodeGraphContext@13453cc2065d3e1da03cbbdf904331ae66fa637f` | `MIT` (`LICENSE`) | **SELECTIVE PATTERN / HELPER STUDY** | `M1b` (`scip_pipeline.py` role/symbol mapping) |
| Graph & Code | 9 | `tree-sitter/py-tree-sitter@767d4278c4cfc5e230d84c2eedf1a98d9b51285f` | `MIT` | **ALREADY INSTALLED (`>=0.23.0`)** | `M1a` (byte ranges + TS `function_signature`) |
| Graph & Code | 10 | `github/stack-graphs@fcb7705d5b38ae13b3665a9b2c882e5a97243d44` | Dual `Apache-2.0` + `MIT` (`LICENSE-APACHE`, `LICENSE-MIT`) | **REJECT FOR BASE; DEFER RESEARCH** | High Rust/TSG rule maintenance cost |
| Graph & Code | 11 | `joernio/joern@2d155909609feda084e6dec930c7d0b6152b9df2` | `Apache-2.0` | **REJECT FOR BASE** | JVM/Scala dependency conflict with pure local Python CLI |
| Graph & Code | 12 | `ast-grep/ast-grep@6af5cdc473fa838039a23a4b43819eaa9a610074` | `MIT` (`Cargo.toml`) | **OPTIONAL ADAPTER (`ast-grep-py` later)** | Structural query pattern matching post-`M2` |
| Graph & Code | 13 | `microsoft/multilspy@62acb3cf2d7a0746992ca08767d8a4fded402ebb` | `MIT` | **REJECT FOR CORE; FALLBACK REFERENCE** | Pre-alpha `0.1.1`; SCIP preferred for batch indexing |
| Graph & Code | 14 | `LadybugDB/ladybug@befee31d8e060021befc7544476c4c12e647f47b` | `MIT` (`LICENSE` + vendored OSS notices) | **DEFER TO MEASURED TRIGGER (`ADR-001`)** | Revisit only if NetworkX + SQLite fails `>2 GiB` / `250 ms` |
| Graph & Code | 15 | `nxpatterns/gitnexus@82007f2e9412009afa3fbd35ea6a5f01cd95a7ce` | `PolyForm-Noncommercial-1.0.0` (custom LICENSE) | **HARD REJECT / EXCLUDE CODE** | Commercial distribution incompatible; high-level ideas only |
| Retrieval | 16 | SQLite FTS5 (`sqlite.org` via stdlib `sqlite3`, verified Python 3.14 `ENABLE_FTS5`) | Public Domain (SQLite) | **ADOPT PRIMARY (`M2a`)** | `syag-out/index.sqlite` FTS5 BM25 lexical store |
| Retrieval | 17 | `tobi/qmd@335195b753096a232a6a0171ec9c1e11f0d51719` | `MIT` (`LICENSE`) | **PATTERN STUDY (`M2a`–`M2b`)** | AST chunking, vector layout, MCP server guards, TLA+ config safety |
| Retrieval | 18 | `xhluca/bm25s@bfcd98e1fe17b2d17817fc0a68796ac3ff219955` | `MIT` | **REJECT IN FAVOR OF FTS5** | In-memory NumPy/SciPy arrays duplicate disk-backed SQLite FTS5 |
| Retrieval | 19 | `BurntSushi/ripgrep@3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f` | Dual `Unlicense OR MIT` | **BASELINE + FALLBACK ADAPTER (`M0`–`M2`)** | Unindexed literal regex fallback & `M0` lexical baseline |
| Retrieval | 20 | `sourcegraph/zoekt@d3b208e5cdb0eb319522b29b777a8bd14905731d` | `Apache-2.0` | **DEFER (Multi-Repo Scale Reference)** | Go shard server excessive for single-workstation CLI |
| Retrieval | 21 | `asg017/sqlite-vec@04d28bd21773981e2d266bbf6aa4efbd011eb4f6` | Dual `Apache-2.0 OR MIT` | **GATED OPT-IN (`M7`)** | Optional vector extension inside `index.sqlite` (`[vectors]`) |
| Retrieval | 22 | `qdrant/fastembed@ac9ab5c0b03a8396418dd3604f25212e85fedbd9` | `Apache-2.0` | **GATED OPT-IN (`M7`)** | Optional local ONNX CPU embeddings (`[vectors]`) |
| Memory | 23 | First-party clean-room local memory design (informed by `TheHalfMoon/Morize` private research, without copying private code) | Internal owner-authorized architectural principles | **ADOPT CLEAN-ROOM DESIGN (`M3`)** | Typed `Assertion` / `Relation` / `Scope` / `MutationLog` in SQLite |
| Memory | 24 | `getzep/graphiti@736cc2a1bf96a375242c94d2642b5ecb1b1fe1e2` | `Apache-2.0` (`LICENSE`) | **PATTERN STUDY ONLY (REJECT DEP)** | `bi-temporal` validity interval patterns; depends on `neo4j` + `openai` + `posthog` |
| Memory | 25 | `mem0ai/mem0@cae3d8cda89437863e047a311688d7f44cceef60` | `Apache-2.0` (`LICENSE`) | **PATTERN STUDY ONLY (REJECT DEP)** | Config modularization & update/conflict taxonomies; depends on `qdrant-client` + `posthog` |
| Documents | 26 | `microsoft/markitdown@06dd724d5ea980f03a25de87a02f5d25c68addd3` | `MIT` | **OPT-IN `[docs]` (`M4b`)** | Clean Markdown conversion for Office/HTML/mixed docs |
| Documents | 27 | `jsvine/pdfplumber@af4c1b149d736e876197c345a6b0378d17b3d189` & `pypdfium2-team/pypdfium2@1f6b5c154317058255ab8811f2a9b0f4281097d3` | `MIT` (`pdfplumber`) & `Apache-2.0 OR BSD-3-Clause` (`pypdfium2`) | **OPT-IN `[docs]` (`M4b`)** | Deterministic PDF text + table bounding boxes without PyTorch weights |
| Documents & Agents | 28 | `docling-project/docling@a0bd0155522ad8d058d78a642f65b7fb4335a652` & `modelcontextprotocol/python-sdk@77001c96f9507be0f4d009b83210a384a5e08bda` | `MIT` (`docling`, `python-sdk`) | **OPT-IN `[docs-heavy]` (`docling`) / ADOPTED CORE (`mcp` >= `1.x`)** | Heavy PDF OCR layout (`docling`) kept opt-in; `mcp` powers `syag serve` |

---

## 2. Detailed 12-Point Technical Dossiers (Adopted & High-Priority Candidates)

### 2.1 Code & Graph Intelligence Candidates

#### 1. `scip-code/scip@33ef15c491cffeb774409e0fbbe78309fde5afd2` (`Apache-2.0`)
* **Exact Modules Inspected**: `scip.proto` (lines 1–962), `bindings/go/scip/{occurrence_range,symbol_parser,symbol_role}.go`
* **Features Worth Acquiring**: Binary protobuf wire definitions (`Index`, `Metadata`, `Document`, `Occurrence`, `SymbolInformation`, `Relationship`), 0-based `SingleLineRange`/`MultiLineRange` (`[startLine, startChar, endChar]` / 4-int form), `SymbolRole` bitmask (`Definition=0x1`, `Import=0x2`, `WriteAccess=0x4`, `ReadAccess=0x8`, `ForwardDefinition=0x40`), `SyntaxKind` enum, and `TextEncoding` (`UTF8`/`UTF16`).
* **Syag Overlap**: Replaces unwired JSON-only skeleton in `syag/scip_ingest.py` (`ingest_scip_json`).
* **Dependencies**: `protobuf>=5.29,<7` (Python wheel ~2.5 MiB, pure-wheel/C-ext, zero network).
* **Local Execution & Resources**: Deterministic streaming read, < 50 ms parse time on 10 MB `index.scip`, < 120 MiB RSS.
* **Security Risks**: Path traversal (`Document.relative_path` MUST NOT start with `/` or contain `..` or `//` per `scip.proto:190-196`), unbounded string/repeated-field protobuf DoS (mitigate via 256 MiB file cap & depth limits).
* **License & Attribution**: Apache-2.0 matches Syag's repo license; preserve upstream Apache-2.0 copyright notice in `NOTICE` and vendored `.proto` header.
* **Integration Boundary**: Generate `syag/_scip_pb2.py` from `scip.proto` in `M1b`; `syag/scip_ingest.py` exposes `ingest_scip_index(index_path, repo_root)` alongside legacy `ingest_scip_json`.
* **Testable Improvements**: Compiler-accurate overload/generic resolution on `T02.string` (`overload.ts:1`) vs `T02.number` (`overload.ts:2`) and barrel export chases (`T01.export`, `T01.use`).

#### 2. `sourcegraph/scip-typescript@a5c1dc2f409da61a18923fa064ab984a4afdbe26` (`Apache-2.0`)
* **Exact Modules Inspected**: `src/FileIndexer.ts`, `src/ProjectIndexer.ts`, `src/ScipSymbol.ts`, `src/Descriptor.ts`, `src/Range.ts`, `src/inferTsconfig.ts`, `src/Packages.ts`, `package.json`
* **Features Worth Acquiring**: Project-root `tsconfig.json` & monorepo workspace (`npm`/`pnpm`) discovery, inferred config (`--infer-tsconfig`) for bare JS/TS repos, TypeScript overload declaration anchoring (`FileIndexer.ts` handling merged symbols vs implementation signature).
* **Syag Overlap**: Supplements `syag/extract.py` & `syag/extractors/resolution.py` JS/TS barrel/overload handling.
* **Dependencies**: External user-installed Node.js CLI (`@sourcegraph/scip-typescript`); NOT bundled inside Syag PyPI wheel.
* **Local Execution & Security**: Executed strictly via explicit opt-in `--scip` flag with scrubbed API keys and `cwd=repo_root`; no background npm registry fetches allowed during offline benchmarking.
* **Testable Improvements**: Elevates TypeScript symbol resolution precision on monorepos (`colinhacks/zod`) and overloads (`T02`).

#### 3. `sourcegraph/scip-python@74d73bd7aa428b4cc1774e3d6b2cc3159aa32573` (Composite `MIT` + `Apache-2.0`)
* **Exact License Verification (`d607f7f` Action Item)**: GitHub API returned `NOASSERTION` due to multiple license files, NOT missing or proprietary terms. Verified verbatim: root `LICENSE.txt` is **MIT License (Microsoft Pyright)**, `packages/pyright-scip/package.json` declares **MIT**, `packages/pyright-internal/typeshed-fallback/LICENSE` is **Apache-2.0**. Commercial distribution & subprocess invocation are legally clean once Apache-2.0 / MIT notices are honored if distributed, and when invoked as an optional external CLI, zero donor code enters Syag's wheel.
* **Exact Modules Inspected**: `packages/pyright-scip/`, `packages/pyright-internal/src/analyzer/{checker,binder,declarationUtils}.ts`
* **Integration Boundary**: Optional user-managed CLI (`scip-python index .`) invoked ONLY when installed and requested via `--scip`, emitting `index.scip` ingested by `M1b`.

#### 4. `CodeGraphContext/CodeGraphContext@13453cc2065d3e1da03cbbdf904331ae66fa637f` (`MIT`)
* **Exact Modules Inspected**: `src/codegraphcontext/tools/scip_indexer.py`, `src/codegraphcontext/tools/indexing/scip_pipeline.py`, `src/codegraphcontext/tools/indexing/resolution/{calls,inheritance}.py`
* **Features Worth Acquiring**: Clean mapping from SCIP `index.scip` definitions/references + Tree-sitter supplemental decorator/signature enrichment (`_run_scip_phases` order in `scip_pipeline.py`), `name_from_symbol` parser pattern.
* **Syag Overlap**: `syag/scip_ingest.py` + `syag/extract.py`. Do NOT import its Cypher/Neo4j `GraphWriter` (`persistence/writer.py`) which assumes a Neo4j/FalkorDB graph server.
* **License**: MIT; attribute in `NOTICE` and file docstrings if any parser helpers are copied into `syag/scip_ingest.py`.

#### 5. `Graphify-Labs/graphify@da1245e367935c31d41d6ec99d9d9b6f6f213134` (`MIT` / Upstream Origin)
* **Exact Modules Inspected**: `graphify/build.py`, `graphify/cli.py`, `graphify/extract.py`, `graphify/cluster.py`, `graphify/analyze.py`, `graphify/serve.py`
* **Features & Relationship**: Syag (`TheHalfMoon/Syag`) originated as an authorized Apache-2.0 extension of MIT Graphify (`NOTICE`, `SOURCE_PROVENANCE.md`, `LICENSE-MIT`). Upstream Graphify serves primarily as our **pinned M0 comparative baseline** and occasional upstream bugfix check rather than a feature ceiling. Preserve `LICENSE-MIT` and `NOTICE` verbatim on every release.

#### 6. Deferred / Rejected Graph Candidates (`stack-graphs`, `joern`, `ast-grep`, `multilspy`, `LadybugDB`, `gitnexus`)
* `github/stack-graphs@fcb7705d`: Dual `Apache-2.0`/`MIT`. High value in scope-graph elegance, rejected for `M1` because building and maintaining per-language `.tsg` stack-graph rule suites in Rust requires multi-month grammar engineering per language compared to adopting official compiler-backed `scip.proto` indexers.
* `joernio/joern@2d155909`: `Apache-2.0`. Rejected due to heavy JVM/Scala CPG server footprint violating Syag's lightweight single-binary/Python CLI startup target (< 2 GiB RSS).
* `ast-grep/ast-grep@6af5cdc4`: `MIT`. Rust crate workspace (`ast-grep-core`, `tree-sitter 0.27.0`). Deferred post-`M2` as optional structural rule matcher (`ast-grep-py`) for code-pattern security/lint queries.
* `microsoft/multilspy@62acb3cf`: `MIT`. Pre-alpha `0.1.1` spawning live language servers (`jedi-language-server==0.41.3`, `psutil`, `requests`). Deferred as post-`M1b` interactive fallback only for languages lacking SCIP indexers.
* `LadybugDB/ladybug@befee31d`: `MIT`. Embedded C++ graph engine (`kuzu` lineage). **Explicitly deferred under `ADR-001` (`M0`–`M2`)** because introducing a C++ binary storage dependency before measuring NetworkX + SQLite FTS5 bottlenecks adds wheel-packaging risk across Windows/macOS/Linux without proven need.
* `nxpatterns/gitnexus@82007f2e`: **PolyForm Noncommercial 1.0.0 (`LICENSE`) -> HARD REJECT.** Prohibited from source import, vendoring, or prompt-level copying into any part of `Syag` (OSS or Pro) per `COMMERCIAL-BOUNDARY.md`.

---

### 2.2 Retrieval & Local Search Candidates (`sqlite3` FTS5, `qmd`, `bm25s`, `ripgrep`, `zoekt`, `sqlite-vec`, `fastembed`)

#### 7. SQLite FTS5 (`sqlite3` Python stdlib, verified `ENABLE_FTS5` on Windows `3.50.4` & WSL `3.46.1`)
* **Features Acquired (`M2a`)**: Zero extra pip dependencies, disk-backed B-tree postings + WAL concurrent readers + built-in `bm25(fts, 10.0, 4.0, 1.0)` ranking, snippet/offset extraction, and custom separator preservation via `unicode61 tokenchars '_.'`.
* **Why Chosen Over `xhluca/bm25s@bfcd98e1` (`MIT`)**: `bm25s` requires building dense/CSR SciPy/NumPy arrays loaded wholly into heap RAM, whereas SQLite FTS5 queries cold graphs from disk in < 15 ms with tiny resident memory (`< 64 MiB` vs 200k-node trigram dict rebuilding).

#### 8. `tobi/qmd@335195b753096a232a6a0171ec9c1e11f0d51719` (`MIT`)
* **Exact Modules Inspected**: `DESIGN.md`, `src/ast.ts`, `src/db.ts`, `src/store.ts`, `src/mcp/server.ts`, `src/mcp/origin-guard.ts`, `test/formal/*.tla`, `src/bench/score.ts`
* **Features Worth Acquiring (Design Patterns)**:
  * Lazy-LLM/vector import guards (`test/cli-lazy-llm-import.test.ts` pattern -> ensures `syag` cold CLI startup does not import embedding libraries unless explicitly invoked).
  * SQLite index generation/migration discipline (`src/store-migrations.ts`, `src/db.ts`).
  * AST boundary chunking cleanly preserving UTF-8 byte offsets (`src/ast.ts`) and MCP origin guard discipline (`src/mcp/origin-guard.ts`).
* **Syag Integration**: Clean-room Python design adaptation in `M2a`–`M2b` (TypeScript/Bun runtime of `qmd` is not bundled).

#### 9. `BurntSushi/ripgrep@3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f` (`Unlicense OR MIT`) & `sourcegraph/zoekt@d3b208e5` (`Apache-2.0`)
* **`ripgrep`**: Already installed (`rg 15.1.0` verified on Windows); serves as `M0` external lexical comparison baseline (`--json` byte-offset match output) and fast raw-regex fallback for unindexed repositories.
* **`zoekt`**: `Apache-2.0`; rejected for single-user CLI due to Go binary/trigram shard server management overhead.

#### 10. `asg017/sqlite-vec@04d28bd2` (`Apache-2.0 OR MIT`) & `qdrant/fastembed@ac9ab5c0` (`Apache-2.0`)
* **Verified Dependencies (`fastembed` `pyproject.toml`)**: Requires `onnxruntime`, `tokenizers`, `huggingface-hub`, `mmh3`, `py-rust-stemmers`, `pillow`, `numpy`, `requests`.
* **Decision (`M7` Gated `[vectors]` Extra ONLY)**: Too heavy and triggers runtime HF Hub downloads unless pre-cached. Kept disabled in `M0`–`M6`; enabled purely as an optional `syag[vectors]` offline model cache for semantic fallback after deterministic lexical/graph paths pass all quality gates.

---

### 2.3 Project Memory & Knowledge Candidates (`First-Party Clean-Room Design`, `graphiti`, `mem0`)

#### 11. First-Party Local Memory Architecture (Clean-Room Python Specification)
* **Provenance Boundary**: Informed conceptually by first-party architecture research on scoped typed project decisions (`Scope`, `Assertion`, `EvidenceRef`, `Relation`, `MutationLog`, approval/supersession workflow). Implemented cleanly from scratch in Python inside `syag/memory/` using SQLite WAL + atomic JSON export (`M3`) with **zero** private repository code or restricted artifacts imported.
* **Syag Overlap**: Complements `syag/reflect.py` (`.syag_learning.json`), keeping query decay statistics separate from human-approved architectural memory.

#### 12. `getzep/graphiti@736cc2a1` (`Apache-2.0`) & `mem0ai/mem0@cae3d8cd` (`Apache-2.0`)
* **Verified Dependencies**:
  * `graphiti`: `neo4j>=5.26.0`, `openai>=1.91.0`, `httpx>=0.28.1`, `posthog>=3.0.0`, `numpy`, `pydantic`.
  * `mem0`: `qdrant-client>=1.12.0`, `openai>=1.90.0`, `posthog>=7.14.0`, `sqlalchemy>=2.0.31`, `protobuf`.
* **Decision**: **Pattern-Study Only / Reject Runtime Dependencies.** Both ship mandatory remote graph/vector client dependencies and PostHog telemetry (`posthog`) violating `ZERO_COST.md` and `SYAG-SECURITY-AND-PRIVACY.md`. Adopt only clean-room temporal `valid_at`/`invalid_at` edge invalidation & contradiction supersession patterns (`graphiti_core/` operations taxonomy & `mem0` conflict states) in `M3`.

---

### 2.4 Document & Agent Integration Candidates (`markitdown`, `pdfplumber`, `pypdfium2`, `docling`, `python-sdk`)

#### 13. `microsoft/markitdown@06dd724d` (`MIT`), `jsvine/pdfplumber@af4c1b14` (`MIT`), `pypdfium2-team/pypdfium2@1f6b5c15` (`Apache-2.0 OR BSD-3-Clause`)
* **Integration (`M4b` Optional `[docs]` Extra)**: Lightweight, deterministic local document parsers (`>=3.10`, zero PyTorch dependency, PDFium binary wheels prebuilt under Apache-2.0/BSD-3-Clause) extracting paginated text and structured tables into evidence-backed chunks (`file_type="document"`, page + table cell coordinates).

#### 14. `docling-project/docling@a0bd0155` (`MIT`)
* **Verified `docling-slim` `pyproject.toml`**: Base 8 packages (`pydantic`, `docling-core`, `pydantic-settings`, `filetype`, `requests`, `certifi`, `pluggy`, `tqdm`, `langcodes`, ~50 MB), while full PDF layout/OCR table inference adds multi-hundred-MB neural weights (`[docs-heavy]` extra only). Keep strictly opt-in for enterprise users scanning scanned/image-heavy PDFs.

#### 15. `modelcontextprotocol/python-sdk@77001c96` (`MIT`, `mcp>=1.x`, `requires-python >= 3.11`)
* **Integration**: Already declared in Syag's `[mcp]` optional dependency group (`pyproject.toml`) powering `syag/serve.py`. Pin minimum tested version (`>=1.2.0,<2.0.0`) and standardize `CallToolResult` structured JSON blocks alongside plain text for coding-agent hosts in `M2b`/`M5`.
