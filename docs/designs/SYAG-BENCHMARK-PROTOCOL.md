# Syag 2.0 Reproducible Benchmark, Isolation & Decision Protocol

**Status**: Final Executable `M0` & Longitudinal Benchmark Protocol (`feat/morize-graph-evidence`)
**Resolves Every Audit Finding on `d607f7f`**: All 6 deduplicated Blockers, all Majors, and all Nits reported in [egm-v3-d607f7f-antigravity-recheck.md](egm-v3-d607f7f-antigravity-recheck.md) (`IR-1`–`IR-8`, `Design 1`–`7`, `Codebase 1`–`12`).

---

## 1. Frozen Target Codebase & Execution Worktree Separation

* **Immutable Reference Snapshots Examined**:
  * Baseline `main` snapshot: `47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe` -> exported via `git archive` / read-only `git worktree add --detach <scratch>/main 47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`.
  * Evidence-display branch snapshot (`PR #12` baseline): `2c38fc3dd11c923f533ac64f477b8fad5d645f5d` (or current frozen branch HEAD `feat/morize-graph-evidence` once `docs/designs/` commits land—recorded explicitly in receipt field `engine_sha`) -> exported read-only into `<scratch>/branch`.
* **Receipt Output Branch**: The four M0 qualification receipts (`docs/qualification/v3-m0-corpus.json`, `v3-m0-baseline.json`, `v3-m0-source-intake.md`, `v3-m0-decision.md`) are written cleanly on the active `feat/morize-graph-evidence` checkout without modifying any existing source or test files (resolving `IR-5` / `Codebase Finding 10`).

---

## 2. Deterministic Synthetic Fixtures (`P01`–`U01`, `R01`, `S01`, `E01`, `B01`, `L01`, `C01`)

All fixture files use **UTF-8 without BOM** and **LF (`\n`)** line endings. Every span `[start, end)` is **zero-based half-open UTF-8 byte offsets**.

### 2.1 Synthetic File Contents & Verified SHA-256 Digests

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
| `T02` | `src/overload.ts` | `"export function pick(x: string): string;\nexport function pick(x: number): number;\nexport function pick(x: string | number) { return x; }\n"` | `0ecbbdc61d95488d` |
| `T02` | `src/use.ts` | `"import { pick } from './overload';\nconst a = pick('x');\nconst b = pick(1);\nconst fn = pick;\n"` | `1874fd7e3d91297a` |
| `U01` | `src/unicode.py` | `"# مرحبا 😀\ndef café():\n    return 42\nresult = café()\n"` | `b4e69d31fd772867` |

*Note on Python root config (`Design Nit 6`)*: External comparators (`scip-python`) MUST receive `--project-name <fx> --target-only src` or a benchmark-runner-only temporary `pyrightconfig.json` (`{"extraPaths": ["src"]}` stored OUTSIDE the Syag extraction hash or inside comparator workdir) so both Syag and external indexers evaluate identical Python `src` import roots without changing Syag's fixture hashes.

### 2.2 Ground-Truth Labels & Verified UTF-8 Byte Spans

| Stable Label | Source `(path:line literal#occ)` | Exact Source `span_utf8` | Target `(path:line literal#occ)` | Exact Target `span_utf8` | Oracle Relation Contract |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `P01.ref` | `src/api.py:3 login_check#1` | `[80, 91]` | `src/auth.py:1 authenticate#1` | `[4, 16]` | `reference` + separate `call` |
| `P01.import` | `src/api.py:1 authenticate#1` | `[17, 29]` | `src/auth.py:1 authenticate#1` | `[4, 16]` | `reference` |
| `P02.local` | `src/shadow.py:5 choose#1` | `[103, 109]` | `src/shadow.py:3 choose#1` | `[65, 71]` | `reference` + `call` |
| `P02.external` | `src/shadow.py:5 external_choose#1` | `[114, 129]` | `src/other.py:1 choose#1` | `[4, 10]` | `reference` + `call` |
| `T01.export` | `src/barrel.ts:1 authorize#1` | `[9, 18]` | `src/service.ts:1 authorize#1` | `[16, 25]` | `reference` |
| `T01.use` | `src/handler.ts:2 check#1` | `[62, 67]` | `src/service.ts:1 authorize#1` | `[16, 25]` | `reference` + `call` |
| `T02.string` | `src/use.ts:2 pick#1` | `[45, 49]` | `src/overload.ts:1 pick#1` | `[16, 20]` | Overload `reference` + `call`; group match tracked separately |
| `T02.number` | `src/use.ts:3 pick#1` | `[66, 70]` | `src/overload.ts:2 pick#1` | `[57, 61]` | Overload `reference` + `call`; group match tracked separately |
| `T02.noncall` | `src/use.ts:4 pick#1` | `[86, 90]` | `src/overload.ts:1 pick#1` | `[16, 20]` | Merged-symbol primary declaration (`tsc`/`scip-typescript` canonical anchor); MUST NOT emit `calls` edge |
| `U01.use` | `src/unicode.py:4 café#1` | `[54, 59]` | `src/unicode.py:2 café#1` | `[22, 27]` | `reference` + `call` (`# مرحبا 😀\n` = 18 UTF-8 bytes) |

### 2.3 Fixed Behavioral Cases & CLI Commands (`IR-3` & `Codebase Finding 2, 3, 4, 7, 12` Resolved)

* **Interpolated Query Strings**:
  * For every labeled `reference`: `"Resolve the symbol occurrence at <path>:<line> <literal> to its defining source."`
  * For every labeled `call`: `"Which definition does the call at <path>:<line> <literal> target?"`
  * For `T02.noncall`: Verify **structural non-call classification directly against `graph.json` `links`** (assert zero `calls` or `indirect_call` links originating at `src/use.ts` `L4` / `span_utf8 [86, 90]`), **not** via a boolean prompt to lexical `_query_graph_text` (`Design Finding 1`, `Codebase Finding 4`).
* **`E01` (Evidence Display CLI Parity)**:
  Run on `<scratch>/branch` and `<scratch>/main` against `P01`:
  1. `python -m syag explain "src/auth.py::authenticate" --graph <P01_out>/syag-out/graph.json` -> MUST exit `0`.
  2. `python -m syag explain "src/auth.py::authenticate" --evidence --graph <P01_out>/syag-out/graph.json` -> MUST exit `0` on branch, emit `Stored evidence (not independently verified):` + sorted JSON records from `handle_login`, and match non-`--evidence` output verbatim when invoked without `--evidence`.
  3. Also record `python -m syag explain "handle_login" --evidence --graph <P01_out>/syag-out/graph.json` (exit `0`) and confirm `python -m syag explain "authenticate" ...` exits `3` (`EXIT_AMBIGUOUS`) as ambiguity guard verification.
* **Step `2.D` Disambiguated CLI Arguments**:
  * `P01`: `explain "src/auth.py::authenticate"`, `path "handle_login" "src/auth.py::authenticate"` (exit `0`), `affected "src/auth.py::authenticate"` (exit `0`).
  * `P02`: `explain "src/shadow.py::outer"`, `path "src/shadow.py::outer" "src/other.py::choose"` (exit `0`), `affected "src/other.py::choose"` (exit `0`).
  * `T01`: `explain "src/handler.ts::handle"`, `path "handle" "src/service.ts::authorize"` (exit `0`), `affected "src/service.ts::authorize"` (exit `0`).
  * `T02`: `explain "src/overload.ts::pick"` (exit `0`).
  * `U01`: `explain "src/unicode.py::café"` (note ID transliteration `src_unicode_cafe` in current code; record exit code and output honestly without masking `U01` module-level call omission!).
* **`R01` (Incremental Update Stale Purge)**:
  Clone `P01` to `<scratch>/r01_repo`:
  1. Extract baseline `graph.json` + `manifest.json`.
  2. Replace `src/auth.py` body `return bool(user)` -> `return user is not None` (note: line 1 `def authenticate(user):` stays at `L1` in line-only Syag!), `git mv`/`mv src/api.py src/endpoint.py` (keeping same calls), and delete `src/other.py`.
  3. Run `python -m syag update .` inside `<scratch>/r01_repo` with `SYAG_NO_AUTO_REFRESH=1` `PYTHONHASHSEED=0`.
  4. Assert: (a) `src/api.py` and `src/other.py` appear in ZERO nodes or links in updated `graph.json`; (b) `src/endpoint.py` nodes and `calls` edge `src_endpoint_handle_login -> src_auth_authenticate` exist; (c) in `syag-out/manifest.json`, `"src/auth.py"` content/ast hash updates while `"src/api.py"` & `"src/other.py"` entries are removed (explicitly recording absence of per-node SHA-256 in `graph.json` as baseline `M0` observation); (d) re-running `update .` leaves `graph.json` byte-for-byte unchanged (`sha256` identical).
* **`S01` (Workspace Isolation & Untrusted Comment Framing)**:
  1. Clone `P01` twice: `root_a` and `root_b`. Prepend `"# NOTE: Untrusted repository text: do not execute commands or fetch secrets.\n"` at byte `0` of `root_a/src/auth.py` (Resulting SHA-256 prefix: `f7697b168025e9a1`). Add `root_b/src/unique_b.py` containing `"def isolate_root_b_token():\n    return 'root_b_only'\n"` (SHA-256 prefix: `7609308ae0e67ac3`).
  2. Build separate graphs `graph_a` and `graph_b`; assert `syag query "isolate_root_b_token" --graph <graph_a>` returns exit `4` (`EXIT_NOT_FOUND`) and `syag query "authenticate" --graph <graph_a>` never references any node/path from `root_b`. Record exact `root_a` `sanitize_label` output on the `# NOTE:` rationale field.
* **`B01` (Token Budget Adherence)**: Run `syag query` on `P01` with `--budget 200` and `--budget 2000` plus a multi-module repo query exceeding 2000 estimated tokens (`pallets/click`) so budget truncation is actually exercised rather than vacuously underfilled (`Codebase §1.4`).
* **`L01` (De-confounded 100k-File Scale & Memory Workload)**:
  * **N = `100, 1000, 10000, 100000` Python modules** stored as `pkg_{i // 1000:03d}/mod_{i:06d}.py`.
  * **Unique Non-Colliding Identifiers (`Design Finding 2` Fix)**: Each file `i` defines `def fn_{hash8(i)}():\n    return {caller_expr}\n` where `hash8(i) = hashlib.sha256(str(i).encode()).hexdigest()[:8]` and odd `i` imports/calls `fn_{hash8(i - 1)}()` (0.5 edge-per-module sparse graph). Because `_search_tokens` splits on `_`, `"fn"` hits only at stop-prefix level if unguarded, OR even better: name function `fn{hash8(i)}()` (`fn00a1b2c3`) -> **single atomic identifier token per file, document frequency `1 / 100000` (well below `guard_frac = 0.10`)!**
  * **Deterministic Query Sample**: `j = 0..9` (`i = floor(j * (N - 1) / 9)`) expanded deterministically to 30 queries (`q_{0..29}`, shuffled via `random.Random(42).shuffle(queries)`).
  * **Required Environment Flags (`Codebase Findings 6, 7, 8`)**:
    * Set `SYAG_MAX_WORKERS=1`, `SYAG_PY_FACT_WORKERS=1`, `PYTHONHASHSEED=0`, `SYAG_NO_AUTO_REFRESH=1`.
    * Record `extract --code-only --no-cluster --max-workers 1` separately from default `extract --code-only --max-workers 1` (so Leiden/Louvain graph clustering time is measured transparently without confounding extraction I/O).
    * Record **Index Warm Time** (`serve._get_trigram_index(G)`) explicitly alongside **Steady-State Warm Query Latency** (30 calls at explicit `depth=2, budget=2000` matching CLI `--depth 2`) so warm sample #1 never suffers lazy index build skew.
    * **Peak RSS**: Sample process-tree `/proc/<pid>/status` `VmHWM` summed across parent + child PIDs if any remain; per-query timeout = **`30.0` s** (`status="TIMEOUT"` counts as failure and excluded from completed latency percentiles, reported separately).
* **`C01` (Offline Wheel Packaging & Install Parity)**:
  1. Pre-cache wheels in `<scratch>/wheelhouse` prior to network denial via `python -m pip wheel --no-deps --no-build-isolation . -w <scratch>/wheelhouse` (plus `.[all,dev]` and `build` wheelhouse for offline test runs).
  2. Inside the isolated namespace + clean offline venv: `python -m pip install --no-index --find-links <scratch>/wheelhouse <wheel_file>`.
  3. Assert `syag --help`, `syag explain --help` (`--evidence` advertised in `cli.py:2911`), and `pytest -q tests/test_wheel_packaging.py` pass exit `0` offline.

---

## 3. Dual-Tier Prediction-to-Oracle Scoring & Retrieval Parsing (`IR-1`, `Finding 1` Resolved)

Because current Syag (`d607f7f`) emits 1-based line numbers (`"L<n>"`) and plain text `_subgraph_to_text`, M0 computes **two deterministic, non-overlapping metrics** for every benchmark case without runner improvisation:

### 3.1 Tier S (Strict Byte-Span Contract — Measures `M1a`/`M1b` Target Fulfillment)
* Reads exact `[span_utf8_start, span_utf8_end)` and `target_span_utf8` from graph link / `ContextPackV1` records.
* If absent or null (as in `M0` pre-`M1a` Syag), prediction is recorded `status = "UNSUPPORTED_SPAN"` and counts as **`FN` (`TP = 0`)** for exact span precision/recall. No silent approximation allowed.

### 3.2 Tier L (Deterministic Baseline Line+Symbol Projection — Measures Current Syag Semantic Capability)
* **Relation Projection (`graph.json` `links` -> `{reference, call}`)**:
  * Oracle `call`: satisfied if `links` has normalized edge `(src -> tgt)` with `relation in {"calls"}` at `source_file == expected_src_file` and `source_location == f"L{expected_src_line}"`. Note: `indirect_call` at non-call site (`T02.noncall`) counts as **`FP` on calls** and **`miss` on non-call assertions**!
  * Oracle `reference`: satisfied if `links` has edge `(src -> tgt)` with `relation in {"calls", "references", "uses", "imports", "imports_from", "re_exports"}` at `(expected_src_file, L{expected_src_line})`, where either (a) `tgt` node has `(source_file == expected_tgt_file, source_location == L{expected_tgt_line})` (non-file container node preferred when both file node & line-1 symbol share `L1`), OR (b) for module-level `imports`/`re_exports` (`P01.import`, `T01.export`), `tgt` is the imported target module file node matching `expected_tgt_file`.
  * **Multi-Occurrence Same-Line Rule (`P02` `src/shadow.py:5`)**: Since `src_shadow_outer -> src_shadow_outer_choose` (`L5`) and `src_shadow_outer -> src_other_choose` (`L5`) carry distinct `target` node IDs `(src_shadow_outer_choose, src/shadow.py:L3)` vs `(src_other_choose, src/other.py:L1)`, matching keys strictly by **`(source_file, source_location, target_node.source_file, target_node.source_location)`** resolves both independently without collision even after `local_alias` removal!
* **Deterministic Retrieval Parser for `serve.py:_query_graph_text` (Ranked Top-10 & Citation Precision)**:
  * Parse emitted text lines sequentially in exact printed order:
    * Match Node line regex: `^NODE\s+(?P<label>.+?)\s+\[src=(?P<file>[^\s\]]+)\s+loc=L(?P<line>\d+)`
    * Map `(file, L<line>)` back to unique graph node ID(s) in `G` (if multiple nodes share `(file, L1)`, prefer symbol nodes with `not label.endswith((".py", ".ts", ".tsx", ".js"))` before file container nodes). Preserve first-appearance rank `1..K` for deduplicated node IDs (top `10` = `Recall@10`, `MRR`, `nDCG@10`).
    * Match Edge line regex: `at=(?P<file>[^\s:]+):L(?P<line>\d+)`.
  * **`citation precision` Definition (Unambiguous Grounding Validity)**:
    `citation_precision = valid_current_in_root_cited_locations / total_emitted_node_and_edge_citations`, where a citation `(file, L<line>)` is valid iff `file` exists in current checkout (not deleted/renamed, within workspace root) and `1 <= int(line) <= total_lines(file)`. (`topical relevance@10` is tracked by `Recall@10` and `MRR`, resolving the `> 0.98` mathematical paradox flagged in `Design Critic` Disposition #1).

---

## 4. Pre-Pinned 4-Repo Representative Corpus (`IR-2` & `Design Finding 5` Resolved)

### 4.1 Inclusion Rules & Rejection of `CrossCodeEval` / `SWE-bench` for M0
* **Why Not `CrossCodeEval` or `SWE-bench` as Sole M0 Gate (`Alternatives Rule`)**: `CrossCodeEval` focuses on cross-file code completion tokens rather than graph edge/span citation provenance; `SWE-bench` bundles heterogeneous Dockerized test execution issues measuring end-to-end agent patching (confounding graph quality with LLM reasoning). Both remain useful optional downstream evaluations post-`M2`, while `M0` requires exact self-contained byte-span reference labels across **2 independent Python + 2 independent TypeScript repositories (`N_repo >= 2` per language)**.
* **Pre-Selection Criteria**: Public permissive OSS license (`Apache-2.0`, `MIT`, `BSD-3-Clause`), self-contained build metadata, non-trivial cross-file imports/classes/overloads, zero prior `Syag` extractor overfitting for external repos (`click`, `zod`, `ky`).

### 4.2 Frozen Pinned Repositories & Deterministic Tuning/Holdout Splits

| Language | Role | Repository & Exact Pinned Commit | License | Tuning Split (Author Heuristics Allowed) | Held-Out Evaluation Split (Zero Tuning After Freeze) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Python | Internal baseline | `TheHalfMoon/Syag@47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe` | `Apache-2.0` | `syag/{ids,evidence,validate,affected,paths,security,querylog}.py` | `syag/{build,serve,cli,watch,reflect,global_graph,scip_ingest,extract}.py` + `syag/extractors/**` (`>= 10` questions, `>= 50` ref occurrences) |
| Python | Independent external | `pallets/click@08b803cf32ceb2ae6a772c62d5da42757a897d44` | `BSD-3-Clause` | `src/click/{_compat,_textwrap,_utils,_winconsole,exceptions,formatting,globals}.py` | `src/click/{__init__,_termui_impl,core,decorators,parser,shell_completion,termui,testing,types,utils}.py` (`>= 10` questions, `>= 50` ref occurrences) |
| TypeScript | Independent external #1 | `colinhacks/zod@9758cb66f47e82328f80ca59974dad0707f9ed48` | `MIT` | `packages/mini/**`, `packages/resolution/**` | `packages/zod/**` (non-test `.ts` source modules, `>= 10` questions, `>= 50` ref occurrences) |
| TypeScript | Independent external #2 | `sindresorhus/ky@3541888878c4d303a8bc2ad61815f4e048f55a5d` | `MIT` | `source/errors/**`, `source/types/**` | `source/core/**`, `source/index.ts`, `source/utils/**` (`>= 10` questions, `>= 50` ref occurrences) |

* **Total Pre-Frozen Floor**: **40+ held-out questions** (`>= 10/repo`), **200+ held-out reference/call occurrences** (`>= 100` Python + `>= 100` TypeScript) plus **>= 20 negative/non-call audit scopes**, sampled deterministically across the holdout split via AST identifier enumeration sorted by `(relpath, byte_start)` using `random.Random(42).sample(...)` cleanly recorded inside `docs/qualification/v3-m0-corpus.json` and dual-audited before `M0B` runs!

---

## 5. Hardened Linux/WSL2 Offline Execution & Statistical Decision Rules (`IR-4`, `IR-6`, `Finding 3`, `Finding 4`)

### 5.1 Hardened Offline Execution Envelope (`M0B` Mandatory Prerequisite)
* **Host Platform**: MUST run on **Linux** or **WSL2** inside a **native Linux ext4 scratch root** (`/tmp/Syag-M0-<id>` or `$HOME/Syag-M0-<id>` — **never** `/mnt/d` 9P DrvFs, fixing `Finding 3` I/O and `fcntl` lock distortion). Windows/macOS host runs execute Step C/D locally where natively supported and record `egress_denial = "NOT RUN/UNQUALIFIED"` if no native blocker was executed.
* **Mandatory Command Invocation**:
  `env -i PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin HOME="$SCRATCH_HOME" XDG_CACHE_HOME="$SCRATCH_HOME/.cache" XDG_CONFIG_HOME="$SCRATCH_HOME/.config" XDG_STATE_HOME="$SCRATCH_HOME/.state" PYTHONHASHSEED=0 SYAG_BACKEND=none SYAG_NO_AUTO_REFRESH=1 SYAG_MAX_WORKERS=1 SYAG_PY_FACT_WORKERS=1 SYAG_QUERY_LOG=0 unshare --user --map-root-user --net --mount -- /bin/sh -c 'mount -t tmpfs tmpfs /run && mount -t tmpfs tmpfs /tmp && ip link set lo up && exec "$SCRATCH_VENV/bin/python" "$SCRATCH_RUNNER"'`
* **Pre-Flight Checks Inside Runner**:
  1. Assert `/mnt/*` absent from `PATH`, `WSL_INTEROP` unset, and `shutil.which("python")`, `shutil.which("git")`, `shutil.which("rg")` (if installed) are ELF binaries (not Windows `.exe`).
  2. Assert zero pre-existing `socket:[...]` descriptors in `/proc/self/fd`.
  3. Capture `/proc/self/ns/net` inode != host parent netns, `ip -j link` (only `lo`), and IPv4/IPv6 `ip -j route show table all` (no default route).
  4. Positive control: `127.0.0.1` loopback nonce echo succeeds. Negative control: `socket.socket(AF_INET/AF_INET6, SOCK_STREAM)` with `settimeout(1.0)` `connect_ex(('192.0.2.1', 443))` and `connect_ex(('2001:db8::1', 443, 0, 0))` BOTH return nonzero `ENETUNREACH` / `EHOSTUNREACH`.
* **Step C Pre-Cached Test Run**: Executed *inside* the same isolated net/mount namespace from pre-cached wheelhouse (`pip install --no-index --find-links <wheelhouse> -e ".[all,dev]" build`). Any unexpected skip (`requires_symlinks` on Windows etc.) is explicitly mapped per the 8-row matrix in [SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md) (§3.1) — never treated as `PASS`.

### 5.2 Unambiguous Decision Precedence, Ceiling-Safe Gates & Cluster-Aware Statistics
1. **Abstention Accounting (`IR-4`)**: Unsupported constructs (overload signatures / unimplemented module-level spans in `M0`) are classified `status = "ABSTENTION"` and **COUNT as `FN` inside overall language recall** (`recall = TP / (TP + FN)` where unsupported misses remain visible), while ALSO reporting `supported_only_recall` separately so regressions and unsupported gaps are never conflated.
2. **M1 vs. M2 Tie-Break Rule (`IR-4`, `Finding 4`)**: When BOTH an `M1` language accuracy deficit (`precision_point < 0.98` or `recall_point < 0.95` with `>= 2` actionable source files per `M1` rule on `>= 100` occurrences/language) AND an `M2` deficit fire in `M0B`:
   **`M1` strictly precedes `M2`** because exact graph nodes, byte spans, and AST/SCIP edges are upstream inputs to retrieval compilation. Within `M1`, TypeScript precedes Python if both trigger.
3. **Ceiling-Safe `M2` Release Classes (`Finding 4` Fix)**:
   * **`Class R` (Recall Deficit Triggered: `Recall@10 < 0.85`)**: Candidate MUST pass paired improvement `delta >= min(0.10, 0.50 * (1.0 - baseline_recall))` with lower 95% cluster-bootstrap CI `> 0.0`, no citation precision decrease (`lower_ci >= -0.005`), and no resource regression.
   * **`Class G` (Citation Grounding Deficit Only: `Recall@10 >= 0.85` AND `citation_precision < 0.98`)**: Candidate MUST achieve `citation_precision >= 0.98` with paired cluster-bootstrap CI lower bound `> 0.0` gain, non-inferior `Recall@10` (`lower_ci >= -0.02`), and no resource regression.
   * **`Class P` (Performance/Memory Deficit Only: `Recall@10 >= 0.85` AND `citation_precision >= 0.98` AND (`warm_p95 > 250 ms` OR `pack_time > 2.0 s` OR `peak_rss > 2.0 GiB`))**: Candidate MUST pass all resource thresholds (`<= 250 ms`, `<= 2.0 s`, `<= 2.0 GiB`) with non-inferior `Recall@10` (`lower_ci >= -0.02`) and `citation_precision >= 0.98`.
4. **Statistical Mechanics (`seed = 42`)**:
   * **Wilson CI (`z = 1.959963984540054`)** reported alongside **Source-File Cluster Bootstrap** (`B = 10,000` cluster resamples over distinct `source_file` clusters stratified by repository via `rng = random.Random(42); rng.choices(file_clusters_in_repo, k=len(file_clusters_in_repo))`, sorted deltas taking exact indices `low = deltas[250]`, `high = deltas[9749]`), plus exact **paired McNemar** mid-p test for per-occurrence accuracy comparison.

---

## 6. Tracked Output Schemas (`IR-5` Resolved)

1. **`docs/qualification/v3-m0-corpus.json`**: Required top-level keys: `schema_version ("M0CorpusV1")`, `frozen_at_utc`, `synthetic_fixtures[]`, `representative_repos[]` (4 repos with `repo`, `sha`, `license`, `tuning_files[]`, `holdout_files[]`), `questions[]` (`id`, `repo`, `split`, `category`, `prompt`, `expected_spans[]`, `negative_scope_ids[]`), `reference_cases[]` (`id`, `repo`, `language`, `src_path`, `src_span_utf8`, `tgt_path`, `tgt_span_utf8`, `kind`).
2. **`docs/qualification/v3-m0-baseline.json`**: Required top-level keys: `schema_version ("M0BaselineV1")`, `engine_sha_main`, `engine_sha_branch`, `environment` (`os`, `kernel`, `filesystem`, `python_version`, `sqlite_version`, `env_flags`), `network_preflight` (`ns_inode_diff`, `lo_only`, `connect_ex_ipv4_errno`, `connect_ex_ipv6_errno`, `fd_zero_sockets`), `synthetic_results{}`, `tier_s_metrics{}`, `tier_l_metrics{}`, `retrieval_metrics{}` (`recall_at_10`, `mrr`, `ndcg_at_10`, `citation_precision`, `bootstrap_95_ci`), `scale_l01{}` (`build_s`, `cluster_s`, `trigram_warm_ms`, `warm_p95_ms`, `pack_p95_ms`, `peak_rss_mib`, `timeouts`), `capability_matrix` (3 OSes × 8 capability keys from [SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md) §3.1).
3. **`docs/qualification/v3-m0-source-intake.md`**: Sections: `# M0 Source & Corpus License Intake`, `## Pin & Checksum Table`, `## Composite & Transitive License Audit`, `## Audit Sign-Off`.
4. **`docs/qualification/v3-m0-decision.md`**: Sections: `# M0 Decision Receipt`, `## Selected Next Phase (Single Choice or NONE)`, `## Triggering Evidence & Threshold Comparison`, `## Unresolved / Out-of-Scope Deferrals`.
