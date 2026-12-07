# EGM Stage 7 Report (Cycle 2): Feature Spec Critic, Structural & Style Review

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange`: lines `1..66`) + Companion Specs
**Audited Baseline**: Frozen commit `7d2b02098ea2e1914f931db5d879e20c29e26234` (`feat/morize-graph-evidence`)
**Model**: `pro` (independent Goldfish contexts)
**Reviewers**:
- `egm-design` (`60c37e21-111a-4be2-92a2-515291534de6`)
- `egm-structural` (`d33c3bdb-21f5-4da0-af51-90ce7dd993ab`)
- `egm-style` (`d20d1266-4c00-4e9b-9a8d-1e8fcc604629`)

---

## 1. Design Critic Review (`egm-design`, `60c37e21-111a-4be2-92a2-515291534de6`)

# Stage 7 Design Critic Audit Report (`Mode: REVIEW`) — Syag 2.0 Master Plan Final

**Audited Target**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange` lines `1..66`, read with full lines `1..85` and companion design/policy/frozen codebase specs at commit `7d2b02098ea2e1914f931db5d879e20c29e26234`)
**Standard & Persona**: `feature-spec-standard.md` | `design_critic.md`

## Stage 7 Design Critic Verdict: **CONDITIONAL HOLD / REVISE BEFORE `M0B` EXECUTION** (`2 Blocker`, `7 Major`, `2 Nit`)

1. **`feature-spec-standard.md` Compliance (`FeatureRange` lines `1..66`)**: **PASSES STRUCTURALLY.** Lines `1..66` establish clear Problem Statement & frozen baseline context (§1.1), explicit Goals & Non-Goals (§1.2), standalone metric/decision definitions (§1.3), 4-layer architecture + complete 12-ADR Alternatives table with concrete technical/cost/scalability rationales (§2), and Security/Privacy/Operational/Scalability Bounds (§3).
2. **Cycle 1 (`d607f7f`) Design Blocker Remediation Status**:
   - **`M6` Polar/Ed25519 self-contradictions — RESOLVED**: `M6` is strictly deferred until written/sandbox Saudi seller eligibility and demand proof (`COMMERCIAL-BOUNDARY.md:8-20`); zero client-embedded private keys and zero founder-hosted edge signing actions exist (`SYAG-ZERO-COST-ARCHITECTURE.md:18-22`, `SYAG-TECHNICAL-DECISIONS.md:79-81`).
   - **`$0.00` infra vs business bounds — RESOLVED**: `$0.00/subscriber-month` structural infrastructure prohibition is cleanly separated from ordinary business obligations (MoR fees deducted from revenue, taxes/VAT, refunds, founder workstation/support; `ZERO_COST.md:3-6`, `SYAG-ZERO-COST-ARCHITECTURE.md:17-32`), and `scripts/verify_zero_cost.py` is kept out of `M0`.
   - **`syag-mcp` / `python -m syag.serve` — RESOLVED**: Accurately reflects shipped `syag-mcp` (`pyproject.toml:150-151`) and `python -m syag.serve` (`13` MCP tools in `serve.py:3394-3595`), accurately states `syag serve` exits `1` today (`cli.py:6554-6556`), and scopes `syag serve` + `SYAG_OFFLINE=1` `gh` PR refusal cleanly to `M5`.
   - **Per-OS security bounds — PARTIALLY RESOLVED**: 3x8 capability framing (`PASS` / `NOT RUN/UNQUALIFIED` / `BLOCKED`), non-`fsync` honesty (`paths.py:201-203`), and hardened Linux/WSL2 `unshare --mount` + tmpfs `/run`/`/tmp` + `WSL_INTEROP` isolation are sound, but `SYAG-SECURITY-AND-PRIVACY.md` §3.1 still maps `path_traversal` to the wrong pytest selector and misstates Windows `symlink` skip conditions (**Finding 4**).
   - **`M1a`/`M2a`/`M2b`/`M3` schema/security consistency — PARTIALLY RESOLVED**: `file_hashes` deduplication, `LanguageConfig.function_types` immutability, `local_alias` transient policy, and `M3` `reflect.py`-first + human TTY `approve` boundary are aligned, but substantive design bugs remain in `M1a` `build.py` (**Finding 6**), `M2a` FTS5 (**Finding 7**), and `M2b` `ContextPackV1` (**Finding 8**).
3. **Hold Rationale**: `M0B` execution cannot proceed cleanly until the **2 `Blocker`** normative protocol/decision defects (**Findings 1–2**) and **`M0`/Security `Major`** defects (**Findings 3–5**) are corrected. Downstream `M1a`/`M2a`/`M2b`/`M3`/`M6` findings (**Findings 6–11**) do not invalidate `M0` execution once `M0`/`Class G`/`§3.1` defects are patched, and must gate their respective post-`M0` readiness reviews.

### Detailed Findings (`Mode: REVIEW`)

#### Finding 1
1. **Severity**: Blocker
2. **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:70`; `SYAG-MASTER-PLAN-FINAL.md:6, 29, 32, 77`; frozen `serve.py:1629, 1808-1904, 2013, 2095, 2132-2147` and `cli.py:2397-2398`.
3. **Finding & Recommendation**:
   - **Finding**: Normative synthetic gate `B01` mandates running `"Resolve Command make_context Context invoke"` on BOTH `P01` and `pallets/click@08b803cf` with `--budget 200 --depth 2` vs `--budget 2000 --depth 2`, asserting `"--budget 200 character length <= 200 * 3 (serve.py:1629 token_budget * 3) and strictly shorter than --budget 2000 output"`. Both assertions fail structurally on the frozen codebase:
     1. On `P01` (`src/auth.py`, `src/api.py`, `src/other.py`), none of the query tokens match any node. Both `--budget 200` and `--budget 2000` return `_QUERY_NO_MATCH` (`"No matching nodes found."`, 24 chars) at `serve.py:2013,2095` and exit `4` (`EXIT_NOT_FOUND`, `cli.py:2397-2398`), so `--budget 200` is identical in length to `--budget 2000` rather than strictly shorter.
     2. On `pallets/click@08b803cf`, `_render_query` (`serve.py:2132-2147`) prepends `"Graph: ... (<N> nodes) | Traversal: ... | <M> nodes found\n\n"` outside `_subgraph_to_text`. Inside `_subgraph_to_text` (`serve.py:1808-1904`), `[!] TRUNCATED: ...` header + `\n... (truncated — ...)` footer sit explicitly outside `char_budget` (`serve.py:1891`: *"The notice + end marker sit OUTSIDE char_budget by design"*), seed lines extend `cut_at` (`serve.py:1824-1825,1856-1857`), and `cut_count == 0` emits `[i] Complete answer over budget...` without dropping edges (`serve.py:1874-1888`). Thus `--budget 200` (`char_budget = 600`) necessarily exceeds `600` characters on any truncated output.
   - **Recommendation**: Fix `B01` before `M0B`: (a) drop the nonexistent `click` query on `P01` (or run a `P01`-valid query at `--budget 15` vs `--budget 2000` against rendered body length); (b) on `pallets/click`, assert exit `0`, truncation/over-budget diagnostic marker presence, `len(out_200) < len(out_2000)`, and that the rendered `NODE`/`EDGE` slice (excluding `_render_query` header and `serve.py:1835-1843`/`1895-1903` wrapper notices) honors `char_budget` modulo `seed_block_end`; keep strict total-envelope `used <= budget` checks scoped to `M2b` `ContextPackV1`.

#### Finding 2
1. **Severity**: Blocker
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:34`; `SYAG-BENCHMARK-PROTOCOL.md:76, 97, 130-132, 140`.
3. **Finding & Recommendation**:
   - **Finding**: Two normative `M0B` decision / receipt fields are self-contradictory or undefined:
     1. **Dual `citation_precision` ambiguity in `Class R / G / P`**: `Protocol` line `97` defines **two distinct metrics** (`grounding_validity_precision` vs `topical_citation_precision`) and records both in `M0BaselineV1` (`line 140`), yet BOTH `SYAG-MASTER-PLAN-FINAL.md:34` and `SYAG-BENCHMARK-PROTOCOL.md:130-132` gate `Class G` (`citation_precision < 0.98`), `Class R` (`no citation drop`), and `Class P` (`citation_precision >= 0.98`) on an unqualified scalar `citation_precision`. On depth-2 BFS subgraphs across real repos, `grounding_validity_precision` (~file/line existence) will generally approach `1.00`, whereas `topical_citation_precision` (cited lines confined to `expected_spans[]`) will routinely fall below `0.98` due to valid 2-hop context neighbors—making `Class G` vs `NONE` operator-dependent.
     2. **Undefined `pack > 2.0 s` (`pack_p95_ms`) in `M0B`**: `Class P` triggers on `pack > 2.0 s` (`Master Plan:34`, `Protocol:132`) and `M0BaselineV1.scale_l01{}` requires `pack_p95_ms` (`Protocol:140`), yet `ContextPackV1` (`compile_context_pack`) does not exist until `M2b` (`SYAG-IMPLEMENTATION-ROADMAP.md:20`) and `L01` (`Protocol:76`) only benchmarks `_get_trigram_index(G)` and `_query_graph_text(G, ...)`.
   - **Recommendation**: Bind `Class R / G / P` explicitly to named `M0BaselineV1` fields (e.g., use `grounding_validity_precision >= 0.98` for anti-hallucination/staleness gating and track `topical_citation_precision` separately or against a calibrated non-100%-topical threshold), and define `pack_p95_ms` in `M0` as `null` (not applicable pre-`M2b`) or specify the exact `M0` function timed (e.g., `cli.py` `query` cold pack end-to-end latency).

#### Finding 3
1. **Severity**: Major
2. **Affected Scope**: `SYAG-BENCHMARK-PROTOCOL.md:69, 75, 90, 94, 110, 121-122, 140` vs `serve.py:1754, 2064, 2654-2673`, `cli.py:2395-2396, 6061`, `ids.py:231-254`, and `engine.py:9635`.
3. **Finding & Recommendation**: Five concrete `M0` / `M0A` execution and parser bugs exist in `SYAG-BENCHMARK-PROTOCOL.md`:
   1. **`S01` (`line 69`) exits `3` (`EXIT_AMBIGUOUS`) instead of testing traversal isolation**: `S01` uses `P01`, where `authenticate` exists in both `src/auth.py` and `src/other.py`. Running `query "authenticate"` hits `_query_name_refusal` (`serve.py:2064, 2654-2673`) and exits `3` (`cli.py:2395-2396`) **before BFS traversal**, making `"emits zero root_b paths"` vacuous from refusal rather than proving cross-root graph isolation.
   2. **Retrieval `NODE` regex (`line 94`) drops sourceless nodes**: `loc=(?P<loc>[^\s\]]+)` requires `>= 1` non-whitespace char, whereas `serve.py:1754` emits `loc= community=...` (empty `loc`) when `source_location == ""`, causing the regex to fail to match those lines.
   3. **`Tier L` file-container predicate (`line 90`) uses wrong stem helper**: `syag.ids.make_id(Path(node["source_file"]).stem)` strips directories (`"src/auth.py"` -> `"auth"`), whereas Syag file IDs use `syag.ids._file_stem(Path(...))` (`"src_auth"`, `ids.py:231-254`), while unprefixed external class stubs (`Auth`, `Index`) match bare `Path(...).stem` (`engine.py:9635`).
   4. **`env -i` namespace wrapper (`lines 121-122`) & typo (`line 75`)**: `env -i PATH=...` omits `$SCRATCH_VENV/bin`, `runner.py` inside `unshare` cannot compute `ns_inode_diff` (`line 140`) without receiving the parent `/proc/self/ns/net` inode via env/arg, and IPv6-disabled hosts raise `EAFNOSUPPORT` on `2001:db8::1:443` rather than `ENETUNREACH`/`EHOSTUNREACH`. Also line `75` cites `cli.py:6061` (actually `_write_json_atomic`) for `syag.paths.load_node_link_graph` (`paths.py:771`).
   5. **`M0A` AST sampler (`line 110`) underspecification**: Sampling `random.Random(42)` across `"call / call_expression / import_from_statement / import_statement / export_statement identifier nodes"` omits exact identifier-child extraction for member calls (`a.b()`) and multi-import statements (`from m import a, b`), exclusion of stdlib/external calls lacking in-repo `tgt_path`/`tgt_span_utf8`, and offline/online setup of `scip-python` / `scip-typescript` (and TypeScript `npm` resolution inside `zod`/`ky`).

#### Finding 4
1. **Severity**: Major
2. **Affected Scope**: `SYAG-SECURITY-AND-PRIVACY.md:16, 17, 35, 44-45`; `SYAG-MASTER-PLAN-FINAL.md:54, 61`; `tests/test_detect.py:865, 879, 3499-3509`; `tests/test_atomic_writes.py:196-197`; `syag/cli.py:1187-1196`.
3. **Finding & Recommendation**:
   1. **Row 2 (`path_traversal`, `line 44`)** uses `-k "outside_root"`, which matches ONLY `test_convert_office_file_outside_root_falls_back` (`test_detect.py:3499-3509`, testing allowed `--include` fallback) rather than the actual out-of-root containment tests (`-k "out_of_root"` at lines `865, 879`).
   2. **Row 3 (`symlink`, `line 45`)** pairs `tests/test_detect.py -k "symlink"` with `tests/test_atomic_writes.py -k "symlink"`, where `tests/test_atomic_writes.py:196` uses unconditional `@pytest.mark.skipif(sys.platform == "win32", ...)` even with `SeCreateSymbolicLinkPrivilege` held, violating `line 35` (`zero skipped assertions` for `PASS`).
   3. `syag query` unconditionally writes `<graph_parent>/cache/last_query_stamp` (`cli.py:1187-1196, 2393`); `M0B` must point queries at writable per-run `--out` copies.

#### Finding 5
1. **Severity**: Major
2. **Affected Scope**: `SYAG-MASTER-PLAN-FINAL.md:46, 63`; `SYAG-BENCHMARK-PROTOCOL.md:75-76`; `SYAG-IMPLEMENTATION-ROADMAP.md:19`.
3. **Finding & Recommendation**: `SYAG-MASTER-PLAN-FINAL.md:63` and `ADR-001` (`line 46`) motivate `M2a` `index.sqlite` specifically to eliminate cold NetworkX/JSON load on `syag query`, yet `L01` (`Protocol:76`) times ONLY `Index Warm Time = serve._get_trigram_index(G)` and 30 in-memory calls to `serve._query_graph_text(G, ...)`, measuring zero cold CLI `syag query` latency or `cold_vmhwm_mib`. Add a bounded cold-CLI query latency + peak `VmHWM` probe (`5` subprocess `python -m syag query` calls) to `L01`.

#### Finding 6
1. **Severity**: Major
2. **Affected Scope**: `SYAG-ARCHITECTURE-FINAL.md:69-88, 95-96`; `SYAG-IMPLEMENTATION-ROADMAP.md:38-39`; `SYAG-MASTER-PLAN-FINAL.md:48, 83`; `build.py:268-288, 2484-2536`; `extract.py:1632-1646`.
3. **Finding & Recommendation**: Three `M1a` design defects against frozen code:
   1. Cross-relation `also_seen` preservation fails because `build.py:2492` hits `continue` when generic incoming meets specific existing, `_fold_also_seen` only runs when `existing_rel == attrs.get("relation")` (`line 2493`), and `_evidence()` (`line 285`) skips list-typed `span_utf8` / `target_span_utf8`.
   2. `SYAG-ARCHITECTURE-FINAL.md:69-87` anchors `P01.import` (`src/api.py:L1`) onto `source: "src_api_handle_login"` rather than module file node `src_api` (`line 96`).
   3. Updating `_TS_CONFIG` leaves `_TSX_CONFIG` (`extract.py:1632-1646`) with the old `function_types` `frozenset`.

#### Finding 7
1. **Severity**: Major
2. **Affected Scope**: `SYAG-ARCHITECTURE-FINAL.md:98-106`; `SYAG-MASTER-PLAN-FINAL.md:26, 40, 49`; `SYAG-TECHNICAL-DECISIONS.md:50-53`.
3. **Finding & Recommendation**: `M2a` FTS5 design breaks `serve.py` parity: (1) implicit `AND` on multi-word benchmark prompts (`"Resolve <symbol> in <relpath>:<line> and its callers/callees."`) without `_QUERY_STOPWORDS`/`_RELATIONAL_INTENT_TERMS` stripping and `OR` joining yields 0 hits; (2) `remove_diacritics 0` breaks NFKD diacritic folding (`serve.py:302-322`) and misses `_segment_chinese` + substring trigram fallback; (3) `nodes`/`edges` omit `community_name`, `attrs_json`, `context`, `also_seen`, `--no-cluster` hooks, and `--read-only` SQLite `?mode=ro&immutable=1` fallback when `syag-out/` is read-only.

#### Finding 8
1. **Severity**: Major
2. **Affected Scope**: `SYAG-ARCHITECTURE-FINAL.md:107-158`; `SYAG-MASTER-PLAN-FINAL.md:50, 62`; `SYAG-TECHNICAL-DECISIONS.md:55-58`.
3. **Finding & Recommendation**: `M2b` `ContextPackV1` must enforce `_resolves_under_root` + regular-file check (blocking FIFOs/out-of-root paths) + current-file SHA-256 verification before reading/slicing `span_utf8` (preventing mid-UTF-8 `UnicodeDecodeError`), clarify `budget_truncated_count` vs `elided: true`, and clamp `max(0, budget - overhead_tokens)` with an uncertainty note when `overhead_tokens >= budget`.

#### Finding 9
1. **Severity**: Major *(Deferred `M6` only — non-blocking for `M0`, mandatory for `M6` RFC)*
2. **Affected Scope**: `SYAG-ZERO-COST-ARCHITECTURE.md:57-58`; `ZERO_COST.md:19, 31-33`.
3. **Finding & Recommendation**: Candidate C (`3 req/s` Polar validation) risks fleet/NAT throttling unless restricted out of hooks/CI/batch paths; Candidate B's `"last-seen monotonic timestamp file"` cannot persist across reboots (compare UTC wall-clock with skew tolerance); fix broken `ZERO_COST.md:19` -> `ZERO_COST.md:31-33`.

#### Finding 10
1. **Severity**: Nit
2. **Affected Scope**: `SYAG-ARCHITECTURE-FINAL.md:160-171`; `SYAG-IMPLEMENTATION-ROADMAP.md:48`.
3. **Finding & Recommendation**: Add `ON DELETE CASCADE` (or multi-table purge transaction) for `--purge-hard` across `assertion_evidence` / `assertion_relations` and specify that `syag memory restore <id>` restores to `CANDIDATE` (not directly `NORMATIVE` without confirmation/recheck).

#### Finding 11
1. **Severity**: Nit
2. **Affected Scope**: `SYAG-AGENT-INTEGRATION-PLAN.md:36, 58`; `SYAG-IMPLEMENTATION-ROADMAP.md:25`; `syag/__main__.py:862-863`.
3. **Finding & Recommendation**: Move global `_check_skill_version` (`__main__.py:862-863`) out of the OpenCode-specific row into Cross-Cutting / Generic CLI in §2 and clarify OpenCode's MCP patching boundary.

---

## 2. Structural Review (`egm-structural`, `d33c3bdb-21f5-4da0-af51-90ce7dd993ab`)

# Stage 7 Structural Review (`Mode: REVIEW`) — `SYAG-MASTER-PLAN-FINAL.md`

**Stage 7 Structural Verdict**: **CONDITIONAL PASS (Revisions Recommended)** — `0 Blocker`, `4 Major`, `3 Nit`
**Target Audited**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange`: lines `1–66`; split check against `Detailed Implementation Plan`: lines `67–85`)
**Standards Applied**: `structural.md`, `feature-spec-standard.md`
**Frozen Commit**: `7d2b02098ea2e1914f931db5d879e20c29e26234`

### 1. Blueprint, Heading Hierarchy & Split Verification

* **Heading Hierarchy (`lines 1–85`)**: Valid and strictly sequential (`H1` L1 -> `H2` L10 `Feature Design` -> `H3` L12/L36/L59 -> `H4` L14/L20/L24 under `H3` L12; `H2` L67 `Detailed Implementation Plan` -> `H3` L69/L80). Zero skipped heading levels.
* **`feature-spec-standard.md` Coverage (`FeatureRange` `1–66`)**:
  * **Problem Statement**: Section 1.1 (`lines 14–18`).
  * **Goals & Non-Goals**: Section 1.2 (`lines 20–22`).
  * **Proposed Architecture**: Section 2 (`lines 36–57`).
  * **Alternatives Considered (The Alternatives Rule)**: Section 2 12-row ADR table (`lines 44–57`, column `Primary Rejected Alternative & Rejection Rationale`) documents concrete technical/cost/scope trade-offs for all 12 ADRs without unlinked maintainer attributions.
  * **Risks & Limits**: Section 3 (`lines 59–63`).
* **Markdown Syntax**: Section 2 table (`lines 44–57`) has uniform 4-column pipe/alignment structure across all 12 rows; bullet and numbered lists are well-formed; zero unclosed fences.
* **`Feature Design` vs. `Detailed Implementation Plan` Split (`1–66` vs. `67–85`)**: High-level demarcation at line 65 (`---`) cleanly isolates executable `M0A`/`M0B` shell commands, namespace wrappers, and post-`M0` selection mechanics into `lines 67–85`. However, `lines 1–66` exhibit significant code-level bleed (private helper names and exact source line numbers), plus link/cross-reference and threshold-condensation discrepancies detailed below.

### 2. Severity-Ranked Findings

#### Finding 1
1. **Severity**: Major
2. **Affected Scope**: `FeatureRange` — Section 1.3 (`lines 28, 32`), Section 2 `ADR-003` (`line 48`), Section 3 (`lines 61–63`), and Section 1.1 (`lines 15, 17`)
3. **Discrepancy Description & Rationale**: **Code-level implementation bleed inside `Feature Design` (`lines 1–66`).** `FeatureRange` embeds exact Python line numbers (`extract.py:15224`, `paths.py:201-203`, `watch.py:741`), private/internal Python helpers (`_query_graph_text`, `_subgraph_to_text`, `_resolves_under_root`, `_check_skill_version`, `write_text_atomic`, `write_json_atomic`), and low-level expressions (`len(text)//4`, `token_budget * 3`, `os.replace`, `os.fsync()`, `FILE_ATTRIBUTE_REPARSE_POINT`, `untrusted_repo_text: true`, `repo_tags[]`, `SYAG_OFFLINE=1`, `SYAG_QUERY_LOG_DISABLE=1`). Exact source line citations and private symbol names belong in `Detailed Implementation Plan` (`lines 67–85`), `SYAG-IMPLEMENTATION-ROADMAP.md` §2, or `SYAG-SECURITY-AND-PRIVACY.md`.

#### Finding 2
1. **Severity**: Major
2. **Affected Scope**: `Detailed Implementation Plan` — Section 4, Step 2 (`line 77`)
3. **Discrepancy Description & Rationale**: **Ambiguous and misdirected bare section reference `§3.1`.** Line 77 instructs running `"offline pytest suites + verified §3.1 security selectors"` without naming or linking the target document. `SYAG-MASTER-PLAN-FINAL.md` contains no `§3.1` subsection, while adjacent lines cite `SYAG-BENCHMARK-PROTOCOL.md` (`§4` and `§6`), whose `§3.1` is `Tier S (Strict Byte-Span Contract)`. The actual target is `[SYAG-SECURITY-AND-PRIVACY.md](SYAG-SECURITY-AND-PRIVACY.md) §3.1` (`SYAG-IMPLEMENTATION-ROADMAP.md:73` exhibits the same bare `§3.1` reference).

#### Finding 3
1. **Severity**: Major
2. **Affected Scope**: `FeatureRange` — Section 2 (`line 44`), plus unlinked policy/protocol citations at `lines 18, 27, 49, 55, 74, 83`
3. **Discrepancy Description & Rationale**: **Unlinked normative companion specification `SYAG-TECHNICAL-DECISIONS.md` and inconsistent internal linking.** `SYAG-TECHNICAL-DECISIONS.md` is cited only as plain backticked text in the ADR table header (`line 44`) and never hyperlinked; cross-references at `lines 18, 27, 49, 55, 74, 83` also use plain backticks rather than clickable links.

#### Finding 4
1. **Severity**: Major
2. **Affected Scope**: `FeatureRange` — Section 1.3 (`lines 33–34`) and `Detailed Implementation Plan` — Section 4 (`line 74`) vs. `SYAG-BENCHMARK-PROTOCOL.md` §4–§5.2 (`lines 110–112, 127, 130–131`) & `SYAG-IMPLEMENTATION-ROADMAP.md` (`line 69`)
3. **Discrepancy Description & Rationale**: **Gate-definition condensation and sample-count asymmetry across companion specs:**
   * `line 33` omits the mandatory **`actionable_file_count >= 2` distinct `source_file` cluster condition** and blurs point-estimate triggering with CIs.
   * `line 34` omits `zero resource regression` from the `Class R` and `Class G` release requirements.
   * `line 74` specifies `>= 40` questions, `>= 200` occurrences, and `>= 20` negative audit scopes, whereas `SYAG-BENCHMARK-PROTOCOL.md` §4 (`lines 110–112`) and `SYAG-IMPLEMENTATION-ROADMAP.md:69` fix exact counts `k = 40`, `k = 200`, `k = 20`.

#### Finding 5
1. **Severity**: Nit
2. **Affected Scope**: `FeatureRange` — Section 1.3 (`line 30`)
3. **Discrepancy Description & Rationale**: **Broken Markdown hyperlink wrapped in inline code backticks** (`` (`[egm-v3-d607f7f-antigravity-recheck.md](egm-v3-d607f7f-antigravity-recheck.md)`) ``), plus `Prior d607f7f Blocker Summary` fits better under `1.1` than inside `1.3`.

#### Finding 6
1. **Severity**: Nit
2. **Affected Scope**: `FeatureRange` — Section 2, `ADR-009` (`line 54`) vs. `SYAG-TECHNICAL-DECISIONS.md` (`lines 19, 76`) and `SYAG-BENCHMARK-PROTOCOL.md` (`line 140`)
3. **Discrepancy Description & Rationale**: `ADR-009` Status says `Active Baseline` vs `Accepted Baseline (M0–M7)` in `SYAG-TECHNICAL-DECISIONS.md`, and `(PASS/NOT RUN/UNQUALIFIED/BLOCKED)` lacks spaces separating the 3-value capability enum.

#### Finding 7
1. **Severity**: Nit
2. **Affected Scope**: `FeatureRange` — Section 2, Layer 2 (`line 40`)
3. **Discrepancy Description & Rationale**: Layer 2 describes `index.sqlite`, `ContextPackV1`, and `M3` schemas without cross-linking `SYAG-ARCHITECTURE-FINAL.md`.

---

## 3. Style Review (`egm-style`, `d20d1266-4c00-4e9b-9a8d-1e8fcc604629`)

# Stage 7 Style Review (`Mode: REVIEW`) — Frozen Commit `7d2b02098ea2e1914f931db5d879e20c29e26234`

**Stage 7 Style Verdict**: **`REVISE`** (`0 Blocker`, `7 Major`, `6 Nit`)
Target (`FeatureRange`: `docs/designs/SYAG-MASTER-PLAN-FINAL.md:1-66`) and the 8 companion specifications in `docs/designs/` do not contain external HTTP/HTTPS markdown links or fatal readability blockers, but require revision before dropping the `"Candidate"` status due to a table-breaking pipe escape bug in the normative benchmark spec, a backtick-disabled link in `FeatureRange`, uncalibrated factual claims against the frozen codebase, ambiguous metric/range notations, and low-altitude implementation detail inside `Feature Design`.

**External & Internal Markdown Link Check**:
- **External markdown links**: None (`0` `[text](http...)` links across all 9 audited docs). Note that `SYAG-SOURCE-ACQUISITION-FINAL.md:5` states `"backticked URLs"` are used, though none appear in lines 1-67.
- **Internal markdown links**: All relative links point to existing repo files (`docs/ZERO_COST.md`, `COMMERCIAL-BOUNDARY.md`, `egm-v3-d607f7f-antigravity-recheck.md`, `README.md`, and companion `SYAG-*.md` specs), except `SYAG-MASTER-PLAN-FINAL.md:30` which breaks its link inside backticks (Finding Major-2).

### Major Findings

1. **[Major] Unescaped Pipe Character Breaks Normative GFM Fixture Table** (`SYAG-BENCHMARK-PROTOCOL.md:36`): `x: string | number` inside a 4-column Markdown table splits row 36 into 5 columns. Escape `\|` or move out of the table.
2. **[Major] Broken Backticked Markdown Link & Formatting/Grammar Defects**: `SYAG-MASTER-PLAN-FINAL.md:30` backticked link; `SYAG-ARCHITECTURE-FINAL.md:105` missing `"with"` before `**zero NetworkX JSON deserialization**`; standardize `AST<->SCIP` (`SYAG-MASTER-PLAN-FINAL.md:83`, `Roadmap:18`, `Decisions:42`).
3. **[Major] Uncalibrated Claims & Inaccurate Citations Against Frozen Codebase (`CALIBRATE`)**:
   - `SYAG-SOURCE-ACQUISITION-FINAL.md:21,59`: states `tree-sitter >= 0.23.0` instead of `pyproject.toml:22-29` `tree-sitter>=0.25,<0.26` (where `0.23/0.24` fail ABI 15).
   - `SYAG-SOURCE-ACQUISITION-FINAL.md:51` (`~2.5 MiB wheel`) vs `SYAG-IMPLEMENTATION-ROADMAP.md:18` (`> 5 MiB wheel size`).
   - `SYAG-MASTER-PLAN-FINAL.md:15` & `SYAG-ARCHITECTURE-FINAL.md:13,31` omit shipped Streamable HTTP transport (`serve_http` / `--transport http` in `syag/serve.py:4387`).
   - `SYAG-MASTER-PLAN-FINAL.md:21`, `SYAG-ARCHITECTURE-FINAL.md:36`, `SYAG-ZERO-COST-ARCHITECTURE.md:39` conflate future `M5` offline guards with shipped `M0` reality.
   - `SYAG-MASTER-PLAN-FINAL.md:18` attributes `"L<n>"` solely to `build.py` (emitted in `extractors/engine.py:9578,9596`); `:63` omits `os_replace_with_fallback` (`paths.py:238`); `:61`/`Security:19`/`Decisions:77` treat `512 MiB` as fixed rather than default `_MAX_GRAPH_FILE_BYTES` overridable via `SYAG_MAX_GRAPH_BYTES` (`security.py:32-59`); `:22` pairs `LadybugDB / JVM joern` against `ADR-002` permanent `joern` rejection; `Protocol:75` cites `cli.py:6061` for `load_node_link_graph` (`paths.py:771`); `Zero-Cost:58` cites blank `ZERO_COST.md:19` instead of `:33`; `Protocol:13` claims identity to moving `HEAD`.
4. **[Major] Ambiguous Threshold, Statistical & Metric Notation in `FeatureRange` and Protocol**: Unlabeled `0.98/0.95` tuples, `Class R/G/P` `lower_ci` and unqualified `citation_precision`, `100k` unit ambiguity, `pack > 2.0 s` vs `pack_p95_ms`, Wilson vs cluster bootstrap conflation (`SYAG-MASTER-PLAN-FINAL.md:33`), single `wilson_95_ci` key for 2 metrics (`Protocol:140`), undefined `k` in `Decisions:57`, `>= 2 files/lang` in `Roadmap:17`.
5. **[Major] Ambiguous Alphabetical Ranges, Mixed Line/Span Conventions & Open-Ended Counts**: `P01–U01` / `R01–C01`; open-ended `22+`, `16+`, `200k+`; unstated 1-based inclusive base on `"line_range": [1, 2]`, `<path:start:end>`, `:L4` vs `:1..:5`, Section 2 `M1a–M3` omitting `M1b`/`M2c`.
6. **[Major] Altitude Discipline Violation in `FeatureRange` (`lines 1..66`) and ADRs**: Internal underscore symbols, exact source line numbers, Python expressions, compile flags, CLI options in `Feature Design` (`lines 15-63`) and `SYAG-TECHNICAL-DECISIONS.md:39-77`.
7. **[Major] Premature `"Final"` / Promotional Titles & Hyperbolic Qualifiers (`CALIBRATE`)**: Seven docs titled `"Final"` / `"Unified"` while status is `Candidate`; `"Deep"` (`Source Acquisition`); `"Context Intelligence"`; `"working ... modules"`; `"compiler-accurate"`, `"100%"`, `"well below 512 MiB"`, `0 collisions`.

### Nit Findings

1. **[Nit] Filler Phrases, Fluff Adverbs, Synonym Redundancy & Editorializing**: `"cleanly"` (7 occurrences), `"Note that"`/`"Notice that"`/`"Note:"`, `"Complete 12-ADR"`, `"30 Unique Candidates Across 30 Rows"`, `"ALWAYS"`, `"negligible incremental CPU"`, `"Zero ..."` slogans, `"pass exit 0"`, `"lives in"` x4, `"non-fsync honesty"`.
2. **[Nit] Opaque Process Jargon & Undefined Terms for Fresh Readers**: `(Zero-Exit-5 Verified)`, `(Zero-Decision Symbol Anchors)`, `zero --remove`, `YAGNI`, `RFC proof`, `infra`, `Tier 0` in `Architecture:36`.
3. **[Nit] Defensive Caveats & Misplaced Governance Clauses (`DROP | RELOCATE`)**: Hedging preamble (`Agent Integration:11`), misplaced NTFS reparse & license sentences (`Master Plan:61, 63`), abstract warning (`Security:28`).
4. **[Nit] Wall-of-Text Density in `FeatureRange`**: Lines `15, 22, 34, 61-63`.
5. **[Nit] Cross-Spec Sequencing & Commit-Scope Wording Gaps**: `PR #12` vs `2c38fc3` vs doc commit; `M1 -> M2` stale pre-`M1` data question (`Master Plan:83-84` vs `Roadmap:19`); open choice in `Roadmap:65`.
6. **[Nit] Minor Inconsistent Windows Qualification Phrasing Across Rows**: Standardize `SYAG-SECURITY-AND-PRIVACY.md:43-50`.
