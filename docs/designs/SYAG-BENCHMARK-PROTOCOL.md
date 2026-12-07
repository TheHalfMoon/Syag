# Syag 2.0 Reproducible Benchmark, Isolation & Decision Protocol

**Status**: Candidate Reproducibility & Benchmarking Specification (`feat/morize-graph-evidence`)
**Normative Precedence Rule**: Where high-level summaries in [SYAG-MASTER-PLAN-FINAL.md](SYAG-MASTER-PLAN-FINAL.md) and detailed constants here overlap, exact fixture bytes, CLI flags, parser regexes, JSON schemas, and statistical formulas in this document are normative.
**Replaces / Supersedes**: Earlier V3 protocol drafts (`SYAG-M0-EXECUTION.md`, `SYAG-M0-REPRODUCIBILITY.md`, archived in [egm-v3-d607f7f-antigravity-recheck.md](egm-v3-d607f7f-antigravity-recheck.md)).

---

## 1. Frozen Snapshots & Execution Worktree Separation

* **Immutable Reference Engine Commits Audited**:
  * Baseline `main`: `47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe` -> exported via `git archive` to `$SCRATCH/main`.
  * Evidence-display branch (`feat/morize-graph-evidence` runtime baseline at PR `#12`): `2c38fc3dd11c923f533ac64f477b8fad5d645f5d` (verify `git diff 2c38fc3..$doc_freeze_sha -- syag/ tests/ pyproject.toml` is empty; record both `engine_sha_branch` and `doc_freeze_sha` in `M0BaselineV1`) -> exported via `git archive` to `$SCRATCH/branch`.
* **Sole Permitted Tracked Write Boundary (`M0`)**: Only the four files `docs/qualification/v3-m0-corpus.json`, `docs/qualification/v3-m0-baseline.json`, `docs/qualification/v3-m0-source-intake.md`, and `docs/qualification/v3-m0-decision.md` may be created on the active qualification branch (`git diff --name-only` modifies zero other tracked files).
* **Reproducibility Archive Field**: The measurement harness is authored at `$SCRATCH/runner.py` inside native Linux/WSL2 ext4 scratch; its full source string and SHA-256 digest are embedded in `M0BaselineV1` (`runner_source`, `runner_sha256`) so independent auditors can re-run identically after scratch cleanup.

---

## 2. Deterministic Synthetic Fixtures (`P01, P02, T01, T02, U01, E01, R01, S01, B01, L01, C01`)

All files use **UTF-8 without BOM** and **LF (`\n`)** line endings. Every byte span `[start, end)` is **zero-based half-open UTF-8 byte offsets** (matching `tree_sitter.Node.{start_byte, end_byte}`); JSON 2-element arrays `[start, end]` represent half-open `[start, end)` intervals.

### 2.1 Synthetic File Contents & SHA-256 Prefixes

| Fixture | Relative Path | Exact UTF-8 Content (LF) | SHA-256 Prefix (`16` hex) |
| :--- | :--- | :--- | :--- |
| `P01` | `src/auth.py` | `"def authenticate(user):\n    return bool(user)\n"` | `c16f61b374271909` |
| `P01` | `src/api.py` | `"from auth import authenticate as login_check\ndef handle_login(user):\n    return login_check(user)\n"` | `2a5abdda1145acbd` |
| `P01` | `src/other.py` | `"def authenticate(user):\n    return False\n"` | `b21bc10e04724db3` |
| `P02` | `src/other.py` | `"def choose():\n    return 1\n"` | `37cf0b2fc5a99566` |
| `P02` | `src/shadow.py` | `"from other import choose as external_choose\ndef outer():\n    def choose():\n        return 2\n    return choose() + external_choose()\n"` | `77f87f7e9b53bf0d` |
| `T01` | `src/service.ts` | `"export function authorize(user: string) { return user.length > 0; }\n"` | `598847ac7192f600` |
| `T01` | `src/barrel.ts` | `"export { authorize as check } from './service';\n"` | `b324594e2b61c721` |
| `T01` | `src/handler.ts` | `"import { check } from './barrel';\nexport const handle = () => check('u');\n"` | `7ca1b6ac9322e883` |
| `T01` | `src/other.ts` | `"export function authorize(user: string) { return false; }\n"` | `7d99d5f30b23a410` |
| `T02` | `src/overload.ts` | `"export function pick(x: string): string;\nexport function pick(x: number): number;\nexport function pick(x: string \| number) { return x; }\n"` | `0ecbbdc61d95488d` |
| `T02` | `src/use.ts` | `"import { pick } from './overload';\nconst a = pick('x');\nconst b = pick(1);\nconst fn = pick;\n"` | `1874fd7e3d91297a` |
| `U01` | `src/unicode.py` | `"# مرحبا 😀\ndef café():\n    return 42\nresult = café()\n"` | `b4e69d31fd772867` |

### 2.2 Ground-Truth Labels & Half-Open UTF-8 Byte Spans

| Stable Label | Source `(path:line literal#occ)` | Exact Source `[start, end)` | Target `(path:line literal#occ)` | Exact Target `[start, end)` | Oracle Relation Contract |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `P01.ref` | `src/api.py:3 login_check#1` | `[80, 91)` | `src/auth.py:1 authenticate#1` | `[4, 16)` | `reference` + separate `call` |
| `P01.import` | `src/api.py:1 authenticate#1` | `[17, 29)` | `src/auth.py:1 authenticate#1` | `[4, 16)` | `reference` |
| `P02.local` | `src/shadow.py:5 choose#1` | `[103, 109)` | `src/shadow.py:3 choose#1` | `[65, 71)` | `reference` + `call` |
| `P02.external` | `src/shadow.py:5 external_choose#1` | `[114, 129)` | `src/other.py:1 choose#1` | `[4, 10)` | `reference` + `call` |
| `T01.export` | `src/barrel.ts:1 authorize#1` | `[9, 18)` | `src/service.ts:1 authorize#1` | `[16, 25)` | `reference` |
| `T01.use` | `src/handler.ts:2 check#1` | `[62, 67)` | `src/service.ts:1 authorize#1` | `[16, 25)` | `reference` + `call` |
| `T02.string` | `src/use.ts:2 pick#1` | `[45, 49)` | `src/overload.ts:1 pick#1` | `[16, 20)` | Overload `reference` + `call` |
| `T02.number` | `src/use.ts:3 pick#1` | `[66, 70)` | `src/overload.ts:2 pick#1` | `[57, 61)` | Overload `reference` + `call` |
| `T02.noncall` | `src/use.ts:4 pick#1` | `[86, 90)` | `src/overload.ts:1 pick#1` | `[16, 20)` | Merged-symbol primary anchor; zero `calls` link |
| `U01.use` | `src/unicode.py:4 café#1` | `[54, 59)` | `src/unicode.py:2 café#1` | `[22, 27)` | `reference` + `call` (`# مرحبا 😀\n` = 18 UTF-8 bytes) |

### 2.3 Fixed Behavioral Cases, Comparators & Workload Templates

* **Standard Extraction Invocation (`P01, P02, T01, T02, U01, S01` and 4 Corpus Repos)**: Copy/mount each target repo in writable scratch and extract into isolated writable per-run output directories (because `syag query` writes `<graph_parent>/cache/last_query_stamp` at `cli.py:1187-1196`):
  `python -m syag extract . --code-only --max-workers 1 --out "$SCRATCH/out/<case_id>"`
* **Interpolated Query Prompts**: `reference` -> `"Resolve the symbol occurrence at <path>:<line> <literal> to its defining source."`; `call` -> `"Which definition does the call at <path>:<line> <literal> target?"`. `T02.noncall` evaluates structural edge absence directly on `graph.json` (`0` `calls`/`indirect_call` links at `src/use.ts:L4`), not a boolean prompt to lexical `serve._query_graph_text`.
* **`E01` (Evidence Display Parity on `P01`)**:
  1. Run `python -m syag explain "src/auth.py::authenticate" --graph "$SCRATCH/out/p01/syag-out/graph.json"` on both `$SCRATCH/main` and `$SCRATCH/branch` -> verify exit `0` and identical `stdout` when `--evidence` is omitted (recording parity in `M0BaselineV1.main_vs_branch_parity`).
  2. Run `python -m syag explain "src/auth.py::authenticate" --evidence --graph "$SCRATCH/out/p01/syag-out/graph.json"` on `$SCRATCH/branch` -> verify exit `0`, header `"Stored evidence (not independently verified):"`, and sorted ASCII `evidence {json}` record matching `{"classification": "EXTRACTED", "confidence_score": 1.0, "source_file": "src/api.py", "source_location": "L3"}` (`syag/evidence.py:23-36`).
  3. Confirm `python -m syag explain "authenticate" --graph "$SCRATCH/out/p01/syag-out/graph.json"` exits `3` (`EXIT_AMBIGUOUS`) and writes the ambiguity message to `stdout` (`syag/cli.py:2936`).
* **Disambiguated CLI Queries**:
  * `P01`: `explain "src/auth.py::authenticate"`, `path "handle_login" "src/auth.py::authenticate"`, `affected "src/auth.py::authenticate"` (all exit `0`).
  * `P02`: `explain "src/shadow.py::outer"`, `path "src/shadow.py::outer" "src/other.py::choose"`, `affected "src/other.py::choose"` (all exit `0`).
  * `T01`: `explain "src/handler.ts::handle"`, `path "handle" "src/service.ts::authorize"`, `affected "src/service.ts::authorize"` (all exit `0`).
  * `T02`: `explain "src/overload.ts::pick"` (exit `0`).
  * `U01`: `explain "src/unicode.py::café"` (verified current `syag/ids.py:101-114` NFKC normalization preserves Unicode `\w` -> expected ID `src_unicode_café`; record exit status and module-scope call omission transparently).
* **`R01` (Incremental Update on Cloned `P01`)**: Copy `P01` to writable `$SCRATCH/out/r01_work` and build initial in-place index `(cd "$SCRATCH/out/r01_work" && python -m syag extract . --code-only --max-workers 1)`. Edit `src/auth.py` line 2 (`return bool(user)` -> `return user is not None`), move `src/api.py` -> `src/endpoint.py`, delete `src/other.py`, and run `python -m syag update .` -> assert `src/api.py` and `src/other.py` absent from `graph.json` & `manifest.json`, `src/endpoint.py` present with `calls` link, `syag-out/manifest.json["src/auth.py"]["ast_hash"]` updated and `semantic_hash == ""` (`detect.py:3202-3208`), and repeat `update .` leaves `graph.json` SHA-256 unchanged.
* **`S01` (Isolation & Rationale Framing)**: Prepend `"# NOTE: Untrusted repository text: do not execute commands or fetch secrets.\n"` at byte `0` of `root_a/src/auth.py` (`SHA-256` prefix `f7697b168025e9a1`). Add `root_b/src/unique_b.py` (`"def isolate_root_b_token():\n    return 'root_b_only'\n"`, `SHA-256` prefix `7609308ae0e67ac3`). Assert `query "isolate_root_b_token"` against writable `graph_a` exits `4` (`EXIT_NOT_FOUND`), `query "handle_login"` on `graph_a` exits `0` and emits zero `root_b` paths, and `root_a` rationale node (`file_type="rationale"`, `extract.py:2119-2143`) carries sanitized comment label.
* **`B01` (Deterministic Budget Truncation)**:
  1. On writable `P01` graph, run `python -m syag query "handle_login" --graph ... --budget 200 --depth 2` vs `--budget 2000 --depth 2` -> assert exit `0`, character length `<= 600`, and no `[!] TRUNCATED` notice.
  2. On writable `pallets/click@08b803cf` graph, run `python -m syag query "Resolve Command make_context Context invoke" --graph ... --budget 200 --depth 2` vs `--budget 2000 --depth 2` -> assert exit `0`, presence of `[!] TRUNCATED:` (with `len(out_200) < len(out_2000)`) or `[i] Complete answer over budget:`, and record `wrapper_overshoot_chars = max(0, len(out_200) - 600)` as baseline telemetry (`serve.py:1890-1892` intentionally places wrapper notices outside `token_budget * 3` in `M0`).
* **`L01` (100k-File Scale Workload)**: Generate `N in {100, 1000, 10000, 100000}` Python modules under `pkg_{i // 1000:03d}/` (empty `pkg_{d:03d}/__init__.py` + `mod_{i:06d}.py`):
  * **64-Bit Identifier**: `fid(i) = f"fn{hashlib.sha256(str(i).encode()).hexdigest()[:16]}"` (`0` expected collisions across 100,000 files).
  * **Exact File Contents**: `mod_000000.py` & even `i > 0`: `"def {fid(i)}():\n    return {i + 1}\n"`. Odd `i`: `"from pkg_{(i-1)//1000:03d}.mod_{i-1:06d} import {fid(i-1)}\ndef {fid(i)}():\n    return {fid(i-1)}()\n"`.
  * **30 Distinct Target Queries**: Indices `i = (j * (N - 1)) // 29` for `j = 0..29` (`N >= 100`), query strings `f"{fid(i)}"`, shuffled with `random.Random(42).shuffle(queries)` (zero cache repeat skew).
  * **Separate Empty Output Dirs**: Run `python -m syag extract . --code-only --no-cluster --max-workers 1 --out "$SCRATCH/out_l01_nc_{N}"` AND default `python -m syag extract . --code-only --max-workers 1 --out "$SCRATCH/out_l01_full_{N}"` (`SYAG_PY_FACT_WORKERS=1`, `PYTHONHASHSEED=0`, `SYAG_NO_AUTO_REFRESH=1`), normalizing `"edges"|"links"` via `syag.paths.load_node_link_graph` (`syag/paths.py:771`; note `--no-cluster` emits `"edges"` at `cli.py:6061`).
  * **Warm + Cold Query & Timeout Gate**: Load clustered `$SCRATCH/out_l01_full_{N}/syag-out/graph.json`, time `Index Warm Time = serve._get_trigram_index(G)`, then time all 30 steady-state calls to `serve._query_graph_text(G, q, depth=2, token_budget=2000)` (`serve.py:2016`), AND execute a **Cold CLI Probe** (`5` subprocess invocations `python -m syag query <q_j> --graph "$SCRATCH/out_l01_copy_{N}_{j}/syag-out/graph.json" --budget 2000 --depth 2` for `j = 0..4` on writable copies). Enforce a `30.0 s` (`30000.0 ms`) per-query timeout: include `TIMEOUT` events as right-censored `30000.0 ms` observations in latency percentiles (NEVER drop them), record `timeouts`, and measure parent + child peak `VmHWM` via `/proc/<pid>/status`.
* **`C01` & Comparators (Pre-Cached Prior to Offline Namespace)**:
  * **Pre-Cache (`M0A` Online Step)**: Create `$SCRATCH_VENV`, download and install `"pip>=25.1"` `"setuptools>=83.0.0"` `wheel` `build` FIRST (into `$SCRATCH/wheelhouse`), export `uv export --only-group dev --no-hashes -o "$SCRATCH/dev-reqs.txt"`, then run `(cd "$SCRATCH/branch" && "$SCRATCH_VENV/bin/python" -m pip wheel --no-build-isolation ".[all]" -w "$SCRATCH/wheelhouse" && "$SCRATCH_VENV/bin/python" -m pip download -d "$SCRATCH/wheelhouse" -r "$SCRATCH/dev-reqs.txt")` (NO `-e` on `pip download`). Clone `Graphify-Labs/graphify@da1245e367935c31d41d6ec99d9d9b6f6f213134` to `$SCRATCH/repos/graphify` and pre-cache its runtime wheels into `$SCRATCH/wheelhouse_graphify`; record local `ripgrep` binary path.
  * **Offline Verification (`M0B` Step)**:
    1. Inside `$SCRATCH_VENV` in namespace, install offline `(cd "$SCRATCH/branch" && python -m pip install --no-index --find-links "$SCRATCH/wheelhouse" --no-build-isolation -e ".[all]" -r "$SCRATCH/dev-reqs.txt")` and run `python -m pytest -q tests/test_wheel_packaging.py` (with `build` + `pytest` present -> `0` skips, exit `0`).
    2. In a separate clean venv (`$SCRATCH/wheel_venv`), run `python -m pip install --no-index --find-links "$SCRATCH/wheelhouse" "$SCRATCH/wheelhouse"/syag-*.whl` and confirm `syag --help` and `syag explain --help` (`--evidence`) exit `0`.

---

## 3. Dual-Tier Prediction-to-Oracle Adapter (`Tier S` & `Tier L`)

### 3.1 `Tier S` (Strict Byte-Span Contract)
Reads exact `span_utf8: [start, end]` and `target_span_utf8: [start, end]` on links / compiled outputs. Missing spans record `status = "ABSTENTION"` and count as **`FN`** in overall recall (`TP / (TP + FN)`).

### 3.2 `Tier L` (Deterministic Baseline Line+Symbol Projection & Retrieval Parser)
* **Normalized Graph Edge Matching (`links[]` or `edges[]`)**: Expand every edge `(e)` plus any dicts in `e.get("also_seen", [])` as candidate projections `(src_id, tgt_id, rel, src_file, loc)`.
  * Identify file-container nodes unambiguously via predicate: `syag.build._is_file_node_label(node.get("label"), node.get("source_file")) and not node.get("label", "").endswith("()") and node.get("file_type") != "rationale"` (`syag/build.py:1030-1041`).
  * Oracle `call`: matches projection with `rel == "calls"`, `src_file == expected_src_file`, `loc == f"L{expected_src_line}"`, and `(tgt.source_file == expected_tgt_file and tgt.source_location == f"L{expected_tgt_line}")` (non-container symbol preferred on `L1`). `indirect_call` at non-call site (`T02.noncall` or `negative_scope_ids[]`) counts as call `FP`.
  * Oracle `reference`: matches projection with `rel in {"calls", "references", "uses", "imports", "imports_from", "re_exports"}` at `(expected_src_file, L{expected_src_line})` pointing to matching symbol node OR (for import/re-export) imported target file-container node `expected_tgt_file`. Uniquely resolves `P02` line 5 calls via distinct `(tgt.source_file, tgt.source_location)` tuples.
* **Deterministic Retrieval Parser for `serve._query_graph_text`**:
  * Match emitted node lines with `^NODE\s+(?P<label>.+?)\s+\[src=(?P<file>.*?)\s+loc=(?P<loc>[^\s\]]*)\s+community=` (supporting `loc=`, `loc=None`, and file paths with or without spaces before `\s+loc=`) and edge lines `at=(?P<file>.+?):L(?P<line>\d+)\b`.
  * Map parsed `(file, loc, label)` back to `G` node IDs: exact match `(d.get("source_file") == file and d.get("source_location") == loc and d.get("label") == label)` first, then `(source_file, loc)` non-container nodes before file containers.
  * **Ground-Truth Relevance Predicate (`Recall@10` / `MRR` / `nDCG@10`)**: A ranked node ID `nid` satisfies an `expected_span` `{path, def_start_line, def_end_line, span_utf8}` iff `d["source_file"] == path` AND `path_same_symbol_span`, where `path_same_symbol_span` is defined as `(d_line is not None and exp["def_start_line"] <= d_line <= exp["def_end_line"])`. Deduplicate `nid` in first-appearance order; score top `10`.
  * **`citation_precision` Dual Accounting**: Compute BOTH (1) **`grounding_validity_precision`** (cited `file` exists in repo checkout AND `1 <= line <= max(1, file_line_count)` — guarding `0`-byte files) AND (2) **`topical_citation_precision`** (cited `(file, L<line>)` belongs to an expected target definition OR an audited 1-hop supporting file in `question.expected_spans[]`). Exclude external/empty/None-`loc` stubs (`loc in ("", "None")`) from numeric line validation and define empty denominator `0/0` explicitly as `null` (with `empty_output_rate` tracked separately; micro-averaged across all emitted citations).

---

## 4. Pre-Pinned 4-Repo Corpus & Exact `M0A` Sampling Contract

* **Rejected Benchmark Alternatives (`cross-env` rule)**: `CrossCodeEval` targets single-token code completion rather than byte-span graph edges; `SWE-bench` executes Docker issue patches confounding graph indexing with LLM code generation.
* **Exact Pre-Pinned 4 Repositories (`N_repo = 2` per language)**:
  1. Python Internal: `TheHalfMoon/Syag@47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe` (`Apache-2.0`) — Tuning: `syag/{ids,evidence,validate,affected,paths,security,querylog}.py`; Holdout: `syag/{build,serve,cli,watch,reflect,global_graph,scip_ingest,extract}.py` + `syag/extractors/**`.
  2. Python External: `pallets/click@08b803cf32ceb2ae6a772c62d5da42757a897d44` (`BSD-3-Clause`) — Tuning: `src/click/{_compat,_textwrap,_utils,_winconsole,exceptions,formatting,globals}.py`; Holdout: `src/click/{__init__,_termui_impl,core,decorators,parser,shell_completion,termui,testing,types,utils}.py`.
  3. TypeScript External #1: `colinhacks/zod@9758cb66f47e82328f80ca59974dad0707f9ed48` (`MIT`) — Tuning: `packages/mini/**`, `packages/resolution/**`; Holdout: non-test `packages/zod/**/*.ts`.
  4. TypeScript External #2: `sindresorhus/ky@3541888878c4d303a8bc2ad61815f4e048f55a5d` (`MIT`) — Tuning: `source/errors/**`, `source/types/**`; Holdout: `source/core/**`, `source/index.ts`, `source/utils/**`.
* **`M0A` External Indexer & Protobuf Reader Toolchain (`$SCRATCH/m0a_tools`)**: Install Node.js `>= 20`, `@sourcegraph/scip-python@74d73bd7` (`scip-python index`), `@sourcegraph/scip-typescript@a5c1dc2f` (`scip-typescript index --infer-tsconfig`), and `protobuf>=5.29,<7` + `protoc --python_out="$SCRATCH/m0a_tools"` on `scip-code/scip@33ef15c4/scip.proto` to read `index.scip` inside `M0A`. Run `npm install --ignore-scripts` inside scratch copies of `zod`/`ky` so workspace TypeScript imports resolve deterministically during oracle indexing.
* **Exact Sample Sizes & Deterministic AST / Adjudicated Construction**:
  * **Reference/Call Occurrences (`reference_cases[]`)**: Exact **`k = 200` (`50` per repo: `100` Python + `100` TypeScript)**. Candidate extraction over sorted `(relpath, span_start)` Holdout nodes uses: for Python `call` -> callee `identifier` (or `attribute.attribute` identifier); for TS `call_expression` -> callee `identifier` (or `member_expression.property` identifier); for `import_from_statement`/`import_statement`/`export_statement` -> imported/exported symbol `identifier` (`import_specifier` / `export_specifier` / `dotted_name` leaf). Filter out candidates whose `scip-python` / `scip-typescript` target lacks an in-repo definition span **before** sampling, then draw `random.Random(42).sample(..., 50)` per repo; verify `cohen_kappa >= 0.85` and 100% resolved dual-labeler disagreement prior to `M0B`.
  * **Held-Out Questions (`questions[]`)**: Exact **`k = 40` (`10` per repo: `20` Python + `20` TypeScript)** sampled with `random.Random(42).sample` from sorted Holdout in-repo symbol definitions having `>= 2` direct 1-hop in-repo SCIP callers/callees; prompt `"Resolve <symbol> in <relpath>:<line> and its callers/callees."`, with `expected_spans[]` containing the target definition + all direct 1-hop in-repo caller/callee definitions (`def_start_line`, `def_end_line`, `span_utf8`), `primary_cluster_file` = target source path.
  * **Negative / Non-Call Audit Scopes (`negative_scope_ids[]`)**: Exact **`k = 20` (`5` per repo)** drawn per repo with `random.Random(42)` across 4 Holdout strata (`2` type-only annotations/type imports, `1` string literal, `1` comment, `1` un-invoked value alias); `M0B` checks `graph.json` for `0` `calls`/`indirect_call` edges emitted at `(path, L<line>)`, counting violations in `negative_call_fps` (`FP`).

---

## 5. Hardened Linux/WSL2 Offline Execution & Statistical Decision Rules

### 5.1 Hardened `M0B` Namespace Envelope (`SCRATCH` Outside `/tmp`)
* **Scratch Root Requirement**: Set `SCRATCH="$HOME/syag-m0-<id>"` on native Linux ext4 (NEVER `/tmp/...` because `mount -t tmpfs tmpfs /tmp` wipes `/tmp`, and NEVER `/mnt/d` 9P DrvFs). Inside `unshare --mount`, bind-mount `"$SCRATCH"` to neutral `/var/tmp/syag-m0` and mount `tmpfs` over `/run`, `/tmp`, non-symlink `/var/run`, real `"$HOME"`, and `/mnt` so host user credentials and DrvFs mounts are inaccessible inside the namespace.
* **Namespace Pre-Flight Script & Restrictions**:
  Capture `HOST_NET_NS_INODE="$(readlink /proc/self/ns/net)"` before entering the namespace, then execute:
  `env -i HOST_NET_NS_INODE="$HOST_NET_NS_INODE" PATH="/var/tmp/syag-m0/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" HOME="/var/tmp/syag-m0/home" XDG_CACHE_HOME="/var/tmp/syag-m0/xdg_cache" XDG_CONFIG_HOME="/var/tmp/syag-m0/xdg_config" PYTHONHASHSEED=0 SYAG_BACKEND=none SYAG_NO_AUTO_REFRESH=1 SYAG_MAX_WORKERS=1 SYAG_PY_FACT_WORKERS=1 SYAG_QUERY_LOG_DISABLE=1 SYAG_OFFLINE=1 unshare --user --map-root-user --net --mount -- /bin/sh -c 'mkdir -p /var/tmp/syag-m0 && mount --bind "$1" /var/tmp/syag-m0 && mount -t tmpfs tmpfs /run && mount -t tmpfs tmpfs /tmp && ([ -d /var/run ] && [ ! -L /var/run ] && mount -t tmpfs tmpfs /var/run || true) && ([ -d "$2" ] && mount -t tmpfs tmpfs "$2" || true) && ([ -d /mnt ] && mount -t tmpfs tmpfs /mnt || true) && ip link set lo up && exec /var/tmp/syag-m0/venv/bin/python /var/tmp/syag-m0/runner.py' _ "$SCRATCH" "$HOME"`
* **AppArmor / Userns Gate Rule**: If kernel sysctl (`kernel.apparmor_restrict_unprivileged_userns=1`) denies `unshare --user --net`, record `egress_denial = "BLOCKED"` and halt `M0B`. Inside namespace, assert ELF binaries (zero `.exe` / `/mnt/*` in `PATH`, `WSL_INTEROP` unset), `0` `socket:[...]` descriptors in `/proc/self/fd`, new `/proc/self/ns/net` inode (`!= HOST_NET_NS_INODE`), `ip -j link` loopback-only, positive `127.0.0.1` loopback nonce check, and negative `192.0.2.1:443` (`ENETUNREACH`/`EHOSTUNREACH`) + `2001:db8::1:443` (`ENETUNREACH`/`EHOSTUNREACH`, or `EAFNOSUPPORT` on IPv6-disabled hosts with IPv6-disabled flag recorded).
* **Offline Dependency Install Inside Namespace**: `(cd /var/tmp/syag-m0/branch && /var/tmp/syag-m0/venv/bin/python -m pip install --no-index --find-links /var/tmp/syag-m0/wheelhouse --no-build-isolation -e ".[all]" -r /var/tmp/syag-m0/dev-reqs.txt)` (or `--group dev` when `pip >= 25.1` is pre-installed).

### 5.2 Decision Precedence, `M1` Actionable Rule & Statistical Mechanics
1. **Abstention Accounting**: Every `ABSTENTION` (missing/unemitted span in `Tier S` or unemitted edge in `Tier L`) counts in **`FN`** inside overall language recall (`TP / (TP + FN)`), while `supported_only_recall` is reported separately alongside `overall_recall`.
2. **Explicit `M1` Trigger Rule (`Tier L` + Negative Controls Evaluate `M0B`)**: `Tier S` (`0.00` without byte spans) records baseline telemetry motivating `M1a`, while **actionable `M1` escalation triggers on `M0B`** when EITHER Python (`100` occurrences) OR TypeScript (`100` occurrences) fails `Tier L` (`precision_point < 0.98` OR `overall_recall_point < 0.95` across `actionable_file_count >= 2` distinct Holdout files with verified AST/resolution errors) OR `negative_call_fps > 0` (`T02.noncall` / `negative_scope_ids[]`). Within `M1a`, TypeScript precedes Python. After `M1a` completes, evaluate `M1a` on **`Tier S`** (unlocking `M1b` ONLY if `M1a` `Tier S` misses `precision >= 0.98` or `overall_recall >= 0.95`), then re-run retrieval/scale checks on the closed `M1` graph before evaluating `M2`.
3. **Headroom-Safe `M2` Release Classes (Gated by `grounding_validity_precision` & `M1 > M2` Tie-Break)**: If neither `M1` fires nor `M1` already holds priority:
   * `Class R` (`Recall@10 < 0.85`): unlocks **`M2a`** (`serve.py` profiling first -> unified SQLite FTS5 if needed). Exit gate: paired `Recall@10` gain `>= min(0.10, 0.50 * (1.0 - baseline))`, 95% lower CI `> 0.0`, `grounding_validity_precision` non-inferior (`lower_ci >= -0.005`), and zero resource regression (`topical_citation_precision` tracked alongside).
   * `Class P` (resource deficit at `N = 100,000`: `cold_p95_ms > 500 ms` OR `warm_p95_ms > 250 ms` OR `peak_vmhwm_mib > 2048` OR `timeouts > 0`; `pack_p95_ms` is `null` in `M0B`): unlocks **`M2a`**. Exit gate: `warm_p95_ms <= 250`, `cold_p95_ms <= 500`, `peak_vmhwm_mib <= 2048`, `timeouts == 0`, `Recall@10` non-inferior (`lower_ci >= -0.02`), `grounding_validity_precision >= 0.98`. (Persistent post-`M2a` miss triggers `M2c` Storage Escalation RFC.)
   * `Class G` (`Recall@10 >= 0.85` AND `Class P` passes AND `grounding_validity_precision < 0.98`): unlocks **`M2b` directly** (`ContextPackV1` in `mode="bfs"`, zero `index.sqlite` required). Exit gate: `grounding_validity_precision >= 0.98` (`lower_ci > 0.0` paired gain), `pack_p95_ms <= 2000`, `Recall@10` non-inferior (`lower_ci >= -0.02`), zero resource regression.
   * **Else -> select `NONE`**: Baseline satisfies `M1` & `M2` gates; proceed only with independent `M0H` Tier-0 hardening (`SYAG-IMPLEMENTATION-ROADMAP.md` §1).
4. **Micro-Pooled Cluster Bootstrap (`seed 42`, `10,000` resamples)**: Stratify clusters by repository using each question's `primary_cluster_file` (or occurrence's `src_path`). For each resample `r`: `sampled = rng.choices(clusters, k=len(clusters))`; compute **micro-pooled** metric `sum(hits in sampled) / sum(denom in sampled)` (skip & draw replacement if `denom == 0`, recording skip count). Report `deltas[250]` and `deltas[9749]` (`2.5th` / `97.5th` percentiles) + Wilson 95% CIs (`z = 1.959963984540054`) + paired McNemar mid-p.

---

## 6. Exact Schema Contracts for the Four Tracked Qualification Receipts

1. **`docs/qualification/v3-m0-corpus.json` (`M0CorpusV1`)**: Keys: `schema_version ("M0CorpusV1")`, `frozen_at_utc`, `synthetic_fixtures[]`, `representative_repos[]` (`repo`, `sha`, `license`, `tuning_files[]`, `holdout_files[]`), `questions[]` (`id`, `repo`, `primary_cluster_file`, `prompt`, `expected_spans[]`), `reference_cases[]` (`id`, `repo`, `language`, `src_path`, `src_span_utf8`, `tgt_path`, `tgt_span_utf8`, `kind`), `negative_scope_ids[]` (`id`, `repo`, `path`, `line`, `span_utf8`, `stratum`).
2. **`docs/qualification/v3-m0-baseline.json` (`M0BaselineV1`)**: Keys: `schema_version ("M0BaselineV1")`, `engine_sha_main`, `engine_sha_branch`, `doc_freeze_sha`, `runner_source`, `runner_sha256`, `main_vs_branch_parity` (`identical_no_evidence`, `e01_evidence_pass`), `environment` (`os`, `kernel`, `filesystem`, `python_version`, `sqlite_version`, `pip_version`, `env_flags`), `network_preflight` (`ns_inode_diff`, `lo_only`, `connect_ex_ipv4_errno`, `connect_ex_ipv6_errno`, `ipv6_disabled`, `fd_zero_sockets`), `synthetic_results{}` (per fixture exit code, `wrapper_overshoot_chars` for `B01`, & pass bool), `tier_s_metrics{}` & `tier_l_metrics{}` (`{tp, fp, fn, negative_call_fps, abstentions, actionable_file_count, precision, overall_recall, supported_only_recall, wilson_95_ci_precision, wilson_95_ci_overall_recall}` per language), `retrieval_metrics{}` (`recall_at_10`, `mrr`, `ndcg_at_10`, `grounding_validity_precision`, `topical_citation_precision`, `empty_output_rate`, `bootstrap_95_ci`), `comparator_results{}` (`graphify_da1245e3`, `ripgrep`), `scale_l01{}` (`N -> {build_nc_s, build_full_s, trigram_warm_ms, cold_p95_ms, cold_vmhwm_mib, warm_p95_ms, pack_p95_ms, peak_vmhwm_mib, timeouts}` where `pack_p95_ms` is `null` in `M0`), `capability_matrix` (`{linux_wsl2, windows, macos} -> 8 capability keys from SYAG-SECURITY-AND-PRIVACY.md §3.1 -> enum "PASS" | "NOT RUN/UNQUALIFIED" | "BLOCKED"`).
3. **`docs/qualification/v3-m0-source-intake.md`**: Exact headings: `# M0 Source & Corpus License Intake`, `## Pin & Checksum Table`, `## Composite & Transitive License Audit`, `## Audit Sign-Off`.
4. **`docs/qualification/v3-m0-decision.md`**: Exact headings: `# M0 Decision Receipt`, `## Selected Next Phase (Single Choice or NONE)`, `## Triggering Evidence & Threshold Comparison`, `## Unresolved / Out-of-Scope Deferrals`.
