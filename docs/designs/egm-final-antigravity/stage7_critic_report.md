# Stage 7 — Critic, Structural & Style Review Reports (Cycle 1)

**Target Document**: `docs/designs/SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange`: lines 10–55; `DetailedRange`: lines 56–88) & Companion `SYAG-*.md` Package
**Frozen Commit**: `7b55a9db480ef061d070193f9188057aafe014d4`
**Reviewers (3 Parallel Fresh-Context `Model="pro"` Goldfish Subagents)**:
- `egm-design` (`4f1ded73-d5a5-4e23-8efb-2563842880f6`, 47 files read) -> **Verdict: `REJECT / BLOCKED`** (`5 Blockers`, `8 Majors`, `3 Nits`)
- `egm-structural` (`ec4b5a98-6120-47cd-9d1c-cd11aa394bd1`, 53 active + pre-compaction context) -> **Verdict: `REVISIONS REQUIRED`** (`2 Blockers`, `6 Majors`, `3 Nits`)
- `egm-style` (`6e24246e-e7ba-4797-aed3-1c076df31074`, 32 files read) -> **Verdict**: `0 Blockers`, `7 Majors`, `11 Nits`

---

## Verbatim Report A — `egm-design` (`4f1ded73-d5a5-4e23-8efb-2563842880f6`)

# Stage 7 Design Critic Review (`Mode: REVIEW`) — `SYAG-MASTER-PLAN-FINAL.md` (Frozen Commit `7b55a9db480ef061d070193f9188057aafe014d4`)

**Verdict**: **REJECT / BLOCKED FOR EXECUTION (`5 Blockers`, `8 Majors`, `3 Nits`)**

The consolidated Final design suite resolves major `d607f7f` review defects (dual Tier S/Tier L scoring, 4 pre-pinned repos with 2 Python + 2 TypeScript, `E01` `src/auth.py::authenticate`, `T02.noncall` `overload.ts:1`, headroom-safe `Class R/G/P` gates, `M1 > M2` tie-break, `SYAG_PY_FACT_WORKERS=1`, `PYTHONHASHSEED=0`, `SYAG_NO_AUTO_REFRESH=1`, and bounded 3x8 per-OS capability reporting). However, concrete execution, commercial zero-cost, scalability, security-gate, and `feature-spec-standard.md` compliance blockers prevent immediate `M0`–`M7` sign-off.

---

### Blockers

#### 1. Severity: Blocker
**Affected Scope**: `M0B` Offline Execution Wrapper — `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:51,60,64-66`; `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md:143,145`; `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md:62,69`
**Finding & Recommendation**:
`SYAG-MASTER-PLAN-FINAL.md:60,64-66` and `SYAG-IMPLEMENTATION-ROADMAP.md:62` place `$SCRATCH=/tmp/syag-m0-run` and all benchmark artifacts (`runner.py`, `$SCRATCH_VENV`, `$SCRATCH_RUNNER`, `main`, `branch`, `repos`, `wheelhouse`) under `/tmp`, and `SYAG-BENCHMARK-PROTOCOL.md:143` explicitly permits `/tmp/Syag-M0-<id>`. Yet `SYAG-BENCHMARK-PROTOCOL.md:145` executes:
`unshare --user --map-root-user --net --mount -- /bin/sh -c 'mount -t tmpfs tmpfs /run && mount -t tmpfs tmpfs /tmp && ip link set lo up && exec "$SCRATCH_VENV/bin/python" "$SCRATCH_RUNNER"'`
Mounting `tmpfs` onto `/tmp` inside the mount namespace immediately overmounts and hides `/tmp/syag-m0-*` (including `$SCRATCH_VENV` and `$SCRATCH_RUNNER`), causing `exec` to fail immediately with `No such file or directory`. In addition, the command does not isolate `/var/run` if `/var/run` is not a symlink to `/run`, and assumes unprivileged `--user --map-root-user` namespaces succeed even on Ubuntu 24.04+/WSL kernels where `kernel.apparmor_restrict_unprivileged_userns=1` denies unprivileged user namespaces.
**Recommendation**: Require `$SCRATCH` to reside outside `/tmp` and `/run` (e.g., `$HOME/syag-m0-<id>` on native Linux ext4, removing `/tmp/syag-m0-*` from all specs), OR bind-mount `$SCRATCH` onto an isolated mountpoint after mounting fresh `tmpfs` on `/tmp` and `/run`; handle non-symlink `/var/run`; and document explicit fallback/capability status (`BLOCKED` vs `NOT RUN/UNQUALIFIED`) when `userns` is kernel-restricted.

#### 2. Severity: Blocker
**Affected Scope**: `M6` Zero-Cost Commercial Architecture & Ed25519 Offline Lease — `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:24,45,88`; `D:\Syag-morize-evidence\docs\designs\SYAG-ZERO-COST-ARCHITECTURE.md:18-19,57-60`; `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md:115-116` (`ADR-010`); `D:\Syag-morize-evidence\docs\ZERO_COST.md:15-16,27,31-36`; `D:\Syag-morize-evidence\docs\designs\COMMERCIAL-BOUNDARY.md:8,16-20`
**Finding & Recommendation**:
1. **Self-Contradictory Ed25519 Issuance**: `SYAG-ZERO-COST-ARCHITECTURE.md:60` states that Polar's customer-portal validation API does not natively issue standalone offline cryptographic JWTs without validation, and proposes that `syag license activate` `(and an optional tiny stateless signing edge action/release keypair)` writes a 14-day Ed25519 lease (`~/.syag/license.lease.json`). Shipping a signing keypair in client/release artifacts violates `COMMERCIAL-BOUNDARY.md:16` (*"no private key in client"*) and makes leases forgeable; conversely, hosting a `"tiny stateless signing edge action"` introduces a maintainer-operated online signing service and single point of failure, violating `ZERO_COST.md:15-16` (*"Do not require a Syag-hosted API... account database"*), `ZERO_COST.md:34-36` (*"Do not make a... signing service... a release dependency until its complete cost and security model is verified"*), and `SYAG-ZERO-COST-ARCHITECTURE.md:18-19`, while exposing billable free-tier overages at `1,000,000` subscribers (`~2.14M` 14-day lease renewals/month, violating `COMMERCIAL-BOUNDARY.md:18`).
2. **Unverified Provider Claims Presented as Decided Facts**: `SYAG-MASTER-PLAN-FINAL.md:45`, `SYAG-ZERO-COST-ARCHITECTURE.md:57,59`, and `ADR-010` (`SYAG-TECHNICAL-DECISIONS.md:115`) assert Polar Saudi Stripe Connect Express payouts, 3 req/s rate limits, and file/repo fulfillment as settled architectural baseline despite `COMMERCIAL-BOUNDARY.md:20` explicitly leaving all of them as unmet Go/no-go items and `ZERO_COST.md:27` forbidding assuming provider eligibility, pricing, or contractual terms.
3. **Missing Expiry/Revocation/Clock-Rollback Rules**: `ZERO_COST.md:31-33` requires defining expiry, renewal, grace periods, refund handling, and failure behavior before implementation; none of the `M6` design sections specify clock-skew/rollback behavior or refund/chargeback lease revocation semantics.
**Recommendation**: Demote Polar.sh + Ed25519 lease in `SYAG-MASTER-PLAN-FINAL.md` and `ADR-010` to unverified candidate status gated on `COMMERCIAL-BOUNDARY.md:20` sandbox/written proof; prohibit any client-side private key or founder-hosted edge signing action (`COMMERCIAL-BOUNDARY.md` Choice B/C: either release-time offline signed entitlements delivered as static assets alongside Polar File Downloads or provider-managed binary/wheel downloads without client DRM); and define grace, clock-skew, and refund failure behavior explicitly.

#### 3. Severity: Blocker
**Affected Scope**: `M1a` & `M2a` Graph Bloat, Cold Query Latency, and FTS5 Design — `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:30,39,83,85`; `D:\Syag-morize-evidence\docs\designs\SYAG-ARCHITECTURE-FINAL.md:29-31,51-96,101-106,183`; `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md:19,45`; `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md:13,15,38,62` (`ADR-001`, `ADR-003`, `ADR-004`); `D:\Syag-morize-evidence\syag\cli.py:2299-2323`; `D:\Syag-morize-evidence\syag\security.py:32`
**Finding & Recommendation**:
1. **Unmet `< 50 ms` Cold Query Architecture**: `SYAG-IMPLEMENTATION-ROADMAP.md:19` requires `M2a` `cold query < 50 ms` on 100k files (`ADR-001` line `38` promises `sub-20 ms`). Currently, `syag/cli.py:2299-2323` calls `read_graph_json(gp)` + `json_graph.node_link_graph(...)` (parsing full JSON + constructing NetworkX in RAM) before running retrieval. Moreover, `SYAG-ARCHITECTURE-FINAL.md:29-30` shows `GraphTruth --> Compiler` alongside `SqliteIdx --> Compiler`, and `SYAG-ARCHITECTURE-FINAL.md:183` / `SYAG-IMPLEMENTATION-ROADMAP.md:45` key freshness to `meta.graph_sha256 != sha256(graph.json)`. Hashing a 100k-file `graph.json` or loading it into NetworkX on every cold CLI query exceeds `< 50 ms` on cold disk cache and consumes unnecessary RSS. Furthermore, FTS5 `MATCH` queries using `unicode61 tokenchars "_."` (`SYAG-ARCHITECTURE-FINAL.md:105`) will throw `sqlite3.OperationalError` on unescaped CLI tokens containing `::`, `-`, `/`, `*`, or boolean keywords (`NOT`, `AND`, `OR`, `NEAR`) unless explicitly quoted/escaped.
2. **`512 MiB` Cap Blowout in `M1a` Before `M2a` Exists**: `M1a` (`SYAG-ARCHITECTURE-FINAL.md:51-96`) injects `span_utf8`, `target_span_utf8`, 64-byte `source_sha256`, `symbol_uri`, `scip_symbol`, `local_alias`, `directed_pair`, and `also_seen[]` arrays on nodes and links inside `graph.json` before `index.sqlite` (`M2a`) exists, while `ADR-003` (`SYAG-TECHNICAL-DECISIONS.md:15`) only spills to `index.sqlite` as a post-failure reversal trigger after exceeding `500 MiB`. Note `syag/security.py:32` hard-caps `_MAX_GRAPH_FILE_BYTES = 512 * 1024 * 1024` (512 MiB). Repeating 64-char `source_sha256` per node/link multiplies JSON footprint needlessly when `manifest.json` or a single file-level `file_hashes` map suffices.
**Recommendation**:
- Store `source_sha256` once per file (e.g., top-level `file_hashes` in `graph.json` or `manifest.json` + SQLite `files` table) rather than duplicating 64-byte digests across every node and edge.
- Specify explicitly in `M2a` that `syag query` / `compile_context` read ONLY `index.sqlite` (zero `read_graph_json` / NetworkX construction), gate fast freshness with `(st_mtime_ns, st_size)` metadata in `meta` before falling back to full `sha256(graph.json)` on mismatch or `sync_fts_index`, store community/learning attributes in SQLite, and specify exact FTS5 query escaping.

#### 4. Severity: Blocker
**Affected Scope**: `M3` Project Memory Approval Privilege Boundary — `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md:82` (`ADR-006`); `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:43,52`; `D:\Syag-morize-evidence\docs\designs\SYAG-AGENT-INTEGRATION-PLAN.md:51`; `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md:51`
**Finding & Recommendation**:
`SYAG-MASTER-PLAN-FINAL.md:43` calls for a *"human `approve` gate"* and line `52` states untrusted repository comments/docs *"cannot self-promote to normative memory"*, and `SYAG-AGENT-INTEGRATION-PLAN.md:51` claims Syag *"Never silently promotes unapproved text inside code comments or issues into `NORMATIVE` memory."* However, `ADR-006` (`SYAG-TECHNICAL-DECISIONS.md:82`) explicitly allows agent-executed promotion: *"only an explicit human/agent approval command (`syag memory approve <id>`) promotes an assertion to `NORMATIVE`"*, and `SYAG-IMPLEMENTATION-ROADMAP.md:51` implements `syag memory approve <assertion_id> [--supersedes <old_id>] [--by <actor>]` as an unauthenticated CLI subcommand. An indirect prompt injection (`TH-1`) inside a hostile repo comment can coerce a shell-enabled coding agent into running `syag memory propose` followed by `syag memory approve --by agent`, permanently elevating poisoned instructions into `NORMATIVE` memory.
**Recommendation**: Remove `"/agent"` from `ADR-006:82`; require interactive human TTY confirmation or out-of-band human sign-off for `syag memory approve` (never exposed as an MCP tool or agent-callable auto-promotion flag), and restrict non-human actors strictly to `CANDIDATE` assertions.

#### 5. Severity: Blocker
**Affected Scope**: `feature-spec-standard.md` Compliance — `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:10-55` vs `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\resources\document_standards\feature-spec-standard.md:13-39`
**Finding & Recommendation**:
Auditing `SYAG-MASTER-PLAN-FINAL.md:10-55` against `feature-spec-standard.md`:
1. **Missing `Goals & Non-Goals` (`feature-spec-standard.md:34`)**: `## Feature Design` (lines 10–55) has `1. Problem, Vision & Success Criteria`, `2. Core Architectural Choices & Rejected Alternatives`, and `3. Security, Privacy & Open-Source Invariants`, but lacks any explicit `Goals & Non-Goals` section defining out-of-scope boundaries (e.g., no hosted control plane, no kernel sandbox execution of untrusted code, no implicit cross-repo context mixing, no replacement of host compilers).
2. **Incomplete `Risks & Limits` / `Risks & Mitigations` (`feature-spec-standard.md:25-27,38`)**: Lines 48–52 address security invariants only; `## Feature Design` omits scalability limits, failure-mode mitigations (`SYAG-ARCHITECTURE-FINAL.md:177-185`), external `scip-*` / `[docs-heavy]` operational risks, and `graph.json` size ceiling risks before `M2a`.
3. **Incomplete `Alternatives Considered` Matrix (`SYAG-MASTER-PLAN-FINAL.md:35-46`)**: Line 35 asserts *"Every foundational choice is recorded cleanly in SYAG-TECHNICAL-DECISIONS.md (`ADR-001`–`ADR-012`)"*, yet the Section 2 table lists only 8 ADRs (`ADR-001, ADR-002, ADR-004, ADR-005, ADR-006, ADR-007, ADR-010, ADR-011`) and silently omits `ADR-003` (symbol identity), `ADR-008` (agent host MCP integration), `ADR-009` (security/workspace boundary), and `ADR-012` (phased delivery/CI gate).
**Recommendation**: Add explicit `Goals & Non-Goals` and `Risks, Failure Modes & Scalability Limits` subsections within `SYAG-MASTER-PLAN-FINAL.md` lines 10–55, and include all 12 ADRs (`ADR-001`–`ADR-012`) in the Section 2 summary matrix.

---

### Majors

#### 6. Severity: Major
**Affected Scope**: Ambiguous `M0` Branch Snapshot Target — `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:65`; `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md:12`; `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md:16,63`
**Finding & Recommendation**:
`SYAG-MASTER-PLAN-FINAL.md:65` writes `Evidence-display branch (2c38fc3dd11c923f533ac64f477b8fad5d645f5d + current branch HEAD) -> /tmp/syag-m0-<id>/branch` — two commits cannot both populate one directory. `SYAG-BENCHMARK-PROTOCOL.md:12` uses `"or"` (`2c38fc3... (or current frozen branch HEAD ...)`), while `SYAG-IMPLEMENTATION-ROADMAP.md:63` exports `"current frozen branch HEAD"`.
**Recommendation**: Pin a single unambiguous frozen branch commit (`7b55a9db480ef061d070193f9188057aafe014d4` or exact `git rev-parse HEAD`) for `<scratch>/branch` and remove the `"A + B"` notation.

#### 7. Severity: Major
**Affected Scope**: Unsettled `L01` Code Template & Undefined 10->30 Query Expansion — `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md:83-90`; `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:77`; `D:\Syag-morize-evidence\syag\serve.py:322,340-344,784-800`
**Finding & Recommendation**:
1. `SYAG-BENCHMARK-PROTOCOL.md:84` leaves two contradictory naming schemas side-by-side (`def fn_{hash8(i)}()` vs `"OR even better: name function fn{hash8(i)}()"`), leaves `{caller_expr}` undefined for `i=0` / even `i` vs odd `i`, and omits exact cross-module import statements and `pkg_{i // 1000:03d}/__init__.py` layout. Note `syag/serve.py:322,340-344` splits tokens on `_` (`re.findall(r"[^\W_]+", ...)`) and `_is_searchable` drops 2-letter English words (`"fn"`), so only `fn{hash8(i)}` guarantees a single atomic searchable token.
2. `SYAG-BENCHMARK-PROTOCOL.md:85` samples `10` indices `j=0..9` (`i = floor(j * (N - 1) / 9)`) and expands them `"deterministically to 30 queries (q_{0..29}, shuffled via random.Random(42).shuffle(queries))"` without specifying the expansion rule! Repeating 10 bare names 3x hits `_idf_cache` and `set_cache` (`serve.py:784-800`) on 20/30 queries, artificially skewing warm `p95`, whereas prose query templates trigger stopword filtering (`serve.py:373-403`) and context filter inference (`serve.py:2115`).
**Recommendation**: Lock exact Python file generation (`__init__.py` presence, exact `import` form, `return 1` vs `return fn{hash8(i-1)}()`), standardize strictly on `fn{hash8(i)}`, and generate 30 distinct sampled target queries (`j = 0..29`) or explicitly define the 3 templates per target.

#### 8. Severity: Major
**Affected Scope**: Retrieval `Tier L` Parser Regex Gaps, Vacuous `citation_precision`, and Non-Deterministic Question/Cluster Rules — `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md:111-118,136,162`; `D:\Syag-morize-evidence\syag\serve.py:1751-1758`
**Finding & Recommendation**:
1. **`citation_precision` Metric Insensitivity (`SYAG-BENCHMARK-PROTOCOL.md:117`)**: Checking only whether `file` exists in current checkout and `1 <= int(line) <= total_lines(file)` scores `~1.0` even when `query_graph` cites irrelevant or wrong functions on a static frozen checkout (`M0` has zero deleted files), rendering the `>= 0.98` grounding gate blind to incorrect symbol citations.
2. **`NODE`/`EDGE` Regex Brittleness (`113-115`)**: `^NODE\s+(?P<label>.+?)\s+\[src=(?P<file>[^\s\]]+)\s+loc=L(?P<line>\d+)` (`serve.py:1751-1758`) fails when `source_location` is empty (`loc= ` for external/file-level nodes) or paths contain spaces (`[^\s\]]+`), and ignores the already-captured `<label>` when disambiguating multiple non-file symbols on the same line.
3. **Question Generation & Multi-File Clustering (`136,162`)**: Line `136` implies AST identifier enumeration + `random.Random(42).sample(...)` generates `40+ held-out questions`, which can only sample symbol occurrences (`reference_cases[]`), not natural-language prompts or `negative_scope_ids[]`. Line `162` resamples `file_clusters_in_repo` for retrieval bootstrap without specifying which single `source_file` cluster owns a multi-file `questions[]` item.
**Recommendation**: Restrict AST enumeration to `reference_cases[]`; define exact deterministic prompt templates or dual-authored `questions[]` with an explicit `primary_cluster_file` field; add target-declaration/subgraph verification to `citation_precision`; and disambiguate `(file, L<line>)` using `label` while logging `loc=` (empty) nodes distinctly.

#### 9. Severity: Major
**Affected Scope**: `S01` Rationale Prefix List & Node-vs-Field Mismatch — `D:\Syag-morize-evidence\docs\designs\SYAG-SECURITY-AND-PRIVACY.md:44-46`; `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md:79-80`; `D:\Syag-morize-evidence\syag\extract.py:1987,2124-2143,2758-2815`; `D:\Syag-morize-evidence\syag\security.py:451-462`
**Finding & Recommendation**:
`SYAG-SECURITY-AND-PRIVACY.md:45` states current `syag/extract.py` recognizes `NOTE:`, `IMPORTANT:`, `WARNING:`, `WHY:`, `HACK:`, `FIXME:`, `SAFETY:`, `INVARIANT:`, `RATIONALE:` into a node `rationale` field. In reality:
1. `_RATIONALE_PREFIXES` (`syag/extract.py:1987`) and `_JS_RATIONALE_PREFIXES` (`syag/extract.py:2758-2763`) include ONLY `NOTE:`, `IMPORTANT:`, `HACK:`, `WHY:`, `RATIONALE:`, `TODO:`, `FIXME:` — `WARNING:`, `SAFETY:`, and `INVARIANT:` do NOT exist (`TODO:` was omitted).
2. `_add_rationale` (`syag/extract.py:2124-2143, 2796-2815`) emits a separate node with `"file_type": "rationale"` and edge `"relation": "rationale_for"`, not a `rationale` property on the function node.
3. `sanitize_label` (`syag/security.py:451-462`) only strips control chars and truncates to `_MAX_LABEL_LEN`; neither prompt-delimiter escaping nor `untrusted_repo_text: true` (`SYAG-SECURITY-AND-PRIVACY.md:46`) exists prior to `M2b`.
**Recommendation**: Correct `SYAG-SECURITY-AND-PRIVACY.md:45` and `SYAG-BENCHMARK-PROTOCOL.md:80` to match actual `extract.py` behavior (`file_type="rationale"` node `label`, actual prefix list), and explicitly scope prompt-delimiter escaping + `untrusted_repo_text: true` as `M2b` additions.

#### 10. Severity: Major
**Affected Scope**: Unsubstantiated `os.fsync()` Power-Loss & `global_graph.py` Locking Claims — `D:\Syag-morize-evidence\docs\designs\SYAG-ARCHITECTURE-FINAL.md:181`; `D:\Syag-morize-evidence\docs\designs\SYAG-SECURITY-AND-PRIVACY.md:28`; `D:\Syag-morize-evidence\syag\paths.py:123-204`
**Finding & Recommendation**:
Both `SYAG-ARCHITECTURE-FINAL.md:181` and `SYAG-SECURITY-AND-PRIVACY.md:28` claim `paths.py:write_text_atomic` and `paths.py:write_json_atomic` call `flush() + os.fsync() + os.replace()`, guaranteeing crash consistency. However, `syag/paths.py:201-203` explicitly warns: *"This is NOT a power-loss durability guarantee: there is no fsync (matching the rest of the codebase)"*, and on Windows `WinError 5/32/17`, `os_replace_with_fallback` (`syag/paths.py:123-193`) falls back to multi-step backup-rename + rename (non-atomic window between renames).
**Recommendation**: Align `SYAG-ARCHITECTURE-FINAL.md:181` and `SYAG-SECURITY-AND-PRIVACY.md:28` with actual `paths.py` semantics (process-kill safety without `fsync` power-loss durability; Windows fallback caveat), or schedule `fsync()` durability hardening explicitly in `M2a`/`M3`.

#### 11. Severity: Major
**Affected Scope**: Incomplete `M1a` `build.py` Undirected Collapse Fix & Missing `M1b` AST<->SCIP Node Reconciliation — `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:75,83-84`; `D:\Syag-morize-evidence\docs\designs\SYAG-ARCHITECTURE-FINAL.md:67-96,173`; `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md:37,39-42`; `D:\Syag-morize-evidence\syag\build.py:268,2336,2484-2536`; `D:\Syag-morize-evidence\syag\scip_ingest.py:330-345`
**Finding & Recommendation**:
1. **`build.py` Collapses Beyond `local_alias`**: Targeting only `syag/build.py:2336` (`local_alias`) leaves two structural blockers untouched in `syag/build.py`: `_EVIDENCE_KEYS` (`build.py:268`) contains only `("confidence", "confidence_score", "source_file", "source_location")` (dropping `relation`, `span_utf8`, `target_span_utf8`, `local_alias` from `also_seen`), and `build.py:2484-2536` drops `_GENERIC_RELATIONS` (`references`, `uses`, `mentions`) without folding when a specific relation exists, AND pops `also_seen` (`line 2533-2535`) when a specific relation overwrites a generic one — dropping `references` on pairs like `P01.ref`, `P02.local`, `P02.external`, `T01.use`, `U01.use`.
2. **Undefined AST<->SCIP Identity Join (`M1b`)**: `syag/scip_ingest.py:330-344` generates `scip_{suffix}_{sha1[:12]}` IDs incompatible with AST node IDs, and `M1b` (`SYAG-ARCHITECTURE-FINAL.md:173`, `SYAG-IMPLEMENTATION-ROADMAP.md:39-42`) defines no canonical reconciliation rule (`(normalized_relpath, span_utf8)` overlap or symbol URI merge) to prevent duplicate nodes per symbol in mixed AST+SCIP graphs.
**Recommendation**: Add `build.py:268` and `build.py:2484-2536` cross-relation `evidence_records` / `also_seen` preservation to `M1a`, and define the exact deterministic AST-to-SCIP node merge/dedup contract in `M1b`.

#### 12. Severity: Major
**Affected Scope**: `M5` Host Matrix, Flag/Subcommand Mismatches, and Unchecked `gh` Egress in MCP Server — `D:\Syag-morize-evidence\docs\designs\SYAG-AGENT-INTEGRATION-PLAN.md:12,20-28,60-63`; `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:23,31,88`; `D:\Syag-morize-evidence\syag\install.py:1267-1280,1543-1638,2116-2152,2767-2933,3053-3085`; `D:\Syag-morize-evidence\syag\__main__.py:870-1110`; `D:\Syag-morize-evidence\syag\serve.py:3880-3971`; `D:\Syag-morize-evidence\syag\prs.py:141-175`; `D:\Syag-morize-evidence\pyproject.toml:150-151`; `D:\Syag-morize-evidence\scripts\verify_agent_host_contract.py:1-6`
**Finding & Recommendation**:
1. **Verified Baseline Misrepresentations**: Current Syag has NO `syag serve` or `syag mcp` CLI subcommand (`__main__.py:870-1110`; MCP runs via `syag-mcp` -> `syag.serve:_main` per `pyproject.toml:151`). In `syag/install.py`: `antigravity` (`1543-1562`) prints manual `mcp_config.json` instructions rather than editing `~/.gemini/antigravity/mcp_config.json`; `cursor` (`1624-1638`) writes only `.cursor/rules/syag.mdc` (no `.cursor/mcp.json`); `codex` (`2116-2136`) writes `AGENTS.md` + `.codex/hooks.json` (no `~/.codex/config.toml`); `gemini` (`1267-1280`) writes `GEMINI.md` + `BeforeTool` hook (no `mcpServers.syag`); `install.py` uses `uninstall` across 22+ platforms (no `--remove` flag exists, `2767-3085`); and `scripts/verify_agent_host_contract.py:1-6` covers only `gemini` and `droid` (2 hosts, not 7).
2. **Offline `serve` Violation via Live `gh` Calls**: `SYAG-MASTER-PLAN-FINAL.md:31` claims `serve` operates *"completely offline with `SYAG_BACKEND=none`"*, yet `serve.py:3880-3971` exposes `list_prs`, `get_pr_impact`, and `triage_prs`, which spawn `subprocess.run(["gh", ...])` (`prs.py:149`) with no offline-mode gate.
**Recommendation**: Reclassify `syag serve` alias, automated MCP JSON/TOML patchers, `--remove` (or `uninstall`), and 7-host harness expansion explicitly as unbuilt `M5` work rather than existing baseline behavior; guard PR MCP tools behind an explicit offline check (`SYAG_OFFLINE=1` / unauthenticated refusal) so offline MCP certification never triggers unexpected `gh` subprocesses.

#### 13. Severity: Major
**Affected Scope**: `M4a` Multi-Repo Global Graph Leakage & Unsynchronized Writes — `D:\Syag-morize-evidence\syag\global_graph.py:96-189`; `D:\Syag-morize-evidence\docs\designs\SYAG-SECURITY-AND-PRIVACY.md:20`; `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md:107` (`ADR-009`); `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md:23`
**Finding & Recommendation**:
In `syag/global_graph.py:144-180`, external-library nodes (`not d.get("source_file")`) from distinct repos are deduplicated globally by `label`, dropping per-repo attribution on merged external nodes, `link_cross_repo_member_calls(G)` (`line 179`) builds cross-repo links directly into the shared graph, and `~/.syag/global-graph.json` + manifest writes run without a cross-process file lock.
**Recommendation**: Add explicit `M4a` deliverables requiring advisory locking on `~/.syag/global-graph.json`, preserving `repo_tags[]` on merged external nodes, and enforcing `--repos` provenance filtering at query/compiler time.

---

### Nits

#### 14. Severity: Nit
**Affected Scope**: Token Budget Formula Drift (`_subgraph_to_text` vs `ContextPackV1`) — `D:\Syag-morize-evidence\syag\serve.py:1621,1629` vs `D:\Syag-morize-evidence\docs\designs\SYAG-ARCHITECTURE-FINAL.md:116-122,157`; `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md:72`
**Finding & Recommendation**:
`serve.py:1621,1629` enforces `char_budget = token_budget * 3` (3 chars/token), whereas `M2b` `ContextPackV1` uses `approx_char4` (`len(text) // 4`), creating a ~25–33% character budget divergence between legacy text queries and structured packs; `overhead_tokens: 64` in `SYAG-ARCHITECTURE-FINAL.md:121` is also unexplained (fixed constant vs computed envelope overhead). Document the exact formula reconciliation and whether `overhead_tokens` is fixed or measured.

#### 15. Severity: Nit
**Affected Scope**: `E01` Assertion Phrasing & `stdout`/`stderr` Ambiguity Stream — `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md:64-65`; `D:\Syag-morize-evidence\syag\cli.py:2936`
**Finding & Recommendation**:
Line `64` runs `--evidence` and states *"and match non-`--evidence` output verbatim when invoked without `--evidence`"*, which reads ambiguously between main-vs-branch non-`--evidence` parity and `--evidence` output; also `syag/cli.py:2936` prints ambiguity refusals to `stdout` (`print(refusal)`), not `stderr`. Clarify line `64` to compare `explain ...` (without `--evidence`) on branch vs main and check `stdout` for `EXIT_AMBIGUOUS`.

#### 16. Severity: Nit
**Affected Scope**: `--no-cluster` `"edges"` Key Serialization, Un-clustered `build_from_json` Gap, Markdown Escaping, & `protobuf` Placement — `D:\Syag-morize-evidence\syag\cli.py:6061-6065`; `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md:88`; `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md:18`; `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md:31`; `D:\Syag-morize-evidence\pyproject.toml:14-55`
**Finding & Recommendation**:
1. `syag extract --no-cluster` (`cli.py:6061-6065`) writes `"edges"` rather than `"links"` (`SYAG-BENCHMARK-PROTOCOL.md` should note normalizing `"edges"|"links"` when scoring `--no-cluster` `L01` graphs, and clarify that `--no-cluster` also skips `build_from_json`, not merely Leiden/Louvain).
2. `SYAG-IMPLEMENTATION-ROADMAP.md:18` leaves `protobuf>=5.29,<7` undecided (`"optional or base if tiny"`); lock its placement (optional `[scip]` vs base) against `ADR-007` wheel/import budgets and `C01` wheelhouse creation.
3. Replace escaped `\$0.00` (`SYAG-MASTER-PLAN-FINAL.md:31`, `SYAG-ZERO-COST-ARCHITECTURE.md:11,17,39-41`) with `$0.00` for clean Markdown rendering.

### Files Read by `4f1ded73` (47 Files)
1. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\resources\document_standards\feature-spec-standard.md`: lines `1-39`
2. `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md`: lines `1-88`
3. `D:\Syag-morize-evidence\docs\ZERO_COST.md`: lines `1-45`
4. `D:\Syag-morize-evidence\docs\designs\COMMERCIAL-BOUNDARY.md`: lines `1-20`
5. `D:\Syag-morize-evidence\docs\designs\SYAG-ARCHITECTURE-FINAL.md`: lines `1-185`
6. `D:\Syag-morize-evidence\docs\designs\SYAG-SOURCE-ACQUISITION-FINAL.md`: lines `1-139`
7. `D:\Syag-morize-evidence\docs\designs\SYAG-BENCHMARK-PROTOCOL.md`: lines `1-171`
8. `D:\Syag-morize-evidence\docs\designs\SYAG-IMPLEMENTATION-ROADMAP.md`: lines `1-75`
9. `D:\Syag-morize-evidence\docs\designs\SYAG-TECHNICAL-DECISIONS.md`: lines `1-129`
10. `D:\Syag-morize-evidence\docs\designs\SYAG-AGENT-INTEGRATION-PLAN.md`: lines `1-63`
11. `D:\Syag-morize-evidence\docs\designs\SYAG-SECURITY-AND-PRIVACY.md`: lines `1-76`
12. `D:\Syag-morize-evidence\docs\designs\SYAG-ZERO-COST-ARCHITECTURE.md`: lines `1-70`
13. `D:\Syag-morize-evidence\docs\designs\egm-v3-d607f7f-antigravity-recheck.md`: lines `1-610`
14. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md`: lines `1-52`
15. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md`: lines `1-64`
16. `D:\Syag-morize-evidence\docs\designs\SOURCE-CANDIDATES.md`: lines `1-27`
17. `D:\Syag-morize-evidence\docs\designs\SOURCE-REVISION-SCREEN.md`: lines `1-29`
18. `D:\Syag-morize-evidence\docs\qualification\agent-host-contracts.md`: lines `1-46`
19. `D:\Syag-morize-evidence\docs\qualification\final-qualification.md`: lines `1-38`
20. `D:\Syag-morize-evidence\ARCHITECTURE.md`: lines `1-629`
21. `D:\Syag-morize-evidence\pyproject.toml`: lines `1-222`
22. `D:\Syag-morize-evidence\NOTICE`: lines `1-16`
23. `D:\Syag-morize-evidence\LICENSE-MIT`: lines `1-21`
24. `D:\Syag-morize-evidence\scripts\verify_agent_host_contract.py`: lines `1-244`
25. `D:\Syag-morize-evidence\tests\conftest.py`: lines `1-128`
26. `D:\Syag-morize-evidence\tests\test_wheel_packaging.py`: lines `1-99`
27. `D:\Syag-morize-evidence\tests\test_architecture_doc.py`: lines `1-87`
28. `D:\Syag-morize-evidence\syag\__main__.py`: lines `1-1129`
29. `D:\Syag-morize-evidence\syag\cli.py`: lines `1-3120`, `3220-3419`, `3560-6556`
30. `D:\Syag-morize-evidence\syag\serve.py`: lines `1-2200`, `2550-3100`, `3350-4149`, `4200-4434`
31. `D:\Syag-morize-evidence\syag\build.py`: lines `1-800`, `1600-2600`, `3500-3717`
32. `D:\Syag-morize-evidence\syag\extract.py`: lines `1600-1650`, `1870-2700`, `2750-2849`
33. `D:\Syag-morize-evidence\syag\extractors\engine.py`: lines `1-800`, `12900-13100`
34. `D:\Syag-morize-evidence\syag\extractors\resolution.py`: lines `4000-4150`
35. `D:\Syag-morize-evidence\syag\evidence.py`: lines `1-39`
36. `D:\Syag-morize-evidence\syag\paths.py`: lines `1-800`
37. `D:\Syag-morize-evidence\syag\security.py`: lines `1-518`
38. `D:\Syag-morize-evidence\syag\scip_ingest.py`: lines `1-363`
39. `D:\Syag-morize-evidence\syag\global_graph.py`: lines `1-218`
40. `D:\Syag-morize-evidence\syag\install.py`: lines `1-250`, `750-3085`
41. `D:\Syag-morize-evidence\syag\prs.py`: lines `1-200`
42. `D:\Syag-morize-evidence\syag\reflect.py`: lines `1-200`
43. `D:\Syag-morize-evidence\syag\ingest.py`: lines `1-405`
44. `D:\Syag-morize-evidence\syag\watch.py`: lines `780-860`, `3870-4100`
45. `D:\Syag-morize-evidence\syag\detect.py`: lines `3150-3400`
46. `D:\Syag-morize-evidence\syag\hooks.py`: lines `1-200`
47. `D:\Syag-morize-evidence\syag\llm.py`: lines `1-1000`, `2500-3100`

---

## Verbatim Report B — `egm-structural` (`ec4b5a98-6120-47cd-9d1c-cd11aa394bd1`)

# Stage 7 Structural Review (`Mode: REVIEW`) — `SYAG-MASTER-PLAN-FINAL.md` & Companion Package

**Audited Commit**: `7b55a9db480ef061d070193f9188057aafe014d4` (`D:\Syag-morize-evidence`, branch `feat/morize-graph-evidence`)
**Target Standard**: [feature-spec-standard.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/resources/document_standards/feature-spec-standard.md#L1-L39)
**Primary Target**: [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L1-L88) (`FeatureRange`: lines 10–55; `DetailedRange`: lines 56–88)
**Overall Structural Verdict**: **REVISIONS REQUIRED** (`2 Blocker`, `6 Major`, `3 Nit`)

### 1. Structural Layout & Heading Hierarchy Audit

- [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L1-L88): Strict `H1 -> H2 -> H3 -> H4` nesting with zero skipped heading levels:
  - `#` (`L1`) -> `## Feature Design` (`L10`) -> `### 1.` (`L12`) -> `#### Core Terms` (`L18`), `#### Quantitative Acceptance Targets` (`L27`) -> `### 2.` (`L33`) -> `### 3.` (`L48`) -> `## Detailed Implementation Plan` (`L56`) -> `### 4.` (`L58`) -> `#### 4.1` (`L62`), `#### 4.2` (`L73`) -> `### 5.` (`L80`).
- **Companion Spec Heading Trees**: All 8 `SYAG-*.md` files maintain valid non-skipping `H1`–`H4` nesting, except minor section-numbering asymmetries noted in Findings `M-2` and `N-3`.
- **Internal Markdown Link Targets**: Every relative link across `SYAG-MASTER-PLAN-FINAL.md` and the 8 companion deliverables resolves to an existing file (`SYAG-*.md`, `../ZERO_COST.md`, `COMMERCIAL-BOUNDARY.md`, `egm-v3-d607f7f-antigravity-recheck.md`), though one section anchor (`§3.2` in `SYAG-SECURITY-AND-PRIVACY.md:62`) points to the wrong section (`§2.3`), one companion reference points to superseded V3 draft `SYAG-M0-REPRODUCIBILITY.md` (`L52`), and three companion specs (`SYAG-ARCHITECTURE-FINAL.md`, `SYAG-AGENT-INTEGRATION-PLAN.md`, `SYAG-ZERO-COST-ARCHITECTURE.md`) are never linked inside the body of `SYAG-MASTER-PLAN-FINAL.md` (`L10-L88`).

### 2. Findings

#### Finding B-1
1. **Severity**: Blocker
2. **Affected Scope**:
   - [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L10-L55) (`## Feature Design`), [L6](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L6), [L37-L46](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L37-L46), [L48-L53](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L48-L53)
   - Standard: [feature-spec-standard.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/resources/document_standards/feature-spec-standard.md#L6-L39)
3. **Discrepancy Description & Rationale**:
   `SYAG-MASTER-PLAN-FINAL.md` (`## Feature Design`) fails standalone structural compliance against `feature-spec-standard.md` on four required dimensions:
   - **Missing Proposed Architecture (`feature-spec-standard.md:35-36`)**: Lines 10–55 contain no component layout, data flow, or ecosystem integration diagram/narrative. Worse, `[SYAG-ARCHITECTURE-FINAL.md](SYAG-ARCHITECTURE-FINAL.md)`, `[SYAG-AGENT-INTEGRATION-PLAN.md](SYAG-AGENT-INTEGRATION-PLAN.md)`, and `[SYAG-ZERO-COST-ARCHITECTURE.md](SYAG-ZERO-COST-ARCHITECTURE.md)` appear **only** in line 6 metadata and are completely unlinked inside lines 10–88 (`§1`–`§5`).
   - **Missing Goals & Non-Goals Delineation (`feature-spec-standard.md:34`)**: Unlike `SYAG-MASTER-PLAN-V3.md:10`, `## Feature Design` (`L12-31`) lacks an explicit Non-Goals boundary stating what `Syag 2.0` and `M0` deliberately exclude (no core rewrite, no mandatory hosted infrastructure/accounts/telemetry, no cross-OS certification from Linux-only checks, no `M1a`–`M7` implementation under `M0`), scattering those exclusions across `L16`, `L45`, `L60`, and companion specs.
   - **The Alternatives Rule Inline Failure (`feature-spec-standard.md:13-21`)**: `SYAG-MASTER-PLAN-FINAL.md` `§2` (`L37-46`) delegates to `SYAG-TECHNICAL-DECISIONS.md` and `SYAG-SOURCE-ACQUISITION-FINAL.md`, while most cells in `Alternatives Rejected / Deferred` list bare names without documented technical/cost/scalability rejection rationales inline—e.g., `L39` (`LadybugDB/Kuzu`, `bm25s`, `Neo4j (graphiti)`), `L40` (`JVM joern`), `L41` (`qdrant-client`, `mem0`, `Zoekt Go shard server`), `L42` (`_subgraph_to_text`), `L43` (`PolyForm gitnexus` without citing noncommercial license incompatibility), `L44` (`PyTorch/Docling weights`), `L45` (`Self-hosted license auth servers`), `L46` (`Ad-hoc N_repo=1 selection`).
   - **Incomplete Risks & Limits (`feature-spec-standard.md:23-27`)**: `§3` (`L48-53`) addresses OS capability matrices, network egress denial, and input size caps, but omits operational/concurrency failure modes (atomic write interruption, `update` vs `serve` lock contention, stale derived `index.sqlite` / `graph.json` SHA-256 desynchronization, graceful optional-extra degradation) and explicit scalability bounds (200k-node trigram dict memory/latency, single-process NetworkX ceiling), which reside exclusively in unlinked [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L177-L185).

#### Finding B-2
1. **Severity**: Blocker
2. **Affected Scope**:
   - [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L67-L97), [L108-L157](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L108-L157), [L160-L170](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L160-L170)
   - [SYAG-TECHNICAL-DECISIONS.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L45), [L71](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L71), [L81-L83](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L81-L83)
   - [SYAG-AGENT-INTEGRATION-PLAN.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-AGENT-INTEGRATION-PLAN.md#L46-L50)
   - [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L37), [L46](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L46), [L50-L53](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L50-L53)
   - [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L68-L71) & [SYAG-BENCHMARK-PROTOCOL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L12), [L160](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L160), [L168-L171](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L168-L171)
3. **Discrepancy Description & Rationale**:
   Authoritative data schemas, receipt section contracts, and SQL enums conflict directly across companion specifications:
   1. **`graph.json` Link Provenance Schema (`M1a`)**: `SYAG-ARCHITECTURE-FINAL.md:68` mandates an `"evidence_records"` array alongside `"also_seen"`, yet the JSON schema snippet immediately below (`L70-95`) has **no `"evidence_records"` key** and sets `"relation": "reference"` (singular) in `also_seen[0]` (`L86`), contradicting `L97` and `syag/build.py:247` (`"references"` plural). Meanwhile `SYAG-IMPLEMENTATION-ROADMAP.md:37` serializes only `"also_seen"` + edge attributes (no `"evidence_records"`), and `ADR-002` (`SYAG-TECHNICAL-DECISIONS.md:45`) names `"src_span"` inside `"evidence"` records.
   2. **`ContextPackV1` Envelope (`M2b`)**: `SYAG-ARCHITECTURE-FINAL.md:116-155` defines `evidence_items[]` with **`classification` + `score`** (plus `rank`, `kind`, `untrusted_repo_text`, `supporting_edges`), `token_accounting.overhead_tokens`, and `omitted_summary.budget_truncated_count` + `deduplicated_span_count`. `ADR-005` (`SYAG-TECHNICAL-DECISIONS.md:71`) instead specifies **`confidence`**, omits `overhead_tokens`/`rank`/`kind`/`untrusted_repo_text`/`supporting_edges`/`deduplicated_span_count`, and renames `budget_truncated_count` to **`truncated_count`**. `SYAG-AGENT-INTEGRATION-PLAN.md:47-48` also expects `confidence` and adds a `mode` parameter (`"hybrid"` / `"bfs"`), while `SYAG-IMPLEMENTATION-ROADMAP.md:46` defines `compile_context_pack(..., depth=2, ..., read_only=True)` without `mode`.
   3. **`memory.sqlite` DDL & State Enum (`M3`)**: `SYAG-ARCHITECTURE-FINAL.md:162` constrains `assertions.state` via `CHECK(state IN ('CANDIDATE','NORMATIVE','NEEDS_REVALIDATION','SUPERSEDED','QUARANTINED'))`, whereas `SYAG-TECHNICAL-DECISIONS.md:83` specifies transitioning to `"NEEDS_REVALIDATION (or STALE)"`—`'STALE'` is illegal under the SQL `CHECK` constraint. `SYAG-ARCHITECTURE-FINAL.md:163` defines integer columns `span_start INT, span_end INT`, whereas `SYAG-TECHNICAL-DECISIONS.md:81` specifies `span_utf8`; `SYAG-ARCHITECTURE-FINAL.md:41` lists CLI command `memory query` which is absent from `SYAG-IMPLEMENTATION-ROADMAP.md:50-53`; and `SYAG-ARCHITECTURE-FINAL.md:170` requires `--purge-hard` on `forget` whereas `SYAG-IMPLEMENTATION-ROADMAP.md:53` & `ADR-006:83` omit it.
   4. **`M0` Qualification Receipt Schemas (`v3-m0-*.md` & `v3-m0-baseline.json`)**:
      - `SYAG-MASTER-PLAN-FINAL.md:70-71` vs `SYAG-BENCHMARK-PROTOCOL.md:170-171` give conflicting exact `##` heading names for `v3-m0-source-intake.md` (`Composite/Transitive Audit` / `Sign-Off` vs `Composite & Transitive License Audit` / `Audit Sign-Off`) and all 3 `##` subsections of `v3-m0-decision.md` (`Selected Next Phase` / `Triggering Evidence` / `Unresolved Deferrals` vs `Selected Next Phase (Single Choice or NONE)` / `Triggering Evidence & Threshold Comparison` / `Unresolved / Out-of-Scope Deferrals`).
      - Inside `SYAG-BENCHMARK-PROTOCOL.md`, `L12` names receipt field `engine_sha` whereas `L169` specifies `engine_sha_main` and `engine_sha_branch`; `L160` (`Class P`) uses `pack_time > 2.0 s` whereas `L169` places `pack_p95_ms` inside `scale_l01{}` (before `M2b` `ContextPackV1` exists).

#### Finding M-1
1. **Severity**: Major
2. **Affected Scope**: [SYAG-SOURCE-ACQUISITION-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SOURCE-ACQUISITION-FINAL.md#L9-L139) (`§1` lines 9–40 vs `§2` lines 44–139; cf. [SOURCE-REVISION-SCREEN.md](file:///D:/Syag-morize-evidence/docs/designs/SOURCE-REVISION-SCREEN.md#L6))
3. **Discrepancy Description & Rationale**:
   Internal table/section symmetry breaks down in four ways:
   - Section 1 (`L9`) is titled `(28 Candidates Evaluated)` with `#` `1..28`, but rows `#27` (`pdfplumber` & `pypdfium2`) and `#28` (`docling` & `python-sdk`) pack two unrelated repositories per row (30 total candidates).
   - Section 2 (`L44`) is titled `Detailed 12-Point Technical Dossiers`, yet **zero** dossiers (`#### 1.`–`#### 15.`) contain 12 points (they vary arbitrarily from 1 to 9 bullets).
   - Dossier numbering `#### 1.`–`#### 15.` re-numbers entries inconsistently with Section 1 `#` (e.g., Table `#1` = `Graphify` while Dossier `1.` = `scip`; Table `#15` = `gitnexus` while Dossier `15.` = `python-sdk`), and Table `#9` (`py-tree-sitter`, target `M1a`) has **no** dossier at all despite `§2` targeting `Adopted & High-Priority Candidates`, while deferred rows `#5`–`#7` (`scip-go`, `scip-java`, `rust-analyzer`) are omitted from `#### 6.` (`Deferred / Rejected Graph Candidates`).
   - Row `#1` (`Graphify-Labs/graphify@da1245e3...`) lists `MIT + NOTICE` at `L13` and `MIT / Upstream Origin` at `L78`, whereas `SOURCE-REVISION-SCREEN.md:6` records GitHub SPDX `Apache-2.0` at `da1245e3...` (`SOURCE_PROVENANCE.md:3` cites `32836e2b92d7e5e65f709f6d920e4c13af5e59f6` as Syag's imported MIT snapshot).

#### Finding M-2
1. **Severity**: Major
2. **Affected Scope**: [SYAG-TECHNICAL-DECISIONS.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L9-L129) (`Decision Summary Matrix` `L11-24`, `ADR-001`–`ADR-012` `L30-129`, specifically `L15`, `L98-99`, `L106`)
3. **Discrepancy Description & Rationale**:
   - **ADR Template Asymmetry**: Only `ADR-001` (`L30-38`), `ADR-002` (`L40-48`), and `ADR-006` (`L75-83`) include a `* **Context**:` section (and `ADR-001` alone has `* **Consequences**:`). The other 9 ADRs (`ADR-003`–`ADR-005`, `ADR-007`–`ADR-012`) contain only `Status` and `Decision`, while the summary matrix's `Primary Rejected Alternative` column (`L11-24`) states names without rejection rationales (`feature-spec-standard.md:13-21`).
   - **Numeric Cap Drift**: `ADR-003` Reversal Trigger (`L15`) specifies `> 500 MiB JSON cap`, conflicting with `ADR-009` (`L106`), `SYAG-MASTER-PLAN-FINAL.md:52`, `SYAG-ARCHITECTURE-FINAL.md:185`, `SYAG-SECURITY-AND-PRIVACY.md:19,32`, and `syag/security.py:32` (`_MAX_GRAPH_FILE_BYTES = 512 * 1024 * 1024` = **512 MiB**).

#### Finding M-3
1. **Severity**: Major
2. **Affected Scope**: [SYAG-BENCHMARK-PROTOCOL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L84), [L145](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L145); [SYAG-SECURITY-AND-PRIVACY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SECURITY-AND-PRIVACY.md#L41); verified against [syag/querylog.py](file:///D:/Syag-morize-evidence/syag/querylog.py#L15-L31) and [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L77)
3. **Discrepancy Description & Rationale**:
   - **Inverted Query-Log Opt-Out Env Var**: Both `SYAG-BENCHMARK-PROTOCOL.md:145` (mandatory `M0B` isolation command) and `SYAG-SECURITY-AND-PRIVACY.md:41` specify **`SYAG_QUERY_LOG=0`** to disable query logging. In frozen `syag/querylog.py:24-28`, `SYAG_QUERY_LOG` is a **destination path** (`override = os.environ.get("SYAG_QUERY_LOG", "").strip(); if override: return Path(override).expanduser()`), so `"0"` is truthy and **enables query logging into a file `./0` in the working directory**! The actual disable env var at `syag/querylog.py:24` is **`SYAG_QUERY_LOG_DISABLE=1`**.
   - **Contradictory `L01` Identifier Template Inside Same Paragraph**: `SYAG-BENCHMARK-PROTOCOL.md:84` first defines `def fn_{hash8(i)}():` (with underscore) and then says `"OR even better: name function fn{hash8(i)}() (fn00a1b2c3)"` (without underscore), leaving two templates inline, whereas `SYAG-MASTER-PLAN-FINAL.md:77` specifies only `fn<8-hex>`.

#### Finding M-4
1. **Severity**: Major
2. **Affected Scope**: [SYAG-AGENT-INTEGRATION-PLAN.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-AGENT-INTEGRATION-PLAN.md#L12-L13), [L22-L28](file:///D:/Syag-morize-evidence/docs/designs/SYAG-AGENT-INTEGRATION-PLAN.md#L22-L28), [L34-L43](file:///D:/Syag-morize-evidence/docs/designs/SYAG-AGENT-INTEGRATION-PLAN.md#L34-L43), [L49](file:///D:/Syag-morize-evidence/docs/designs/SYAG-AGENT-INTEGRATION-PLAN.md#L49), [L60-L61](file:///D:/Syag-morize-evidence/docs/designs/SYAG-AGENT-INTEGRATION-PLAN.md#L60-L61); [SYAG-TECHNICAL-DECISIONS.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L98-L99); verified against [pyproject.toml](file:///D:/Syag-morize-evidence/pyproject.toml#L149-L151), [syag/\_\_main\_\_.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L398-L406), [L852-L863](file:///D:/Syag-morize-evidence/syag/__main__.py#L852-L863), [L1038-L1089](file:///D:/Syag-morize-evidence/syag/__main__.py#L1038-L1089), [syag/install.py](file:///D:/Syag-morize-evidence/syag/install.py#L256-L260), [L838-L844](file:///D:/Syag-morize-evidence/syag/install.py#L838-L844), [L2839-L2846](file:///D:/Syag-morize-evidence/syag/install.py#L2839-L2846), [L3070-L3084](file:///D:/Syag-morize-evidence/syag/install.py#L3070-L3084), [syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L3395-L3595), [syag/cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L1187-L1196)
3. **Discrepancy Description & Rationale**:
   Multiple CLI, path, and MCP contract claims diverge from the frozen codebase and `ADR-008`:
   - **Nonexistent Command `syag mcp`**: `SYAG-AGENT-INTEGRATION-PLAN.md:22` writes `syag mcp / syag serve`; actual commands are `syag serve` (`syag/cli.py`) and console script `syag-mcp` (`pyproject.toml:151`).
   - **Broken Uninstall Flag & Inaccurate Antigravity Baseline**: `SYAG-AGENT-INTEGRATION-PLAN.md:61` prescribes `syag install <host> --remove`, which immediately exits `1` (`error: unknown install option '--remove'` at `syag/install.py:2839-2841`); actual CLI advertises `syag <host> install` / `syag <host> uninstall` (`syag/__main__.py:1038-1089`, `install.py:2795-3085`). Line 25 treats `syag install antigravity` as a future `clean extension of install.py` and cites `~/.gemini/antigravity/`, whereas Antigravity support **already exists** (`syag/__main__.py:1085-1089`, `syag/install.py:838-844, 3070-3084`) and installs global skills to **`~/.gemini/config/skills/syag/SKILL.md`** (`install.py:259-260`) + project `.agents/{rules,workflows,skills}`. Line 28 omits Gemini's existing `GEMINI.md` + `BeforeTool` hook (`__main__.py:1038`).
   - **Incomplete MCP Tool Inventory**: Both `SYAG-AGENT-INTEGRATION-PLAN.md:34-43` and `ADR-008` (`SYAG-TECHNICAL-DECISIONS.md:98`) cite `syag/serve.py:3395-3515` and list only **8** existing tools, omitting **5** existing tools defined right below at `syag/serve.py:3520-3595` (`shortest_path`, `import_cycles`, `list_prs`, `get_pr_impact`, `triage_prs`). Also `SYAG-AGENT-INTEGRATION-PLAN.md:49` specifies `memory_propose` whereas `ADR-008:98` names only `compile_context` and `memory_query`.
   - **Read-Only / Quiet Flag Gaps & Wrong `SYAG_NO_AUTO_REFRESH=1` Line Claims**: `SYAG-AGENT-INTEGRATION-PLAN.md:12-13` claims `--quiet` and read-only suppression of `<out>/cache/last_query_stamp`, whereas `--quiet` is absent from `SYAG-ARCHITECTURE-FINAL.md`/`SYAG-TECHNICAL-DECISIONS.md` and `SYAG-IMPLEMENTATION-ROADMAP.md:20` adds `--read-only` only in `M2b` (currently `_touch_query_stamp(gp)` at `syag/cli.py:1187-1196, 2393, 2908, 3039, 3088` always writes). Furthermore, citing `syag/__main__.py:449-456` for the `opencode --version` probe is wrong (`449-456` is `def pending()`, the probe is at `__main__.py:398-404`), and `SYAG_NO_AUTO_REFRESH=1` only guards `_refresh_stale_skills()` + `_refresh_v1_opencode_plugins()` (`__main__.py:295-296, 430-431, 857-858`)—**NOT** the home-directory `_check_skill_version` loop at `syag/__main__.py:862-863`.

#### Finding M-5
1. **Severity**: Major
2. **Affected Scope**:
   - [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L181-L182)
   - [SYAG-SECURITY-AND-PRIVACY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SECURITY-AND-PRIVACY.md#L27-L45), [L52](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SECURITY-AND-PRIVACY.md#L52), [L62](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SECURITY-AND-PRIVACY.md#L62)
   - [SYAG-TECHNICAL-DECISIONS.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L106)
   - [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L34)
3. **Discrepancy Description & Rationale**:
   Multiple codebase symbol, path, line-number, and cross-document anchors fail verification against the frozen baseline:
   - **False `fsync()` Guarantee (`SYAG-SECURITY-AND-PRIVACY.md:28`, `SYAG-ARCHITECTURE-FINAL.md:181`)**: Both claim `syag/paths.py:write_text_atomic` / `write_json_atomic` call `os.fsync()`. `syag/paths.py:201-203` explicitly states: *"This is NOT a power-loss durability guarantee: there is no fsync (matching the rest of the codebase)"*.
   - **Wrong Rebuild Lock Path (`SYAG-ARCHITECTURE-FINAL.md:182`)**: Cites `syag-out/cache/build.lock`; actual lock file at `syag/watch.py:741` is **`out_dir / ".rebuild.lock"`** (`syag-out/.rebuild.lock`).
   - **Nonexistent Function `cli.py:_validate_out_base` (`SYAG-SECURITY-AND-PRIVACY.md:27`)**: Absent from the entire `syag/cli.py` (`L1-6556`), `syag/paths.py`, `syag/security.py`, and `syag/install.py` (actual guards are `_out_from_env()` in `syag/paths.py:30-50`, `_unsafe_purge_reason()` in `syag/install.py:2500-2509`, and read-side `validate_graph_path()` in `syag/security.py:330-370`).
   - **Nonexistent Env Var `SYAG_MAX_GRAPH_MB` (`SYAG-SECURITY-AND-PRIVACY.md:32`, `SYAG-TECHNICAL-DECISIONS.md:106`)**: `syag/security.py:49` reads only `SYAG_MAX_GRAPH_BYTES` (which accepts `"640MB"` / `"2GB"` suffixes).
   - **Wrong Tag Set & Helper Citations**:
     - `SYAG-SECURITY-AND-PRIVACY.md:45` lists `WARNING:`, `SAFETY:`, `INVARIANT:` at `syag/extract.py:1987`, where actual `_RATIONALE_PREFIXES` is `("# NOTE:", "# IMPORTANT:", "# HACK:", "# WHY:", "# RATIONALE:", "# TODO:", "# FIXME:")` (omits `# TODO:`, invents 3 absent tags).
     - `SYAG-SECURITY-AND-PRIVACY.md:40` cites `__main__.py:774-815` for `_pin_hash_seed_if_needed()`; actual span is `syag/__main__.py:738-785`.
     - `SYAG-IMPLEMENTATION-ROADMAP.md:34` cites `engine.py _loc`; the actual helper in `syag/extractors/engine.py:41-46` is `_source_location`.
   - **Stale / Wrong Doc Cross-References (`SYAG-SECURITY-AND-PRIVACY.md:52, 62`)**: Line 52 cites superseded V3 draft `SYAG-M0-REPRODUCIBILITY.md Section D` instead of the consolidated `SYAG-*` specs (`SYAG-MASTER-PLAN-FINAL.md` §3, `ADR-009`, `SYAG-BENCHMARK-PROTOCOL.md` §5–§6); Line 62 links `S01` to `SYAG-BENCHMARK-PROTOCOL.md §3.2` (`L106-117`, Tier L parser) instead of **`§2.3` (`L78-80`)**.

#### Finding M-6
1. **Severity**: Major
2. **Affected Scope**:
   - [SYAG-IMPLEMENTATION-ROADMAP.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L18-L20), [L25-L26](file:///D:/Syag-morize-evidence/docs/designs/SYAG-IMPLEMENTATION-ROADMAP.md#L25-L26)
   - [SYAG-ZERO-COST-ARCHITECTURE.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L67)
   - [SYAG-SOURCE-ACQUISITION-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SOURCE-ACQUISITION-FINAL.md#L52)
3. **Discrepancy Description & Rationale**:
   - **M0 Write-Boundary Contradiction (`SYAG-ZERO-COST-ARCHITECTURE.md:67`)**: Places `"scripts/verify_zero_cost.py proposed in M6 / M0 CI"`, conflicting with `M0`'s strict read-only boundary (`SYAG-MASTER-PLAN-FINAL.md:60`, `SYAG-IMPLEMENTATION-ROADMAP.md:16`, forbidding any files in `scripts/` during `M0`) and `SYAG-IMPLEMENTATION-ROADMAP.md:26` (assigning creation of `scripts/verify_zero_cost.py` to `M6`).
   - **Boundary / Packaging / Metric Drift in Roadmap Table**:
     - `SYAG-IMPLEMENTATION-ROADMAP.md:25` (`M5` `C:` column) specifies non-exact `.cursor/`, `.gemini/ templates` instead of exact file paths (whereas `syag/install.py` writes those host files dynamically and `pyproject.toml:180-191` ships `syag/always_on/*.md` & `syag/skills/*/references/*.md`).
     - `SYAG-IMPLEMENTATION-ROADMAP.md:18` leaves `protobuf>=5.29,<7` `"optional or base if tiny"`, conflicting with `SYAG-SOURCE-ACQUISITION-FINAL.md:52` assuming `protobuf>=5.29,<7` as standard `M1b` dependency.
     - `SYAG-IMPLEMENTATION-ROADMAP.md:19` adds an unpinned `cold query < 50 ms` exit gate absent from `SYAG-MASTER-PLAN-FINAL.md:30` and `SYAG-BENCHMARK-PROTOCOL.md` (`warm p95 <= 250 ms` only).

#### Finding N-1
1. **Severity**: Nit
2. **Affected Scope**:
   - [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L31)
   - [SYAG-ZERO-COST-ARCHITECTURE.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L11), [L17](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L17), [L39-L41](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ZERO-COST-ARCHITECTURE.md#L39-L41)
3. **Discrepancy Description & Rationale**:
   Literal backslash escapes inside inline Markdown code spans: `` `\$0.00/subscriber-month` `` (`SYAG-MASTER-PLAN-FINAL.md:31`, `SYAG-ZERO-COST-ARCHITECTURE.md:11`) and `` `\$0.00` `` (`SYAG-ZERO-COST-ARCHITECTURE.md:17,39,40,41`). In CommonMark/GFM, backslashes inside backtick code spans are literal characters, so all six occurrences render with a visible `\$0.00` instead of `$0.00`.

#### Finding N-2
1. **Severity**: Nit
2. **Affected Scope**:
   - [SYAG-BENCHMARK-PROTOCOL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L19), [L44-L53](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L44-L53), [L60](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L60), [L103](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L103)
   - [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L76)
3. **Discrepancy Description & Rationale**:
   `SYAG-BENCHMARK-PROTOCOL.md:19` defines spans as half-open `[start, end)`, and the integer offsets in `§2.1`–`§2.2` are indeed half-open UTF-8 byte bounds (verified against `U01` `# مرحبا 😀\n` = 18 bytes -> `café` `[22, 27)` / `[54, 59)`), yet `§2.2` table (`L44-53`) and `L60` write closed brackets `[80, 91]`, `[86, 90]`, etc. Similarly `SYAG-MASTER-PLAN-FINAL.md:76` mixes `[16, 20]` (closed) and `[54, 59)` (half-open) in the same sentence, and `SYAG-BENCHMARK-PROTOCOL.md:103` writes `[span_utf8_start, span_utf8_end)` whereas the JSON schema uses key `span_utf8: [start, end]`.

#### Finding N-3
1. **Severity**: Nit
2. **Affected Scope**:
   - [SYAG-ARCHITECTURE-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L97), [L160](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L160), [L167](file:///D:/Syag-morize-evidence/docs/designs/SYAG-ARCHITECTURE-FINAL.md#L167)
   - [SYAG-BENCHMARK-PROTOCOL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-BENCHMARK-PROTOCOL.md#L81)
   - [SYAG-TECHNICAL-DECISIONS.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L9), [L28](file:///D:/Syag-morize-evidence/docs/designs/SYAG-TECHNICAL-DECISIONS.md#L28)
   - [SYAG-SECURITY-AND-PRIVACY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-SECURITY-AND-PRIVACY.md#L29)
   - [SYAG-MASTER-PLAN-FINAL.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L6), [L23](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-FINAL.md#L23)
3. **Discrepancy Description & Rationale**:
   - `SYAG-ARCHITECTURE-FINAL.md:160` reads `"Four normalized tables + immutable mutation log"`, listing 5 SQLite tables (`scopes`, `assertions`, `assertion_evidence`, `assertion_relations`, `mutation_log`) — clearer as `"Five tables (four normalized entities + immutable mutation log)"`; `L167` `#### Memory Lifecycle Rules` is unnumbered while `##`/`###` sections are numbered; `L97` cites `(M1a Fix for Finding 5)` without linking `egm-v3-d607f7f-antigravity-recheck.md`.
   - `SYAG-BENCHMARK-PROTOCOL.md:81` retains a raw upstream-review label `(Codebase §1.4)` with no `§1.4` in the deliverable set.
   - `SYAG-TECHNICAL-DECISIONS.md:9, 28` omits numeric `##` section prefixes used across all sibling `SYAG-*.md` specs.
   - `SYAG-SECURITY-AND-PRIVACY.md:29` allows *"unless explicitly whitelisted within repo_root"* for NTFS junctions, contradicting `SYAG-IMPLEMENTATION-ROADMAP.md:42` and `SYAG-SECURITY-AND-PRIVACY.md:16, 65` (unconditional refusal of escaping junctions/reparse points).
   - `SYAG-MASTER-PLAN-FINAL.md:6` omits `COMMERCIAL-BOUNDARY.md` (referenced by two companions), and `L23` names 6 IDEs whereas `SYAG-AGENT-INTEGRATION-PLAN.md` §2 / `SYAG-IMPLEMENTATION-ROADMAP.md:25` count `"7 hosts"` (`MCP Generic` + 6 IDEs) while `pyproject.toml:8` / `syag/install.py` list 16+ hosts.

### 3. Cross-Document Link & Target Verification Summary
*(Preserved verbatim: 53 direct read_file checks + pre-compaction context files read by `ec4b5a98` as listed above.)*

---

## Verbatim Report C — `egm-style` (`6e24246e-e7ba-4797-aed3-1c076df31074`)

# Stage 7 Technical Copy & Style Review (`Mode: REVIEW`)

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange`: lines 10–55; `DetailedRange`: lines 56–88)
**Frozen Context Commit**: `7b55a9db480ef061d070193f9188057aafe014d4` (note: line 4 of TargetDoc cites PR `#12` code baseline `2c38fc3dd11c923f533ac64f477b8fad5d645f5d` and `main` `47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`)
**Overall Editorial Assessment**: **0 Blockers, 7 Majors, 11 Nits** across TargetDoc and companion `SYAG-*.md` specifications.

### Finding 1 — Broken Backslash Escaping (`\$0.00`) Inside Markdown Inline Code Spans
1. **Severity**: Major
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:31`, `SYAG-ZERO-COST-ARCHITECTURE.md:11,17,39,40,41`
3. **Style Rationale**: Backslashes inside CommonMark inline code spans render literally (`\$0.00`). Use `` `$0.00` `` or `USD 0.00`.

### Finding 2 — Uncalibrated Present-Tense Claims Blending Planned `M1`–`M7` Controls Into Current Behavior (`CALIBRATE`)
1. **Severity**: Major
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:16,21,31,52,74`
3. **Style Rationale**: Recalibrate `"Syag solves..."` -> current baseline vs targeted `M1`–`M7`; separate `serve` `M5` gate from `M0` CLI; separate active `512 MiB` graph cap from planned `M1b` `256 MiB` SCIP cap / `M2b` / `M3`; replace `"eliminated"` with `"remediations specified for..."` and `"bugs"` with `"defects"`.

### Finding 3 — Uncalibrated Commercial Provider Claims Contradicting `ZERO_COST.md` & `COMMERCIAL-BOUNDARY.md` (`CALIBRATE`)
1. **Severity**: Major
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:24,45,88`, `SYAG-ZERO-COST-ARCHITECTURE.md:57,60`, `SYAG-TECHNICAL-DECISIONS.md:115`
3. **Style Rationale**: Separate MoR concept definition from candidate Polar.sh pending `COMMERCIAL-BOUNDARY.md:20` Saudi eligibility verification; remove `"edge action"` / `"tiny"`.

### Finding 4 — Target Acceptance & Phase-Sequencing Contradictions Against Companion Specs
1. **Severity**: Major
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:28,29,65,82`
3. **Style Rationale**: Fix `"strictly sequentially"` vs gated milestone order; align `"supported precision"` & abstention in `FN`; align `Class P` `>= -0.02` non-inferiority vs `> 0`; fix single branch commit SHA instead of `2c38fc3... + current branch HEAD`.

### Finding 5 — Pervasive Filler Adverbs, Promotional Framing, Subjective Quality Terms, and Conversational Punctuation
1. **Severity**: Major
2. **Affected Scope**: `cleanly`, `strictly`, `completely`, `honestly`, `not our ceiling`, `Parameter-light`, `lightweight`, `permanently`, `elegance`, `tiny`, `burn`, `rollbacks cleanly`, exclamation marks `!`, `from 1 subscriber to 1,000,000`, `VmHWM RSS`.
3. **Style Rationale**: Replace all filler/promotional/imprecise terms with calibrated engineering prose and fix grammatical errors.

### Finding 6 — Cross-Document & Intra-Document Terminology, Schema, Notation, Path, and Constant Inconsistencies
1. **Severity**: Major
2. **Affected Scope**: `[start, end)` vs `[start, end]`, `evidence_records` vs `also_seen`, `reference` vs `references`, `confidence` vs `classification`+`score`, `STALE` vs `CHECK`, `untrusted=true` vs `untrusted_repo_text: true`, `500 MiB` vs `512 MiB`, `MB` vs `MiB`, scratch root casing, `engine_sha` vs `engine_sha_main`/`branch`, `WSLInterop` vs `WSL_INTEROP`, `6` vs `7` agent hosts.

### Finding 7 — Dense Multi-Clause Sentences, Ambiguous Modifier Scope on Env Flags, and Undefined First-Use Terms
1. **Severity**: Major
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:29,30,39,41,46,51,75-78`.

### Findings 8–18 — Precision, Completeness, and Scope Nits (11 items)
1. **Severity**: Nit (`SYAG-MASTER-PLAN-FINAL.md:14,20,23,30,35-46,60,68,70-71,84-87`; `SYAG-ZERO-COST-ARCHITECTURE.md:67`; `SYAG-SECURITY-AND-PRIVACY.md:52`; `SYAG-SOURCE-ACQUISITION-FINAL.md:84`).

### Files Read by `6e24246e` (32 Files)
`SYAG-MASTER-PLAN-FINAL.md`, `SYAG-ARCHITECTURE-FINAL.md`, `SYAG-SOURCE-ACQUISITION-FINAL.md`, `SYAG-BENCHMARK-PROTOCOL.md`, `SYAG-IMPLEMENTATION-ROADMAP.md`, `SYAG-TECHNICAL-DECISIONS.md`, `SYAG-AGENT-INTEGRATION-PLAN.md`, `SYAG-SECURITY-AND-PRIVACY.md`, `SYAG-ZERO-COST-ARCHITECTURE.md`, `ZERO_COST.md`, `COMMERCIAL-BOUNDARY.md`, `SYAG-M0-REPRODUCIBILITY.md`, `SYAG-M0-EXECUTION.md`, `SYAG-EGM-REMEDIATION.md`, `SYAG-MASTER-PLAN-V3.md`, `SYAG-MASTER-PLAN-V2.md`, `egm-v3-d607f7f-antigravity-recheck.md`, `egm-v3-codex-recheck.md`, `egm-v2-codex/consolidated_review_report.md`, `pyproject.toml`, `README.md`, `docs/qualification/final-qualification.md`, `tests/test_architecture_doc.py`, `syag/scip_ingest.py`, `syag/build.py`, `syag/cli.py`, and EGM 0.2.0 standards/agents.
